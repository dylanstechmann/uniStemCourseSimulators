# Stiff equations and implicit methods: stability limits of explicit Euler and the Michaelis–Menten depletion time

Biological and chemical systems often combine processes that operate on vastly different time scales: a binding equilibrium that settles in a fraction of a second alongside a metabolic drain that takes hours. An ODE system containing widely separated decay rates is called **stiff**. Advancing it with explicit Euler forces the step size to obey the fastest process—even long after that fast transient has died out and only the slow dynamics remain—and exceeding the stability bound does not merely reduce accuracy: it triggers sign-flipping oscillations or blowup, including physically impossible negative concentrations. Implicit methods remove that stability ceiling. This lesson derives the explicit and implicit amplification factors on the linear test equation, quantifies stiffness from matrix eigenvalues, and solves a nonlinear Michaelis–Menten depletion exactly as a verification benchmark. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the stability and positivity limits of explicit Euler and the amplification factors of explicit and implicit Euler for a decay equation.
2. Measure the stiffness of a linear system from its eigenvalues and estimate the number of steps a stable explicit method needs.
3. Solve a Michaelis–Menten depletion for the time to reach a concentration, and use it to judge a numerical result.

## The test equation

The linear decay equation $y' = -\lambda y$ ($\lambda > 0$) has exact solution $y(t) = y_0 e^{-\lambda t}$, which multiplies the state by $e^{-\lambda h}$ over each step of size $h > 0$. Comparing **explicit (forward) Euler** and **implicit (backward) Euler** reveals the core stability contrast:

$$
\begin{aligned}
\text{Explicit Euler:} \quad y_{n+1} &= y_n + h(-\lambda y_n) = (1 - \lambda h)\,y_n, & g_{\mathrm{exp}}(h) &= 1 - \lambda h, \\
\text{Implicit Euler:} \quad y_{n+1} &= y_n + h(-\lambda y_{n+1}) \implies y_{n+1} = \frac{1}{1 + \lambda h}\,y_n, & g_{\mathrm{imp}}(h) &= \frac{1}{1 + \lambda h}.
\end{aligned}
$$

For explicit Euler, numerical iterates decay in magnitude only when $|1 - \lambda h| < 1$ and remain nonnegative and monotone only when $1 - \lambda h \ge 0$:

$$
\text{Stability limit:} \quad h < \frac{2}{\lambda},
\qquad
\text{Positivity limit:} \quad h \le \frac{1}{\lambda} \quad \left(\text{strict positivity: } h < \frac{1}{\lambda}\right).
$$

At equality $h = 1/\lambda$, the first step lands exactly at zero. By contrast, implicit Euler satisfies $0 < \frac{1}{1 + \lambda h} < 1$ for every $h > 0$, making it unconditionally stable and positivity-preserving on this decay equation—though still only first-order accurate ($O(h)$) in step size.

**Synthetic fast process:** $\lambda = 50\,\mathrm{h}^{-1}$. The explicit bounds are $h < \frac{2}{50} = 0.04\,\mathrm{h}$ (stability) and $h \le \frac{1}{50} = 0.02\,\mathrm{h}$ (positivity). Choosing an overly large step $h = 0.05\,\mathrm{h}$ yields $\lambda h = 2.5$:

$$
\begin{aligned}
g_{\mathrm{exp}} &= 1 - 50 \times 0.05 = -1.50 \quad (|g_{\mathrm{exp}}| = 1.5 > 1) \implies y_k:\; 1,\; -1.5,\; 2.25,\; -3.38, \\
g_{\mathrm{imp}} &= \frac{1}{1 + 50 \times 0.05} = \frac{1}{3.5} \approx 0.2857 \implies y_k:\; 1.0000,\; 0.2857,\; 0.0816,\; 0.0233, \\
g_{\mathrm{exact}} &= e^{-2.5} \approx 0.0821.
\end{aligned}
$$

Explicit Euler alternates sign and diverges, whereas implicit Euler stays smooth and positive—though $0.2857$ still differs substantially from the exact multiplier $0.0821$, illustrating that unconditional stability does not guarantee accuracy at coarse steps.

## Stiffness

For a linear system $\mathbf{y}' = A\mathbf{y}$ with real negative eigenvalues $\lambda_n \le \dots \le \lambda_1 < 0$, explicit Euler's stability is governed by the fastest (most negative) eigenvalue $\lambda_{\mathrm{fast}}$, while the time horizon of interest is governed by the slowest eigenvalue $\lambda_{\mathrm{slow}}$. Their magnitude ratio defines the **stiffness ratio**:

