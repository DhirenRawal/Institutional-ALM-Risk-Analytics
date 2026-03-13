import pandas as pd
import matplotlib.pyplot as plt

cf_2 = pd.read_csv("institutional_alm_project/outputs/mbs_cashflows_2pct.csv")
cf_6 = pd.read_csv("institutional_alm_project/outputs/mbs_cashflows_6pct.csv")
cf_12 = pd.read_csv("institutional_alm_project/outputs/mbs_cashflows_12pct.csv")

plt.figure(figsize=(10, 6))
plt.plot(cf_2["month"], cf_2["ending_balance"], label="CPR 2%")
plt.plot(cf_6["month"], cf_6["ending_balance"], label="CPR 6%")
plt.plot(cf_12["month"], cf_12["ending_balance"], label="CPR 12%")
plt.title("MBS Ending Balance Across CPR Scenarios")
plt.xlabel("Month")
plt.ylabel("Ending Balance")
plt.legend()
plt.tight_layout()
plt.savefig("institutional_alm_project/outputs/mbs_balance_chart.png", dpi=300)

print("Saved: institutional_alm_project/outputs/mbs_balance_chart.png")
