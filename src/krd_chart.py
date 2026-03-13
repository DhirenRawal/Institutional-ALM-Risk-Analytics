import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from curve import load_curve, ZeroCurve
from bond_pricer import price_bond
from chart_style import apply_style, number_millions_formatter

apply_style()

curve = load_curve("data/baseline_curve.csv")
port = pd.read_csv("data/portfolio.csv")

bump = 0.0001
base_prices = []

for _,r in port.iterrows():
    base_prices.append(price_bond(r.par,r.coupon,r.maturity_years,int(r.payment_freq),curve))

base_total=sum(base_prices)
tenors=list(curve.tenors)

results=[]

for i,tenor in enumerate(tenors):
    bumped_rates=curve.rates.copy()
    bumped_rates[i]+=bump

    bumped_df=pd.DataFrame({"tenor_years":tenors,"zero_rate":bumped_rates})
    bumped_curve=ZeroCurve(bumped_df)

    bumped_prices=[]
    for _,r in port.iterrows():
        bumped_prices.append(price_bond(r.par,r.coupon,r.maturity_years,int(r.payment_freq),bumped_curve))

    total_bumped=sum(bumped_prices)
    portfolio_dv01=-(total_bumped-base_total)/bump
    portfolio_krd_pct=-(total_bumped-base_total)/(base_total*bump)*100

    results.append({"tenor":tenor,"portfolio_dv01":portfolio_dv01,"portfolio_krd_pct":portfolio_krd_pct})

df=pd.DataFrame(results)

plt.figure()
plt.bar(df["tenor"].astype(str),df["portfolio_dv01"])
plt.title("Portfolio Key Rate DV01")
plt.xlabel("Key Tenor (Years)")
plt.ylabel("DV01")
plt.gca().yaxis.set_major_formatter(FuncFormatter(number_millions_formatter))
plt.tight_layout()
plt.savefig("outputs/krd_chart.png",bbox_inches="tight")
print("Saved: outputs/krd_chart.png")
