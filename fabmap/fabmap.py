"""FABMAP: EU semiconductor supply chain analytics for hardware product leads.

Source dataset: "European Semiconductor Atlas", RichardStahl99, release 2026.10.1,
open data on EU-27 semiconductor supply chain : fabs, back-end and equipment sites.
License CC BY 4.0. DOI 10.5281/zenodo.23864138.

URL: https://github.com/RichardStahl99/european-semiconductor-atlas

This module works on the committed slice (fabmap/data/sample.csv).

"""

import csv
import statistics
from collections import Counter, defaultdict


def _to_float(value):
    if value is None:
        return None
    value = value.strip()
    if value in ("", "NA", "N/A", "null", "NaN"):
        return None
    try:
        return float(value)
    except ValueError:
        return None


def _to_int(value):
    if value is None:
        return None
    value = value.strip()
    if value in ("", "NA", "N/A", "null", "NaN"):
        return None
    try:
        return int(float(value))
    except ValueError:
        return None


def load_samples(path):
    """Load EU semiconductor fab records from a CSV file."""
    rows = []
    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            rows.append({
                "id": raw["id"].strip(),
                "company": raw["company"].strip(),
                "site_city": raw["site_city"].strip(),
                "country": raw["country"].strip(),
                "country_iso": raw["country_iso"].strip(),
                "in_eu": raw["in_eu"].strip().lower() == "true",
                "category": raw["category"].strip(),
                "materials": raw["materials"].strip(),
                "functions": raw["functions"].strip(),
                "process": raw["process"].strip(),
                "status": raw["status"].strip(),
                "status_group": raw["status_group"].strip(),
                "wafer_size_mm": _to_int(raw["wafer_size_mm"]),
                "finest_node_nm": _to_int(raw["finest_node_nm"]),
                "year_opened": _to_int(raw["year_opened"]),
                "investment_eur_million": _to_float(raw["investment_eur_million"]),
                "employees": _to_int(raw["employees"]),
                "capacity_value": _to_float(raw["capacity_value"]),
                "capacity_unit": raw["capacity_unit"].strip(),
            })
    return rows


def country_summary(rows):
    """Count fabs per country."""
    counts = Counter(r["country"] for r in rows)
    return dict(counts.most_common())


def eu_summary(rows):
    """Count fabs inside vs outside the EU."""
    inside = sum(1 for r in rows if r["in_eu"])
    outside = sum(1 for r in rows if not r["in_eu"])
    return {"in_eu": inside, "outside_eu": outside, "total": len(rows)}


def status_summary(rows):
    """Count fabs by status group."""
    counts = Counter(r["status_group"] for r in rows if r["status_group"])
    return dict(counts.most_common())


def category_summary(rows):
    """Count fabs by category."""
    counts = Counter(r["category"] for r in rows if r["category"])
    return dict(counts.most_common())


def top_companies(rows, n=5):
    """Top n companies by number of fab records."""
    counts = Counter(r["company"] for r in rows)
    return dict(counts.most_common(n))


def finest_node_by_country(rows):
    """Minimum (finest) process node in nm per country."""
    by_country = defaultdict(list)
    for r in rows:
        if r["finest_node_nm"] is not None:
            by_country[r["country"]].append(r["finest_node_nm"])
    return {c: min(v) for c, v in by_country.items() if v}


def total_investment(rows):
    """Sum of disclosed investments in EUR million."""
    vals = [r["investment_eur_million"] for r in rows if r["investment_eur_million"] is not None]
    return round(sum(vals), 2)


def materials_summary(rows):
    """Count fabs by material (split on ';')."""
    counts = Counter()
    for r in rows:
        for m in r["materials"].split(";"):
            m = m.strip()
            if m:
                counts[m] += 1
    return dict(counts.most_common())
