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
| hidden | 318 | 12 | 11 | 295 |
| known | 938 | 53 | 28 | 857 |
| pre1960 | 380 | 51 | 109 | 220 |

## Rate ratio per SD of nearby sites still standing (block and year fixed effects)

| model | outcome | term | rr | lo | hi | p | n_obs |
|---|---|---|---|---|---|---|---|
| All three groups together | deaths_nat | hidden | 1.3307 | 0.9273 | 1.9097 | 0.121 | 156400 |
| All three groups together | deaths_nat | known | 0.8097 | 0.5272 | 1.2436 | 0.335 | 156400 |
| All three groups together | deaths_nat | pre1960 | 1.0641 | 0.8609 | 1.3153 | 0.565 | 156400 |
| One group: hidden | deaths_nat | hidden | 1.2147 | 0.8302 | 1.7771 | 0.316 | 156400 |
| One group: known | deaths_nat | known | 0.9331 | 0.6157 | 1.4142 | 0.744 | 156400 |
| One group: pre1960 | deaths_nat | pre1960 | 0.9699 | 0.7319 | 1.2854 | 0.832 | 156400 |
| All three groups together | deaths_all | hidden | 1.3043 | 0.9312 | 1.8270 | 0.122 | 159360 |
| All three groups together | deaths_all | known | 0.7276 | 0.4404 | 1.2019 | 0.214 | 159360 |
| All three groups together | deaths_all | pre1960 | 1.0971 | 0.8691 | 1.3850 | 0.436 | 159360 |
| One group: hidden | deaths_all | hidden | 1.1338 | 0.7882 | 1.6309 | 0.498 | 159360 |
| One group: known | deaths_all | known | 0.8524 | 0.5451 | 1.3328 | 0.484 | 159360 |
| One group: pre1960 | deaths_all | pre1960 | 0.9359 | 0.6898 | 1.2699 | 0.671 | 159360 |

## Event study (rate ratio relative to the year before the rebuild)

| outcome | years_since_rebuild | rr | lo | hi | p | n_obs | rebuilt_blocks | comparison_blocks |
|---|---|---|---|---|---|---|---|---|
| deaths_nat | -4 or earlier | 0.9546 | 0.7659 | 1.1899 | 0.679 | 62580 | 844 | 3509 |
| deaths_nat | -3 | 0.9656 | 0.7842 | 1.1890 | 0.742 | 62580 | 844 | 3509 |
| deaths_nat | -2 | 0.9235 | 0.7758 | 1.0993 | 0.371 | 62580 | 844 | 3509 |
| deaths_nat | 0 | 0.9347 | 0.7696 | 1.1352 | 0.496 | 62580 | 844 | 3509 |
| deaths_nat | 1 | 0.9198 | 0.7653 | 1.1055 | 0.373 | 62580 | 844 | 3509 |
| deaths_nat | 2 | 0.8371 | 0.6717 | 1.0433 | 0.113 | 62580 | 844 | 3509 |
| deaths_nat | 3 | 0.9686 | 0.7916 | 1.1853 | 0.757 | 62580 | 844 | 3509 |
| deaths_nat | 4 or later | 0.9563 | 0.8144 | 1.1230 | 0.586 | 62580 | 844 | 3509 |
| deaths_all | -4 or earlier | 0.9641 | 0.7733 | 1.2021 | 0.746 | 63780 | 844 | 3509 |
| deaths_all | -3 | 0.9685 | 0.7739 | 1.2120 | 0.780 | 63780 | 844 | 3509 |
| deaths_all | -2 | 0.8706 | 0.7192 | 1.0540 | 0.155 | 63780 | 844 | 3509 |
| deaths_all | 0 | 0.9295 | 0.7669 | 1.1267 | 0.456 | 63780 | 844 | 3509 |
| deaths_all | 1 | 0.9213 | 0.7697 | 1.1027 | 0.371 | 63780 | 844 | 3509 |
| deaths_all | 2 | 0.8408 | 0.6793 | 1.0407 | 0.111 | 63780 | 844 | 3509 |
| deaths_all | 3 | 0.9929 | 0.8085 | 1.2193 | 0.945 | 63780 | 844 | 3509 |
| deaths_all | 4 or later | 0.9754 | 0.8484 | 1.1214 | 0.726 | 63780 | 844 | 3509 |
