# PRD: RACEOPS

## Name and promise

RACEOPS. Plan Monaco Grand Prix operations from real F1 race data.

## Buyer

Race event or circuit operations lead in Monaco.

## Problem

Monaco is the tightest circuit on the calendar. Overtaking is rare, DNF rates are high, and operations leads must plan safety car, marshalling, and crowd flow from experience rather than data. A data-backed operations view reduces risk on race day.

## Dataset

"Formula 1 World Championship (1950 - 2026)", Kaggle dataset by samuelpombourcq, sourced from the Jolpica F1 API. Committed slice covers Monaco Grand Prix seasons 2014 to 2024, 204 driver entries. Dataset page: https://www.kaggle.com/datasets/samuelpombourcq/formula-1-world-championship-1950-2026. API endpoint used: https://api.jolpi.ca/ergast/f1/circuits/monaco/results.json

## Prototype

Working Python module `raceops/raceops.py` with tests in `raceops/tests/`. Run with `python -m pytest raceops/tests -q`. Tests pass (see repo).

## Price

180 EUR per month, or 1,800 EUR per year.

## Go-to-market line

Sell to Monaco circuit and event operations leads via LinkedIn and F1 industry events, with a free Monaco GP operations audit.

## Five thinking skills

1. Systems thinking
2. Scenario planning
3. Risk analysis
4. Data-driven reasoning
5. Stakeholder empathy

## Key insight

The pole sitter won 5 of 10 Monaco Grands Prix from 2014 to 2024 (50 percent), and the mean grid gain was only 0.82 positions, so qualifying pace is the dominant lever for race-day outcomes. Mercedes and Red Bull took 4 wins each, Ferrari 2. DNF rate across the slice was 52 percent.

## Decision made

Focus the product on qualifying and race-day operations dashboards, not on strategy simulation, because grid position dominates outcomes at Monaco.

## Risk killed

Risk that the product is seen as a toy is killed by using 75 years of real F1 data and citing the Jolpica API source.

## Channel that sells it

LinkedIn outreach to circuit operations leads plus presence at F1 industry events.

## Two fused industries with a real shared buyer

Race track operations (Formula 1) and event hospitality. Shared buyer: a Monaco circuit operations lead responsible for both track and spectator experience.

## Creative asset spec

Size: 1080x1080 px. Palette: #0B132B #E63946 #FFFFFF. Headline: "Own Monaco race day data" (5 words). File: creative_raceops_ig_1080.png.
