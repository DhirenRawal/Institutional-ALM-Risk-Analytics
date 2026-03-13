import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("institutional_alm_project/outputs/nii_sensitivity.csv")

plt.figure(figsize=(10, 6))
plt.bar(df["scenario"], df["nii_change_vs_base"])
plt.title("NII Sensitivity by Rate Shock")
plt.xlabel("Scenario")
plt.ylabel("Change in NII vs Base")
plt.tight_layout()
plt.savefig("institutional_alm_project/outputs/nii_sensitivity_chart.png", dpi=300)

print("Saved: institutional_alm_project/outputs/nii_sensitivity_chart.png")
