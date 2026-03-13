import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("institutional_alm_project/data/baseline_curve.csv")

plt.figure(figsize=(10,6))
plt.plot(df["tenor_years"], df["zero_rate"], marker="o")
plt.title("U.S. Treasury Yield Curve")
plt.xlabel("Tenor (Years)")
plt.ylabel("Yield")
plt.tight_layout()
plt.savefig("institutional_alm_project/outputs/yield_curve.png", dpi=300)

print("Saved: institutional_alm_project/outputs/yield_curve.png")
