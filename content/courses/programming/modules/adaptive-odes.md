# ODE computation: local error control, stiffness and independent checks

**Status:** original ungraded instruction with substantial AI assistance. Differential equations, states and tolerances are synthetic teaching inputs. This week-9 reading extends the explicit-Euler stability example into solver choice and verification; it does not execute learner code or validate a real system.

## Begin with a well-defined initial-value problem

An initial-value problem consists of the first-order system $y'(t) = f(t, y)$, initial state $y(t_0) = y_0$, a time interval $[t_0, t_f]$, and any parameter values or events. Units of $f$ must be state units per time. State constraints such as nonnegativity ($y(t) \ge 0$) and conserved totals come from the model; they are not automatically enforced by every ODE method.

Keep mathematical, numerical and observational questions distinct. Existence and uniqueness concern the equations under stated regularity conditions (such as Lipschitz continuity of $f$ in $y$). Solver accuracy concerns approximation of their solution. Agreement with observations concerns the model and measurement process. A small estimated integration error only addresses one of these questions.

## A two-stage method exposes the error calculation

For a trial step $h$ from $(t_n, y_n)$, explicit Euler predicts $y_E$ using only the initial slope, whereas **Heun's method** (explicit two-stage Runge–Kutta, RK2) averages the initial slope with the slope at the Euler predictor:

$$
\begin{aligned}
k_1 &= f(t_n, y_n), & y_E &= y_n + h\,k_1, \\
k_2 &= f(t_n + h, y_E), & y_H &= y_n + \frac{h}{2}\,(k_1 + k_2).
\end{aligned}
$$

For smooth problems, Heun has second-order global accuracy $O(h^2)$ with fixed step (local error $O(h^3)$), while Euler has first-order global accuracy $O(h)$ (local error $O(h^2)$). Classical four-stage **RK4** combines four weighted slopes to achieve global accuracy $O(h^4)$ (local error $O(h^5)$) and matches the Taylor expansion of $e^z$ through degree four on $y' = \lambda y$ with $z = h\lambda$:

$$
R_{\text{RK4}}(z) = 1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}, \qquad |R_{\text{RK4}}(z)| \le 1.
$$

Use $y' = -y$, $y(0) = 1$ and $h = 0.2$. Euler predicts $y_E = 1 + 0.2(-1) = 0.8$. The second slope is $k_2 = -0.8$, so Heun returns $y_H = 1 + 0.1(-1 - 0.8) = 0.82$. The exact endpoint is $e^{-0.2} \approx 0.81873075$. Actual endpoint errors are approximately $-0.01873075$ and $+0.00126925$. The embedded pair difference $|y_H - y_E| = 0.02$ estimates the leading local error of the lower-order Euler prediction; it is not the exact error of the higher-order Heun result.

Local error means the error introduced in one step starting from an exact input state. Global error includes accumulated and propagated errors over many steps. A per-step tolerance is not a direct promise that final global error is below that same number.

## Scale errors before deciding whether to accept

For a $d$-component state vector $\mathbf{y}$, a common component error scale combines positive absolute tolerance $\mathrm{atol}_i$ and nonnegative relative tolerance $\mathrm{rtol}$, yielding a dimensionless normalized local-error estimate and adaptive step-size proposal:

$$
s_i = \mathrm{atol}_i + \mathrm{rtol}\cdot\max\bigl(|y_{\text{old},i}|,\; |y_{\text{new},i}|\bigr), \qquad
\mathrm{err} = \sqrt{\frac{1}{d}\sum_{i=1}^{d} \left(\frac{|y_{H,i} - y_{E,i}|}{s_i}\right)^2}, \qquad
h_{\text{new}} = h \cdot \theta \cdot \mathrm{err}^{-1/q}.
$$

One compares $\mathrm{err}$ against $1$ (accepting the step when $\mathrm{err} \le 1$ and rejecting it when $\mathrm{err} > 1$). Some libraries use a maximum norm instead of the root-mean-square norm and add further safeguards; reproduce the actual method before comparing exact step sequences.

In the scalar Heun/Euler example ($d = 1$), take $\mathrm{atol} = 0.001$ and $\mathrm{rtol} = 0.01$. Because $\max(1, 0.82) = 1$, the scale is $s = 0.001 + 0.01(1) = 0.011$ and the normalized pair difference is $\mathrm{err} = 0.02 / 0.011 \approx 1.81818 > 1$. Under this declared rule the trial is rejected, even though the higher-order result's actual error happens to be much smaller. A controller follows its estimator, not unavailable knowledge of the exact solution.

Because the Euler/Heun pair difference scales like $O(h^q)$ with $q = 2$ in the smooth small-step regime, setting safety factor $\theta = 0.9$ proposes

$$
h_{\text{new}} = 0.2 \times 0.9 \times (1.81818)^{-1/2} \approx 0.133492.
$$

A practical driver also clamps step growth/shrinkage ratios, handles $\mathrm{err} = 0$, checks a minimum step size and retries rejected trials without advancing time. This is an illustrative controller, not a description of every library implementation.

## Step doubling provides another check

For a method of global order $p$ applied to a fixed endpoint from the same starting state, compare one coarse step of length $h$ ($y_{\text{coarse}}$) with two half-steps of length $h/2$ ($y_{\text{fine}}$). Under the leading local-error model, the fine result's error magnitude satisfies

$$
|y_{\text{fine}} - y_{\text{exact}}| \approx \frac{|y_{\text{fine}} - y_{\text{coarse}}|}{2^p - 1}.
$$

The estimate refers to that local comparison, with smoothness and small-step assumptions.

