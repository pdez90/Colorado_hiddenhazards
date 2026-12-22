# Denver residents of 1940 and their age at death (CenSoc)

## Linkage

| file | linked | with_address_point | min_dyear | max_dyear | median_death_age | median_age_1940 |
|---|---|---|---|---|---|---|
| 1940 census, Denver residents | 322780 | 243552 |  |  |  |  |
| Numident (men and women, deaths 1988-2005) | 19105 | 14955 | 1988 | 2005 | 77 | 19 |
| DMF (men, deaths 1975 on) | 12610 | 9799 | 1975 | 2020 | 79 | 25 |

## Age at death (years) per unit of exposure at the 1940 address

| file | model | exposure | years | ci | p | n |
|---|---|---|---|---|---|---|
| Numident (men and women, deaths 1988-2005) | M1: birth year (and sex) only | Hazardous trades to 1940, kernel (per SD) | -0.052 | -0.20 to 0.10 | 4.87e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2: + 1940 person and household controls | Hazardous trades to 1940, kernel (per SD) | 0.002 | -0.13 to 0.13 | 9.82e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M3: + 1940 ED fixed effects | Hazardous trades to 1940, kernel (per SD) | 0.028 | -0.71 to 0.76 | 9.41e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M1: birth year (and sex) only | Hazardous trade within 500 m | -0.108 | -0.33 to 0.11 | 3.31e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2: + 1940 person and household controls | Hazardous trade within 500 m | 0.004 | -0.23 to 0.23 | 9.74e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M3: + 1940 ED fixed effects | Hazardous trade within 500 m | 0.391 | 0.02 to 0.76 | 3.89e-02 | 13391 |
| Numident (men and women, deaths 1988-2005) | M1: birth year (and sex) only | Industrial land within 250 m, 1937 (per 10 points) | -0.063 | -0.14 to 0.02 | 1.34e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2: + 1940 person and household controls | Industrial land within 250 m, 1937 (per 10 points) | -0.014 | -0.10 to 0.07 | 7.55e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M3: + 1940 ED fixed effects | Industrial land within 250 m, 1937 (per 10 points) | 0.061 | -0.13 to 0.25 | 5.38e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M1: birth year (and sex) only | Placebo: commercial land within 250 m, 1937 (per 10 points) | -0.015 | -0.06 to 0.03 | 4.84e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2: + 1940 person and household controls | Placebo: commercial land within 250 m, 1937 (per 10 points) | 0.011 | -0.03 to 0.05 | 6.09e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M3: + 1940 ED fixed effects | Placebo: commercial land within 250 m, 1937 (per 10 points) | 0.003 | -0.11 to 0.11 | 9.54e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M1: birth year (and sex) only | 1929 industrial district | -0.136 | -0.57 to 0.29 | 5.34e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2: + 1940 person and household controls | 1929 industrial district | 0.019 | -0.43 to 0.47 | 9.32e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M1: birth year (and sex) only | Later (1965-2002) hazardous manufacturers on no inventory, kernel (per SD) | -0.124 | -0.23 to -0.02 | 1.60e-02 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2: + 1940 person and household controls | Later (1965-2002) hazardous manufacturers on no inventory, kernel (per SD) | -0.049 | -0.16 to 0.06 | 3.85e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M3: + 1940 ED fixed effects | Later (1965-2002) hazardous manufacturers on no inventory, kernel (per SD) | -0.011 | -0.43 to 0.41 | 9.58e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M1: birth year (and sex) only | Later (1965-2002) manufacturers on an inventory, kernel (per SD) | -0.103 | -0.20 to -0.01 | 3.28e-02 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2: + 1940 person and household controls | Later (1965-2002) manufacturers on an inventory, kernel (per SD) | 0.002 | -0.11 to 0.12 | 9.72e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M3: + 1940 ED fixed effects | Later (1965-2002) manufacturers on an inventory, kernel (per SD) | 0.279 | -0.17 to 0.72 | 2.19e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M1: birth year (and sex) only | HOLC grade D (vs A/B) | -0.425 | -0.71 to -0.14 | 3.57e-03 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2: + 1940 person and household controls | HOLC grade D (vs A/B) | -0.206 | -0.57 to 0.16 | 2.73e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2 joint | Hazardous trades kernel, with industrial and commercial land | -0.008 | -0.16 to 0.14 | 9.13e-01 | 13391 |
| Numident (men and women, deaths 1988-2005) | M2 joint | Industrial land, with hazardous trades and commercial land | -0.011 | -0.10 to 0.08 | 8.17e-01 | 13391 |
| DMF (men, deaths 1975 on) | M1: birth year (and sex) only | Hazardous trades to 1940, kernel (per SD) | -0.026 | -0.31 to 0.26 | 8.58e-01 | 8415 |
| DMF (men, deaths 1975 on) | M2: + 1940 person and household controls | Hazardous trades to 1940, kernel (per SD) | 0.164 | -0.11 to 0.43 | 2.35e-01 | 8415 |
| DMF (men, deaths 1975 on) | M3: + 1940 ED fixed effects | Hazardous trades to 1940, kernel (per SD) | -0.034 | -0.76 to 0.69 | 9.28e-01 | 8415 |
| DMF (men, deaths 1975 on) | M1: birth year (and sex) only | Hazardous trade within 500 m | -0.613 | -1.16 to -0.06 | 2.93e-02 | 8415 |
| DMF (men, deaths 1975 on) | M2: + 1940 person and household controls | Hazardous trade within 500 m | -0.210 | -0.76 to 0.34 | 4.52e-01 | 8415 |
| DMF (men, deaths 1975 on) | M3: + 1940 ED fixed effects | Hazardous trade within 500 m | 0.108 | -0.79 to 1.01 | 8.14e-01 | 8415 |
| DMF (men, deaths 1975 on) | M1: birth year (and sex) only | Industrial land within 250 m, 1937 (per 10 points) | -0.372 | -0.54 to -0.20 | 2.28e-05 | 8415 |
| DMF (men, deaths 1975 on) | M2: + 1940 person and household controls | Industrial land within 250 m, 1937 (per 10 points) | -0.228 | -0.39 to -0.07 | 5.92e-03 | 8415 |
| DMF (men, deaths 1975 on) | M3: + 1940 ED fixed effects | Industrial land within 250 m, 1937 (per 10 points) | -0.098 | -0.34 to 0.15 | 4.29e-01 | 8415 |
| DMF (men, deaths 1975 on) | M1: birth year (and sex) only | Placebo: commercial land within 250 m, 1937 (per 10 points) | -0.014 | -0.11 to 0.09 | 7.81e-01 | 8415 |
| DMF (men, deaths 1975 on) | M2: + 1940 person and household controls | Placebo: commercial land within 250 m, 1937 (per 10 points) | 0.079 | -0.03 to 0.18 | 1.37e-01 | 8415 |
| DMF (men, deaths 1975 on) | M3: + 1940 ED fixed effects | Placebo: commercial land within 250 m, 1937 (per 10 points) | 0.026 | -0.21 to 0.26 | 8.29e-01 | 8415 |
| DMF (men, deaths 1975 on) | M1: birth year (and sex) only | 1929 industrial district | -1.222 | -2.11 to -0.34 | 6.87e-03 | 8415 |
| DMF (men, deaths 1975 on) | M2: + 1940 person and household controls | 1929 industrial district | -0.623 | -1.49 to 0.25 | 1.61e-01 | 8415 |
| DMF (men, deaths 1975 on) | M1: birth year (and sex) only | Later (1965-2002) hazardous manufacturers on no inventory, kernel (per SD) | -0.293 | -0.63 to 0.04 | 8.96e-02 | 8415 |
| DMF (men, deaths 1975 on) | M2: + 1940 person and household controls | Later (1965-2002) hazardous manufacturers on no inventory, kernel (per SD) | 0.016 | -0.35 to 0.38 | 9.31e-01 | 8415 |
| DMF (men, deaths 1975 on) | M3: + 1940 ED fixed effects | Later (1965-2002) hazardous manufacturers on no inventory, kernel (per SD) | -0.020 | -1.02 to 0.98 | 9.68e-01 | 8415 |
| DMF (men, deaths 1975 on) | M1: birth year (and sex) only | Later (1965-2002) manufacturers on an inventory, kernel (per SD) | -0.502 | -0.82 to -0.18 | 2.03e-03 | 8415 |
| DMF (men, deaths 1975 on) | M2: + 1940 person and household controls | Later (1965-2002) manufacturers on an inventory, kernel (per SD) | -0.202 | -0.58 to 0.18 | 3.01e-01 | 8415 |
| DMF (men, deaths 1975 on) | M3: + 1940 ED fixed effects | Later (1965-2002) manufacturers on an inventory, kernel (per SD) | -0.356 | -1.16 to 0.45 | 3.84e-01 | 8415 |
| DMF (men, deaths 1975 on) | M1: birth year (and sex) only | HOLC grade D (vs A/B) | -1.336 | -2.08 to -0.59 | 4.61e-04 | 8415 |
| DMF (men, deaths 1975 on) | M2: + 1940 person and household controls | HOLC grade D (vs A/B) | -0.216 | -1.23 to 0.80 | 6.76e-01 | 8415 |
| DMF (men, deaths 1975 on) | M2 joint | Hazardous trades kernel, with industrial and commercial land | 0.195 | -0.10 to 0.49 | 2.02e-01 | 8415 |
| DMF (men, deaths 1975 on) | M2 joint | Industrial land, with hazardous trades and commercial land | -0.256 | -0.41 to -0.10 | 1.28e-03 | 8415 |

