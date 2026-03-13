import pandas as pd
import matplotlib.pyplot as plt
from curve import load_curve, ZeroCurve
from bond_pricer import price_bond

curve = load_curve("institutional_alm_project/data/baseline_curve.csv")
port = pd.read_csv("institutional_alm_project/data/portfolio.csv")

bump = 0.0001

base_prices = []
for _, r in port.iterrows():
    p = price_bond(r.par, r.coupon, r.maturity_years, int(r.payment_freq), curve)
    base_prices.append(p)

base_total = sum(base_prices)
tenors = list(curve.tenors)

results = []

for i, tenor in enumerate(tenors):
    bumped_rates = curve.rates.copy()
    bumped_rates[i] = bumped_rates[i] + bump

    bumped_df = pd.DataFrame({
        "tenor_years": tenors,
        "zero_rate": bumped_rates
    })

    bumped_curve = ZeroCurve(bumped_df)

    bumped_prices = []
    for _, r in port.iterrows():
        p_b = price_bond(r.par, r.coupon, r.maturity_years, int(r.payment_freq), bumped_curve)
        bumped_prices.append(p_b)

    total_bumped = sum(bumped_prices)

    portfolio_dv01 = -(total_bumped - base_total) / bump
    portfolio_krd_pct = -(total_bumped - base_total) / (base_total * bump) * 100

    results.append({
        "tenor": tenor,
        "portfolio_dv01": portfolio_dv01,
        "portfolio_krd_pct": portfolio_krd_pct
    })

df = pd.DataFrame(results)
df.to_csv("institutional_alm_project/outputs/krd_results.csv", index=False)

plt.figure(figsize=(10, 6))
plt.bar(df["tenor"].astype(str), df["portfolio_dv01"])
plt.title("Portfolio Key Rate DV01")
plt.xlabel("Key Tenor (Years)")
plt.ylabel("Portfolio DV01")
plt.tight_layout()
plt.savefig("institutional_alm_project/outputs/krd_chart.png", dpi=300)
print(df.to_string(index=False))
print("")
print("Saved: institutional_alm_project/outputs/krd_results.csv")
print("Saved: institutional_alm_project/outputs/krd_chart.png")
