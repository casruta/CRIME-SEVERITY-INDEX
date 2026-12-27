# Working in this repository

Follow the [government-data analysis harness](docs/data-analysis-harness.md) and its [tool-selection workflow](docs/TOOL_SELECTION.md). The local bundle is pinned to [upstream revision `5941b33`](https://github.com/casruta/DATA-HARNESS/tree/5941b334e08571747b5de70d1709d335ba4a6e26). Apply the [public records guide](docs/PUBLIC_RECORDS.md). Use only original Government of Canada or Government of Alberta sources. Record the publisher, table or series, release, geography, reference period, units, and revision status. Flag unresolved differences before publishing.

## Research goals

- [Provincial crime severity](README.md#results) tracks total, violent, and non-violent CSI by province and territory and explains which offences contributed to changes where the evidence permits. Keep counts, rates, CSI, and youth measures distinct. Use calendar year 2019 as the pre-COVID baseline for comparison with 2025 in the July 2026 release. The archived regional long-run comparison starts in 2000. Statistics Canada's index reference is 2006 = 100. Check geographic definitions, coverage, changes in reporting and enforcement, and comparability across releases.
- [Public perceptions of crime](README.md#perceptions-and-recorded-crime) investigates the prevalence and possible drivers of beliefs that crime is increasing or Canada is less safe. Record survey question wording, target population, geography, field dates, sample, and uncertainty. Treat national beliefs, neighbourhood crime, personal safety, and victimization as distinct measures. Label observational associations, proposed explanations, and evidence gaps.

## Verification and publication

- Read the [data guide](Clean%20Data/README.md) for each file's columns, source and known problems. Run `python scripts/explore_data.py --check` before using the data.
- Start with [CSI sources and verification](docs/csi-evidence.md). Use the retained 1998–2024 snapshot for the historical analysis and the separate July 2026 extract for the approved 2019–2025 comparison. Calculate each comparison from a single release. Get approval before a further refresh or change to the methodology.
- Publish the full report in [the root README](README.md), including every final chart under `Analysis/plots/` and the methods, source data, and limits of each comparison.
- Before creating or materially redesigning a presentation, recommend formats for the audience and wait for the user's choice unless already specified. Use Python and the [Velocity White Papers style](docs/DATA_VISUALIZATION_STYLE.md) for all new or regenerated charts, including exploratory figures. Align bar values directly below their categories or in a right-hand column. Keep validated chart inputs under `Clean Data/` separate from raw files. Retain the GitHub legibility and accessibility checks.
- Run the [independent review workflow](docs/AGENT_WORKFLOW.md) for report revisions. Verify harness updates with `python -B docs/tools/check_release.py`.
- Run `python scripts/check_csi_snapshot.py`, `python scripts/build_csi_covid_comparison.py --check`, and `python -m unittest discover -s tests -v` from the repository root. For changes to analysis or plots, run the documented build and inspect the affected outputs. Run an affected notebook when editing it. Report reproduction from the committed cleaned snapshot and state whether a raw rebuild was verified.
- Make only requested changes. Allow at most two evidence-backed, in-scope fix-and-test attempts. Preserve checks and record changes to inputs. Report verification coverage and unresolved gaps. Have a human confirm source or method changes against the original publication.

Follow the [data report standard](docs/PLAIN_LANGUAGE.md#data-report-structure) for the research README. Preserve its length and explain calculations under Statistical methods. Run `python -B docs/tools/check_structure.py README.md` before publishing.

## Rebuild the analysis

Contributors can reproduce the analysis from the committed cleaned data, but rebuilding the historical CSV from raw data requires the original archived export. Run these commands from the repository root.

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

## Data changes

GitHub fails any change to a data file that is not in the [approved list](.github/approved-data.txt). Never edit that list or run `python .github/scripts/check_data.py --approve` until Casper has approved that specific data change. When asking, name each file, the old and new values, and the source. Do not merge a change that touches the list without that approval.
