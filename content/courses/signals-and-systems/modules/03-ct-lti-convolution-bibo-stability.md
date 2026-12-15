# Continuous-Time LTI Convolution Integral, Impulse Response, and BIBO Stability

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical claims.

## 1. Deriving the Continuous-Time Convolution Integral

Because any continuous-time input $x(t)$ can be represented as a continuous superposition of shifted impulses $x(t) = \int_{-\infty}^{\infty} x(\tau)\,\delta(t - \tau)\,d\tau$, applying linearity and time-invariance to a system whose impulse response is $h(t) = \mathcal{T}\{\delta(t)\}$ yields the convolution integral:

$$y(t) = (x * h)(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau = \int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau.$$

Convolution obeys commutativity ($x * h = h * x$), associativity ($(x * h_1) * h_2 = x * (h_1 * h_2)$), and distributivity over addition ($x * (h_1 + h_2) = x * h_1 + x * h_2$). Associativity implies that two LTI subsystems in cascade behave identically to a single LTI system with equivalent impulse response $h_{\text{eq}}(t) = (h_1 * h_2)(t)$, regardless of cascade order (provided no intermediate nonlinear saturation or loading occurs).

Furthermore, the unit step response $s(t) = (u * h)(t) = \int_{-\infty}^{t} h(\tau)\,d\tau$ integrates the impulse response, so $h(t) = ds(t)/dt$. Conversely, if $x(t)$ and $h(t)$ are integrable, total output area factors cleanly as $\int_{-\infty}^{\infty} y(t)\,dt = \left(\int_{-\infty}^{\infty} x(t)\,dt\right)\left(\int_{-\infty}^{\infty} h(t)\,dt\right)$.

## 2. Flip-and-Slide Integration Limits for Piecewise Signals

When $x(\tau)$ and $h(t - \tau)$ have finite or one-sided support, integration limits depend on $t$:

- If $x(t) = 0$ for $t < 0$ and $h(t) = 0$ for $t < 0$, then $x(\tau) h(t - \tau)$ can be nonzero only when $\tau \ge 0$ and $t - \tau \ge 0$, collapsing the limits to $\int_0^t x(\tau) h(t - \tau)\,d\tau$ for $t \ge 0$ (and $0$ for $t < 0$).
- If $x(t)$ is supported on $[T_{x1}, T_{x2}]$ and $h(t)$ on $[T_{h1}, T_{h2}]$, then $(x * h)(t)$ is supported on $[T_{x1} + T_{h1}, T_{x2} + T_{h2}]$.

Convolving two rectangular pulses of durations $W_1$ and $W_2$ ($W_1 \ge W_2$) yields a symmetric trapezoid of total duration $W_1 + W_2$, linear ramps of length $W_2$, and a flat plateau of width $W_1 - W_2$ where full overlap occurs.

## 3. Causality and BIBO Stability from $h(t)$

For an LTI system, two fundamental physical conditions reduce directly to checks on $h(t)$:

1. **Causality:** An LTI system is causal if and only if $h(t) = 0$ for all $t < 0$.
2. **Bounded-Input Bounded-Output (BIBO) Stability:** Whenever $|x(t)| \le B_x < \infty$ implies $|y(t)| \le B_y < \infty$, the system is BIBO stable if and only if $h(t)$ is absolutely integrable ($h \in L_1(\mathbb{R})$):
   $$\|h\|_{L_1} = \int_{-\infty}^{\infty} |h(t)|\,dt < \infty.$$

The sufficiency bound $|y(t)| \le B_x \int_{-\infty}^{\infty} |h(\tau)|\,d\tau$ shows $\|h\|_{L_1}$ is the exact induced $L_\infty$-to-$L_\infty$ operator gain; necessity is proved by choosing the bounded input $x(-\tau) = \text{sgn}(h(\tau))$ which forces $y(0) = \int |h(\tau)|\,d\tau$. Note that an integrator $h(t) = u(t)$ is causal yet fails BIBO stability because $\int_0^\infty 1\,dt = \infty$.

## 4. Worked Example: Cascaded Exponentials and Rectangular Overlap

Suppose $h_1(t) = 3 e^{-t} u(t)$ and $h_2(t) = 5 e^{-4t} u(t)$ are connected in cascade:

1. **Equivalent Impulse Response:** For $t \ge 0$,
   $$h_{\text{eq}}(t) = \int_0^t 3 e^{-\tau} \cdot 5 e^{-4(t - \tau)}\,d\tau = 15 e^{-4t} \int_0^t e^{3\tau}\,d\tau = 5\left(e^{-t} - e^{-4t}\right) u(t).$$
2. **$L_1$ BIBO Norm Check:** Because $e^{-t} \ge e^{-4t}$ for all $t \ge 0$, $h_{\text{eq}}(t) \ge 0$ everywhere, so
   $$\int_0^\infty |h_{\text{eq}}(t)|\,dt = 5\left(\frac{1}{1} - \frac{1}{4}\right) = 3.75 < \infty,$$
   matching the product of subsystem DC gains $(3/1)(5/4) = 3.75$.
3. **Rectangular Pulse Convolution:** If $x(t) = 2[u(t) - u(t-4)]$ and $h(t) = 3[u(t) - u(t-2)]$, then at $t = 3.0\text{ s}$ the shifted pulse $h(3 - \tau)$ spans $\tau \in [1, 3] \subset [0, 4]$, so $y(3.0) = \int_1^3 2 \cdot 3\,d\tau = 12.0$.

## 5. Model Assumptions and Scope Boundaries

LTI convolution assumes zero initial stored energy prior to $t \to -\infty$ and ignores impedance loading between cascaded stages. For inputs that are not absolutely integrable (such as unit steps into undamped resonators), Laplace-domain analysis with explicit initial conditions is required.
