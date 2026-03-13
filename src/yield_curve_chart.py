import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from chart_style import apply_style, percent_formatter

apply_style()

df = pd.read_csv("data/baseline_curve.csv")

plt.figure()
plt.plot(df["tenor_years"], df["zero_rate"], marker="o", linewidth=2)
plt.title("U.S. Treasury Yield Curve")
plt.xlabel("Tenor (Years)")
plt.ylabel("Yield")
plt.gca().yaxis.set_major_formatter(FuncFormatter(percent_formatter))
plt.tight_layout()
plt.savefig("outputs/yield_curve.png", bbox_inches="tight")
print("Saved: outputs/yield_curve.png")
