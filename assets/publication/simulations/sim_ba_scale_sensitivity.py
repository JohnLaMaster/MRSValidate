#!/usr/bin/env python3
"""Scale-model sensitivity analysis for regression-based limits of agreement.

Supports Supplementary Section ``supp:sim:ba_scale_sensitivity`` and the
toy example in it (Toy 9, ``assets/publication/examples``): how often the
log-linear (primary) and linear (pre-specified sensitivity) scale models
lead to different conclusions about the acceptable limits, when the true
standard deviation of the differences is linear or log-linear in the
reference concentration.

Design (the Toy 9 settings):

* Reference c ~ U(1, 12) mM, candidate = c + 0.2 + N(0, SD(c)), n = 500.
* Scenarios: SD(c) = 0.02 + 0.08 c ("SD linear in c") and
  SD(c) = 0.08 exp(0.17 c) ("SD log-linear in c").
* ``method_comparison.bland_altman_scale_sensitivity`` with the library
  defaults (robust estimators, axis = reference, B = 2000 paired bootstrap
  replicates). Per dataset and model, record the largest absolute value of
  the outer 95 % confidence bands of the limits of agreement over the
  concentration grid. For symmetric acceptable limits +/- L, a model's
  limits are "within" iff that value is <= L, so every L is evaluated from
  the same run.
* Output: per scenario and L, the fraction of datasets in which each model
  is within, and in which the two conclusions differ, with MC SEs.

Usage::

    PYTHONPATH=src python assets/publication/simulations/sim_ba_scale_sensitivity.py [--quick] [--workers K]
"""

from __future__ import annotations

import time

import numpy as np

from _simcommon import ensure_src_on_path, mc_se, parse_args, run_cells, write_results

ensure_src_on_path()
from mrsvalidate.analysis.method_comparison import bland_altman_scale_sensitivity  # noqa: E402

CLAIM = "ba_scale_sensitivity"
SEED = 2027
N_REPS = 200  # datasets per scenario; MC SE about 2 percentage points at 90 %
N_PAIRS = 500
N_BOOTSTRAP = 2000
CONSTANT_BIAS_MM = 0.2
ACCEPTABLE_LIMITS_MM = (2.5, 2.75, 3.0)  # 2.75 is used in Toy 9
SCENARIOS = ("SD linear in c", "SD log-linear in c")
N_BLOCKS = 10  # cells per scenario, so the work spreads over workers

QUICK_REPS = 20
QUICK_BOOTSTRAP = 200


def true_sd(scenario: str, c: np.ndarray) -> np.ndarray:
    if scenario == "SD linear in c":
        return 0.02 + 0.08 * c
    return 0.08 * np.exp(0.17 * c)


def run_cell(cell: dict, ss: np.random.SeedSequence) -> list[dict]:
    rng = np.random.default_rng(ss)
    out = []
    ids = np.array([f"s{i}" for i in range(N_PAIRS)])
    for _ in range(cell["n_reps"]):
        ref = rng.uniform(1.0, 12.0, N_PAIRS)
        cand = ref + CONSTANT_BIAS_MM + rng.normal(0.0, true_sd(cell["scenario"], ref))
        boot_seed = int(rng.integers(0, 2**31 - 1))
        res = bland_altman_scale_sensitivity(ref, cand, ids, n_bootstrap=cell["n_bootstrap"], seed=boot_seed)
        extremes = [
            max(-float(np.min(r.conditional_loa_low_band[0])), float(np.max(r.conditional_loa_high_band[1])))
            for r in (res.primary, res.sensitivity)
        ]
        out.append({"scenario": cell["scenario"], "primary_max_abs_band": extremes[0],
                    "sensitivity_max_abs_band": extremes[1]})
    return out


def main(argv=None) -> int:
    args = parse_args(__doc__, argv)
    reps = args.reps or (QUICK_REPS if args.quick else N_REPS)
    n_boot = QUICK_BOOTSTRAP if args.quick else N_BOOTSTRAP
    per_block = [reps // N_BLOCKS + (1 if k < reps % N_BLOCKS else 0) for k in range(N_BLOCKS)]
    cells = [{"scenario": s, "block": k, "n_reps": m, "n_bootstrap": n_boot}
             for s in SCENARIOS for k, m in enumerate(per_block) if m > 0]
    t0 = time.perf_counter()
    datasets = [r for block in run_cells(run_cell, cells, SEED, args.workers) for r in block]
    rows = []
    for scenario in SCENARIOS:
        p = np.array([d["primary_max_abs_band"] for d in datasets if d["scenario"] == scenario])
        s = np.array([d["sensitivity_max_abs_band"] for d in datasets if d["scenario"] == scenario])
        for limit in ACCEPTABLE_LIMITS_MM:
            pw, sw = p <= limit, s <= limit
            rates = {"primary_within": pw.mean(), "sensitivity_within": sw.mean(),
                     "conclusions_differ": np.mean(pw != sw)}
            row = {"scenario": scenario, "n_pairs": N_PAIRS, "n_bootstrap": n_boot,
                   "acceptable_limit_mM": limit, "n_reps": p.size}
            for key, rate in rates.items():
                row[key] = float(rate)
                row[f"{key}_mc_se"] = mc_se(float(rate), p.size)
            row["primary_max_abs_band_median_mM"] = float(np.median(p))
            row["sensitivity_max_abs_band_median_mM"] = float(np.median(s))
            row["seed"] = SEED
            rows.append(row)
    write_results(CLAIM, rows, args.quick, time.perf_counter() - t0)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
