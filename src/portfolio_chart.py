import pandas as pd
import matplotlib.pyplot as plt
from chart_style import apply_style

apply_style()

df = pd.read_csv("data/portfolio.csv")
df["weight_pct"] = df["par"] / df["par"].sum() * 100

plt.figure()
bars = plt.bar(df["id"], df["weight_pct"])
plt.title("Portfolio Composition")
plt.xlabel("Instrument")
plt.ylabel("Weight (%)")
plt.xticks(rotation=25)

for bar,val in zip(bars,df["weight_pct"]):
    plt.text(bar.get_x()+bar.get_width()/2,
             bar.get_height()+0.5,
             f"{val:.1f}%",
             ha="center")

plt.tight_layout()
plt.savefig("outputs/portfolio_composition.png", bbox_inches="tight")
print("Saved: outputs/portfolio_composition.png")
