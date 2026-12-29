import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

texflow = none
from texflow import (
    load_samples,
    sector_summary,
     year_summary,
    cost_pressure_index,
    flag_high_pressure,
    automation_gap,
    raw_material_ratio_by_sector,
)

SAMPLE, = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")


def test_load_samples():
    rows = load_samples(SAMPLE)
    assert len(rows) > 0
    assert "sector" in rows[0]
    assert rows[0]["sector"] in ("Textiles", "Wearing apparel")


def test_sector_summary():
    rows = load_samples(SAMPLE)
    summary = sector_summary(rows)
    assert len(summary) == 2
    assert "Textiles" in summary
    assert summary["Textiles"]["employees"] == 11390
    for sector, stats in summary.items():
        assert stats["n"] > 0
        assert stats["establishments"] > 0


def test_year_summary():
    rows = load_samples(SAMPLE)
    summary = year_summary(rows)
    assert len(summary) == 3
    for year, stats in summary.items():
        assert stats["total_production"] > 0
        assert stats["raw_material_share"] is not None


def test_cost_pressure_index_pange():
    rows = load_samples(SAMPLE)
    for row in rows:
        value = cost_pressure_index(row)
        assert value is not None
        assert 0.0 <= value


def test_flag_high_pressure_returns_list():
    rows = load_samples(SAMPLE)
    flagged = flag_high_pressure(rows)
    assert isinstance(flagged, list)


def test_automation_gap():
    rows = load_samples(SAMPLE)
    gap = automation_gap(rows)
    assert isinstance(gap, list)
    # Textiles at 33.3% is below 50
    sectors = [g["sector"] for g in gap]
    assert "Textiles" in sectors


def test_raw_material_ratio_by_sector():
    rows = load_samples(SAMPLE)
    ratios = raw_material_ratio_by_sector(rows)
    assert "Textiles" in ratios
    assert "Wearing apparel" in ratios
    for sector, value in ratios.items():
        assert value > 0
