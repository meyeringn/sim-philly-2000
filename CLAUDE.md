# SimPhilly 2000: notes for AI coding assistants

A Philadelphia municipal budget-literacy game. Players are students, civic groups and curious residents. It is not a forecasting tool.

## Hard constraints
- Everything lives in one `index.html`: vanilla JS, no build step, no frameworks, no new CDN libraries. GitHub Pages serves it from `main`.
- The game data lives in the `DEPTS`, `SCENARIOS`, `FACTS` and `SOURCES` arrays at the top of the script. Change content there, not in the render code.
- Scenarios are fiction and must stay labeled "Fictional scenario". Every entry in `FACTS` or a scenario's `fact` must be checkable through a link in `SOURCES`. Never invent a statistic.
- `index.html` has a Content-Security-Policy meta tag that allows only Google Fonts. Adding an outside host means updating it, or the browser silently blocks it.
- SEPTA really uses `https://wwww.septa.org/...` (four w's) for its news pages. Do not "fix" it.
- The visual identity is an original 1990s PC-sim look: bevels made of borders, pixel art made of SVG `<rect>`s, Silkscreen used only for display text, VT323 for numbers and Atkinson Hyperlegible for body text. Do not copy art, UI or logos from any commercial game.

## Language
- Use identity-first language: "Disabled people", "Disabled residents". Never "people with disabilities".
- Write plain words and short sentences. Avoid marketing copy.

## Accessibility (WCAG 2.2 AA, non-negotiable)
- Keep focus on the same control after a re-render. `render()` restores it; preserve that behavior.
- Every new view focuses its `<h1>`. Keep exactly one visible `<h1>` and no skipped heading levels.
- Use no `alert()` or `confirm()`. Put extra info in `<details>`.
- Keep text pairings at 4.5:1 or higher. The legal pairs are listed in the CSS comment at the top of `<style>`. Check any new color before using it.
- `cityScene()` must update the `aria-label` on `#city` to say in words what the picture shows.
- Respect `prefers-reduced-motion`. Sound stays off by default.

## Verify before you say "done"
Run the data and budget-rule tests first (no installs): `node --test tests/*.test.js`.
```bash
python3 scripts/check.py index.html --steps scripts/steps.json --out shots --offline
```
The check must pass with 0 problems (GitHub Actions runs it on every push and pull request, `.github/workflows/check.yml`). Then open the screenshots in `shots/` and compare them with the intent of the change. If you add a control, add it to `scripts/steps.json`.

## Workflow
- Work on a branch and open a PR. Don't push to `main` directly, because that publishes the live site.
- Keep commits small, one concern each.
- Update the README when behavior changes.
