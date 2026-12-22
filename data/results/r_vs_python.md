# R vs Python

## Sites (R/build_sites.R vs pipeline/build_sites.py + finalize.py)

* sites: Python 12,434, R 12,434, identical membership 12,434
* hazardous-sector sites with the same inventory status: 4,790 of 4,790
* same confidence class: 4,790 of 4,790
* max coordinate difference: 0.000 m

## Exposures (R/build_exposures.R vs pipeline/health/build_exposures.py; not rerun here: restricted inputs)

* block groups: Python 4,058, R 4,058, matched 4,058; 18 exposure columns; largest absolute difference 2e-10

## Tract models (R/health_models.R vs pipeline/health/health_models.py)

77 model rows compared (the published tables are the R versions, written by pipeline/health/write_health_tables.py, so a zero difference here is not a check; the last real comparison, equal to 1e-6, is described in R/README.md); largest absolute difference per quantity:

| quantity | max abs diff | max abs value |
|---|---|---|
| n | 0 | 1.43e+03 |
| r2_ols | 0 | 0.732 |
| aic_sem | 0 | 1.2e+04 |
| lambda_sem | 0 | 0.75 |
| z_hidden_b | 0 | 1.15 |
| z_hidden_se | 0 | 0.901 |
| z_hidden_p | 0 | 0.866 |
| z_hidden_b_ols | 0 | 1.44 |
| z_known_hist_b | 0 | 1.53 |
| z_placebo_b | 0 | 3.07 |
| lr | 0 | 63.2 |

## Block-group mortality (R/mortality_bg.R vs pipeline/health/mortality_bg.py)

14 model rows compared (the published tables are the R versions, written by pipeline/health/write_health_tables.py, so a zero difference here is not a check; the last real comparison, equal to 1e-6, is described in R/README.md); largest absolute difference per quantity:

| quantity | max abs diff | max abs value |
|---|---|---|
| n | 0 | 3.44e+03 |
| deaths | 0 | 1.79e+05 |
| alpha | 0 | 0.264 |
| aic | 0 | 3.14e+04 |
| z_hidden_rr | 0 | 1.05 |
| z_hidden_lo | 0 | 1.01 |
| z_hidden_hi | 0 | 1.08 |
| z_hidden_p | 0 | 0.0872 |
| z_placebo_rr | 0 | 1.06 |
| z_known_hist_rr | 0 | 1.05 |

