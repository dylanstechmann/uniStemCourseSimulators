# System Properties and Impulse Representation: Linearity, Time-Invariance, Causality, and Eigenfunctions

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical-device claims.

## 1. Formal Definitions of Core System Properties

A continuous-time or discrete-time system $\mathcal{T}$ maps an input signal $x$ to an output signal $y = \mathcal{T}\{x\}$. Determining whether $\mathcal{T}$ permits analytical transform methods depends on five structural properties:

- **Memorylessness (Staticness):** Output $y(t_0)$ depends only on $x(t_0)$ at the exact same instant $t_0$ (no delays, derivatives, or integrals).
- **Causality:** Output $y(t_0)$ depends only on $x(\tau)$ for $\tau \le t_0$ (in DT, $n \le n_0$). Any dependence on future values ($x(2t)$ for $t > 0$, or $x[n+1]$) renders a real-time system non-causal.
- **Linearity (Superposition):** For arbitrary inputs $x_1, x_2$ and complex scalars $\alpha, \beta \in \mathbb{C}$, $\mathcal{T}\{\alpha x_1 + \beta x_2\} = \alpha \mathcal{T}\{x_1\} + \beta \mathcal{T}\{x_2\}$. Linearity immediately implies zero-input produces zero-output ($\mathcal{T}\{0\} = 0$); thus, affine offsets $y(t) = 2x(t) + 3$ or nonzero initial conditions in difference/differential equations violate pure input–output linearity unless treated via zero-input/zero-state decomposition.
- **Time-Invariance (Shift-Invariance):** If $y(t) = \mathcal{T}\{x(t)\}$, then shifting the input produces the identical shift in output: $\mathcal{T}\{x(t - t_0)\} = y(t - t_0)$ for every $t_0 \in \mathbb{R}$. Time-varying coefficients such as $t\,x(t)$ or time-scaling elements $x(2t)$ break time-invariance.
- **Invertibility:** Distinct inputs produce distinct outputs, ensuring an inverse operator $\mathcal{T}^{-1}$ exists such that $\mathcal{T}^{-1}\{\mathcal{T}\{x\}\} = x$.

## 2. Unit Impulse Sifting, Scaling, and Basis Decomposition

The discrete-time unit sample $\delta[n]$ equals $1$ at $n = 0$ and $0$ elsewhere, enabling an exact algebraic decomposition of any sequence:

$$x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k].$$

In continuous time, the Dirac delta $\delta(t)$ acts as a distribution defined by the sifting integral $\int_{-\infty}^{\infty} f(t)\,\delta(t - t_0)\,dt = f(t_0)$ for any test function $f$ continuous at $t_0$. Under an affine argument $a t - b$ with $a \neq 0$, a change of variables yields the scaling identity:

$$\delta(a t - b) = \frac{1}{|a|}\,\delta\!\left(t - \frac{b}{a}\right), \qquad \int_{t_1}^{t_2} f(t)\,\delta(a t - b)\,dt = \frac{1}{|a|}\,f\!\left(\frac{b}{a}\right) \quad \text{if } \frac{b}{a} \in (t_1, t_2).$$

Moreover, the unit step $u(t)$ and $\delta(t)$ satisfy $\frac{du(t)}{dt} = \delta(t)$ in the distributional sense, so piecewise-smooth signals differentiate into ordinary derivatives plus weighted impulses at jump discontinuities.

## 3. Complex Exponentials as Eigenfunctions of LTI Systems

When a system is both linear and time-invariant (LTI), driving it with an eternal complex exponential $x(t) = e^{s t}$ (or $x[n] = z^n$) produces a scaled copy of the identical exponential whenever the system integral/sum converges:

$$y(t) = H(s)\,e^{s t}, \qquad H(s) = \int_{-\infty}^{\infty} h(\tau)\,e^{-s\tau}\,d\tau.$$

Here $H(s)$ is the complex **eigenvalue** (system function) associated with eigenfunction $e^{s t}$. Evaluating $s = j\omega$ yields the frequency response $H(j\omega) = |H(j\omega)| e^{j\angle H(j\omega)}$, which scales sinusoidal amplitude by $|H(j\omega)|$ and shifts phase by $\angle H(j\omega)$ without creating new frequencies.

## 4. First-Principles Derivation

### A. Formal Operator Proofs for the Five System Properties

Let $\mathcal{S}_{t_0}$ denote the shift operator $(\mathcal{S}_{t_0} x)(t) = x(t - t_0)$, and let $\mathcal{P}_{(-\infty, t_0]}$ denote the causal truncation projection $(\mathcal{P}_{(-\infty, t_0]} x)(t) = x(t)$ for $t \le t_0$ and $0$ for $t > t_0$.

