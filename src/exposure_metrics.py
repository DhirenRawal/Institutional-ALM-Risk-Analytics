import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

rates = pd.read_csv("institutional_alm_project/outputs/monte_carlo_rates.csv")

notional = 10000000
fixed_rate = 0.04

exposures = []

for col in rates.columns[1:]:
    r = rates[col]
    mtm = notional * (r - fixed_rate)
    exp = np.maximum(mtm, 0)
    exposures.append(exp)

exposures = pd.DataFrame(exposures).T

ee = exposures.mean(axis=0)
pfe = exposures.quantile(0.95, axis=0)

metrics = pd.DataFrame({
    "month": range(len(ee)),
    "EE": ee.values,
    "PFE_95": pfe.values
})

metrics.to_csv("institutional_alm_project/outputs/exposure_metrics.csv", index=False)

plt.figure(figsize=(10,6))
plt.plot(metrics["month"], metrics["EE"], label="Expected Exposure")
plt.plot(metrics["month"], metrics["PFE_95"], label="PFE 95%")
plt.title("Exposure Profile from Monte Carlo Simulation")
plt.xlabel("Month")
plt.ylabel("Exposure")
plt.legend()
plt.tight_layout()
plt.savefig("institutional_alm_project/outputs/exposure_profile.png", dpi=300)

print("Saved: institutional_alm_project/outputs/exposure_metrics.csv")
print("Saved: institutional_alm_project/outputs/exposure_profile.png")
