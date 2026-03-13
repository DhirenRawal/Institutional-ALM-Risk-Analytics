import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from chart_style import apply_style, number_millions_formatter

apply_style()

rates=pd.read_csv("outputs/monte_carlo_rates.csv")

notional=10000000
fixed_rate=0.04

exposures=[]

for col in rates.columns[1:]:
    r=rates[col]
    mtm=notional*(r-fixed_rate)
    exp=np.maximum(mtm,0)
    exposures.append(exp)

exposures=pd.DataFrame(exposures).T

ee=exposures.mean(axis=0)
pfe=exposures.quantile(0.95,axis=0)

metrics=pd.DataFrame({"month":range(len(ee)),"EE":ee.values,"PFE_95":pfe.values})

metrics.to_csv("outputs/exposure_metrics.csv",index=False)

plt.figure()
plt.plot(metrics["month"],metrics["EE"],linewidth=2,label="Expected Exposure")
plt.plot(metrics["month"],metrics["PFE_95"],linewidth=2,label="PFE 95%")

plt.title("Exposure Profile from Monte Carlo Simulation")
plt.xlabel("Month")
plt.ylabel("Exposure")
plt.gca().yaxis.set_major_formatter(FuncFormatter(number_millions_formatter))
plt.legend(frameon=False)
plt.tight_layout()
plt.savefig("outputs/exposure_profile.png",bbox_inches="tight")
print("Saved: outputs/exposure_profile.png")
