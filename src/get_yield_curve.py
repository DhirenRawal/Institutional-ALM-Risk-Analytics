import pandas as pd
from pandas_datareader import data as pdr
import datetime

start = datetime.datetime(2024,1,1)
end = datetime.datetime.today()

series = {
"0.5": "DGS6MO",
"1": "DGS1",
"2": "DGS2",
"3": "DGS3",
"5": "DGS5",
"7": "DGS7",
"10": "DGS10",
"20": "DGS20",
"30": "DGS30"
}

rates = {}

for tenor, fred_code in series.items():
    data = pdr.DataReader(fred_code, "fred", start, end)
    rates[tenor] = data.iloc[-1][0]

curve = pd.DataFrame({
"tenor_years": [float(t) for t in rates.keys()],
"zero_rate": [v/100 for v in rates.values()]
})

curve.to_csv("institutional_alm_project/data/baseline_curve.csv", index=False)

print(curve)
print("")
print("Saved real Treasury curve to baseline_curve.csv")
