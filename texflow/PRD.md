# PRD: TEXFLOW

## Name and promise

TEXFLOW. Plan textile and garment runs for Kuwait mills using real Kuwait industry data.

## Buyer

Textile mill or garment plant owner in Kuwait.

## Problem

Kuwait textile mills run on thin margins. Raw material spend is high relative to production value, and only 3 of 9 textile establishments use automation. Owners lack a simple view of cost pressure, automation gaps, and sector benchmarks.

## Dataset

"The reality of THE INDUSTRIAL SECTOR, State of Kuwait 2023", published by the Public Authority for Industry (PAI), Kuwait, statistical bulletin dated 2025-12-24. ISIC rev.4 code 13 (Textiles: 9 establishments, 11,390 employees) and code 14 (Wearing apparel: 6 establishments, 3,280 employees). URL: https://www.pai.gov.kw/documents/d/guest/statisticalbulletinen2025

## Prototype

Working Python module `texflow/texflow.py` with tests in `texflow/tests/`. Run with `python -m pytest texflow/tests -q`. Tests pass (see repo).

## Price

125 KWD per month, or 1,250 KWD per year (two months free).

## Go-to-market line

Sell direct to Kuwait textile and garment plant owners via LinkedIn and the PAI industrial register, with a free production-cost audit as the hook.

## Five thinking skills

1. First-principles thinking
2. Systems thinking
3. Data-driven reasoning
4. Constraint analysis
5. Trade-off prioritisation

## Key insight

ISIC 13 raw material spend fell from 8,352 to 5,977 thousand KWD between 2021 and 2023 while production value rose from 2,512 to 4,986, so raw material share of production dropped from 1.79 to 0.98. Cost pressure eased, but automation sits at only 33.3 percent of textile establishments, so capacity investment is the binding constraint.

## Decision made

Ship a cost-pressure dashboard first, not a full ERP, because only 3 of 9 textile establishments use automation and buyers need a fast win.

## Risk killed

Risk that buyers distrust a foreign tool is killed by grounding every figure in the PAI bulletin and offering a free audit before payment.

## Channel that sells it

Direct outreach on LinkedIn plus PAI industrial register listings.

## Two fused industries with a real shared buyer

Textile manufacturing (ISIC 13) and wearing apparel (ISIC 14). Shared buyer: an integrated mill and garment plant owner in Kuwait.

## Creative asset spec

Size: 1080x1080 px. Palette: #1F3864 #F2C94C #FFFFFF. Headline: "Cut textile cost pressure now" (5 words). File: creative_texflow_ig_1080.png.
