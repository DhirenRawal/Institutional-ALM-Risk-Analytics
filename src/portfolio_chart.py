import pandas as pd
import matplotlib.pyplot as plt
from chart_style import apply_style

apply_style()

df = pd.read_csv("data/portfolio.csv")
df["weight_pct"] = df["par"] / df["par"].sum() * 100

colors = [
    "#1f77b4",
    "#ff7f0e",
    "#2ca02c",
    "#d62728",
    "#9467bd"
]

plt.figure(figsize=(7,7))

wedges, texts, autotexts = plt.pie(
    df["weight_pct"],
    labels=df["id"],
    autopct='%1.1f%%',
    startangle=90,
    colors=colors,
    pctdistance=0.8
)

centre_circle = plt.Circle((0,0),0.55,fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)

plt.title("Portfolio Allocation", fontsize=14, weight="bold")
plt.tight_layout()

plt.savefig("outputs/portfolio_composition.png", bbox_inches="tight")
print("Saved: outputs/portfolio_composition.png")
