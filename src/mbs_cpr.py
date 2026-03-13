import math
import pandas as pd
from curve import load_curve

curve = load_curve("institutional_alm_project/data/baseline_curve.csv")

balance = 5000000
coupon = 0.05
term_months = 360
cpr_scenarios = [0.02, 0.06, 0.12]

def monthly_payment(balance, annual_rate, term_months):
    r = annual_rate / 12
    return balance * (r * (1 + r) ** term_months) / ((1 + r) ** term_months - 1)

def smm_from_cpr(cpr):
    return 1 - (1 - cpr) ** (1 / 12)

def discount_factor_month(month):
    t = month / 12
    return curve.discount_factor(t)

def run_mbs(balance, coupon, term_months, cpr):
    smm = smm_from_cpr(cpr)
    payment = monthly_payment(balance, coupon, term_months)
    rows = []
    bal = balance
    pv = 0.0
    wal_numer = 0.0
    total_principal = 0.0

    for m in range(1, term_months + 1):
        if bal <= 1e-8:
            break

        interest = bal * coupon / 12
        sched_prin = payment - interest
        if sched_prin < 0:
            sched_prin = 0.0
        if sched_prin > bal:
            sched_prin = bal

        prepay_base = bal - sched_prin
        prepay = prepay_base * smm
        if sched_prin + prepay > bal:
            prepay = bal - sched_prin

        total_prin = sched_prin + prepay
        cash_flow = interest + total_prin
        bal = bal - total_prin

        df = discount_factor_month(m)
        pv += cash_flow * df
        wal_numer += (m / 12) * total_prin
        total_principal += total_prin

        rows.append({
            "month": m,
            "interest": interest,
            "scheduled_principal": sched_prin,
            "prepayment": prepay,
            "total_principal": total_prin,
            "cash_flow": cash_flow,
            "ending_balance": bal
        })

    wal = wal_numer / total_principal if total_principal > 0 else 0.0
    return pd.DataFrame(rows), pv, wal

summary_rows = []

for cpr in cpr_scenarios:
    cf, pv, wal = run_mbs(balance, coupon, term_months, cpr)
    cpr_label = f"{int(cpr*100)}pct"
    cf.to_csv(f"institutional_alm_project/outputs/mbs_cashflows_{cpr_label}.csv", index=False)
    summary_rows.append({
        "cpr": cpr,
        "pv": pv,
        "wal_years": wal,
        "months_generated": len(cf)
    })

summary = pd.DataFrame(summary_rows)
summary.to_csv("institutional_alm_project/outputs/mbs_summary.csv", index=False)

print(summary.to_string(index=False))
print("")
print("Saved: institutional_alm_project/outputs/mbs_summary.csv")
print("Saved: institutional_alm_project/outputs/mbs_cashflows_2pct.csv")
print("Saved: institutional_alm_project/outputs/mbs_cashflows_6pct.csv")
print("Saved: institutional_alm_project/outputs/mbs_cashflows_12pct.csv")
