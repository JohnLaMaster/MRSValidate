# Manuscript updates arising from the `mrsvalidate` implementation

This file tracks every change the manuscript (*Laying the Foundation for the
Clinical Translation of Deep Learning-based Spectral Fitting Models in MRS*)
needs because of work on this repository: errors found while implementing the
equations, places where the library now makes a choice the manuscript leaves
open, and library additions that need new text.

- Locations use equation labels and section titles. Line numbers in older
  items refer to earlier drafts and drift as the Overleaf version changes.
  The current reference draft is the flattened 2026-12-22 Overleaf export,
  `assets/dev/Laying_the_Foundation…/flattened_12_22_2026.tex/two-column_version.tex`
  (re-flatten with `latexdiff --flatten` after adding `X.eps_tex.tex` symlinks). All open
  **Find** strings were re-checked against it on 2026-12-22.
- Notation follows the manuscript: $x$ = DL model output, $y$ = reference.
- Status: **[ ]** open, **[x]** done in the manuscript, **[?]** waiting on a
  decision (see [Open decisions](#open-decisions)).
- Bibliography entries marked *(verify)* were written from memory and must be
  checked against the publisher record before use.

---

## 1. Corrections to existing equations and text

### 1.1 [x] MeAPE: stray $100/N$ factor — `eqn:MeAPE`
Done (2026-10-07). Also check that the bias-corrected line has
$y_n$ (not $y$) in the denominator.

### 1.2 [x] Bias-corrected MAPE / MeAPE — `eqn:MAPE w/correction`, `eqn:MeAPE`
Done (2026-10-10). The signed relative error must be centered *before* the
absolute value is taken:
$\frac{100}{N}\sum_n \left|\frac{x_n-y_n}{y_n} - \frac{MPE}{100}\right|$ and
$100\cdot\mathrm{med}\left|\frac{x_n-y_n}{y_n} - \frac{MePE}{100}\right|$.
Library: `errors.bias_corrected_mape`, `errors.meape(definition="bias_corrected")`.

### 1.3 [x] Coefficient of determination: missing square — `eqn:r2` (~l. 434)
```latex
\\ \textnormal{ and } SS_{tot} &= \sum_i (y_i - \Bar{y})^2
```

### 1.4 [x] Power SNR — `eqn:power snr` (~l. 69)
Agreed so far: the second line must square the magnitude (it currently sums
$|y|$, i.e. mean magnitude, not power):
```latex
&= \sqrt{\frac{1}{\sigma_{noise}^2}\cdot \frac{1}{Ns}\sum_{n=1}^{Ns}\left(\sqrt{\Re(y)^2 + \Im(y)^2}\right)^2}
```
Checked 2026-11-02 against the 2026-10-30 flattened version: magnitude is now
squared and the index clash is resolved (metabolite index changed to $m$,
samples to $n$). Still open: exponent sign, and $\mathcal{I}$ (where-text) /
$\mathcal{R}(x)$ (spectral SNR where-text).

Original notes:
- **Index clash.** $n$ labels both the metabolite ($mSNR_P(n)$, $A_n$, $x_n$,
  $d_n$) and the summation over samples. Recommended fix (keeps all existing
  metabolite notation, treats $t$ as the fixed time vector): replace the sum by
  a vector norm,
  ```latex
  \textit{mSNR}&\textsubscript{\textit{P}}(n) = \\&\sqrt{\frac{1}{\sigma_{noise}^2}\cdot \frac{1}{Ns}\left\| y \doteq A_n x_n(t) e^{-t(d_n-gt)} \right\|_2^2}\\
   &= \sqrt{\frac{1}{\sigma_{noise}^2}\cdot \frac{1}{Ns}\left\| \sqrt{\Re(y)^2 + \Im(y)^2}\, \right\|_2^2}
  ```
  and add to the "where" text: "$\|\cdot\|_2$ denotes the Euclidean norm over
  the $Ns$ samples, with operations on $t$ applied element-wise".
- **Exponent sign.** $e^{-t(d_n-gt)} = e^{-d_n t + g t^2}$ grows with time; a
  Voigt decay is $e^{-t(d_n+gt)}$, unless $g$ is defined as negative elsewhere.
- **Symbols in the "where" text.** $\mathcal{I}$ → $\Im$ (power SNR) and
  $\mathcal{R}(x)$ → $\Re(x)$ (spectral SNR, `eqn:spectral snr`), to match the
  equations.

### 1.5 [x] Deming slope written for the reverse regression — `eqn:deming_slope` (~l. 1631)
The objective (`eqn:deming_objective`), the intercept and `eqn:deming_lambda`
all regress $x$ (DL) on the latent value measured by $y$ (reference). The slope
equation is the one for $y$ on $x$; taken literally it returns the reciprocal
slope (0.833 instead of 1.2 on noiseless data). With $\lambda=\sigma_y^2/\sigma_x^2$:
```latex
\begin{equation}\label{eqn:deming_slope}
    \hat{\beta}_1 =
    \frac{
        \lambda\, S_{xx} - S_{yy}
        + \sqrt{\left(\lambda\, S_{xx} - S_{yy}\right)^2
                + 4\,\lambda\, S_{xy}^{\,2}}
    }{
        2\,\lambda\, S_{xy}
    }
\end{equation}
```
Library: `method_comparison.deming` (already uses this form).

### 1.6 [x] Contradictory definitions of the error-variance ratio $\lambda$
Checked 2026-11-02: none of the three locations below is changed yet
(Deming text, Silveira table and $\lambda_{i,n}$ all still use the old ratio).
`eqn:deming_lambda` defines $\lambda=\sigma_y^2/\sigma_x^2$ (reference/DL), and
the limiting cases in the Deming text ($\lambda=1$ orthogonal, $\lambda\to0$
OLS of $x$ on $y$) are correct for that definition. Make the following agree with it:
- Deming text after `eqn:deming_objective` (~l. 1630): "$\lambda = \sigma_x^2/\sigma_y^2$" → $\sigma_y^2/\sigma_x^2$.
- Silveira table, Test 2 structural $H_0$: $\lambda=\mathrm{V}[\epsilon]/\mathrm{V}[\delta]$ → $\mathrm{V}[\delta]/\mathrm{V}[\epsilon]$ (the Test 2 text, ~l. 1588, already has $\mathrm{V}[\delta]/\mathrm{V}[\epsilon]$; $\delta$ is the error of $y$).
- Mixed Test 3 text after `eqn:me_test3` (~l. 1736): $\lambda_{i,n}=\sigma^2_{\mathrm{DL}}/\sigma^2_{\mathrm{ref}}$ → $\sigma^2_{\mathrm{ref},i,n}/\sigma^2_{\mathrm{DL},i,n}$.

### 1.7 [x] Silveira Test 1 text swaps $x$ and $y$ (~l. 1586)
"regressing the pairwise differences $y_i - x_i$ on the mean-centered
reference values $x_i - \bar{x}$" → "regressing $x_i - y_i$ on the
mean-centered reference values $y_i - \bar{y}$", matching the table and
`eqn:me_test1`. Correspondingly, "the regression intercept $\alpha$
corresponds directly to the mean difference $\bar{x} - \bar{y}$".

### 1.8 [x] Translation correction cannot change the Test 2 result (~l. 1588, ~l. 1726)
The Test 2 slope is an OLS slope of $x_i-y_i$ on $x_i+y_i$. Subtracting a
constant $c$ from $x$ shifts both the response and the regressor by constants,
so $\hat\beta$, its standard error and its $p$-value are unchanged (only the
intercept moves, by $-c(1-\hat\beta)$). Verified numerically in the library.
For Test 3 the Deming slope is likewise invariant; only the intercept shifts.
Suggested replacement for the Test 2 sentence:
```latex
Because the Test~2 slope is unaffected by a constant shift of either method,
a non-zero bias established by Test~1 does not alter the Test~2 null; the
translation correction of Silveira et al.~\cite{Silveira2024} affects only the
intercept and is therefore relevant to Test~3.
```
and for the mixed-effects Test 2 (~l. 1726), delete "As in the per-metabolite
case, a translation correction ... prior to evaluating the Test~2 null." or
reword the same way. The same Test 2 paragraph also needs 1.17 and 1.18.

### 1.9 [x] Typo in `eqn:me_test3` (~l. 1733)
`\epsilon{i,n}` → `\epsilon_{i,n}`.

### 1.10 [x] Cross-classified design effect pairs each ICC with the wrong cluster size — `eqn:deff_cc`
Each ICC must be multiplied by (cluster size − 1), where the cluster size is
the number of *observations* sharing that random effect: $S\bar N$ per
metabolite and $K\bar N$ per subject, not $\bar K$ and $\bar N$. In the
library's simulation the current formula gave a design effect of 5.4 against a
true value of about 50, overstating $N_{\mathrm{eff}}$ roughly ten-fold.
```latex
\begin{equation}\label{eqn:deff_cc}
    \textnormal{deff}_{\textnormal{CC}} =
        1 + \rho_i\,(\tilde{m}_i - 1) + \rho_n\,(\tilde{m}_n - 1),
    \qquad
    \tilde{m}_i = \frac{\sum_{i=1}^{K} N_i^2}{N_{tot}},
    \quad
    \tilde{m}_n = \frac{\sum_{s=1}^{S} N_s^2}{N_{tot}}
\end{equation}
\noindent where $\rho_i$ is the ICC associated with the metabolite clustering dimension,
$\rho_n$ is the ICC associated with the subject clustering dimension, $N_i$ and $N_s$ are
the numbers of observations for metabolite $i$ and subject $s$, and $N_{tot}$ is the total
number of observations. $\tilde{m}_i$ and $\tilde{m}_n$ are the size-weighted mean cluster
sizes of the two dimensions; in a balanced design with $\bar{N}$ spectra per subject they
reduce to $\tilde{m}_i = S\,\bar{N}$ and $\tilde{m}_n = K\,\bar{N}$.
```
`eqn:neff_cc` can stay ($K S \bar N = N_{tot}$ when every spectrum contains all
metabolites); writing it as $N_{tot}/\mathrm{deff}_{CC}$ also covers
unbalanced designs. Library: `clustering.cross_classified_icc`.

### 1.11 [x] Robust limits of agreement cover ~81 %, not 95 % — Bland–Altman, "Robust Estimation of Bias" (~l. 1517)
*Revised 2026-11-02.* The earlier version of this item (multiply
$\widetilde{\sigma}_d$ by 1.4826) was applied and checked off; it is replaced by
the approach below, so the sentence added for the earlier version should be
removed or replaced.

**Problem.** The "Robust Estimation of Bias" paragraph estimates the spread of
the differences with $\widetilde{\sigma}_d$ "defined in
Section~\ref{sec:Eval:subsec:error:subsubsection:dispersion}", i.e.
`eqn:np variance`, $\widetilde\sigma=\sqrt{\mathrm{med}((\widetilde\mu-x_n)^2)}$.
That quantity is (essentially) the unscaled median absolute deviation, which
is $0.6745\,\sigma$ for normal data, so $\widetilde d \pm 1.96\,\widetilde\sigma_d$
covers only about 81 % of differences
($2\Phi(1.96 \times 0.6745) - 1 \approx 0.81$).

**Decision.** Keep `eqn:np variance` unchanged (it is an intentional
definition used elsewhere, e.g. `eqn:np cv`). In the Bland–Altman paragraph,
stop pointing to it and define the robust SD of the differences directly as
the normal-consistent MAD, which is what the library and standard software
(R `mad()`, `scipy.stats.median_abs_deviation(scale="normal")`) compute. Use a
new symbol, $\widetilde{s}_d$, so it is not confused with $\widetilde{\sigma}$.

**What to change in the manuscript.**
1. In "Robust Estimation of Bias" (flattened 2026-10-30 version, l. 3870),
   replace the sentence
   ```latex
   The dispersion of differences is correspondingly estimated using the nonparametric standard deviation $\widetilde{\sigma}_d$ defined in Section~\ref{sec:Eval:subsec:error:subsubsection:dispersion}, and the IQR of the differences is reported as a supplementary robust characterization of spread.
   ```
   (and the earlier 1.11 sentence, if already inserted after it) with
   ```latex
   The dispersion of differences is correspondingly estimated using the normal-consistent median absolute deviation, $\widetilde{s}_d = 1.4826\,\mathrm{med}\,\lvert d_n - \widetilde{d}\rvert$, where the constant $1/\Phi^{-1}(0.75) \approx 1.4826$ makes $\widetilde{s}_d$ a consistent estimator of the standard deviation under normality~\cite{Rousseeuw1993}, so that the robust limits of agreement $\widetilde{d} \pm 1.96\,\widetilde{s}_d$ cover 95\,\% of differences; without this constant the coverage is approximately 81\,\%. Where no distributional form is assumed, the limits may instead be taken as the empirical 2.5\,\% and 97.5\,\% quantiles of $d_n$. The IQR of the differences is reported as a supplementary robust characterization of spread.
   ```
2. Search the Bland–Altman and Silveira subsections for any other
   $\widetilde{\sigma}_d$ and change it to $\widetilde{s}_d$ (none found in
   the 2026-10-30 flattened file besides the sentence above, but check the
   current Overleaf version).
3. Add `Rousseeuw1993` to the bibliography (entry in section 4).
4. No change to `eqn:np variance`.

Related: the 2.2 text ("the absolute-residual model is multiplied by
$1.4826$") applies the same constant to the regression-based robust limits
and is consistent with this.

**Library.** No computational change: `bland_altman(scale="robust_sd")`
already computes $1.4826\,\mathrm{med}|d_n-\widetilde d|$
(`method_comparison.py`, `_ba_point_estimates`). Only its docstring needs
correcting: it calls the MAD "the manuscript's unscaled
$\widetilde{\sigma}_d$, cf. `_numerics.robust_sd`", which is true only for odd
$N$; it should instead describe it as the normal-consistent MAD, matching the
manuscript's $\widetilde{s}_d$.
Library: `bland_altman(scale="robust_sd", loa_method="normal"|"quantile")`.

### 1.12 Regression-based comparisons: Passing–Bablok corrections, Theil–Sen *in silico*, Deming *in vivo* ("Regression-Based Comparisons", 10/30 draft)
Context only (nothing to check here): *in vivo* → Deming; *in silico* →
Theil–Sen as the primary robust estimator, Passing–Bablok reported alongside.
Passing–Bablok assumes error in both methods, so with an exact reference it
biases the slope upward. Each sub-item below is one edit. Line numbers are
from the draft saved 2026-11-05 10:02 and will drift; the quoted text is the
anchor.

#### 1.12.1 [x] Intro: state which estimator is used in which regime
Done on Overleaf (2026-11-05): "The consequences of this distinction…" was
replaced by "This distinction determines the regression estimator: … Deming
regression is used." Passing–Bablok stays *in silico* only; *in vivo* it is
the fallback in 1.12.11.

#### 1.12.1a [ ] Intro: add cross-references and the reason for each estimator (optional)
**Where:** first paragraph of "Regression-Based Comparisons" (~l. 4222), between
"…with neither variable treated as error-free." and "This distinction must
also be accounted for…". Needs 1.12.2 (Passing–Bablok label) or the reference
compiles as "??".
**Find:**
```latex
This distinction determines the regression estimator: in the \textit{in silico} regime, Theil--Sen regression is the primary robust estimator, with Passing--Bablok regression reported alongside it for comparability with the method-comparison literature, but in the \textit{in vivo} regime, Deming regression is used.
```
**Replace with:**
```latex
This distinction determines the regression estimator. In the \textit{in silico} regime, Theil--Sen regression (Section~\ref{sec:Reg:subsec:comparison:subsubsec:theil-sen}) is the primary robust estimator because it treats the reference as error-free, with Passing--Bablok regression (Section~\ref{sec:Reg:subsec:comparison:subsubsec:passing-bablok}) reported alongside it for comparability with the method-comparison literature. In the \textit{in vivo} regime, Deming regression (Section~\ref{sec:Reg:subsec:comparison:subsubsec:deming}) is used because it accounts for error in both methods through the error variance ratio $\lambda$.
```

#### 1.12.2 [x] Passing–Bablok: add the missing section label
The Theil–Sen subsection, the Deming subsection and 1.12.1 reference
`sec:Reg:subsec:comparison:subsubsec:passing-bablok`, which is not defined
(compiles as "??").
**Where:** ~l. 4227.
**Find:**
```latex
\subsubsection{Passing-Bablok Regression}
```
**Replace with:**
```latex
\subsubsection{Passing-Bablok Regression}
\label{sec:Reg:subsec:comparison:subsubsec:passing-bablok}
```

#### 1.12.3 [x] Passing–Bablok: state its error assumption
Done (draft saved 2026-11-05 16:46) with different wording: "Its
method-comparison formulation assumes that both methods have measurement
error, with \(\sigma_x^2/\sigma_y^2 \approx \beta_1^2\) …", which replaced the
old "It nevertheless assumes …" sentence.

#### 1.12.4 [x] `eqn:pb_slopes`: remove the $y_i \neq y_j$ condition and the unused $M$
Done (draft saved 2026-11-05 16:46): $M$ and the $y_i \neq y_j$ condition are gone.

#### 1.12.5 [x] `eqn:pb_slope`: index by $N_S$, average for even $N_S$, correct the rationale for $K$
Done (draft saved 2026-11-05 16:46): the cases equation and the angular-ordering
rationale are in place.

#### 1.12.5a [x] Passing–Bablok: remove two repeated statements
The paragraph around `eqn:pb_slope` defines $K$ twice (before and after the
equation) and repeats the positive-relationship assumption already stated in
the first paragraph.
**Where:** ~l. 4247–4249, the sentence after `eqn:pb_slope`.
**Find:**
```latex
\noindent where $S_{(m)}$ denotes the $m$-th order statistic of the sorted set of $N_S$ retained slopes, and $K$ is the number of retained slopes satisfying $S_{ij} < -1$.
```
**Replace with:**
```latex
\noindent where $S_{(m)}$ denotes the $m$-th order statistic of the sorted set of $N_S$ retained slopes.
```
**Find** (same paragraph, a few sentences later):
```latex
For even $N_S$, the arithmetic mean of the central slopes is an approximation to the exactly symmetric angular median. The method assumes a positive linear relationship. The intercept
```
**Replace with:**
```latex
For even $N_S$, the arithmetic mean of the central slopes is an approximation to the exactly symmetric angular median. The intercept
```

#### 1.12.6 [x] Passing–Bablok: upward bias with an exact reference
Done (end of the paragraph after `eqn:pb_intercept`).

#### 1.12.7 [x] New "Theil–Sen Regression" subsection
Done (before "Deming Regression"; label `…:subsubsec:theil-sen`).

#### 1.12.8 [x] Theil–Sen: missing bibliography entries `Theil1950b`, `Theil1950c`
The subsection cites `Theil1950b` and `Theil1950c`; only `Theil1950` is in
`mybibliography.bib`. Add to `mybibliography.bib` (Parts II and III of the
same paper; verify pages against the PDF):
```bibtex
@inproceedings{Theil1950b,
author = {Theil, Henri},
booktitle = {Proceedings of the Royal Netherlands Academy of Sciences},
pages = {521--525},
title = {{A Rank-Invariant Method of Linear and Polynomial Regression Analysis. II}},
volume = {53},
year = {1950}
}

@inproceedings{Theil1950c,
author = {Theil, Henri},
booktitle = {Proceedings of the Royal Netherlands Academy of Sciences},
pages = {1397--1412},
title = {{A Rank-Invariant Method of Linear and Polynomial Regression Analysis. III}},
volume = {53},
year = {1950}
}
```
While there: the existing `Theil1950` title has two typos ("Ploynomial",
"Analsys") → "Polynomial", "Analysis".

#### 1.12.9 [x] Theil–Sen: correct the statement about ties in the DL output
No library change is needed. Sen's interval inverts Kendall's test between
$y_i$ and $x_i-\beta_1 y_i$. Two residuals tie only when $\beta_1$ equals that
pair's slope $S_{ij}$, so ties in $x$ need no variance term. Ties in $y$ are
already subtracted in `eqn:ts_ci_variance` (`_pb_analytic_ci(...,
tie_corrected=True)`).
**Where:** paragraph after `eqn:ts_ci` (~l. 4297).
**Find:**
```latex
This approximation assumes independent observations and continuously distributed \DL outputs; ties in the latter require additional variance adjustments.
```
**Replace with:**
```latex
This approximation assumes independent observations and continuously distributed \DL outputs, so that ties among the pairwise slopes are negligible. Because the interval inverts Kendall's test between $y_i$ and $x_i-\beta_1 y_i$, ties in the \DL outputs themselves require no variance adjustment; only ties in the reference enter $V$.
```

#### 1.12.10 [x] Deming opening: Deming *in vivo*, Theil–Sen *in silico*
Done.

#### 1.12.11 [x] Deming: Passing–Bablok fallback with its condition
Done (single paragraph "When sufficiently reliable estimates … provides a
robust alternative, provided …").

#### 1.12.12 [x] Deming: "orthogonal" residuals only for $\lambda = 1$
Optional wording fix: `eqn:deming_objective` weights residuals in both
variables; they are orthogonal only when $\lambda = 1$, as the text itself
says two sentences later.
**Where:** sentence before `eqn:deming_objective` (~l. 4302).
**Find:**
```latex
The Deming estimator is obtained by minimizing a weighted sum of squared orthogonal residuals over both the model parameters and the latent true predictor values $\{\xi_i\}$:
```
**Replace with:**
```latex
The Deming estimator is obtained by minimizing a weighted sum of squared residuals in both variables over the model parameters and the latent true predictor values $\{\xi_i\}$:
```

#### 1.12.13 [ ] Knock-on: Figure 5 caption and image → done as 3.1.1–3.1.2
Panel C now shows Theil–Sen, so the caption and the image file both change.
The edits are in section 3.1 (one place for the figure); tick this when
3.1.1 and 3.1.2 are ticked. The Passing–Bablok vs Theil–Sen bias comparison
is now backed by a script (`sim_cusum_lambda.py --part theil_sen`, row g in
section 5); if wanted in the text, use 1.23, not the caption.

Library status (no manuscript action): `passing_bablok` implements the
published rules (`manuscript_literal` removed); `theil_sen` implements the
Theil–Sen subsection; Figure 5 panel C uses `theil_sen`. Open: allow λ = 0 in
`passing_bablok` (see 2.4).

### 1.13 [x] Inconsistent sample-variance normalisation in the Monte Carlo section — `sections/sec6.1_info-standardizedCharacterization.tex` (l. 245, 249)
$\hat\sigma^2_{\mathrm{DL},m,j}$ uses $1/(K-1)$ while $\widehat{RMSE}_{m,j}$
uses $1/K$, so the empirical decomposition
$\widehat{RMSE}^2 = \widehat{\mathrm{Bias}}^2 + \hat\sigma^2_{\mathrm{DL}}$
holds only up to the factor $(K-1)/K$ on the variance.

**Decision (2026-11-02): keep $1/(K-1)$ and add a disclaimer.** Switching to
$1/K$ would make the identity exact, but the $1/K$ variance is biased low by
$(K-1)/K$. $\hat\sigma_{\mathrm{DL}}$ is used mainly against the CRLB
($R_{m,j}$, `eqn:variability ratio`; $\Delta V_{m,j}$; the sub-CRLB
analysis), and a low-biased variance pushes all of them toward apparent
sub-CRLB precision, which is the effect that analysis is meant to detect. The
discrepancy ($1/K$ of the variance) is far smaller than the sampling
uncertainty of $\hat\sigma^2_{\mathrm{DL}}$ itself (relative standard error
$\approx\sqrt{2/(K-1)}$ for approximately normal predictions): 1 % vs 14 % at
$K = 100$, 5 % vs 32 % at $K = 20$.

**Change.** Insert directly after the $\widehat{RMSE}_{m,j}$ equation (l. 249,
before "The additional index $j$ is essential …"):
```latex
\noindent The two estimators use different normalizations: $\hat{\sigma}_{\DL,m,j}^{2}$ is the unbiased sample variance with the factor $1/(K-1)$, whereas $\widehat{RMSE}_{m,j}$ averages over all $K$ realizations. The empirical decomposition therefore holds exactly in the form
\begin{equation}
    \widehat{RMSE}_{m,j}^{2} = \widehat{\textnormal{Bias}}_{m,j}^{2} + \frac{K-1}{K}\,\hat{\sigma}_{\DL,m,j}^{2},
\end{equation}
and only approximately with $\hat{\sigma}_{\DL,m,j}^{2}$ itself. The unbiased form is retained because $\hat{\sigma}_{\DL,m,j}$ is compared with the \CRLB reference (Section~\ref{sec:Analy&Visual:subsec:infoStand:subsubsec:subcrlb var}): normalizing by $K$ would underestimate the variance by the factor $(K-1)/K$ and bias $R_{m,j}$ and $\Delta V_{m,j}$ toward apparent sub-\CRLB precision. The difference amounts to a fraction $1/K$ of the variance, which is small compared with the sampling uncertainty of $\hat{\sigma}_{\DL,m,j}^{2}$ itself, approximately $\sqrt{2/(K-1)}$ in relative terms for approximately normally distributed predictions (e.g., $1\,\%$ against $14\,\%$ for $K = 100$), and it is therefore negligible for the numbers of realizations used in \MC experiments.
```
Library: `monte_carlo.monte_carlo_condition` already uses the same convention
(`ddof=1` variance, $1/K$ RMSE); no change needed.

### 1.14 [x] Opposite error sign convention in the multivariate section (~l. 918)
$\mathbf{e} = \mathbf{c} - \hat{\mathbf{c}}$ is reference minus prediction,
the reverse of the $x - y$ convention used elsewhere. Harmless for $D^2$, but
for consistency use $\mathbf{e} = \hat{\mathbf{c}} - \mathbf{c}$.

### 1.15 [x] Broken cross-reference (~l. 1327, ~l. 1523)
`\ref{subsubsec:Lin's rho}` → `\ref{sec:Eval:subsec:RegMetrics:subsubsec:Lin's rho}`.

### 1.16 [x] ECWAS: max-type moments are not analytic (~l. 612)
"derived analytically from the null distributions as functions of sample size"
is true for $WI$, $AB$, $AS$, but not for $\max(AS,S)$ in `eqn:funato`. Covered
by the new paragraph in 2.1.

### 1.17 [x] Silveira Test 2 text swaps $x$ and $y$ (Equivalence Testing, Test 2 paragraph)
Same swap as 1.7: "the regression of $y_i - x_i$ on $x_i + y_i$" →
"the regression of $x_i - y_i$ on $x_i + y_i$", matching the table and
`eqn:me_test2`. Consistency only: flipping the sign of the response flips the
sign of the slope, so the test of a zero slope is unchanged.

### 1.18 [x] Shukla's Test 2 equivalence holds only without proportional bias (Equivalence Testing, Test 2 paragraph)
$\mathrm{Cov}(x-y,\,x+y) = \mathrm{V}[x] - \mathrm{V}[y]$. With
$x = \alpha + \beta\xi + \epsilon$ and $y = \xi + \delta$ this is
$(\beta^2 - 1)\,\mathrm{V}[\xi] + \mathrm{V}[\epsilon] - \mathrm{V}[\delta]$,
so "the slope is exactly zero if and only if $\lambda = 1$" holds only when
$\beta = 1$. A constant offset is harmless, but proportional bias makes Test 2
reject even when the precisions are equal (or mask unequal precisions). First
check whether Silveira et al.'s structural model fixes the slope at 1, in which
case "under the specified structural measurement-error model" already covers
it. If not, add after the sentence ending "$\lambda = \text{V}[\delta] /
\text{V}[\epsilon] = 1$":
```latex
This equivalence requires that the two methods share a unit slope; under
proportional bias, $\mathrm{Cov}(x - y,\, x + y)$ also contains the term
$(\beta^2 - 1)\,\mathrm{V}[\xi]$, so Test~2 is interpretable as a test of
precision only in the absence of proportional bias.
```
Don't point to the Test 1 slope as the check: it estimates
$\left((\beta - 1)\,\mathrm{V}[\xi] - \mathrm{V}[\delta]\right)/\mathrm{V}[y]$, which is pulled negative by
reference error *in vivo* (exact only *in silico*, where $\delta = 0$).
The same caveat applies to the mixed-effects Test 2 (`eqn:me_test2`).

### 1.19 [x] Mixed-effects Test 2 inherits the 1.18 caveat (Mixed-Effects Equivalence Testing, Test 2 paragraph after `eqn:me_test2`)
Within metabolite $i$, $\mathrm{Cov}(x_i - y_i,\, x_i + y_i) =
(b_i^2 - 1)\,\mathrm{V}[\xi_i] + \mathrm{V}[\epsilon_i] - \mathrm{V}[\delta_i]$,
with $b_i$ the proportional bias of metabolite $i$. Hence (a) the fixed slope
$\beta$ is zero iff $\lambda = 1$ only if every $b_i = 1$; (b) $\tau^2_\beta$
also absorbs inter-metabolite heterogeneity in proportional bias, not only in
the precision ratio; (c) the sentence that a Test 1 bias "does not alter the
Test 2 null" is true for constant bias only. Same precondition as 1.18: skip
if Silveira et al.'s structural model already fixes the slope at 1. As in
1.18, don't point to the Test 1 slope (`eqn:me_test1`) as the check.
Edits refer to the flattened text; the repo copy of
`sections/sec8_moodelComparison.tex` (l. ~258–265) still has the older
"translation correction … is applied" sentence in place of edit 3's target.

1. Replace "By the Shukla result~\cite{Shukla1973} underlying Test~2, the fixed
   slope $\beta$ is zero if and only if the model-level error variance ratio
   $\lambda = 1$, and the null $H_{0,2}: \beta = 0$ is the model-level
   precision test." with:
   ```latex
   By the Shukla result~\cite{Shukla1973} underlying Test~2, and provided that, as in the per-metabolite case, the two methods share a unit slope for every metabolite, the fixed slope $\beta$ is zero if and only if the model-level error variance ratio $\lambda = 1$, and the null $H_{0,2}: \beta = 0$ is the model-level precision test. Proportional bias in a metabolite shifts that metabolite's slope away from zero even when the two methods are equally precise (Section~\ref{subsubsec:silveira}).
   ```
2. Replace "The random slope variance $\tau^2_\beta$ quantifies inter-metabolite
   heterogeneity in the precision ratio." with:
   ```latex
   The random slope variance $\tau^2_\beta$ quantifies inter-metabolite heterogeneity in the precision ratio, together with any inter-metabolite heterogeneity in proportional bias.
   ```
3. Replace "Because the Test~2 slope is unaffected by a constant shift of either
   method, a non-zero bias established by Test~1 does not alter the Test~2
   null." with:
   ```latex
   Because the Test~2 slope is unaffected by a constant shift of either method, a constant bias established by Test~1 does not alter the Test~2 null; proportional bias does, as noted above.
   ```

### 1.20 [x] Silveira Test 3 paragraph: $\lambda$ is not estimated in Test 2, and Test 2 needs no translation correction (Equivalence Testing, Test 3 paragraph, 10/30 draft l. 4202–4204)
Current text (10/30 draft), with the two problem phrases in bold:
> Test 3 (Agreement) assesses concordance with the structural bisector line
> using Deming regression \cite{Linnet1998}, which accounts for measurement
> error in both variables by incorporating the error variance ratio $\lambda$
> **estimated in Test~2**. […] Analytical intervals for the Deming intercept
> and slope are obtained from jackknife standard errors […].
> **As with Test~2**, a translation correction for residual bias is applied
> when Test~1 is not satisfied. Section~\ref{…regression} describes […].

1. **"$\lambda$ estimated in Test~2".** Test 2 tests $\lambda = 1$; it does not
   estimate $\lambda$, and $\lambda$ is not identifiable from single paired
   measurements (D2). It is supplied from independent precision estimates, as
   the mixed-effects Test 3 text already says for $\lambda_{i,n}$. Replace the
   first sentence with:
   ```latex
   \textcolor{black}{\textbf{Test~3 (Agreement)}} assesses concordance with the structural bisector line using Deming regression \cite{Linnet1998}, which accounts for measurement error in both variables through the error variance ratio $\lambda$ (Eqn.~\ref{eqn:deming_lambda}). Because $\lambda$ cannot be estimated from single paired measurements, it is supplied from independent precision estimates of the two methods; Test~2 only tests whether $\lambda = 1$. In the \textit{in silico} regime the reference is exact, so $\lambda = 0$ and Deming regression reduces to ordinary least-squares regression of $x_i$ on $y_i$.
   ```
   The last sentence is optional; it makes explicit what the regime pointer at
   the end of the paragraph implies. If a label is added to the Deming
   subsubsection (handover E4, `sec:Reg:subsec:comparison:subsubsec:deming`),
   "(Section~\ref{…deming})" can follow "independent precision estimates of
   the two methods".
2. **"As with Test~2".** The Test 2 paragraph now says a constant bias does
   not alter the Test 2 null, so no translation correction is applied there.
   Replace with:
   ```latex
   A translation correction for residual bias is applied when Test~1 is not satisfied.
   ```

Library follow-up (only if the optional *in silico* sentence is kept):
`method_comparison.deming` and `mixed_effects` Test 3 reject a zero
reference error variance, so the $\lambda = 0$ (OLS) limit cannot currently be
run through them.

### 1.21 [x] CUSUM: the $\lambda$ misspecification rule is wrong (Passing-Bablok Regression, CUSUM paragraph)
The full simulation run (2026-11-07, R = 2000 per cell, Appendix
`supp:sim:cusum_lambda`) contradicts the one-directional rule. True
$\lambda = 0.25$: $\lambda/4$ 2.5 %, $\lambda/2$ 2.9 %, $2\lambda$ 6.6 %,
$4\lambda$ 7.5 %. True $\lambda = 4$: $\lambda/4$ 9.8 %, $\lambda/2$ 8.3 %,
$2\lambda$ 3.7 %, $4\lambda$ 3.0 %. True $\lambda = 1$: 1.9–3.5 % in every
direction. The test turns liberal when the supplied $\lambda$ moves towards 1
(perpendicular flips) and conservative when it moves away. The
$\lambda/2$, $\lambda$, $2\lambda$ recommendation still holds.
**Where:** CUSUM paragraph of "Passing-Bablok Regression" (~l. 4297).
**Find:**
```latex
Overestimating $\lambda$ makes the test conservative and underestimating it makes the test liberal.
```
**Replace with:**
```latex
A $\lambda$ misspecified towards $1$, the value that corresponds to perpendicular flips, makes the test liberal, and one misspecified away from $1$ makes it conservative (Appendix~\ref{supp:sim:cusum_lambda}).
```
Needs 2.12 (appendix included) or the reference compiles as "??".

### 1.22 [x] ECWAS: quote the simulated type-I error (optional)
Supported by Appendix `supp:sim:ecwas_type1` (full run 2026-11-06). The
earlier notes' 7.4 % / 4.6 % did not reproduce; use these values.
**Where:** "Critical values for the composite statistics" paragraph (~l. 2242).
**Find:**
```latex
using that reference distribution inflates the type-I error rate.
```
**Replace with:**
```latex
using that reference distribution inflates the type-I error rate (7.2--8.0\,\% at a nominal 5\,\% for 30--500 observations per group, against 5.0--5.4\,\% for permutation critical values; Appendix~\ref{supp:sim:ecwas_type1}).
```

### 1.23 [x] Passing–Bablok with an exact reference: quote bias and coverage (optional)
Full run 2026-11-06 (Appendix `supp:sim:cusum_lambda`, Theil–Sen table,
R = 5000): slope bias +0.018 (continuous reference) and +0.049 (5 levels)
for Passing–Bablok against < 0.001 for Theil–Sen; 95 % CI coverage 89.9 % and
84.6 % for Passing–Bablok against 94.6 % and 95.4 % for Theil–Sen. The
under-coverage is a second reason, not yet in the draft, for making
Theil–Sen primary *in silico*.
**Where:** end of the paragraph after `eqn:pb_intercept` (~l. 4285).
**Find:**
```latex
potentially introducing a slight upward bias.
```
**Replace with:**
```latex
potentially introducing a slight upward bias. Because the confidence interval is centred on the biased estimate, it also under-covers: in simulation, nominal 95\,\% intervals covered the true slope in 85--90\,\% of datasets, against 95\,\% for the Theil--Sen interval (Appendix~\ref{supp:sim:cusum_lambda}).
```

#### 1.23a [ ] Move the exact-reference caveat after the CI paragraph (follow-up to 1.23)
After 1.23 the paragraph after `eqn:pb_intercept` criticises "the confidence
interval" one paragraph before the interval is defined, has two "Because …"
sentences, still hedges the bias ("can increase", "potentially", "slight")
although the next sentence shows it, and says both "in simulation" and
"\textit{in silico}". Fix: end that paragraph at the median definition, and
put the caveat, stated once as fact with its size (slope +0.018 for a
continuous reference, +0.049 for five levels; true slope 1, n = 150), after
the CI paragraph. The new paragraph also says that the paired bootstrap
alternative does not repair this, since it is centred on the same estimate.

##### 1.23a.1 [x] Remove the caveat from the `eqn:pb_intercept` paragraph
**Where:** end of the paragraph after `eqn:pb_intercept` (~l. 4285).
**Find:**
```latex
and $\hat{\beta}_1$ is the slope estimate from Eqn.~\ref{eqn:pb_slope}. Because the shift by $K$ is designed for errors in both methods, it can increase the estimated slope relative to the unshifted median when the reference is exact, potentially introducing a slight upward bias. Because the confidence interval is centered on the biased estimate, it also under-covers: in simulation, nominal 95\,\% intervals covered the true slope in 85--90\,\% of datasets, against 95\,\% for the Theil--Sen interval (Appendix~\ref{supp:sim:cusum_lambda}). Accordingly, in the \textit{in silico} regime, Passing--Bablok regression is retained for comparability, while Theil--Sen regression (Section~\ref{sec:Reg:subsec:comparison:subsubsec:theil-sen}) is the primary estimator.
```
**Replace with:**
```latex
and $\hat{\beta}_1$ is the slope estimate from Eqn.~\ref{eqn:pb_slope}.
```

##### 1.23a.2 [x] Add the caveat as its own paragraph after the CI paragraph
Done (paragraph "The shift by $K$ is designed for errors in both methods. …"
after the CI paragraph).

##### 1.23a.3 [x] Say that the bootstrap interval does not fix the bias (optional)
The CI paragraph offers the paired bootstrap as an alternative; it is
centred on the same biased estimate, so it under-covers too (reasoned, not
simulated; the 85–90 % figure is for the rank-based interval only).
**Where:** the new paragraph after the CI paragraph (~l. 4288).
**Find:**
```latex
and because the confidence interval is centered on the biased estimate, the interval under-covers. In Appendix~\ref{supp:sim:cusum_lambda}, the slope was overestimated by 0.018 for a continuous reference and by 0.049 for a reference with five distinct levels (true slope 1), and nominal 95\,\% intervals covered
```
**Replace with:**
```latex
and because both the rank-based and the bootstrap intervals are centered on the biased estimate, they under-cover. In Appendix~\ref{supp:sim:cusum_lambda}, the slope was overestimated by 0.018 for a continuous reference and by 0.049 for a reference with five distinct levels (true slope 1), and nominal 95\,\% rank-based intervals covered
```

### 1.24 [x] Cluster-robust correction: quote the simulated rejection rates (optional)
Full run 2026-11-06 (Appendix `supp:sim:cluster_robust`, R = 10 000). The
2.7 paragraph is still inside a `\todo[inline]{…}` in the draft (l. 4499);
remove the `\todo[inline]{` wrapper and its closing `}` when applying it.
**Where:** 2.7 paragraph, after `eqn:sandwich mean` (~l. 4499).
**Find:**
```latex
With few clusters, $\hat{V}$ is biased downwards and normal reference distributions over-reject.
```
**Replace with:**
```latex
With few clusters, $\hat{V}$ is biased downwards and normal reference distributions over-reject; with 10 clusters, a nominal 5\,\% test of a regression coefficient rejects a true null hypothesis in 12--17\,\% of datasets (Appendix~\ref{supp:sim:cluster_robust}).
```
If D4 is decided as "CR2 always", the CR1 sentence of 2.7 changes too (see D4).

---

### 1.25 [ ] Regression-based limits of agreement: log-linear scale model (Regression-Based Limits of Agreement)
Decided 2026-12-11: model the standard deviation of the differences as
log-linear in $c$, in both the parametric and the robust branch (option 2).
Library work is in 1.25.8; the choice between a fixed log-linear model and
an adaptive one is D5 (decided 2027-01-01: fixed log-linear plus a
pre-specified linear-scale sensitivity analysis; text in 1.25.9).

**Correction to the earlier motivation.** The 90 % coverage quoted for the
linear Theil–Sen scale model came mostly from a library defect, not from the
linear form: the private `_theil_sen` used by `bland_altman` sets the
intercept to `median(y) - slope * median(x)` (scipy's `method="separate"`),
whereas the manuscript defines it as the median of the residuals
(`eqn:pb_intercept`; Theil–Sen subsection). With the manuscript's intercept,
a linear scale model covers 93–96.5 % at every concentration when the SD is
linear in $c$ (see D5). The log-linear model is still exact when the SD is
log-linear and keeps $\hat\sigma_d(c)$ positive; it is not a fix for the
defect, which 1.25.8 (a) fixes regardless.

#### 1.25.1 [x] Scale-model paragraph
Applied on Overleaf 2026-12-11 (text below, for the record):
```latex
For the parametric estimators, $\hat{\beta}(c)$ is obtained by ordinary least squares regression of $d_n$ on $c_n$, and the scale by least squares regression of $\log\lvert r_n\rvert$, with $r_n = d_n - \hat{\beta}(c_n)$, on $c_n$, so that $\hat{\sigma}_d(c) = 1.887\,\exp(\hat{\gamma}_0 + \hat{\gamma}_1 c)$; the constant $\exp\{(\gamma_E + \log 2)/2\} \approx 1.887$ corrects for the mean of $\log\lvert Z\rvert$ under conditional normality~\cite{Harvey1976}. For the robust estimators (Section~\ref{sec:Reg:subsec:comparison:subsubsec:ba:robust}), both regressions use the Theil--Sen estimator and $\hat{\sigma}_d(c) = 1.4826\,\exp(\hat{\gamma}_0 + \hat{\gamma}_1 c)$, since the median of $\log\lvert Z\rvert$ is $\log 0.6745$. Modeling the logarithm of the absolute residuals makes the error around the scale model identically distributed across $c$, the setting in which both estimators are consistent, and keeps $\hat{\sigma}_d(c)$ positive. Residuals equal to zero are excluded from the scale fit.
```
If it is still inside `\todo[inline]{…}`, remove the wrapper and its closing
`}`.

#### 1.25.2 [x] Interpretation of $\hat\gamma_1$
**Where:** end of the paragraph in 1.25.1.
**Find:**
```latex
Residuals equal to zero are excluded from the scale fit.
```
**Replace with:**
```latex
Residuals equal to zero are excluded from the scale fit. Under this model, $\exp(\hat{\gamma}_1)$ is the factor by which the standard deviation of the differences changes per unit of $c$; $\hat{\gamma}_1 = 0$ corresponds to constant variance, and the limits of agreement are curved rather than straight lines.
```

#### 1.25.3 [x] Default functional form
**Where:** first paragraph of "Regression-Based Limits of Agreement", after
the equation (~l. 3830).
**Find:**
```latex
A linear model in $c$ is used as the default, with residual diagnostics used to assess adequacy.
```
**Replace with:**
```latex
By default, the bias is modeled as linear in $c$ and the standard deviation as log-linear in $c$, and adequacy is assessed from residual diagnostics, in particular a plot of $\log\lvert r_n\rvert$ against $c_n$.
```

#### 1.25.4 [x] Equation: show the scale model
Optional. `equations/eqn_ba_loa_heteroscedastic.tex` shows only
$\hat\beta(c) \pm 1.96\,\hat\sigma_d(c)$; the log-linear form is defined in
the text (1.25.1). If a displayed form is wanted:
**Find:**
```latex
    \widehat{\mathrm{LoA}}(c) = \hat{\beta}(c) \pm 1.96\,\hat{\sigma}_d(c)
```
**Replace with:**
```latex
    \widehat{\mathrm{LoA}}(c) = \hat{\beta}(c) \pm 1.96\,\hat{\sigma}_d(c), \qquad \hat{\sigma}_d(c) = k\,\exp(\hat{\gamma}_0 + \hat{\gamma}_1 c)
```
with "where $k$ is the normal-consistency constant given below" added to
the `\noindent where …` sentence.

#### 1.25.5 [ ] Bibliography: `Harvey1976`
Entry in section 4.

#### 1.25.6 [x] Figure 5 panel B and caption
*2026-12-11:* regenerated in the repository (log-linear limits, corrected
intercept). Bias now 0.43 → 1.59 mM, so the caption's "from about 0.4 to
1.6~mM" and "outside the acceptable limits" still hold; no caption change.
Remaining: re-upload the PNG (3.1.1 — the version from before 2026-12-11 is
outdated too).
After 1.25.8: regenerate the toy outputs and Figure 5; the limits of
agreement in panel B become curves and the bias line changes slightly
(intercept convention). Re-check the caption numbers in 3.1.2 ("from about
0.4 to 1.6~mM") against `figure05_ba_curves.csv`, re-upload the PNG (3.1.1).

#### 1.25.7 [ ] Robust subsection: constant-variance case unchanged
No edit needed: `eqn:median absolute deviation` (the constant-variance robust
limits) keeps 1.4826 × MAD. Listed so it is not changed by mistake.

#### 1.25.8 [x] Library (`method_comparison.bland_altman`, `conditional=True`)
*Done 2026-12-11:* (a), (b), (c), (d), (f). *2027-01-01:* (g); (e) dropped (D5).
`scale_model="loglinear"` is the default; `"linear"` keeps the old model.
New `BlandAltmanResult.scale_model` and `.conditional_sd(c)`;
`viz.plot_bland_altman` uses it. 331 tests and the doctests pass.
(a) **Intercept convention (defect, fix regardless of D5).** `_theil_sen`
returns `median(y) - slope * median(x)`; change to `median(y - slope * x)`,
as in `theil_sen()`, `passing_bablok()` and `regression.theil_sen`
(`method="joint"`). Affects the conditional bias line and the scale line.
(b) **Log-linear scale model.** New `scale_model` argument, `"loglinear"`
(default) and `"linear"` (current behaviour, kept for comparison):
parametric: OLS of $\log|r_n|$ on $c_n$, $\hat\sigma_d(c) = e^{(\gamma_E + \log 2)/2}\exp(\hat\gamma_0 + \hat\gamma_1 c)$, constant 1.88726;
robust: Theil–Sen (median-of-residuals intercept) of $\log|r_n|$ on $c_n$, constant $1/\Phi^{-1}(0.75)$.
Exclude $r_n = 0$ from the scale fit and record how many were excluded in
`meta.warnings`. The bootstrap bands refit the full analysis, so they need
no change beyond using the new model.
(c) **Configuration and docs.** Update `conditional_scale_model` strings,
the `bland_altman` docstring (remove "SD(c) … can become negative" for the
log-linear model), `LIBRARY_IMPLEMENTATION_SPEC.md`, CHANGELOG.
(d) **Tests.** Unit tests for both constants (large-$n$ recovery of a known
$\sigma(c)$); a coverage test: log-linear truth → pointwise coverage of the
95 % limits within Monte Carlo error at the ends of the range; linear truth
with the linear model and the fixed intercept → likewise.
(e) ~~If D5 is decided as adaptive: the selection step inside `_ba_core`, so
that the bootstrap repeats it in every resample.~~ Not needed (D5 → fixed
log-linear with a sensitivity analysis).
(f) Regenerate the toy outputs (`compute_toy_analysis.py`, then the figure
scripts) → 1.25.6.
(g) *Done 2027-01-01 (D5):* `method_comparison.bland_altman_scale_sensitivity`
runs `bland_altman` with `scale_model="loglinear"` (primary) and `"linear"`
(sensitivity) on the same data, settings and seed. It returns both results,
the difference between the two sets of limits on the concentration grid and
its maximum, the diagnostic data ($c_n$, $\log\lvert r_n\rvert$, equal-count
binned medians, or means for `scale="sd"`, and both fitted models as the
expected $\log\lvert r\rvert$), and, with `acceptable_limits=(low, high)`,
whether each model's limits lie inside them over the data range (outer
bootstrap bands, else point limits) and whether the two conclusions agree.
Plots: `viz.plot_ba_scale_diagnostic`, `viz.plot_ba_scale_sensitivity`.
Tests cover shared bias, agreement with direct calls, the diagnostic
tracking the true shape (log-linear and linear truth, n = 4000), the
acceptability check and argument validation.

#### 1.25.9 [ ] Pre-specified sensitivity analysis for the scale model (D5)
**Where:** first paragraph of "Regression-Based Limits of Agreement", the
sentence from 1.25.3 (~l. 4336 of the 12/22 flattened draft). Apply after
1.25.3. If 1.25.3 has not been applied yet, use the old sentence ("A linear
model in $c$ is used as the default, with residual diagnostics used to
assess adequacy.") as the Find text instead.
**Find:**
```latex
By default, the bias is modeled as linear in $c$ and the standard deviation as log-linear in $c$, and adequacy is assessed from residual diagnostics, in particular a plot of $\log\lvert r_n\rvert$ against $c_n$.
```
**Replace with:**
```latex
By default, the bias is modeled as linear in $c$ and the standard deviation as log-linear in $c$. Because the shape of $\sigma_d(c)$ is difficult to identify from data at typical sample sizes, and choosing it after inspecting the data would invalidate the nominal coverage of the confidence bands, the functional form is specified in advance: the log-linear limits are the primary result, and limits computed with a standard deviation linear in $c$~\cite{Bland1999} are reported as a pre-specified sensitivity analysis. Where both sets of limits lead to the same conclusion relative to the acceptable limits, the choice of scale model does not affect the conclusion. Where they differ, a plot of $\log\lvert r_n\rvert$ against $c_n$ indicates which model is supported at a given concentration: under the log-linear model, $\log\lvert r_n\rvert$ scatters about a straight line, whereas a standard deviation linear in $c$ produces a concave trend. Because $\log\lvert Z\rvert$ has a long lower tail, the shape is judged from binned medians of $\log\lvert r_n\rvert$ rather than from the individual points.
```
The first sentence keeps 1.25.3's default; "adequacy is assessed from
residual diagnostics" is now covered by the last three sentences. The rest
of the paragraph ("Confidence bands on both functions are reported, …")
is unchanged. `Bland1999` is already cited in the draft (~l. 4353); its
entry is listed in section 4.

## 2. New text needed (library behavior the manuscript does not yet describe)

### 2.1 [x] ECWAS critical values — new paragraph after `eqn:funato` (Distributional Similarity, "Hypothesis Tests for DL-Based Studies")
The three components are correlated under $H_0$ (Wilcoxon–AntiSavage
$\approx -0.87 \to -\sqrt3/2$; Ansari-Bradley–AntiSavage $\approx -0.34$), so
$\chi^2_3$ is anti-conservative (7.3 % type-I error at nominal 5 % for
100 + 100 observations; permutation null 5.0 %; full run 2026-11-06, 1.22). Library default:
joint permutation null, 10 000 relabelings.
```latex
\paragraph{Critical values for the composite statistics.}
The three components of Eqns.~\ref{eqn:ecwas} and \ref{eqn:funato} are linear rank
statistics computed from the same pooled ranks and are therefore not independent under the
null hypothesis. For linear rank statistics, the null correlation between two components
equals the correlation between their score functions~\cite{Hajek1999}, so it depends only on
the sample sizes. The Wilcoxon and Ansari-Bradley components are uncorrelated, because the
Ansari-Bradley scores are symmetric about the middle rank. In contrast, the Wilcoxon and
AntiSavage components have a correlation of approximately $-0.87$, which tends to
$-\sqrt{3}/2$ in large samples, and the Ansari-Bradley and AntiSavage components have a
correlation of approximately $-0.34$. Consequently, $T_{ECWAS}$ does not follow a $\chi^2$
distribution with three degrees of freedom, and using that reference distribution inflates the
type-I error rate. K\"{o}ssler and Mukherjee~\cite{Kossler2019} derived the asymptotic null
distributions of the Euclidean and Mahalanobis forms of the statistic, but no closed form is
available for the max-type shape component of Eqn.~\ref{eqn:funato}.

This work therefore obtains critical values from the permutation distribution of the composite
statistic~\cite{Good2005}, following the procedure in
Section~\ref{sec:perf:subsec:bootstrap}. Under the null hypothesis, the group labels of the
pooled sample are exchangeable. The labels are randomly reassigned $P$ times with the group
sizes held fixed. For each relabeling $k$, all three components are recomputed and
standardized by the same null means and standard deviations as the observed statistic,
yielding $T^{(k)}_{\mathrm{perm}}$. Recomputing the components jointly preserves their
correlation structure. The critical value at significance level $\alpha$ is the $(1-\alpha)$
quantile of $\{T^{(k)}_{\mathrm{perm}}\}_{k=1}^{P}$, and the $p$-value follows
Eqn.~\ref{eqn:permutation_pval}, which counts the observed statistic as a member of the
permutation distribution and therefore cannot be zero~\cite{Phipson2010}. For the max-type
variant, $\mu_{\max}$ and $\sigma_{\max}$ are estimated as the mean and standard deviation of
$\max(AS, S)$ over the same relabelings. Because the statistics depend on the data only
through their ranks, the permutation distribution depends only on the two sample sizes when
there are no ties; tied values are assigned averaged (midrank) scores. The procedure is
distribution-free, valid for any sample size, and applies unchanged to both variants. This
work uses $P = 10\,000$ relabelings. The number of relabelings and the random seed should be
reported so that the result can be reproduced exactly.
```
New bibliography entries: `Phipson2010`, `Hajek1999` (see section 4).
Checked 2026-11-02: paragraph is in, but both keys are still missing from
the project's `mybibliography.bib`.

### 2.2 [x] Bland–Altman: how the conditional models and confidence bands are computed — "Regression-Based Limits of Agreement" and "Confidence Intervals and Clinical Acceptability" (~l. 1510–1521)
The manuscript says $\hat\beta(c)$ and $\hat\sigma_d(c)$ are "each modeled by
regression on $c$" and that confidence bands are reported, but not how. Add at
the end of "Regression-Based Limits of Agreement":
```latex
For the parametric estimators, $\hat{\beta}(c)$ is obtained by ordinary least squares
regression of $d_n$ on $c_n$, and $\hat{\sigma}_d(c)$ by least squares regression of the
absolute residuals $|d_n - \hat{\beta}(c_n)|$ on $c_n$, multiplied by $\sqrt{\pi/2}$ so that
it estimates a standard deviation under conditional normality~\cite{Bland1999}. For the
robust estimators (Section~\ref{...robust...}), both regressions use the Theil--Sen
estimator, and the absolute-residual model is multiplied by $1.4826$, since the median
absolute residual of a normal variable is $0.6745\,\sigma$.
```
and replace the first sentence of "Confidence Intervals and Clinical Acceptability" with:
```latex
Confidence intervals are reported on both the estimated bias and the limits of agreement at
each concentration, reflecting the uncertainty arising from finite sample size~\cite{Lu2016}.
They are obtained from a paired bootstrap of the $(x_n, y_n)$ pairs, in which the complete
analysis (bias and scale models) is refitted to each resample and pointwise percentile bands
are taken over a grid of $c$ (Section~\ref{sec:perf:subsec:bootstrap}). For the parametric
constant-variance limits only, the analytical intervals of Bland and Altman~\cite{Bland1999}
may be used instead: $\bar{d} \pm t_{N-1,\,0.975}\,s_d/\sqrt{N}$ for the bias and
$\mathrm{LoA} \pm t_{N-1,\,0.975}\,s_d\sqrt{1/N + 1.96^2/(2(N-1))}$ for each limit.
```
Fill in the `\ref{...robust...}` placeholder with the label of "Robust Estimation of Bias".
Library: `bland_altman(conditional=True, ci_method="bootstrap"|"analytic")`.

### 2.3 [x] Passing–Bablok confidence intervals — "Passing-Bablok Regression" (~l. 1617)
The manuscript states 95 % intervals but not the method. Library default: the
analytic rank-based interval of Passing & Bablok (1983); paired percentile
bootstrap available. Add after `eqn:pb_intercept`:
```latex
Confidence intervals follow Passing and Bablok~\cite{Passing1983}. With
$C_{\gamma} = z_{1-\gamma/2}\sqrt{N(N-1)(2N+5)/18}$, $M_1 = \operatorname{round}\!\left((N_S - C_{\gamma})/2\right)$
and $M_2 = N_S - M_1 + 1$, the $100(1-\gamma)\%$ interval for the slope is
$\left[S_{(M_1+K)},\, S_{(M_2+K)}\right]$, and the interval for the intercept is
$\left[\widetilde{\mu}(x_i - \hat{\beta}_{1,U}\, y_i),\, \widetilde{\mu}(x_i - \hat{\beta}_{1,L}\, y_i)\right]$,
where $\hat{\beta}_{1,L}$ and $\hat{\beta}_{1,U}$ are the lower and upper slope limits.
A paired bootstrap interval (Section~\ref{sec:perf:subsec:bootstrap}) is a distribution-free
alternative when the rank-based approximation is in doubt, for example for small $N$.
```

### 2.4 [x] Passing–Bablok CUSUM linearity test — "Passing-Bablok Regression" (10/30 draft l. 4254)
The manuscript cites the test but does not define it or its critical value.
D2 is decided (bootstrap default, $\lambda$ supplied), so the earlier split
into a "common part" plus calibration sentences in D2 is replaced by the
single draft below. The asymptotic critical value appears only as the reason
for the bootstrap; the estimator wording is generic so it also covers
Theil–Sen; and it cites only labels that already exist (`eqn:deming_lambda`,
`eqn:permutation_pval`).

**Placement:** end of "Passing-Bablok Regression", after "The
\textit{cumulative sum} linearity test should be reported alongside the
regression results \cite{Passing1983,Bilic-Zulle2011}." and before "A
detected departure from linearity indicates…".
```latex
The test classifies each observation by the sign of its residual $e_i = x_i - (\hat{\beta}_0 + \hat{\beta}_1 y_i)$ and assigns the score $r_i = \sqrt{n_-/n_+}$ if $e_i > 0$, $r_i = -\sqrt{n_+/n_-}$ if $e_i < 0$, and $r_i = 0$ otherwise, where $n_+$ and $n_-$ are the numbers of positive and negative residuals, so that $\sum_i r_i = 0$. The scores are ordered by the position of each observation along the fitted line, and the test statistic is $H = \max_k \bigl|\sum_{i \le k} r_{(i)}\bigr| / \sqrt{n_+ + n_- + 1}$. Because the line is estimated from the same data, the null distribution of $H$ is not the Kolmogorov distribution~\cite{Durbin1973}, and the classical critical value of $1.36$ at $\alpha = 0.05$~\cite{Passing1983} is strongly conservative. Critical values are therefore obtained by a wild bootstrap under the fitted linear model~\cite{Stute1998}: each residual is multiplied by a random sign along a direction set by the error variance ratio $\lambda$ (Eqn.~\ref{eqn:deming_lambda}) and added back to its fitted position, the line is re-estimated with the same estimator, and $H$ is recomputed. The $p$-value follows Eqn.~\ref{eqn:permutation_pval} with the bootstrap replicates in place of permutations.

The bootstrap is calibrated only when this direction matches the error structure of the data. In the \textit{in silico} regime the reference is exact, $\lambda = 0$, and residuals are flipped vertically. In the \textit{in vivo} regime, $\lambda$ cannot be estimated from single paired measurements and is supplied as for Deming regression, from independent precision estimates of the two methods. A $\lambda$ misspecified towards $1$ (perpendicular flips) makes the test liberal, and one misspecified away from $1$ makes it conservative (Appendix~\ref{supp:sim:cusum_lambda}); when $\lambda$ is known only approximately, the test is repeated at $\lambda/2$, $\lambda$, and $2\lambda$, and the largest $p$-value is reported.
```
*Corrected 2026-11-09 after the full simulation run (see 1.21, which carries
the same fix as a Find/Replace against the draft).*
New bibliography entries: `Durbin1973`, `Stute1998` (neither is in
`mybibliography.bib`).

**Theil–Sen (handover E3):** the draft already defines Theil–Sen in "Theil-Sen
Estimator" (l. 1713, `sec:Eval:subsec:RegMetrics:subsubsec:theil-sen`). The
new Theil–Sen subsection in the regression section should cite that
definition rather than repeat it, and add one sentence: "The linearity test
of Section~\ref{…passing-bablok} applies unchanged, with $\lambda = 0$." Tell
ChatGPT about the existing section when using the handover.

**Library (to do):**
- `method_comparison.passing_bablok`: accept
  `cusum_bootstrap_variance_ratio=0` (vertical flips), so the *in silico*
  sentence above holds for Passing–Bablok as well; it currently requires a
  positive value. `theil_sen` already fixes $\lambda = 0$.
- Optional: a helper or documented recipe for the $\lambda/2$, $\lambda$,
  $2\lambda$ sensitivity check (report the largest $p$-value).
- Simulation supporting the calibration claims (D2 table, section 5 row g):
  **done 2026-11-06**, `assets/publication/simulations/sim_cusum_lambda.py`
  and `sim_pb_cusum_calibration.py` (results in D2, 2026-11-09 update).

### 2.5 [x] Silveira Test 3: analytic intervals — "Equivalence Testing" (~l. 1590–1592)
The manuscript requires analytic $p$-values and bootstrap bands for every test.
For Tests 1–2 the analytic results are the usual $t_{N-2}$ regression
inferences. For Test 3 (Deming) the library uses jackknife standard errors,
which the manuscript does not yet name. Add to the Test 3 description:
```latex
Analytical intervals for the Deming intercept and slope are obtained from jackknife standard
errors~\cite{Linnet1993}, $\widehat{\mathrm{SE}} = \sqrt{\tfrac{N-1}{N}\sum_{j}(\hat{\theta}_{(j)}
- \bar{\theta}_{(\cdot)})^2}$, where $\hat{\theta}_{(j)}$ is the estimate with observation $j$
omitted, and the Bonferroni-adjusted quantile $t_{N-2,\,1-\alpha/4}$.
```
New bibliography entry: `Linnet1993`.

*Status 2026-11-04:* sentence inserted in the 10/30 draft (l. 4203, after the
Bonferroni sentence). Remaining: `Linnet1993` is not yet in
`mybibliography.bib`. The rest of that Test 3 paragraph has two
inconsistencies with recent changes; see 1.20.

### 2.6 [x] Mixed-effects Test 3: estimation procedure — "Mixed-Effects Equivalence Testing", after `eqn:me_test3` (~l. 1736)
The manuscript gives the model but no estimator. Library: two-stage procedure.
Insert after the sentence on $\lambda_{i,n}$:
```latex
Because Eqn.~\ref{eqn:me_test3} combines an errors-in-variables regression with random
effects, it is estimated in two stages. First, for each metabolite $i$, the intercept
$\hat{\alpha}_i$ and slope $\hat{\beta}_i$ of $x_{i,n}$ on the latent reference value, together
with their standard errors, are estimated by York regression~\cite{York2004}, which
generalizes Deming regression to observation-specific error variances
$\sigma^2_{\mathrm{ref},i,n}$ and $\sigma^2_{\mathrm{DL},i,n}$ and reduces to it when these
are constant. Second, the metabolite-level estimates are combined in a random-effects model,
separately for the intercepts and the slopes, with $\tau^2_\alpha$ and $\tau^2_\beta$
estimated by restricted maximum likelihood~\cite{Viechtbauer2005}. Consistent with the
metabolite-balanced aggregation used throughout this work
(Section~\ref{sec:Eval:subsec:multivariate:subsubsec:error}), the fixed effects $\alpha$ and
$\beta$ are the equal-weight means of the metabolite-level estimates, so that metabolites
estimated with higher precision, such as prominent singlets, do not dominate the model-level
comparison. Confidence intervals for $\alpha$, $\beta$, $\tau^2_\alpha$ and
$\tau^2_\beta$ are obtained by a cluster bootstrap that resamples whole spectra (or subjects
\textit{in vivo}) with replacement and repeats both stages for each resample, which preserves
the intra-spectrum correlation between metabolites.
```
The last sentence reflects decision D1 (panel-conditional inference); add
the D1 paragraph below to the same subsection. New bibliography entries: `York2004`, `Viechtbauer2005`.

*Status 2026-11-04:* inserted in the 10/30 draft (l. 4465), followed by the D1
paragraph (l. 4467), before "The random effect variances…". Remaining:
`York2004` and `Viechtbauer2005` are not yet in `mybibliography.bib`.
Library (docstring only): `mixed_effects.py` ~l. 1224 describes
`lambda_{i,n}` as `test_error_variance / reference_error_variance` (DL /
reference), the inverse of the convention fixed in 1.6 and of its own
Notes (~l. 1269); the computation is unaffected.

### 2.7 [x] Small-sample correction for the cluster-robust standard errors — after `eqn:sandwich mean` (~l. 1716)
The manuscript notes that enough clusters are needed (citing Cameron2008) but
gives no correction. Library default: CR2 with Bell–McCaffrey degrees of
freedom below 50 clusters, CR1 with $t(G-1)$ above. In simulation with 10
clusters, the uncorrected estimator with a normal reference rejected a true
null in 11–18 % of cases at nominal 5 %, against 4–5 % with CR2.

**Placement:** in the paragraph after `eqn:sandwich mean`, between "…may be
closer to the number of subjects in the \textit{in vivo} regime~\cite{Cameron2008}."
and "Calculating effective sample sizes is discussed in detail in
Section~\ref{sec:Reg:subsec:comparison:subsubsec:samplesize}." (flattened
10/30 l. 4413; `sections/sec8_moodelComparison.tex:248`). The draft defines
$G$ as the number of *independent* clusters (subjects *in vivo*) to match that
paragraph, and defines $p$.
```latex
With few clusters, $\hat{V}$ is biased downwards and normal reference distributions
over-reject. A small-sample correction is therefore applied according to the number of
independent clusters $G$. For $G < 50$, the bias-reduced estimator (CR2) of Bell and
McCaffrey~\cite{BellMcCaffrey2002} is used, in which each $\hat{e}_n$ in
Eqn.~\ref{eqn:sandwich mean} is replaced by $(\mathbf{I} - \mathbf{H}_{nn})^{-1/2}\hat{e}_n$
with $\mathbf{H}_{nn} = \mathbf{X}_n(\mathbf{X}^\top\mathbf{X})^{-1}\mathbf{X}_n^\top$, and
$t$-statistics are referred to a $t$ distribution with Satterthwaite-type degrees of
freedom~\cite{Imbens2016}. For $G \geq 50$, the simpler CR1 scaling
$\tfrac{G}{G-1}\tfrac{N-1}{N-p}$, where $p$ is the number of columns of $\mathbf{X}$, with a
$t_{G-1}$ reference is used~\cite{Cameron2015}.
```
New bibliography entries: `BellMcCaffrey2002`, `Imbens2016`, `Cameron2015`.

*Simulation 2026-11-06 (Appendix `supp:sim:cluster_robust`, R = 10 000):*
CR1 + $t_{G-1}$ still over-rejects the slope at $G = 50$ (6.6 %; 8.2 % at
$G = 20$), while CR2 + Bell–McCaffrey is 4.6–5.4 % at $G$ = 10, 20, 50. The
$G \geq 50$ switch to CR1 is therefore only approximately adequate. See D4.

### 2.8 [x] Mixed-effects Test 2 also reports $\tau^2_\alpha$ (~l. 1726, optional)
The Test 2 model has a random intercept as well as a random slope; the library
reports both $\tau^2_\alpha$ and $\tau^2_\beta$. Optionally add "and
$\tau^2_\alpha$" where $\tau^2_\beta$ is discussed.

### 2.9 [x] Permutation tests: one- and two-sided alternatives — `eqn:permutation_pval` (~l. 275)
The printed $p$-value is one-sided (upper tail). Add after the equation:
```latex
\noindent Eqn.~\ref{eqn:permutation_pval} gives the upper-tailed $p$-value, appropriate for
statistics that are large under the alternative, such as distances or squared statistics.
For a two-sided test of a signed statistic, the $p$-value is twice the smaller of the
upper- and lower-tailed values, truncated at one.
```
Library: `permutation_test(alternative="greater"|"less"|"two-sided")`.

### 2.10 [x] Bootstrap interval method (~l. 259, optional)
No change required: the library default is now the percentile interval
printed in the manuscript. Optionally add: "Bias-corrected and accelerated
(BCa) intervals~\cite{Efron1987} may be preferred for markedly skewed bootstrap
distributions." (`Efron1987` would be a new entry.)

### 2.11 [x] New subsection: assessing normality — insert after "Distributions in Deep Learning" (~l. 318), before `\subsection{Error Metrics}`
Requested 2026-10-10. The manuscript notes that normality is rarely checked
(~l. 233, 311–318) but does not say how to check it. The library implements
five tests (`analysis.normality`); the draft below covers what to test, how,
and how to interpret the result, and introduces each method.
```latex
\subsubsection{Assessing Normality}
\label{sec:perf:subsec:awareness:subsubsec:normality}
When an analysis relies on a normality assumption, the assumption should be checked on the
distribution that the analysis actually assumes to be normal, typically the residuals or the
paired differences $d_n = x_n - y_n$, separately for each metabolite and test-set stratum
(Section~\ref{...distributions...}). The check should combine a graphical assessment with a
formal test. A normal quantile--quantile (Q--Q) plot shows how the distribution departs from
normality, such as skewness, heavy tails or a small number of outliers, and descriptive
measures of skewness and excess kurtosis quantify the size of the departure. A formal test
then provides an objective decision rule for the null hypothesis that the sample was drawn
from a normal distribution.

Several tests are in common use, and they differ in the departures to which they are most
sensitive. The Shapiro--Wilk test~\cite{Shapiro1965} compares the ordered sample with the
expected order statistics of a normal distribution and has high power against a wide range of
alternatives~\cite{Razali2011}; it is recommended as the default. The Anderson--Darling
test~\cite{Anderson1952} is a weighted empirical distribution function test that gives
additional weight to the tails, which makes it well suited to detecting the heavy tails often
seen in residuals near the limit of detection; when the mean and variance are estimated from
the data, its critical values must be adjusted accordingly~\cite{Stephens1974}. The
D'Agostino--Pearson omnibus test~\cite{DAgostino1973,DAgostino1990} combines standardized
sample skewness and kurtosis into a single $\chi^2_2$ statistic and therefore also indicates
the nature of a departure. The Kolmogorov--Smirnov test~\cite{Kolmogorov1933,Smirnov1948,Massey1951}
is valid only against a fully specified distribution, that is, with a mean and variance fixed
independently of the data. When these parameters are estimated from the same sample, the
classical critical values are far too conservative, and the Lilliefors
correction~\cite{Lilliefors1967} must be used instead.

The interpretation of these tests depends strongly on sample size. With the evaluation-set
sizes recommended in this work ($n \geq 500$), the tests can detect departures from normality
that are too small to affect the validity of a parametric procedure, so a significant result
should be judged against the Q--Q plot and the magnitude of skewness and kurtosis rather than
treated as decisive on its own. Conversely, in small samples the tests have low power, and
failure to reject the null hypothesis does not establish that the data are normal
(Section~\ref{sec:perf:subsec:awareness}). When the same test is applied to many metabolites,
the number of tests should be accounted for, either by a multiplicity correction or by
reporting the results descriptively. The tests also assume independent observations, so
repeated spectra from the same subject should not be pooled as if they were independent
(Section~\ref{sec:Reg:subsec:comparison:subsubsec:samplesize}). Finally, using the outcome of
a normality test to choose between a parametric and a nonparametric analysis of the same data
alters the error rates of the subsequent analysis. Where possible, the analysis should
therefore be specified in advance on the basis of the expected error structure, with the
normality assessment reported as supporting evidence.
```
Fill in the `\ref{...distributions...}` placeholder with the label of
"Distributions in Deep Learning" (that subsubsection currently has no label;
add one).

New bibliography entries: `Lilliefors1967`, `Stephens1974`, `DAgostino1973`,
`DAgostino1990`, `Razali2011` (section 4). Already present: `Shapiro1965`,
`Anderson1952`, `Kolmogorov1933`, `Smirnov1948`, `Massey1951`.

Related library issue (resolved, D6): `normality_test_suite` used to run the
Kolmogorov–Smirnov test with the sample's own mean and SD, which is exactly the
misuse the draft warns against. It now runs KS only with a user-supplied null
(`ks_mean`, `ks_std`); Lilliefors is the default.

### 2.12 [x] Include the simulation appendix
The appendix is drafted, compiled and filled from the full runs:
`assets/publication/simulations/supplement_simulations.tex` (no preamble;
`\section` + 4 `\subsection`s, labels `supp:sim`, `supp:sim:ecwas_type1`,
`supp:sim:pb_cusum_calibration`, `supp:sim:cusum_lambda`,
`supp:sim:cluster_robust`). Upload it to the Overleaf project (e.g. as
`appendix/app_simulations.tex`).
**Where:** after `\appendix` (~l. 4649).
**Find:**
```latex
\appendix
% \input{appendix/app_dictionary}
```
**Replace with:**
```latex
\appendix
\input{appendix/app_simulations}
% \input{appendix/app_dictionary}
```
Also needed: bib entries `Morris2019`, `Durbin1973`, `Stute1998`,
`BellMcCaffrey2002`, `Imbens2016`, `Cameron2015` (section 4); the
appendix uses `\cite{Kossler2019,Good2005,Passing1983,Cameron2008}`, which
are already in `mybibliography.bib`. If the journal wants a separate
supplementary file instead, compile it on its own and load `xr`
(`\externaldocument{…}`) so its `\ref`s to the main text resolve; then
write "Supplementary Section~S\ref{…}" instead of "Appendix~\ref{…}" in
1.21–1.24.

---

## 3. Figures

### 3.1 [ ] Figure 5 (toy example): new image and caption
Redesigned 2026-10-10 (commit `8a2f955`); panel C switched from
Passing–Bablok to Theil–Sen on 2026-11-09 (commit `96a81cf`), because the
reference is exact (*in silico*). The image in the draft (`images/05_…png`,
30 Oct) is the old version: panel A still has a regression line, B the
classical mean ± 1.96 SD limits, C Deming, D a single equivalence interval.

#### 3.1.1 [x] Replace the image file on Overleaf
Upload
`assets/publication/examples/toy_outputs/figures/05_same_data_different_method_comparison_questions.png`
over `images/05_same_data_different_method_comparison_questions.png`
(same name, so `\includegraphics` stays unchanged).

#### 3.1.2 [x] Replace the caption
**Where:** `\begin{figure*}` directly after the opening paragraph of
"Method Comparison Studies", `\label{fig:method comparison}` (~l. 3809).
**Find:**
```latex
    \caption{Caption:: A candidate method is compared with a reference method (n = 150 pairs). (A) Association: the two methods are strongly associated ($r = 0.988$, $ρ_C = 0.939$). The Passing–Bablok fit (slope 1.12, intercept 0.24 mM) lies above the identity line. (B) Bland–Altman: the mean difference is +0.98 mM, with 95\% limits of agreement from −0.25 to 2.21 mM. The differences increase with the pair mean, which shows a proportional, not a constant, disagreement. (C) Constant and proportional bias: the Deming fit (slope 1.11, intercept 0.32 mM) separates a constant offset from a scale error while allowing for measurement error in both methods. (D) Fit for the intended use: the confidence interval for the mean difference (0.88–1.08 mM) is compared with an equivalence margin of $\pm1.0$ mM set in advance. The interval extends past the upper margin, so equivalence is not shown. Each panel answers a different question, and a strong association (A) does not imply that the methods are interchangeable (D).}
```
**Replace with:**
```latex
    \caption{One paired \textit{in silico} dataset ($n = 150$, exact reference) answers four different method-comparison questions. \textbf{(A) Association:} the methods are strongly associated ($r = 0.988$, $\rho_C = 0.939$), but the points lie above the identity line. \textbf{(B) Bland--Altman disagreement} against the reference, with robust regression-based bias and limits of agreement (median bias, normal-consistent MAD) and 95\,\% bootstrap confidence bands. The bias increases from about 0.4 to 1.6~mM across the concentration range, and the limits of agreement lie outside the pre-specified acceptable limits of $\pm 1$~mM. \textbf{(C) Constant and proportional bias:} Because the reference is exact, Theil--Sen regression is used. It gives a slope of 1.106 [1.075, 1.135] and an intercept of 0.317 [0.113, 0.471]~mM (95\,\% CIs), indicating both proportional and constant bias, and the bootstrap-calibrated CUSUM test does not indicate a departure from linearity ($p = 0.93$). \textbf{(D) Fit for the intended use:} Silveira Tests~1--3 (bootstrap intervals, with Test~3 at the Bonferroni-adjusted 97.5\,\% level after translation correction) reject equal accuracy, equal precision and agreement with the identity line, and the limits of agreement fall outside the acceptable limits. A strong association (A) therefore does not imply that the methods are interchangeable (D).}
```
Numbers come from
`assets/publication/examples/toy_outputs/analysis/figure05_*.csv`
(Theil–Sen: `ts_*` columns; bias curve: `figure05_ba_curves.csv`, 0.40 →
1.55 mM); update them if the toy data are regenerated.

### 3.2 Figure map and in-text citations for the toy figures and the two simulation figures
Status 2026-12-29, checked against the 2026-12-22 flattened draft. The toy
figures are in the draft, but only `fig:neff` is cited in the text.
The toy script numbers its figures 1–8. The manuscript numbers figures in the
order in which their captions appear in the source, so the two numberings
differ. Use the labels, not the numbers, when applying these edits.

| Toy script | `\label` | Manuscript figure now | After 3.10–3.11 | Section | Status |
|---|---|---|---|---|---|
| 1 | `fig:correlation neq agreement` | 4 | 4 | Lin's $\rho_C$ | in draft, not cited (3.4) |
| 2 | `fig:neff` | 2 | 2 | Effective Sample Size Calculations | cited, caption needs cleanup (3.8) |
| 3 | `fig:info standardized` (new) | – | 13 | Information-Standardized Failure Mode Analysis, Visualization | not in draft, awaits simulation data (3.9) |
| 4 | `fig:operating envelope` (new) | – | 14 | Nonparametric Confidence Bounds for Stratified Error Thresholds | not in draft, awaits simulation data (3.10) |
| 5 | `fig:method comparison` | 19 | 21 | Method Comparison Studies | in draft, not cited, image and caption outdated (3.1, 3.7) |
| 6 | `fig:recal neq correct individ preds`, panel (b) of `fig:recalibration` | 9 | 9 | Model Recalibration | in draft, not cited, caption placeholder (3.6) |
| 7 | `fig:rmse hides bias var` | 3 | 3 | Errors, RMSE paragraph | in draft, not cited (3.3.1) |
| 8 | `fig:marginals ignore covariance` | 5 | 5 | Extension to Multivariate Analyses | in draft, not cited (3.5) |

The "after" column assumes that the Rizzo SNR figure is moved to its own
subsection (3.11) and that both new figures are added. Every figure from the
SNR figure onward then moves back by two. Cross-references use `\ref`, so no
text changes are needed for the renumbering.

All new text follows the manuscript's conventions: American spelling, no
semicolons, `\SNR`, `\CRLB` and `\DL` macros, and `Figure~\ref{}` for
citations.

### 3.3 [x] Toy 7: equal RMSE, different failure mechanisms (`fig:rmse hides bias var`)

#### 3.3.1 [x] Toy 7: cite the RMSE figure in the RMSE paragraph
**Where:** "Errors", paragraph "Root Mean Squared Error", before "For these reasons, $RMSE$ should not be used as the sole evaluation metric." (~l. 1407)
**Find:**
```latex
Furthermore, $RMSE$ alone does not characterize asymmetry, tail behavior, or other distributional structure in non-Gaussian error distributions.
```
**Replace with:**
```latex
Furthermore, $RMSE$ alone does not characterize asymmetry, tail behavior, or other distributional structure in non-Gaussian error distributions. It also does not distinguish between the sources of error. Because the mean squared error decomposes into the squared bias and the error variance, $MSE = \textnormal{Bias}^2 + \sigma^2$, estimators that fail through different mechanisms can yield nearly identical $RMSE$ values (Figure~\ref{fig:rmse hides bias var}). A systematic offset may be correctable through recalibration, whereas random dispersion can only be reduced, for example, by increasing the \SNR or by signal averaging.
```

#### 3.3.2 [x] Toy 7: clean up the caption
**Where:** `\label{fig:rmse hides bias var}` (~l. 1644). Removes the "Caption ::" prefix. The remedy sentences moved to the text in 3.3.1.
**Find:**
```latex
    \caption{Caption :: Similar total error can arise from different failure mechanisms. The histograms show 1200 repeated estimates of a true concentration of 5 mM (dashed line). In (a) accurate and precise is defined by negligible bias (0.003 mM), small variance (0.030 mM${}^2$) and RMSE of 0.17 mM. 
    In (b), bias-dominated performance is defined by estimates that are tightly clustered yet systematically offset (bias of 0.74 mM, variance of 0.031 mM${}^2$, and RMSE of 0.76 mM). In (c), variance-dominated, performance estimates are centered on the true concentration but widely spread (bias -0.02 mM, variance 0.60 mM${}^2$, RMSE 0.77 mM). (b) and (c) nearly identical RMSE but fail for different reasons, lead to different conclusions downstream, and therefore require different remedies. A systematic offset may be correctable by calibration. Random spread can only be reduced, for example by raising the SNR or averaging. Reporting RMSE alone hides this difference, so bias and variance (MSE = bias${}^2$ + variance) should be reported separately.}
```
**Replace with:**
```latex
    \caption{Similar total error can arise from different failure mechanisms. Each histogram shows 1200 repeated estimates of a true concentration of 5~mM (dashed line). (a) Accurate and precise: negligible bias (0.003~mM), small variance (0.030~mM$^2$), and an $RMSE$ of 0.17~mM. (b) Bias-dominated: the estimates are tightly clustered but systematically offset (bias 0.74~mM, variance 0.031~mM$^2$, $RMSE$ 0.76~mM). (c) Variance-dominated: the estimates are centered on the true value but widely dispersed (bias $-0.02$~mM, variance 0.60~mM$^2$, $RMSE$ 0.77~mM). Panels (b) and (c) have nearly identical $RMSE$ but fail for different reasons and require different remedies. Reporting the bias and variance separately, rather than $RMSE$ alone, preserves this distinction.}
```
Numbers checked against `toy_outputs/analysis/figure07_metrics.csv`.

### 3.4 [x] Toy 1: high correlation with poor agreement (`fig:correlation neq agreement`)

#### 3.4.1 [x] Cite the figure in the Lin's $\rho_C$ subsection
**Where:** "Lin's Concordance Correlation Coefficient", first paragraph (~l. 1854)
**Find:**
```latex
This is distinct from correlation: two methods can be highly correlated yet systematically disagree due to differences in mean or scale.
```
**Replace with:**
```latex
This is distinct from correlation: two methods can be highly correlated yet systematically disagree due to differences in mean or scale. Figure~\ref{fig:correlation neq agreement} illustrates this distinction for three estimators with identical random error. A constant offset leaves Pearson's $r$ unchanged, and a proportional bias even increases it slightly, whereas $\rho_C$ decreases in both cases because it penalizes departures from the line of perfect agreement.
```

#### 3.4.2 [x] Cite the figure in the Pearson's $r$ subsection (optional)
**Where:** "Pearson's Correlation Coefficient", end of the second paragraph (~l. 1679)
**Find:**
```latex
In such settings, strong overall correlation does not necessarily imply consistent performance throughout the parameter space, as poor predictions in some regions may be masked by better performance elsewhere.
```
**Replace with:**
```latex
In such settings, strong overall correlation does not necessarily imply consistent performance throughout the parameter space, as poor predictions in some regions may be masked by better performance elsewhere. More fundamentally, $r$ is invariant to changes in the location and scale of either variable, so a high correlation is compatible with substantial constant or proportional bias (Figure~\ref{fig:correlation neq agreement}).
```

#### 3.4.3 [x] Clean up the caption
**Where:** `\label{fig:correlation neq agreement}` (~l. 2130). The draft has two versions of the caption run together. This keeps the detailed one.
**Find:**
```latex
    \caption{Caption :: High association can coexist with poor agreement. (\subref{fig:correlation - accurate}) shows high association in a data from a model with high accuracy. (\subref{fig:correlation - constant bias}-\subref{fig:correlation - proportional bias}) show that even a high distributional association does not translate to high agreement. 
    High association can coexist with poor agreement. Simulated predictions are plotted against ground-truth concentrations ($n = 140$) for three estimators that share the same random error. The dashed line is identity ($y = x$) and the solid line is the fitted regression. Accurate: the points lie on the identity line ($r = 0.995$, $RMSE = 0.30$ mM, Lin's $\rho_C = 0.995$). Constant bias: every prediction is shifted by about $+2$ mM. The Pearson correlation is unchanged ($r = 0.995$), but $RMSE$ rises to $2.02$ mM and $\rho_C$ falls to $0.81$. Proportional bias: predictions scale as about $1.34×$ the truth, so the error grows with concentration. Correlation is the highest of the three ($r = 0.997$), yet agreement is the worst ($RMSE = 2.66$ mM, $\rho_C = 0.77$). Pearson $r$ measures how well the points fit any straight line, not agreement with the identity line. A high correlation therefore does not show that an estimator is accurate.}
```
**Replace with:**
```latex
    \caption{High association can coexist with poor agreement. Simulated predictions are plotted against ground-truth concentrations ($n = 140$) for three estimators that share the same random error. The dashed line is the identity ($y = x$), and the solid line is the fitted regression. (\subref{fig:correlation - accurate}) Accurate: the points lie on the identity line ($r = 0.995$, $RMSE = 0.30$~mM, $\rho_C = 0.995$). (\subref{fig:correlation - constant bias}) Constant bias: every prediction is shifted by approximately $+2$~mM. Pearson's $r$ is unchanged ($r = 0.995$), but $RMSE$ increases to 2.02~mM and $\rho_C$ decreases to 0.81. (\subref{fig:correlation - proportional bias}) Proportional bias: the predictions scale as approximately 1.34 times the ground truth, so the error increases with concentration. The correlation is the highest of the three ($r = 0.997$), yet the agreement is the poorest ($RMSE = 2.66$~mM, $\rho_C = 0.77$). Pearson's $r$ measures how closely the points follow any straight line rather than the identity line. A high correlation therefore does not establish accuracy.}
```
Numbers checked against `toy_outputs/analysis/figure01_metrics.csv`.

### 3.5 [x] Toy 8: correct marginals, wrong joint structure (`fig:marginals ignore covariance`)

#### 3.5.1 [x] Cite the figure where the multivariate analyses are motivated
**Where:** "Extension to Multivariate Analyses", first paragraph (~l. 2349). Replaces the whole paragraph so the existing Simpson's-paradox sentence stays directly before "The transformations below address this directly".
**Find:**
```latex
The metrics defined above are most informative on a per-metabolite basis. Nevertheless, extending these analyses to the joint metabolite set provides complementary, model-level information that makes it easier to compare multiple methods. Na\"{\i}ve pooling of the data across metabolites could introduce Simpson's paradox \cite{Blyth1972, Simpson1951}, in which an association present within each subgroup is obscured or reversed upon aggregation, when inter-metabolite variance dominates the pooled statistic. The transformations below address this directly, each encoding distinct information about model behavior across the joint set.
```
**Replace with:**
```latex
The metrics defined above are most informative on a per-metabolite basis. Nevertheless, extending these analyses to the joint metabolite set provides complementary, model-level information that makes it easier to compare multiple methods. Distributional comparisons performed separately for each metabolite, such as the two-sample tests of Section~\ref{sec:Eval:subsec:DistSim}, evaluate only the marginal distributions and are therefore insensitive to errors in the dependence between metabolites. Figure~\ref{fig:marginals ignore covariance} illustrates a case in which the predicted marginal distributions of two metabolites are identical to the ground truth, but the correlation between them is lost entirely. Applications that rely on relationships between metabolites, such as metabolite ratios or multivariate classification, therefore require analyses of the joint metabolite set. However, na\"{\i}ve pooling of the data across metabolites could introduce Simpson's paradox~\cite{Blyth1972, Simpson1951}, in which an association present within each subgroup is obscured or reversed upon aggregation, when inter-metabolite variance dominates the pooled statistic. The transformations below address this directly, each encoding distinct information about model behavior across the joint set.
```
Leave the trailing `%The first governs error analysis; the latter two govern pooled correlation.` comment after the paragraph unchanged. The order of the argument is: per-metabolite marginal checks miss dependence errors (the figure), so joint analyses are needed; naïve pooling risks Simpson's paradox; the transformations below avoid it. Your Simpson's-paradox sentence is kept verbatim apart from "However," at the start and a non-breaking space before `\cite`.

The wording says "distributional comparisons" on purpose. In this example the B values are reassigned between samples, so per-metabolite *agreement* metrics for B ($r$, $\rho_C$) would detect the error. Only checks of each marginal distribution miss it. The old caption's "checking each metabolite separately would miss the error entirely" overstated this, and 3.5.2 corrects it.

#### 3.5.2 [x] Clean up the caption and match the panel letters
**Where:** `\label{fig:marginals ignore covariance}` (~l. 2672). The subfigures are lettered (a)–(d), but the caption refers to "Top" and "Bottom".
**Find:**
```latex
    \caption{Caption:: Correct marginal distributions can hide an incorrect multivariate structure. Concentrations of two correlated metabolites, A and B, were simulated (n = 600). The predictions keep the exact values of each metabolite, but the B values are randomly reshuffled relative to the A values. Top: the predicted distributions of A and B each match the truth exactly. Bottom left: the ground truth shows a strong positive dependence between A and B (correlation 0.69), summarized by the tilted covariance ellipse. Bottom right: in the predictions the dependence is gone (correlation 0.01) and the ellipse is nearly circular. Checking each metabolite separately would miss the error entirely. Applications that depend on relationships between metabolites need multivariate checks, such as comparing covariance or correlation matrices or using a joint-distribution distance. Ellipses show the 95\% bivariate-normal coverage region implied by the sample covariance}% \hl{(${\Chi^2}_2$ χ²₂ quantile).}}
```
**Replace with:**
```latex
    \caption{Correct marginal distributions can conceal an incorrect multivariate structure. Concentrations of two correlated metabolites, A and B, were simulated ($n = 600$). The predictions retain the exact values of each metabolite, but the values of B are randomly reassigned relative to those of A. (a, b) The predicted marginal distributions of A and B match the ground truth exactly. (c) The ground truth exhibits a strong positive dependence between A and B ($r = 0.69$), summarized by the tilted covariance ellipse. (d) In the predictions, this dependence is absent ($r = 0.01$), and the ellipse is nearly circular. Comparing the distribution of each metabolite separately would not detect this error. Ellipses show the 95\% bivariate-normal coverage region implied by the sample covariance.}
```
Numbers checked against `toy_outputs/analysis/figure08_metrics.csv`.

### 3.6 [ ] Toy 6: matching marginals, wrong pairing (panel (b) of `fig:recalibration`)

#### 3.6.1 [x] Cite both panels in the point-estimate recalibration paragraph
**Where:** "Model Recalibration", paragraph "Point-Estimate Recalibration" (~l. 2926)
**Find:**
```latex
While such methods enforce a statistical property on the aggregate distribution, they do so without regard for the correspondence between individual predicted values and their ground truths. That effectively redistributes predictions without improving their local accuracy.
```
**Replace with:**
```latex
While such methods enforce a statistical property on the aggregate distribution, they do so without regard for the correspondence between individual predicted values and their ground truths. That effectively redistributes predictions without improving their local accuracy. Figure~\ref{fig:recalibration} illustrates this failure mode. Naive recalibration of lactate predictions restores a uniform marginal distribution and a nearly ideal reliability diagram, yet individual estimates remain far from the identity line (Figure~\ref{fig:Rizzo recal}). Figure~\ref{fig:recal neq correct individ preds} shows the limiting case, in which the predictions are a random permutation of the ground-truth values. The two marginal distributions are then identical, and no comparison of marginal distributions can detect a difference, although the correspondence between individual predictions and their ground truths is lost entirely ($r = -0.05$, $RMSE = 3.59$~mM).
```

#### 3.6.2 [x] Replace the placeholder subcaptions
**Where:** inside `\begin{figure*}` with `\label{fig:recalibration}` (~l. 2938–2945)
**Find:**
```latex
        \includegraphics[width=\textwidth,keepaspectratio=True]{images/Rizzo_03.png}
        \caption{Caption}
        \label{fig:Rizzo recal}        
    \end{subfigure}\\
    \begin{subfigure}[b]{\textwidth}
        \centering
        \includegraphics[width=0.95\linewidth,keepaspectratio]{images/06_matching_marginals_do_not_imply_samplewise_accuracy.png}
        \caption{Caption}
        \label{fig:recal neq correct individ preds}
```
**Replace with:**
```latex
        \includegraphics[width=\textwidth,keepaspectratio=True]{images/Rizzo_03.png}
        \caption{Naive recalibration of lactate predictions}
        \label{fig:Rizzo recal}        
    \end{subfigure}\\
    \begin{subfigure}[b]{\textwidth}
        \centering
        \includegraphics[width=0.95\linewidth,keepaspectratio]{images/06_matching_marginals_do_not_imply_samplewise_accuracy.png}
        \caption{Identical marginal distributions with incorrect sample-wise pairing}
        \label{fig:recal neq correct individ preds}
```

#### 3.6.3 [x] Replace the main caption so that it covers both panels
**Where:** `\label{fig:recalibration}` (~l. 2947)
**Find:**
```latex
    \caption{shows an example of pitfalls for naive recalibration for lactate. On the left, the original model results are reported where lactate’s predictions are gaussianly skewed to the mean value (y-axis) in correspondence to a uniformly distributed testing set (x-axis). The analysis of its calibration confirms the findings, reporting low concentrations that tend to be overestimated (system is overconfident for confidence < 0.4) and high concentrations that tend to be underestimated (system underconfident for confidence > 0.6). On the right, naively recalibrating leads to a perfect reliability diagram with the predictions that statistically display as uniformly distributed, in agreement with the statics of the ground truth. Unfortunately though,  estimates of individual values are far off from the 1:1 relationship between estimate vs. ground truth and are instead distributed across the labeled concentration range to yield a correct uniform distribution of predicted values. Figure \subref{fig:Rizzo recal} is reproduced from citation \cite{Rizzo2023}.}
```
**Replace with:**
```latex
    \caption{Matching marginal distributions do not imply accurate individual predictions. (\subref{fig:Rizzo recal}) Naive recalibration of lactate predictions from a neural network. Before recalibration (left), the predictions regress toward the mean of a uniformly distributed test set, and the reliability diagram indicates miscalibration. After naive recalibration (right), the predicted values are uniformly distributed, in agreement with the ground truth, and the reliability diagram is nearly ideal. However, individual estimates deviate substantially from the identity line because the predictions have been redistributed across the concentration range rather than corrected. Reproduced from Rizzo et al.~\cite{Rizzo2023}. (\subref{fig:recal neq correct individ preds}) Limiting case of the same failure mode ($n = 140$). The predictions are a random permutation of the ground-truth values, so the two histograms (left) are identical, yet the predictions bear no relationship to the ground truth (right, $r = -0.05$, $\rho_C = -0.05$, $RMSE = 3.59$~mM). Agreement with the ground-truth distribution must therefore be evaluated together with sample-wise agreement.}
```
Two things to check before applying. (1) **Which Rizzo paper is it?** The recalibration text cites `Rizzo2022` (MICCAI) for naive corrections, but the old caption cites `Rizzo2023` (MRM). Use whichever paper `Rizzo_03.png` comes from. (2) **Direction of the miscalibration.** The old caption called the model *overconfident* below 0.4 and *underconfident* above 0.6. The calibration paragraph (~l. 2913) says the reverse for Asp and Lac. The new caption leaves the direction out. If you want it back, take it from the source paper. Toy numbers checked against `toy_outputs/analysis/figure06_metrics.csv`.

### 3.7 [x] Toy 5: method comparison (`fig:method comparison`)
Apply after 3.1 (new image and caption). The text below matches the 3.1.2 caption.

#### 3.7.1 [x] Cite the figure in the opening paragraph of "Method Comparison Studies"
**Where:** first paragraph of "Method Comparison Studies" (~l. 4275)
**Find:**
```latex
Method comparisons characterize the \textit{structure} of disagreement on a per-metabolite basis, decomposing it into systematic bias, proportional bias, and residual variability as a function of concentration.
```
**Replace with:**
```latex
Method comparisons characterize the \textit{structure} of disagreement on a per-metabolite basis, decomposing it into systematic bias, proportional bias, and residual variability as a function of concentration. These components address distinct questions, and evidence for one does not imply evidence for another. Figure~\ref{fig:method comparison} illustrates this with a single paired dataset in which the two methods are strongly associated, yet both constant and proportional bias are present and the limits of agreement exceed the prespecified acceptable limits.
```

#### 3.7.2 [x] Cite panel B in "Confidence Intervals and Clinical Acceptability" (optional)
**Where:** "Confidence Intervals and Clinical Acceptability", third paragraph (~l. 4355)
**Find:**
```latex
Results are reported as the estimated limits of agreement with their confidence bands alongside the pre-specified acceptable limits, enabling a direct assessment of whether the \DL model meets the required standard.
```
**Replace with:**
```latex
Results are reported as the estimated limits of agreement with their confidence bands alongside the pre-specified acceptable limits, enabling a direct assessment of whether the \DL model meets the required standard (Figure~\ref{fig:method comparison}B).
```

#### 3.7.3 [x] Cite panel C at the end of "Theil--Sen Regression" (optional)
**Where:** last sentence of "Theil--Sen Regression" (~l. 4847)
**Find:**
```latex
The reference values $\beta_0=0$ and $\beta_1=1$, the accompanying Passing--Bablok CUSUM assessment of linearity, and the $95\%$ reporting level follow the convention specified in Section~\ref{sec:Reg:subsec:comparison:subsubsec:passing-bablok}.
```
**Replace with:**
```latex
The reference values $\beta_0=0$ and $\beta_1=1$, the accompanying Passing--Bablok CUSUM assessment of linearity, and the $95\%$ reporting level follow the convention specified in Section~\ref{sec:Reg:subsec:comparison:subsubsec:passing-bablok}. Figure~\ref{fig:method comparison}C shows an \textit{in silico} example in which the confidence intervals for both the slope and the intercept exclude their reference values, indicating proportional and constant bias, while the CUSUM test does not indicate a departure from linearity.
```

#### 3.7.4 [x] Cite panel D in "Equivalence Testing" (optional)
**Where:** "Equivalence Testing", end of the first paragraph (~l. 4660)
**Find:**
```latex
The three tests, together with their structural and functional null hypotheses and their corresponding regression formulations, are summarized in Table~\ref{tab:Silveira_table}.
```
**Replace with:**
```latex
The three tests, together with their structural and functional null hypotheses and their corresponding regression formulations, are summarized in Table~\ref{tab:Silveira_table}. Figure~\ref{fig:method comparison}D illustrates the protocol for a candidate method that is strongly associated with the reference but does not satisfy any of the three conditions.
```

#### 3.8 [x] Toy 2: clean up the effective-sample-size caption (`fig:neff`)
**Where:** `\label{fig:neff}` (~l. 963). The figure is already cited ("Effective Sample Size Calculations"). The draft has two caption versions run together.
**Find:**
```latex
    \caption{Caption :: Visualization of independent versus correlated sampling strategies and their effect on the effective sample size. \subref{fig:independent samples} shows the distribution of 100 i.i.d. samples. \subref{fig:correlated samples} shows the distribution of  samples from 10 subjects with 10 repeats each. The correlations in the repeated measurements drops the effective sample size from 100 to 10.5.
    \newline
    The same nominal sample size can contain very different amounts of independent information. Both designs give 100 observations. Left: 100 independent subjects, each measured once, give 100 independent units and an effective sample size of 100. Right: 10 subjects each measured 10 times. Repeat measurements of the same subject are much more alike than measurements of different subjects (ICC = 0.94), giving a design effect of 9.5 and an effective sample size of about 10.5. Treating the clustered observations as independent overstates the information in the data. Standard errors come out too small, confidence intervals too narrow and p-values too optimistic. Validation studies should report the number of independent units (subjects or phantoms), not the number of spectra, and should analyze the data in a way that accounts for clustering.}
```
**Replace with:**
```latex
    \caption{The same nominal sample size can contain substantially different amounts of independent information. Both designs contain 100 observations. (\subref{fig:independent samples}) One hundred independent subjects, each measured once, provide 100 independent units and an effective sample size of 100. (\subref{fig:correlated samples}) Ten subjects, each measured 10 times. Repeated measurements of the same subject are much more similar than measurements of different subjects ($\rho = 0.94$), which yields a design effect of 9.5 and an effective sample size of approximately 10.5. Treating the clustered observations as independent overstates the information in the data and produces standard errors that are too small, confidence intervals that are too narrow, and $p$-values that are too optimistic. Validation studies should therefore report the number of independent units, such as subjects or phantoms, in addition to the number of spectra, and should account for clustering in the analysis.}
```
Numbers checked against `toy_outputs/analysis/figure02_metrics.csv`. $\rho$ is the ICC symbol from `eqn:icc`.

### 3.9 [ ] Toy 3 (new): information-standardized characterization (`fig:info standardized`)
Waiting on the simulation data. The brief is `HANDOVER_validation_figures.md`
in the MRS-Sim repository. The figure needs four panels:
(a) $\hat{\sigma}_{\DL,m,j}$ and $\sigma_{\CRLB,m,j}$ against spectral mSNR,
(b) $R_{m,j}$ against spectral and power mSNR, (c) standardized bias, and
(d) a heatmap of the median $|e|/\sigma_{\CRLB}$ over SNR × linewidth.
Panels (a)–(c) need the repeated-noise configurations. Panel (d) can be built
from single spectra. The text and caption describe only what each display
makes visible, not results. The results sentence goes where the
`%` comments mark it once the figure exists.

If the estimator is Osprey rather than a DL model, three changes are needed:
- Replace `\DL` in the subscripts with a neutral symbol (e.g.
  $\hat{\sigma}_{m,j}$).
- Add this sentence to the caption: "The framework is illustrated with a
  conventional model-fitting estimator (Osprey~\cite{Oeltzschner2020}),
  and the same analysis applies unchanged to a \DL estimator."
- Add the `Oeltzschner2020` entry from section 4.

#### 3.9.1 [ ] Insert the figure environment
**Where:** "Visualization" (information-standardized analysis), after the first paragraph (~l. 3500)
**Find:**
```latex
This approach preserves parameter-dependent changes in bias, precision, and information-standardized performance while maintaining interpretable graphical representations.
```
**Replace with:**
```latex
This approach preserves parameter-dependent changes in bias, precision, and information-standardized performance while maintaining interpretable graphical representations.

\begin{figure*}
    \centering
    \includegraphics[width=0.95\linewidth,keepaspectratio]{images/03_information_standardized_characterization.png}
    \caption{Information-standardized characterization of \textbf{[metabolite]} over the uniformly sampled synthetic characterization domain. (a) Empirical standard deviation of the estimates, $\hat{\sigma}_{\DL,m,j}$, and the oracle precision reference, $\sigma_{\CRLB,m,j}$, as functions of the metabolite spectral \SNR. Lines show the median and shaded regions the interquartile range across parameter configurations. (b) Variability ratio $R_{m,j}$ as a function of the spectral and power-based \SNR. Values close to one indicate that the empirical variability follows the information available in the spectrum, whereas values well above one indicate excess variability introduced by the estimator. (c) Signed bias standardized by the oracle reference, $\widehat{\textnormal{Bias}}_{m,j}/\sigma_{\CRLB,m,j}$. (d) Median absolute error standardized by the oracle reference as a function of \SNR and linewidth, with the remaining simulation parameters marginalized over their sampled ranges.}
    % [Add one sentence describing the observed behavior once the data exist, e.g., the SNR range in which R departs from one.]
    \label{fig:info standardized}
\end{figure*}
```

#### 3.9.2 [ ] Cite panels (a)–(c) after the marginal-response paragraph
**Where:** "Visualization", third paragraph (~l. 3504)
**Find:**
```latex
Displaying the conditional spread is particularly important because a stable marginal mean may otherwise conceal localized regions of poor performance caused by interactions with other simulation parameters.
```
**Replace with:**
```latex
Displaying the conditional spread is particularly important because a stable marginal mean may otherwise conceal localized regions of poor performance caused by interactions with other simulation parameters. Figure~\ref{fig:info standardized}(a)--(c) illustrates these marginal response curves for a single metabolite as functions of the metabolite spectral \SNR. Displaying $\hat{\sigma}_{\DL,m,j}$ together with $\sigma_{\CRLB,m,j}$ allows a parallel increase in both quantities, which reflects a reduction in the available information, to be distinguished from a disproportionate increase in the empirical variability, which appears as an increase in $R_{m,j}$.
% [Optional, once the data exist: one sentence on where the observed transition occurs.]
```

#### 3.9.3 [ ] Cite panel (d) in the response-surface paragraph
**Where:** "Visualization", paragraph on two-dimensional response surfaces (~l. 3510)
**Find:**
```latex
Particularly informative combinations are expected to include \SNR with metabolite concentration, linewidth, frequency offset, and other factors that plausibly modify spectral identifiability. Both spectral \SNR and power-based \SNR should initially be considered in these analyses.
```
**Replace with:**
```latex
Particularly informative combinations are expected to include \SNR with metabolite concentration, linewidth, frequency offset, and other factors that plausibly modify spectral identifiability. Both spectral \SNR and power-based \SNR should initially be considered in these analyses. Figure~\ref{fig:info standardized}(d) shows such a response surface for \SNR and linewidth, a combination for which a joint effect is expected because line broadening increases the spectral overlap between neighboring resonances.
```

### 3.10 [ ] Toy 4 (new): operating envelopes (`fig:operating envelope`)
Waiting on the simulation data. Two panels:
- (a) $\hat{p}_{m,b,s}$ and $L_{m,b,s}$ per predicted-concentration bin for
  four tolerances, with $\gamma$ and the envelopes shaded.
- (b) for one tolerance: $L_{m,b,s,g}$ per information stratum, the robust
  minimum, and the concentration-stratified bound for comparison.

The added sentences state only properties that hold by construction:
- Tighter tolerances give nested, narrower envelopes. This holds because
  success at a smaller $\tau$ implies success at a larger $\tau$.
- The robust bound is generally lower, because it uses the least favorable
  stratum, fewer samples and $\alpha/G$.

#### 3.10.1 [ ] Insert the figure environment
**Where:** start of "Robust Operating-Envelope Bounds Across Information Conditions" (~l. 3602)
**Find:**
```latex
\label{sec:Reg:subsec:pred_intervals:subsubsec:robust op env}
```
**Replace with:**
```latex
\label{sec:Reg:subsec:pred_intervals:subsubsec:robust op env}
\begin{figure*}
    \centering
    \includegraphics[width=0.95\linewidth,keepaspectratio]{images/04_operating_envelopes.png}
    \caption{Concentration-stratified and robust operating envelopes for \textbf{[metabolite]} on an independent synthetic evaluation set. (a) Empirical error-attainment probabilities $\hat{p}_{m,b,s}$ (markers) and one-sided 95\,\% Clopper--Pearson lower confidence bounds $L_{m,b,s}$ (bars) in each predicted-concentration stratum for absolute percent error tolerances of 5, 10, 15, and 20\,\%. The horizontal line marks the required reliability $\gamma = \textbf{[value]}$, and the shaded regions indicate the resulting operating envelopes $\mathcal{O}_{m,s,\gamma}$. (b) Stratum-specific lower bounds $L_{m,b,s,g}$ for the \textbf{[10]}\,\% tolerance in each of the $G = \textbf{[value]}$ oracle information strata (thin lines), the robust bound $L^{\mathrm{rob}}_{m,b,s}$ with $\alpha_g = \alpha/G$ (thick line), and the concentration-stratified bound from (a) (dashed line). Strata with too few evaluation samples are reported as insufficient evidence (hatched). The concentration and information strata were fixed before the evaluation set was analyzed.}
    % [Add one sentence describing the observed difference between the two envelopes once the data exist.]
    \label{fig:operating envelope}
\end{figure*}
```

#### 3.10.2 [ ] Cite panel (a) after the concentration-stratified envelope
**Where:** "Predicted-Concentration-Stratified Error Attainment", after the definition of $\mathcal O_{m,s,\gamma}$ (~l. 3591)
**Find:**
```latex
A clinician can therefore use the model output itself to identify the corresponding concentration stratum and interpret both the observed error-attainment probability and its conservative lower confidence bound.
```
**Replace with:**
```latex
A clinician can therefore use the model output itself to identify the corresponding concentration stratum and interpret both the observed error-attainment probability and its conservative lower confidence bound. Figure~\ref{fig:operating envelope}(a) shows such a reliability profile. Because every prediction that satisfies a tighter tolerance also satisfies a looser one, the envelopes are nested and become narrower as the tolerance decreases. For each tolerance, the envelope is determined by the strata in which the lower confidence bound, rather than the point estimate, reaches $\gamma$.
```

#### 3.10.3 [ ] Cite panel (b) after the robust envelope
**Where:** "Robust Operating-Envelope Bounds Across Information Conditions", after the definition of $\mathcal{O}^{\mathrm{rob}}_{m,s,\gamma}$ (~l. 3680)
**Find:**
```latex
Predicted concentrations within this envelope satisfy the required lower reliability bound across all characterized oracle information strata rather than only on average over the synthetic characterization distribution.
```
**Replace with:**
```latex
Predicted concentrations within this envelope satisfy the required lower reliability bound across all characterized oracle information strata rather than only on average over the synthetic characterization distribution. Figure~\ref{fig:operating envelope}(b) contrasts the two bounds for a single tolerance. The robust envelope is generally narrower than the concentration-stratified envelope because it is determined by the least favorable information stratum, which contains fewer samples and is evaluated at the adjusted level $\alpha/G$. Concentration strata that satisfy the concentration-stratified criterion but not the robust criterion are those in which acceptable average reliability depends on the relative frequency of the more favorable information conditions.
```

### 3.11 [x] Move the Rizzo SNR figure to the subsection that cites it (`fig:SNR dependence`)
This figure is cited in "Dependence of Prediction Quality on SNR" (~l. 3116),
but its environment sits at the end of the operating-envelope subsection. It
would therefore be numbered after, and float near, the two new figures. Moving
it also fixes the stray period after the closing brace of the caption.

#### 3.11.1 [x] Remove the environment from its current position
**Where:** end of "Robust Operating-Envelope Bounds Across Information Conditions", before `\subsection{Evaluation of Additional Fitting Parameters}` (~l. 3817)
**Find:**
```latex
\begin{figure*}
    \centering
    \includegraphics[width=\textwidth,keepaspectratio=True]{images/Rizzo_04.png}
    \caption{Metabolite quantification errors $\Delta$ and the RMSE $\sigma$ as a function of the inverse spectral SNR. Lower SNR values yield wider error dispersions. Adapted from Rizzo et al.~\cite{Rizzo2023}}.
    \label{fig:SNR dependence}
\end{figure*}
```
**Replace with:**
```latex
(delete)
```

#### 3.11.2 [x] Insert it at the start of the SNR subsection
**Where:** "Dependence of Prediction Quality on SNR" (~l. 3111)
**Find:**
```latex
\label{sec:Analy&Visual:subsec:SNR dependence}
```
**Replace with:**
```latex
\label{sec:Analy&Visual:subsec:SNR dependence}
\begin{figure*}
    \centering
    \includegraphics[width=\textwidth,keepaspectratio=True]{images/Rizzo_04.png}
    \caption{Metabolite quantification errors $\Delta$ and the RMSE $\sigma$ as a function of the inverse spectral SNR. Lower SNR values yield wider error dispersions. Adapted from Rizzo et al.~\cite{Rizzo2023}.}
    \label{fig:SNR dependence}
\end{figure*}
```

---

## 4. New bibliography entries
All *(verify)*.
```bibtex
@article{Phipson2010,
  author  = {Phipson, Belinda and Smyth, Gordon K.},
  title   = {Permutation {P}-values Should Never Be Zero: Calculating Exact {P}-values When Permutations Are Randomly Drawn},
  journal = {Statistical Applications in Genetics and Molecular Biology},
  volume  = {9}, number = {1}, pages = {Article 39}, year = {2010},
  doi     = {10.2202/1544-6115.1585}
}
@book{Hajek1999,
  author    = {H{\'a}jek, Jaroslav and {\v{S}}id{\'a}k, Zbyn{\v{e}}k and Sen, Pranab K.},
  title     = {Theory of Rank Tests}, edition = {2nd},
  publisher = {Academic Press}, address = {San Diego}, year = {1999}
}
@article{Bland1999,
  author  = {Bland, J. Martin and Altman, Douglas G.},
  title   = {Measuring agreement in method comparison studies},
  journal = {Statistical Methods in Medical Research},
  volume  = {8}, number = {2}, pages = {135--160}, year = {1999},
  doi     = {10.1177/096228029900800204}
}
@article{Linnet1993,
  author  = {Linnet, Kristian},
  title   = {Evaluation of regression procedures for methods comparison studies},
  journal = {Clinical Chemistry},
  volume  = {39}, number = {3}, pages = {424--432}, year = {1993}
}
@article{York2004,
  author  = {York, Derek and Evensen, Norman M. and Mart{\'i}nez, Margarita L{\'o}pez and De Basabe Delgado, Jon{\'a}s},
  title   = {Unified equations for the slope, intercept, and standard errors of the best straight line},
  journal = {American Journal of Physics},
  volume  = {72}, number = {3}, pages = {367--375}, year = {2004},
  doi     = {10.1119/1.1632486}
}
@article{Viechtbauer2005,
  author  = {Viechtbauer, Wolfgang},
  title   = {Bias and Efficiency of Meta-Analytic Variance Estimators in the Random-Effects Model},
  journal = {Journal of Educational and Behavioral Statistics},
  volume  = {30}, number = {3}, pages = {261--293}, year = {2005},
  doi     = {10.3102/10769986030003261}
}
@article{BellMcCaffrey2002,
  author  = {Bell, Robert M. and McCaffrey, Daniel F.},
  title   = {Bias reduction in standard errors for linear regression with multi-stage samples},
  journal = {Survey Methodology},
  volume  = {28}, number = {2}, pages = {169--181}, year = {2002}
}
@article{Imbens2016,
  author  = {Imbens, Guido W. and Koles{\'a}r, Michal},
  title   = {Robust Standard Errors in Small Samples: Some Practical Advice},
  journal = {The Review of Economics and Statistics},
  volume  = {98}, number = {4}, pages = {701--712}, year = {2016},
  doi     = {10.1162/REST_a_00552}
}
@article{Cameron2015,
  author  = {Cameron, A. Colin and Miller, Douglas L.},
  title   = {A Practitioner's Guide to Cluster-Robust Inference},
  journal = {Journal of Human Resources},
  volume  = {50}, number = {2}, pages = {317--372}, year = {2015},
  doi     = {10.3368/jhr.50.2.317}
}
@article{Rousseeuw1993,
  author  = {Rousseeuw, Peter J. and Croux, Christophe},
  title   = {Alternatives to the Median Absolute Deviation},
  journal = {Journal of the American Statistical Association},
  volume  = {88}, number = {424}, pages = {1273--1283}, year = {1993},
  doi     = {10.1080/01621459.1993.10476408}
}
@article{Sen1968,
  author  = {Sen, Pranab Kumar},
  title   = {Estimates of the Regression Coefficient Based on {K}endall's Tau},
  journal = {Journal of the American Statistical Association},
  volume  = {63}, number = {324}, pages = {1379--1389}, year = {1968},
  doi     = {10.1080/01621459.1968.10480934}
}
@article{Theil1950,
  author  = {Theil, Henri},
  title   = {A rank-invariant method of linear and polynomial regression analysis, {I}, {II}, {III}},
  journal = {Proceedings of the Royal Netherlands Academy of Sciences, Series A},
  volume  = {53}, pages = {386--392, 521--525, 1397--1412}, year = {1950}
}
@article{Lilliefors1967,
  author  = {Lilliefors, Hubert W.},
  title   = {On the {K}olmogorov-{S}mirnov Test for Normality with Mean and Variance Unknown},
  journal = {Journal of the American Statistical Association},
  volume  = {62}, number = {318}, pages = {399--402}, year = {1967},
  doi     = {10.1080/01621459.1967.10482916}
}
@article{Stephens1974,
  author  = {Stephens, Michael A.},
  title   = {{EDF} Statistics for Goodness of Fit and Some Comparisons},
  journal = {Journal of the American Statistical Association},
  volume  = {69}, number = {347}, pages = {730--737}, year = {1974},
  doi     = {10.1080/01621459.1974.10480196}
}
@article{DAgostino1973,
  author  = {D'Agostino, Ralph and Pearson, E. S.},
  title   = {Tests for Departure from Normality. {E}mpirical Results for the Distributions of $b_2$ and $\sqrt{b_1}$},
  journal = {Biometrika},
  volume  = {60}, number = {3}, pages = {613--622}, year = {1973},
  doi     = {10.1093/biomet/60.3.613}
}
@article{DAgostino1990,
  author  = {D'Agostino, Ralph B. and Belanger, Albert and D'Agostino, Ralph B., Jr.},
  title   = {A Suggestion for Using Powerful and Informative Tests of Normality},
  journal = {The American Statistician},
  volume  = {44}, number = {4}, pages = {316--321}, year = {1990},
  doi     = {10.1080/00031305.1990.10475751}
}
@article{Razali2011,
  author  = {Razali, Nornadiah Mohd and Wah, Yap Bee},
  title   = {Power comparisons of {S}hapiro-{W}ilk, {K}olmogorov-{S}mirnov, {L}illiefors and {A}nderson-{D}arling tests},
  journal = {Journal of Statistical Modeling and Analytics},
  volume  = {2}, number = {1}, pages = {21--33}, year = {2011}
}
@article{Morris2019,
  author  = {Morris, Tim P. and White, Ian R. and Crowther, Michael J.},
  title   = {Using Simulation Studies to Evaluate Statistical Methods},
  journal = {Statistics in Medicine},
  volume  = {38}, number = {11}, pages = {2074--2102}, year = {2019},
  doi     = {10.1002/sim.8086}
}
@article{Durbin1973,
  author  = {Durbin, James},
  title   = {Weak Convergence of the Sample Distribution Function When Parameters Are Estimated},
  journal = {The Annals of Statistics},
  volume  = {1}, number = {2}, pages = {279--290}, year = {1973},
  doi     = {10.1214/aos/1176342365}
}
@article{Stute1998,
  author  = {Stute, Winfried and Gonz{\'a}lez Manteiga, Wenceslao and Presedo Quindimil, Manuel},
  title   = {Bootstrap Approximations in Model Checks for Regression},
  journal = {Journal of the American Statistical Association},
  volume  = {93}, number = {441}, pages = {141--149}, year = {1998},
  doi     = {10.1080/01621459.1998.10474096}
}
@article{Efron1987,
  author  = {Efron, Bradley},
  title   = {Better Bootstrap Confidence Intervals},
  journal = {Journal of the American Statistical Association},
  volume  = {82}, number = {397}, pages = {171--185}, year = {1987},
  doi     = {10.1080/01621459.1987.10478410}
}
@inproceedings{Theil1950b,
  author    = {Theil, Henri},
  title     = {A Rank-Invariant Method of Linear and Polynomial Regression Analysis. {II}},
  booktitle = {Proceedings of the Royal Netherlands Academy of Sciences},
  volume    = {53}, pages = {521--525}, year = {1950}
}
@inproceedings{Theil1950c,
  author    = {Theil, Henri},
  title     = {A Rank-Invariant Method of Linear and Polynomial Regression Analysis. {III}},
  booktitle = {Proceedings of the Royal Netherlands Academy of Sciences},
  volume    = {53}, pages = {1397--1412}, year = {1950}
}
@article{Harvey1976,
  author  = {Harvey, Andrew C.},
  title   = {Estimating Regression Models with Multiplicative Heteroscedasticity},
  journal = {Econometrica},
  volume  = {44}, number = {3}, pages = {461--465}, year = {1976},
  doi     = {10.2307/1913974}
}
@article{Vuong1989,
  author  = {Vuong, Quang H.},
  title   = {Likelihood Ratio Tests for Model Selection and Non-Nested Hypotheses},
  journal = {Econometrica},
  volume  = {57}, number = {2}, pages = {307--333}, year = {1989},
  doi     = {10.2307/1912557}
}

@article{Oeltzschner2020,
  author  = {Oeltzschner, Georg and Z{\"o}llner, Helge J. and Hui, Steve C. N. and Mikkelsen, Mark and Saleh, Muhammad G. and Tapper, Sofie and Edden, Richard A. E.},
  title   = {Osprey: Open-source processing, reconstruction \& estimation of magnetic resonance spectroscopy data},
  journal = {Journal of Neuroscience Methods},
  volume  = {343}, pages = {108827}, year = {2020},
  doi     = {10.1016/j.jneumeth.2020.108827}
}
```
Cited by: `Oeltzschner2020` → 3.9, only if Osprey is the illustrated estimator.
Cited by: `Durbin1973`, `Stute1998` → 2.4 (draft l. 4261); `Efron1987` → BCa
sentence (draft l. 1075); `Morris2019` → Monte Carlo SE convention in the
simulation supplement (`assets/publication/simulations/supplement_simulations.tex`); `Theil1950b`, `Theil1950c` → 1.12.8 (draft l. 4269); `Harvey1976` → 1.25.1; `Vuong1989` → D5, only if the formal test is mentioned.
`Sen1968`, `Theil1950` and `Rousseeuw1993` above are already in
`mybibliography.bib`; skip them (but fix the `Theil1950` title typos, 1.12.8).
Only if the cluster-bootstrap alternative in D1 is adopted: `Owen2007`.

Also cited in the draft but missing from the local `mybibliography.bib`, and
not from items in this file (probably already in the Overleaf copy; check):
`Clarke2021` (l. 533), `Maudsley2021` (l. 511, 536), `MacKinnon1985`
(l. 4449), `MacKay2003` (l. 4795, 4802).

---

## 5. [ ] Supporting evidence for new numerical claims

Added 2026-11-02. Implementing the library produced numerical values the
manuscript did not have before (e.g. 1.4826 and ~81 % in 1.11, the 7.4 %
type-I error behind 2.1). Every number that ends up in the manuscript needs
support appropriate to where it came from. This section is a brief for
drafting that support; it is written so that a fresh session with access to
this repository can do the work.

### 5.1 Policy: three kinds of numbers

**A. Standard mathematical facts — cite or derive inline; no appendix.**
Values that follow from textbook results and that a reader can check
in one line. Give the closed form in the text (as the drafts already do,
e.g. $1/\Phi^{-1}(0.75)$) plus a citation. An appendix proof is warranted
only for a result that is new or not readily found in the literature.

**B. Simulation results — supplementary material, or keep the claim
qualitative.** Rates and ratios that came from Monte Carlo runs of the
library (type-I errors, rejection rates, design-effect discrepancies). A
reviewer cannot check them without the setup. If such a number is quoted
in the manuscript, it needs (i) an entry in a supplementary section and
(ii) a script in the repository that reproduces it exactly. If no
supplement is wanted, phrase the claim qualitatively ("anti-conservative",
"strongly conservative") and cite the literature instead.

**C. Toy-example outputs — code and data availability statement.**
Values computed by the example scripts on the toy data (Figure 5 caption).
They are reproducible from `assets/publication/examples/` and the CSVs in
`toy_outputs/analysis/`. Cite an archived, tagged release (e.g. Zenodo DOI).

### 5.2 Inventory

"In draft text?" = whether the number appears in the LaTeX drafted in this
file (and therefore in the manuscript once that item is applied), as
opposed to only in the explanatory notes here. Check the current
manuscript before acting: the author may have added numbers from the notes.

| # | Claim | Kind | Tracking item | In draft text? | Source in repo |
|---|---|---|---|---|---|
| a | MAD consistency constant $1/\Phi^{-1}(0.75) \approx 1.4826$; median absolute deviation of a normal $= 0.6745\,\sigma$ | A | 1.11, 2.2 | yes | `method_comparison.bland_altman(scale="robust_sd")` |
| b | Unscaled-MAD limits cover ~81 %: $2\Phi(1.96 \times 0.6745) - 1 \approx 0.814$ | A | 1.11 | yes | — (closed form) |
| c | $E\lvert Z\rvert = \sqrt{2/\pi}$, hence the $\sqrt{\pi/2}$ factor for absolute-residual scale models | A | 2.2 | yes | `bland_altman(conditional=True)` |
| d | ECWAS null correlations: Wilcoxon–AntiSavage $\approx -0.87 \to -\sqrt{3}/2$; Ansari-Bradley–AntiSavage $\approx -0.34$; Wilcoxon–Ansari-Bradley $= 0$ | A (exact for finite $n$ from the score functions) | 2.1 | yes | `src/mrsvalidate/analysis/distribution.py` (module docstring, ~l. 42) |
| e | ECWAS type-I error at nominal 5 %: $\chi^2_3$ 7.2 / 7.3 / 8.0 %, permutation 5.0 / 5.0 / 5.4 % at n = 30 / 100 / 500 per group. The earlier 7.4 % / 4.6 % did not reproduce. | B | 2.1, 1.22 | optional (1.22) | `assets/publication/simulations/sim_ecwas_type1.py` → `outputs/ecwas_type1.csv` (R = 10 000, P = 20 000, seed 7); Appendix `supp:sim:ecwas_type1` |
| f | Passing–Bablok CUSUM: classical 0.0–0.3 %, bootstrap 3.2–4.3 % at nominal 5 %; power at n = 200: c = 0.02 10.6 % vs 53.8 % | B | 2.4, D2 | no (draft qualitative: "strongly conservative") | `sim_pb_cusum_calibration.py` → `outputs/pb_cusum_calibration.csv` (R = 5000, B = 199, seed 20261010); Appendix `supp:sim:pb_cusum_calibration` |
| g | CUSUM bootstrap and $\lambda$: correct $\lambda$ 3.6–5.2 %; no $\lambda$ up to 16.1 % *in silico* at n = 1000; Theil–Sen 3.7–4.3 %; misspecification towards $\lambda = 1$ liberal, away conservative. Also Theil–Sen vs PB bias and CI coverage (1.23) | B | 2.4, D2, 1.21, 1.23 | misspecification rule yes (1.21); rest qualitative | `sim_cusum_lambda.py --part lambda` → `outputs/cusum_lambda.csv` (R = 2000, seed 20261104); `--part theil_sen` → `outputs/theil_sen_validation.csv` (R = 5000, seed 20261104); Appendix `supp:sim:cusum_lambda` |
| h | Cluster-robust, 6 obs./cluster: CR0 + normal 11.7 / 17.1 % (intercept / slope) at G = 10; CR1 + $t_{G-1}$ 6.2 / 10.4 % at G = 10, 5.3 / 6.6 % at G = 50; CR2 + Bell–McCaffrey 4.6–5.4 % at G = 10, 20, 50 | B | 2.7, 1.24, D4 | optional (1.24) | `sim_cluster_robust.py` → `outputs/cluster_robust.csv` (R = 10 000, seed 123); Appendix `supp:sim:cluster_robust` |
| i | Old `eqn:deff_cc` gave deff 5.4 against a true ≈ 50 (≈ ten-fold overstatement of $N_\mathrm{eff}$) | B | 1.10 | **no** | `tests/unit/test_clustering.py::test_cross_classified_design_effect_equals_pooled_mean_variance_ratio_unbalanced` checks the corrected formula against the empirical variance ratio; the specific 5.4 vs 50 run is **not** stored |
| j | Panel-conditional inference rejects a true *population* null in 33 % of cases | B | D1 | **no** | `tests/unit/test_mixed_effects.py::test_mixed_test3_panel_mode_rejects_more_under_population_null` and neighbouring `..._panel_mode_size_...` / `..._population_mode_size_...` tests; the 33 % run itself is **not** stored |
| k | Translation correction leaves the Test 2 slope, SE and $p$ unchanged; intercept shifts by $-c(1-\hat\beta)$ | A (algebra; verified numerically) | 1.8 | algebra only | — (OLS invariance; can be shown in two lines) |
| l | Figure 5 caption values ($r = 0.988$, $\rho_C = 0.939$, Theil–Sen slope 1.106 [1.075, 1.135], intercept 0.317 [0.113, 0.471] mM, CUSUM $p = 0.93$, BA bias 0.4 → 1.6 mM) | C | 3.1 | yes | `assets/publication/examples/compute_toy_analysis.py`; `toy_outputs/analysis/figure05_*.csv` |

Caveats for B items:
- The rates in the CHANGELOG and in this file came from development runs.
  Only (e) and (h) have their setup recorded in the repository (in the
  tests above). For (f), (g), (i) and (j) the repository has the test
  design but not the exact run that produced the quoted numbers.
  Regenerating them will give slightly different values; **use the
  regenerated values** in the manuscript and update the notes here.
- Unit tests use small replicate counts to stay fast. Publication runs
  need enough replicates that the Monte Carlo standard error is small
  relative to the differences claimed: SE of a rate $p$ over $R$ replicates
  is $\sqrt{p(1-p)/R}$ (≈ 0.22 percentage points for $p = 0.05$,
  $R = 10\,000$). Report it.

### 5.3 What to produce

1. **Decide per B item** whether the number is quoted (→ steps 2–3) or the
   claim is kept qualitative (→ no further work beyond a citation). Ask the
   author; default recommendation: quote (e) and (h), which directly
   justify library defaults the manuscript describes (2.1, 2.7); keep
   (i) and (j) qualitative unless the author wants them.
2. **Reproduction scripts** in a new directory
   `assets/publication/simulations/`, one script per quoted claim, following
   the style of `assets/publication/examples/compute_toy_analysis.py`:
   fixed seed, replicate count as a constant at the top, results written to
   CSV (`simulations/outputs/<claim>.csv`) with the rate, its Monte Carlo SE,
   and the full parameter set. Call the public library API, not private
   helpers, except where the test already does (e.g. CR0 in (h)). Reuse the
   data-generating models from the tests named in the inventory.
3. **Supplementary section** (LaTeX), e.g.
   `\section{Simulation studies supporting the methodological choices}`,
   one `\subsection` per quoted claim, each with: purpose (which manuscript
   statement it supports, by `\ref`); data-generating model with all
   parameters (sample sizes, error distributions, variance ratios, cluster
   structure); estimator(s) and critical values compared; number of
   replicates and seed; result table with Monte Carlo SEs; the script path.
   Keep each to a short paragraph plus a table. The manuscript text then
   cites it ("… 7.4 % at nominal 5 %; Supplementary Section~S\ref{…}").
4. **Inline derivations / citations for A items** (a)–(d), (k): check the
   drafted text in 1.8, 1.11, 2.1, 2.2 gives the closed form; add citations:
   Rousseeuw & Croux 1993 for the MAD constant (now cited in the 1.11 text;
   entry in section 4); Bland & Altman 1999 for the $\sqrt{\pi/2}$ absolute-residual
   scaling (already in section 4); Hájek, Šidák & Sen 1999 for the
   rank-score correlations (already in section 4).
5. **Code and data availability statement** for C items: name the
   repository, the tagged release used for the figures, and the archive
   DOI (placeholder until the release is cut). Check the journal's
   required heading.
6. Tick this section and the affected items here when done.

*Status 2026-11-09:* steps 2–3 done for (e)–(h): scripts and full-run
outputs in `assets/publication/simulations/`, appendix filled and compiling
(include via 2.12). (i) and (j) are commented-out stubs (kept qualitative).
Rows (e)–(h) above carry the full-run numbers; the notes elsewhere in this
file that quote development-run values (2.1 intro, D2 table) are superseded.
Open: step 1 (which numbers to quote: 1.22–1.24), step 4, step 5. Note the
draft `\todo` at ~l. 3833 ("might need supporting material in the
appendix") concerns rows (a) and (c), which are kind A: cite
`Bland1999` / `Rousseeuw1993`; no appendix needed.

*Status 2026-12-11:* `appendix/app_simulations.tex` is in the Overleaf
project (tables moved to `table*`; content unchanged). Remaining pieces of
section 5 are the sub-items below; tick the section when they are done.

#### 5.3.1 [x] Steps 2–3: scripts, full runs and appendix for (e)–(h)
`assets/publication/simulations/` and `appendix/app_simulations.tex`.
The appendix becomes visible only with 2.12.

#### 5.3.2 [x] (i), (j) kept qualitative
No number quoted in the draft; the appendix keeps them as commented stubs.

#### 5.3.3 [x] Step 1: which B numbers to quote
1.21, 1.22, 1.23 and 1.24 applied; all four cite the appendix
(included via 2.12).

#### 5.3.4 [x] Step 4: citations for the A items (a)–(d), (k)
`Rousseeuw1993` (l. 1243, 3842), `Bland1999` and the Hájek reference
(l. 2242) are cited; (k) is two-line algebra in 1.8.

#### 5.3.5 [x] Remove the "supporting material" `\todo` (rows a, c)
The constants are textbook results cited in the next paragraph
(`Rousseeuw1993`, `Bland1999`); no appendix needed.
**Where:** end of the `\todo[inline]{For the parametric estimators, …}`
block before "where the constant $1/\Phi^{-1}(0.75)$" (~l. 3833).
**Find:**
```latex
\todo[inline]{This might be one of those that needs supporting material in the appendix.}
```
**Replace with:** (delete)
```latex
```
The preceding `\todo[inline]{For the parametric estimators, …}` wraps real
text; unwrap it if that paragraph is meant to stay.

#### 5.3.6 [x] Step 5: code and data availability for (l) and the appendix
The Figure 5 numbers (kind C) and the simulation tables need the scripts and
the release they were produced with. Fill `vX.Y.Z` and the DOI when the
release is cut (Zenodo archives a GitHub release and issues the DOI). Also
check the documentation URL: Read the Docs projects live at
`https://<project>.readthedocs.io`, not `readthedocs.io/<project>`.
**Where:** `\section*{Data Availability}` (~l. 4633).
**Find:**
```latex
Detailed library documentation is available at \url{https://readthedocs.io/MRSValidate}.
```
**Replace with:**
```latex
Detailed library documentation is available at \url{https://mrsvalidate.readthedocs.io}. The scripts that generate the toy examples shown in the figures and the simulation studies in Appendix~\ref{supp:sim}, together with their numerical outputs, are in the same repository under \texttt{assets/publication/}; all reported values were produced with release \texttt{vX.Y.Z}, archived at \url{https://doi.org/10.5281/zenodo.XXXXXXX}.
```

#### 5.3.7 [x] Appendix: script names and float placement (`appendix/app_simulations.tex`)
Two script names were broken by hand to avoid overfull lines; `\path`
breaks at the underscores without changing the name (from the `url`
package, which `hyperref` loads via `cas-dc.cls`; no new package needed). `table*` ignores `b`
in two-column mode, so `[hb!]` floats are deferred; use `[t!]`.

##### 5.3.7.1 [x] PB CUSUM script name (~l. 98)
**Find:**
```latex
\noindent Script: \texttt{assets/publication/simulations/sim\_pb\_cusum\_calib ration.py}; \\
```
**Replace with:**
```latex
\noindent Script: \path{assets/publication/simulations/sim_pb_cusum_calibration.py}; \\
```

##### 5.3.7.2 [x] Cluster-robust script name (~l. 295)
**Find:**
```latex
\noindent Script: \texttt{assets/publication/simulations/sim\_cluster\_robu \\st.py}; \\
```
**Replace with:**
```latex
\noindent Script: \path{assets/publication/simulations/sim_cluster_robust.py}; \\
```

##### 5.3.7.3 [x] Float placement (all `table*` environments with `[hb!]`)
**Find (each occurrence):**
```latex
\begin{table*}[hb!]
```
**Replace with:**
```latex
\begin{table*}[t!]
```

---

## Open decisions

**D1. [x] What the model-level uncertainty should include (mixed-effects Tests 1–3).** *Decided 2026-10-10: panel-conditional (default), with an optional population mode for Test 3; fixed effects are metabolite-balanced (equal-weight) means.*
The cluster bootstrap and sandwich estimators resample spectra/subjects only,
so inference is *conditional on the metabolite panel*: the between-metabolite
spread ($\tau^2$) does not enter the uncertainty of $\alpha$ and $\beta$.
That is correct if the claim is about this panel, and anti-conservative if it
is about a population of metabolites (33 % rejection of a true population null
in simulation). The manuscript's wording ("averaged over the metabolite
distribution", $u_i \sim \mathcal{N}(0,\tau^2)$) currently implies the latter.
Clarified 2026-10-10: these analyses compare *fitting methods* over the joint
set of metabolites they estimate, which is the panel-conditional reading.
Draft for the panel-conditional reading (recommended):
```latex
The fixed effects $\alpha$ and $\beta$ summarize agreement over the evaluated metabolite
panel, which is fixed by the basis set rather than sampled from a population of metabolites.
Inference is therefore conditional on that panel: the bootstrap and sandwich estimators
account for sampling variability across spectra (or subjects), while $\tau^2_\alpha$ and
$\tau^2_\beta$ are reported as descriptive measures of inter-metabolite heterogeneity.
```
Draft for the population reading (if chosen): replace the last sentence of
2.6 with resampling of both metabolites and spectra (two-way "pigeonhole"
bootstrap~\cite{Owen2007}) and note that the effective number of units is then
the number of metabolites.

**D2. [x] Calibration of the Passing–Bablok CUSUM test.** The asymptotic
Kolmogorov critical value ignores that the line is estimated from the same
data, which makes the test very conservative (0–1 % rejection at nominal 5 %)
and weak: at $n = 200$ it detects mild curvature in 3 % of datasets, against
26 % for the bootstrap. The library now offers a wild-bootstrap calibration
that refits the line in every replicate (`cusum_method="bootstrap"`). In
validation it gives 2–5 % at nominal 5 %, near the best level attainable for
this discrete statistic, across homoscedastic, heteroscedastic and skewed
errors for $n$ = 50–1000. Exception: when the two methods have unequal error
variances and $n \geq 500$, flipping residuals perpendicular to the line is
liberal (6–15 %). Supplying the error-variance ratio
(`cusum_bootstrap_variance_ratio`, the same $\lambda$ as for Deming) restores
calibration (4.6–5.8 %). *Decided 2026-10-10: the bootstrap is the library
default; without a supplied $\lambda$ and with $n \geq 500$ it attaches a
warning recommending one. Use the bootstrap sentence below in section 2.4.*
Calibration sentence for the asymptotic version (for reference only):
```latex
Linearity is rejected when $H$ exceeds the $(1-\alpha)$ quantile of the Kolmogorov
distribution (1.36 at $\alpha = 0.05$)~\cite{Passing1983}; because the line is estimated
from the same data, this criterion is conservative.
```
Calibration sentence for the bootstrap-calibrated version:
```latex
Because the regression line is estimated from the same data, the null distribution of $H$
is not the Kolmogorov distribution~\cite{Durbin1973}, and the classical critical value is
strongly conservative. Critical values are therefore obtained by a wild
bootstrap under the fitted linear model~\cite{Stute1998}: each residual is multiplied by a
random sign along the direction conjugate to the fitted line under the error-variance ratio
$\lambda$ (vertical for an exact reference, $\lambda = 0$),
added back to its fitted position, the Passing--Bablok line is re-estimated for each
resample, and $H$ is recomputed. The $p$-value follows Eqn.~\ref{eqn:permutation_pval} with
the bootstrap replicates in place of permutations.
```

*Update 2026-11-04: how $\lambda$ is obtained, and recommendations.* The library
does not estimate $\lambda$; it is user-supplied (`cusum_bootstrap_variance_ratio`,
$\lambda = \sigma^2_{\text{ref}}/\sigma^2_{\text{DL}}$, same convention as Deming), and `None`
is equivalent to $\lambda = 1$ (perpendicular flips). It is not identifiable
from single paired measurements. The 0–1 % figure is the classical
Kolmogorov critical value; the 6–15 % figure is the bootstrap with the wrong
$\lambda$, which grows with $n$. Simulation (truth uniform 1–10, unit slope,
DL error SD 0.5 or 0.25 mM, nominal 5 %, 199 bootstrap replicates, 300–400
reps per cell, MC SE about 1.1–1.3 %):

| n | True setting | $\lambda$ supplied | Rejection |
|---|---|---|---|
| 500 / 1000 | *in silico* ($\lambda = 0$) | none (PB) | 9.0 % / 15.3 % |
| 1000 | *in silico* | $\approx 0$ (PB, 0.01) | 5.7 % |
| 500 / 1000 | *in silico* | Theil–Sen ($\lambda = 0$ fixed) | 4.0 % / 4.3 % |
| 500 / 1000 | $\lambda = 0.25$ | none | 5.2 % / 8.3 % |
| 500 / 1000 | $\lambda = 0.25$ | correct | 3.0 % / 3.0 % |
| 1000 | $\lambda = 0.25$ | $\lambda/4$ to $2\lambda$ | 3.7–5.0 % |
| 500 / 1000 | $\lambda = 4$ | none | 6.0 % / 12.3 % |
| 500 / 1000 | $\lambda = 4$ | correct | 4.8 % / 6.2 % |
| 1000 | $\lambda = 4$ | $\lambda/2$ / $2\lambda$ / $4\lambda$ | 6.3 % / 2.8 % / 3.3 % |
| 1000 | $\lambda = 1$ | correct | 5.8 % |

Correct $\lambda$: 3–6 % throughout. Overestimating errs conservative,
underestimating by 4× errs liberal. Recommendations (use the 2.4 text above):
1. Bootstrap only; never the classical critical value.
2. *In silico*: Theil–Sen ($\lambda = 0$ built in). Do not run the PB CUSUM
   without $\lambda = 0$.
3. *In vivo*: always supply the Deming $\lambda$ (reference from absolute
   CRLB, DL from test–retest / MC / calibrated uncertainty, both in mmol²/L²).
4. Uncertain $\lambda$: run at $\lambda/2$, $\lambda$, $2\lambda$ and report
   the largest $p$-value.

*Update 2026-11-09: full simulation run supersedes the table above.*
Scripts `assets/publication/simulations/sim_pb_cusum_calibration.py`
(R = 5000) and `sim_cusum_lambda.py` (R = 2000, MC SE ≈ 0.5 percentage
points); tables in Appendix `supp:sim:pb_cusum_calibration` and
`supp:sim:cusum_lambda`.
- Classical critical value: 0.0–0.3 % under linearity (n = 60–500; normal,
  heteroscedastic, skewed errors). Bootstrap: 3.2–4.3 %.
- Power at n = 200: curvature c = 0.01: 1.0 % vs 14.4 %; c = 0.02: 10.6 %
  vs 53.8 % (classical vs bootstrap). The old "3 % vs 26 %" matches no
  recorded setting; quote these rows instead.
- Correct $\lambda$: 3.6–5.2 % in every setting, n = 200–1000. The earlier
  conflicting 3.0 % / 7.3 % cell (true $\lambda = 0.25$, n = 1000) is 3.6 %.
- Without $\lambda$: *in silico* PB 4.8 / 8.5 / 16.1 % at n = 200 / 500 /
  1000; $\lambda = 0.25$: 5.0 / 6.3 / 8.1 %; $\lambda = 4$: 4.2 / 5.1 / 7.3 %.
  PB with $\lambda = 0.01$ *in silico*: 4.5–5.0 %. Theil–Sen: 3.7–4.3 %.
- Misspecification (n = 1000): towards $\lambda = 1$ is liberal (up to
  9.8 %), away from 1 conservative (1.9–3.7 %). **The sentence "Overestimating
  errs conservative, underestimating … errs liberal" above is wrong**; fix
  in the draft via 1.21. Recommendations 1–4 above are unchanged.

Library follow-up: see 2.4 ("Library (to do)").

**D3. [x] Figure 5 redesign.** *Decided and implemented 2026-10-10; see section 3.1.*

**D4. [ ] Cluster-robust correction for $G \geq 50$.** The library (and the
2.7 text) switch from CR2 + Bell–McCaffrey to CR1 + $t_{G-1}$ at
$G \geq 50$. In the 2026-11-06 simulation (10 000 reps, 6 observations per
cluster, clustered covariate), CR1 rejects a true slope null in 6.6 % at
$G = 50$, while CR2 stays at 5.4 %. Options: (a) keep the switch (CR1 is
cheaper and the excess shrinks with $G$); (b) use CR2 for every $G$
(recommended; its cost is one $m \times m$ matrix square root per cluster).
If (b): in 2.7 / the draft, replace "For $G < 50$, the bias-reduced
estimator (CR2) … is used" with "The bias-reduced estimator (CR2) … is
used", delete the CR1 sentence, and change the library default in
`mixed_effects.py`.

**D5. [x] Scale model of the regression-based limits of agreement: fixed log-linear or adaptive.**
*Decided and implemented 2027-01-01: (a) fixed log-linear as the primary
analysis, plus the linear scale model as a pre-specified sensitivity
analysis, with the $\log\lvert r_n\rvert$ diagnostic used to interpret any
disagreement. Manuscript text: 1.25.9. Library: 1.25.8 (g).*

Context: 1.25. Exploratory simulation 2026-12-11 (robust branch, Theil–Sen
with the median-of-residuals intercept, $c \sim \mathcal U(1, 12)$, normal
differences, 300 datasets per cell; pointwise coverage of nominal 95 %
limits at $c$ = 1.5 / 6.5 / 11.5; script
`assets/dev/explore_ba_scale_model.py 300 300` and `… 100 300`, seed 12):

| True SD(c) | n | linear | log-linear | adaptive |
|---|---|---|---|---|
| constant 0.5 | 300 | 94.3 / 94.8 / 94.9 | 94.2 / 94.8 / 95.0 | 94.2 / 94.8 / 94.9 |
| 0.1 + 0.1c | 300 | 96.1 / 94.4 / 93.6 | 98.2 / 91.8 / 97.2 | 97.1 / 93.3 / 95.0 |
| 0.08c | 300 | 96.5 / 94.1 / 93.3 | 99.3 / 89.9 / 97.9 | 97.4 / 93.0 / 94.4 |
| 0.15 e^{0.15c} | 300 | 90.3 / 96.5 / 89.3 | 94.5 / 94.6 / 94.2 | 93.4 / 95.1 / 92.6 |
| 0.8 − 0.05c | 300 | 93.7 / 94.5 / 95.6 | 96.4 / 93.1 / 96.6 | 95.0 / 93.8 / 96.1 |
| 0.15 e^{0.15c} | 100 | 87.1 / 96.1 / 88.7 | 93.4 / 94.1 / 93.7 | 91.5 / 94.9 / 91.5 |

"Adaptive" picks, per dataset, the model whose standardized log residuals
have the smallest spread of tertile medians. Each fixed model is calibrated
when it matches the truth and off by 3–5 points at the ends when it does
not; adaptive selection lands in between and never matches the correct
fixed model, because with $n \le 300$ over this range the two shapes are
hard to tell apart.

Options considered: (a) fixed log-linear (simplest; exact for log-linear
SD; positive SD); (b) adaptive (selection must be inside the bootstrap;
harder to describe; in the simulation still not nominal at the ends);
(c) fixed linear with the corrected intercept (matches Bland & Altman 1999;
can go negative when extrapolated). Formal tests exist for the parametric
branch (Vuong's test for non-nested models~\cite{Vuong1989}), but there is
no standard rank-based test for the robust branch.

**Why (a) alone was not enough.** The diagnostic plot can show that the
log-linear model fits poorly, but (a) as first written gave no action to
take. Switching to the linear model after inspecting the plot is the same
data-driven selection as (b), done by eye, and the bootstrap bands would
not account for it. The decision therefore pre-specifies both models:

1. **Primary:** log-linear limits with bootstrap bands (reported as the
   result).
2. **Sensitivity:** linear-scale limits on the same data, settings and
   bootstrap resamples (always reported, never switched to).
3. **Interpretation:** if both lead to the same conclusion relative to
   the acceptable limits, the scale model is immaterial. If they differ,
   the diagnostic ($\log\lvert r_n\rvert$ against $c_n$, with binned
   medians) shows which model is supported at which concentrations, and
   the acceptability conclusion is reported with that caveat. A straight
   binned trend supports log-linear; a concave trend supports linear.

Library: `bland_altman_scale_sensitivity` (runs both, returns the limit
differences, the diagnostic data and the acceptability check) with
`viz.plot_ba_scale_diagnostic` and `viz.plot_ba_scale_sensitivity`; see
1.25.8 (g). `Vuong1989` is not needed unless the formal test is mentioned.
No coverage claim is quoted, so no new simulation script is required.

**D6. [x] Kolmogorov–Smirnov test in `normality_test_suite`.** Context: 2.11.
*Decided and implemented 2027-01-01: option (b). Lilliefors is the default
KS-type test; the classical KS test is kept for completeness and runs only
when the caller supplies both `ks_mean` and `ks_std` (from outside the
sample); giving only one raises `ValueError`. Docstrings, doctests, tests and
`CHANGELOG.md` updated. No manuscript change needed.*
The suite (`src/mrsvalidate/analysis/normality.py`) passes the sample's own
mean and SD ($\text{ddof}=1$) to `kolmogorov_smirnov`, which then uses the
classical Kolmogorov critical value. That is the misuse the 2.11 text warns
against: with estimated parameters the classical KS test is very
conservative~\cite{Lilliefors1967, Stephens1974}. The docstring admits the
"self-referential null", but the suite still returns a `valid` result with
`reject_null` computed from the wrong critical value. `lilliefors` is
already in the suite and covers the estimated-parameter case. Options:
(a) drop KS from the suite, leaving four tests (recommended; Lilliefors is
the correct form of the same statistic);
(b) keep KS only when the caller supplies `mean` and `std` (new optional
keywords), and omit it otherwise;
(c) keep it as is but mark the result as not valid (warning status) and
set `reject_null` to `None`.
Whichever is chosen: update the suite docstring and doctest (the key list),
the tests, and `CHANGELOG.md`. The manuscript text (2.11) needs no change
under any option.
