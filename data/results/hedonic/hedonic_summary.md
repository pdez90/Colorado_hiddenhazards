# Hedonic model: Denver residential sales and historical hazardous sites

153,713 arm's-length residential sales, 2015-2026. Effects are percentage differences in sale price (95% CI) relative to sales more than 800 m from any site of that kind.

## Models

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | -0.29 | -3.43 | 2.95 | 0.8600 | -0.0029 | 0.0163 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | -1.64 | -4.43 | 1.23 | 0.2620 | -0.0165 | 0.0147 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | -0.14 | -2.72 | 2.50 | 0.9140 | -0.0014 | 0.0133 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -2.80 | -6.35 | 0.88 | 0.1360 | -0.0284 | 0.0190 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -1.78 | -5.22 | 1.78 | 0.3240 | -0.0180 | 0.0182 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -1.49 | -3.85 | 0.93 | 0.2280 | -0.0150 | 0.0124 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 1.15 | -1.90 | 4.29 | 0.4640 | 0.0114 | 0.0156 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.70 | -0.84 | 4.31 | 0.1940 | 0.0169 | 0.0129 | 153651 |
| M1 base: neighbourhood x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.42 | -1.95 | 2.85 | 0.7300 | 0.0042 | 0.0122 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 0-200 m | -0.05 | -3.14 | 3.13 | 0.9730 | -0.0005 | 0.0160 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 200-400 m | -1.58 | -4.32 | 1.24 | 0.2710 | -0.0159 | 0.0144 | 153651 |
| M2 + present-day hazards | All residential sales | Hidden (no current inventory) | 400-800 m | -0.13 | -2.63 | 2.43 | 0.9190 | -0.0013 | 0.0129 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 0-200 m | -2.78 | -6.44 | 1.03 | 0.1530 | -0.0282 | 0.0196 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 200-400 m | -1.88 | -5.35 | 1.71 | 0.3030 | -0.0190 | 0.0184 | 153651 |
| M2 + present-day hazards | All residential sales | Known (on a current inventory) | 400-800 m | -1.51 | -3.85 | 0.90 | 0.2190 | -0.0152 | 0.0123 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 0-200 m | 1.16 | -1.93 | 4.33 | 0.4680 | 0.0115 | 0.0158 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 200-400 m | 1.63 | -0.88 | 4.20 | 0.2060 | 0.0162 | 0.0127 | 153651 |
| M2 + present-day hazards | All residential sales | Pre-1960 hazardous trade | 400-800 m | 0.35 | -1.93 | 2.68 | 0.7670 | 0.0035 | 0.0117 | 153651 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 0-200 m | 0.91 | -2.73 | 4.69 | 0.6300 | 0.0091 | 0.0188 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 200-400 m | -0.20 | -3.47 | 3.18 | 0.9050 | -0.0020 | 0.0170 | 153682 |
| M3 tract x year FE | All residential sales | Hidden (no current inventory) | 400-800 m | 1.12 | -1.66 | 3.97 | 0.4350 | 0.0111 | 0.0142 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 0-200 m | -1.64 | -6.10 | 3.03 | 0.4850 | -0.0166 | 0.0237 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 200-400 m | -1.86 | -5.94 | 2.39 | 0.3870 | -0.0188 | 0.0217 | 153682 |
| M3 tract x year FE | All residential sales | Known (on a current inventory) | 400-800 m | -2.05 | -4.47 | 0.43 | 0.1070 | -0.0207 | 0.0128 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 0-200 m | 4.16 | -1.47 | 10.12 | 0.1520 | 0.0408 | 0.0284 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 200-400 m | 2.19 | -1.99 | 6.55 | 0.3110 | 0.0217 | 0.0213 | 153682 |
| M3 tract x year FE | All residential sales | Pre-1960 hazardous trade | 400-800 m | 1.90 | -1.74 | 5.68 | 0.3120 | 0.0188 | 0.0186 | 153682 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 0-200 m | -0.65 | -2.46 | 1.20 | 0.4880 | -0.0065 | 0.0094 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 200-400 m | -0.84 | -2.35 | 0.69 | 0.2810 | -0.0085 | 0.0078 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Hidden (no current inventory) | 400-800 m | -0.47 | -1.66 | 0.73 | 0.4400 | -0.0048 | 0.0061 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 0-200 m | -2.08 | -4.31 | 0.20 | 0.0761 | -0.0210 | 0.0117 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 200-400 m | -1.71 | -3.66 | 0.28 | 0.0946 | -0.0172 | 0.0102 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Known (on a current inventory) | 400-800 m | -1.06 | -2.61 | 0.51 | 0.1850 | -0.0107 | 0.0080 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 0-200 m | 0.80 | -2.16 | 3.84 | 0.6010 | 0.0080 | 0.0152 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 200-400 m | 1.09 | -0.99 | 3.21 | 0.3080 | 0.0108 | 0.0106 | 90241 |
| M4 single-family homes (as M2) | Single-family homes | Pre-1960 hazardous trade | 400-800 m | 0.50 | -1.05 | 2.07 | 0.5320 | 0.0050 | 0.0079 | 90241 |
| M5 site counts within 400 m | All residential sales | Hidden (no current inventory) | per site within 400 m | -0.09 | -0.79 | 0.61 | 0.7940 | -0.0009 | 0.0036 | 153651 |
| M5 site counts within 400 m | All residential sales | Known (on a current inventory) | per site within 400 m | -0.28 | -0.59 | 0.04 | 0.0857 | -0.0028 | 0.0016 | 153651 |
| M5 site counts within 400 m | All residential sales | Pre-1960 hazardous trade | per site within 400 m | -0.06 | -0.60 | 0.47 | 0.8140 | -0.0006 | 0.0027 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden (no current inventory) | 0-400 m | -1.16 | -2.60 | 0.29 | 0.1170 | -0.0117 | 0.0074 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Known (on a current inventory) | 0-400 m | -0.84 | -3.02 | 1.38 | 0.4550 | -0.0085 | 0.0113 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Pre-1960 hazardous trade | 0-400 m | 1.19 | -0.08 | 2.47 | 0.0679 | 0.0118 | 0.0064 | 153651 |
| M6 within 400 m (pooled) | All residential sales | Hidden minus known | 0-400 m | -0.32 | -3.23 | 2.67 | 0.8290 | -0.0033 | 0.0151 | 153651 |

