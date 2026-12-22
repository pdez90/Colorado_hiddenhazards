# Residential histories of Denver's 1940 residents (IPUMS MLP)

## Persistence

| address_1940 | census | residents_1940 | pct_linked | pct_in_denver_then_of_linked | pct_within_100m_of_1940_address | pct_within_1km | pct_near_hazardous_trade_then | pct_in_top_quarter_then |
|---|---|---|---|---|---|---|---|---|
| other 1940 addresses | 1910 | 114782 | 25.6 | 72.7 | 14.6 | 31.9 | 11.8 | 17.1 |
| 1929 industrial district | 1910 | 5854 | 20.9 | 70.4 | 24.7 | 50.0 | 18.7 | 24.5 |
| 10%+ industrial land within 250 m | 1910 | 7267 | 21.1 | 72.3 | 30.2 | 58.2 | 26.8 | 32.9 |
| other 1940 addresses | 1920 | 148014 | 36.4 | 77.6 | 22.0 | 39.9 | 17.3 | 10.7 |
| 1929 industrial district | 1920 | 7860 | 31.0 | 74.0 | 34.0 | 54.6 | 25.1 | 10.6 |
| 10%+ industrial land within 250 m | 1920 | 9738 | 31.1 | 76.0 | 35.8 | 64.9 | 33.7 | 21.0 |
| other 1940 addresses | 1930 | 180435 | 57.1 | 87.7 | 37.5 | 55.3 | 15.7 | 15.3 |
| 1929 industrial district | 1930 | 10387 | 52.8 | 83.7 | 39.8 | 60.0 | 36.0 | 28.6 |
| 10%+ industrial land within 250 m | 1930 | 12401 | 50.3 | 83.6 | 42.1 | 67.0 | 31.3 | 31.5 |

## Hazardous trades listed in each census window

| census | window | hazardous_sites_listed | directory_years_with_a_denver_listing | pct_residents_within_500m | comparable |
|---|---|---|---|---|---|
| 1910 | 1901-1910 | 22 | 1910 | 18.2 | TRUE |
| 1920 | 1911-1920 | 146 | 1911 1912 1913 1914 1915 1916 1917 1920 | 30.5 | TRUE |
| 1930 | 1921-1930 | 51 | 1927 1929 | 24.2 | TRUE |
| 1940 | 1931-1940 | 81 | 1932 1933 1935 1939 | 23.1 | TRUE |

## Age at death and exposure over the life course (years, 95% CI)

| model | term | years | lo | hi | p | n | people |
|---|---|---|---|---|---|---|---|
| Mean within-census percentile of hazardous-trade exposure, 1910-1940 (per 10 points), people traced to an earlier Denver address | mean_pct10 | -0.008 | -0.204 | 0.188 | 0.9360 | 4023 | Men, deaths 1975-2020 |
| Share of observed censuses (1910-1940) in that census's top quarter of exposure | top_share | -0.433 | -1.720 | 0.853 | 0.5090 | 4023 | Men, deaths 1975-2020 |
| Mean within-census percentile, only censuses whose directory window lists 20+ sites (1910, 1920, 1930, 1940) | mean_pct10_good | -0.008 | -0.204 | 0.188 | 0.9360 | 4023 | Men, deaths 1975-2020 |
| 1940 address only, within-census percentile (per 10 points), same people (comparison) | pct40_10 | -0.077 | -0.230 | 0.076 | 0.3230 | 4023 | Men, deaths 1975-2020 |
| Raw count of censuses within 500 m of a listed hazardous trade (depends on which directory years survive) | censuses_near_haz | 0.047 | -0.449 | 0.543 | 0.8520 | 4023 | Men, deaths 1975-2020 |
| Childhood address (ages 0-14, 1910-1930), within-census percentile per 10 points, with the 1940 address | child_pct10 | 0.180 | -0.005 | 0.365 | 0.0563 | 2384 | Men, deaths 1975-2020 |
| 1940 address, with the childhood address | pct40_10 | -0.173 | -0.376 | 0.029 | 0.0931 | 2384 | Men, deaths 1975-2020 |
| Mean within-census percentile of hazardous-trade exposure, 1910-1940 (per 10 points), people traced to an earlier Denver address | mean_pct10 | -0.040 | -0.122 | 0.042 | 0.3390 | 5968 | Men and women, deaths at 65+ 1988-2005 |
| Share of observed censuses (1910-1940) in that census's top quarter of exposure | top_share | -0.650 | -1.233 | -0.068 | 0.0286 | 5968 | Men and women, deaths at 65+ 1988-2005 |
| Mean within-census percentile, only censuses whose directory window lists 20+ sites (1910, 1920, 1930, 1940) | mean_pct10_good | -0.040 | -0.122 | 0.042 | 0.3390 | 5968 | Men and women, deaths at 65+ 1988-2005 |
| 1940 address only, within-census percentile (per 10 points), same people (comparison) | pct40_10 | -0.016 | -0.084 | 0.053 | 0.6550 | 5968 | Men and women, deaths at 65+ 1988-2005 |
| Raw count of censuses within 500 m of a listed hazardous trade (depends on which directory years survive) | censuses_near_haz | -0.228 | -0.505 | 0.049 | 0.1060 | 5968 | Men and women, deaths at 65+ 1988-2005 |
| Childhood address (ages 0-14, 1910-1930), within-census percentile per 10 points, with the 1940 address | child_pct10 | 0.000 | -0.077 | 0.077 | 0.9990 | 5008 | Men and women, deaths at 65+ 1988-2005 |
| 1940 address, with the childhood address | pct40_10 | -0.004 | -0.092 | 0.084 | 0.9250 | 5008 | Men and women, deaths at 65+ 1988-2005 |
