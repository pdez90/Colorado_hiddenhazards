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
| hidden | 359 | 14 | 13 | 332 |
| known | 973 | 61 | 30 | 882 |
| pre1960 | 380 | 51 | 109 | 220 |

## Rate ratio per SD of nearby sites still standing (block and year fixed effects)

| model | outcome | term | rr | lo | hi | p | n_obs |
|---|---|---|---|---|---|---|---|
| All three groups together | deaths_nat | hidden | 1.0531 | 0.6717 | 1.6512 | 0.821 | 156400 |
| All three groups together | deaths_nat | known | 0.7641 | 0.4468 | 1.3065 | 0.326 | 156400 |
| All three groups together | deaths_nat | pre1960 | 1.1651 | 0.8812 | 1.5405 | 0.284 | 156400 |
| One group: hidden | deaths_nat | hidden | 0.9552 | 0.5913 | 1.5430 | 0.851 | 156400 |
| One group: known | deaths_nat | known | 0.8667 | 0.5865 | 1.2807 | 0.473 | 156400 |
| One group: pre1960 | deaths_nat | pre1960 | 0.9699 | 0.7319 | 1.2854 | 0.832 | 156400 |
| All three groups together | deaths_all | hidden | 1.1131 | 0.7305 | 1.6960 | 0.618 | 159360 |
| All three groups together | deaths_all | known | 0.6852 | 0.3857 | 1.2173 | 0.197 | 159360 |
| All three groups together | deaths_all | pre1960 | 1.2116 | 0.8938 | 1.6424 | 0.216 | 159360 |
| One group: hidden | deaths_all | hidden | 0.9598 | 0.6049 | 1.5229 | 0.862 | 159360 |
| One group: known | deaths_all | known | 0.8083 | 0.5361 | 1.2188 | 0.310 | 159360 |
| One group: pre1960 | deaths_all | pre1960 | 0.9359 | 0.6898 | 1.2699 | 0.671 | 159360 |

## Event study (rate ratio relative to the year before the rebuild)

| outcome | years_since_rebuild | rr | lo | hi | p | n_obs | rebuilt_blocks | comparison_blocks |
|---|---|---|---|---|---|---|---|---|
| deaths_nat | -4 or earlier | 0.9758 | 0.7962 | 1.1960 | 0.8140 | 71000 | 891 | 3982 |
| deaths_nat | -3 | 0.9726 | 0.8016 | 1.1802 | 0.7790 | 71000 | 891 | 3982 |
| deaths_nat | -2 | 1.0149 | 0.8593 | 1.1988 | 0.8610 | 71000 | 891 | 3982 |
| deaths_nat | 0 | 0.9650 | 0.7898 | 1.1789 | 0.7270 | 71000 | 891 | 3982 |
| deaths_nat | 1 | 0.9397 | 0.7962 | 1.1091 | 0.4620 | 71000 | 891 | 3982 |
| deaths_nat | 2 | 0.8573 | 0.6945 | 1.0584 | 0.1520 | 71000 | 891 | 3982 |
| deaths_nat | 3 | 1.0058 | 0.8344 | 1.2123 | 0.9520 | 71000 | 891 | 3982 |
| deaths_nat | 4 or later | 1.0075 | 0.8648 | 1.1736 | 0.9240 | 71000 | 891 | 3982 |
| deaths_all | -4 or earlier | 0.9776 | 0.7994 | 1.1955 | 0.8250 | 72220 | 891 | 3982 |
| deaths_all | -3 | 0.9871 | 0.8037 | 1.2124 | 0.9020 | 72220 | 891 | 3982 |
| deaths_all | -2 | 0.9613 | 0.8026 | 1.1512 | 0.6680 | 72220 | 891 | 3982 |
| deaths_all | 0 | 0.9255 | 0.7666 | 1.1173 | 0.4200 | 72220 | 891 | 3982 |
| deaths_all | 1 | 0.9472 | 0.8140 | 1.1022 | 0.4830 | 72220 | 891 | 3982 |
| deaths_all | 2 | 0.8441 | 0.6950 | 1.0253 | 0.0876 | 72220 | 891 | 3982 |
| deaths_all | 3 | 1.0301 | 0.8495 | 1.2491 | 0.7630 | 72220 | 891 | 3982 |
| deaths_all | 4 or later | 1.0166 | 0.8951 | 1.1546 | 0.8000 | 72220 | 891 | 3982 |
