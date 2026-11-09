# Handover: revising the regression-based comparison section

## Your task

Revise the LaTeX section reproduced below (from a manuscript on validating
deep-learning (DL) quantification in MR spectroscopy) according to the edits
listed after it. Return the complete revised section as LaTeX, ready to paste
back, followed by a short list of what you changed. Keep everything not
mentioned in the edits as it is, including commented-out lines (`% ...`),
existing labels and the Deming equations.

## Context you need

- **Notation.** $x_i$ is the DL model output (always the response variable);
  $y_i$ is the reference. The error-variance ratio is
  $\lambda = \sigma_y^2/\sigma_x^2$ (reference / DL). Keep this notation.
- **Two regimes.**
  - *In silico*: the reference $y_i$ is the exact ground-truth concentration
    (no measurement error). Only the DL output has error.
  - *In vivo*: the reference is the output of a conventional fitting
    algorithm, so **both** methods have measurement error.
- **Which regression for which regime (the decision these edits implement).**
  - *In vivo* → **Deming regression** (an errors-in-variables method that
    uses $\lambda$).
  - *In silico* → **Theil–Sen regression** of $x$ on $y$ as the primary
    robust estimator, with **Passing–Bablok** reported alongside it for
    comparability with the method-comparison literature, where it is the
    most widely used robust regression.
- **Why Theil–Sen in silico.** Passing–Bablok was designed for two methods
  that both carry measurement error. It is consistent when the ratio of the
  error variances is close to $\beta_1^2$ (roughly: errors of similar size
  near the identity line). Its shift by $K$ (below) is what accounts for the
  error in the reference. When the reference is exact, that assumption fails
  and the shift biases the slope slightly upward. Theil–Sen is the same
  median-of-pairwise-slopes estimator *without* the shift, which is
  appropriate when the predictor ($y$) is exact. It is the robust
  counterpart of OLS of $x$ on $y$, which the Deming text already identifies
  as the $\lambda \to 0$ (exact-reference) limit of Deming regression.
  Do **not** quote numerical bias values in the text; describe the bias
  qualitatively ("slightly biased upward").
- **Passing–Bablok details (Passing & Bablok 1983).** The shift by $K$ makes
  the estimate the median of the pairwise angles on $(-45^\circ, 135^\circ]$,
  which makes it symmetric in the two methods (interchanging $x$ and $y$
  gives the reciprocal slope). It assumes a positive linear relationship.
  The current sentence claiming the shift "ensures consistency when the true
  slope is negative" is incorrect. Published handling of special pairs:
  pairs with $y_i = y_j$ and $x_i = x_j$ are discarded; pairs with
  $y_i = y_j$ and $x_i \neq x_j$ get $S_{ij} = +\infty$ or $-\infty$
  according to the sign of $x_j - x_i$; slopes equal to $-1$ are discarded.
- Style: two-column journal article; American spelling, as in the
  existing text; citations with `~\cite{...}`; equations
  numbered with `\label{eqn:...}`. `\DL` is a macro for "DL".

## The section as it stands

