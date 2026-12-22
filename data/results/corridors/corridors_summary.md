# Industrial corridors: formation, clustering, succession, legacy

Located establishments in the 22 complete editions 1965-2002: 22,772 statewide, 13,010 in the Denver metro (25 km of downtown); 500 m cells with any manufacturer: 4880 (2013 metro).

## Persistence classes of 500 m cells (metro)

| class | cells | ever hazardous | with a pre-1960 street-level firm |
|---|---|---|---|
| emerging | 972 | 354 | 4 |
| intermittent | 490 | 335 | 15 |
| persistent, sector turnover | 267 | 253 | 52 |
| former (gone by 1980s) | 193 | 62 | 4 |
| persistent | 91 | 75 | 27 |

## Clustering (Ellison-Glaeser gamma vs. all manufacturing, 1 km cells; median over editions, share of editions with p < 0.05)

| sector | statewide gamma | sig. share | metro gamma | sig. share |
|---|---|---|---|---|
| Apparel | 0.001 | 0.38 | 0.002 | 0.33 |
| Chemicals | 0.001 | 0.41 | 0.002 | 0.32 |
| Electronics | 0.002 | 0.5 | 0.001 | 0.09 |
| Fabricated metals | 0 | 0.91 | 0.001 | 0.77 |
| Food | 0.001 | 0.9 | 0.002 | 0.81 |
| Furniture | 0.001 | 0.48 | 0.002 | 0.43 |
| Instruments | 0.001 | 0.48 | 0.001 | 0.1 |
| Leather | 0.001 | 0.2 | 0.003 | 0.15 |
| Lumber & wood | 0 | 0.19 | 0 | 0.1 |
| Machinery | 0.001 | 0.86 | 0.002 | 0.82 |
| Misc. manufacturing | 0 | 0.29 | 0.001 | 0.38 |
| Paper | 0.001 | 0.2 | 0.001 | 0.2 |
| Petroleum | 0.014 | 0.83 | 0.023 | 0.88 |
| Primary metals | 0.002 | 0.19 | 0 | 0.14 |
| Printing | 0.001 | 1 | 0.005 | 1 |
| Rubber & plastics | 0 | 0.27 | 0 | 0.14 |
| Stone, clay & glass | 0.001 | 0.57 | 0.001 | 0.19 |
| Textiles | -0.005 | 0.08 | -0.009 | 0 |
| Transportation eq. | 0.001 | 0.14 | 0.002 | 0.19 |

## Most common sector successions (dominant sector of a cell, one edition to the next, excluding no change)

* Food -> Printing: 210 cell-transitions (7% of transitions from Food)
* Machinery -> Fabricated metals: 179 cell-transitions (9% of transitions from Machinery)
* Printing -> Food: 165 cell-transitions (4% of transitions from Printing)
* Fabricated metals -> Machinery: 115 cell-transitions (5% of transitions from Fabricated metals)
* Printing -> Fabricated metals: 114 cell-transitions (2% of transitions from Printing)
* Machinery -> Printing: 109 cell-transitions (6% of transitions from Machinery)
* Printing -> Machinery: 105 cell-transitions (2% of transitions from Printing)
* Printing -> Apparel: 92 cell-transitions (2% of transitions from Printing)
* Misc. manufacturing -> Printing: 91 cell-transitions (9% of transitions from Misc. manufacturing)
* Fabricated metals -> Printing: 87 cell-transitions (4% of transitions from Fabricated metals)
* Food -> Fabricated metals: 82 cell-transitions (3% of transitions from Food)
* Printing -> Misc. manufacturing: 81 cell-transitions (2% of transitions from Printing)

## Do old industrial areas attract new industry? (metro, 500 m cells)

* Poisson, pooled (cell-years): log1p(stock_lag) = 1.006 (SE 0.014)
* Poisson, pooled (cell-years): log1p(nb_lag) = 0.289 (SE 0.012)
* Poisson, pooled (cell-years): dist_km = 0.003 (SE 0.002)
* within-cell (demeaned OLS): s_dm = 0.185 (SE 0.011)
* within-cell (demeaned OLS): n_dm = 0.051 (SE 0.008)

## Present-day legacy (tracts, spatial error models, + log density)

| outcome | predictor | b | SE | p |
|---|---|---|---|---|
| people_of_color | log1p(firm_years) | 0.594 | 0.220 | 0.00703 |
| people_of_color | log1p(haz_firm_years) | 0.951 | 0.241 | 7.75e-05 |
| people_of_color | log1p(hidden_sites) | 1.516 | 0.495 | 0.00221 |
| low_income | log1p(firm_years) | 1.485 | 0.221 | 1.86e-11 |
| low_income | log1p(haz_firm_years) | 1.292 | 0.244 | 1.2e-07 |
| low_income | log1p(hidden_sites) | 1.973 | 0.509 | 0.000105 |
| enviroscreen_pctl | log1p(firm_years) | 2.751 | 0.289 | 0 |
| enviroscreen_pctl | log1p(haz_firm_years) | 2.511 | 0.319 | 3.77e-15 |
| enviroscreen_pctl | log1p(hidden_sites) | 3.960 | 0.661 | 2.12e-09 |
| pollution_climate_pctl | log1p(firm_years) | 1.122 | 0.168 | 2.44e-11 |
| pollution_climate_pctl | log1p(haz_firm_years) | 1.023 | 0.184 | 2.88e-08 |
| pollution_climate_pctl | log1p(hidden_sites) | 1.918 | 0.375 | 3.27e-07 |
