"""RACEOPS: race operations analytics for the Monaco Grand Prix.

Source dataset: "Formula 1 World Championship (1950 - 2026)" via the Jolpica F1
API (successor to the Ergast API), circuit = monaco, seasons 2014-2024.
API root: https://api.jolpi.ca/ergast/f1/
Dataset page: https://www.kaggle.com/datasets/samuelpombourcq/formula-1-world-championship-1950-2026

This module works on the committed slice (raceops/data/sample.csv).
"""

import csv
import statistics
from collections import Counter, defaultdict


def _to_int(value):
    if value is None:
        return None
    value = value.strip()
    if value in ("", "NA", "N/A", "null", "NaN", "\\N"):
        return None
    return int(value)


def _to_float(value):
    if value is None:
        return None
    value = value.strip()
    if value in ("", "NA", "N/A", "null", "NaN", "\\N"):
        return None
    return float(value)


def load_samples(path):
    """Load Monaco Grand Prix results from a CSV file."""
    rows = []
    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            rows.append({
                "season": int(raw["season"]),
                "round": int(raw["round"]),
                "race_name": raw["race_name"].strip(),
                "date": raw["date"].strip(),
                "driver": raw["driver"].strip(),
                "driver_id": raw["driver_id"].strip(),
                "constructor": raw["constructor"].strip(),
                "grid": _to_int(raw["grid"]),
                "position": _to_int(raw["position"]),
                "points": _to_float(raw["points"]),
                "status": raw["status"].strip(),
                "laps": _to_int(raw["laps"]),
            })
    return rows


def race_winners(rows):
    """Return one row per season with the race winner."""
    by_season = defaultdict(list)
    for row in rows:
        by_season[row["season"]].append(row)
    winners = []
    for season in sorted(by_season):
        candidates = [r for r in by_season[season] if r["position"] == 1]
        if candidates:
            w = candidates[0]
            winners.append({"season": season, "driver": w["driver"], "constructor": w["constructor"], "grid": w["grid"]})
    return winners


def constructor_wins(rows):
    """Count wins per constructor."""
    wins = Counter()
    for row in rows:
        if row["position"] == 1:
            wins[row["constructor"]] += 1
    return dict(wins.most_common())


def dnf_rate(rows):
    """Share of entries that did not finish (status != Finished)."""
    if not rows:
        return 0.0
    dnf = sum(1 for r in rows if r["status"] != "Finished")
    return round(dnf / len(rows), 3)


def pole_to_win(rows):
    """How often the pole sitter (grid 1) won."""
    poles = [r for r in rows if r["grid"] == 1]
    if not poles:
        return 0.0
    wins = sum(1 for r in poles if r["position"] == 1)
    return round(wins / len(poles), 3)


def grid_gain(rows):
    """Mean positions gained (grid - finish) among classified finishers."""
    gains = []
    for row in rows:
        if row["grid"] is not None and row["position"] is not None and row["status"] == "Finished":
            gains.append(row["grid"] - row["position"])
    if not gains:
        return 0.0
    return round(statistics.fmean(gains), 2)


def top_constructors(rows, n=3):
    """Top n constructors by number of entries."""
    counts = Counter(r["constructor"] for r in rows)
    return dict(counts.most_common(n))


def seasons_covered(rows):
    return sorted({r["season"] for r in rows})