```latex
% ------------------------------------------------------------
\subsection{Regression-Based Comparisons}
\label{sec:Reg:subsec:comparison:subsubsec:regression}
% Regression-based comparisons evaluate whether the relationship between \DL model outputs and the reference values are consistent with the identity line, testing jointly for constant bias (a non-zero intercept) and proportional bias (a slope different from unity). Separate regression analyses are performed for each metabolite and each test set stratum defined in Section~\ref{sec:Reg:subsec:comparison:subsubsec:stratification}.
Regression-based comparisons evaluate whether the relationship between \DL model outputs and the reference values is consistent with the identity line, testing jointly for constant bias (a non-zero intercept) and proportional bias (a slope different from unity). In both regimes, the \DL model output $x_i$ is treated as the response variable. In the \textit{in silico} regime, the ground truth concentration $y_i$ is the error-free predictor. In the \textit{in vivo} regime, the conventional fitting algorithm output serves as the predictor, with neither variable treated as error-free. The consequences of this distinction for the choice of regression estimator are detailed below. %This should be considered when performing Silveira's third test in Section~\ref{subsubsec:silveira}. 
This distinction must also be accounted for when adapting Silveira's third test in Section~\ref{subsubsec:silveira}. 
Separate regression analyses are performed for each metabolite and each test set stratum defined in Section~\ref{sec:Reg:subsec:comparison:subsubsec:stratification}. %Model-level regression analyses operating over the joint metabolite set are described in Section~\ref{sec:Reg:subsec:comparison:subsubsec:model-level}.


\subsubsection{Passing-Bablok Regression}
Passing-Bablok regression~\cite{Passing1983,Bablok1984} is a nonparametric, rank-based estimator that 
% makes no distributional assumptions on the measurement errors of either method and is robust to outliers. These properties are well-matched to the requirements of \DL model characterization, in which residuals are frequently non-normal (Section~\ref{sec:eval:subsec:errorMetrics}) and pathological or artifact-corrupted spectra may cause strongly skewed predictions at concentration extremes. 
does not require normally distributed measurement errors and is robust to outliers, making it well-matched to the nonparametric framework adopted throughout this work. It nevertheless assumes a linear relationship between the two methods and continuously distributed measurements.
%The null hypotheses of interest are $\beta_0 = 0$ (no constant bias) and $\beta_1 = 1$ (no proportional bias), evaluated via confidence intervals on the Passing-Bablok intercept and slope estimates respectively. 
The estimator begins by computing all $M = N(N-1)/2$ pairwise slopes over ordered pairs
$(i,j)$ with $i < j$:
\begin{equation}\label{eqn:pb_slopes}
    S_{ij} = \frac{x_j - x_i}{y_j - y_i}, \qquad i < j, \quad y_i \neq y_j
\end{equation}%
\noindent where $y_i$ and $x_i$ are the reference and \DL model values for the $i$-th observation, $y_j \neq y_i$ is required, and pairs with equal reference values are discarded. The slope estimate is then the shifted median of the sorted values,~$S_{ij}$:
\begin{equation}\label{eqn:pb_slope}
    \hat{\beta}_1 = S_{\left(\lfloor M/2 \rfloor + K + 1\right)}
\end{equation}%
\noindent where $S_{(m)}$ denotes the $m$-th order statistic of the sorted slope set, $\lfloor \cdot \rfloor$ is the floor operator, and $K$ is the number of pairwise slopes satisfying $S_{ij} < -1$. The shift by $K$ is what distinguishes the Passing-Bablok estimator from a naive median-of-slopes: it ensures consistency when the true slope is negative by correcting for the asymmetric distribution of slopes about $-1$. The intercept is estimated as the median of the per-observation intercept residuals:
\begin{equation}\label{eqn:pb_intercept}
    \hat{\beta}_0 = \widetilde{\mu}\!\left(x_i - \hat{\beta}_1\, y_i\right)
\end{equation}%
\noindent where $\widetilde{\mu}(\cdot)$ denotes the median operator as defined in Section~\ref{sec:Eval:subsec:error:subsubsection:centroids}, and $\hat{\beta}_1$ is the slope estimate from Eqn.~\ref{eqn:pb_slope}.

% The null hypotheses of interest are 
% \todo[inline]{need to pick one and be consistent: constant bias or fixed bias? -- Ther terms are distinct and they are now both in the glossary}
The reference values of interest are 
$\beta_0 = 0$ (no constant bias) and $\beta_1 = 1$ (no proportional bias), 
% evaluated via confidence intervals on the Passing-Bablok intercept and slope estimates respectively. 
with confidence intervals used to characterize whether the estimated intercept and slope are compatible with these values. 
The \textit{cumulative sum} linearity test should be reported alongside the regression results \cite{Passing1983,Bilic-Zulle2011}. A detected departure from linearity indicates a concentration-dependent relationship between the two methods that cannot be adequately characterized by a single slope and intercept, in which case the regression-based limits of agreement in Section~\ref{sec:Reg:subsec:comparison:subsubsec:ba} provide the primary characterization. Confidence intervals are constructed at the $95\%$ level and reported alongside point estimates for all parameters.

\subsubsection{Deming Regression}
When both methods carry non-negligible measurement error, as in the \textit{in vivo} regime, Passing-Bablok regression remains valid but Deming regression~\cite{Riu1997} provides a fully parametric alternative that incorporates the ratio of measurement error variances %$\lambda = \sigma^2_x / \sigma^2_y$ 
as a weighting term. %, improving estimation efficiency when $\lambda$ can be estimated reliably. 
In the \textit{in silico} regime, the reference is exact by construction and carries negligible error, so the error-in-variables framework is not applicable and 
%Passing-Bablok regression is the sole regression estimator used in that setting. 
Deming regression is therefore not required in that setting, and Passing-Bablok regression is retained as the primary robust estimator. 
The Deming estimator is obtained by minimizing a weighted sum of squared orthogonal residuals over both the model parameters and the latent true predictor values $\{\xi_i\}$:
\begin{equation}\label{eqn:deming_objective}
    \underset{\beta_0,\,\beta_1,\,\{\xi_i\}}{\mathrm{min}}
    \sum_{i=1}^{N}
    \left[
        \frac{\left(y_i - \xi_i\right)^2}{\sigma_y^2}
        +
        \frac{\left(x_i - \beta_0 - \beta_1\,\xi_i\right)^2}{\sigma_x^2}
    \right]
\end{equation}%
\noindent where $y_i$ and $x_i$ are the observed values for the reference and \DL model respectively, $\xi_i$ are the unknown true values of the predictor, $\beta_0$ and $\beta_1$ are the intercept and slope, and $\sigma_y^2$ and $\sigma_x^2$ are the measurement error variances of the reference and \DL model, respectively. When $\lambda = \sigma_y^2 / \sigma_x^2 = 1$, Eqn.~\ref{eqn:deming_objective} reduces to ordinary orthogonal regression and as $\lambda \to 0$, it converges to ordinary least squares (OLS). The minimization of Eqn.~\ref{eqn:deming_objective} yields the closed-form slope estimate:
% \begin{equation}\label{eqn:deming_slope}
%     \hat{\beta}_1 =
%     \frac{
%         S_{yy} - \lambda\, S_{xx}
%         + \sqrt{\left(S_{yy} - \lambda\, S_{xx}\right)^2
%                 + 4\,\lambda\, S_{xy}^{\,2}}
%     }{
%         2\, S_{xy}
%     }
% \end{equation}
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
%
\noindent with the corresponding intercept:
\begin{equation}\label{eqn:deming_intercept}
    \hat{\beta}_0 = \bar{x} - \hat{\beta}_1\,\bar{y}
\end{equation}%
\noindent where $\bar{y}$ and $\bar{x}$ are the sample means of the reference and \DL model outputs, and $S_{xx}$, $S_{yy}$, and $S_{xy}$ are the corrected sample variances and covariance:
\begin{equation}\label{eqn:deming_variances}
    \begin{aligned}
        S_{xx} &= \frac{1}{N-1}\sum_{i=1}^{N}\left(x_i - \bar{x}\right)^2,
        \qquad \\
        S_{yy} &= \frac{1}{N-1}\sum_{i=1}^{N}\left(y_i - \bar{y}\right)^2,
        \qquad \\
        S_{xy} &= \frac{1}{N-1}\sum_{i=1}^{N}\left(y_i - \bar{y}\right)\!\left(x_i - \bar{x}\right)
    \end{aligned}
\end{equation}
%
\noindent where $N$ is the number of paired observations. The positive root in Eqn.~\ref{eqn:deming_slope} is taken throughout. 
% The negative root is rejected on physical grounds since metabolite concentrations are non-negative. 
% Note that Bessel's correction is retained in Eqn.~\ref{eqn:deming_variances} because $S_{xx}$, $S_{yy}$, and $S_{xy}$ are estimates from two independently observed samples, in contrast to the formulation of $\rho_C$ (Section~\ref{subsubsec:Lin's rho}), where Bessel's correction cancels and is therefore omitted. 

As stated before, the error variance ratio is defined as:
\begin{equation}\label{eqn:deming_lambda}
    \lambda = \frac{\sigma_y^2}{\sigma_x^2}
\end{equation}%
\noindent where $\sigma_y^2$ and $\sigma_x^2$ are the per-method measurement error variances. 
% 
% As stated before, the error variance ratio is defined as $\lambda = \nicefrac{\sigma_y^2}{\sigma_x^2}$ where $\sigma_y^2$ and $\sigma_x^2$ are the per-method measurement error variances.
% 
% 
% 
% % For conventional fitting algorithms, per-spectr\-um per-metabolite uncertainty estimates are available from the \CRLB, which provides a lower bound on the estimation variance and can be used to construct a metabolite-specific estimate of $\lambda$. For \DL models, however, these uncertainty estimates are not natively available unless the model is explicitly probabilistic. Where a probabilistic \DL model is evaluated, the predicted variance from the uncertainty-aware output may serve as a candidate estimate for $\sigma^2_x$. In this case, $NLPD$ (Section~\ref{subsubsec:NLPD}) provides a complementary calibration assessment of those uncertainty estimates. For non-probabilistic or uncertainty-unaware \DL models, Deming regression cannot be applied without additional assumptions on $\lambda$, and Passing-Bablok regression is the preferred estimator. 
% The error variance ratio 
This ratio should be estimated from independent information about the measurement precision of both methods. For conventional fitting algorithms, a \CRLB-derived variance may provide a model-based precision proxy only under the assumptions discussed in Section~\ref{sec:Laying:subsec:Reliability} and should not be interpreted as directly observed measurement-error variance. For probabilistic \DL models, a calibrated predictive variance may provide a candidate estimate of the measurement-error variance associated with the \DL output, \(\sigma_x^2\). The validity of this use depends on the calibration of the predicted uncertainty, which should be established independently, for example using the analyses described in Section~\ref{sec:Eval:subsec:RegMetrics:subsubsec:NLPD}. Where the measurement-error variances vary substantially across spectra or concentration, a weighted Deming formulation that incorporates observation-specific precision estimates is preferable to a single constant error variance ratio. When sufficiently reliable estimates of the measurement-error variances are unavailable, Passing-Bablok regression remains the preferred robust comparison.

```

