# Data guide

This guide covers every data file behind the [report](../README.md). The [summary](SUMMARY.md) shows ranges, trends and oddities. Data files change only with Casper's approval.

## Files

| File | What it holds | Rows | Years | Unique row |
| --- | --- | ---: | --- | --- |
| [crime_severity_cleaned.csv](crime_severity_cleaned.csv) | All 18 measures for Canada, 13 provinces and territories and 42 metropolitan areas, July 2025 release | 22,908 | 1998–2024 | year, geography, metric |
| [statcan-csi-2019-2025.csv](../Analysis/data/statcan-csi-2019-2025.csv) | Total, violent and non-violent CSI by province and territory, July 2026 release | 84 | 2019 and 2025 | year, geography, measure |
| [csi-2019-2025-comparison.csv](../Analysis/data/csi-2019-2025-comparison.csv) | Changes calculated from the 2026 file | 42 | 2019 to 2025 | geography, measure |
| [csi-provincial-changes.csv](../Analysis/data/csi-provincial-changes.csv) | Changes to 2024 calculated from the historical file, with several starting years | 168 | 2000–2024 | geography, measure, baseline_year |
| [csi-regional-trends.csv](../Analysis/data/csi-regional-trends.csv) | Total CSI drawn in Figure 5, copied from the historical file | 350 | 2000–2024 | year, geography |
| [06_national_csi_series.csv](../Analysis/plots/06_national_csi_series.csv) | Canada's three indices drawn in Figure 3, copied from the historical file | 81 | 1998–2024 | year, metric |
| [crime-perception-data.csv](../docs/crime-perception-data.csv) | Survey answers and related rates, explained in the [survey notes](../docs/crime-perception.md) | 44 | 2010–2026 | See the source columns in each row |

The files in `tests/fixtures/` are published charts and figures used to check these data.

## Which file to use

Use the historical file for trends up to 2024 and the 2026 file for 2019 compared with 2025. Do not join them. Statistics Canada revises recent years in each release, so Canada's 2024 total CSI is 77.89 in the historical file and 78.84 in the July 2026 release.

```python
import csv

with open("Clean Data/crime_severity_cleaned.csv", encoding="utf-8", newline="") as source:
    rows = [row for row in csv.DictReader(source) if row["value"]]
```

## Columns in the historical file

| Column | Type | Meaning |
| --- | --- | --- |
| year | Whole number | Calendar year |
| geography | Text | Place name. Metropolitan areas include the province, such as `Calgary, Alberta` |
| metric | Text | One of the 18 measures in the [summary](SUMMARY.md#values-by-measure) |
| unit | Text | `Index` (Canada 2006 = 100), `Number` (weighted clearance rate) or `Percent` (change from the year before) |
| vector | Text | Statistics Canada's identifier for the series |
| value | Decimal number | The published value. Blank means not available |
| decimals | Whole number | Decimal places Statistics Canada publishes, always 2 |

## Columns in the other files

| Column | Meaning |
| --- | --- |
| measure | Total, Violent or Non-violent CSI. The survey file uses it for the survey question or rate |
| dguid | Statistics Canada's identifier for the place |
| status | Statistics Canada's note on the value. Blank means no note |
| baseline_year, end_year, comparison_year | First and last year compared |
| baseline_csi, end_csi, comparison_csi | Index points in those years |
| change_points | Last value minus first value, in index points |
| change_percent | That change divided by the first value, times 100 |
| reference_year, response, estimate, unit | Survey or data year, answer, result and its unit |
| ci_95_lower, ci_95_upper | 95% confidence interval. Blank means none is recorded |
| comparison_period, survey_mode, population_or_denominator | Period asked about, how people answered, and who was counted |
| source_location, source_url | Where the figure appears and its link |

## Source

Every CSI value comes from Statistics Canada, [Table 35-10-0026-01](https://doi.org/10.25318/3510002601-eng), Uniform Crime Reporting Survey. The historical file is the July 22, 2025 release. The 2026 file is the July 22, 2026 release, retrieved December 9, 2026. The [source notes](../docs/csi-evidence.md) give file fingerprints and checks.

On December 27, 2026, the historical file was compared with the July 2026 release. All 22,908 rows matched a published series and year. Every value for 1998–2021 was identical. In 2022–2024, 1,543 values differed because Statistics Canada had revised them, and they were left as they were.

## Known gaps and cautions

- **Youth values for metropolitan areas are not usable.** Statistics Canada says none are available, yet the table stores 1,008 of them as 0 for 2005–2010. The rest are blank.
- The original July 2025 download, `Severe Data.csv`, is not in the repository. The [cleaning notebook](../Notebooks/01_Data_Cleaning.ipynb) needs it to run. The retrieval date was not recorded.
- The 1998 Northwest Territories values include Nunavut.
- Statistics Canada says the 2013 values for Saint John and Moncton are not comparable with other years, nor are values from 2014 on with earlier ones, because policing boundaries moved.
- One place name keeps its area codes, `Ottawa-Gatineau, Ontario/Quebec [24505/35505]`. Its Ontario and Quebec parts are also listed separately, so do not add the three together.
- Metropolitan areas are already counted in their province.

## Check the data

```sh
python scripts/explore_data.py --check
```

This checks for duplicates, missing years, mixed units, impossible values and percentages that do not match their index. It also confirms that the chart copies match the historical file. Run it without `--check` to rewrite the summary after an approved data change.
