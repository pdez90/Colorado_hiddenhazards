# Industrial corridors: formation, clustering, succession, legacy

Located establishments in the 22 complete editions 1965-2002: 22,689 statewide, 13,012 in the Denver metro (25 km of downtown); 500 m cells with any manufacturer: 4909 (2042 metro).

## Persistence classes of 500 m cells (metro)

| class | cells | ever hazardous | with a pre-1960 street-level firm |
|---|---|---|---|
| emerging | 997 | 392 | 4 |
| intermittent | 503 | 355 | 15 |
| persistent, sector turnover | 261 | 250 | 51 |
| former (gone by 1980s) | 187 | 65 | 4 |
| persistent | 94 | 79 | 28 |

## Clustering (Ellison-Glaeser gamma vs. all manufacturing, 1 km cells; median over editions, share of editions with p < 0.05)

| sector | statewide gamma | sig. share | metro gamma | sig. share |
|---|---|---|---|---|
| Apparel | 0.001 | 0.48 | 0.001 | 0.38 |
| Chemicals | 0.001 | 0.27 | 0.002 | 0.23 |
| Electronics | 0.001 | 0.5 | 0.001 | 0.14 |
| Fabricated metals | 0 | 0.77 | 0.001 | 0.64 |
| Food | 0.001 | 0.86 | 0.002 | 0.81 |
| Furniture | 0.001 | 0.48 | 0.002 | 0.43 |
| Instruments | 0.001 | 0.52 | 0 | 0.1 |
| Leather | 0.002 | 0.2 | 0.003 | 0.23 |
| Lumber & wood | 0 | 0.24 | 0 | 0 |
| Machinery | 0.001 | 0.91 | 0.002 | 0.91 |
| Misc. manufacturing | 0 | 0.29 | 0.001 | 0.29 |
| Paper | 0.001 | 0.15 | 0.001 | 0.1 |
| Petroleum | 0.01 | 0.61 | 0.019 | 0.59 |
| Primary metals | 0.001 | 0.1 | 0 | 0.05 |
| Printing | 0.002 | 1 | 0.004 | 1 |
| Rubber & plastics | 0 | 0.27 | 0 | 0.14 |
| Stone, clay & glass | 0.001 | 0.52 | 0.002 | 0.24 |
| Textiles | -0.004 | 0.14 | 0.013 | 0.33 |
| Transportation eq. | 0 | 0.18 | 0.002 | 0.19 |

## Most common sector successions (dominant sector of a cell, one edition to the next, excluding no change)

* Food -> Printing: 222 cell-transitions (7% of transitions from Food)
* Printing -> Food: 178 cell-transitions (4% of transitions from Printing)
* Machinery -> Fabricated metals: 164 cell-transitions (9% of transitions from Machinery)
* Fabricated metals -> Machinery: 124 cell-transitions (6% of transitions from Fabricated metals)
* Printing -> Fabricated metals: 113 cell-transitions (2% of transitions from Printing)
* Machinery -> Printing: 111 cell-transitions (6% of transitions from Machinery)
* Printing -> Machinery: 108 cell-transitions (2% of transitions from Printing)
* Printing -> Apparel: 97 cell-transitions (2% of transitions from Printing)
* Fabricated metals -> Printing: 88 cell-transitions (4% of transitions from Fabricated metals)
* Misc. manufacturing -> Printing: 81 cell-transitions (8% of transitions from Misc. manufacturing)
* Printing -> Misc. manufacturing: 74 cell-transitions (2% of transitions from Printing)
* Apparel -> Printing: 72 cell-transitions (8% of transitions from Apparel)

## Do old industrial areas attract new industry? (metro, 500 m cells)

* Poisson, pooled (cell-years): log1p(stock_lag) = 1.006 (SE 0.014)
* Poisson, pooled (cell-years): log1p(nb_lag) = 0.303 (SE 0.012)
* Poisson, pooled (cell-years): dist_km = 0.001 (SE 0.002)
* within-cell (demeaned OLS): s_dm = 0.175 (SE 0.011)
* within-cell (demeaned OLS): n_dm = 0.047 (SE 0.008)

## Present-day legacy (tracts, spatial error models, + log density)

| outcome | predictor | b | SE | p |
|---|---|---|---|---|
| people_of_color | log1p(firm_years) | 0.593 | 0.223 | 0.00788 |
| people_of_color | log1p(haz_firm_years) | 0.899 | 0.251 | 0.000351 |
| people_of_color | log1p(hidden_sites) | 1.069 | 0.484 | 0.0272 |
| low_income | log1p(firm_years) | 1.491 | 0.224 | 2.81e-11 |
| low_income | log1p(haz_firm_years) | 1.342 | 0.254 | 1.31e-07 |
| low_income | log1p(hidden_sites) | 1.510 | 0.496 | 0.00236 |
| enviroscreen_pctl | log1p(firm_years) | 2.830 | 0.292 | 0 |
| enviroscreen_pctl | log1p(haz_firm_years) | 2.643 | 0.333 | 2.22e-15 |
| enviroscreen_pctl | log1p(hidden_sites) | 3.608 | 0.646 | 2.37e-08 |
| pollution_climate_pctl | log1p(firm_years) | 1.153 | 0.170 | 1.2e-11 |
| pollution_climate_pctl | log1p(haz_firm_years) | 1.105 | 0.193 | 9.46e-09 |
| pollution_climate_pctl | log1p(hidden_sites) | 1.986 | 0.366 | 5.94e-08 |