## Edits to make

### E1. Opening paragraph of `\subsection{Regression-Based Comparisons}`
Replace "The consequences of this distinction for the choice of regression
estimator are detailed below." with an explicit statement of the mapping,
for example: "This distinction determines the regression estimator. In the
\textit{in silico} regime, Theil--Sen regression is the primary robust
estimator, and Passing--Bablok regression is reported alongside it for
comparability with the method-comparison literature. In the \textit{in vivo}
regime, Deming regression is used."

### E2. `\subsubsection{Passing-Bablok Regression}` — keep, with corrections
1. Add `\label{sec:Reg:subsec:comparison:subsubsec:passing-bablok}` after the
   heading.
2. Opening: present it as the most widely used robust regression in
   method-comparison studies, and state its key assumption: both methods
   carry measurement error, with error variances whose ratio is close to
   $\beta_1^2$. Keep "linear relationship" and "continuously distributed
   measurements".
3. Replace "The estimator begins by computing all $M = N(N-1)/2$ pairwise
   slopes …" so that the slopes are defined for all pairs $i < j$, and state
   the published handling of special pairs (Context, above) instead of
   "$y_j \neq y_i$ is required, and pairs with equal reference values are
   discarded". Remove $y_i \neq y_j$ from `eqn:pb_slopes`.
