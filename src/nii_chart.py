import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from chart_style import apply_style, number_millions_formatter

apply_style()

df=pd.read_csv("outputs/nii_sensitivity.csv")

colors=["#9aa0a6" if x==0 else "#2e7d32" if x>0 else "#c62828" for x in df["nii_change_vs_base"]]

plt.figure()
bars=plt.bar(df["scenario"],df["nii_change_vs_base"],color=colors)

plt.axhline(0,linewidth=1)
plt.title("NII Sensitivity by Rate Shock")
plt.xlabel("Scenario")
plt.ylabel("Change in NII vs Base")
plt.gca().yaxis.set_major_formatter(FuncFormatter(number_millions_formatter))

for bar,val in zip(bars,df["nii_change_vs_base"]):
    plt.text(bar.get_x()+bar.get_width()/2,val,f"{val/1_000_000:.2f}M",ha="center")

plt.tight_layout()
plt.savefig("outputs/nii_sensitivity_chart.png",bbox_inches="tight")
print("Saved: outputs/nii_sensitivity_chart.png")
