# Industrial corridors: formation, clustering, succession, legacy

Located establishments in the 22 complete editions 1965-2002: 21,478 statewide, 12,476 in the Denver metro (25 km of downtown); 500 m cells with any manufacturer: 4672 (1983 metro).

## Persistence classes of 500 m cells (metro)

| class | cells | ever hazardous | with a pre-1960 street-level firm |
|---|---|---|---|
| emerging | 938 | 360 | 4 |
| intermittent | 493 | 341 | 15 |
| persistent, sector turnover | 264 | 254 | 55 |
| former (gone by 1980s) | 198 | 68 | 4 |
| persistent | 90 | 73 | 24 |

## Clustering (Ellison-Glaeser gamma vs. all manufacturing, 1 km cells; median over editions, share of editions with p < 0.05)

| sector | statewide gamma | sig. share | metro gamma | sig. share |
|---|---|---|---|---|
| Apparel | 0.001 | 0.48 | 0.001 | 0.38 |
| Chemicals | 0.001 | 0.27 | 0.002 | 0.18 |
| Electronics | 0.001 | 0.5 | 0.001 | 0.14 |
| Fabricated metals | 0 | 0.77 | 0.001 | 0.64 |
| Food | 0.001 | 0.86 | 0.002 | 0.81 |
| Furniture | 0.001 | 0.48 | 0.002 | 0.43 |
| Instruments | 0.001 | 0.52 | 0 | 0.1 |
| Leather | 0.002 | 0.2 | 0.003 | 0.23 |
| Lumber & wood | 0 | 0.19 | 0 | 0 |
| Machinery | 0.001 | 0.91 | 0.002 | 0.91 |
| Misc. manufacturing | 0 | 0.29 | 0.001 | 0.29 |
| Paper | 0.001 | 0.15 | 0.001 | 0.1 |
| Petroleum | 0.01 | 0.56 | 0.019 | 0.59 |
| Primary metals | 0.001 | 0.05 | 0 | 0 |
| Printing | 0.002 | 1 | 0.004 | 1 |
| Rubber & plastics | 0.001 | 0.27 | 0 | 0.18 |
| Stone, clay & glass | 0.001 | 0.52 | 0.002 | 0.24 |
| Textiles | -0.004 | 0.14 | 0.013 | 0.33 |
| Transportation eq. | 0 | 0.18 | 0.001 | 0.14 |

## Most common sector successions (dominant sector of a cell, one edition to the next, excluding no change)

* Food -> Printing: 222 cell-transitions (8% of transitions from Food)
* Printing -> Food: 178 cell-transitions (4% of transitions from Printing)
* Machinery -> Fabricated metals: 148 cell-transitions (8% of transitions from Machinery)
* Fabricated metals -> Machinery: 123 cell-transitions (6% of transitions from Fabricated metals)
* Machinery -> Printing: 111 cell-transitions (6% of transitions from Machinery)
* Printing -> Fabricated metals: 109 cell-transitions (2% of transitions from Printing)
* Printing -> Machinery: 107 cell-transitions (2% of transitions from Printing)
* Printing -> Apparel: 97 cell-transitions (2% of transitions from Printing)
* Fabricated metals -> Printing: 88 cell-transitions (4% of transitions from Fabricated metals)
* Misc. manufacturing -> Printing: 81 cell-transitions (8% of transitions from Misc. manufacturing)
* Printing -> Misc. manufacturing: 74 cell-transitions (2% of transitions from Printing)
* Apparel -> Printing: 72 cell-transitions (8% of transitions from Apparel)

## Do old industrial areas attract new industry? (metro, 500 m cells)

* Poisson, pooled (cell-years): log1p(stock_lag) = 1.006 (SE 0.015)
* Poisson, pooled (cell-years): log1p(nb_lag) = 0.298 (SE 0.012)
* Poisson, pooled (cell-years): dist_km = 0.002 (SE 0.002)
* within-cell (demeaned OLS): s_dm = 0.156 (SE 0.011)
* within-cell (demeaned OLS): n_dm = 0.043 (SE 0.008)

## Present-day legacy (tracts, spatial error models, + log density)

| outcome | predictor | b | SE | p |
|---|---|---|---|---|
| people_of_color | log1p(firm_years) | 0.607 | 0.222 | 0.0063 |
| people_of_color | log1p(haz_firm_years) | 0.918 | 0.253 | 0.000286 |
| people_of_color | log1p(hidden_sites) | 0.929 | 0.495 | 0.0606 |
| low_income | log1p(firm_years) | 1.526 | 0.223 | 7.17e-12 |
| low_income | log1p(haz_firm_years) | 1.404 | 0.256 | 4.02e-08 |
| low_income | log1p(hidden_sites) | 1.653 | 0.507 | 0.00111 |
| enviroscreen_pctl | log1p(firm_years) | 2.811 | 0.291 | 0 |
| enviroscreen_pctl | log1p(haz_firm_years) | 2.665 | 0.335 | 2e-15 |
| enviroscreen_pctl | log1p(hidden_sites) | 3.676 | 0.660 | 2.6e-08 |
| pollution_climate_pctl | log1p(firm_years) | 1.128 | 0.169 | 2.59e-11 |
| pollution_climate_pctl | log1p(haz_firm_years) | 1.109 | 0.194 | 1.06e-08 |
| pollution_climate_pctl | log1p(hidden_sites) | 2.152 | 0.374 | 8.57e-09 |
