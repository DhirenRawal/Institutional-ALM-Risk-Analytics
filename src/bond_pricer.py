import math
import numpy as np
import pandas as pd
from curve import load_curve
def coupon_payment(coupon, par, freq):
    return par * coupon / freq
def cash_flows(par, coupon, maturity_years, freq):
    n = int(round(maturity_years * freq))
    payment = coupon_payment(coupon, par, freq)
    flows = []
    for i in range(1, n + 1):
        t = i / freq
        if i == n:
            flows.append((t, payment + par))
        else:
            flows.append((t, payment))
    return flows
def price_bond(par, coupon, maturity_years, freq, curve):
    flows = cash_flows(par, coupon, maturity_years, freq)
    pv = 0.0
    for t, cf in flows:
        df = curve.discount_factor(t)
        pv += cf * df
    return pv
def macaulay_duration(par, coupon, maturity_years, freq, curve):
    flows = cash_flows(par, coupon, maturity_years, freq)
    pv = 0.0
    weighted = 0.0
    for t, cf in flows:
        df = curve.discount_factor(t)
        pv_cf = cf * df
        pv += pv_cf
        weighted += t * pv_cf
    if pv == 0:
        return 0.0
    return weighted / pv
def modified_duration(par, coupon, maturity_years, freq, curve):
    m = macaulay_duration(par, coupon, maturity_years, freq, curve)
    y = curve.zero_rate(1.0)
    return m / (1 + y)
def dv01_numeric(par, coupon, maturity_years, freq, curve, bump=0.0001):
    import pandas as pd
    import numpy as np
    df_base = curve
    def price_with_bump(bump):
        tenors = df_base.tenors
        rates = df_base.rates + 0.0
        bumped = pd.DataFrame({"tenor_years":tenors,"zero_rate":rates + bump})
        from curve import ZeroCurve
        c = ZeroCurve(bumped)
        return price_bond(par, coupon, maturity_years, freq, c)
    p0 = price_with_bump(0.0)
    p1 = price_with_bump(bump)
    return (p1 - p0) / bump
