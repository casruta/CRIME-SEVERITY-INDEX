"""Check the committed CSI data files and summarize what they contain.

python scripts/explore_data.py            check the files and rewrite Clean Data/SUMMARY.md
python scripts/explore_data.py --check    fail if the files or the summary are wrong
"""

import argparse
import csv
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "Clean Data" / "crime_severity_cleaned.csv"
SUMMARY = ROOT / "Clean Data" / "SUMMARY.md"
# Chart inputs copied from the historical file, which must keep the same values.
COPIES = (
    ROOT / "Analysis" / "data" / "csi-regional-trends.csv",
    ROOT / "Analysis" / "plots" / "06_national_csi_series.csv",
)
FIELDS = ["year", "geography", "metric", "unit", "vector", "value", "decimals"]
CHANGE = "Percent change in "
TOTAL = "Crime severity index"
# One index or rate rounded to 0.01 can move a percentage change by a little more than 0.005.
TOLERANCE = Decimal("0.02")


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        rows = list(reader)
    return reader.fieldnames, rows


def is_metropolitan(geography):
    """Metropolitan areas are named with their province, such as 'Calgary, Alberta'."""
    return ", " in geography


def is_placeholder(geography, metric, value):
    """Statistics Canada has no youth index for metropolitan areas but stores some as 0."""
    return is_metropolitan(geography) and "youth" in metric.lower() and value == 0


def load(path=CLEAN):
    """Return values by geography, metric and year, after checking every row."""
    fields, rows = read_rows(path)
    if fields != FIELDS:
        raise ValueError(f"Unexpected columns: {fields}")
    values, vectors, units = {}, {}, {}
    for row in rows:
        geography, metric, year = row["geography"], row["metric"], int(row["year"])
        key = (geography, metric, year)
        if key in values:
            raise ValueError(f"Duplicate row for {key}")
        if geography != geography.strip() or not geography or not metric:
            raise ValueError(f"Untidy name in {key}")
        if vectors.setdefault((geography, metric), row["vector"]) != row["vector"]:
            raise ValueError(f"More than one vector for {geography}, {metric}")
        if units.setdefault(metric, row["unit"]) != row["unit"]:
            raise ValueError(f"Mixed units in {metric}")
        try:
            value = Decimal(row["value"]) if row["value"] else None
        except InvalidOperation as error:
            raise ValueError(f"Value for {key} is not a number: {row['value']}") from error
        if value is not None:
            if not value.is_finite() or (value < 0 and row["unit"] != "Percent"):
                raise ValueError(f"Impossible value for {key}: {value}")
            if value == 0 and row["unit"] != "Percent" and not is_placeholder(geography, metric, value):
                raise ValueError(f"Unexplained zero for {key}")
            if is_metropolitan(geography) and "youth" in metric.lower() and value != 0:
                raise ValueError(f"Unexpected youth value for a metropolitan area: {key}")
        values[key] = value
    if len(set(vectors.values())) != len(vectors):
        raise ValueError("One vector is used for more than one series")
    return values, units


def check_years(values):
    """Each series must run without a missing year up to the latest year."""
    years = defaultdict(set)
    for geography, metric, year in values:
        years[geography, metric].add(year)
    latest = max(max(series) for series in years.values())
    for series, present in years.items():
        if present != set(range(min(present), latest + 1)):
            raise ValueError(f"Missing years in {series}")


def check_changes(values):
    """Recalculate every published percentage change that has two starting values."""
    names = {metric.lower(): metric for _, metric, _ in values}
    checked = 0
    for (geography, metric, year), published in values.items():
        if not metric.startswith(CHANGE) or published is None:
            continue
        base = names[metric[len(CHANGE):].lower()]
        before, after = (values.get((geography, base, y)) for y in (year - 1, year))
        if not before or after is None:
            if published != 0:
                raise ValueError(f"No values to support {geography}, {metric}, {year}")
            continue
        if abs(100 * (after / before - 1) - published) > TOLERANCE:
            raise ValueError(f"Percentage change does not match its index: {geography}, {metric}, {year}")
        checked += 1
    return checked


def check_copy(path, values):
    """The chart inputs must repeat the historical file exactly."""
    _, rows = read_rows(path)
    for row in rows:
        key = (row["geography"], row["metric"], int(row["year"]))
        if values.get(key) != Decimal(row["value"]):
            raise ValueError(f"{path.name} differs from the historical file for {key}")
    return len(rows)


def table(header, rows, text=("Unit", "Names")):
    align = ["---" if i == 0 or name in text else "---:" for i, name in enumerate(header)]
    return "\n".join("| " + " | ".join(map(str, row)) + " |" for row in [header, align, *rows])