## Present-day controls (M2)

| model | sample | kind | distance | pct | lo | hi | p | estimate | se | n |
|---|---|---|---|---|---|---|---|---|---|---|
| M2 + present-day hazards | All residential sales | Present-day control | petro_100 | 0.63 | -1.22 | 2.52 | 0.506 | 0.0063 | 0.0095 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | tri_500 | -2.16 | -7.16 | 3.11 | 0.416 | -0.0218 | 0.0267 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | superfund | 2.60 | -13.35 | 21.50 | 0.766 | 0.0257 | 0.0862 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | freeway_250 | -4.47 | -7.26 | -1.59 | 0.003 | -0.0457 | 0.0151 | 153651 |
| M2 + present-day hazards | All residential sales | Present-day control | zoned_ind | -1.85 | -7.12 | 3.72 | 0.509 | -0.0187 | 0.0282 | 153651 |

## Sales by distance band

| kind | distance | sales | median_price | median_area | median_year_built | pct_condo |
|---|---|---|---|---|---|---|
| hidden | over 800 m | 60065 | 430000.0 | 1401 | 1982 | 20.9 |
| hidden | 0-200 m | 15222 | 505000.0 | 1237 | 1960 | 32.4 |
| hidden | 200-400 m | 29448 | 475131.5 | 1155 | 1959 | 28.7 |
| hidden | 400-800 m | 48978 | 480000.0 | 1218 | 1956 | 21.7 |
| known | over 800 m | 73464 | 444310.5 | 1380 | 1973 | 21.3 |
| known | 0-200 m | 15156 | 475899.5 | 1149 | 1966 | 39.2 |
| known | 200-400 m | 24030 | 480000.0 | 1133 | 1958 | 29.3 |
| known | 400-800 m | 41063 | 480000.0 | 1213 | 1955 | 19.4 |
| pre1960 | over 800 m | 107028 | 436800.0 | 1302 | 1972 | 20.6 |
| pre1960 | 0-200 m | 9426 | 511000.0 | 1143 | 1979 | 57.9 |
| pre1960 | 200-400 m | 14012 | 520000.0 | 1151 | 1952 | 33.5 |
| pre1960 | 400-800 m | 23247 | 535600.0 | 1211 | 1946 | 19.0 |
