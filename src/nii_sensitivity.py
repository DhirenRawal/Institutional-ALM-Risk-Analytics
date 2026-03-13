import pandas as pd
from curve import load_curve, ZeroCurve

curve = load_curve("institutional_alm_project/data/baseline_curve.csv")
portfolio = pd.read_csv("institutional_alm_project/data/portfolio.csv")

funding_balance = 35000000
funding_spread = 0.01

scenarios = {
    "Base": 0.0,
    "Up_100bp": 0.01,
    "Down_100bp": -0.01,
    "Up_200bp": 0.02,
    "Down_200bp": -0.02
}

base_income = 0.0
for _, row in portfolio.iterrows():
    annual_coupon_income = row["par"] * row["coupon"]
    base_income += annual_coupon_income

base_1y_rate = curve.zero_rate(1.0)

results = []

for scenario_name, shock in scenarios.items():
    shocked_1y_rate = max(base_1y_rate + shock, 0.0)
    funding_cost_rate = shocked_1y_rate + funding_spread
    annual_funding_cost = funding_balance * funding_cost_rate
    nii = base_income - annual_funding_cost

    results.append({
        "scenario": scenario_name,
        "asset_income": base_income,
        "funding_rate": funding_cost_rate,
        "funding_cost": annual_funding_cost,
        "nii": nii
    })

df = pd.DataFrame(results)
base_nii = df.loc[df["scenario"] == "Base", "nii"].iloc[0]
df["nii_change_vs_base"] = df["nii"] - base_nii
df.to_csv("institutional_alm_project/outputs/nii_sensitivity.csv", index=False)

print(df.to_string(index=False))
print("")
print("Saved: institutional_alm_project/outputs/nii_sensitivity.csv")