def summary(values, units, checked):
    placeholders = [key for key, value in values.items() if value is not None and is_placeholder(key[0], key[1], value)]
    metrics = sorted(units)
    metric_rows = []
    for metric in metrics:
        series = [(key, value) for key, value in values.items() if key[1] == metric]
        real = [value for key, value in series if value is not None and not is_placeholder(key[0], metric, value)]
        zeros = sum(1 for key in placeholders if key[1] == metric)
        blanks = sum(1 for _, value in series if value is None)
        metric_rows.append((metric, units[metric], f"{len(real):,}", blanks, zeros, f"{min(real):.2f}", f"{max(real):.2f}"))

    totals = defaultdict(dict)
    for (geography, metric, year), value in values.items():
        if metric == TOTAL and value is not None:
            totals[geography][year] = value
    trend_rows = []
    regions = [geography for geography in totals if not is_metropolitan(geography)]
    for geography in ["Canada", *sorted(set(regions) - {"Canada"})]:
        series = totals[geography]
        low, high = (pick(series, key=series.get) for pick in (min, max))
        first, last = min(series), max(series)
        trend_rows.append((geography, f"{series[first]:.2f} ({first})", f"{series[high]:.2f} ({high})",
                           f"{series[low]:.2f} ({low})", f"{series[last]:.2f} ({last})"))

    jumps = []
    for geography, series in totals.items():
        for year in series:
            if year - 1 in series:
                change = 100 * (series[year] / series[year - 1] - 1)
                jumps.append((abs(change), geography, year, series[year - 1], series[year], change))
    jumps.sort(key=lambda jump: (-jump[0], jump[1], jump[2]))
    jump_rows = [(geo, year, f"{before:.2f}", f"{after:.2f}", f"{change:+.1f}%") for _, geo, year, before, after, change in jumps[:10]]

    starts = defaultdict(list)
    for geography, series in totals.items():
        if is_metropolitan(geography):
            starts[min(series)].append(geography.split(" [")[0])
    start_rows = [(year, len(names), "; ".join(sorted(names)) if len(names) < 10 else "All other areas")
                  for year, names in sorted(starts.items())]

    years = [year for _, _, year in values]
    zero_years = sorted({year for _, _, year in placeholders})
    return f"""# What the crime severity data contains

`python scripts/explore_data.py` writes this page from [the historical file](crime_severity_cleaned.csv). Do not edit it by hand. The [data guide](README.md) explains the files, columns and sources.

The file has {len(values):,} rows covering {min(years)}–{max(years)}, {len({key[0] for key in values})} places and {len(metrics)} measures. Every row is unique, every series runs without a missing year, and {checked:,} published percentage changes match the index or rate they come from.

## Values by measure

"Blank" means Statistics Canada marked the value as not available. "Placeholder zeros" are explained below and are left out of the ranges.

{table(("Measure", "Unit", "Values", "Blank", "Placeholder zeros", "Lowest", "Highest"), metric_rows)}

## Placeholder zeros

{len(placeholders):,} youth values for metropolitan areas are stored as 0 in {zero_years[0]}–{zero_years[-1]}. They are not real zeros. Statistics Canada's notes to the table say no youth index is available for metropolitan areas. Leave these rows out of any average, ranking or chart.

## Total CSI by province and territory

Index points, Canada 2006 = 100. The year is in brackets.

{table(("Place", "First", "Highest", "Lowest", "Latest"), trend_rows)}

The 1998 Northwest Territories value includes Nunavut, which is reported separately from 1999.

## Largest one-year changes in total CSI

These ten changes agree with the published percentages. They may reflect changes in reporting as well as in crime.

{table(("Place", "Year", "Year before", "This year", "Change"), jump_rows)}

## When metropolitan areas start

The first year with a total CSI. Averages across all areas are not comparable between years with different numbers of areas.

{table(("First year", "Areas", "Names"), start_rows)}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="check without writing")
    args = parser.parse_args()
    values, units = load()
    check_years(values)
    checked = check_changes(values)
    copied = sum(check_copy(path, values) for path in COPIES)
    text = summary(values, units, checked)
    if args.check:
        if SUMMARY.read_text(encoding="utf-8") != text:
            parser.exit(1, "Clean Data/SUMMARY.md is out of date. Run python scripts/explore_data.py.\n")
    else:
        SUMMARY.write_bytes(text.encode("utf-8"))
    print(f"Checked {len(values):,} rows, {checked:,} percentage changes and {copied} chart values.")


if __name__ == "__main__":
    main()
