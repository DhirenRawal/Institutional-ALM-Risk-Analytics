import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from chart_style import apply_style, number_millions_formatter

apply_style()

cf2=pd.read_csv("outputs/mbs_cashflows_2pct.csv")
cf6=pd.read_csv("outputs/mbs_cashflows_6pct.csv")
cf12=pd.read_csv("outputs/mbs_cashflows_12pct.csv")

plt.figure()
plt.plot(cf2["month"],cf2["ending_balance"],linewidth=2,label="CPR 2%")
plt.plot(cf6["month"],cf6["ending_balance"],linewidth=2,label="CPR 6%")
plt.plot(cf12["month"],cf12["ending_balance"],linewidth=2,label="CPR 12%")

plt.title("Agency MBS Balance Under CPR Scenarios")
plt.xlabel("Month")
plt.ylabel("Ending Balance")
plt.gca().yaxis.set_major_formatter(FuncFormatter(number_millions_formatter))
plt.legend(frameon=False)
plt.tight_layout()
plt.savefig("outputs/mbs_balance_chart.png",bbox_inches="tight")
print("Saved: outputs/mbs_balance_chart.png")