$$
S = \frac{|\lambda_{\mathrm{fast}}|}{|\lambda_{\mathrm{slow}}|}.
$$

(When eigenvalues are complex, enforce the general stability disc $|1 + h\lambda_k| < 1$ for every mode $k$ rather than the real-eigenvalue formula.)

**Synthetic two-compartment model:** a drug exchanges reversibly between two compartments at rate $k_f = 25\,\mathrm{h}^{-1}$ in each direction and is eliminated from the first compartment at rate $k_e = 0.1\,\mathrm{h}^{-1}$:

$$
\frac{d}{dt}\begin{bmatrix}y_1 \\ y_2\end{bmatrix}
= \begin{bmatrix}-(k_f + k_e) & k_f \\ k_f & -k_f\end{bmatrix}\begin{bmatrix}y_1 \\ y_2\end{bmatrix}
= \begin{bmatrix}-25.1 & 25 \\ 25 & -25\end{bmatrix}\begin{bmatrix}y_1 \\ y_2\end{bmatrix}.
$$

The trace is $-(2k_f + k_e) = -50.1\,\mathrm{h}^{-1}$ and the determinant is $k_f k_e = 2.5\,\mathrm{h}^{-2}$, giving the characteristic quadratic

$$
\begin{aligned}
\lambda^2 + 50.1\lambda + 2.5 &= 0 \implies \lambda = \frac{-50.1 \pm \sqrt{50.1^2 - 10}}{2}, \\
\lambda_{\mathrm{slow}} &\approx -0.04995\,\mathrm{h}^{-1}, \qquad \lambda_{\mathrm{fast}} \approx -50.050\,\mathrm{h}^{-1}, \\
S &= \left|\frac{-50.050}{-0.04995}\right| \approx 1002.
\end{aligned}
$$

The fast mode ($\tau_{\mathrm{fast}} \approx 0.02\,\mathrm{h}$) decays away within roughly $0.1\,\mathrm{h}$, leaving the slow elimination mode ($\tau_{\mathrm{slow}} \approx 20\,\mathrm{h}$). Nevertheless, explicit Euler must maintain

$$
h < \frac{2}{|\lambda_{\mathrm{fast}}|} = \frac{2}{50.050} \approx 0.03996 \approx 0.0400\,\mathrm{h}
$$

across the entire $10\,\mathrm{h}$ simulation: at least $N = \lfloor 10 / (2/|\lambda_{\mathrm{fast}}|) \rfloor + 1 = 251$ equal steps (rounding the bound to $0.04\,\mathrm{h}$ and taking $250$ steps yields $1 + 0.04\,\lambda_{\mathrm{fast}} \approx -1.002 < -1$, which is unstable), compared with just $20$ steps for implicit Euler at $h = 0.5\,\mathrm{h}$. For two equations the extra work is minor; for hundreds of coupled chemical reactions it becomes prohibitive.

## Michaelis–Menten depletion

A substrate $S(t)$ consumed by an enzyme follows the nonlinear saturating rate law

$$
\frac{dS}{dt} = -\frac{V_{\max} S}{K_m + S}, \qquad S(0) = S_0.
$$

Separating variables and integrating from $S_0$ to $S$ yields the exact closed-form implicit time relation:

$$
\begin{aligned}
\int_{S_0}^{S} \left(\frac{K_m}{u} + 1\right)du &= -\int_0^t V_{\max}\,d\tau, \\
K_m\ln\!\left(\frac{S_0}{S}\right) + (S_0 - S) &= V_{\max}\,t.
\end{aligned}
$$

**Synthetic values:** $V_{\max} = 2.0\,\mathrm{mM/h}$, $K_m = 0.5\,\mathrm{mM}$, and $S_0 = 5\,\mathrm{mM}$. Evaluating the initial depletion rate and the exact time to fall to $S = 0.5\,\mathrm{mM}$ gives

$$
\begin{aligned}
\left|\frac{dS}{dt}\right|_{t=0} &= \frac{V_{\max} S_0}{K_m + S_0} = \frac{2.0 \times 5}{0.5 + 5} \approx 1.818\,\mathrm{mM/h}, \\
t(S = 0.5\,\mathrm{mM}) &= \frac{0.5\ln(5/0.5) + (5 - 0.5)}{2.0} = \frac{0.5\ln(10) + 4.5}{2.0} \approx 2.826\,\mathrm{h}.
\end{aligned}
$$

