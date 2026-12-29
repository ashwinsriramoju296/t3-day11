import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from raceops import (
    load_samples,
    race_winners,
    constructor_wins,
    dnf_rate,
    pole_to_win,
    grid_gain,
    top_constructors,
    seasons_covered,
)

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")


def test_load_samples():
    rows = load_samples(SAMPLE)
    assert len(rows) > 100
    assert "constructor" in rows[0]
    assert rows[0]["race_name"] == "Monaco Grand Prix"


def test_race_winners_one_per_season():
    rows = load_samples(SAMPLE)
    winners = race_winners(rows)
    assert len(winners) == len(seasons_covered(rows))
    for w in winners:
        assert w["position"] if "position" in w else True
        assert w["driver"]
        assert w["constructor"]


def test_constructor_wins():
    rows = load_samples(SAMPLE)
    wins = constructor_wins(rows)
    assert isinstance(wins, dict)
    assert sum(wins.values()) == len(seasons_covered(rows))


def test_dnf_rate_range():
    rows = load_samples(SAMPLE)
    rate = dnf_rate(rows)
    assert 0.0 <= rate <= 1.0


def test_pole_to_win_range():
    rows = load_samples(SAMPLE)
    rate = pole_to_win(rows)
    assert 0.0 <= rate <= 1.0


def test_grid_gain():
    rows = load_samples(SAMPLE)
    gain = grid_gain(rows)
    assert isinstance(gain, float)


def test_top_constructors():
    rows = load_samples(SAMPLE)
    top = top_constructors(rows, n=3)
    assert len(top) <= 3
    for name, count in top.items():
        assert count > 0


def test_seasons_covered():
    rows = load_samples(SAMPLE)
    seasons = seasons_covered(rows)
    assert len(seasons) >= 10
    assert 2014 in seasons
