# CenSoc: further analyses of Denver's 1940 residents

Years of age at death (95% CI) unless stated; OLS with birth-year fixed effects, 1940 controls, CenSoc weights, errors clustered by 1940 ED.

## 1. By age in 1940

| term | years | lo | hi | p | n | age_in_1940 | exposure | people |
|---|---|---|---|---|---|---|---|---|
| zone_ind | 0.160 | -1.473 | 1.794 | 0.848000 | 1562 | 0-14 in 1940 | 1929 industrial district | Men, deaths 1975-2020 (CenSoc-DMF) |
| ind10 | -0.164 | -0.488 | 0.159 | 0.320000 | 1562 | 0-14 in 1940 | Industrial land within 250 m, 1937 (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| haz_500 | -0.380 | -1.545 | 0.785 | 0.523000 | 1562 | 0-14 in 1940 | Hazardous trade within 500 m (to 1940) | Men, deaths 1975-2020 (CenSoc-DMF) |
| holc_D | -0.271 | -2.359 | 1.817 | 0.799000 | 1562 | 0-14 in 1940 | HOLC grade D (vs A/B) | Men, deaths 1975-2020 (CenSoc-DMF) |
| com10 | 0.146 | -0.071 | 0.364 | 0.187000 | 1562 | 0-14 in 1940 | Placebo: commercial land within 250 m (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| zone_ind | -1.124 | -2.605 | 0.357 | 0.137000 | 3189 | 15-29 in 1940 | 1929 industrial district | Men, deaths 1975-2020 (CenSoc-DMF) |
| ind10 | -0.475 | -0.708 | -0.243 | 0.000064 | 3189 | 15-29 in 1940 | Industrial land within 250 m, 1937 (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| haz_500 | -0.528 | -1.575 | 0.518 | 0.322000 | 3189 | 15-29 in 1940 | Hazardous trade within 500 m (to 1940) | Men, deaths 1975-2020 (CenSoc-DMF) |
| holc_D | 0.011 | -1.907 | 1.930 | 0.991000 | 3189 | 15-29 in 1940 | HOLC grade D (vs A/B) | Men, deaths 1975-2020 (CenSoc-DMF) |
| com10 | 0.068 | -0.121 | 0.257 | 0.479000 | 3189 | 15-29 in 1940 | Placebo: commercial land within 250 m (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| zone_ind | -0.835 | -1.893 | 0.223 | 0.122000 | 3664 | 30+ in 1940 | 1929 industrial district | Men, deaths 1975-2020 (CenSoc-DMF) |
| ind10 | 0.054 | -0.135 | 0.243 | 0.575000 | 3664 | 30+ in 1940 | Industrial land within 250 m, 1937 (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| haz_500 | 0.210 | -0.344 | 0.764 | 0.458000 | 3664 | 30+ in 1940 | Hazardous trade within 500 m (to 1940) | Men, deaths 1975-2020 (CenSoc-DMF) |
| holc_D | -0.396 | -1.266 | 0.473 | 0.371000 | 3664 | 30+ in 1940 | HOLC grade D (vs A/B) | Men, deaths 1975-2020 (CenSoc-DMF) |
| com10 | 0.024 | -0.085 | 0.133 | 0.660000 | 3664 | 30+ in 1940 | Placebo: commercial land within 250 m (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| zone_ind | -0.018 | -0.429 | 0.394 | 0.933000 | 3332 | 0-14 in 1940 | 1929 industrial district | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| ind10 | -0.022 | -0.124 | 0.079 | 0.667000 | 3332 | 0-14 in 1940 | Industrial land within 250 m, 1937 (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| haz_500 | 0.011 | -0.258 | 0.281 | 0.935000 | 3332 | 0-14 in 1940 | Hazardous trade within 500 m (to 1940) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| holc_D | -0.309 | -0.864 | 0.247 | 0.276000 | 3332 | 0-14 in 1940 | HOLC grade D (vs A/B) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| com10 | 0.000 | -0.068 | 0.068 | 1.000000 | 3332 | 0-14 in 1940 | Placebo: commercial land within 250 m (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| zone_ind | 0.197 | -0.379 | 0.774 | 0.503000 | 8211 | 15-29 in 1940 | 1929 industrial district | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| ind10 | -0.095 | -0.217 | 0.027 | 0.126000 | 8211 | 15-29 in 1940 | Industrial land within 250 m, 1937 (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| haz_500 | 0.003 | -0.304 | 0.311 | 0.983000 | 8211 | 15-29 in 1940 | Hazardous trade within 500 m (to 1940) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| holc_D | -0.466 | -0.899 | -0.033 | 0.035100 | 8211 | 15-29 in 1940 | HOLC grade D (vs A/B) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| com10 | 0.012 | -0.040 | 0.064 | 0.651000 | 8211 | 15-29 in 1940 | Placebo: commercial land within 250 m (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| zone_ind | -0.499 | -1.602 | 0.605 | 0.376000 | 1848 | 30+ in 1940 | 1929 industrial district | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| ind10 | 0.138 | -0.139 | 0.415 | 0.329000 | 1848 | 30+ in 1940 | Industrial land within 250 m, 1937 (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| haz_500 | 0.043 | -0.464 | 0.551 | 0.867000 | 1848 | 30+ in 1940 | Hazardous trade within 500 m (to 1940) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| holc_D | 0.117 | -0.712 | 0.947 | 0.782000 | 1848 | 30+ in 1940 | HOLC grade D (vs A/B) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| com10 | 0.026 | -0.068 | 0.119 | 0.592000 | 1848 | 30+ in 1940 | Placebo: commercial land within 250 m (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |

## 2. Stayers and leavers (Numident)

| group | people | pct_died_denver_metro | pct_died_denver_county | pct_died_colorado |
|---|---|---|---|---|
| other 1940 addresses | 10756 | 52.9 | 27.0 | 60.8 |
| 1940 address in a 1929 industrial district | 682 | 56.1 | 26.9 | 63.3 |
| 10%+ industrial land within 250 m | 726 | 53.5 | 23.1 | 60.9 |

| exposure | analysis | years | lo | hi | p | n | term |
|---|---|---|---|---|---|---|---|
| 1929 industrial district | Died in the Denver metro (percentage points) | 0.460 | -4.130 | 5.040 | 0.8450 | 12164 |  |
| Industrial land within 250 m, 1937 (per 10 points) | Died in the Denver metro (percentage points) | -0.530 | -1.380 | 0.310 | 0.2170 | 12164 |  |
| Hazardous trade within 500 m (to 1940) | Died in the Denver metro (percentage points) | 0.200 | -2.530 | 2.920 | 0.8860 | 12164 |  |
| HOLC grade D (vs A/B) | Died in the Denver metro (percentage points) | 4.520 | -0.070 | 9.100 | 0.0536 | 12164 |  |
| Placebo: commercial land within 250 m (per 10 points) | Died in the Denver metro (percentage points) | -0.440 | -1.040 | 0.160 | 0.1500 | 12164 |  |
| 1929 industrial district | Age at death, people who died in the Denver metro | -0.001 | -0.604 | 0.603 | 0.9980 | 6265 | zone_ind |
| Industrial land within 250 m, 1937 (per 10 points) | Age at death, people who died in the Denver metro | 0.027 | -0.064 | 0.119 | 0.5620 | 6265 | ind10 |
| Hazardous trade within 500 m (to 1940) | Age at death, people who died in the Denver metro | 0.182 | -0.175 | 0.539 | 0.3180 | 6265 | haz_500 |
| HOLC grade D (vs A/B) | Age at death, people who died in the Denver metro | -0.250 | -0.793 | 0.294 | 0.3670 | 6265 | holc_D |
| Placebo: commercial land within 250 m (per 10 points) | Age at death, people who died in the Denver metro | 0.011 | -0.061 | 0.083 | 0.7600 | 6265 | com10 |
| 1929 industrial district | Age at death, people who died elsewhere | -0.078 | -0.740 | 0.584 | 0.8170 | 5899 | zone_ind |
| Industrial land within 250 m, 1937 (per 10 points) | Age at death, people who died elsewhere | -0.080 | -0.250 | 0.090 | 0.3590 | 5899 | ind10 |
| Hazardous trade within 500 m (to 1940) | Age at death, people who died elsewhere | -0.202 | -0.554 | 0.149 | 0.2590 | 5899 | haz_500 |
| HOLC grade D (vs A/B) | Age at death, people who died elsewhere | 0.131 | -0.512 | 0.774 | 0.6890 | 5899 | holc_D |
| Placebo: commercial land within 250 m (per 10 points) | Age at death, people who died elsewhere | -0.014 | -0.080 | 0.051 | 0.6690 | 5899 | com10 |

## 3. Work and home

| term | years | lo | hi | p | n | analysis | model | people |
|---|---|---|---|---|---|---|---|---|
| own job: hazardous industry | 0.220 | -0.588 | 1.027 | 0.59400 | 5744 | Own job in a hazardous industry (men in the 1940 labour force) | job only | Men, deaths 1975-2020 (CenSoc-DMF) |
| own job: manufacturing | -0.290 | -0.915 | 0.335 | 0.36400 | 5744 | Own job in manufacturing (men in the 1940 labour force) | job only | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1929 industrial district | -0.704 | -1.747 | 0.340 | 0.18600 | 5744 | Men in the 1940 labour force: address and own job together | zone_ind | Men, deaths 1975-2020 (CenSoc-DMF) |
| own job: hazardous industry | 0.231 | -0.572 | 1.034 | 0.57300 | 5744 | Men in the 1940 labour force: address and own job together | zone_ind | Men, deaths 1975-2020 (CenSoc-DMF) |
| industrial land within 250 m (per 10 points) | -0.229 | -0.437 | -0.020 | 0.03180 | 5744 | Men in the 1940 labour force: address and own job together | ind10 | Men, deaths 1975-2020 (CenSoc-DMF) |
| own job: hazardous industry | 0.261 | -0.549 | 1.071 | 0.52700 | 5744 | Men in the 1940 labour force: address and own job together | ind10 | Men, deaths 1975-2020 (CenSoc-DMF) |
| hazardous trade within 500 m | -0.567 | -1.086 | -0.048 | 0.03230 | 5744 | Men in the 1940 labour force: address and own job together | haz_500 | Men, deaths 1975-2020 (CenSoc-DMF) |
| own job: hazardous industry | 0.222 | -0.588 | 1.033 | 0.59100 | 5744 | Men in the 1940 labour force: address and own job together | haz_500 | Men, deaths 1975-2020 (CenSoc-DMF) |
| head's job: hazardous industry | -0.566 | -1.402 | 0.269 | 0.18400 | 8415 | Household head in a hazardous industry (everyone) | job only | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1929 industrial district | -0.591 | -1.455 | 0.274 | 0.18000 | 8415 | Everyone: address and household head's job together | zone_ind | Men, deaths 1975-2020 (CenSoc-DMF) |
| head's job: hazardous industry | -0.542 | -1.378 | 0.293 | 0.20400 | 8415 | Everyone: address and household head's job together | zone_ind | Men, deaths 1975-2020 (CenSoc-DMF) |
| industrial land within 250 m (per 10 points) | -0.219 | -0.382 | -0.057 | 0.00827 | 8415 | Everyone: address and household head's job together | ind10 | Men, deaths 1975-2020 (CenSoc-DMF) |
| head's job: hazardous industry | -0.484 | -1.324 | 0.356 | 0.25900 | 8415 | Everyone: address and household head's job together | ind10 | Men, deaths 1975-2020 (CenSoc-DMF) |
| hazardous trade within 500 m | -0.197 | -0.744 | 0.349 | 0.47900 | 8415 | Everyone: address and household head's job together | haz_500 | Men, deaths 1975-2020 (CenSoc-DMF) |
| head's job: hazardous industry | -0.554 | -1.393 | 0.286 | 0.19600 | 8415 | Everyone: address and household head's job together | haz_500 | Men, deaths 1975-2020 (CenSoc-DMF) |
| own job: hazardous industry | 0.265 | -0.500 | 1.029 | 0.49700 | 2798 | Own job in a hazardous industry (men in the 1940 labour force) | job only | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| own job: manufacturing | 0.258 | -0.290 | 0.806 | 0.35700 | 2798 | Own job in manufacturing (men in the 1940 labour force) | job only | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| 1929 industrial district | -0.446 | -1.689 | 0.796 | 0.48200 | 2798 | Men in the 1940 labour force: address and own job together | zone_ind | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| own job: hazardous industry | 0.273 | -0.491 | 1.036 | 0.48400 | 2798 | Men in the 1940 labour force: address and own job together | zone_ind | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| industrial land within 250 m (per 10 points) | -0.051 | -0.286 | 0.185 | 0.67400 | 2798 | Men in the 1940 labour force: address and own job together | ind10 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| own job: hazardous industry | 0.276 | -0.483 | 1.035 | 0.47600 | 2798 | Men in the 1940 labour force: address and own job together | ind10 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| hazardous trade within 500 m | 0.210 | -0.272 | 0.691 | 0.39300 | 2798 | Men in the 1940 labour force: address and own job together | haz_500 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| own job: hazardous industry | 0.272 | -0.488 | 1.033 | 0.48200 | 2798 | Men in the 1940 labour force: address and own job together | haz_500 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| head's job: hazardous industry | -0.078 | -0.408 | 0.253 | 0.64400 | 13391 | Household head in a hazardous industry (everyone) | job only | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| 1929 industrial district | 0.021 | -0.425 | 0.466 | 0.92700 | 13391 | Everyone: address and household head's job together | zone_ind | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| head's job: hazardous industry | -0.078 | -0.409 | 0.253 | 0.64300 | 13391 | Everyone: address and household head's job together | zone_ind | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| industrial land within 250 m (per 10 points) | -0.014 | -0.103 | 0.075 | 0.76400 | 13391 | Everyone: address and household head's job together | ind10 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| head's job: hazardous industry | -0.076 | -0.406 | 0.254 | 0.65200 | 13391 | Everyone: address and household head's job together | ind10 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| hazardous trade within 500 m | 0.004 | -0.225 | 0.232 | 0.97500 | 13391 | Everyone: address and household head's job together | haz_500 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| head's job: hazardous industry | -0.078 | -0.408 | 0.253 | 0.64400 | 13391 | Everyone: address and household head's job together | haz_500 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |

## 4. Groups

| term | years | lo | hi | p | n | group | exposure | people |
|---|---|---|---|---|---|---|---|---|
| zone_ind | -0.824 | -3.065 | 1.416 | 0.47100 | 310 | Hispanic | 1929 industrial district | Men, deaths 1975-2020 (CenSoc-DMF) |
| ind10 | -0.310 | -0.690 | 0.070 | 0.11100 | 310 | Hispanic | Industrial land within 250 m, 1937 (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| haz_500 | -0.933 | -3.186 | 1.320 | 0.41800 | 310 | Hispanic | Hazardous trade within 500 m (to 1940) | Men, deaths 1975-2020 (CenSoc-DMF) |
| holc_D | -0.820 | -7.890 | 6.250 | 0.82000 | 310 | Hispanic | HOLC grade D (vs A/B) | Men, deaths 1975-2020 (CenSoc-DMF) |
| com10 | 0.371 | 0.077 | 0.664 | 0.01390 | 310 | Hispanic | Placebo: commercial land within 250 m (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| zone_ind | -0.669 | -1.536 | 0.197 | 0.13000 | 7992 | White, not Hispanic | 1929 industrial district | Men, deaths 1975-2020 (CenSoc-DMF) |
| ind10 | -0.251 | -0.428 | -0.074 | 0.00543 | 7992 | White, not Hispanic | Industrial land within 250 m, 1937 (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| haz_500 | -0.222 | -0.773 | 0.328 | 0.42900 | 7992 | White, not Hispanic | Hazardous trade within 500 m (to 1940) | Men, deaths 1975-2020 (CenSoc-DMF) |
| holc_D | -0.091 | -1.123 | 0.942 | 0.86400 | 7992 | White, not Hispanic | HOLC grade D (vs A/B) | Men, deaths 1975-2020 (CenSoc-DMF) |
| com10 | 0.041 | -0.059 | 0.141 | 0.41800 | 7992 | White, not Hispanic | Placebo: commercial land within 250 m (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| zone_ind | -0.322 | -1.494 | 0.849 | 0.59000 | 4524 | Renting household | 1929 industrial district | Men, deaths 1975-2020 (CenSoc-DMF) |
| ind10 | -0.253 | -0.456 | -0.050 | 0.01460 | 4524 | Renting household | Industrial land within 250 m, 1937 (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| haz_500 | -0.064 | -0.669 | 0.542 | 0.83700 | 4524 | Renting household | Hazardous trade within 500 m (to 1940) | Men, deaths 1975-2020 (CenSoc-DMF) |
| holc_D | -0.145 | -1.396 | 1.107 | 0.82100 | 4524 | Renting household | HOLC grade D (vs A/B) | Men, deaths 1975-2020 (CenSoc-DMF) |
| com10 | 0.079 | -0.034 | 0.193 | 0.17200 | 4524 | Renting household | Placebo: commercial land within 250 m (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| zone_ind | -1.168 | -2.488 | 0.151 | 0.08280 | 3891 | Owner household | 1929 industrial district | Men, deaths 1975-2020 (CenSoc-DMF) |
| ind10 | -0.198 | -0.434 | 0.037 | 0.09910 | 3891 | Owner household | Industrial land within 250 m, 1937 (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| haz_500 | -0.582 | -1.498 | 0.335 | 0.21400 | 3891 | Owner household | Hazardous trade within 500 m (to 1940) | Men, deaths 1975-2020 (CenSoc-DMF) |
| holc_D | -0.094 | -1.680 | 1.492 | 0.90800 | 3891 | Owner household | HOLC grade D (vs A/B) | Men, deaths 1975-2020 (CenSoc-DMF) |
| com10 | 0.007 | -0.204 | 0.217 | 0.95200 | 3891 | Owner household | Placebo: commercial land within 250 m (per 10 points) | Men, deaths 1975-2020 (CenSoc-DMF) |
| zone_ind | 0.679 | -0.665 | 2.022 | 0.32300 | 475 | Hispanic | 1929 industrial district | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| ind10 | 0.067 | -0.179 | 0.312 | 0.59500 | 475 | Hispanic | Industrial land within 250 m, 1937 (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| haz_500 | -0.212 | -1.339 | 0.915 | 0.71200 | 475 | Hispanic | Hazardous trade within 500 m (to 1940) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| holc_D | -0.824 | -6.194 | 4.546 | 0.76400 | 475 | Hispanic | HOLC grade D (vs A/B) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| com10 | 0.027 | -0.226 | 0.280 | 0.83500 | 475 | Hispanic | Placebo: commercial land within 250 m (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| zone_ind | -0.123 | -0.633 | 0.387 | 0.63700 | 12703 | White, not Hispanic | 1929 industrial district | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| ind10 | -0.035 | -0.135 | 0.064 | 0.48800 | 12703 | White, not Hispanic | Industrial land within 250 m, 1937 (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| haz_500 | 0.007 | -0.223 | 0.237 | 0.95100 | 12703 | White, not Hispanic | Hazardous trade within 500 m (to 1940) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| holc_D | -0.218 | -0.584 | 0.148 | 0.24200 | 12703 | White, not Hispanic | HOLC grade D (vs A/B) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| com10 | 0.002 | -0.040 | 0.044 | 0.93200 | 12703 | White, not Hispanic | Placebo: commercial land within 250 m (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| zone_ind | 0.040 | -0.484 | 0.564 | 0.88100 | 7366 | Renting household | 1929 industrial district | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| ind10 | -0.018 | -0.133 | 0.097 | 0.76200 | 7366 | Renting household | Industrial land within 250 m, 1937 (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| haz_500 | -0.019 | -0.303 | 0.265 | 0.89700 | 7366 | Renting household | Hazardous trade within 500 m (to 1940) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| holc_D | 0.020 | -0.459 | 0.500 | 0.93400 | 7366 | Renting household | HOLC grade D (vs A/B) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| com10 | 0.011 | -0.035 | 0.058 | 0.63800 | 7366 | Renting household | Placebo: commercial land within 250 m (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| zone_ind | 0.009 | -0.732 | 0.749 | 0.98100 | 6025 | Owner household | 1929 industrial district | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| ind10 | 0.003 | -0.136 | 0.142 | 0.96700 | 6025 | Owner household | Industrial land within 250 m, 1937 (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| haz_500 | -0.021 | -0.425 | 0.383 | 0.91900 | 6025 | Owner household | Hazardous trade within 500 m (to 1940) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| holc_D | -0.397 | -0.998 | 0.204 | 0.19600 | 6025 | Owner household | HOLC grade D (vs A/B) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| com10 | 0.030 | -0.077 | 0.136 | 0.58500 | 6025 | Owner household | Placebo: commercial land within 250 m (per 10 points) | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |

## 5. Who is linked (share of 1940 residents with a death record in the window)

| grp | people | n_1940 | pct_linked_dmf | pct_linked_numident |
|---|---|---|---|---|
| other addresses | Men aged 0-50 in 1940 | 76699 | 10.75 | 7.92 |
| 1929 industrial district | Men aged 0-50 in 1940 | 5428 | 8.92 | 8.01 |
| 10%+ industrial land within 250 m | Men aged 0-50 in 1940 | 6011 | 10.68 | 7.65 |
| other addresses | Women aged 0-50 in 1940 | 83950 |  | 8.14 |
| 1929 industrial district | Women aged 0-50 in 1940 | 5403 |  | 8.14 |
| 10%+ industrial land within 250 m | Women aged 0-50 in 1940 | 6031 |  | 7.31 |
| HOLC C | Everyone aged 0-50 in 1940 | 77761 |  | 8.07 |
| HOLC ungraded | Everyone aged 0-50 in 1940 | 15140 |  | 7.10 |
| HOLC B | Everyone aged 0-50 in 1940 | 26762 |  | 8.13 |
| HOLC D | Everyone aged 0-50 in 1940 | 55758 |  | 8.05 |
| HOLC A | Everyone aged 0-50 in 1940 | 8101 |  | 8.31 |

| outcome | term | pct_points | lo | hi | p | n |
|---|---|---|---|---|---|---|
| linked_dmf | zone_ind | -1.371 | -2.549 | -0.193 | 0.022500 | 88138 |
| linked_dmf | ind10 | 0.155 | -0.176 | 0.487 | 0.359000 | 88138 |
| linked_dmf | haz_500 | -0.421 | -1.144 | 0.302 | 0.254000 | 88138 |
| linked_num | zone_ind | 0.187 | -0.724 | 1.098 | 0.688000 | 183522 |
| linked_num | ind10 | 0.034 | -0.158 | 0.226 | 0.731000 | 183522 |
| linked_num | haz_500 | -0.893 | -1.352 | -0.434 | 0.000139 | 183522 |

## 6. Gompertz hazard ratios (and change in life expectancy at 65, years)

| people | window | exposure | hr | hr_lower | hr_upper | converged | n | e65_years | e65_lower | e65_upper |
|---|---|---|---|---|---|---|---|---|---|---|
| Men, deaths 1975-2020 (CenSoc-DMF) | 1975-2005 | 1929 industrial district | 1.053 | 0.896 | 1.238 | TRUE | 6973 | -0.38 | -1.55 | 0.83 |
| Men, deaths 1975-2020 (CenSoc-DMF) | 1975-2005 | Industrial land within 250 m, 1937 (per 10 points) | 0.999 | 0.968 | 1.031 | TRUE | 6973 | 0.01 | -0.22 | 0.24 |
| Men, deaths 1975-2020 (CenSoc-DMF) | 1975-2005 | Hazardous trade within 500 m (to 1940) | 0.998 | 0.923 | 1.079 | TRUE | 6973 | 0.02 | -0.56 | 0.60 |
| Men, deaths 1975-2020 (CenSoc-DMF) | 1975-2005 | HOLC grade D (vs A/B) | 1.066 | 0.931 | 1.220 | TRUE | 6973 | -0.47 | -1.44 | 0.54 |
| Men, deaths 1975-2020 (CenSoc-DMF) | 1975-2005 | Placebo: commercial land within 250 m (per 10 points) | 1.007 | 0.992 | 1.023 | TRUE | 6973 | -0.05 | -0.17 | 0.06 |
| Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) | 1988-2005 | 1929 industrial district | 1.151 | 0.971 | 1.365 | TRUE | 13391 | -1.00 | -2.17 | 0.22 |
| Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) | 1988-2005 | Industrial land within 250 m, 1937 (per 10 points) | 1.017 | 0.980 | 1.055 | TRUE | 13391 | -0.12 | -0.38 | 0.15 |
| Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) | 1988-2005 | Hazardous trade within 500 m (to 1940) | 0.995 | 0.913 | 1.085 | TRUE | 13391 | 0.03 | -0.58 | 0.66 |
| Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) | 1988-2005 | HOLC grade D (vs A/B) | 0.953 | 0.823 | 1.103 | TRUE | 13391 | 0.34 | -0.67 | 1.39 |
| Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) | 1988-2005 | Placebo: commercial land within 250 m (per 10 points) | 0.991 | 0.973 | 1.008 | TRUE | 13391 | 0.07 | -0.06 | 0.20 |

## 7. Highways and displacement

| address | residents_1940 | pct_hispanic | pct_black | pct_foreign_born | pct_owner |
|---|---|---|---|---|---|
| elsewhere | 197497 | 3.8 | 2.8 | 7.4 | 46.2 |
| 75-500 m from a later freeway | 31938 | 4.7 | 0.2 | 9.8 | 50.0 |
| in a later freeway's path (within 75 m) | 3112 | 15.3 | 0.4 | 10.3 | 45.4 |
| on land cleared by 1977 (USGS) | 3843 | 2.8 | 3.0 | 10.0 | 46.4 |

| term | ed_fixed_effects | years | lo | hi | p | n | n_exposed | people |
|---|---|---|---|---|---|---|---|---|
| 1940 address in a later freeway's path (within 75 m) | FALSE | -0.164 | -1.559 | 1.231 | 0.818 | 8415 | 143 | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1940 address in a later freeway's path (within 75 m) | TRUE | -0.010 | -1.163 | 1.144 | 0.987 | 8415 | 143 | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1940 address 75-500 m from a later freeway (traffic, not cleared) | FALSE | -0.127 | -0.719 | 0.465 | 0.673 | 8415 | 1313 | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1940 address 75-500 m from a later freeway (traffic, not cleared) | TRUE | 0.487 | -0.349 | 1.323 | 0.253 | 8415 | 1313 | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1940 address on residential land cleared by 1977 | FALSE | -0.866 | -1.982 | 0.251 | 0.129 | 8415 | 156 | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1940 address on residential land cleared by 1977 | TRUE | -0.911 | -2.401 | 0.580 | 0.231 | 8415 | 156 | Men, deaths 1975-2020 (CenSoc-DMF) |
| in a freeway's path or cleared | FALSE | -0.700 | -1.626 | 0.226 | 0.139 | 8415 | 285 | Men, deaths 1975-2020 (CenSoc-DMF) |
| in a freeway's path or cleared | TRUE | -0.666 | -1.645 | 0.313 | 0.183 | 8415 | 285 | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1940 address within 100 m of a major road open in 1940 | FALSE | 1.338 | -0.801 | 3.477 | 0.220 | 8415 | 232 | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1940 address within 100 m of a major road open in 1940 | TRUE | 1.671 | -0.453 | 3.795 | 0.123 | 8415 | 232 | Men, deaths 1975-2020 (CenSoc-DMF) |
| 1940 address in a later freeway's path (within 75 m) | FALSE | -0.152 | -0.915 | 0.612 | 0.697 | 13391 | 211 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| 1940 address in a later freeway's path (within 75 m) | TRUE | 0.080 | -0.676 | 0.836 | 0.836 | 13391 | 211 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| 1940 address 75-500 m from a later freeway (traffic, not cleared) | FALSE | 0.109 | -0.178 | 0.396 | 0.456 | 13391 | 2058 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| 1940 address 75-500 m from a later freeway (traffic, not cleared) | TRUE | -0.054 | -0.458 | 0.351 | 0.794 | 13391 | 2058 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| 1940 address on residential land cleared by 1977 | FALSE | -0.400 | -1.189 | 0.390 | 0.321 | 13391 | 259 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| 1940 address on residential land cleared by 1977 | TRUE | -0.564 | -1.464 | 0.335 | 0.219 | 13391 | 259 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| in a freeway's path or cleared | FALSE | -0.359 | -0.908 | 0.189 | 0.199 | 13391 | 449 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| in a freeway's path or cleared | TRUE | -0.357 | -0.962 | 0.248 | 0.248 | 13391 | 449 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| 1940 address within 100 m of a major road open in 1940 | FALSE | -0.158 | -0.602 | 0.285 | 0.485 | 13391 | 321 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
| 1940 address within 100 m of a major road open in 1940 | TRUE | 0.118 | -0.692 | 0.929 | 0.775 | 13391 | 321 | Men and women, deaths at 65+ 1988-2005 (CenSoc-Numident) |
