"""Simulation-based validation of Theil-Sen regression for an exact reference.

* Slope bias: with an error-free reference (the *in silico* regime),
  Theil-Sen is unbiased, whereas the Passing-Bablok shift by K, which
  presumes error in both methods, biases the slope upward; more so when
  the reference repeats a few ground-truth levels (Passing-Bablok keeps
  those pairs as +/-inf slopes, Theil-Sen discards them).
* Sen's analytic slope CI (tie-corrected) covers the true slope close to
  the nominal 95%, with and without tied reference values.
* Bootstrap CUSUM (vertical residual flips, lambda = 0): rejection rate
  under linearity close to nominal, and high power against curvature.
"""

import numpy as np

from mrsvalidate.analysis import method_comparison as mc

N_OBS = 60
TRUE_SLOPE = 1.1
TRUE_INTERCEPT = 0.5


def _ids(n):
    return np.array([f"s{i}" for i in range(n)])


def _exact_reference(rng, n, levels=None):
    if levels is None:
        return rng.uniform(1.0, 10.0, n)
    return np.repeat(np.linspace(1.0, 10.0, levels), n // levels)


def test_theil_sen_unbiased_for_exact_reference_where_passing_bablok_is_not():
    rng = np.random.default_rng(20261102)
    n, n_reps = 150, 60
    ids = _ids(n)
    for levels, pb_min_bias in ((None, 0.008), (5, 0.03)):
        ts, pb = [], []
        for _ in range(n_reps):
            ref = _exact_reference(rng, n, levels)
            cand = ref + rng.normal(scale=0.5, size=n)  # true slope 1
            ts.append(mc.theil_sen(ref, cand, ids, cusum_method="passing_bablok_1983").slope)
            pb.append(mc.passing_bablok(ref, cand, ids, cusum_method="passing_bablok_1983").slope)
        assert abs(np.mean(ts) - 1.0) < 0.008, (levels, np.mean(ts))
        assert np.mean(pb) - 1.0 > pb_min_bias, (levels, np.mean(pb))


def test_sen_slope_ci_coverage_with_and_without_tied_reference():
    rng = np.random.default_rng(20261103)
    ids = _ids(N_OBS)
    n_reps = 300
    for levels in (None, 10):
        covered = 0
        for _ in range(n_reps):
            ref = _exact_reference(rng, N_OBS, levels)
            cand = TRUE_INTERCEPT + TRUE_SLOPE * ref + rng.normal(scale=0.5, size=N_OBS)
            lo, hi = mc.theil_sen(ref, cand, ids, cusum_method="passing_bablok_1983").slope_ci
            covered += lo <= TRUE_SLOPE <= hi
        coverage = covered / n_reps
        assert 0.91 <= coverage <= 0.985, (levels, coverage)


def test_theil_sen_bootstrap_cusum_size_and_power():
    rng = np.random.default_rng(20261104)
    ids = _ids(N_OBS)
    n_reps = 150
    reject_linear = reject_quadratic = 0
    for k in range(n_reps):
        ref = _exact_reference(rng, N_OBS)
        noise = rng.normal(scale=0.5, size=N_OBS)
        cand = TRUE_INTERCEPT + TRUE_SLOPE * ref + noise
        reject_linear += mc.theil_sen(ref, cand, ids, n_cusum_bootstrap=99, seed=k).cusum_reject_linearity
        cand_q = ref + 0.15 * (ref - 5.5) ** 2 + noise
        reject_quadratic += mc.theil_sen(ref, cand_q, ids, n_cusum_bootstrap=99, seed=k).cusum_reject_linearity
    size = reject_linear / n_reps
    power = reject_quadratic / n_reps
    assert size <= 0.09, size
    assert power >= 0.8, power


def test_theil_sen_bootstrap_cusum_flips_residuals_vertically():
    rng = np.random.default_rng(5)
    ref = _exact_reference(rng, 30)
    cand = ref + rng.normal(scale=0.3, size=30)
    r = mc.theil_sen(ref, cand, _ids(30), n_cusum_bootstrap=20, seed=0)
    assert r.meta.configuration["cusum_bootstrap_variance_ratio"] == 0.0
    assert r.meta.configuration["cusum_bootstrap_residual_direction"].startswith("vertical")
    assert r.meta.configuration["ci_construction"] == "sen_1968_kendall_tie_corrected"
