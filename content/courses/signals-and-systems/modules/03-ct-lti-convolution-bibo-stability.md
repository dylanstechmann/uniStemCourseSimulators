# Continuous-Time LTI Convolution Integral, Impulse Response, and BIBO Stability

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical claims.

## 1. The Continuous-Time Convolution Integral

An LTI system is completely specified in the time domain by its impulse response $h(t) = \mathcal{T}\{\delta(t)\}$. For any admissible continuous-time input $x(t)$, the zero-state output is given by the convolution integral:

$$y(t) = (x * h)(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau = \int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau.$$

Convolution obeys commutativity ($x * h = h * x$), associativity ($(x * h_1) * h_2 = x * (h_1 * h_2)$), and distributivity over addition ($x * (h_1 + h_2) = x * h_1 + x * h_2$). Associativity implies that two LTI subsystems in cascade behave identically to a single LTI system with equivalent impulse response $h_{\text{eq}}(t) = (h_1 * h_2)(t)$, regardless of cascade order (provided no intermediate nonlinear saturation or impedance loading occurs).

Furthermore, the unit step response $s(t) = (u * h)(t) = \int_{-\infty}^{t} h(\tau)\,d\tau$ integrates the impulse response, so $h(t) = ds(t)/dt$ in the distributional sense. Conversely, if $x \in L^1(\mathbb{R})$ and $h \in L^1(\mathbb{R})$, total output area factors cleanly as $\int_{-\infty}^{\infty} y(t)\,dt = \left(\int_{-\infty}^{\infty} x(t)\,dt\right)\left(\int_{-\infty}^{\infty} h(t)\,dt\right)$.

## 2. Flip-and-Slide Integration Limits for Piecewise Signals

When $x(\tau)$ and $h(t - \tau)$ have finite or one-sided support, integration limits depend on $t$:

- If $x(t) = 0$ for $t < 0$ and $h(t) = 0$ for $t < 0$, then $x(\tau) h(t - \tau)$ can be nonzero only when $\tau \ge 0$ and $t - \tau \ge 0$, collapsing the limits to $\int_0^t x(\tau) h(t - \tau)\,d\tau$ for $t \ge 0$ (and $0$ for $t < 0$).
- If $x(t)$ is supported on $[T_{x1}, T_{x2}]$ and $h(t)$ on $[T_{h1}, T_{h2}]$, then $(x * h)(t)$ is supported on $[T_{x1} + T_{h1}, T_{x2} + T_{h2}]$.

Convolving two rectangular pulses of durations $W_1$ and $W_2$ ($W_1 \ge W_2$) yields a symmetric trapezoid of total duration $W_1 + W_2$, linear ramps of length $W_2$, and a flat plateau of width $W_1 - W_2$ where full overlap occurs.

## 3. Causality and BIBO Stability from $h(t)$

For a CT LTI system, two fundamental physical conditions reduce directly to checks on $h(t)$:

1. **Causality:** An LTI system is causal if and only if $h(t) = 0$ for all $t < 0$.
2. **Bounded-Input Bounded-Output (BIBO) Stability:** Whenever $|x(t)| \le B_x < \infty$ implies $|y(t)| \le B_y < \infty$, the system is BIBO stable if and only if $h(t)$ is absolutely integrable ($h \in L^1(\mathbb{R})$):
   $$\|h\|_{L^1} = \int_{-\infty}^{\infty} |h(t)|\,dt < \infty.$$

Note that an ideal integrator $h(t) = u(t)$ is causal yet fails BIBO stability because $\int_0^\infty 1\,dt = \infty$ (the bounded step input $x(t) = u(t)$ yields the unbounded ramp $y(t) = t\,u(t)$).

## 4. First-Principles Derivation

### A. Sifting Decomposition to the Convolution Integral

Approximate a continuous input $x(t)$ by a staircase sum of narrow unit-area pulses $\delta_\Delta(t) = \frac{1}{\Delta}[u(t) - u(t - \Delta)]$ shifted by integer multiples $k\Delta$:

$$\hat{x}_\Delta(t) = \sum_{k=-\infty}^{\infty} x(k\Delta)\,\delta_\Delta(t - k\Delta)\,\Delta.$$

Let $h_\Delta(t) = \mathcal{T}\{\delta_\Delta(t)\}$ be the LTI system's response to the unit-area pulse $\delta_\Delta(t)$. Applying **linearity** (superposition over $k$) and **time-invariance** ($\mathcal{T}\{\delta_\Delta(t - k\Delta)\} = h_\Delta(t - k\Delta)$) yields:

$$\hat{y}_\Delta(t) = \mathcal{T}\{\hat{x}_\Delta(t)\} = \sum_{k=-\infty}^{\infty} x(k\Delta)\,h_\Delta(t - k\Delta)\,\Delta.$$

Taking the continuum limit $\Delta \to 0^+$ turns $k\Delta \to \tau$, $\Delta \to d\tau$, $\delta_\Delta(t - \tau) \to \delta(t - \tau)$, and $h_\Delta(t - \tau) \to h(t - \tau)$, producing both the sifting identity and the convolution integral simultaneously:

$$x(t) = \int_{-\infty}^{\infty} x(\tau)\,\delta(t - \tau)\,d\tau \implies y(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau.$$

### B. Algebraic Proofs of Commutativity, Associativity, and Differentiation

1. **Commutativity:** Substituting $u = t - \tau$ ($\tau = t - u$, $d\tau = -du$, with reversed limits flipping the minus sign) immediately gives:
   $$(x * h)(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau = \int_{+\infty}^{-\infty} x(t - u)\,h(u)\,(-du) = \int_{-\infty}^{\infty} h(u)\,x(t - u)\,du = (h * x)(t).$$
2. **Associativity (Cascade Equivalence):** For $x, h_1, h_2 \in L^1(\mathbb{R})$, Fubini's theorem justifies swapping integration order because $\iiint |x(\lambda)|\,|h_1(\tau - \lambda)|\,|h_2(t - \tau)|\,d\lambda\,d\tau < \infty$:
   $$((x * h_1) * h_2)(t) = \int_{-\infty}^{\infty} \left\{\int_{-\infty}^{\infty} x(\lambda)\,h_1(\tau - \lambda)\,d\lambda\right\} h_2(t - \tau)\,d\tau.$$
   Substituting $\sigma = \tau - \lambda$ ($d\tau = d\sigma$, $t - \tau = (t - \lambda) - \sigma$) separates $x(\lambda)$ from the inner integral:
   $$((x * h_1) * h_2)(t) = \int_{-\infty}^{\infty} x(\lambda)\left\{\int_{-\infty}^{\infty} h_1(\sigma)\,h_2\!\left((t - \lambda) - \sigma\right) d\sigma\right\} d\lambda = (x * (h_1 * h_2))(t).$$
   Thus any cascade of $L^1$ LTI blocks reduces to $h_{\text{eq}} = h_1 * h_2$ independently of stage ordering.
3. **Area Factorization and Step–Impulse Duality:** Integrating $y(t)$ over $t \in \mathbb{R}$ and applying Fubini with $u = t - \tau$:
   $$\int_{-\infty}^{\infty} y(t)\,dt = \int_{-\infty}^{\infty} x(\tau)\left\{\int_{-\infty}^{\infty} h(t - \tau)\,dt\right\} d\tau = \left(\int_{-\infty}^{\infty} x(\tau)\,d\tau\right)\left(\int_{-\infty}^{\infty} h(u)\,du\right).$$
   Similarly, differentiating $(x * h)(t) = \int x(\tau) h(t - \tau)\,d\tau$ with respect to $t$ yields $y' = x * h' = x' * h$; applying this to $x = u$ ($u' = \delta$) gives $s'(t) = (\delta * h)(t) = h(t)$.

### C. Exact Necessary-and-Sufficient $L^1(\mathbb{R})$ BIBO Stability Proof

**Theorem:** A CT LTI system with impulse response $h(t)$ is BIBO stable if and only if $\|h\|_{L^1} = \int_{-\infty}^{\infty} |h(\tau)|\,d\tau < \infty$. Furthermore, $\|h\|_{L^1}$ is the exact induced $L^\infty \to L^\infty$ peak gain of the system.

**Proof of Sufficiency ($\Leftarrow$):** Assume $\|h\|_{L^1} < \infty$ and let $x(t)$ be any bounded input satisfying $|x(t)| \le B_x$ for all $t \in \mathbb{R}$. By the triangle inequality for integrals:

$$|y(t)| = \left|\int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau\right| \le \int_{-\infty}^{\infty} |h(\tau)|\,|x(t - \tau)|\,d\tau \le B_x \int_{-\infty}^{\infty} |h(\tau)|\,d\tau = B_x \|h\|_{L^1} < \infty.$$

Hence $|y(t)| \le B_y \triangleq B_x \|h\|_{L^1}$ uniformly for all $t$, proving BIBO stability and establishing the upper bound $\sup_t |y(t)| / \|x\|_\infty \le \|h\|_{L^1}$.

**Proof of Necessity ($\Rightarrow$) and Tightness:** Suppose by contradiction that $\int_{-\infty}^{\infty} |h(\tau)|\,d\tau = \infty$ (or, for finite $\|h\|_{L^1}$, seek the exact worst-case input bounded by $|x(t)| \le B_x$). Construct the bounded input signal:

$$x_*(t) = \begin{cases} B_x\,\dfrac{h^*(-t)}{|h(-t)|}, & h(-t) \neq 0, \\[6pt] 0, & h(-t) = 0. \end{cases}$$

For real-valued $h(t)$, this reduces simply to $x_*(t) = B_x\,\mathrm{sgn}\!\left(h(-t)\right)$, which satisfies $|x_*(t)| \le B_x$ everywhere. Evaluating the convolution output at $t = 0$ aligns every sign flip of $x_*(-\tau)$ with $h(\tau)$:

$$y_*(0) = \int_{-\infty}^{\infty} h(\tau)\,x_*(-\tau)\,d\tau = B_x \int_{-\infty}^{\infty} h(\tau)\,\frac{h^*(\tau)}{|h(\tau)|}\,d\tau = B_x \int_{-\infty}^{\infty} |h(\tau)|\,d\tau = B_x \|h\|_{L^1}.$$

If $\|h\|_{L^1} = \infty$, this bounded input drives $|y_*(0)| = \infty$, contradicting BIBO stability. If $\|h\|_{L^1} < \infty$, the construction attains the upper bound identically, proving $\|h\|_{L^1} = \sup_{\|x\|_\infty \le 1} \|x * h\|_\infty$. Notice an essential consequence for **sign-changing** impulse responses (such as underdamped oscillators or high-pass filters): $|H(0)| = \left|\int h(t)\,dt\right|$ can be strictly smaller than $\|h\|_{L^1} = \int |h(t)|\,dt$ because cancellation in the signed integral does not prevent a sign-switched bounded input from producing a much larger peak output.

## 5. Quantitative Scaling & Regime Comparison

| Impulse Response Prototype | Causality | $\|h\|_{L^1}$ Norm | BIBO Status & Peak-Gain Behavior |
| --- | --- | --- | --- |
| Exponential decay $A e^{-\alpha t} u(t)$ ($\alpha > 0$) | Causal | $|A| / \alpha < \infty$ | BIBO stable; monotonic step response, $\|h\|_{L^1} = |H(0)|$ |
| Sign-changing difference $(A e^{-\alpha t} - B e^{-\beta t}) u(t)$ | Causal | $\int_0^\infty |h(t)|\,dt > |H(0)|$ | BIBO stable; overshoot/undershoot makes worst-case peak exceed DC gain |
| Ideal integrator $u(t)$ | Causal | $\infty$ | Unstable; bounded step produces linearly diverging ramp |
| Ideal sinc low-pass $\frac{\sin(W t)}{\pi t}$ | Non-causal | $\infty$ ($\sum 1/n$ harmonic tail) | Not BIBO stable despite finite $L^2$ energy ($W/\pi$)! |
| Damped sinusoid $e^{-\sigma t}\cos(\omega_d t) u(t)$ ($\sigma > 0$) | Causal | Finite ($\propto 1/\sigma$ as $\sigma \to 0^+$) | BIBO stable; worst-case square-wave input at $\omega_d$ amplifies $\propto 1/\sigma$ |

## 6. Worked Example: Cascaded Exponentials, Rectangular Overlap, and Sign-Changing Peak

1. **Equivalent Cascade Impulse Response:** Suppose $h_1(t) = 3 e^{-t} u(t)$ and $h_2(t) = 5 e^{-4t} u(t)$ are connected in cascade. For $t \ge 0$,
   $$h_{\text{eq}}(t) = \int_0^t 3 e^{-\tau} \cdot 5 e^{-4(t - \tau)}\,d\tau = 15 e^{-4t} \int_0^t e^{3\tau}\,d\tau = 5\left(e^{-t} - e^{-4t}\right) u(t).$$
   Because $e^{-t} \ge e^{-4t}$ for all $t \ge 0$, $h_{\text{eq}}(t) \ge 0$ everywhere, so $\|h_{\text{eq}}\|_{L^1} = 5\left(1 - \frac{1}{4}\right) = 3.75 < \infty$, matching the DC gain product $(3/1)(5/4) = 3.75$.
2. **Rectangular Pulse Convolution:** If $x(t) = 2\,[u(t) - u(t-4)]$ and $h(t) = 3\,[u(t) - u(t-2)]$, then at $t = 3.0\text{ s}$ the shifted pulse $h(3 - \tau)$ spans $\tau \in [1, 3] \subset [0, 4]$, so $y(3.0) = \int_1^3 2 \cdot 3\,d\tau = 12.0$.
3. **Worst-Case Output for a Sign-Changing Impulse Response:** Let $h(t) = \left(6 e^{-2t} - 12 e^{-6t}\right) u(t)$ with bounded input $|x(t)| \le 2.5$. Setting $h(t_0) = 0$ yields $e^{4 t_0} = 2 \implies t_0 = \frac{\ln 2}{4}$, with $h(t) < 0$ on $(0, t_0)$ and $h(t) > 0$ on $(t_0, \infty)$. Using the antiderivative $F(t) = \int_0^t h(\tau)\,d\tau = 1 - 3 e^{-2t} + 2 e^{-6t}$ gives $F(t_0) = 1 - \sqrt{2}$ and $F(\infty) = 1$. Therefore:
   $$\|h\|_{L^1} = -F(t_0) + \left(F(\infty) - F(t_0)\right) = 1 - 2(1 - \sqrt{2}) = 2\sqrt{2} - 1 \approx 1.8284,$$
   so the exact worst-case output is $|y(0)|_{\max} = 2.5 (2\sqrt{2} - 1) \approx 4.5711$, strictly larger than $2.5\,|H(0)| = 2.5$.

## 7. Model Breakdown & Practical Signal-Chain Confounders

1. **Inter-stage impedance loading breaks cascade associativity:** Connecting two passive RC filter stages directly without a unity-gain buffer alters the effective transfer function because stage 2 draws current from stage 1, so $h_{\text{actual}} \ne h_1 * h_2$ unless buffering isolates output and input impedances.
2. **Nonzero stored initial energy:** Convolution $y = x * h$ models strictly zero-state response; pre-charged capacitors or inductor currents add a homogeneous zero-input transient not captured by $x * h$.
3. **Slew-rate limiting and rail saturation on worst-case sign-switched inputs:** Real op-amps cannot instantaneously track step sign reversals $x_*(t) = B_x\,\mathrm{sgn}(h(-t))$; slew-rate limits and supply rails clip large resonant peaks before linear BIBO bounds are reached.
4. **Finite-energy ($L^2$) vs. BIBO ($L^1$) instability trap:** Ideal brick-wall filters ($h(t) = \mathrm{sinc}(2 B t)$) have finite $L^2$ energy yet infinite $L^1$ norm, so bounded alternating-sign square waves can drive arbitrarily large output spikes—one reason practical analog and digital filters use smooth roll-off transitions.

All impulse responses and worked cases here are synthetic teaching models; physical circuit tolerance analysis, hardware qualification, and clinical instrumentation design remain strictly outside this course.