1. **Linearity ($\mathcal{T}\{0\} = 0$ and Additivity vs. Homogeneity):** Setting $\alpha = \beta = 0$ in superposition proves $\mathcal{T}\{0\} = 0\,\mathcal{T}\{x_1\} = 0$, giving a rapid falsification test: $y(t) = 3 x(t) + 2$ fails immediately because $\mathcal{T}\{0\} = 2 \ne 0$. Furthermore, additivity alone does not imply complex homogeneity: for $\mathcal{T}\{x\} = \mathrm{Re}\{x\}$, $\mathcal{T}\{x_1 + x_2\} = \mathcal{T}\{x_1\} + \mathcal{T}\{x_2\}$, yet with complex scalar $\alpha = j$ and real $x \ne 0$, $\mathcal{T}\{j x\} = 0 \ne j\,\mathcal{T}\{x\}$. Thus linearity over $\mathbb{C}$ requires checking both additivity and complex scalar homogeneity.
2. **Time-Invariance as Operator Commutation:** A system is time-invariant if and only if it commutes with every shift operator:
   $$\mathcal{T} \mathcal{S}_{t_0} = \mathcal{S}_{t_0} \mathcal{T} \qquad \forall\, t_0 \in \mathbb{R}.$$
   To falsify time-invariance on a time-compressor $(\mathcal{T} x)(t) = x(2 t)$, compute both sides directly:
   $$(\mathcal{T} \mathcal{S}_{t_0} x)(t) = (\mathcal{S}_{t_0} x)(2t) = x(2t - t_0), \qquad (\mathcal{S}_{t_0} \mathcal{T} x)(t) = (\mathcal{T} x)(t - t_0) = x(2t - 2t_0).$$
   Since $x(2t - t_0) \ne x(2t - 2t_0)$ for general $x$ and $t_0 \ne 0$, time compression is strictly **time-varying**.
3. **Causality and Memorylessness via Indistinguishable Histories:** $\mathcal{T}$ is **causal** if and only if for every $t_0$ and pair $x_1, x_2$,
   $$\mathcal{P}_{(-\infty, t_0]} x_1 = \mathcal{P}_{(-\infty, t_0]} x_2 \implies (\mathcal{T} x_1)(t_0) = (\mathcal{T} x_2)(t_0).$$
   For a **linear** system, linearity converts this into the single-input criterion: $x(\tau) = 0\;\forall\tau \le t_0 \implies y(t_0) = 0$ (initial rest). **Memorylessness** strengthens causality to single-point dependence: $x_1(t_0) = x_2(t_0) \implies y_1(t_0) = y_2(t_0)$. Every memoryless system is causal, whereas a pure delay $y(t) = x(t - 1)$ is causal with memory.
4. **Invertibility and Linear Nullspace:** A general operator $\mathcal{T}$ is invertible iff it is injective ($\mathcal{T}\{x_1\} = \mathcal{T}\{x_2\} \implies x_1 = x_2$). For a **linear** operator, $\mathcal{T}\{x_1\} = \mathcal{T}\{x_2\} \iff \mathcal{T}\{x_1 - x_2\} = 0$, proving invertibility is equivalent to a trivial nullspace $\ker(\mathcal{T}) = \{0\}$. For example, the differentiator $y(t) = dx/dt$ is non-invertible because every nonzero constant $x(t) = C$ lies in $\ker(\mathcal{T})$, whereas the causal accumulator $y[n] = \sum_{k=-\infty}^{n} x[k]$ is invertible with inverse $x[n] = y[n] - y[n - 1]$.

### B. Distributional Proof of Dirac Scaling and Piecewise Differentiation

Because $\delta(t)$ is a continuous linear functional acting on smooth compactly supported test functions $\phi(t)$, defining $\delta(a t - b)$ requires evaluating its pairing with $\phi(t)$ via substitution $u = a t - b$ ($t = (u + b)/a$, $dt = du / a$). Two sign cases arise:

- If $a > 0$: as $t$ runs from $-\infty$ to $+\infty$, $u$ runs from $-\infty$ to $+\infty$:
  $$\int_{-\infty}^{\infty} \phi(t)\,\delta(a t - b)\,dt = \int_{-\infty}^{\infty} \phi\!\left(\frac{u + b}{a}\right)\delta(u)\,\frac{du}{a} = \frac{1}{a}\,\phi\!\left(\frac{b}{a}\right).$$
