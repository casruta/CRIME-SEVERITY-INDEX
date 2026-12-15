"""Shared Velocity figures for the CSI notebook and command-line renders."""
from pathlib import Path
import sys
from decimal import Decimal, ROUND_HALF_UP

import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "docs" / "tools"))
from chart_labels import aligned_values, check_labels

NAVY, RUST, GREEN = "#1A3A6E", "#B23F15", "#356B4F"
INK, MUTED, PAPER = "#0B0C0F", "#5E5F66", "#F7F4ED"


def setup():
    for font in (ROOT / "docs/fonts").glob("*.ttf"):
        font_manager.fontManager.addfont(font)
    for name in ("Inter", "JetBrains Mono"):
        font_manager.findfont(name, fallback_to_default=False)
    plt.style.use(ROOT / "docs/styles/velocity.mplstyle")
    plt.rcParams["figure.constrained_layout.use"] = False


def canvas(title, subtitle, height=4.2, release="July 2025"):
    setup()
    fig = plt.figure(figsize=(6.4, height))
    fig.text(.035, 1-.16/height, title, va="top", fontsize=18.72, weight="bold")
    fig.text(.035, 1-.55/height, subtitle, va="top", color=MUTED)
    fig.text(.035, .14/height, f"Source · Statistics Canada, table 35-10-0026-01, {release}",
             fontsize=9.36, family="JetBrains Mono", color=MUTED)
    return fig


def national(title, legend=False):
    fig = canvas(title, "Canada, 1998–2024  ·  Crime Severity Index (2006 = 100)")
    ax = fig.add_axes((.12, .19, .82, .51 if legend else .59))
    ax.axhline(100, color=MUTED, linewidth=1, linestyle=":")
    ax.set_xticks([1998, 2006, 2014, 2019, 2024])
    ax.set_xlim(1997, 2025)
    ax.set_ylim(55, 132)
    ax.set_yticks([60, 80, 100, 120])
    return fig, ax


def bars(title, subtitle, names, values, ticks, unit, *, ranking=False,
         percentages=None, release="July 2025"):
    fig = canvas(title, subtitle, height=7, release=release)
    ax = fig.add_axes((.36, .16, .39 if percentages is not None else .49, .69))
    names = [name.replace("Newfoundland and Labrador", "Newfoundland\nand Labrador")
             for name in names]
    positions = range(len(names))
    colours = [NAVY if ranking or v > 0 else RUST for v in values]
    marks = ax.barh(positions, values, color=colours, height=.6)
    if "Canada" in names:
        mark = marks[names.index("Canada")]
        mark.set_hatch("//")
        mark.set_edgecolor(PAPER)
    ax.set_yticks(positions, names, color=INK)
    ax.set_ylim(-.5, len(names)-.5)
    ax.set_xticks(ticks)
    ax.set_xlim(ticks[0], ticks[-1])
    ax.set_xlabel(unit, labelpad=8)
    ax.tick_params(axis="y", length=0, pad=8)
    ax.grid(False)
    ax.grid(axis="x")
    ax.axvline(0, color=MUTED, linewidth=1)
    rounded = [Decimal(str(v)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP) for v in values]
    labels = aligned_values(ax, positions, rounded, horizontal=True, offset=52,
                            decimals=1, signed=not ranking,
                            suffix="%" if unit.endswith("(%)") else "")
    if percentages is not None:
        for label, percent in zip(labels, percentages, strict=True):
            label.set_text(f"{label.get_text()} ({percent})")
            label.set_position((104, 0))
    check_labels(fig, labels)
    return fig, ax
