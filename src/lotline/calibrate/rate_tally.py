"""How the fitted uptake rates follow from plain counts (the `rate_tally` calibration step).

The ADU anchor (hazard.yaml `adu_mature_hazard_ref`) and the missing-middle mature rate (mm_hazard.yaml
`mm_mature_hazard_ref`) are fitted by likelihood. A reader can't redo a likelihood fit by hand, but can follow
a short chain of tallies over the same fit places: the raw count of new homes per eligible lot, then each
adjustment the model makes, one at a time, ending at the fitted rate. This module computes those rows; nothing
here is fitted, and nothing reads them back into the model. They feed the "where the rate comes from" boxes in
docs/model_and_assumptions.md and the app's model cards.

Every rate is per 10,000 eligible lots a year. Inputs are the fit sets the fits themselves use
(`adu_fit_set.d096_places`, `mm_steps.c4_inputs`), so the counts are the fit's counts.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd

from lotline.model import adu_types as ty

PER = 10_000  # rates are per 10,000 eligible lots a year
COLUMNS = (
    "model",
    "step",
    "label",
    "places",
    "place_years",
    "built",
    "baseline",
    "lot_years",
    "per_10k_year",
)


def _sig(v: float, n: int = 4) -> float:
    """v to n significant figures (so a rerun on unchanged data reproduces the table). 5.06665 -> 5.067."""
    return float(f"{v:.{n}g}") if np.isfinite(v) else float("nan")


def _row(model, step, label, places, py, built, baseline, lot_years, rate) -> dict:
    return {
        "model": model,
        "step": step,
        "label": label,
        "places": int(places),
        "place_years": int(py),
        "built": _sig(built),
        "baseline": _sig(baseline),
        "lot_years": _sig(lot_years),
        "per_10k_year": _sig(rate),
    }


def adu_rows(places: Sequence, cvals: np.ndarray, type_betas: np.ndarray, theta: float) -> list[dict]:
    """The ADU chain over the fit places (`rates.PlaceData` with type indicators and extra["parcels"]).

    Each step keeps the permit count and changes only the lot-years it is divided by:

    1. raw: eligible lots × years in the fit.
    2. market: each lot-year weighted by how well an ADU pays there against the reference suburb (rent, home
       value, mortgage rate; `base` = parcels × h_m at θ = 1).
    3. rules: also weighted by how much of the full rule the place's local rule allows (`k` at the central
       rule shares; 0 in a year with no ADU rule).
    4. place type: also weighted by the core-city multiplier, so the rate is a suburb's.
    5. fitted: the likelihood fit's anchor, which also lets each place have its own multiplier.

    By hand (`test_adu_rows_by_hand`): two places, 10 permits on 20,000 lot-years -> raw 5.0 per 10,000."""
    n, py = len(places), sum(len(p.y) for p in places)
    y = float(sum(p.y.sum() for p in places))
    lots = float(sum(p.extra["parcels"].sum() for p in places))
    market = float(sum(p.base.sum() for p in places))

    def exposure(betas) -> float:
        return float(sum((p.w[:, None] * ty.typed_scaled(p, 0.0, betas).k(cvals)).sum() for p in places))

    rules = exposure(np.zeros_like(type_betas))
    typed = exposure(type_betas)
    m = "adu"
    return [
        _row(m, 1, "ADU permits per eligible lot", n, py, y, np.nan, lots, PER * y / lots),
        _row(
            m,
            2,
            "at the reference suburb's rent, home value and mortgage rate",
            n,
            py,
            y,
            np.nan,
            market,
            PER * y / market,
        ),
        _row(
            m,
            3,
            "counting a local rule with limits as part of a full rule",
            n,
            py,
            y,
            np.nan,
            rules,
            PER * y / rules,
        ),
        _row(
            m, 4, "taking out the core-city boost (a suburb's rate)", n, py, y, np.nan, typed, PER * y / typed
        ),
        _row(
            m,
            5,
            "fitted rate (each place also gets its own multiplier)",
            n,
            py,
            np.nan,
            np.nan,
            np.nan,
            PER * theta,
        ),
    ]


def mm_rows(places: Sequence, half: float, theta: float) -> list[dict]:
    """The missing-middle chain over C4's fit places (`places.Place`: y, baseline B, eligible E, kr, age).

    1. built: new 2-4 unit buildings per eligible lot.
    2. baseline: what the no-reform baseline expected on the same lots and years.
    3. extra: built minus baseline, per eligible lot.
    4. extra per full-effect lot-year: divided instead by eligible lots × the rule's strength × feasibility ×
       how far the effect has ramped up (`k` at the fitted half-way point), the exposure the rate multiplies.
    5-6. the same, for the places whose baseline is below and at or above the median place's.
    7. fitted: the likelihood fit's mature rate. `baseline` on this row holds the extra buildings the fitted
       rate implies for the fit's own places and years (θ × Σ k), to set beside row 3's count.

    By hand (`test_mm_rows_by_hand`): built 6, baseline 4, 10,000 lot-years -> extra 2.0 per 10,000."""
    n, py = len(places), sum(len(p.y) for p in places)
    y = np.array([p.y.sum() for p in places], dtype=float)
    b = np.array([p.B.sum() for p in places], dtype=float)
    e = np.array([p.eligible.sum() for p in places], dtype=float)
    k = np.array([p.k(half).sum() for p in places], dtype=float)
    yrs = np.array([len(p.y) for p in places])
    small = b < np.median(b)
    m = "missing_middle"
    rows = [
        _row(
            m,
            1,
            "new 2-4 unit buildings per eligible lot",
            n,
            py,
            y.sum(),
            np.nan,
            e.sum(),
            PER * y.sum() / e.sum(),
        ),
        _row(
            m,
            2,
            "no-reform baseline on the same lots and years",
            n,
            py,
            np.nan,
            b.sum(),
            e.sum(),
            PER * b.sum() / e.sum(),
        ),
        _row(
            m,
            3,
            "built minus baseline",
            n,
            py,
            y.sum(),
            b.sum(),
            e.sum(),
            PER * (y.sum() - b.sum()) / e.sum(),
        ),
        _row(
            m,
            4,
            "built minus baseline, per full-effect lot-year",
            n,
            py,
            y.sum(),
            b.sum(),
            k.sum(),
            PER * (y.sum() - b.sum()) / k.sum(),
        ),
    ]
    for step, mask, label in (
        (5, small, "places with a small baseline"),
        (6, ~small, "places with a large baseline"),
    ):
        rows.append(
            _row(
                m,
                step,
                label,
                mask.sum(),
                yrs[mask].sum(),
                y[mask].sum(),
                b[mask].sum(),
                k[mask].sum(),
                PER * (y[mask].sum() - b[mask].sum()) / k[mask].sum(),
            )
        )
    rows.append(
        _row(m, 7, "fitted rate at full effect", n, py, np.nan, theta * k.sum(), k.sum(), PER * theta)
    )
    return rows


def table(rows: Sequence[dict]) -> str:
    """The rows as the CSV config holds (`config/params/rate_tally.csv`)."""
    return pd.DataFrame(list(rows), columns=list(COLUMNS)).to_csv(index=False)


def run(ctx) -> dict:
    """The `rate_tally` step: both chains over the fit sets, as one CSV."""
    from lotline.calibrate import adu_steps as a
    from lotline.calibrate import mm_steps as mm
    from lotline.config import load_params

    hz, mh, pt = load_params("hazard"), load_params("mm_hazard"), load_params("adu_place_types")
    # core city's fitted term; a town's prior is centred on the suburb rate (D-089), so its central term is 0
    betas = np.array([pt["adu_types_core_log_multiplier"].value if t == "core" else 0.0 for t in ty.TERMS])
    adu = adu_rows(a.d096(ctx.store), a._cv(), betas, hz["adu_mature_hazard_ref"].value)
    x = mm.c4_inputs(ctx.store, mh["mm_year_spread_phi"].value)
    mmr = mm_rows(x["fit"], mh["mm_ramp_half_years"].value, mh["mm_mature_hazard_ref"].value)
    return {"rate_tally.csv": table(adu + mmr)}
