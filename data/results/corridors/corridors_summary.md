# Industrial corridors: formation, clustering, succession, legacy

Located establishments in the 22 complete editions 1965-2002: 22,748 statewide, 13,005 in the Denver metro (25 km of downtown); 500 m cells with any manufacturer: 4885 (2016 metro).

## Persistence classes of 500 m cells (metro)

| class | cells | ever hazardous | with a pre-1960 street-level firm |
|---|---|---|---|
| emerging | 974 | 347 | 4 |
| intermittent | 490 | 327 | 15 |
| persistent, sector turnover | 265 | 250 | 51 |
| former (gone by 1980s) | 193 | 62 | 4 |
| persistent | 94 | 78 | 28 |

## Clustering (Ellison-Glaeser gamma vs. all manufacturing, 1 km cells; median over editions, share of editions with p < 0.05)

| sector | statewide gamma | sig. share | metro gamma | sig. share |
|---|---|---|---|---|
| Apparel | 0.001 | 0.38 | 0.002 | 0.33 |
| Chemicals | 0.001 | 0.36 | 0.002 | 0.18 |
| Electronics | 0.001 | 0.5 | 0.001 | 0.05 |
| Fabricated metals | 0 | 0.91 | 0.001 | 0.77 |
| Food | 0.001 | 0.9 | 0.002 | 0.81 |
| Furniture | 0.001 | 0.48 | 0.002 | 0.43 |
| Instruments | 0.001 | 0.52 | 0.001 | 0.14 |
| Leather | 0.002 | 0.15 | 0.003 | 0.15 |
| Lumber & wood | 0 | 0.24 | 0 | 0.05 |
| Machinery | 0.001 | 0.86 | 0.002 | 0.82 |
| Misc. manufacturing | 0 | 0.33 | 0.001 | 0.29 |
| Paper | 0.001 | 0.2 | 0.001 | 0.15 |
| Petroleum | 0.013 | 0.78 | 0.021 | 0.76 |
| Primary metals | 0.002 | 0.24 | 0 | 0.14 |
| Printing | 0.002 | 1 | 0.004 | 1 |
| Rubber & plastics | 0 | 0.32 | 0 | 0.18 |
| Stone, clay & glass | 0.001 | 0.52 | 0.001 | 0.24 |
| Textiles | -0.005 | 0.15 | 0.01 | 0.33 |
| Transportation eq. | 0.001 | 0.14 | 0.002 | 0.14 |

## Most common sector successions (dominant sector of a cell, one edition to the next, excluding no change)

* Food -> Printing: 212 cell-transitions (7% of transitions from Food)
* Machinery -> Fabricated metals: 175 cell-transitions (9% of transitions from Machinery)
* Printing -> Food: 174 cell-transitions (4% of transitions from Printing)
* Fabricated metals -> Machinery: 112 cell-transitions (5% of transitions from Fabricated metals)
* Printing -> Fabricated metals: 109 cell-transitions (2% of transitions from Printing)
* Machinery -> Printing: 108 cell-transitions (6% of transitions from Machinery)
* Printing -> Machinery: 94 cell-transitions (2% of transitions from Printing)
* Printing -> Apparel: 93 cell-transitions (2% of transitions from Printing)
* Fabricated metals -> Printing: 90 cell-transitions (4% of transitions from Fabricated metals)
* Misc. manufacturing -> Printing: 86 cell-transitions (8% of transitions from Misc. manufacturing)
* Food -> Fabricated metals: 84 cell-transitions (3% of transitions from Food)
* Printing -> Misc. manufacturing: 78 cell-transitions (2% of transitions from Printing)

## Do old industrial areas attract new industry? (metro, 500 m cells)

* Poisson, pooled (cell-years): log1p(stock_lag) = 1.007 (SE 0.014)
* Poisson, pooled (cell-years): log1p(nb_lag) = 0.293 (SE 0.012)
* Poisson, pooled (cell-years): dist_km = 0.003 (SE 0.002)
* within-cell (demeaned OLS): s_dm = 0.183 (SE 0.011)
* within-cell (demeaned OLS): n_dm = 0.051 (SE 0.008)

## Present-day legacy (tracts, spatial error models, + log density)

| outcome | predictor | b | SE | p |
|---|---|---|---|---|
| people_of_color | log1p(firm_years) | 0.585 | 0.221 | 0.00815 |
| people_of_color | log1p(haz_firm_years) | 0.933 | 0.242 | 0.000117 |
| people_of_color | log1p(hidden_sites) | 1.398 | 0.493 | 0.0046 |
| low_income | log1p(firm_years) | 1.491 | 0.222 | 1.76e-11 |
| low_income | log1p(haz_firm_years) | 1.303 | 0.246 | 1.11e-07 |
| low_income | log1p(hidden_sites) | 1.829 | 0.507 | 0.000304 |
| enviroscreen_pctl | log1p(firm_years) | 2.760 | 0.290 | 0 |
| enviroscreen_pctl | log1p(haz_firm_years) | 2.513 | 0.322 | 5.55e-15 |
| enviroscreen_pctl | log1p(hidden_sites) | 3.772 | 0.659 | 1.03e-08 |
| pollution_climate_pctl | log1p(firm_years) | 1.124 | 0.168 | 2.52e-11 |
| pollution_climate_pctl | log1p(haz_firm_years) | 1.017 | 0.186 | 4.28e-08 |
| pollution_climate_pctl | log1p(hidden_sites) | 1.917 | 0.374 | 2.92e-07 |
