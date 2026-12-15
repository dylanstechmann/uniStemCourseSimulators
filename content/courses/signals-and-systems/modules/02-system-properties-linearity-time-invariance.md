# System Properties and Impulse Representation: Linearity, Time-Invariance, Causality, and Eigenfunctions

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical-device claims.

## 1. Formal Definitions of Core System Properties

A continuous-time or discrete-time system $\mathcal{T}$ maps an input signal $x$ to an output signal $y = \mathcal{T}\{x\}$. Determining whether $\mathcal{T}$ permits analytical transform methods depends on five structural properties:

- **Memorylessness:** Output $y(t_0)$ depends only on $x(t_0)$ at the exact same instant $t_0$ (no delays, derivatives, or integrals).
- **Causality:** Output $y(t_0)$ depends only on $x(\tau)$ for $\tau \le t_0$ (in DT, $n \le n_0$). Any dependence on future values ($x(2t)$ for $t > 0$, or $x[n+1]$) renders a real-time system non-causal.
- **Linearity (Superposition):** For arbitrary inputs $x_1, x_2$ and complex scalars $\alpha, \beta$, $\mathcal{T}\{\alpha x_1 + \beta x_2\} = \alpha \mathcal{T}\{x_1\} + \beta \mathcal{T}\{x_2\}$. Linearity immediately implies zero-input produces zero-output ($\mathcal{T}\{0\} = 0$); thus, affine offsets $y(t) = 2x(t) + 3$ or nonzero initial conditions in difference/differential equations violate pure input–output linearity unless treated via zero-input/zero-state decomposition.
- **Time-Invariance (Shift-Invariance):** If $y(t) = \mathcal{T}\{x(t)\}$, then shifting the input produces the identical shift in output: $\mathcal{T}\{x(t - t_0)\} = y(t - t_0)$ for every $t_0$. Time-varying coefficients such as $t\,x(t)$ or time-scaling elements $x(2t)$ break time-invariance.
- **Invertibility:** Distinct inputs produce distinct outputs, ensuring an inverse operator $\mathcal{T}^{-1}$ exists such that $\mathcal{T}^{-1}\{\mathcal{T}\{x\}\} = x$.

## 2. Unit Impulse Sifting, Scaling, and Basis Decomposition

The discrete-time unit sample $\delta[n]$ equals $1$ at $n = 0$ and $0$ elsewhere, enabling an exact algebraic decomposition of any sequence:

$$x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k].$$

In continuous time, the Dirac delta $\delta(t)$ acts as a distribution defined by the sifting integral $\int_{-\infty}^{\infty} f(t)\,\delta(t - t_0)\,dt = f(t_0)$ for any function $f$ continuous at $t_0$. Under an affine argument $a t - b$ with $a \neq 0$, a change of variables $u = a t - b$ yields the scaling identity:

$$\delta(a t - b) = \frac{1}{|a|}\,\delta\left(t - \frac{b}{a}\right), \qquad \int_{t_1}^{t_2} f(t)\,\delta(a t - b)\,dt = \frac{1}{|a|}\,f\!\left(\frac{b}{a}\right) \quad \text{if } \frac{b}{a} \in (t_1, t_2).$$

Moreover, the unit step $u(t)$ and $\delta(t)$ satisfy $\frac{du(t)}{dt} = \delta(t)$ in the distributional sense, so piecewise-smooth signals differentiate into ordinary derivatives plus weighted impulses at jump discontinuities.

## 3. Complex Exponentials as Eigenfunctions of LTI Systems

When a system is both linear and time-invariant (LTI), driving it with an eternal complex exponential $x(t) = e^{s t}$ (or $x[n] = z^n$) produces a scaled copy of the identical exponential whenever the system integral/sum converges:

$$y(t) = \int_{-\infty}^{\infty} h(\tau)\,e^{s(t - \tau)}\,d\tau = \left[\int_{-\infty}^{\infty} h(\tau)\,e^{-s\tau}\,d\tau\right] e^{s t} = H(s)\,e^{s t}.$$

Here $H(s)$ is the complex **eigenvalue** (system function) associated with eigenfunction $e^{s t}$. Evaluating $s = j\omega$ yields the frequency response $H(j\omega) = |H(j\omega)| e^{j\angle H(j\omega)}$, which scales sinusoidal amplitude by $|H(j\omega)|$ and shifts phase by $\angle H(j\omega)$ without creating new frequencies.

## 4. Worked Example: Sifting Integral, Causality Test, and Eigenfunction Gain

Consider three diagnostic operations:

1. **Scaled Sifting Integral:** Evaluate $I = \int_{-1}^{4} (4 t^2 - 2 t + 5)\,\delta(2 t - 2)\,dt$.
   The impulse occurs at $2t - 2 = 0 \implies t_0 = 1 \in (-1, 4)$ with scaling factor $1/|2| = 0.5$:
   $$I = \frac{1}{2}\left(4(1)^2 - 2(1) + 5\right) = \frac{7}{2} = 3.5.$$
2. **Causality and Time-Invariance Diagnostic:** Let $y(t) = \int_{-\infty}^{3t} e^{-(3t - \tau)} x(\tau)\,d\tau$. At $t = 1$, $y(1)$ integrates $x(\tau)$ up to $\tau = 3 > 1$, so future input values enter the output and the system is **non-causal**; shifting $x(t) \mapsto x(t - t_0)$ shifts the upper limit to $3t - t_0 \neq 3(t - t_0)$, so it is also **time-varying**, though still **linear**.
3. **LTI Eigenfunction Response:** Let $h(t) = 10 e^{-6 t} u(t)$ and $x(t) = e^{j 8 t}$. Then
   $$H(j8) = \int_0^\infty 10 e^{-(6 + j8)\tau}\,d\tau = \frac{10}{6 + j8}, \qquad |H(j8)| = \frac{10}{\sqrt{6^2 + 8^2}} = \frac{10}{10} = 1.0.$$

## 5. Model Assumptions and Scope Boundaries

Distributional identities assume test functions are continuous at impulse locations; products of distributions such as $\delta(t)u(t)$ are undefined without additional regularization. Eigenfunction scaling $y(t) = H(j\omega)e^{j\omega t}$ applies to eternal sinusoids in steady state; causal inputs starting at $t=0$ exhibit transient modes governed by system poles before settling to sinusoidal steady state.
