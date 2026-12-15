# How has Canada’s Crime Severity Index changed?

## Abstract

Canada’s police-reported Crime Severity Index (CSI) fell **5.9% from 2019 to 2025**. We compared the total, violent and non-violent indices for Canada and all 13 provinces and territories using one Statistics Canada release. [Statistics Canada, 2025 release](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/dq260722a-eng.htm) · [Comparison data](Analysis/data/csi-2019-2025-comparison.csv)

## Key findings

- Canada’s violent CSI rose **7.7%** while its non-violent CSI fell **11.8%**.
- Total CSI rose in seven provinces and territories and fell in six.
- Nunavut recorded the largest increase **(+24.8%)** and Alberta the largest decrease **(−24.7%)**.

## Introduction

The national decline masks differences across regions and offences. We compare 2019, the last full calendar year before COVID-19, with 2025. We also examine longer trends and compare what surveys asked about danger in Canada and crime near home.

## Data sources

Statistics Canada’s July 22, 2026 release of the Uniform Crime Reporting Survey supplies both years. Table 35-10-0026-01 provides 84 observations across 14 geographies, three indices and two years. [Published table](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3510002601) · [Source extract](Analysis/data/statcan-csi-2019-2025.csv)

Statistics Canada revised Canada’s 2024 total CSI from 77.9 to 78.8 between its July 2025 and July 2026 releases. Figures 2–7 use only the archived July 22, 2025 release, covering 1998–2024 nationally. The regional comparisons start in 2000 so every province and territory has a common period after Nunavut separated from the Northwest Territories. [Historical source checks](docs/csi-evidence.md) · [Territorial definitions](https://www150.statcan.gc.ca/n1/pub/85-002-x/2016001/article/14642-eng.htm) · [Revised national series](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/cg-a001-eng.htm)

## Statistical methods

The CSI gives more weight to serious offences and accounts for population size. Statistics Canada derives the weights from sentencing data. It adds up weighted police-reported incidents, divides by the July 1 population estimate and expresses the result relative to Canada in **2006 = 100**. [CSI methodology](https://www.statcan.gc.ca/en/statistical-programs/document/3302_D16_V1)

We calculated changes within each release using unrounded values. We subtracted the earlier index from the later index to get the change in points. We divided that difference by the earlier index and multiplied by 100 to get the percentage change. For example, Alberta’s index fell 15.66 points from 2000 to 2024. Dividing 15.66 by the starting value of 111.29 gives a decline of 14.1% after conversion to a percentage and rounding.

We compared telephone responses across survey years and reported the combined telephone and online sample separately. Subtracting one survey percentage from another gives the difference in percentage points. [Survey evidence and design](docs/crime-perception.md)

## Results

### National indices, 2019–2025

Canada’s total CSI fell from **79.7 in 2019 to 75.0 in 2025**, with a dip in 2020 and a rebound through 2023. Violent CSI rose from **90.2 to 97.2** over the full period, while non-violent CSI fell from **75.8 to 66.8**. [National series, July 2026 release](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/cg-a001-eng.htm) · [Exact observations and changes](Analysis/data/csi-2019-2025-comparison.csv)

![Horizontal bars showing percent change in total CSI from 2019 to 2025. Nunavut rose 24.8%, Alberta fell 24.7%, and Canada fell 5.9%.](Analysis/plots/07_change_2019_2025.png)

**Figure 1.** From 2019 to 2025, Nunavut had the largest increase in total CSI **(+24.8%)** and Alberta the largest decrease **(−24.7%)**. Newfoundland and Labrador and the Northwest Territories had the next largest increases. The hatched bar shows Canada’s percentage change. The table gives totals and component changes from the same release. [Figure and table data](Analysis/data/csi-2019-2025-comparison.csv) · [2025 release, Table 3](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/t003a-eng.htm)

| Geography | 2019 total CSI | 2025 total CSI | Total change | Violent change | Non-violent change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Canada | 79.7 | 75.0 | −5.9% | +7.7% | −11.8% |
| Northwest Territories | 394.5 | 485.9 | +23.2% | +13.2% | +28.8% |
| Nunavut | 369.5 | 461.2 | +24.8% | +12.9% | +32.9% |
| Yukon | 213.6 | 195.4 | −8.5% | +1.3% | −12.3% |
| Saskatchewan | 150.7 | 146.6 | −2.7% | +11.1% | −9.0% |
| Manitoba | 139.6 | 130.0 | −6.9% | +2.5% | −13.1% |
| British Columbia | 104.0 | 92.4 | −11.1% | +7.2% | −16.0% |
| Alberta | 120.3 | 90.6 | −24.7% | −5.8% | −30.2% |
| New Brunswick | 80.2 | 90.4 | +12.6% | +24.4% | +8.2% |
| Newfoundland and Labrador | 71.3 | 88.7 | +24.4% | +26.6% | +24.2% |
| Nova Scotia | 66.0 | 73.0 | +10.5% | +9.2% | +11.3% |
| Prince Edward Island | 64.9 | 68.4 | +5.3% | +9.6% | +4.7% |
| Quebec | 55.9 | 61.6 | +10.1% | +30.2% | −2.7% |
| Ontario | 60.9 | 57.2 | −6.1% | −0.5% | −9.0% |

From 2019 to 2025, British Columbia’s total CSI fell **11.1%** while its violent CSI rose **7.2%**. In Quebec, violent CSI rose **30.2%** while non-violent CSI fell **2.7%**. Each change uses that series’ own 2019 value. [Comparison data](Analysis/data/csi-2019-2025-comparison.csv)

### National trend, 1998–2024

![Total CSI in Canada from 1998 to 2024. The series fell from 118.8 to a low of 66.9 in 2014, rebounded, and ended at 77.9.](Analysis/plots/01_national_trend.png)

**Figure 2.** In the July 2025 archive, Canada’s 2024 total CSI was **34.5% below 1998**, **16.4% above 2014** and **4.1% below 2023**. The line shows annual index points from 1998 to 2024. The starting year changes the conclusion. [Plotted national data](Analysis/plots/06_national_csi_series.csv) · [Archived Chart 1](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg-a001-eng.htm)

![Three national series for total, violent, and non-violent CSI. All reach their historical minimum in 2014 within the displayed period. Violent CSI rises more sharply afterward.](Analysis/plots/06_national_csi_series.png)

**Figure 3.** Canada’s violent CSI rose from **70.7 to 99.9** between 2014 and 2024, while non-violent CSI rose from **65.4 to 69.8**. From 1998 to 2024, the total closely followed non-violent CSI for much of the period. The paths show how the total can ease while violent CSI remains well above its low. [Exact plotted data](Analysis/plots/06_national_csi_series.csv) · [Archived source](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg-a001-eng.htm)

![Component-only comparison of violent and non-violent CSI in Canada. Violent CSI ended at 99.9 in 2024 and non-violent CSI ended at 69.8.](Analysis/plots/05_violent_nonviolent.png)

**Figure 4.** From 1998 to 2024, Canada’s non-violent CSI fell from **126.9 to 69.8**, while violent CSI rose from **97.8 to 99.9**. Each line uses its own Canadian reference of 100 in 2006. Estimating offence contributions requires the underlying weighted observations. [Plotted component data](Analysis/plots/06_national_csi_series.csv) · [Archived source](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg-a001-eng.htm)

### Provincial and territorial trends

![Thirteen panels show annual total CSI from 2000 to 2024 with a dashed Canada reference. Each panel uses its own vertical scale.](Analysis/plots/02_provincial_trends.png)

**Figure 5.** Between 2019 and 2024, total CSI fell **20.5% in Alberta** and rose **25.1% in Newfoundland and Labrador** in the archived series. Each panel shows one province or territory from 2000 to 2024 alongside the same dashed Canadian series. Vertical scales differ. Compare levels using index values or Figure 6. [Exact panel data](Analysis/data/csi-regional-trends.csv) · [Full-size figure](Analysis/plots/02_provincial_trends.png) · [Historical profiles and checks](docs/csi-provincial-profiles.md)

![The 2024 jurisdiction ranking ranges from 526.9 in the Northwest Territories to 60.7 in Ontario. The dashed Canada reference is 77.9.](Analysis/plots/03_2024_rankings.png)

**Figure 6.** In the archived 2024 ranking, total CSI ranged from **60.7 in Ontario to 526.9 in the Northwest Territories**. The table below retains Statistics Canada’s whole-percent rounding for changes since 2023. The first results table gives the latest 2025 levels. [Ranking data](Analysis/data/csi-provincial-changes.csv) · [Archived Table 3](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t003a-eng.htm)

| Province or territory | 2024 total CSI | Change from 2023 |
| --- | ---: | ---: |
| Northwest Territories | 526.9 | +9% |
| Nunavut | 415.2 | −4% |
| Yukon | 209.2 | −4% |
| Saskatchewan | 153.9 | −5% |
| Manitoba | 141.2 | −4% |
| Alberta | 95.6 | −9% |
| British Columbia | 93.0 | −11% |
| Newfoundland and Labrador | 89.3 | +2% |
| New Brunswick | 84.5 | −4% |
| Nova Scotia | 75.5 | +1% |
| Prince Edward Island | 72.6 | −2% |
| Quebec | 63.0 | +1% |
| Ontario | 60.7 | −1% |

![Diverging bars show 2000–2024 changes in total CSI points. Ten jurisdictions fell, while Newfoundland and Labrador, the Northwest Territories, and Nunavut rose.](Analysis/plots/04_change_2000_2024.png)

**Figure 7.** Total CSI fell in ten of 13 provinces and territories between 2000 and 2024, but rose in all 13 between 2014 and 2024. Bar length shows the change in index points since 2000. Labels also give the percentage change since 2000. Alberta went from **111.29 to 95.63**, down **15.66 points** or **14.1%**. [Exact inputs and calculations](Analysis/data/csi-provincial-changes.csv) · [Archived 2014–2024 comparison](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t003a-eng.htm)

### Offences behind the decline

Fewer break-ins contributed most to Canada’s CSI decline from **2024 to 2025**. The police-reported rate of breaking and entering fell in all provinces and territories. More shoplifting of $5,000 or under partly offset the national decline. The table compares 2019 and 2025 rates from one release in incidents per 100,000 people. [Latest annual analysis](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/dq260722a-eng.htm) · [Source table and downloadable data](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/cg-a004-eng.htm)

| Selected police-reported offence | 2019 rate | 2025 rate |
| --- | ---: | ---: |
| Breaking and entering | 429 | 264 |
| Motor vehicle theft | 231 | 201 |
| Robbery | 62 | 55 |
| Shoplifting of $5,000 or under | 373 | 502 |
| Other theft of $5,000 or under | 1,129 | 805 |

The rates show how often police recorded each offence per 100,000 people. The [offence evidence notes](docs/csi-offence-evidence.md) distinguish these rates from the weighted contributions to the annual CSI change.

### Perceptions and recorded crime

The danger survey and the CSI cover different periods and measure different things, so their trends cannot be compared directly. The Canadian Security Intelligence Service (CSIS) asked whether Canada had become more dangerous over five years. The share of telephone respondents who answered yes rose from **26% in 2018 to 49% in 2026**. The CSI comparison covers police-reported crime severity in 2019 and 2025. Other surveys asked about the national crime rate or crime near home.

| Survey and measure | Result | Scope and uncertainty |
| --- | --- | --- |
| CSIS, overall danger in Canada over five years | **26%** said more dangerous in the 2018 telephone sample and **49%** in the 2026 telephone sample, a difference of 23 percentage points. The combined 2026 sample reported **52%**. | CSIS asked about broad danger in a security survey. The 2026 wave had 2,051 respondents across telephone and online collection. Compare the telephone samples across 2018 and 2026. [Chart 1 and Table 3](https://epe.lac-bac.gc.ca/100/200/301/pwgsc-tpsgc/por-ef/canadian_security_intelligence_service/2026/074-25-e/074-25_report.html?nodisclaimer=1) |
| 2016 National Justice Survey, national crime rate over five years | **45%** said the rate had increased. That rose to **58%** among people who reported experiencing violent crime. | The national survey had 4,200 respondents. The victimization comparison is an association. This is the latest directly comparable national crime-rate perception item identified in the project sources. [Question Q1A](https://publications.gc.ca/collections/collection_2018/jus/J4-52-2017-eng.pdf#page=27) |
| 2019 General Social Survey, crime in one’s neighbourhood over five years | **19.1%** said it had increased (95% CI 18.3–20.0%). **73.6%** said it had stayed the same (95% CI 72.6–74.6%). | The item concerns the respondent’s neighbourhood and uses survey weights and question-level exclusions. [Statistics Canada, Table 8](https://www150.statcan.gc.ca/n1/pub/85-002-x/2021001/article/00014/tbl/tbl08-eng.htm) |

In the 2016 National Justice Survey, respondents who had experienced violent crime were 13 percentage points more likely than respondents overall to say the national crime rate had increased. We calculated this gap by subtracting 45% from 58%. [Survey analysis and other comparisons](docs/crime-perception.md) · [Survey observations and source locations](docs/crime-perception-data.csv)

## Reproducibility

Readers can reproduce the analysis from the committed cleaned data, but rebuilding the historical CSV from raw data requires the original archived export. Run these commands from the repository root.

```sh
python -m pip install -r requirements-charts.txt
python scripts/check_csi_snapshot.py
python scripts/build_csi_profiles.py --check
python scripts/build_csi_covid_comparison.py --check
python -m unittest discover -s tests -v
python scripts/plot_national_csi.py
python scripts/build_csi_covid_comparison.py
```

The [analysis notebook](Analysis/02_Analysis.ipynb) generates Figures 2 and 4–7 and exports the values for each regional panel. Run it in the `Analysis/` directory with pandas installed. Its inputs are the [committed historical CSV](Clean%20Data/crime_severity_cleaned.csv) and [derived provincial comparisons](Analysis/data/csi-provincial-changes.csv). The [source notes](docs/csi-evidence.md) document verification coverage for each release and how to reproduce the pre-COVID extract.

## Disclosures

This AI-assisted report uses published aggregate data. The percentage changes are calculations from Statistics Canada’s published indices.
