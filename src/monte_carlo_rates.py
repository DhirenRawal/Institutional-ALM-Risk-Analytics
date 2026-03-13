import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from chart_style import apply_style

apply_style()

np.random.seed(42)

r0=0.045
a=0.7
b=0.04
sigma=0.01

months=12
paths=2000
dt=1/12

rates=np.zeros((paths,months+1))
rates[:,0]=r0

for t in range(1,months+1):
    z=np.random.normal(0,1,paths)
    rates[:,t]=rates[:,t-1]+a*(b-rates[:,t-1])*dt+sigma*np.sqrt(dt)*z

df=pd.DataFrame(rates)
df.to_csv("outputs/monte_carlo_rates.csv",index=False)

plt.figure()
for i in range(25):
    plt.plot(df.iloc[i],alpha=0.35)

median_path=df.median(axis=0)
plt.plot(median_path.index,median_path.values,linewidth=2.5,label="Median Path")

plt.title("Monte Carlo Interest Rate Paths")
plt.xlabel("Month")
plt.ylabel("Short Rate")
plt.legend(frameon=False)
plt.tight_layout()
plt.savefig("outputs/monte_carlo_paths.png",bbox_inches="tight")
print("Saved: outputs/monte_carlo_paths.png")
