# SimPhilly 2000

[![Tests](https://github.com/meyeringn/sim-philly-2000/actions/workflows/check.yml/badge.svg)](https://github.com/meyeringn/sim-philly-2000/actions/workflows/check.yml) [![Accessibility check](https://github.com/meyeringn/sim-philly-2000/actions/workflows/accessibility.yml/badge.svg)](https://github.com/meyeringn/sim-philly-2000/actions/workflows/accessibility.yml) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/meyeringn/sim-philly-2000/badge)](https://scorecard.dev/viewer/?uri=github.com/meyeringn/sim-philly-2000) [![License](https://img.shields.io/github/license/meyeringn/sim-philly-2000)](LICENSE) [![Latest release](https://img.shields.io/github/v/release/meyeringn/sim-philly-2000?label=release)](https://github.com/meyeringn/sim-philly-2000/releases/latest)

A retro city-sim about the least glamorous, most important job in City Hall: the budget.

You play Philadelphia's mayor and budget director for four fiscal years. Each year you spend a limited set of flexible units across six portfolios, send the budget to Council, and then a scenario hits: a heat emergency, a flood, a transit funding squeeze, a smoke day, a federal grant, a displacement fight. A pixel-art Philadelphia block at the top of the screen changes with what you fund. Trees appear when you invest in canopy, a bus runs when you fund transit, and an accessible cooling center opens when you fund emergency access.

**Play it:** https://meyeringn.github.io/sim-philly-2000/

![SimPhilly 2000 title screen](docs/screenshot-home.png)

## What it teaches

- **Recurring vs. one-time money.** Every unit is a simplified $25M recurring commitment. Units you don't spend become a fiscal cushion.
- **Who actually controls what.** Each portfolio says who holds the power. SEPTA is an independent authority, the Water Department and its state and federal partners share flood work, and Council controls its own votes.
- **Preparedness.** Two or more units in the portfolio a scenario hits means you were ready for it.
- **Accessibility as infrastructure.** The final report rates whether your four budgets treated physical access, communication, transportation and emergency power as core infrastructure.

## How to play

1. Choose a fiscal environment: Strong revenues (14 units a year), Baseline (12) or Fiscal squeeze (10).
2. Each year, spend units across six portfolios:
   - Parks, Streets & Canopy
   - Transit & Mobility
   - Water & Flood Resilience
   - Public Health & Emergency Access
   - Housing & Neighborhood Opportunity
   - Administration & Civic Capacity
3. Send the budget to Council and face that year's scenario.
4. After Year 4, you get a grade, a governance style, an accessibility rating and a shareable comparison code.

A run takes about 5 to 8 minutes. Scenarios are fictional and labeled as such. The real-world facts beside them link to their sources.

## Accessibility

- Every control is a real button that works by keyboard, and focus stays where you are when you add or remove a unit.
- Unit changes are announced to screen readers.
- The pixel city has a text description that updates as the city changes.
- A High contrast toggle is available, and it is remembered on your device.
- Motion stops when your system asks for reduced motion.
- Sound is off until you turn it on.
- Body text is set in Atkinson Hyperlegible, a typeface designed for low-vision readers. The pixel font is used only for large display text.

## Sources

Linked in the game's final report:

- City of Philadelphia, *FY2027 Budget in Brief* and *Capital Program*
- City Controller, *Budget Primer*
- Pew Charitable Trusts, *Philadelphia 2026: State of the City* and its fact sheet on Disabled Philadelphians
- SEPTA, *Accelerate* (September 2026) and *Ridership: August 2026*

## Related tools

The final report links to open-source Philadelphia tools by the same builder:

- [CanopyWatch](https://meyeringn.github.io/canopy-watch/index)
- [Transit Carbon Calculator](https://meyeringn.github.io/transit-carbon-calculator)
- [FloodRisk Philly](https://meyeringn.github.io/floodrisk-philly/)
- [ClimateRefuge Philly](https://meyeringn.github.io/climate-refuge-philly/)
- [PlainSpeak Policy Explainer](https://meyeringn.github.io/plainspeak-policy-explainer/)

## Tech

- One `index.html`, written in vanilla HTML, CSS and JavaScript, with no build step and no libraries.
- The pixel city is drawn as SVG rectangles, so it stays sharp at any size.
- Fonts come from Google Fonts (Silkscreen, VT323 and Atkinson Hyperlegible). If they don't load, system fonts take over.
- Hosted on GitHub Pages from `main`.

## Checking changes

```bash
pip install playwright && playwright install chromium
python3 scripts/check.py index.html --steps scripts/steps.json --out shots
```

The script plays a full four-year game at desktop and mobile widths and saves screenshots to `shots/`. It fails on any console error or basic accessibility problem, such as a missing label, a skipped heading level or focus lost after a button press.

## Contributing

Ideas, bug reports and pull requests are welcome. If you're a Philadelphian with lived experience of heat, flooding, transit, disability access or housing, your perspective matters more than your code. Open an issue.

## License

MIT

## Built by

**Nico Meyering, MPA**
Chairman, Philadelphia Mayor's Commission on People with Disabilities · VP, Net Impact Philadelphia · Board, Disability Pride PA · Steering Committee, Transit Forward Philadelphia

Part of the [Vibe Coding for Climate Justice](https://github.com/meyeringn) portfolio.
