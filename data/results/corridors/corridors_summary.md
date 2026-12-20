# Industrial corridors: formation, clustering, succession, legacy

Located establishments in the 22 complete editions 1965-2002: 22,875 statewide, 13,083 in the Denver metro (25 km of downtown); 500 m cells with any manufacturer: 4889 (2018 metro).

## Persistence classes of 500 m cells (metro)

| class | cells | ever hazardous | with a pre-1960 street-level firm |
|---|---|---|---|
| emerging | 976 | 353 | 4 |
| intermittent | 491 | 328 | 15 |
| persistent, sector turnover | 264 | 249 | 51 |
| former (gone by 1980s) | 193 | 62 | 4 |
| persistent | 94 | 78 | 28 |

## Clustering (Ellison-Glaeser gamma vs. all manufacturing, 1 km cells; median over editions, share of editions with p < 0.05)

| sector | statewide gamma | sig. share | metro gamma | sig. share |
|---|---|---|---|---|
| Apparel | 0.001 | 0.38 | 0.001 | 0.29 |
| Chemicals | 0.001 | 0.41 | 0.002 | 0.18 |
| Electronics | 0.001 | 0.5 | 0.001 | 0.05 |
| Fabricated metals | 0 | 0.91 | 0.001 | 0.77 |
| Food | 0.001 | 0.9 | 0.002 | 0.81 |
| Furniture | 0.001 | 0.48 | 0.002 | 0.43 |
| Instruments | 0.001 | 0.48 | 0.001 | 0.14 |
| Leather | 0.002 | 0.1 | 0.003 | 0.23 |
| Lumber & wood | 0 | 0.24 | 0 | 0.05 |
| Machinery | 0.001 | 0.86 | 0.002 | 0.82 |
| Misc. manufacturing | 0 | 0.33 | 0.001 | 0.29 |
| Paper | 0.001 | 0.2 | 0.001 | 0.15 |
| Petroleum | 0.013 | 0.78 | 0.02 | 0.75 |
| Primary metals | 0.001 | 0.24 | 0 | 0.14 |
| Printing | 0.002 | 1 | 0.004 | 1 |
| Rubber & plastics | 0 | 0.32 | 0 | 0.18 |
| Stone, clay & glass | 0.001 | 0.48 | 0.001 | 0.19 |
| Textiles | -0.005 | 0.08 | 0.01 | 0.33 |
| Transportation eq. | 0 | 0.14 | 0.002 | 0.14 |

## Most common sector successions (dominant sector of a cell, one edition to the next, excluding no change)

* Food -> Printing: 213 cell-transitions (7% of transitions from Food)
* Machinery -> Fabricated metals: 178 cell-transitions (9% of transitions from Machinery)
* Printing -> Food: 175 cell-transitions (4% of transitions from Printing)
* Fabricated metals -> Machinery: 115 cell-transitions (5% of transitions from Fabricated metals)
* Printing -> Fabricated metals: 108 cell-transitions (2% of transitions from Printing)
* Machinery -> Printing: 107 cell-transitions (6% of transitions from Machinery)
* Printing -> Machinery: 93 cell-transitions (2% of transitions from Printing)
* Printing -> Apparel: 92 cell-transitions (2% of transitions from Printing)
* Fabricated metals -> Printing: 90 cell-transitions (4% of transitions from Fabricated metals)
* Misc. manufacturing -> Printing: 84 cell-transitions (8% of transitions from Misc. manufacturing)
* Food -> Fabricated metals: 82 cell-transitions (3% of transitions from Food)
* Printing -> Misc. manufacturing: 78 cell-transitions (2% of transitions from Printing)

## Do old industrial areas attract new industry? (metro, 500 m cells)

* Poisson, pooled (cell-years): log1p(stock_lag) = 1.012 (SE 0.014)
* Poisson, pooled (cell-years): log1p(nb_lag) = 0.292 (SE 0.012)
* Poisson, pooled (cell-years): dist_km = 0.002 (SE 0.002)
* within-cell (demeaned OLS): s_dm = 0.188 (SE 0.011)
* within-cell (demeaned OLS): n_dm = 0.051 (SE 0.008)

## Present-day legacy (tracts, spatial error models, + log density)

| outcome | predictor | b | SE | p |
|---|---|---|---|---|
| people_of_color | log1p(firm_years) | 0.589 | 0.221 | 0.00781 |
| people_of_color | log1p(haz_firm_years) | 0.931 | 0.243 | 0.000127 |
| people_of_color | log1p(hidden_sites) | 1.372 | 0.492 | 0.00534 |
| low_income | log1p(firm_years) | 1.492 | 0.222 | 1.79e-11 |
| low_income | log1p(haz_firm_years) | 1.302 | 0.246 | 1.26e-07 |
| low_income | log1p(hidden_sites) | 1.780 | 0.506 | 0.00043 |
| enviroscreen_pctl | log1p(firm_years) | 2.767 | 0.290 | 0 |
| enviroscreen_pctl | log1p(haz_firm_years) | 2.520 | 0.323 | 5.55e-15 |
| enviroscreen_pctl | log1p(hidden_sites) | 3.737 | 0.658 | 1.32e-08 |
| pollution_climate_pctl | log1p(firm_years) | 1.130 | 0.169 | 2.08e-11 |
| pollution_climate_pctl | log1p(haz_firm_years) | 1.026 | 0.186 | 3.64e-08 |
| pollution_climate_pctl | log1p(hidden_sites) | 1.942 | 0.373 | 1.89e-07 |
