# Institutional ALM Risk Analytics Simulation

This project is a bank-style fixed income and asset-liability management analytics framework built using real U.S. Treasury curve data. It analyzes portfolio interest-rate sensitivity, mortgage-backed securities prepayment behavior, derivative exposure under simulated rate paths, and Net Interest Income sensitivity under rate shocks.

## Core Components

- Real Treasury yield curve calibration from FRED
- Fixed income portfolio pricing
- Duration, DV01, and Key Rate Duration
- Agency MBS proxy cash flow modeling with CPR scenarios
- WAL-based extension and contraction risk analysis
- Monte Carlo interest-rate simulation
- Expected Exposure and 95% Potential Future Exposure
- Net Interest Income sensitivity under +/-100bp and +/-200bp shocks

## Portfolio

- 2Y U.S. Treasury
- 5Y U.S. Treasury
- 10Y U.S. Treasury
- Investment-grade corporate proxy
- Agency MBS proxy

## Visualizations

### Treasury Yield Curve
![Yield Curve](outputs/yield_curve.png)

### Portfolio Composition
![Portfolio Composition](outputs/portfolio_composition.png)

### Key Rate Duration
![KRD Chart](outputs/krd_chart.png)

### MBS Balance Across CPR Scenarios
![MBS Balance Chart](outputs/mbs_balance_chart.png)

### Monte Carlo Interest Rate Paths
![Monte Carlo Paths](outputs/monte_carlo_paths.png)

### Exposure Profile
![Exposure Profile](outputs/exposure_profile.png)

### NII Sensitivity
![NII Sensitivity](outputs/nii_sensitivity_chart.png)

## Tech Stack

- Python
- pandas
- numpy
- matplotlib
- pandas_datareader

## Run Order

1. `src/get_yield_curve.py`
2. `src/step2_test_pricer.py`
3. `src/krd_chart.py`
4. `src/mbs_cpr.py`
5. `src/mbs_chart.py`
6. `src/monte_carlo_rates.py`
7. `src/exposure_metrics.py`
8. `src/nii_sensitivity.py`
9. `src/nii_chart.py`
