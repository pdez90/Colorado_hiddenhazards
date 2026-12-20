# Hedonic model: Denver residential sales and historical hazardous sites

153,713 arm's-length residential sales, 2015-2026. Effects are percentage differences in sale price (95% CI) relative to sales more than 800 m from any site of that kind.

## Models

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | -0.56 | -3.73 | 2.71 | 0.7340 | -0.0056 | 0.0165 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | -2.32 | -5.39 | 0.85 | 0.1520 | -0.0234 | 0.0163 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | -0.15 | -2.59 | 2.35 | 0.9060 | -0.0015 | 0.0126 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -2.63 | -6.20 | 1.07 | 0.1630 | -0.0267 | 0.0190 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -1.57 | -4.99 | 1.97 | 0.3810 | -0.0158 | 0.0180 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -1.41 | -3.73 | 0.97 | 0.2450 | -0.0142 | 0.0122 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 1.28 | -1.74 | 4.39 | 0.4120 | 0.0127 | 0.0154 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.82 | -0.74 | 4.44 | 0.1670 | 0.0180 | 0.0130 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.51 | -1.85 | 2.92 | 0.6750 | 0.0051 | 0.0121 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 0-200 m | -0.32 | -3.44 | 2.90 | 0.8450 | -0.0032 | 0.0162 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 200-400 m | -2.22 | -5.21 | 0.86 | 0.1590 | -0.0224 | 0.0158 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 400-800 m | -0.13 | -2.52 | 2.31 | 0.9150 | -0.0013 | 0.0123 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 0-200 m | -2.63 | -6.32 | 1.21 | 0.1790 | -0.0266 | 0.0197 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 200-400 m | -1.69 | -5.14 | 1.89 | 0.3530 | -0.0170 | 0.0183 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 400-800 m | -1.45 | -3.76 | 0.92 | 0.2310 | -0.0146 | 0.0121 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 0-200 m | 1.28 | -1.79 | 4.43 | 0.4200 | 0.0127 | 0.0157 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.74 | -0.78 | 4.32 | 0.1790 | 0.0173 | 0.0128 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.44 | -1.82 | 2.75 | 0.7060 | 0.0044 | 0.0116 | 153651 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | 0.52 | -2.94 | 4.11 | 0.7700 | 0.0052 | 0.0179 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | -1.08 | -4.31 | 2.26 | 0.5230 | -0.0109 | 0.0170 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | 0.83 | -1.60 | 3.33 | 0.5080 | 0.0083 | 0.0125 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -1.38 | -5.92 | 3.38 | 0.5640 | -0.0139 | 0.0240 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -1.71 | -5.79 | 2.54 | 0.4260 | -0.0173 | 0.0216 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -1.98 | -4.37 | 0.47 | 0.1140 | -0.0200 | 0.0126 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 4.19 | -1.44 | 10.14 | 0.1500 | 0.0410 | 0.0283 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 2.26 | -1.93 | 6.64 | 0.2960 | 0.0224 | 0.0214 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 1.97 | -1.67 | 5.74 | 0.2940 | 0.0195 | 0.0185 | 153682 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 0-200 m | -0.39 | -2.17 | 1.42 | 0.6710 | -0.0039 | 0.0092 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 200-400 m | -0.79 | -2.29 | 0.72 | 0.3040 | -0.0080 | 0.0077 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 400-800 m | -0.43 | -1.70 | 0.85 | 0.5090 | -0.0043 | 0.0065 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 0-200 m | -2.03 | -4.21 | 0.20 | 0.0762 | -0.0205 | 0.0115 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 200-400 m | -1.63 | -3.51 | 0.29 | 0.0983 | -0.0164 | 0.0099 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 400-800 m | -0.95 | -2.44 | 0.56 | 0.2190 | -0.0095 | 0.0077 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 0-200 m | 0.79 | -2.17 | 3.84 | 0.6050 | 0.0079 | 0.0152 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 200-400 m | 1.07 | -1.01 | 3.20 | 0.3170 | 0.0107 | 0.0106 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 400-800 m | 0.49 | -1.06 | 2.07 | 0.5380 | 0.0049 | 0.0079 | 90241 |
| M5 site counts within 400 m | All residential sales | Hidden (no current inventory) | per site within 400 m | -0.28 | -1.00 | 0.45 | 0.4500 | -0.0028 | 0.0037 | 153651 |
| M5 site counts within 400 m | All residential sales | Known (on a current inventory) | per site within 400 m | -0.21 | -0.53 | 0.12 | 0.2120 | -0.0021 | 0.0017 | 153651 |
| M5 site counts within 400 m | All residential sales | Pre-1960 hazardous trade | per site within 400 m | -0.06 | -0.61 | 0.48 | 0.8160 | -0.0006 | 0.0028 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden (no current inventory) | 0-400 m | -1.68 | -3.23 | -0.10 | 0.0385 | -0.0169 | 0.0081 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Known (on a current inventory) | 0-400 m | -0.70 | -2.90 | 1.54 | 0.5390 | -0.0070 | 0.0114 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Pre-1960 hazardous trade | 0-400 m | 1.25 | -0.02 | 2.53 | 0.0560 | 0.0124 | 0.0064 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden minus known | 0-400 m | -0.98 | -4.07 | 2.21 | 0.5410 | -0.0099 | 0.0162 | 153651 |

## Present-day controls (M2)

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M2 + present-day hazards | All residential sales | Present-day control | petro_100 | 0.63 | -1.23 | 2.51 | 0.51100 | 0.0062 | 0.0095 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | tri_500 | -2.09 | -7.02 | 3.09 | 0.42300 | -0.0212 | 0.0263 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | superfund | 2.52 | -13.49 | 21.50 | 0.77400 | 0.0249 | 0.0866 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | freeway_250 | -4.43 | -7.25 | -1.53 | 0.00344 | -0.0453 | 0.0153 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | zoned_ind | -1.95 | -7.12 | 3.51 | 0.47800 | -0.0197 | 0.0277 | 153651 |

## Sales by distance band

| kind | distance | sales | median_price | median_area | median_year_built | pct_condo |
|---|---|---|---|---|---|---|
| hidden | over 800 m | 59005 | 431276 | 1403 | 1982 | 21.4 |
| hidden | 0-200 m | 15334 | 500000 | 1235 | 1961 | 32.3 |
| hidden | 200-400 m | 29292 | 475000 | 1154 | 1960 | 28.1 |
| hidden | 400-800 m | 50082 | 480000 | 1218 | 1956 | 21.5 |
| known | over 800 m | 73541 | 445000 | 1380 | 1973 | 21.3 |
| known | 0-200 m | 14982 | 479000 | 1153 | 1966 | 38.9 |
| known | 200-400 m | 23978 | 480000 | 1131 | 1958 | 29.5 |
| known | 400-800 m | 41212 | 480000 | 1212 | 1955 | 19.5 |
| pre1960 | over 800 m | 107028 | 436800 | 1302 | 1972 | 20.6 |
| pre1960 | 0-200 m | 9426 | 511000 | 1143 | 1979 | 57.9 |
| pre1960 | 200-400 m | 14012 | 520000 | 1151 | 1952 | 33.5 |
| pre1960 | 400-800 m | 23247 | 535600 | 1211 | 1946 | 19.0 |
