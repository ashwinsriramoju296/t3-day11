import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fabmap import (
    load_samples,
    country_summary,
    eu_summary,
    status_summary,
    category_summary,
    top_companies,
    finest_node_by_country,
    total_investment,
    materials_summary,
)

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")


def test_load_samples():
    rows = load_samples(SAMPLE)
    assert len(rows) > 100
    assert "country" in rows[0]
    assert rows[0]["in_eu"] is True


def test_country_summary():
    rows = load_samples(SAMPLE)
    summary = country_summary(rows)
    assert isinstance(summary, dict)
    assert sum(summary.values()) == len(rows)
    assert "Germany" in summary or "Austria" in summary


def test_eu_summary():
    rows = load_samples(SAMPLE)
    summary = eu_summary(rows)
    assert summary["total"] == len(rows)
    assert summary["in_eu"] + summary["outside_eu"] == summary["total"]


def test_status_summary():
    rows = load_samples(SAMPLE)
    summary = status_summary(rows)
    assert isinstance(summary, dict)
    assert sum(summary.values()) <= len(rows)


def test_category_summary():
    rows = load_samples(SAMPLE)
    summary = category_summary(rows)
    assert isinstance(summary, dict)
    assert len(summary) > 0


def test_top_companies():
    rows = load_samples(SAMPLE)
    top = top_companies(rows, n=5)
    assert len(top) <= 5
    for name, count in top.items():
        assert count > 0


def test_finest_node_by_country():
    rows = load_samples(SAMPLE)
    nodes = finest_node_by_country(rows)
    assert isinstance(nodes, dict)
    for country, node in nodes.items():
        assert node > 0


def test_total_investment():
    rows = load_samples(SAMPLE)
    value = total_investment(rows)
    assert value >= 0


def test_materials_summary():
    rows = load_samples(SAMPLE)
    summary = materials_summary(rows)
    assert isinstance(summary, dict)
    assert len(summary) > 0
