# Hedonic model: Denver residential sales and historical hazardous sites

153,713 arm's-length residential sales, 2015-2026. Effects are percentage differences in sale price (95% CI) relative to sales more than 800 m from any site of that kind.

## Models

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | -0.63 | -3.77 | 2.61 | 0.7000 | -0.0063 | 0.0164 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | -2.23 | -5.24 | 0.88 | 0.1600 | -0.0226 | 0.0160 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | -0.12 | -2.51 | 2.33 | 0.9240 | -0.0012 | 0.0124 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -2.63 | -6.18 | 1.06 | 0.1620 | -0.0266 | 0.0190 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -1.57 | -4.98 | 1.96 | 0.3810 | -0.0158 | 0.0180 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -1.42 | -3.74 | 0.96 | 0.2410 | -0.0143 | 0.0122 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 1.24 | -1.77 | 4.35 | 0.4240 | 0.0124 | 0.0154 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.77 | -0.79 | 4.39 | 0.1790 | 0.0175 | 0.0130 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.45 | -1.93 | 2.88 | 0.7150 | 0.0045 | 0.0122 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 0-200 m | -0.38 | -3.47 | 2.81 | 0.8140 | -0.0038 | 0.0161 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 200-400 m | -2.13 | -5.07 | 0.90 | 0.1680 | -0.0215 | 0.0155 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 400-800 m | -0.09 | -2.43 | 2.29 | 0.9380 | -0.0009 | 0.0121 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 0-200 m | -2.63 | -6.31 | 1.19 | 0.1770 | -0.0266 | 0.0196 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 200-400 m | -1.68 | -5.13 | 1.89 | 0.3530 | -0.0170 | 0.0182 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 400-800 m | -1.46 | -3.77 | 0.91 | 0.2270 | -0.0147 | 0.0121 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 0-200 m | 1.24 | -1.82 | 4.39 | 0.4330 | 0.0123 | 0.0157 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.69 | -0.83 | 4.27 | 0.1920 | 0.0168 | 0.0128 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.37 | -1.90 | 2.70 | 0.7500 | 0.0037 | 0.0117 | 153651 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | 0.53 | -2.98 | 4.16 | 0.7720 | 0.0053 | 0.0181 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | -0.82 | -4.11 | 2.58 | 0.6330 | -0.0082 | 0.0172 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | 1.05 | -1.48 | 3.65 | 0.4210 | 0.0105 | 0.0130 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -1.40 | -5.93 | 3.36 | 0.5590 | -0.0141 | 0.0240 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -1.73 | -5.81 | 2.52 | 0.4200 | -0.0175 | 0.0216 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -2.00 | -4.38 | 0.44 | 0.1090 | -0.0202 | 0.0126 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 4.17 | -1.45 | 10.11 | 0.1510 | 0.0408 | 0.0283 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 2.22 | -1.98 | 6.60 | 0.3060 | 0.0220 | 0.0214 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 1.91 | -1.74 | 5.70 | 0.3100 | 0.0189 | 0.0186 | 153682 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 0-200 m | -0.49 | -2.28 | 1.33 | 0.5940 | -0.0049 | 0.0092 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 200-400 m | -0.81 | -2.27 | 0.67 | 0.2840 | -0.0081 | 0.0076 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 400-800 m | -0.39 | -1.61 | 0.84 | 0.5360 | -0.0039 | 0.0063 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 0-200 m | -2.02 | -4.20 | 0.20 | 0.0765 | -0.0204 | 0.0114 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 200-400 m | -1.62 | -3.50 | 0.29 | 0.0974 | -0.0164 | 0.0098 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 400-800 m | -0.96 | -2.43 | 0.54 | 0.2110 | -0.0096 | 0.0077 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 0-200 m | 0.80 | -2.15 | 3.84 | 0.6010 | 0.0079 | 0.0152 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 200-400 m | 1.08 | -1.00 | 3.20 | 0.3130 | 0.0107 | 0.0106 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 400-800 m | 0.49 | -1.06 | 2.06 | 0.5400 | 0.0049 | 0.0079 | 90241 |
| M5 site counts within 400 m | All residential sales | Hidden (no current inventory) | per site within 400 m | -0.29 | -1.01 | 0.44 | 0.4390 | -0.0029 | 0.0037 | 153651 |
| M5 site counts within 400 m | All residential sales | Known (on a current inventory) | per site within 400 m | -0.21 | -0.53 | 0.11 | 0.2060 | -0.0021 | 0.0017 | 153651 |
| M5 site counts within 400 m | All residential sales | Pre-1960 hazardous trade | per site within 400 m | -0.06 | -0.61 | 0.48 | 0.8160 | -0.0006 | 0.0028 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden (no current inventory) | 0-400 m | -1.67 | -3.21 | -0.10 | 0.0392 | -0.0168 | 0.0081 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Known (on a current inventory) | 0-400 m | -0.69 | -2.89 | 1.56 | 0.5450 | -0.0069 | 0.0114 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Pre-1960 hazardous trade | 0-400 m | 1.25 | -0.02 | 2.53 | 0.0549 | 0.0124 | 0.0064 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden minus known | 0-400 m | -0.98 | -4.08 | 2.22 | 0.5440 | -0.0099 | 0.0162 | 153651 |

## Present-day controls (M2)

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M2 + present-day hazards | All residential sales | Present-day control | petro_100 | 0.63 | -1.22 | 2.52 | 0.5060 | 0.0063 | 0.0095 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | tri_500 | -2.09 | -7.02 | 3.10 | 0.4240 | -0.0212 | 0.0264 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | superfund | 2.53 | -13.46 | 21.47 | 0.7730 | 0.0250 | 0.0865 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | freeway_250 | -4.42 | -7.24 | -1.52 | 0.0035 | -0.0452 | 0.0152 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | zoned_ind | -1.90 | -7.07 | 3.56 | 0.4880 | -0.0192 | 0.0276 | 153651 |

## Sales by distance band

| kind | distance | sales | median_price | median_area | median_year_built | pct_condo |
|---|---|---|---|---|---|---|
| hidden | over 800 m | 59952 | 430000 | 1396 | 1982 | 21.3 |
| hidden | 0-200 m | 14950 | 506000 | 1249 | 1962 | 31.4 |
| hidden | 200-400 m | 29057 | 475000 | 1156 | 1960 | 28.4 |
| hidden | 400-800 m | 49754 | 480000 | 1220 | 1956 | 21.9 |
| known | over 800 m | 73541 | 445000 | 1380 | 1973 | 21.3 |
| known | 0-200 m | 14982 | 479000 | 1153 | 1966 | 38.9 |
| known | 200-400 m | 23978 | 480000 | 1131 | 1958 | 29.5 |
| known | 400-800 m | 41212 | 480000 | 1212 | 1955 | 19.5 |
| pre1960 | over 800 m | 107028 | 436800 | 1302 | 1972 | 20.6 |
| pre1960 | 0-200 m | 9426 | 511000 | 1143 | 1979 | 57.9 |
| pre1960 | 200-400 m | 14012 | 520000 | 1151 | 1952 | 33.5 |
| pre1960 | 400-800 m | 23247 | 535600 | 1211 | 1946 | 19.0 |
