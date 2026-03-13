import pandas as pd
from curve import load_curve
from bond_pricer import price_bond, modified_duration, dv01_numeric
curve = load_curve("institutional_alm_project/data/baseline_curve.csv")
port = pd.read_csv("institutional_alm_project/data/portfolio.csv")
results = []
total_mv = 0.0
total_dv01 = 0.0
for _, row in port.iterrows():
    mv = price_bond(row.par, row.coupon, row.maturity_years, int(row.payment_freq), curve)
    mdur = modified_duration(row.par, row.coupon, row.maturity_years, int(row.payment_freq), curve)
    dv01 = dv01_numeric(row.par, row.coupon, row.maturity_years, int(row.payment_freq), curve, bump=0.0001)
    results.append({"id":row.id,"type":row.type,"mv":mv,"mod_duration":mdur,"dv01":dv01})
    total_mv += mv
    total_dv01 += dv01
df = pd.DataFrame(results)
print(df.to_string(index=False, float_format='{:,.2f}'.format))
print("")
print("Portfolio MV: {:,.2f}".format(total_mv))
print("Portfolio DV01 (sum): {:,.2f}".format(total_dv01))
