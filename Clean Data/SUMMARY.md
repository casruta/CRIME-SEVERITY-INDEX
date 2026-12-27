# What the crime severity data contains

`python scripts/explore_data.py` writes this page from [the historical file](crime_severity_cleaned.csv). Do not edit it by hand. The [data guide](README.md) explains the files, columns and sources.

The file has 22,908 rows covering 1998–2024, 56 places and 18 measures. Every row is unique, every series runs without a missing year, and 8,451 published percentage changes match the index or rate they come from.

## Values by measure

"Blank" means Statistics Canada marked the value as not available. "Placeholder zeros" are explained below and are left out of the ranges.

| Measure | Unit | Values | Blank | Placeholder zeros | Lowest | Highest |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Crime severity index | Index | 1,283 | 40 | 0 | 41.72 | 526.92 |
| Non-violent crime severity index | Index | 1,283 | 40 | 0 | 36.11 | 513.50 |
| Non-violent weighted clearance rate | Number | 1,283 | 40 | 0 | 11.99 | 70.23 |
| Percent change in crime severity index | Percent | 1,227 | 54 | 0 | -21.89 | 38.55 |
| Percent change in non-violent crime severity index | Percent | 1,227 | 54 | 0 | -27.47 | 37.14 |
| Percent change in non-violent weighted clearance rate | Percent | 1,227 | 96 | 0 | -30.63 | 81.55 |
| Percent change in violent crime severity index | Percent | 1,227 | 54 | 0 | -43.31 | 106.49 |
| Percent change in violent weighted clearance rate | Percent | 1,227 | 54 | 0 | -36.20 | 81.02 |
| Percent change in weighted clearance rate | Percent | 1,227 | 54 | 0 | -32.62 | 81.15 |
| Percent change in youth crime severity index | Percent | 363 | 564 | 164 | -60.68 | 171.21 |
| Percent change in youth non-violent crime severity index | Percent | 363 | 564 | 164 | -51.39 | 140.32 |
| Percent change in youth violent crime severity index | Percent | 363 | 564 | 164 | -70.57 | 252.22 |
| Violent crime severity index | Index | 1,283 | 40 | 0 | 36.87 | 679.79 |
| Violent weighted clearance rate | Number | 1,283 | 40 | 0 | 28.04 | 112.81 |
| Weighted clearance rate | Number | 1,283 | 40 | 0 | 17.01 | 79.29 |
| Youth crime severity index | Index | 377 | 774 | 172 | 19.51 | 613.97 |
| Youth non-violent crime severity index | Index | 377 | 774 | 172 | 16.86 | 918.39 |
| Youth violent crime severity index | Index | 377 | 774 | 172 | 23.14 | 333.67 |

## Placeholder zeros

1,008 youth values for metropolitan areas are stored as 0 in 2005–2010. They are not real zeros. Statistics Canada's notes to the table say no youth index is available for metropolitan areas. Leave these rows out of any average, ranking or chart.

## Total CSI by province and territory

Index points, Canada 2006 = 100. The year is in brackets.

| Place | First | Highest | Lowest | Latest |
| --- | ---: | ---: | ---: | ---: |
| Canada | 118.84 (1998) | 118.84 (1998) | 66.90 (2014) | 77.89 (2024) |
| Alberta | 122.50 (1998) | 124.83 (2003) | 85.31 (2013) | 95.63 (2024) |
| British Columbia | 166.91 (1998) | 166.91 (1998) | 87.06 (2017) | 92.98 (2024) |
| Manitoba | 154.49 (1998) | 163.36 (2004) | 96.68 (2014) | 141.24 (2024) |
| New Brunswick | 89.98 (1998) | 90.04 (1999) | 56.02 (2014) | 84.53 (2024) |
| Newfoundland and Labrador | 76.38 (1998) | 89.25 (2024) | 62.36 (2014) | 89.25 (2024) |
| Northwest Territories | 267.47 (1998) | 526.92 (2024) | 251.87 (2000) | 526.92 (2024) |
| Nova Scotia | 105.40 (1998) | 106.73 (2004) | 62.31 (2016) | 75.45 (2024) |
| Nunavut | 218.81 (1999) | 434.68 (2023) | 218.81 (1999) | 415.23 (2024) |
| Ontario | 100.72 (1998) | 100.72 (1998) | 49.93 (2014) | 60.69 (2024) |
| Prince Edward Island | 73.31 (1998) | 91.03 (2003) | 46.09 (2017) | 72.59 (2024) |
| Quebec | 112.68 (1998) | 112.68 (1998) | 51.75 (2020) | 63.01 (2024) |
| Saskatchewan | 176.20 (1998) | 199.53 (2003) | 125.04 (2014) | 153.85 (2024) |
| Yukon | 226.16 (1998) | 267.74 (2000) | 154.70 (2011) | 209.24 (2024) |

The 1998 Northwest Territories value includes Nunavut, which is reported separately from 1999.

## Largest one-year changes in total CSI

These ten changes agree with the published percentages. They may reflect changes in reporting as well as in crime.

| Place | Year | Year before | This year | Change |
| --- | ---: | ---: | ---: | ---: |
| Belleville-Quinte West, Ontario | 2017 | 55.07 | 76.30 | +38.6% |
| Calgary, Alberta | 2015 | 61.06 | 79.77 | +30.6% |
| Chilliwack, British Columbia | 2023 | 126.76 | 158.90 | +25.4% |
| Yukon | 2019 | 172.62 | 213.59 | +23.7% |
| Windsor, Ontario | 2018 | 70.09 | 85.90 | +22.6% |
| Abbotsford-Mission, British Columbia | 2023 | 87.46 | 106.74 | +22.0% |
| Abbotsford-Mission, British Columbia | 2009 | 143.64 | 112.20 | -21.9% |
| Peterborough, Ontario | 2007 | 79.86 | 62.44 | -21.8% |
| St. John's, Newfoundland and Labrador | 1999 | 101.04 | 79.38 | -21.4% |
| Kamloops, British Columbia | 2024 | 164.96 | 129.87 | -21.3% |

## When metropolitan areas start

The first year with a total CSI. Averages across all areas are not comparable between years with different numbers of areas.

| First year | Areas | Names |
| --- | ---: | --- |
| 1998 | 26 | All other areas |
| 2001 | 2 | Abbotsford-Mission, British Columbia; Kingston, Ontario |
| 2006 | 6 | Barrie, Ontario; Brantford, Ontario; Guelph, Ontario; Kelowna, British Columbia; Moncton, New Brunswick; Peterborough, Ontario |
| 2016 | 2 | Belleville-Quinte West, Ontario; Lethbridge, Alberta |
| 2021 | 6 | Chilliwack, British Columbia; Drummondville, Quebec; Fredericton, New Brunswick; Kamloops, British Columbia; Nanaimo, British Columbia; Red Deer, Alberta |
