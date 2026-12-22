# Government Spending and Inflation in Europe, 2019 to 2022

Did the European countries that increased government spending most after COVID also have the highest inflation? I used Eurostat data for 32 countries to find out.

**Tools:** Python (Pandas, NumPy, Matplotlib)

## Findings

**Higher spending growth did not go with higher inflation.** Between Q4 2019 and Q4 2022, the correlation between government spending growth and core inflation was -0.27, which is weak and slightly negative (95% interval: -0.48 to -0.04). Ireland had the largest spending increase (24.8%) and fairly low core inflation (7.8%). Czechia, Poland and Hungary had core inflation of over 23% with spending growth below 7%.

![Government spending growth against core inflation](images/Scatter_Plot.png)

The result holds without Ireland (-0.25) and when I compare rankings instead of raw figures (-0.27), so it isn't down to one unusual country.

This doesn't show that spending had no effect. It compares countries at one point in time and leaves out energy prices, exchange rates and other causes.

**Ireland's GDP is a poor guide to its domestic economy.** By Q4 2019, Irish GDP was 68% above its 2008 level, while household consumption was only 12% above. Multinational companies booking activity in Ireland push up GDP without a matching rise in what people there spend. For comparison, euro area GDP was up 9% over the same period.

| GDP | Consumption |
|---|---|
| ![GDP index, Ireland and euro area](images/GDP_Index_Plot.png) | ![Consumption index, Ireland and euro area](images/Consumption_Index_Plot.png) |

## Data

All figures come from Eurostat: government spending, core inflation (HICP), and GDP and consumption indexed to 100 in Q1 2008. The files in [`data/`](data) are summary extracts I prepared in Excel.

## Run it

```
pip install -r requirements.txt
python src/analyze_macro_data.py
```

The charts are saved to `images/`.
