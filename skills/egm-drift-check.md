# Skill: EGM drift check (Stargazer trial 2026-12-13)

Use when the plate docs (README.md, wiki/Plates.md, skills/*.md, schema/plate.json) may have drifted from the code (render.py, plates/, public/, trailer/). Uses google/elephant-goldfish-model (Apache-2.0) `egm-drift-report`.

## Install (project scope, no keys needed beyond your agent login)
```bash
# Claude Code
claude plugin marketplace add google/elephant-goldfish-model && claude plugin install egm@egm
# Codex CLI
codex plugin marketplace add google/elephant-goldfish-model && codex plugin add egm@egm
```
Or, without installing anything, point the agent at a checkout's `skills/egm-drift-report/SKILL.md` (that is how the trial ran: `codex exec --sandbox workspace-write`).

## Run
```text
/egm:egm-drift-report README.md wiki/ skills/ schema/
```
Output: `docs/drift/YYYY-MM-DD_DRIFT_REPORT.md`, each finding with doc line + code line, class (missing / intentional / unexplained) and priority. For each finding decide: fix the doc or fix the code. The report is a review aid, not a substitute for looking at the plates.

## Proven on box (2026-12-13)
Codex (one non-interactive run, ~70 s, ~33k tokens) → `docs/drift/2026-12-13_DRIFT_REPORT.md`: 16 findings (5 High, 7 Medium, 4 Low). Spot-checked: schema/plate.json example (clifford, seed 20261004) vs plates/2026-10-04.json (dejong, same seed); skills/vellum-cut.md:11 "iterate count drops under 760px" has no `760` in public/index.html.
