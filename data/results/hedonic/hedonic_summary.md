# Hedonic model: Denver residential sales and historical hazardous sites

153,713 arm's-length residential sales, 2015-2026. Effects are percentage differences in sale price (95% CI) relative to sales more than 800 m from any site of that kind.

## Models

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | 2.03 | -0.79 | 4.93 | 0.1620 | 0.0201 | 0.0143 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | 0.80 | -1.86 | 3.54 | 0.5600 | 0.0080 | 0.0137 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | 1.01 | -1.54 | 3.62 | 0.4420 | 0.0101 | 0.0130 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -3.27 | -6.65 | 0.24 | 0.0696 | -0.0332 | 0.0182 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -2.16 | -5.48 | 1.28 | 0.2180 | -0.0218 | 0.0176 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -1.71 | -4.06 | 0.70 | 0.1650 | -0.0172 | 0.0123 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 0.79 | -2.35 | 4.02 | 0.6280 | 0.0078 | 0.0161 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.43 | -1.15 | 4.08 | 0.2810 | 0.0142 | 0.0132 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.25 | -2.14 | 2.71 | 0.8390 | 0.0025 | 0.0123 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 0-200 m | 2.26 | -0.52 | 5.11 | 0.1140 | 0.0223 | 0.0140 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 200-400 m | 0.89 | -1.73 | 3.59 | 0.5090 | 0.0089 | 0.0135 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 400-800 m | 1.05 | -1.44 | 3.61 | 0.4130 | 0.0105 | 0.0128 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 0-200 m | -3.04 | -6.55 | 0.60 | 0.1030 | -0.0309 | 0.0188 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 200-400 m | -2.05 | -5.41 | 1.44 | 0.2480 | -0.0207 | 0.0178 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 400-800 m | -1.68 | -4.01 | 0.71 | 0.1700 | -0.0169 | 0.0122 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 0-200 m | 0.76 | -2.42 | 4.04 | 0.6440 | 0.0076 | 0.0164 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.32 | -1.24 | 3.94 | 0.3160 | 0.0131 | 0.0130 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.15 | -2.17 | 2.53 | 0.8990 | 0.0015 | 0.0120 | 153651 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | 1.62 | -1.65 | 5.00 | 0.3370 | 0.0161 | 0.0167 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | 0.66 | -2.45 | 3.87 | 0.6810 | 0.0066 | 0.0160 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | 1.15 | -1.67 | 4.05 | 0.4290 | 0.0114 | 0.0144 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -2.06 | -6.06 | 2.11 | 0.3300 | -0.0208 | 0.0213 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -1.95 | -5.81 | 2.06 | 0.3360 | -0.0197 | 0.0205 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -2.17 | -4.48 | 0.21 | 0.0754 | -0.0219 | 0.0122 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 4.06 | -1.78 | 10.26 | 0.1790 | 0.0398 | 0.0295 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 2.16 | -2.07 | 6.57 | 0.3230 | 0.0214 | 0.0216 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 1.92 | -1.75 | 5.72 | 0.3120 | 0.0190 | 0.0187 | 153682 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 0-200 m | 0.92 | -0.90 | 2.78 | 0.3250 | 0.0092 | 0.0093 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 200-400 m | 0.44 | -1.23 | 2.13 | 0.6100 | 0.0043 | 0.0085 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 400-800 m | 0.29 | -1.14 | 1.74 | 0.6910 | 0.0029 | 0.0073 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 0-200 m | -2.18 | -4.31 | -0.01 | 0.0512 | -0.0221 | 0.0112 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 200-400 m | -1.49 | -3.38 | 0.43 | 0.1290 | -0.0150 | 0.0099 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 400-800 m | -1.09 | -2.57 | 0.41 | 0.1570 | -0.0109 | 0.0077 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 0-200 m | 0.51 | -2.52 | 3.63 | 0.7470 | 0.0050 | 0.0156 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 200-400 m | 0.78 | -1.34 | 2.95 | 0.4740 | 0.0078 | 0.0109 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 400-800 m | 0.31 | -1.24 | 1.89 | 0.6980 | 0.0031 | 0.0080 | 90241 |
| M5 site counts within 400 m | All residential sales | Hidden (no current inventory) | per site within 400 m | 0.23 | -0.47 | 0.93 | 0.5270 | 0.0023 | 0.0036 | 153651 |
| M5 site counts within 400 m | All residential sales | Known (on a current inventory) | per site within 400 m | -0.24 | -0.54 | 0.07 | 0.1280 | -0.0024 | 0.0016 | 153651 |
| M5 site counts within 400 m | All residential sales | Pre-1960 hazardous trade | per site within 400 m | -0.09 | -0.61 | 0.43 | 0.7370 | -0.0009 | 0.0026 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden (no current inventory) | 0-400 m | 0.36 | -0.88 | 1.60 | 0.5730 | 0.0036 | 0.0063 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Known (on a current inventory) | 0-400 m | -0.89 | -2.95 | 1.20 | 0.4030 | -0.0090 | 0.0107 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Pre-1960 hazardous trade | 0-400 m | 1.02 | -0.29 | 2.35 | 0.1290 | 0.0102 | 0.0067 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden minus known | 0-400 m | 1.26 | -1.46 | 4.05 | 0.3670 | 0.0125 | 0.0139 | 153651 |

## Present-day controls (M2)

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M2 + present-day hazards | All residential sales | Present-day control | petro_100 | 0.62 | -1.23 | 2.50 | 0.5160 | 0.0062 | 0.0095 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | tri_500 | -2.29 | -7.28 | 2.97 | 0.3880 | -0.0232 | 0.0268 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | superfund | 2.95 | -12.99 | 21.82 | 0.7350 | 0.0291 | 0.0858 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | freeway_250 | -4.37 | -7.22 | -1.44 | 0.0043 | -0.0447 | 0.0154 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | zoned_ind | -1.77 | -6.90 | 3.64 | 0.5140 | -0.0179 | 0.0274 | 153651 |

## Sales by distance band

| kind | distance | sales | median_price | median_area | median_year_built | pct_condo |
|---|---|---|---|---|---|---|
| hidden | over 800 m | 51546 | 428500 | 1394.0 | 1982 | 22.5 |
| hidden | 0-200 m | 18021 | 500000 | 1233.0 | 1959 | 31.3 |
| hidden | 200-400 m | 33112 | 485000 | 1182.0 | 1960 | 27.2 |
| hidden | 400-800 m | 51034 | 470000 | 1235.5 | 1957 | 20.2 |
| known | over 800 m | 66611 | 440000 | 1391.0 | 1975 | 21.0 |
| known | 0-200 m | 17275 | 470000 | 1138.0 | 1961 | 40.2 |
| known | 200-400 m | 27007 | 479000 | 1131.0 | 1959 | 29.9 |
| known | 400-800 m | 42820 | 485000 | 1233.0 | 1955 | 17.6 |
| pre1960 | over 800 m | 107028 | 436800 | 1302.0 | 1972 | 20.6 |
| pre1960 | 0-200 m | 9426 | 511000 | 1143.0 | 1979 | 57.9 |
| pre1960 | 200-400 m | 14012 | 520000 | 1151.0 | 1952 | 33.5 |
| pre1960 | 400-800 m | 23247 | 535600 | 1211.0 | 1946 | 19.0 |
