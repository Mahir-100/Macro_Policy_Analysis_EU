import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DATA = os.path.join(BASE, 'data')
IMAGES = os.path.join(BASE, 'images')

BLUE = '#257de0'
ORANGE = '#f47230'
GREY = '#666666'

plt.rcParams.update({
    'font.size': 11,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.edgecolor': '#bbbbbb',
    'axes.grid': True,
    'axes.axisbelow': True,
    'grid.color': '#e6e6e6',
    'xtick.color': GREY,
    'ytick.color': GREY,
    'axes.titlelocation': 'left',
    'axes.titlesize': 13,
})


def read_eurostat(name):
    # The Eurostat exports are not UTF-8
    return pd.read_csv(os.path.join(DATA, name), encoding='latin-1')


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(IMAGES, name), dpi=150)
    plt.close(fig)


# --- 1. Ireland and the euro area, GDP and consumption (2008 Q1 = 100) ---

ireland = read_eurostat('ireland_ea.csv').dropna(axis=1, how='all')
ireland.columns = ['quarter', 'gdp_ie', 'gdp_ea', 'cons_ie', 'cons_ea']
ireland = ireland.set_index('quarter').apply(pd.to_numeric, errors='coerce').dropna()


def index_chart(ie, ea, title, filename):
    fig, ax = plt.subplots(figsize=(9, 5))
    x = range(len(ireland))
    for col, colour, name, dy in [(ie, BLUE, 'Ireland', 6), (ea, ORANGE, 'Euro area', -6)]:
        ax.plot(x, ireland[col], color=colour, linewidth=2, label=name)
        ax.annotate(f'{name} {ireland[col].iloc[-1]:.0f}', (len(ireland) - 1, ireland[col].iloc[-1]),
                    xytext=(8, dy), textcoords='offset points', va='center')
    ticks = [i for i, q in enumerate(ireland.index) if q.endswith('Q1')][::2]
    ax.set_xticks(ticks, [ireland.index[i][:4] for i in ticks])
    ax.set_xlim(0, len(ireland) + 7)
    ax.set_ylim(80, 180)
    ax.set_ylabel('Index, 2008 Q1 = 100')
    ax.set_title(title)
    ax.legend(loc='upper left', frameon=False)
    save(fig, filename)


index_chart('gdp_ie', 'gdp_ea', 'GDP', 'GDP_Index_Plot.png')
index_chart('cons_ie', 'cons_ea', 'Household consumption', 'Consumption_Index_Plot.png')


# --- 2. Government spending growth and core inflation, 2019 Q4 to 2022 Q4 ---

gov = read_eurostat('gov.csv').iloc[7:]  # the first 7 rows are EU and euro area totals
gov = pd.DataFrame({'country': gov.iloc[:, 0],
                    'spending': pd.to_numeric(gov.iloc[:, 3], errors='coerce')}).dropna()

inf = read_eurostat('inf.csv')
inf = pd.DataFrame({'country': inf.iloc[:, 0],
                    'inflation': pd.to_numeric(inf.iloc[:, 5], errors='coerce')}).dropna()

df = gov.merge(inf, on='country')
slope, intercept = np.polyfit(df['spending'], df['inflation'], 1)

fig, ax = plt.subplots(figsize=(9, 6))
ax.scatter(df['spending'], df['inflation'], s=70, color=BLUE, edgecolors='white', linewidths=1.5, zorder=3)
x = np.array([df['spending'].min(), df['spending'].max()])
ax.plot(x, slope * x + intercept, color=GREY, linestyle='--', linewidth=1.5)
ax.annotate('Line of best fit', (12, slope * 12 + intercept), xytext=(0, 8),
            textcoords='offset points', color=GREY)

labels = ['Ireland', 'Germany', 'Spain', 'Bulgaria', 'Czechia', 'Greece', 'Estonia', 'Switzerland', 'Slovakia']
for row in df[df['country'].isin(labels)].itertuples():
    offset = (0, -17) if row.country == 'Ireland' else (8, -4)
    ax.annotate(row.country, (row.spending, row.inflation), xytext=offset, textcoords='offset points',
                ha='center' if row.country == 'Ireland' else 'left', fontsize=10)

ax.set_xlim(-5, 28)
ax.set_ylim(0, 26)
ax.set_xlabel('Government spending growth (%)')
ax.set_ylabel('Core inflation (%)')
ax.set_title('Government spending growth and core inflation, 2019 Q4 to 2022 Q4')
save(fig, 'Scatter_Plot.png')


# --- 3. Does the result hold up? ---

def pearson(d):
    return d['spending'].corr(d['inflation'])


rng = np.random.default_rng(1)
boot = [pearson(df.iloc[rng.integers(0, len(df), len(df))]) for _ in range(5000)]
low, high = np.percentile(boot, [2.5, 97.5])

print(f'Countries: {len(df)}')
print(f'Best fit: inflation = {slope:.2f} x spending growth + {intercept:.2f}')
print(f'Correlation: {pearson(df):.2f} (95% bootstrap interval {low:.2f} to {high:.2f})')
print(f'Correlation of ranks: {pearson(df.rank(numeric_only=True)):.2f}')
print(f"Correlation without Ireland: {pearson(df[df['country'] != 'Ireland']):.2f}")
