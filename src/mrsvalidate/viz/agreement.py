"""Bland-Altman plots and the scale-model diagnostic.

Renders a difference-vs-axis scatter with bias and limits-of-agreement
(or conditional location/scale lines) from a precomputed
:class:`~mrsvalidate.analysis.method_comparison.BlandAltmanResult`.

Notes
-----
This module must never import or call into ``mrsvalidate.analysis.*``
(enforced statically and dynamically by
``tests/plots/test_viz_boundary.py``). Bias, limits of agreement, and
conditional bias/scale coefficients are read directly from the result;
nothing here recomputes a difference, bias, or regression.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from matplotlib.axes import Axes
    from matplotlib.figure import Figure

    from ..analysis.method_comparison import (
        BlandAltmanResult,
        BlandAltmanScaleSensitivityResult,
    )

__all__ = ["plot_ba_scale_diagnostic", "plot_ba_scale_sensitivity", "plot_bland_altman"]


def plot_bland_altman(result: BlandAltmanResult, *, ax: Axes | None = None) -> tuple[Figure, Axes]:
    """Plot a Bland-Altman difference scatter with bias and agreement limits.

    Renders ``result.differences`` against ``result.x_values``, plus
    either the constant bias and limits-of-agreement lines or, when
    ``result.conditional`` is set, the fitted linear bias(c)/SD(c)
    lines. This function only renders a precomputed
    :class:`~mrsvalidate.analysis.method_comparison.BlandAltmanResult`;
    it never recomputes a difference, bias, or regression.

    Parameters
    ----------
    result : BlandAltmanResult
        Precomputed method-comparison result from
        :func:`mrsvalidate.analysis.method_comparison.bland_altman`.
        Bias, limits of agreement, and (if present) conditional
        bias/scale coefficients are read directly from this object.
    ax : matplotlib.axes.Axes or None, optional
        Axes to draw on. If ``None`` (default), a new figure and axes
        are created.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The figure containing ``ax`` (the caller's figure, if ``ax``
        was supplied).
    ax : matplotlib.axes.Axes
        The axes the scatter and bias/agreement lines were drawn on.

    Notes
    -----
    This function never imports or calls into
    ``mrsvalidate.analysis.*`` — see the module docstring and
    :mod:`mrsvalidate.viz` for the architectural boundary this
    preserves. When ``result.conditional`` is ``True``, the plotted
    bias(c) and ±1.96·SD(c) bands are linear functions of the x-axis
    values rather than horizontal lines; both forms are read entirely
    from ``result``.

    Examples
    --------
    >>> import matplotlib
    >>> matplotlib.use("Agg")
    >>> import numpy as np
    >>> from mrsvalidate.analysis.method_comparison import bland_altman
    >>> from mrsvalidate.viz import plot_bland_altman
    >>> reference = np.array([1.0, 2.0, 3.0, 4.0])
    >>> candidate = reference + 1.0
    >>> sample_ids = np.array([f"s{i}" for i in range(4)])
    >>> result = bland_altman(reference, candidate, sample_ids)
    >>> fig, ax = plot_bland_altman(result)
    >>> type(fig).__name__
    'Figure'
    """

    import matplotlib.pyplot as plt

    if ax is None:
        fig, ax = plt.subplots()
    else:
        fig = ax.figure

    ax.scatter(result.x_values, result.differences, s=12, alpha=0.6)

    if result.conditional and result.conditional_bias_coefficients is not None:
        b0, b1 = result.conditional_bias_coefficients
        x_line = np.linspace(np.min(result.x_values), np.max(result.x_values), 100)
        bias_line = b0 + b1 * x_line
        scale_line = result.conditional_sd(x_line)
        ax.plot(x_line, bias_line, "r-", linewidth=1.5, label="bias(c)")
        ax.plot(x_line, bias_line + 1.96 * scale_line, "r--", linewidth=1, label="±1.96·SD(c)")
        ax.plot(x_line, bias_line - 1.96 * scale_line, "r--", linewidth=1)
    else:
        ax.axhline(result.bias, color="r", linewidth=1.5, label="bias")
        ax.axhline(result.loa_low, color="r", linestyle="--", linewidth=1, label="limits of agreement")
        ax.axhline(result.loa_high, color="r", linestyle="--", linewidth=1)

    ax.set_xlabel(f"x-axis ({result.x_axis})")
    ax.set_ylabel("candidate - reference")
    ax.legend(loc="best", fontsize=8)
    return fig, ax


def plot_ba_scale_diagnostic(
    result: BlandAltmanScaleSensitivityResult, *, ax: Axes | None = None
) -> tuple[Figure, Axes]:
    r"""Plot the :math:`\log|r_n|` versus :math:`c_n` scale-model diagnostic.

    Draws the log absolute bias-model residuals against concentration,
    their binned summaries, and both fitted scale models (log-linear
    primary, linear sensitivity) as the expected :math:`\log|r|`. Under a
    correct log-linear model the binned summaries follow the straight
    line; a standard deviation linear in :math:`c` shows as a concave
    trend that the linear-model curve follows. Judge the shape from the
    binned summaries: :math:`\log|Z|` has a long lower tail, so the raw
    points spread far below the curves even when the model is correct.

    Parameters
    ----------
    result : BlandAltmanScaleSensitivityResult
        From :func:`mrsvalidate.analysis.method_comparison.bland_altman_scale_sensitivity`.
        Every plotted quantity is read from it.
    ax : matplotlib.axes.Axes or None, optional
        Axes to draw on; a new figure and axes if ``None``.

    Returns
    -------
    fig : matplotlib.figure.Figure
    ax : matplotlib.axes.Axes

    Examples
    --------
    >>> import matplotlib
    >>> matplotlib.use("Agg")
    >>> import numpy as np
    >>> from mrsvalidate.analysis.method_comparison import bland_altman_scale_sensitivity
    >>> from mrsvalidate.viz import plot_ba_scale_diagnostic
    >>> rng = np.random.default_rng(0)
    >>> ref = rng.uniform(1.0, 12.0, size=100)
    >>> cand = ref + rng.normal(0.0, 0.1 + 0.05 * ref)
    >>> ids = np.array([f"s{i}" for i in range(100)])
    >>> res = bland_altman_scale_sensitivity(ref, cand, ids, ci_method="none")
    >>> fig, ax = plot_ba_scale_diagnostic(res)
    >>> type(fig).__name__
    'Figure'
    """

    import matplotlib.pyplot as plt

    if ax is None:
        fig, ax = plt.subplots()
    else:
        fig = ax.figure

    bin_label = "binned median" if result.primary.scale_method == "robust_sd" else "binned mean"
    ax.scatter(result.diagnostic_x, result.diagnostic_log_abs_residuals, s=10, alpha=0.35, color="0.5",
               label=r"$\log|r_n|$")
    ax.plot(result.diagnostic_bin_x, result.diagnostic_bin_y, "ko-", markersize=4, linewidth=1, label=bin_label)
    ax.plot(result.grid, result.diagnostic_primary_fit, "r-", linewidth=1.5, label="log-linear SD (primary)")
    ax.plot(result.grid, result.diagnostic_sensitivity_fit, "b--", linewidth=1.5, label="linear SD (sensitivity)")
    ax.set_xlabel(f"c ({result.primary.x_axis})")
    ax.set_ylabel(r"$\log|r_n|$")
    ax.legend(loc="best", fontsize=8)
    return fig, ax


def plot_ba_scale_sensitivity(
    result: BlandAltmanScaleSensitivityResult, *, ax: Axes | None = None
) -> tuple[Figure, Axes]:
    """Plot a Bland-Altman scatter with the limits of both scale models.

    Draws the differences, the shared bias line, the log-linear (primary)
    limits of agreement, the linear (sensitivity) limits, and, if given,
    the pre-specified acceptable limits.

    Parameters
    ----------
    result : BlandAltmanScaleSensitivityResult
        From :func:`mrsvalidate.analysis.method_comparison.bland_altman_scale_sensitivity`.
    ax : matplotlib.axes.Axes or None, optional
        Axes to draw on; a new figure and axes if ``None``.

    Returns
    -------
    fig : matplotlib.figure.Figure
    ax : matplotlib.axes.Axes

    Examples
    --------
    >>> import matplotlib
    >>> matplotlib.use("Agg")
    >>> import numpy as np
    >>> from mrsvalidate.analysis.method_comparison import bland_altman_scale_sensitivity
    >>> from mrsvalidate.viz import plot_ba_scale_sensitivity
    >>> rng = np.random.default_rng(0)
    >>> ref = rng.uniform(1.0, 12.0, size=100)
    >>> cand = ref + rng.normal(0.0, 0.1 + 0.05 * ref)
    >>> ids = np.array([f"s{i}" for i in range(100)])
    >>> res = bland_altman_scale_sensitivity(ref, cand, ids, ci_method="none", acceptable_limits=(-2, 2))
    >>> fig, ax = plot_ba_scale_sensitivity(res)
    >>> type(fig).__name__
    'Figure'
    """

    import matplotlib.pyplot as plt

    if ax is None:
        fig, ax = plt.subplots()
    else:
        fig = ax.figure

    primary, sensitivity, grid = result.primary, result.sensitivity, result.grid
    ax.scatter(primary.x_values, primary.differences, s=12, alpha=0.6)
    b0, b1 = primary.conditional_bias_coefficients
    bias = b0 + b1 * grid
    ax.plot(grid, bias, "k-", linewidth=1.5, label="bias(c)")
    for res, style, label in ((primary, "r-", "log-linear LoA (primary)"), (sensitivity, "b--", "linear LoA (sensitivity)")):
        sd = res.conditional_sd(grid)
        ax.plot(grid, bias + 1.96 * sd, style, linewidth=1.2, label=label)
        ax.plot(grid, bias - 1.96 * sd, style, linewidth=1.2)
    if result.acceptable_limits is not None:
        ax.axhline(result.acceptable_limits[0], color="0.3", linestyle=":", linewidth=1, label="acceptable limits")
        ax.axhline(result.acceptable_limits[1], color="0.3", linestyle=":", linewidth=1)
    ax.set_xlabel(f"x-axis ({primary.x_axis})")
    ax.set_ylabel("candidate - reference")
    ax.legend(loc="best", fontsize=8)
    return fig, ax