## Mean age at death, net of birth year and sex (groups of 20+)

| file | measure | group | n | adj_mean_age_at_death |
|---|---|---|---|---|
| DMF (men, deaths 1975 on) | 1929 zoning district | commercial | 380 | 79.84 |
| DMF (men, deaths 1975 on) | 1929 zoning district | industrial | 418 | 79.70 |
| DMF (men, deaths 1975 on) | 1929 zoning district | residence | 7617 | 80.95 |
| DMF (men, deaths 1975 on) | 1938 HOLC grade | A | 398 | 82.02 |
| DMF (men, deaths 1975 on) | 1938 HOLC grade | B | 1212 | 81.20 |
| DMF (men, deaths 1975 on) | 1938 HOLC grade | C | 3657 | 81.24 |
| DMF (men, deaths 1975 on) | 1938 HOLC grade | D | 2466 | 80.09 |
| DMF (men, deaths 1975 on) | 1938 HOLC grade | ungraded | 682 | 80.18 |
| DMF (men, deaths 1975 on) | Hazardous trades to 1940 | hazardous trade within 500 m | 2480 | 80.41 |
| DMF (men, deaths 1975 on) | Hazardous trades to 1940 | none within 500 m | 5935 | 81.01 |
| DMF (men, deaths 1975 on) | Industrial land 1937 | 10%+ industrial within 250 m | 793 | 79.34 |
| DMF (men, deaths 1975 on) | Industrial land 1937 | under 10% | 7622 | 80.99 |
| Numident (men and women, deaths 1988-2005) | 1929 zoning district | commercial | 548 | 81.56 |
| Numident (men and women, deaths 1988-2005) | 1929 zoning district | industrial | 742 | 81.80 |
| Numident (men and women, deaths 1988-2005) | 1929 zoning district | residence | 12101 | 81.95 |
| Numident (men and women, deaths 1988-2005) | 1938 HOLC grade | A | 612 | 81.94 |
| Numident (men and women, deaths 1988-2005) | 1938 HOLC grade | B | 2044 | 82.12 |
| Numident (men and women, deaths 1988-2005) | 1938 HOLC grade | C | 5813 | 82.01 |
| Numident (men and women, deaths 1988-2005) | 1938 HOLC grade | D | 3987 | 81.66 |
| Numident (men and women, deaths 1988-2005) | 1938 HOLC grade | ungraded | 935 | 82.08 |
| Numident (men and women, deaths 1988-2005) | Hazardous trades to 1940 | hazardous trade within 500 m | 3729 | 81.85 |
| Numident (men and women, deaths 1988-2005) | Hazardous trades to 1940 | none within 500 m | 9662 | 81.96 |
| Numident (men and women, deaths 1988-2005) | Industrial land 1937 | 10%+ industrial within 250 m | 1220 | 81.60 |
| Numident (men and women, deaths 1988-2005) | Industrial land 1937 | under 10% | 12171 | 81.96 |