4. Replace `eqn:pb_slope` with the shifted median indexed by $N_S$, the
   number of **retained** slopes, averaging the two middle values when $N_S$
   is even:
   ```latex
   \begin{equation}\label{eqn:pb_slope}
       \hat{\beta}_1 =
       \begin{cases}
           S_{\left((N_S+1)/2 + K\right)}, & N_S \text{ odd},\\[2pt]
           \tfrac{1}{2}\left(S_{(N_S/2 + K)} + S_{(N_S/2 + K + 1)}\right), & N_S \text{ even},
       \end{cases}
   \end{equation}
   ```
   and update the "where" text accordingly (drop $M$ and the floor operator;
   define $N_S$ and $K$ = number of retained slopes with $S_{ij} < -1$).
5. Replace the sentence "The shift by $K$ is what distinguishes … about
   $-1$." with a correct rationale: the shift makes the estimate the median
   of the pairwise angles, which renders it symmetric in the two methods and
   accounts for measurement error in both; the method assumes a positive
   relationship.
6. Add one or two sentences at the end of the estimator description: because
   the shift presumes error in both methods, Passing–Bablok is slightly
   biased upward when the reference is exact, as in the \textit{in silico}
   regime; there it is reported for comparability, and Theil–Sen regression
   (next subsection) is the primary estimator.