The initial rate sits close to $V_{\max}$ because the enzyme is nearly saturated, and the exact depletion time $2.826\,\mathrm{h}$ provides a sharp benchmark for verifying any numerical solver.

Explicit Euler can drive $S$ negative if $h$ exceeds the local linear positivity limit near $S = 0$. As $S \to 0^+$, the rate law linearizes to $\frac{dS}{dt} \approx -\frac{V_{\max}}{K_m} S$ with effective decay rate $\lambda = \frac{V_{\max}}{K_m} = \frac{2.0}{0.5} = 4\,\mathrm{h}^{-1}$, giving the positivity bound

$$
h \le \frac{K_m}{V_{\max}} = \frac{0.5}{2.0} = 0.25\,\mathrm{h}.
$$

Taking an oversized explicit Euler step of $h = 3\,\mathrm{h}$ from $S = 0.5\,\mathrm{mM}$ produces an impossible negative concentration:

$$
S_{\mathrm{next}} = 0.5 - 3 \times \frac{2.0 \times 0.5}{0.5 + 0.5} = 0.5 - 3.0 = -2.5\,\mathrm{mM}.
$$

Note also that the quasi-steady-state approximation underlying the Michaelis–Menten rate law holds only when total enzyme concentration $E_T$ is small compared with $K_m + S_0$; for $E_T = 0.01\,\mathrm{mM}$, the ratio is $\frac{0.01}{0.5 + 5} \approx 0.0018 \ll 1$.

## Common mistakes

- Choosing the step from the accuracy needed for the slow process and ignoring the fast one's stability limit.
- Treating a stable-looking explicit solution as accurate; a step between $1/\lambda$ and $2/\lambda$ is stable but oscillates in sign.
- Applying implicit Euler to a nonlinear equation without solving the implicit algebraic equation (which requires an iteration such as Newton's method).
- Assuming that an implicit method is accurate for any step; unconditional stability does not mean high accuracy.
- Reading a negative concentration as a rounding error instead of a step-size or model failure.
- Using the Michaelis–Menten rate law outside the regime where the enzyme is much less abundant than $K_m + S_0$.

## Worked example

**Problem.** For $y' = -20y$ with $h = 0.08\,\mathrm{h}$, find the explicit stability and positivity limits, the explicit and implicit amplification factors, and the exact step factor. Then find the time for a substrate with $V_{\max} = 1.5\,\mathrm{mM/h}$, $K_m = 0.8\,\mathrm{mM}$, and $S_0 = 4\,\mathrm{mM}$ to fall to $0.4\,\mathrm{mM}$.

**Step 1: limits.**

$$
h_{\mathrm{stab}} = \frac{2}{20} = 0.10\,\mathrm{h},
\qquad
h_{\mathrm{pos}} = \frac{1}{20} = 0.05\,\mathrm{h}.
$$

**Step 2: amplification factors ($\lambda h = 20 \times 0.08 = 1.6$).**

$$
\begin{aligned}
g_{\mathrm{exp}} &= 1 - 1.6 = -0.6 \quad (|-0.6| < 1:\text{ stable, but sign-flipping since } h > 0.05\,\mathrm{h}), \\
g_{\mathrm{imp}} &= \frac{1}{1 + 1.6} \approx 0.3846, \\
g_{\mathrm{exact}} &= e^{-1.6} \approx 0.2019.
\end{aligned}
$$

**Step 3: Michaelis–Menten depletion time and positivity limit.**

$$
t = \frac{0.8\ln(4/0.4) + (4 - 0.4)}{1.5} = \frac{0.8\ln(10) + 3.6}{1.5} \approx 3.628\,\mathrm{h},
\qquad
h_{\mathrm{pos}} = \frac{K_m}{V_{\max}} = \frac{0.8}{1.5} \approx 0.53\,\mathrm{h}.
$$

## Limits of this lesson

All numbers are synthetic. The lesson treats the linear test equation and one nonlinear rate law; real stiff systems need adaptive implicit solvers, and the stiffness ratio is only a guide. The step-size limits are for explicit Euler, not for higher-order methods, which have different limits.
