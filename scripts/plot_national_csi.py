"""Render the Canada CSI series from the retained 1998–2024 snapshot."""

import csv
from pathlib import Path

from csi_style import NAVY, RUST, GREEN, national

from check_csi_snapshot import verify_archived_charts


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Analysis" / "plots" / "06_national_csi_series"
YEARS = range(1998, 2025)
SERIES = {
    "Crime severity index": ("v44312461", "Total", NAVY, "-"),
    "Violent crime severity index": ("v44312463", "Violent", RUST, "--"),
    "Non-violent crime severity index": ("v44312465", "Non-violent", GREEN, "-."),
}


def export_plot_rows(path, values):
    with path.open("w", encoding="utf-8", newline="") as target:
        writer = csv.writer(target, lineterminator="\n")
        writer.writerow(["year", "geography", "metric", "unit", "vector", "value"])
        for year in YEARS:
            for metric, (vector, *_style) in SERIES.items():
                writer.writerow([year, "Canada", metric, "Index", vector,
                                 values["Canada", metric, year]])


def render_chart(path, values):
    figure, axes = national("Crime severity in Canada", legend=True)
    for metric, (_vector, label, colour, style) in SERIES.items():
        axes.plot(YEARS, [values["Canada", metric, year] for year in YEARS], label=label,
                  color=colour, linestyle=style, linewidth=1.6)
    figure.legend(loc="upper left", bbox_to_anchor=(.02, .80), ncols=3)
    figure.savefig(path)


def main():
    values = verify_archived_charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    export_plot_rows(OUTPUT.with_suffix(".csv"), values)
    render_chart(OUTPUT.with_suffix(".png"), values)


if __name__ == "__main__":
    main()
