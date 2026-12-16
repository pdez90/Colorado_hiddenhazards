# Hedonic model: Denver residential sales and historical hazardous sites

153,713 arm's-length residential sales, 2015-2026. Effects are percentage differences in sale price (95% CI) relative to sales more than 800 m from any site of that kind.

## Models

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | 1.62 | -1.25 | 4.57 | 0.2740 | 0.0160 | 0.0146 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | 0.34 | -2.34 | 3.08 | 0.8080 | 0.0034 | 0.0138 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | 0.56 | -1.95 | 3.14 | 0.6660 | 0.0056 | 0.0129 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -3.23 | -6.62 | 0.29 | 0.0737 | -0.0328 | 0.0182 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -2.09 | -5.44 | 1.38 | 0.2360 | -0.0211 | 0.0177 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -1.63 | -3.99 | 0.78 | 0.1850 | -0.0165 | 0.0124 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 0.79 | -2.35 | 4.02 | 0.6280 | 0.0078 | 0.0161 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.44 | -1.13 | 4.09 | 0.2770 | 0.0143 | 0.0131 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.26 | -2.13 | 2.71 | 0.8310 | 0.0026 | 0.0123 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 0-200 m | 1.89 | -0.94 | 4.79 | 0.1940 | 0.0187 | 0.0143 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 200-400 m | 0.44 | -2.20 | 3.15 | 0.7470 | 0.0044 | 0.0136 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 400-800 m | 0.60 | -1.85 | 3.12 | 0.6340 | 0.0060 | 0.0126 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 0-200 m | -3.01 | -6.53 | 0.64 | 0.1070 | -0.0306 | 0.0189 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 200-400 m | -1.98 | -5.37 | 1.53 | 0.2680 | -0.0200 | 0.0180 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 400-800 m | -1.60 | -3.94 | 0.79 | 0.1900 | -0.0162 | 0.0123 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 0-200 m | 0.75 | -2.43 | 4.03 | 0.6480 | 0.0075 | 0.0164 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.33 | -1.22 | 3.95 | 0.3110 | 0.0132 | 0.0130 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.17 | -2.15 | 2.54 | 0.8890 | 0.0017 | 0.0119 | 153651 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | 1.32 | -2.03 | 4.77 | 0.4460 | 0.0131 | 0.0171 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | 0.27 | -2.86 | 3.51 | 0.8670 | 0.0027 | 0.0162 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | 0.73 | -2.09 | 3.63 | 0.6170 | 0.0073 | 0.0145 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -2.09 | -6.08 | 2.08 | 0.3230 | -0.0211 | 0.0213 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -1.95 | -5.82 | 2.08 | 0.3400 | -0.0197 | 0.0206 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -2.15 | -4.48 | 0.23 | 0.0781 | -0.0218 | 0.0123 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 4.05 | -1.81 | 10.25 | 0.1810 | 0.0397 | 0.0295 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 2.16 | -2.08 | 6.57 | 0.3250 | 0.0213 | 0.0216 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 1.91 | -1.75 | 5.71 | 0.3120 | 0.0190 | 0.0187 | 153682 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 0-200 m | 0.60 | -1.20 | 2.43 | 0.5160 | 0.0060 | 0.0092 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 200-400 m | 0.11 | -1.53 | 1.77 | 0.8980 | 0.0011 | 0.0084 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 400-800 m | 0.06 | -1.35 | 1.48 | 0.9350 | 0.0006 | 0.0072 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 0-200 m | -2.12 | -4.25 | 0.05 | 0.0572 | -0.0215 | 0.0112 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 200-400 m | -1.41 | -3.30 | 0.51 | 0.1500 | -0.0142 | 0.0098 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 400-800 m | -1.01 | -2.48 | 0.48 | 0.1860 | -0.0102 | 0.0076 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 0-200 m | 0.52 | -2.50 | 3.63 | 0.7400 | 0.0052 | 0.0156 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 200-400 m | 0.80 | -1.32 | 2.96 | 0.4630 | 0.0080 | 0.0108 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 400-800 m | 0.32 | -1.23 | 1.90 | 0.6840 | 0.0032 | 0.0080 | 90241 |
| M5 site counts within 400 m | All residential sales | Hidden (no current inventory) | per site within 400 m | 0.12 | -0.59 | 0.83 | 0.7400 | 0.0012 | 0.0036 | 153651 |
| M5 site counts within 400 m | All residential sales | Known (on a current inventory) | per site within 400 m | -0.21 | -0.52 | 0.11 | 0.1930 | -0.0021 | 0.0016 | 153651 |
| M5 site counts within 400 m | All residential sales | Pre-1960 hazardous trade | per site within 400 m | -0.09 | -0.61 | 0.44 | 0.7430 | -0.0009 | 0.0027 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden (no current inventory) | 0-400 m | 0.27 | -0.97 | 1.54 | 0.6680 | 0.0027 | 0.0064 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Known (on a current inventory) | 0-400 m | -0.88 | -2.92 | 1.22 | 0.4100 | -0.0088 | 0.0107 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Pre-1960 hazardous trade | 0-400 m | 1.02 | -0.28 | 2.35 | 0.1280 | 0.0102 | 0.0066 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden minus known | 0-400 m | 1.16 | -1.55 | 3.94 | 0.4040 | 0.0115 | 0.0138 | 153651 |

## Present-day controls (M2)

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M2 + present-day hazards | All residential sales | Present-day control | petro_100 | 0.63 | -1.23 | 2.51 | 0.51200 | 0.0062 | 0.0095 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | tri_500 | -2.27 | -7.25 | 2.96 | 0.38900 | -0.0230 | 0.0266 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | superfund | 2.96 | -13.01 | 21.86 | 0.73500 | 0.0292 | 0.0860 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | freeway_250 | -4.39 | -7.23 | -1.45 | 0.00415 | -0.0448 | 0.0154 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | zoned_ind | -1.79 | -6.95 | 3.64 | 0.51100 | -0.0181 | 0.0275 | 153651 |

## Sales by distance band

| kind | distance | sales | median_price | median_area | median_year_built | pct_condo |
|---|---|---|---|---|---|---|
| hidden | over 800 m | 53410 | 425000 | 1400 | 1983 | 22.0 |
| hidden | 0-200 m | 17103 | 499900 | 1217 | 1957 | 32.4 |
| hidden | 200-400 m | 31869 | 483500 | 1171 | 1959 | 28.0 |
| hidden | 400-800 m | 51331 | 480500 | 1233 | 1957 | 20.2 |
| known | over 800 m | 66671 | 440000 | 1389 | 1975 | 21.0 |
| known | 0-200 m | 17274 | 470000 | 1139 | 1961 | 40.2 |
| known | 200-400 m | 26988 | 479210 | 1131 | 1959 | 29.9 |
| known | 400-800 m | 42780 | 485000 | 1233 | 1955 | 17.7 |
| pre1960 | over 800 m | 107028 | 436800 | 1302 | 1972 | 20.6 |
| pre1960 | 0-200 m | 9426 | 511000 | 1143 | 1979 | 57.9 |
| pre1960 | 200-400 m | 14012 | 520000 | 1151 | 1952 | 33.5 |
| pre1960 | 400-800 m | 23247 | 535600 | 1211 | 1946 | 19.0 |
