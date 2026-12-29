# PRD: FABMAP

## Name and promise

FABMAP. Map the EU semiconductor supply chain for hardware leads.

## Buyer

Hardware product lead in the EU (Germany chosen as the lead market).

## Problem

EU hardware teams source fabs, packaging, and equipment across borders. Data on fabs, status, process nodes, and investment is scattered. A single map of the EU semiconductor supply chain saves sourcing time and reveals capacity risk.

## Dataset

"European Semiconductor Atlas", release 2026.10.1, by RichardStahl99, open data on the EU-27 semiconductor supply chain (fabs, back-end, equipment). License CC BY 4.0, DOI 10.5281/zenodo.23864138. Committed slice: 128 fab records, 109 inside the EU. Repository URL: https://github.com/RichardStahl99/european-semiconductor-atlas

## Prototype

Working Python module `fabmap/fabmap.py` with tests in `fabmap/tests/`. Run with `python -m pytest fabmap/tests -q`. Tests pass (see repo).

## Price

150 EUR per month, or 1,500 EUR per year.

## Go-to-market line

Sell to EU hardware product leads via LinkedIn and EU semiconductor industry events, with a free supply-chain gap report as the hook.

## Five thinking skills

1. Systems thinking
2. First-principles thinking
3. Data-driven reasoning
4. Constraint analysis
5. Trade-off prioritisation

## Key insight

Of 128 tracked fabs, 109 sit inside the EU and 19 outside, with Germany alone hosting 47. Silicon dominates materials (85 fabs), followed by SiC (21) and GaN (19). Total disclosed investment is 95,697.8 million EUR, and 97 fabs are live while 14 are R&D and 11 are future capacity.

## Decision made

Ship a supply-chain map and country summary first, not a full procurement tool, because the buyer's first need is visibility.

## Risk killed

Risk that the data is stale is killed by using a dataset verified up to 2026-10-26 with source URLs per record.

## Channel that sells it

LinkedIn outreach to hardware product leads plus EU semiconductor industry events.

## Two fused industries with a real shared buyer

Chip design and VLSI (industry 42) and semiconductor supply chain and fab sourcing. Shared buyer: an EU hardware product lead sourcing fabs for connected devices.

## Creative asset spec

Size: 1080x1080 px. Palette: #0F172A #38BDF8 #FFFFFF. Headline: "Map your EU chip supply" (5 words). File: creative_fabmap_ig_1080.png.
