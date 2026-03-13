import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("institutional_alm_project/data/portfolio.csv")

plt.figure(figsize=(10,6))
plt.bar(df["id"], df["par"])
plt.title("Portfolio Composition by Position Size")
plt.xlabel("Instrument")
plt.ylabel("Par Value")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("institutional_alm_project/outputs/portfolio_composition.png", dpi=300)

print("Saved: institutional_alm_project/outputs/portfolio_composition.png")
