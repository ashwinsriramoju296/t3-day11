# t3-day11

Day 11 prototypes for Track 3 (AI-First Product Manager).

Three products, each with a working prototype and tests:

- `texflow/` - Kuwait textile mill analytics (ISIC 13 Textiles + 14 Wearing apparel)
- `raceops/` - Monaco Grand Prix operations analytics (F1 circuit monaco)
- `fabmap/` - EU semiconductor supply chain analytics (European Semiconductor Atlas)

## Run tests

```bash
python -m pytest -q
```

Or per product:

```bash
python -m pytest texflow/tests -q
python -m pytest raceops/tests -q
python -m pytest fabmap/tests -q
```