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
| hidden | 365 | 16 | 12 | 337 |
| known | 993 | 61 | 29 | 903 |
| pre1960 | 380 | 51 | 109 | 220 |

## Rate ratio per SD of nearby sites still standing (block and year fixed effects)

| model | outcome | term | rr | lo | hi | p | n_obs |
|---|---|---|---|---|---|---|---|
| All three groups together | deaths_nat | hidden | 1.1937 | 0.7883 | 1.8073 | 0.403 | 156400 |
| All three groups together | deaths_nat | known | 0.7048 | 0.4051 | 1.2262 | 0.216 | 156400 |
| All three groups together | deaths_nat | pre1960 | 1.2125 | 0.9249 | 1.5897 | 0.163 | 156400 |
| One group: hidden | deaths_nat | hidden | 1.0321 | 0.6781 | 1.5709 | 0.883 | 156400 |
| One group: known | deaths_nat | known | 0.8590 | 0.5782 | 1.2762 | 0.452 | 156400 |
| One group: pre1960 | deaths_nat | pre1960 | 0.9699 | 0.7319 | 1.2854 | 0.832 | 156400 |
| All three groups together | deaths_all | hidden | 1.2414 | 0.8451 | 1.8236 | 0.270 | 159360 |
| All three groups together | deaths_all | known | 0.6322 | 0.3477 | 1.1495 | 0.133 | 159360 |
| All three groups together | deaths_all | pre1960 | 1.2604 | 0.9351 | 1.6988 | 0.129 | 159360 |
| One group: hidden | deaths_all | hidden | 1.0171 | 0.6860 | 1.5080 | 0.933 | 159360 |
| One group: known | deaths_all | known | 0.8016 | 0.5281 | 1.2167 | 0.299 | 159360 |
| One group: pre1960 | deaths_all | pre1960 | 0.9359 | 0.6898 | 1.2699 | 0.671 | 159360 |

## Event study (rate ratio relative to the year before the rebuild)

| outcome | years_since_rebuild | rr | lo | hi | p | n_obs | rebuilt_blocks | comparison_blocks |
|---|---|---|---|---|---|---|---|---|
| deaths_nat | -4 or earlier | 0.9700 | 0.7927 | 1.1869 | 0.767 | 71580 | 890 | 4006 |
| deaths_nat | -3 | 0.9595 | 0.7937 | 1.1600 | 0.670 | 71580 | 890 | 4006 |
| deaths_nat | -2 | 1.0141 | 0.8575 | 1.1993 | 0.870 | 71580 | 890 | 4006 |
| deaths_nat | 0 | 0.9675 | 0.7906 | 1.1841 | 0.749 | 71580 | 890 | 4006 |
| deaths_nat | 1 | 0.9250 | 0.7830 | 1.0928 | 0.359 | 71580 | 890 | 4006 |
| deaths_nat | 2 | 0.8614 | 0.6976 | 1.0637 | 0.166 | 71580 | 890 | 4006 |
| deaths_nat | 3 | 1.0064 | 0.8319 | 1.2176 | 0.947 | 71580 | 890 | 4006 |
| deaths_nat | 4 or later | 0.9959 | 0.8522 | 1.1638 | 0.959 | 71580 | 890 | 4006 |
| deaths_all | -4 or earlier | 0.9772 | 0.7989 | 1.1952 | 0.822 | 72800 | 890 | 4006 |
| deaths_all | -3 | 0.9798 | 0.8008 | 1.1986 | 0.842 | 72800 | 890 | 4006 |
| deaths_all | -2 | 0.9643 | 0.8050 | 1.1550 | 0.693 | 72800 | 890 | 4006 |
| deaths_all | 0 | 0.9313 | 0.7699 | 1.1266 | 0.464 | 72800 | 890 | 4006 |
| deaths_all | 1 | 0.9383 | 0.8049 | 1.0938 | 0.416 | 72800 | 890 | 4006 |
| deaths_all | 2 | 0.8509 | 0.6996 | 1.0348 | 0.106 | 72800 | 890 | 4006 |
| deaths_all | 3 | 1.0346 | 0.8504 | 1.2587 | 0.734 | 72800 | 890 | 4006 |
| deaths_all | 4 or later | 1.0068 | 0.8815 | 1.1500 | 0.920 | 72800 | 890 | 4006 |
