"""The app's "where the rate comes from" boxes quote config/params/rate_tally.csv; a rerun of the `rate_tally`
step that moves a number fails here until the app text (and docs/model_and_assumptions.md) is updated."""

from pathlib import Path

import pandas as pd
import pytest

from lotline.config import CONFIG_DIR

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = (ROOT / "src" / "lotline" / "app" / "template.html").read_text(encoding="utf-8")
DOC = (ROOT / "docs" / "model_and_assumptions.md").read_text(encoding="utf-8")
T = pd.read_csv(CONFIG_DIR / "params" / "rate_tally.csv").set_index(["model", "step"])


def _millions(v: float, d: int = 1) -> str:
    return f"{v / 1e6:.{d}f} million"


def _signed(v: float, fmt: str = "{:,.0f}") -> str:
    return ("+" if v > 0 else "−" if v < 0 else "") + fmt.format(abs(v))


def _expected() -> list[str]:
    a, m = T.loc["adu"], T.loc["missing_middle"]
    out = [f"{a.loc[1, 'built']:,.0f}", f"{a.loc[1, 'places']}", f"{a.loc[1, 'place_years']}"]
    out += [_millions(a.loc[s, "lot_years"]) for s in (1, 2, 3, 4)]
    out += [f"{a.loc[s, 'per_10k_year']:.1f}" for s in (1, 2, 3, 4, 5)]
    out += [f"{m.loc[1, 'built']:,.0f}", f"{m.loc[2, 'baseline']:,.0f}", _millions(m.loc[1, "lot_years"], 2)]
    out += [_signed(m.loc[3, "built"] - m.loc[3, "baseline"]), f"{m.loc[7, 'baseline']:,.0f}"]
    out += [_signed(m.loc[s, "built"] - m.loc[s, "baseline"]) for s in (5, 6)]
    out += [_signed(m.loc[s, "per_10k_year"], "{:.1f}") for s in (4, 5, 6)]
    out += [f"{m.loc[7, 'per_10k_year']:.0f}"]
    return out


@pytest.mark.parametrize("text", _expected())
def test_app_quotes_the_tally(text):
    assert text in TEMPLATE


@pytest.mark.parametrize("text", _expected())
def test_docs_quote_the_tally(text):
    assert text in DOC