For Euler ($p = 1$, divisor $2^1 - 1 = 1$) on $y' = -y$ from $y(0) = 1$ with $h = 0.2$, the coarse result is $y_{\text{coarse}} = 0.8$ and two half-steps give $y_{\text{fine}} = 0.9^2 = 0.81$. Their difference is $|0.81 - 0.80| = 0.01$. The fine result's actual error at $t = 0.2$ is approximately $-0.00873075$. The estimate is plausible but not exact at this step. Halving a method's step without changing the equation helps diagnose discretization; changing the parameters at the same time destroys the comparison.

## Stiffness can make an accurate-looking slow trajectory expensive

Consider the decoupled two-mode linear system with stiffness ratio $\lambda_2 / \lambda_1 = 1000$:

$$
y_1' = -y_1 \;\;(\tau_1 = 1), \qquad y_2' = -1000\,y_2 \;\;(\tau_2 = 0.001).
$$

For any explicit Runge–Kutta method applied to $y' = \lambda y$ with $z = h\lambda \in \mathbb{C}$, the absolute stability region $\mathcal{S} = \{z \in \mathbb{C} : |R(z)| \le 1\}$ is bounded. For explicit Euler ($R_E(z) = 1 + z$), stability on the fast mode requires $|1 - 1000h| < 1$, hence $0 < h < 0.002$ (and even classical RK4 restricts real negative $z$ to $-2.785 \lesssim h\lambda < 0$, requiring $h < 0.002785$). A step $h = 0.01$ seems small for the slow mode $y_1$ but gives fast-mode Euler multiplier $1 - 1000(0.01) = -9$ and catastrophic exponential blow-up ($|-9|^n \to \infty$).

**Backward Euler** solves the implicit algebraic equation $y_{n+1} = y_n + h\,f(t_{n+1}, y_{n+1})$ at each step. On the linear test equation $y' = \lambda y$ ($z = h\lambda$), this yields

$$
y_{n+1} = \frac{1}{1 - z}\,y_n = R_{\text{BE}}(z)\,y_n, \qquad |R_{\text{BE}}(z)| = \frac{1}{|1 - z|} < 1 \quad \forall\,\operatorname{Re}(z) < 0, \qquad \lim_{\operatorname{Re}(z) \to -\infty} |R_{\text{BE}}(z)| = 0.
$$

Backward Euler is therefore **$A$-stable** (its stability region covers the entire left half-plane $\operatorname{Re}(z) < 0$, imposing no stability ceiling on $h > 0$ for decaying modes $\lambda < 0$) and **$L$-stable** (strongly damping ultra-fast modes as $\operatorname{Re}(z) \to -\infty$). At $y' = -40y$ ($\lambda = -40$) and $h = 0.1$, its multiplier is $\frac{1}{1 + 4} = 0.2$, while the exact multiplier is $e^{-4} \approx 0.0183156$. Stability is not accuracy. The implicit method damps the mode cleanly but can badly misrepresent a transient when $h$ is too large.

An implicit method replaces a stability restriction with an algebraic solve and an accuracy requirement; it does not eliminate work. For nonlinear $f$, each step can require Newton iterations, a Jacobian $\partial f / \partial y$ and a convergence decision. The inner-solver error should be controlled relative to the outer integration tolerance. Returning a step from a failed nonlinear solve makes the ODE error estimate unreliable.

## Events and invariants need their own evidence

An event such as $y(t)$ reaching a threshold can occur between saved output times. Finding it may use dense-output interpolation and a root solve. A coarse output table does not locate the crossing exactly. Specify event direction and whether the event terminates integration. Multiple crossings inside one large step can be missed by simple sign-change logic.

For a linear two-compartment transfer system

$$
a' = -k a, \qquad b' = k a \implies \frac{d}{dt}(a + b) = -k a + k a = 0 \implies a(t) + b(t) = a(0) + b(0),
$$

the exact total $a + b$ is conserved. Check that total as a diagnostic, but note that any linear multistep or Runge–Kutta method automatically preserves linear invariants while potentially predicting a poor time course for $a(t)$ and $b(t)$ individually. Conservation, positivity, residual checks and refinement address different failure modes. A projection that forces a total after each step can hide a sign or indexing error unless its purpose is stated.

## Build a local verification study

Use $y' = -3y$, $y(0) = 2$ and final time $t_f = 1$ as a separate rehearsal. Compare Euler, Heun and backward Euler on several fixed grids against $2e^{-3}$. For each method, show the maximum grid error, endpoint error, evaluation count and whether states remain nonnegative. An error table should retain the same final time and initial condition across refinements.

Then use the two-mode stiff system with both initial states equal to $1$. Compare a step that is adequate for the slow mode with the fast-mode stability limit $h < 0.002$. Explain why a solver can take many tiny explicit steps after the fast state appears small: stability is a property of perturbation amplification $|R(h\lambda_2)|$, not only the displayed state magnitude $|y_2|$. A production adaptive solver's performance depends on tolerances, formulation and implementation, so do not infer a universal speed ranking from one tiny test.

## Reporting and limits

Record solver/method, software version, tolerances, time span, initial values, output grid, events, rejected steps if available and termination status. Report model units and parameters. Verify with a closed-form solution, an independent method or a justified refinement study. Reusing the same implementation with different plotting settings is not an independent numerical check.

The [MIT OCW 2.086 Fall 2014 calendar](https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/pages/calendar/) includes numerical ODEs and stiff/nonstiff software choices. This original reading develops scalar/two-mode examples, not a full adaptive-library implementation or a general stability proof. All prose, calculations and tasks are original CC BY 4.0 material with AI assistance. No MIT assessment or software was imported; qualified review and measured workload remain open.
