# Former hazardous sites, before and after they were rebuilt: block mortality 2000-2019, City and County of Denver

10,531 blocks, 210,427 block-years, 74,776 natural-cause deaths, years 2000-2019.

## Death records matched to 2010 blocks, by year

| year | pct_matched |
|---|---|
| 2000 | 96.1 |
| 2001 | 95.9 |
| 2002 | 95.9 |
| 2003 | 96.3 |
| 2004 | 96.3 |
| 2005 | 95.9 |
| 2006 | 96.7 |
| 2007 | 97 |
| 2008 | 96.9 |
| 2009 | 96.6 |
| 2010 | 96.6 |
| 2011 | 96.5 |
| 2012 | 96 |
| 2013 | 96.2 |
| 2014 | 97 |
| 2015 | 95.5 |
| 2016 | 95.7 |
| 2017 | 94.5 |
| 2018 | 94.9 |
| 2019 | 94.9 |

## Sites

| group | sites | rebuilt_in_window | rebuilt_before | standing_throughout |
|---|---|---|---|---|
| hidden | 317 | 15 | 11 | 291 |
| known | 960 | 51 | 28 | 881 |
| pre1960 | 380 | 51 | 109 | 220 |

## Rate ratio per SD of nearby sites still standing (block and year fixed effects)

| model | outcome | term | rr | lo | hi | p | n_obs |
|---|---|---|---|---|---|---|---|
| All three groups together | deaths_nat | hidden | 1.3045 | 0.9289 | 1.8320 | 0.125 | 156400 |
| All three groups together | deaths_nat | known | 0.7378 | 0.4022 | 1.3535 | 0.326 | 156400 |
| All three groups together | deaths_nat | pre1960 | 1.0183 | 0.7789 | 1.3314 | 0.894 | 156400 |
| One group: hidden | deaths_nat | hidden | 1.1205 | 0.7842 | 1.6010 | 0.532 | 156400 |
| One group: known | deaths_nat | known | 0.9230 | 0.5703 | 1.4937 | 0.744 | 156400 |
| One group: pre1960 | deaths_nat | pre1960 | 0.9699 | 0.7319 | 1.2854 | 0.832 | 156400 |
| All three groups together | deaths_all | hidden | 1.2456 | 0.9019 | 1.7204 | 0.183 | 159360 |
| All three groups together | deaths_all | known | 0.6798 | 0.3640 | 1.2697 | 0.226 | 159360 |
| All three groups together | deaths_all | pre1960 | 1.0415 | 0.7861 | 1.3799 | 0.777 | 159360 |
| One group: hidden | deaths_all | hidden | 1.0332 | 0.7099 | 1.5036 | 0.865 | 159360 |
| One group: known | deaths_all | known | 0.8359 | 0.5027 | 1.3902 | 0.490 | 159360 |
| One group: pre1960 | deaths_all | pre1960 | 0.9359 | 0.6898 | 1.2699 | 0.671 | 159360 |

## Event study (rate ratio relative to the year before the rebuild)

| outcome | years_since_rebuild | rr | lo | hi | p | n_obs | rebuilt_blocks | comparison_blocks |
|---|---|---|---|---|---|---|---|---|
| deaths_nat | -4 or earlier | 0.9529 | 0.7643 | 1.1880 | 0.668 | 62720 | 844 | 3515 |
| deaths_nat | -3 | 0.9651 | 0.7833 | 1.1891 | 0.739 | 62720 | 844 | 3515 |
| deaths_nat | -2 | 0.9214 | 0.7739 | 1.0970 | 0.357 | 62720 | 844 | 3515 |
| deaths_nat | 0 | 0.9358 | 0.7706 | 1.1363 | 0.503 | 62720 | 844 | 3515 |
| deaths_nat | 1 | 0.9214 | 0.7663 | 1.1077 | 0.384 | 62720 | 844 | 3515 |
| deaths_nat | 2 | 0.8380 | 0.6725 | 1.0443 | 0.115 | 62720 | 844 | 3515 |
| deaths_nat | 3 | 0.9699 | 0.7925 | 1.1869 | 0.767 | 62720 | 844 | 3515 |
| deaths_nat | 4 or later | 0.9603 | 0.8185 | 1.1267 | 0.619 | 62720 | 844 | 3515 |
| deaths_all | -4 or earlier | 0.9623 | 0.7718 | 1.1999 | 0.733 | 63920 | 844 | 3515 |
| deaths_all | -3 | 0.9680 | 0.7730 | 1.2121 | 0.777 | 63920 | 844 | 3515 |
| deaths_all | -2 | 0.8693 | 0.7184 | 1.0519 | 0.150 | 63920 | 844 | 3515 |
| deaths_all | 0 | 0.9300 | 0.7674 | 1.1271 | 0.459 | 63920 | 844 | 3515 |
| deaths_all | 1 | 0.9223 | 0.7704 | 1.1042 | 0.379 | 63920 | 844 | 3515 |
| deaths_all | 2 | 0.8421 | 0.6808 | 1.0418 | 0.113 | 63920 | 844 | 3515 |
| deaths_all | 3 | 0.9949 | 0.8100 | 1.2219 | 0.961 | 63920 | 844 | 3515 |
| deaths_all | 4 or later | 0.9797 | 0.8528 | 1.1253 | 0.771 | 63920 | 844 | 3515 |
