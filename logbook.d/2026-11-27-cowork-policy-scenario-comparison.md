### LB-NNN · 2026-11-27 · Docs · Policy Scenario Comparison: first full draft (D6)

- **Question:** what does the Policy Scenario Comparison (Rules §7a(6), up to 4 pages, non-technical) say, and in what voice?
- **What I did:**
  - Drafted the document as a Claude doc, first as a neutral comparison, then rewritten at Ben's request as a
    white paper: thesis first, claim headings, the model's results as evidence, the blind tests as the case for
    trusting it. Ben also asked for the housing-gap and affordability framing to be included.
  - Style modelled on Ben's "When Is Single Stair the Best Option for Affordable Housing?" (Google Drive, 2026-11-02).
- **Inputs:**
  - Minnesota bundle `reports/results/mn/bundle.json` in the `republish` worktree (commit `a42ba317`, run 2026-11-27):
    totals, baseline, funnel, need, shortfall, affordability.
  - Range-driver shares from `reports/range-drivers/drivers.csv` (bundles of release `app-2026-11-24f`).
  - Blind-test scores: `reports/v5-charlotte/`, `reports/v5-stpaul/README.md`, `reports/wi/V8-score.md`,
    logbook fragments `2026-11-05-v9-or-score-mm.md` and `2026-11-05-v9-or-score-adu.md`.
  - Median Minnesota fee ($9,148) from `reports/v6b/V6b-fee-threshold.md`.
- **Outputs:** https://claude.ai/artifact/Rjf16CpeMfHaHSNbEdiLuz (draft; not yet copied into
  `docs/policy_scenario_comparison.md`).
- **Findings:** two of six frozen blind targets landed inside their range; four of the six misses or near-misses
  were low. The draft reports all six.
- **Decisions:** none. Proposed for Ben: the white-paper framing and headings for D6.
- **AI:** Claude (Cowork) read the bundle and reports and wrote the draft. Figures were read from the files above,
  not rerun. Checked against `main` at `bc6489a0` (release `app-2026-11-27`): net-new figures match
  `docs/policy_scenario_comparison.md`; driver shares and range widths updated to the rerun `drivers.csv`
  (93%, 93%, 40% + 32%; ×43, ×14, ×4); the fee revenue figure corrected to about $1.6 billion ($25,000 × about
  65,000 baseline homes in 1-4 unit buildings, since 5+ unit buildings take no fee cut), which is Claude's
  arithmetic; the Minnesota median fee set to $9,168 (`docs/research/fee-levels-vs-handbook.md`). Not checked: the "slider for every assumption" line was not checked against the live page.
- **Open / next:** Ben reviews tone and claims; decide whether the white-paper draft replaces or merges with the 2026-11-27 docs-pass text in
  `docs/policy_scenario_comparison.md`; copy the final text into `docs/policy_scenario_comparison.md` and run `compliance_check.py` (the headings
  keep the words baseline, driver, assumption and limitation that the check looks for).

### LB-NNN · 2026-11-28 · Docs · Policy Scenario Comparison: six-state white-paper draft (D6)

- **Question:** which evidence makes the strongest case for the reforms, and does it hold across all six states?
- **What I did:** redrafted the Claude doc (same link as the entry above) around five points Ben agreed to:
  St. Paul's observed result, the cost of a fee cut against zoning reform, who the homes serve, the relative
  change, and the six-state pattern. Added the strongest relative result per reform and a "what cuts the other
  way" section (Oregon, shortage share, the benchmark fee cut).
- **Inputs:** the six bundles of release `app-2026-11-27` (commit `a42ba317`, `republish` worktree): totals,
  baseline, adu_baseline, need, affordability; the net-new table matches `docs/policy_scenario_comparison.md`
  on `main` (`bc6489a0`).
- **Outputs:** https://claude.ai/artifact/Rjf16CpeMfHaHSNbEdiLuz
- **AI:** Claude (Cowork) computed the relative figures from the bundles: missing-middle permits added against
  baseline 2-4 unit homes (MN +132%, NC +95%); ADU permits added against the ADU baseline (OH +257%, TX +144%,
  MN +114%); fees forgone per added permit ($25,000 x baseline homes in 1-4 unit buildings / permits added:
  $1.8M to $3.6M); best shortage share (NC benchmark fee cut 5.7%). These are Claude's arithmetic on bundle
  medians, not model outputs, and are not yet checked by a second pass.
- **Open / next:** Ben reviews; trim to four pages; decide how this merges with the repo file.

### LB-NNN · 2026-11-29 · Docs · Policy Scenario Comparison: final text and letter-page layout (D6)

- **Question:** does Ben's final text fit four 8.5 x 11 pages in the Lotline identity?
- **What I did:** restyled the body to Ben's rewritten intro, swapped the six-state table for the deck's
  slide 25 graphic and the affordability table for the tool's Minnesota AMI strip (at Ben's comments), cut the
  doc from 8 exported pages to 7, then laid the final text out as four fixed Letter pages on a design canvas:
  letterhead (mark, wordmark, lot-line rule) and a footer with the GitHub URL on every page; body in Source
  Serif 4 at 9pt in two columns; both figures redrawn as vector charts from the release `app-2026-11-27` numbers.
- **Outputs:** doc https://claude.ai/artifact/Rjf16CpeMfHaHSNbEdiLuz (text of record);
  letter pages https://claude.ai/artifact/Lb4BemZSsZdyhHwvwva9vg.
- **AI:** Claude (Cowork) wrote the layout and redrew the charts. The page fit was budgeted by arithmetic and
  not rendered or checked by eye. Text changes made in layout: "The figure below" to "Figure 1", a doubled word
  in the assumptions table, the full stop dropped from one heading.
- **Open / next:** Ben checks each page for overflow and exports the PDF; copy the final text into
  `docs/policy_scenario_comparison.md` through a PR; commit this fragment.

### LB-NNN · 2026-11-30 · Docs · Policy Scenario Comparison: official text in the repo (D6)

- **Question:** is the repo's D6 file the version Ben approved?
- **What I did:** replaced `docs/policy_scenario_comparison.md` with the text of the four letter pages as Ben
  last edited them (canvas version 1796044211-6093), and added the three charts as vector files. The earlier
  six-state comparison stays in git history (b3620a19).
- **Outputs:** `docs/policy_scenario_comparison.md`; `docs/img/psc-at-a-glance.svg`,
  `docs/img/psc-figure-1-net-new-homes.svg`, `docs/img/psc-figure-2-affordability.svg`.
- **AI:** Claude (Cowork) converted the pages to Markdown with a script and ran `compliance_check.py`. Wording
  changed in the Markdown only: "The figure on the next page" to "The second figure below".
- **Open / next:** Ben commits these files through a PR (Claude could not push from this session); export the
  letter pages to PDF if a formatted copy should sit in the repo.
