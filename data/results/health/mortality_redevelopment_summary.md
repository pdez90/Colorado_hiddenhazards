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
| hidden | 315 | 12 | 11 | 292 |
| known | 940 | 53 | 28 | 859 |
| pre1960 | 380 | 51 | 109 | 220 |

## Rate ratio per SD of nearby sites still standing (block and year fixed effects)

| model | outcome | term | rr | lo | hi | p | n_obs |
|---|---|---|---|---|---|---|---|
| All three groups together | deaths_nat | hidden | 1.3297 | 0.9275 | 1.9063 | 0.121 | 156400 |
| All three groups together | deaths_nat | known | 0.8093 | 0.5265 | 1.2442 | 0.335 | 156400 |
| All three groups together | deaths_nat | pre1960 | 1.0641 | 0.8609 | 1.3153 | 0.565 | 156400 |
| One group: hidden | deaths_nat | hidden | 1.2140 | 0.8307 | 1.7743 | 0.316 | 156400 |
| One group: known | deaths_nat | known | 0.9330 | 0.6150 | 1.4153 | 0.744 | 156400 |
| One group: pre1960 | deaths_nat | pre1960 | 0.9699 | 0.7319 | 1.2854 | 0.832 | 156400 |
| All three groups together | deaths_all | hidden | 1.3034 | 0.9313 | 1.8240 | 0.122 | 159360 |
| All three groups together | deaths_all | known | 0.7271 | 0.4396 | 1.2024 | 0.214 | 159360 |
| All three groups together | deaths_all | pre1960 | 1.0971 | 0.8691 | 1.3850 | 0.436 | 159360 |
| One group: hidden | deaths_all | hidden | 1.1334 | 0.7887 | 1.6288 | 0.498 | 159360 |
| One group: known | deaths_all | known | 0.8521 | 0.5444 | 1.3336 | 0.484 | 159360 |
| One group: pre1960 | deaths_all | pre1960 | 0.9359 | 0.6898 | 1.2699 | 0.671 | 159360 |

## Event study (rate ratio relative to the year before the rebuild)

| outcome | years_since_rebuild | rr | lo | hi | p | n_obs | rebuilt_blocks | comparison_blocks |
|---|---|---|---|---|---|---|---|---|
| deaths_nat | -4 or earlier | 0.9546 | 0.7660 | 1.1897 | 0.679 | 62080 | 844 | 3482 |
| deaths_nat | -3 | 0.9655 | 0.7841 | 1.1887 | 0.740 | 62080 | 844 | 3482 |
| deaths_nat | -2 | 0.9227 | 0.7751 | 1.0984 | 0.366 | 62080 | 844 | 3482 |
| deaths_nat | 0 | 0.9351 | 0.7700 | 1.1354 | 0.498 | 62080 | 844 | 3482 |
| deaths_nat | 1 | 0.9206 | 0.7659 | 1.1064 | 0.378 | 62080 | 844 | 3482 |
| deaths_nat | 2 | 0.8370 | 0.6717 | 1.0430 | 0.113 | 62080 | 844 | 3482 |
| deaths_nat | 3 | 0.9682 | 0.7912 | 1.1847 | 0.753 | 62080 | 844 | 3482 |
| deaths_nat | 4 or later | 0.9564 | 0.8145 | 1.1230 | 0.587 | 62080 | 844 | 3482 |
| deaths_all | -4 or earlier | 0.9641 | 0.7734 | 1.2018 | 0.745 | 63280 | 844 | 3482 |
| deaths_all | -3 | 0.9683 | 0.7740 | 1.2115 | 0.778 | 63280 | 844 | 3482 |
| deaths_all | -2 | 0.8702 | 0.7190 | 1.0532 | 0.153 | 63280 | 844 | 3482 |
| deaths_all | 0 | 0.9297 | 0.7673 | 1.1265 | 0.457 | 63280 | 844 | 3482 |
| deaths_all | 1 | 0.9217 | 0.7700 | 1.1032 | 0.374 | 63280 | 844 | 3482 |
| deaths_all | 2 | 0.8410 | 0.6797 | 1.0405 | 0.111 | 63280 | 844 | 3482 |
| deaths_all | 3 | 0.9928 | 0.8086 | 1.2191 | 0.945 | 63280 | 844 | 3482 |
| deaths_all | 4 or later | 0.9760 | 0.8492 | 1.1218 | 0.732 | 63280 | 844 | 3482 |