7. Keep the paragraph on reference values ($\beta_0 = 0$, $\beta_1 = 1$),
   the CUSUM linearity test and 95 % confidence intervals unchanged.

### E3. New `\subsubsection{Theil--Sen Regression}` — insert between Passing–Bablok and Deming
Add `\label{sec:Reg:subsec:comparison:subsubsec:theil-sen}`. Content, in this
order, about the length of the Passing–Bablok subsection or shorter:
1. Purpose: in the \textit{in silico} regime the reference is exact, so the
   assumption of Passing–Bablok regression does not hold (refer back to it).
   The Theil–Sen estimator~\cite{Theil1950,Sen1968} treats the reference as
   an error-free predictor and is the robust counterpart of the OLS
   regression of $x$ on $y$ to which Deming regression reduces when the
   reference is exact ($\lambda \to 0$, refer to the Deming subsection).
2. Estimator: the same pairwise slopes as `eqn:pb_slopes`, computed only for
   pairs with $y_i \neq y_j$ (pairs with equal reference values are
   discarded, since repeated ground-truth concentrations carry no
   information about the slope); slope = median of the $N_S$ retained slopes
   (i.e. `eqn:pb_slope` with $K = 0$, averaging the two middle values when
   $N_S$ is even); intercept as in `eqn:pb_intercept`. Reference the
   existing equations rather than repeating them, or give one compact
   equation with its own label `eqn:ts_slope`.
3. Confidence interval (Sen 1968): with
   $C_\gamma = z_{1-\gamma/2}\sqrt{V}$,
   $V = \left[N(N-1)(2N+5) - \sum_g t_g(t_g-1)(2t_g+5)\right]/18$, where
   $t_g$ are the sizes of the groups of tied reference values,
   $M_1 = \operatorname{round}\!\left((N_S - C_\gamma)/2\right)$ and
   $M_2 = N_S - M_1 + 1$, the interval for the slope is
   $[S_{(M_1)}, S_{(M_2)}]$; the intercept interval follows as for
   Passing–Bablok. Mention that a paired bootstrap interval is an
   alternative.
4. State that the same reference values, CUSUM linearity test and 95 %
   reporting apply as for Passing–Bablok (refer back instead of repeating).

### E4. `\subsubsection{Deming Regression}`
1. Add `\label{sec:Reg:subsec:comparison:subsubsec:deming}` after the
   heading.
2. First sentence: state plainly that Deming regression is the estimator for
   the \textit{in vivo} regime, where both methods carry measurement error,
   and that it incorporates the error-variance ratio as a weighting term.
   Remove "Passing-Bablok regression remains valid but".
3. Replace "Deming regression is therefore not required in that setting, and
   Passing-Bablok regression is retained as the primary robust estimator."
   with: "In the \textit{in silico} regime the reference is exact, so Deming
   regression reduces to the ordinary least squares regression of $x$ on $y$
   ($\lambda \to 0$), and Theil--Sen regression
   (Section~\ref{sec:Reg:subsec:comparison:subsubsec:theil-sen}) is used as
   its robust counterpart."
4. Last sentence ("When sufficiently reliable estimates … Passing-Bablok
   regression remains the preferred robust comparison."): keep Passing–Bablok
   as the fallback but add the condition "provided the two methods can be
   assumed to have measurement errors of similar magnitude".
5. Leave all Deming equations and the paragraph on estimating $\lambda$
   unchanged.

### E5. Bibliography
Add (the author should verify against the publisher records):
```bibtex
@article{Theil1950,
  author  = {Theil, Henri},
  title   = {A rank-invariant method of linear and polynomial regression analysis, {I}, {II}, {III}},
  journal = {Proceedings of the Royal Netherlands Academy of Sciences, Series A},
  volume  = {53}, pages = {386--392, 521--525, 1397--1412}, year = {1950}
}
@article{Sen1968,
  author  = {Sen, Pranab Kumar},
  title   = {Estimates of the Regression Coefficient Based on {K}endall's Tau},
  journal = {Journal of the American Statistical Association},
  volume  = {63}, number = {324}, pages = {1379--1389}, year = {1968},
  doi     = {10.1080/01621459.1968.10480934}
}
```

## Out of scope
Do not change the Bland–Altman, Silveira or mixed-effects sections, even if
they mention Passing–Bablok. The author handles those separately.
