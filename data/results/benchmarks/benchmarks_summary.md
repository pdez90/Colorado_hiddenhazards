# Benchmarks: the Colorado directories against the public national manufacturing series

## 1975-2002: County Business Patterns (establishments) vs the Directory of Colorado Manufacturers

| year | CBP manufacturing estab. | directory manufacturers | ratio | CBP hazardous-sector estab. | directory hazardous | ratio |
|---|---|---|---|---|---|---|
| 1976 | 3,071 | 3,386 | 1.10 | 1,026 | 1,287 | 1.25 |
| 1977 | 3,438 | 3,364 | 0.98 | 1,146 | 1,272 | 1.11 |
| 1979 | 3,414 | 3,469 | 1.02 | 1,148 | 1,306 | 1.14 |
| 1980 | 3,453 | 3,808 | 1.10 | 1,175 | 1,398 | 1.19 |
| 1982 | 3,797 | 3,919 | 1.03 | 1,319 | 1,485 | 1.13 |
| 1983 | 4,159 | 4,261 | 1.02 | 1,417 | 1,615 | 1.14 |
| 1984 | 4,339 | 2,174 | 0.50 | 1,429 |   858 | 0.60 |
| 1985 | 4,388 | 3,448 | 0.79 | 1,411 | 1,156 | 0.82 |
| 1986 | 4,390 | 4,471 | 1.02 | 1,386 | 1,623 | 1.17 |
| 1988 | 4,551 | 3,569 | 0.78 | 1,436 | 1,346 | 0.94 |
| 1990 | 4,878 | 4,195 | 0.86 | 1,536 | 1,562 | 1.02 |
| 1992 | 5,226 | 3,310 | 0.63 | 1,630 | 1,219 | 0.75 |
| 1993 | 5,385 | 3,821 | 0.71 | 1,694 | 1,475 | 0.87 |
| 1999 | 5,425 | 4,163 | 0.77 | 1,749 | 1,389 | 0.79 |
| 2002 | 5,250 | 5,726 | 1.09 | 1,698 | 2,022 | 1.19 |

County-level agreement across 15 editions and 64 counties: r = 0.93 (log manufacturers), 0.95 (log hazardous sectors); median directory/CBP ratio 0.96 (Denver 1.03).

CBP counts every employer establishment with a payroll (from administrative records); the directory lists firms that answered the publisher's questionnaire or were
copied from other lists, so it undercounts the smallest establishments and the ratio is a coverage rate. CBP has no addresses: it cannot replace the directory for siting.
Raw county files from Eckert, Fort, Schott & Yang (2021), NBER WP 26632 (github.com/fpeckert/website, release cbp-data); 1975-85 from the National Archives, 1986+ from the Census Bureau.

## 1880-1940: census manufacturing establishments by county (NHGIS) vs the business directory's hazardous trades

| census | counties | census manufacturing establishments | directory hazardous trades (+/- 2 years) |
|---|---|---|---|
| 1880 | 31 |   599 | 278 |
| 1890 | 56 | 1,518 | 165 |
| 1920 | 60 | 2,626 | 232 |
| 1930 | 35 | 1,452 | 236 |
| 1940 | 59 | 1,298 | 291 |

Censuses with no directory edition within two years are left out (1900: none between 1892 and 1910). The business directory only lists the hazardous trades, so the ratio is a floor on its coverage of all manufacturing; the census counts every establishment above a small output threshold.

## 1870 and 1880: Atack-Bateman-Weiss Census of Manufactures samples

290 Colorado establishments in the state samples (1870: 0, 1880: 290); see atack_colorado.csv.
These are samples of surviving manuscript schedules (not a complete census) and give the county and industry of each establishment, its capital, workers and output, but no street address.
The Census Longitudinal Business Database (1976+) tracks individual establishments nationally but is restricted-access; it is the only national source at the establishment level for the directory era.
