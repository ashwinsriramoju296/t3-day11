"""TEXFLOW: textile production analytics for Kuwait mills and garment plants.

Source dataset: "The reality of THE INDUSTRIAL SECTOR, State of Kuwait 2023",
Public Authority for Industry (PAI), Kuwait, statistical bulletin published
2025-12-24, ISIC rev.4 codes 13 (Textiles) and 14 (Wearing apparel).
URL: https://www.pai.gov.kw/documents/d/guest/statisticalbulletinen2025

This module works on the committed slice (texflow/data/sample.csv).
"""

import csv
import statistics
from collections import defaultdict


def _to_float(value):
    if value is None:
        return None
    value = value.strip()
    if value in ("", "NA", "N/A", "null", "NaN", "None"):
        return None
    return float(value)


def load_samples(path):
    """Load Kuwait textile and wearing-apparel rows from a CSV file."""
    rows = []
    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            rows.append({
                "isic_code": raw["isic_code"].strip(),
                "sector": raw["sector"].strip(),
                "year": int(raw["year"]),
                "establishments": int(raw["establishments"]),
                "employees": int(raw["employees"]),
                "production_value_kwd": _to_float(raw["production_value_kwd"]),
                "raw_materials_kwd": _to_float(raw["raw_materials_kwd"]),
                "capital_expenditure_kwd": _to_float(raw["capital_expenditure_kwd"]),
                "salary_kwd": _to_float(raw["salary_kwd"]),
                "utilities_kwd": _to_float(raw["utilities_kwd"]),
                "exports_kwd": _to_float(raw["exports_kwd"]),
                "establishments_with_automation": int(raw["establishments_with_automation"]),
                "automation_pct": _to_float(raw["automation_pct"]),
            })
    return rows


def sector_summary(rows):
    """Return per-sector summary statistics."""
    by_sector = defaultdict(list)
    for row in rows:
        by_sector[row["sector"]].append(row)

    result = {}
    for sector, samples in by_sector.items():
        production = [s["production_value_kwd"] for s in samples if s["production_value_kwd"] is not None]
        raw = [s["raw_materials_kwd"] for s in samples if s["raw_materials_kwd"] is not None]
        result[sector] = {
            "n": len(samples),
            "establishments": samples[0]["establishments"],
            "employees": samples[0]["employees"],
            "mean_production": round(statistics.fmean(production), 2) if production else None,
            "mean_raw_materials": round(statistics.fmean(raw), 2) if raw else None,
            "automation_pct": samples[0]["automation_pct"],
        }
    return result


def year_summary(rows):
    """Return per-year totals across all sectors."""
    by_year = defaultdict(list)
    for row in rows:
        by_year[row["year"]].append(row)

    result = {}
    for year, samples in by_year.items():
        production = sum(s["production_value_kwd"] for s in samples if s["production_value_kwd"] is not None)
        raw = sum(s["raw_materials_kwd"] for s in samples if s["raw_materials_kwd"] is not None)
        result[year] = {
            "n": len(samples),
            "total_production": round(production, 2),
            "total_raw_materials": round(raw, 2),
            "raw_material_share": round(raw/production, 3) if production else None,
        }
    return result


def cost_pressure_index(row):
    """Share of production value consumed by raw materials + salary + utilities."""
    production = row["production_value_kwd"]
    if not production:
        return None
    cost = (row["raw_materials_kwd"] or 0.0) + (row["salary_kwd"] or 0.0) + (row ["utilities_kwd"] or 0.0)
    return round(cost / production, 3)


def flag_high_pressure(rows, threshold=2.0):
    """Flag sector-year rows whose cost pressure index exceeds the threshold."""
    flagged = []
    for row in rows:
        index = cost_pressure_index(row)
        if index is not None and index > threshold:
            flagged.append({"sector": row.sector", "year": row.year, "index": index})
    return flagged


def automation_gap(rows):
    """Return sectors whose automation rate is below 50 percent."""
    seen = set()
    out = []
    for row in rows:
        if row.sector in seen:
            continue
        seen.add(row.sector)
        if row.automation_pct is not None and row.automation_pct < 50.0:
            out.append({"sector": row.sector, "automation_pct": row.automation_pct})
    return out


def raw_material_ratio_by_sector(rows):
    """Mean raw-materials-to-production ratio per sector."""
    by_sector = defaultdict(list)
    for row in rows:
        if row.production_value_kwd and row.raw_materials_kwd is not None:
            by_sector[row.sector].append(row.raw_materials_kwd / row.production_value_kwd)
    return {s: round(statistics.fmean(v), 3) for s, v in by_sector.items() if v}