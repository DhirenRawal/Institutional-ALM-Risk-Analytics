import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)

r0 = 0.045
a = 0.7
b = 0.04
sigma = 0.01

months = 12
paths = 2000
dt = 1/12

rates = np.zeros((paths, months+1))
rates[:,0] = r0

for t in range(1, months+1):
    z = np.random.normal(0,1,paths)
    rates[:,t] = rates[:,t-1] + a*(b - rates[:,t-1])*dt + sigma*np.sqrt(dt)*z

df = pd.DataFrame(rates)
df.to_csv("institutional_alm_project/outputs/monte_carlo_rates.csv", index=False)

plt.figure(figsize=(10,6))
for i in range(50):
    plt.plot(df.iloc[i], alpha=0.4)

plt.title("Monte Carlo Interest Rate Paths")
plt.xlabel("Month")
plt.ylabel("Short Rate")
plt.tight_layout()
plt.savefig("institutional_alm_project/outputs/monte_carlo_paths.png", dpi=300)

print("Saved: institutional_alm_project/outputs/monte_carlo_rates.csv")
print("Saved: institutional_alm_project/outputs/monte_carlo_paths.png")
