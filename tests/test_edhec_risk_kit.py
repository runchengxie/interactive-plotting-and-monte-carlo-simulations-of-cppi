import numpy as np
import pandas as pd

import edhec_risk_kit as erk


def test_annualize_rets_constant():
    r = pd.Series([0.01] * 12)
    expected = (1.01 ** 12) - 1
    assert np.isclose(erk.annualize_rets(r, periods_per_year=12), expected)


def test_annualize_vol_constant_zero():
    r = pd.Series([0.02] * 12)
    assert np.isclose(erk.annualize_vol(r, periods_per_year=12), 0.0)


def test_drawdown_series():
    r = pd.Series([0.1, -0.1, 0.05])
    dd = erk.drawdown(r)
    wealth = 1000 * (1 + r).cumprod()
    prev_peaks = wealth.cummax()
    expected = (wealth - prev_peaks) / prev_peaks
    assert np.allclose(dd["Drawdown"].values, expected.values)


def test_gbm_shape_and_start():
    prices = erk.gbm(n_years=1, n_scenarios=5, steps_per_year=12, s_0=100, prices=True)
    assert prices.shape == (13, 5)
    assert np.allclose(prices.iloc[0].values, 100)


def test_run_cppi_shapes():
    risky_r = pd.DataFrame(
        [[0.01, -0.02], [0.03, 0.01], [-0.01, 0.02]],
        index=pd.RangeIndex(3),
    )
    result = erk.run_cppi(risky_r=risky_r, riskfree_rate=0.0, m=2, start=100, floor=0.8)
    assert "Wealth" in result
    assert result["Wealth"].shape == risky_r.shape


def test_terminal_stats_probabilities():
    rets = pd.DataFrame([[0.0, 0.0], [0.0, 0.0]])
    stats = erk.terminal_stats(rets, floor=0.8, cap=1.0, name="Stats")
    assert np.isclose(stats.loc["p_breach", "Stats"], 0.0)
    assert np.isclose(stats.loc["p_reach", "Stats"], 1.0)


def test_no_threshold_hit_has_zero_probability_and_undefined_conditional_means():
    stats = erk.terminal_stats(pd.DataFrame([[0.0, 0.0]]), floor=0.8, cap=1.1)
    assert (stats.loc[["p_breach", "p_reach"], "Stats"] == 0).all()
    assert stats.loc[["e_short", "e_surplus"], "Stats"].isna().all()
