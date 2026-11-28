"""The rate tallies (`lotline.calibrate.rate_tally`) against hand-worked examples (synthetic data only),
and the committed table against config."""

import io
import math

import numpy as np
import pandas as pd
import pytest

from lotline.calibrate import rate_tally as rt
from lotline.calibrate.adu import calibrate_adu as acal
from lotline.calibrate.mm import calibrate_mm as mcal
from lotline.config import CONFIG_DIR, load_params
from lotline.model import adu_types as ty

T_OTHER, T_HB = 2, 4  # rule type indices: a rule with limits, the full Handbook rule
CVALS = np.array([0.0, 1.0, 0.7, 0.7, 1.0])  # rule share by type index, the central shares


def _adu(geoid, y, base, typ, type_="suburb"):
    n = len(y)
    p = acal.PlaceData(
        "MN", geoid, geoid, np.arange(2020, 2020 + n), np.asarray(y, float), np.asarray(base, float),
        np.full((1, n, 1), typ), np.ones((n, 1)), np.array([1.0]), None, {"parcels": np.full(n, 5000.0)},
    )  # fmt: skip
    return ty.with_types(p, ty.indicators(type_))


def test_adu_rows_by_hand():
    """A: a suburb with the full rule, 5,000 lots at the reference market (base 5,000 a year), 2 + 3 permits.
    B: a core city with a rule with limits, 5,000 lots in a market half as good (base 2,500), 4 + 1 permits.
    10 permits on 20,000 lot-years = 5.0 per 10,000. Market: base 10,000 + 5,000 = 15,000 -> 6.667. Rules:
    10,000 + 5,000 × 0.7 = 13,500 -> 7.407. Core boost ×2 on B: 10,000 + 7,000 = 17,000 -> 5.882. θ 0.0002
    -> 2.0."""
    a = _adu("a", [2, 3], [5000, 5000], T_HB)
    b = _adu("b", [4, 1], [2500, 2500], T_OTHER, "core")
    rows = rt.adu_rows([a, b], CVALS, np.array([math.log(2), 0.0]), 0.0002)
    rate = [r["per_10k_year"] for r in rows]
    assert rate == pytest.approx([5.0, 6.667, 7.407, 5.882, 2.0], abs=1e-3)
    assert [r["lot_years"] for r in rows[:4]] == [20000, 15000, 13500, 17000]
    assert rows[0]["built"] == 10 and rows[0]["places"] == 2 and rows[0]["place_years"] == 4


def _mm(geoid, beta, y, kr):
    n = len(y)
    return mcal.Place(geoid=geoid, name=geoid, T=2020, beta=beta, years=np.arange(2020, 2020 + n),
                      y=np.array(y, float), g=np.ones(n), kr=np.array(kr, float), age=np.full(n, 2.0),
                      eligible=np.full(n, 5000.0))  # fmt: skip


def test_mm_rows_by_hand():
    """Half-way point 2 years and every year 2 years in, so the ramp is exactly 0.5.
    P: baseline 0.5 a year (1 in all), built 3 + 3, kr 5,000 a year -> k 2,500 a year.
    Q: baseline 2 a year (4 in all), built 1 + 1, kr 2,000 a year -> k 1,000 a year.
    Built 8 on 20,000 lot-years = 4.0; baseline 5 -> 2.5; extra 3 -> 1.5; per full-effect lot-year 3 / 7,000
    -> 4.286. Small baseline (P): 5 / 5,000 -> 10.0; large (Q): −2 / 2,000 -> −10.0. θ 0.001 -> 10.0, and
    the fitted rate implies 0.001 × 7,000 = 7 extra buildings."""
    p, q = _mm("p", 0.5, [3, 3], [5000, 5000]), _mm("q", 2.0, [1, 1], [2000, 2000])
    rows = rt.mm_rows([p, q], half=2.0, theta=0.001)
    assert [r["per_10k_year"] for r in rows] == pytest.approx(
        [4.0, 2.5, 1.5, 4.286, 10.0, -10.0, 10.0], abs=1e-3
    )
    assert rows[2]["built"] == 8 and rows[2]["baseline"] == 5
    assert rows[4]["places"] == 1 and rows[5]["places"] == 1
    assert rows[6]["baseline"] == pytest.approx(7.0)


def test_table_columns_and_rounding():
    text = rt.table(rt.mm_rows([_mm("p", 0.5, [3, 3], [5000, 5000])], 2.0, 0.001234567))
    df = pd.read_csv(io.StringIO(text))
    assert tuple(df.columns) == rt.COLUMNS
    assert df["per_10k_year"].iloc[-1] == 12.35  # 4 significant figures


def test_committed_table_ends_at_configs_rates():
    """Each model's last row is its fitted rate in config, so a refit that forgets the tally shows."""
    df = pd.read_csv(CONFIG_DIR / "params" / "rate_tally.csv")
    last = df.sort_values("step").groupby("model").last()["per_10k_year"]
    adu = load_params("hazard")["adu_mature_hazard_ref"].value
    mm = load_params("mm_hazard")["mm_mature_hazard_ref"].value
    assert last["adu"] == pytest.approx(rt._sig(10_000 * adu))
    assert last["missing_middle"] == pytest.approx(rt._sig(10_000 * mm))
