import numpy as np
import pandas as pd
class ZeroCurve:
    def __init__(self, curve_df: pd.DataFrame):
        self.tenors = curve_df["tenor_years"].astype(float).values
        self.rates = curve_df["zero_rate"].astype(float).values
    def zero_rate(self, t: float) -> float:
        if t <= self.tenors.min():
            return float(self.rates[0])
        if t >= self.tenors.max():
            return float(self.rates[-1])
        return float(np.interp(t, self.tenors, self.rates))
    def discount_factor(self, t: float) -> float:
        r = self.zero_rate(t)
        return 1.0 / ((1.0 + r) ** t)
def load_curve(path: str) -> ZeroCurve:
    df = pd.read_csv(path)
    df = df.sort_values("tenor_years")
    return ZeroCurve(df)
