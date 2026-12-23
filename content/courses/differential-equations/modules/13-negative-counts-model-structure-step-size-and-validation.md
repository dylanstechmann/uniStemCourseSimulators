# When a fitted population model predicts negative counts: model structure, extrapolation, step size and validation

This lesson works through the course case. A model has been fitted to the first $24$ hours of a time course. It reproduces those hours well, and then, when used to predict later times, it returns negative cell counts. A count cannot be negative, so something is wrong, and the essential question is not only what failed, but how validation could have caught it earlier before anyone relied on the forecast. There are two fundamentally different causes—one in the differential equation itself (model structure) and one in the numerical discretization—and a compact set of validation habits exposes both. The course case has a three-criterion self-assessment checklist; try it first, then compare your answer with the analysis below. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Distinguish a model-structure error from a numerical error as the cause of an impossible prediction.
2. Compute where a straight-line model crosses zero, the step-size limits of explicit Euler for a decay, and the results of Euler steps of different sizes.
3. Design validation that reveals the failure early: hold-out prediction, step refinement, independent data and invariant checks.

## The synthetic data

Viable cells per well (in thousands) are counted at $t = 0, 6, 12, 18, 24\,\mathrm{h}$ after growth-factor removal:

$$
(t_i, N_i) \in \bigl\{(0,\, 100.0),\; (6,\, 78.7),\; (12,\, 61.9),\; (18,\, 48.7),\; (24,\, 38.3)\bigr\}.
$$

The sequence of counts is **100.0, 78.7, 61.9, 48.7, 38.3**. The numbers decline steadily, and the drop per six-hour window gradually shrinks as $N$ gets smaller—a subtle curvature easily overlooked in five points.

## Cause 1: the wrong model, used outside the window

Suppose an analyst assumes a constant loss rate $\frac{dN}{dt} = -b$, whose exact solution is a straight line $N(t) = a - b t$. Fitting $N(t) = \hat{a} + \hat{m}\,t$ to the five observations by ordinary least squares ($\bar{t} = 12\,\mathrm{h}$, $\bar{N} = 65.52$) gives

$$
\begin{aligned}
\hat{m} &= \frac{\sum_{i=1}^5 (t_i - \bar{t})(N_i - \bar{N})}{\sum_{i=1}^5 (t_i - \bar{t})^2} \approx -2.5567\,\mathrm{h}^{-1},
\qquad
\hat{a} = \bar{N} - \hat{m}\bar{t} \approx 96.20, \\
\hat{N}_{\mathrm{lin}}(t) &= 96.20 - 2.5567\,t.
\end{aligned}
$$

Inside $[0, 24\,\mathrm{h}]$, the largest absolute residual is $\max_i |N_i - \hat{N}_{\mathrm{lin}}(t_i)| = 3.8$ (under $4\%$ of the initial count $100.0$), so the line can look superficially adequate. Extrapolating beyond the fitting window, however, exposes the structural flaw immediately:

$$
t_{\mathrm{zero}} = \frac{96.20}{2.5567} \approx 37.6\,\mathrm{h},
\qquad
\hat{N}_{\mathrm{lin}}(48\,\mathrm{h}) = 96.20 - 2.5567 \times 48 \approx -26.5 < 0,
$$

an impossible negative cell count.

By contrast, a first-order death process in which every cell has the same instantaneous hazard $k$ satisfies $\frac{dN}{dt} = -k N$, with strictly positive solution $N(t) = N_0 e^{-kt}$ for all $t \ge 0$. Regressing $\ln N_i$ against $t_i$ gives

$$
\ln N(t) = \ln N_0 - k t \implies k \approx 0.0400\,\mathrm{h}^{-1},
\qquad
\hat{N}_{\mathrm{exp}}(48\,\mathrm{h}) = 100.0\,e^{-0.0400 \times 48} \approx 14.7 > 0.
$$

The two models already produce systematically different residual patterns inside $[0, 24\,\mathrm{h}]$ (curved versus near-zero); whether measurement noise obscures that difference requires an explicit error model, whereas the hold-out test below exposes the linear model's failure directly.

## Cause 2: the numerical method

Even with the structurally sound equation $\frac{dN}{dt} = -kN$ ($k = 0.0400\,\mathrm{h}^{-1}$), solving it with explicit Euler $N_{n+1} = (1 - kh)\,N_n$ imposes strict step-size requirements:

$$
\text{Positivity:} \quad h \le \frac{1}{k} = \frac{1}{0.04} = 25\,\mathrm{h},
\qquad
\text{Stability:} \quad h < \frac{2}{k} = \frac{2}{0.04} = 50\,\mathrm{h}.
$$

At equality $h = 25\,\mathrm{h}$, a single step lands on exact zero rather than a positive count. Starting from the observed count $N(24\,\mathrm{h}) = 38.3$ and advancing $\Delta t = 48\,\mathrm{h}$ to $t = 72\,\mathrm{h}$, the exact analytical solution is

$$
N_{\mathrm{exact}}(72\,\mathrm{h}) = 38.3\,e^{-0.04 \times 48} = 38.3\,e^{-1.92} \approx 5.62.
$$

Applying explicit Euler with progressively smaller step sizes $h = 48/M$ ($M$ equal steps) shows both the positivity breakdown and first-order convergence toward $5.62$:

$$
\begin{aligned}
M = 1\;(h = 48\,\mathrm{h}):\quad & N_1 = 38.3\,(1 - 0.04 \times 48) = 38.3\,(1 - 1.92) \approx -35.2 \quad (\text{negative: } h > 1/k), \\
M = 4\;(h = 12\,\mathrm{h}):\quad & N_4 = 38.3\,(1 - 0.04 \times 12)^4 = 38.3\,(0.52)^4 \approx 2.80, \\
M = 16\;(h = 3\,\mathrm{h}):\quad & N_{16} = 38.3\,(1 - 0.04 \times 3)^{16} = 38.3\,(0.88)^{16} \approx 4.95, \\
M = 64\;(h = 0.75\,\mathrm{h}):\quad & N_{64} = 38.3\,(1 - 0.04 \times 0.75)^{64} = 38.3\,(0.97)^{64} \approx 5.45.
\end{aligned}
$$

A single $48\,\mathrm{h}$ step returns $-35.2$ even though the underlying ODE is exact. Refining $h$ repairs the sign first and only gradually converges to $5.62$; whenever dividing the step by four shifts the answer by tens of percent, the numerical calculation has not converged.

## Validation that would have caught it

- **Hold out later data.** Fit each candidate model only on the first $12\,\mathrm{h}$—the three points $(0, 100.0)$, $(6, 78.7)$, $(12, 61.9)$—and forecast $t = 24\,\mathrm{h}$. The straight-line fit predicts $\hat{N}_{\mathrm{lin}}(24) \approx 23.05$ against the observed $38.3$:

$$
\text{Hold-out error} = 38.3 - 23.05 = 15.25 \quad \left(\frac{15.25}{38.3} \approx 40\% \text{ of observed}\right).
$$

By contrast, the exponential fitted to the same three points forecasts $24\,\mathrm{h}$ within $0.1$. The structural failure of the line becomes unmistakable inside the observed dataset, before any extrapolation to $48\,\mathrm{h}$.

- **Refine the step.** Halve $h$ (or divide by four) until the target prediction changes by less than a stated tolerance, and report the step size used.
- **Use independent data.** Test the model against a separate run extending to later times than the training window.
- **Check invariants.** Counts must satisfy $N(t) \ge 0$ and conserved totals must balance; write solver checks that raise an error on any negative state rather than silently clipping it to zero.
- **State the domain.** Every fitted model applies to a documented time range and experimental condition; extrapolating outside that domain requires independent justification.

## Common mistakes

- Judging a model solely by its in-sample fit and extrapolating blindly.
- Choosing a linear model simply because it is the easiest curve to fit through the points.
- Clipping negative counts to zero instead of diagnosing whether the ODE or the step size failed.
- Accepting a numerical solution because the curve looks smooth, without step refinement.
- Taking a single explicit Euler step across a long prediction horizon.
- Validating only on the same data points used to fit the parameters.

## Worked example

**Problem.** A second synthetic time course (thousands of cells) is **80.0, 59.3, 43.9, 32.5, 24.1** at $t = 0, 6, 12, 18, 24\,\mathrm{h}$, generated from $N_0 = 80$ and $k = 0.05\,\mathrm{h}^{-1}$. Find the straight line's slope, zero crossing, and $48\,\mathrm{h}$ prediction, the explicit Euler positivity limit, and the result of a single $48\,\mathrm{h}$ Euler step from $t = 24\,\mathrm{h}$.

**Step 1: least-squares line and zero crossing.**

$$
\hat{m} \approx -2.310\,\mathrm{h}^{-1},
\qquad
\hat{a} \approx 75.68,
\qquad
t_{\mathrm{zero}} = \frac{75.68}{2.310} \approx 32.8\,\mathrm{h}.
$$

**Step 2: extrapolation at $48\,\mathrm{h}$.**

$$
\hat{N}_{\mathrm{lin}}(48\,\mathrm{h}) = 75.68 + (-2.310) \times 48 \approx -35.2,
$$

physically impossible.

**Step 3: Euler positivity bound and coarse step.**

$$
\begin{aligned}
h_{\mathrm{pos}} &= \frac{1}{k} = \frac{1}{0.05} = 20\,\mathrm{h}, \\
N_{\mathrm{Euler}}(72\,\mathrm{h}) &= 24.1\,(1 - 0.05 \times 48) = 24.1\,(-1.40) \approx -33.7, \\
N_{\mathrm{exact}}(72\,\mathrm{h}) &= 24.1\,e^{-0.05 \times 48} = 24.1\,e^{-2.4} \approx 2.19.
\end{aligned}
$$

**Step 4: hold-out validation.** Fitting the straight line only to the first three points $(0, 80.0)$, $(6, 59.3)$, $(12, 43.9)$ predicts $6.9$ at $t = 24\,\mathrm{h}$ against the observed $24.1$, exposing the structural error well inside the observed window.

## Limits of this lesson

All numbers are synthetic. The lesson treats a single population with a loss term that is either constant or proportional, and uses explicit Euler as the simplest solver; real populations have births, subpopulations that behave differently and measurement error, and the validation list is a minimum, not a protocol for any real experiment.
