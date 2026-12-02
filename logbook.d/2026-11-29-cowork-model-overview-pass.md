### LB-NNN · 2026-11-29 · Docs · Model & Assumptions Overview: full pass in Ben's voice, moved to release app-2026-11-27 (D4)

- **Question:** does the Model & Assumptions Overview (Rules §7a(4): at most 25 pages single-spaced, seven required contents) read in Ben's voice and match the published release?
- **What I did:**
  - Re-read the Rules and Handbook for D4. New to us: the Handbook says the Challenge Platform provides a template for this document (not seen).
  - Rewrote the Claude doc of 2026-11-24 in place, merging its structure and figures with `docs/model_and_assumptions.md` on `main` (`bc6489a0`). Voice modelled on Ben's final Policy Scenario Comparison text.
  - Kept four figures (three parts, causal diagram, 56 factors, ADU leave-a-state-out). Dropped six charts captured from the 2026-11-24 build. Drew four new ones from release numbers: one model run (diagram), net new homes by state and reform, the six blind tests, range drivers for Minnesota.
- **Inputs:** `docs/model_and_assumptions.md`, `config/params/*.yaml`, `docs/research/fee-levels-vs-handbook.md`, `reports/range-drivers/drivers.csv`, `reports/wi/V8-score.md`, `reports/v9-oregon/adu_scores.csv`, `reports/v9-oregon-d055/mm_totals.csv`, `reports/v5-stpaul/README.md`, the six bundles of release `app-2026-11-27` in the `republish` worktree.
- **Outputs:** https://claude.ai/artifact/PTy5MPeqZ5q8jov9DKAmaK (text of record for now; `docs/model_and_assumptions.md` not yet updated).
- **Findings:**
  - Values that had moved since the 24 Nov doc: Missing Middle rate 1.66 per 1,000 (0.14-19.0), half-way 4.5 years, φ 13.03; Census stand-in scale 0.971 (0.873-1.08); fees coded for 59 places; the fee threshold route is off; shortage sources are Up for Growth and Freddie Mac.
  - `src/lotline/app/template.html` (comment near line 1253) still gives the fast-ramp ratio as 3.61 at a half-way point of 4.0 years; `mm_hazard.yaml` now implies about 5.3 (ramp sums 4.20 against 0.80 at 4.5). The doc says "about 5 times". Check what the page shows.
  - Length: about 11,250 words; the doc's default Letter PDF export is 43 pages. It needs cuts and a tighter layout to meet 25.
- **Decisions:** none.
- **AI:** Claude (Cowork) wrote the text and charts. Figures were read from the files above, not rerun. Each new chart was rendered and checked by eye. Carried over from the 24 Nov doc without re-checking: the 114-study count, the 56-factor split, the leave-a-state-out ADU figure, the Wisconsin rebuilt forecast (83,220), "about 15 places" with unit counts. Claude's own arithmetic: the "what changes when inputs change" rows and the mortgage-rate stress (about +30%).
- **Open / next:** Ben reviews; get the platform template; cut to 25 pages; copy the final text to `docs/model_and_assumptions.md` through a PR and run `compliance_check.py`.