- If $a < 0$: as $t$ runs from $-\infty$ to $+\infty$, $u$ runs from $+\infty$ to $-\infty$, reversing limits and flipping the sign of $1/a$ to $-1/a = 1/|a|$:
  $$\int_{-\infty}^{\infty} \phi(t)\,\delta(a t - b)\,dt = \int_{+\infty}^{-\infty} \phi\!\left(\frac{u + b}{a}\right)\delta(u)\,\frac{du}{a} = \int_{-\infty}^{\infty} \phi\!\left(\frac{u + b}{a}\right)\delta(u)\,\frac{du}{-a} = \frac{1}{|a|}\,\phi\!\left(\frac{b}{a}\right).$$

Both cases unify into $\delta(a t - b) = \frac{1}{|a|}\delta(t - b/a)$ (in particular, $\delta(-t) = \delta(t)$ is even). Similarly, integration by parts defines the distributional derivative $\langle g', \phi \rangle = -\langle g, \phi' \rangle$. For a piecewise-smooth signal $g(t) = f(t)\,u(t - t_0)$ with smooth $f$:

$$\langle g', \phi \rangle = -\int_{t_0}^{\infty} f(t)\,\phi'(t)\,dt = -\Big[f(t)\phi(t)\Big]_{t_0}^{\infty} + \int_{t_0}^{\infty} f'(t)\,\phi(t)\,dt = f(t_0)\phi(t_0) + \int_{t_0}^{\infty} f'(t)\,\phi(t)\,dt.$$

Recognizing $f(t_0)\phi(t_0) = \langle f(t_0)\delta(t - t_0), \phi \rangle$ proves the jump-derivative identity:

$$\frac{d}{dt}\!\left\{f(t)\,u(t - t_0)\right\} = f'(t)\,u(t - t_0) + f(t_0)\,\delta(t - t_0).$$

### C. Pure Operator Proof That $e^{s t}$ Is an Eigenfunction of Every LTI System

Remarkably, complex exponentials are eigenfunctions of **every** LTI operator as a direct algebraic consequence of linearity and time-invariance alone, even before introducing convolution! Let $e_s(t) = e^{s t}$ for fixed $s \in \mathbb{C}$, and let $y(t) = (\mathcal{T} e_s)(t)$ assuming $e_s$ lies in the convergence domain of $\mathcal{T}$. Observe that shifting $e_s$ by any real $\tau$ multiplies it by a complex scalar:

$$(\mathcal{S}_\tau e_s)(t) = e^{s(t - \tau)} = e^{-s\tau}\,e_s(t).$$

Now apply $\mathcal{T}$ to both sides, invoking **time-invariance** ($\mathcal{T}\mathcal{S}_\tau = \mathcal{S}_\tau\mathcal{T}$) on the left and **linearity** on the right:

$$y(t - \tau) = (\mathcal{S}_\tau \mathcal{T} e_s)(t) = (\mathcal{T} \mathcal{S}_\tau e_s)(t) = \mathcal{T}\{e^{-s\tau} e_s\}(t) = e^{-s\tau}\,(\mathcal{T} e_s)(t) = e^{-s\tau}\,y(t).$$

This identity holds for every $t, \tau \in \mathbb{R}$. Setting $t = 0$ yields $y(-\tau) = y(0)\,e^{-s\tau}$; substituting $t' = -\tau$ proves:

$$y(t') = y(0)\,e^{s t'} = H(s)\,e^{s t'},$$

where the scalar eigenvalue $H(s) \triangleq y(0)$ depends only on $s$ and the system $\mathcal{T}$, not on time $t'$. Evaluating $y(0) = \int_{-\infty}^{\infty} h(\tau)\,e^{s(0 - \tau)}\,d\tau$ identifies $H(s)$ explicitly as the bilateral Laplace integral of the impulse response. The identical proof in discrete time uses $(\mathcal{S}_k z^n) = z^{-k} z^n$ to prove $\mathcal{T}\{z^n\} = H(z)\,z^n$ with $H(z) = \sum_{k=-\infty}^{\infty} h[k]\,z^{-k}$.

## 5. Quantitative Scaling & Regime Comparison

| System Operator Class | Test Criterion | Eigenfunction / Spectral Behavior | Representative Failure Example |
| --- | --- | --- | --- |
| Memoryless linear gain $y(t) = K x(t)$ | $y(t_0)$ uses only $x(t_0)$; $K$ constant | $H(s) = K$ flat across all $s \in \mathbb{C}$ | Clipping limiter $y = \mathrm{sat}(K x)$ breaks linearity |
| Causal LTI operator $\mathcal{T}\mathcal{S}_\tau = \mathcal{S}_\tau\mathcal{T}$ | Superposition, shift commutation, $h(t) = 0$ ($t < 0$) | $e^{s t} \mapsto H(s) e^{s t}$ inside ROC | Nonzero initial state $y(0^-) \ne 0$ breaks $\mathcal{T}\{0\} = 0$ |
| Linear time-varying (LTV) modulator | $y(t) = x(t)\cos(\omega_c t)$ | Generates frequency sidebands $\omega \pm \omega_c$ | $e^{j\omega t}$ is no longer an eigenfunction |
| Nonlinear memoryless polynomial | $y(t) = a_1 x(t) + a_2 x^2(t) + a_3 x^3(t)$ | Creates harmonic ($2\omega, 3\omega$) and IM products | Fails superposition; amplitude-dependent gain |
| Non-invertible linear operator | $\ker(\mathcal{T}) \ne \{0\}$ | Zero eigenvalue $H(s_0) = 0$ annihilates $e^{s_0 t}$ | Ideal differentiator annihilates DC ($H(0) = 0$) |

## 6. Worked Example: Sifting Integral, Causality Test, and Complex Eigenfunction

Consider three diagnostic operations:

1. **Scaled Sifting Integral:** Evaluate $I = \int_{-1}^{4} (4 t^2 - 2 t + 5)\,\delta(2 t - 2)\,dt$.
   The impulse occurs at $2t - 2 = 0 \implies t_0 = 1 \in (-1, 4)$ with scaling factor $1/|2| = 0.5$:
   $$I = \frac{1}{2}\left(4(1)^2 - 2(1) + 5\right) = \frac{7}{2} = 3.5.$$
2. **Causality and Time-Invariance Diagnostic:** Let $y(t) = \int_{-\infty}^{3t} e^{-(3t - \tau)} x(\tau)\,d\tau$. At $t = 1$, $y(1)$ integrates $x(\tau)$ up to $\tau = 3 > 1$, so future input values enter the output and the system is **non-causal**; shifting $x(t) \mapsto x(t - t_0)$ shifts the upper limit to $3t - t_0 \neq 3(t - t_0)$, so it is also **time-varying**, though still **linear**.
3. **LTI Eigenfunction Response (Imaginary and General Complex $s$):**
   - For $h(t) = 10 e^{-6 t} u(t)$ and $x(t) = e^{j 8 t}$, $H(j8) = \frac{10}{6 + j8}$ gives $|H(j8)| = \frac{10}{\sqrt{6^2 + 8^2}} = 1.0$.
   - For $h(t) = 25 e^{-4 t} u(t)$ driven by the decaying complex exponential $x(t) = e^{(-1 + j4)t}$ ($\mathrm{Re}(s) = -1 > -4$, so the eigenvalue integral converges),
     $$H(-1 + j4) = \int_0^\infty 25 e^{-(3 + j4)\tau}\,d\tau = \frac{25}{3 + j4}, \qquad |H(-1 + j4)| = \frac{25}{5} = 5.0.$$
     At $t = 0.5\text{ s}$, the output magnitude is $|y(0.5)| = |H(-1 + j4)|\,|e^{(-1 + j4)(0.5)}| = 5.0 e^{-0.5} \approx 3.0327$.

## 7. Model Breakdown & Practical Signal-Chain Confounders

1. **Finite-duration switch-on transients vs. eternal eigenfunctions:** Real sinusoids turn on at $t = 0$ ($x(t) = \cos(\omega_0 t) u(t)$), not $t = -\infty$; the actual output equals steady-state $|H(j\omega_0)|\cos(\omega_0 t + \angle H(j\omega_0))$ **plus** natural pole transients that decay over roughly $5\tau_{\max}$ time constants.
2. **Small-signal linearization limits and intermodulation distortion:** Physical amplifiers, mixers, and transducers are only approximately linear over a bounded dynamic range; beyond the $1\text{ dB}$ compression point, cubic nonlinearity produces third-order intermodulation ($2\omega_1 - \omega_2$) inside the passband that linear $H(j\omega)$ cannot predict.
3. **Thermal drift and parameter aging:** Component values ($R, C$, op-amp gain-bandwidth) drift slowly with temperature and supply voltage, violating strict time-invariance over long measurements (quasi-LTI modeling requires drift timescales much slower than system settling time).
4. **Undefined products of distributions and finite impulse pulse widths:** Products like $\delta(t) u(t)$ are mathematically ill-posed without regularization; physical impulse tests inject short finite-width pulses of width $\Delta \ll 1 / f_{\text{BW}}$, which attenuate test energy above $1/\Delta$ by $\mathrm{sinc}(f\Delta)$.

All operators and worked models here are original synthetic teaching examples and provide no hardware qualification, RF regulatory compliance, or clinical diagnostic device claims.
