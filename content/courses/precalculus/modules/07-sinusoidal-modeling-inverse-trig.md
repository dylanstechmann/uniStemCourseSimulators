# Sinusoidal Modeling, Phase Shifts, Damped-Oscillation Envelopes, and Inverse Trigonometric Principal Branches

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Sinusoidal Parameters, Factored Phase Form, and Extrema Inversion

A general undamped harmonic wave written in **factored phase-shift form** is

$$y(t) = A\cos\bigl(B(t - C)\bigr) + D \qquad (A > 0,\; B > 0),$$

or equivalently with sine using the quarter-period shift $\sin u = \cos(u - \pi/2)$. Each parameter carries a distinct geometric and physical meaning:

- **Amplitude $A = |A|$:** Half the peak-to-trough vertical excursion around the equilibrium line.
- **Vertical midline $D$:** Mean vertical equilibrium offset, equidistant from global maxima $D + A$ and minima $D - A$.
- **Angular frequency $B$ and period $T$:** One complete oscillation spans $B T = 2\pi$, fixing exact period $T = \frac{2\pi}{B}$ and cyclic frequency $f = \frac{1}{T} = \frac{B}{2\pi}$.
- **Phase shift $C$ vs. phase angle $\phi$:** Writing $B t - \phi = B\!\left(t - \frac{\phi}{B}\right)$ proves that the cosine maximum shifts horizontally from $t = 0$ to $t = C = \frac{\phi}{B}$. Because cosine is $2\pi$-periodic, any shift $C + k T$ ($k \in \mathbb{Z}$) describes the identical waveform.

Given an observed maximum $(t_{\max}, y_{\max})$ and the **immediately adjacent** minimum $(t_{\min}, y_{\min})$, the horizontal separation equals exactly half a period ($|t_{\min} - t_{\max}| = T/2$), uniquely inverting all four parameters:

$$A = \frac{y_{\max} - y_{\min}}{2}, \qquad D = \frac{y_{\max} + y_{\min}}{2}, \qquad T = 2|t_{\min} - t_{\max}|, \qquad B = \frac{2\pi}{T} = \frac{\pi}{|t_{\min} - t_{\max}|},$$

with cosine phase shift $C = t_{\max}$ (modulo $T$).

## 2. First-Principles Derivations: Damped Envelopes, Phasor Superposition, and Principal Inverse Branches

### 2.1 Damped Harmonic Envelopes and Logarithmic Decrement

Multiplying a pure oscillation by an exponentially decaying envelope yields the **underdamped harmonic signal**

$$s(t) = y_0 e^{-kt}\cos(\omega t - \phi) \qquad (y_0 > 0,\; k > 0,\; \omega > 0).$$

Because $-1 \le \cos(\omega t - \phi) \le 1$ and $y_0 e^{-kt} > 0$ for every real $t$, the waveform stays strictly trapped inside the symmetric exponential bounding envelopes:

$$-y_0 e^{-kt} \le s(t) \le +y_0 e^{-kt}.$$

Two exact algebraic properties govern $s(t)$:

1. **Zero-crossing periodicity:** Because $y_0 e^{-kt}$ never vanishes, $s(t) = 0$ if and only if $\cos(\omega t - \phi) = 0$, occurring at $t_m = \frac{\phi + \pi/2 + m\pi}{\omega}$ ($m \in \mathbb{Z}$). Thus consecutive zero crossings remain strictly equally spaced by half the quasi-period, $\Delta t_{\text{zero}} = \frac{\pi}{\omega} = \frac{T}{2}$, regardless of damping rate $k$.
2. **Envelope tangency and logarithmic decrement $\delta$:** The signal touches the upper envelope $E(t) = y_0 e^{-kt}$ whenever $\cos(\omega t - \phi) = 1$, spaced one full quasi-period $T = 2\pi/\omega$ apart. Comparing the envelope amplitude at any time $t_1$ to one period later at $t_2 = t_1 + T$ cancels $y_0$ and isolates the **logarithmic decrement** $\delta$:

$$\frac{E(t_1)}{E(t_1 + T)} = \frac{y_0 e^{-k t_1}}{y_0 e^{-k(t_1 + T)}} = e^{kT} \implies \delta = \ln\!\left(\frac{E(t_1)}{E(t_1 + T)}\right) = k T = \frac{2\pi k}{\omega}.$$

Solving directly for the damping rate gives $k = \frac{1}{T}\ln\!\left(\frac{E_1}{E_2}\right)$, allowing exact algebraic recovery of $k$ from two envelope readings one period apart without calculus.

### 2.2 Harmonic Phasor Superposition $A\cos(\omega t) + B\sin(\omega t) = R\cos(\omega t - \phi)$

Linear combinations of in-frequency cosine and sine waves arise across acoustics, alternating-current circuits, and mechanical vibrations. We derive the exact single-wave collapse directly from the cosine angle-difference identity $\cos(\omega t - \phi) = \cos(\omega t)\cos\phi + \sin(\omega t)\sin\phi$.

Suppose $A$ and $B$ are real constants not both zero, and define the Euclidean resultant amplitude $R = \sqrt{A^2 + B^2} > 0$. Factoring $R$ out of $A\cos(\omega t) + B\sin(\omega t)$ gives

$$A\cos(\omega t) + B\sin(\omega t) = R\left[\frac{A}{R}\cos(\omega t) + \frac{B}{R}\sin(\omega t)\right].$$

Because $\left(\frac{A}{R}\right)^2 + \left(\frac{B}{R}\right)^2 = \frac{A^2 + B^2}{R^2} = 1$, the point $\left(\frac{A}{R}, \frac{B}{R}\right)$ lies on the unit circle, guaranteeing a **unique phase angle** $\phi \in [0, 2\pi)$ satisfying BOTH

$$\cos\phi = \frac{A}{R}, \qquad \sin\phi = \frac{B}{R}.$$

Substituting $\cos\phi$ and $\sin\phi$ back into the bracketed sum collapses the two waves into a single shifted cosine:

$$A\cos(\omega t) + B\sin(\omega t) = R\bigl(\cos(\omega t)\cos\phi + \sin(\omega t)\sin\phi\bigr) = R\cos(\omega t - \phi).$$

This derivation proves that adding any two sinusoids of the **same** frequency $\omega$ produces a sinusoid of the exact same frequency $\omega$ with amplitude $R = \sqrt{A^2 + B^2}$ and time shift $t_{\text{shift}} = \phi / \omega$.

### 2.3 Principal-Value Inverse Trigonometric Branches and Algebraic Composites

Because $\sin x$, $\cos x$, and $\tan x$ repeat periodically, they fail the horizontal line test on $\mathbb{R}$. To construct single-valued inverses, we restrict each function to a canonical maximal **strictly monotone interval** covering its full range (invoking Module 1's strict-monotonicity bijection theorem):

- **$\arcsin x$:** Inverts $\sin y$ restricted to $y \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ (strictly increasing from $-1$ to $+1$), so $\operatorname{dom}(\arcsin) = [-1, 1]$ and $\operatorname{range}(\arcsin) = \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$.
- **$\arccos x$:** Inverts $\cos y$ restricted to $y \in [0, \pi]$ (strictly decreasing from $+1$ to $-1$), so $\operatorname{dom}(\arccos) = [-1, 1]$ and $\operatorname{range}(\arccos) = [0, \pi]$.
- **$\arctan x$:** Inverts $\tan y$ restricted to $y \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ (strictly increasing from $-\infty$ to $+\infty$), so $\operatorname{dom}(\arctan) = \mathbb{R}$ and $\operatorname{range}(\arctan) = \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, with horizontal asymptotes $y = \pm\frac{\pi}{2}$.

Notice that for every $x \in [-1, 1]$, letting $\theta = \arcsin x \in [-\pi/2, \pi/2]$ gives $\cos(\frac{\pi}{2} - \theta) = \sin\theta = x$ with $\frac{\pi}{2} - \theta \in [0, \pi]$, proving the exact **complementary identity**

$$\arcsin x + \arccos x = \frac{\pi}{2} \qquad \bigl(x \in [-1, 1]\bigr).$$

Evaluating mixed trigonometric-inverse composites avoids approximate angles by combining principal-branch signs with Pythagoras. For example, setting $\theta = \arccos u \in [0, \pi]$ fixes $\cos\theta = u$ and $\sin\theta \ge 0$, whence

$$\sin(\arccos u) = \sqrt{1 - u^2}, \qquad \tan(\arccos u) = \frac{\sqrt{1 - u^2}}{u} \quad (u \in [-1, 1] \setminus \{0\}),$$

and setting $\psi = \arctan u \in (-\pi/2, \pi/2)$ fixes $\cos\psi > 0$, whence $\cos(\arctan u) = \frac{1}{\sqrt{1 + u^2}}$ and $\sin(\arctan u) = \frac{u}{\sqrt{1 + u^2}}$.

## 3. Quantitative Scaling and Regime Comparison

| Periodic / Inverse Family | Domain | Range / Principal Branch | Period or Asymptote Spacing | Monotonicity / Symmetry |
| --- | --- | --- | --- | --- |
| Undamped sinusoid $A\cos(B(t-C))+D$ | $\mathbb{R}$ | $[D - A, D + A]$ | Period $T = 2\pi / B$ | Bounded; peaks every $T$, zero crossings every $T/2$ (if $D = 0$) |
| Damped wave $y_0 e^{-kt}\cos(\omega t - \phi)$ | $[0, \infty)$ | Inside $[-y_0 e^{-kt}, +y_0 e^{-kt}]$ | Zero spacing $\pi/\omega$; envelope ratio $e^{-kT}$ per cycle | Non-periodic amplitude; decays to $0$ as $t \to \infty$ |
| Tangent $a\tan(B(x - C))$ | $B(x - C) \neq \frac{\pi}{2} + m\pi$ | $(-\infty, \infty)$ | Period and vertical asymptote spacing $\pi / B$ | Strictly increasing on each branch (if $aB > 0$) |
| Secant $a\sec(B(x - C))$ | $B(x - C) \neq \frac{\pi}{2} + m\pi$ | $(-\infty, -|a|] \cup [|a|, \infty)$ | Period $2\pi/B$; vertical asymptotes every $\pi/B$ | Unbounded branches touching $\pm|a|$ |
| $\arcsin x$ | $[-1, 1]$ | $[-\pi/2, \pi/2]$ | No asymptotes | Strictly increasing; odd ($\arcsin(-x) = -\arcsin x$) |
| $\arccos x$ | $[-1, 1]$ | $[0, \pi]$ | No asymptotes | Strictly decreasing; $\arccos(-x) = \pi - \arccos x$ |
| $\arctan x$ | $(-\infty, \infty)$ | $(-\pi/2, \pi/2)$ | Horizontal asymptotes $y = \pm\pi/2$ | Strictly increasing; odd ($\arctan(-x) = -\arctan x$) |

## 4. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Unfactored phase-shift extraction error:** In $y(t) = 4\cos(2t - \pi/2) + 3$, misreading the horizontal phase shift as $\pi/2$ instead of factoring $2(t - \pi/4)$ yields a shift error by factor $B = 2$. Always factor $B$ completely before reporting $C = \phi/B$.
2. **Branch-cut cancellation fallacy:** Writing $\arcsin(\sin\theta) = \theta$ or $\arccos(\cos\theta) = \theta$ fails whenever $\theta$ lies outside the principal range. For example, $\arcsin(\sin(5\pi/6)) = \pi/6 \neq 5\pi/6$ and $\arccos(\cos(-\pi/3)) = +\pi/3 \neq -\pi/3$.
3. **Naive $\arctan(B/A)$ quadrant failure in phasors:** Computing $\phi = \arctan(B/A)$ always returns an angle in $(-\pi/2, \pi/2)$ (Quadrants I or IV), failing by $\pi\text{ rad}$ whenever $A < 0$ (Quadrants II or III). Always enforce both $\cos\phi = A/R$ and $\sin\phi = B/R$ (equivalent to two-argument $\operatorname{atan2}(B, A)$).
4. **Damped local maxima vs. envelope tangency points:** In $s(t) = y_0 e^{-kt}\cos(\omega t - \phi)$, the actual local peaks occur slightly *before* the envelope tangency times where $\cos(\omega t - \phi) = 1$, because the decaying exponential tilts the peak slightly left by $\Delta t = \frac{1}{\omega}\arctan(k/\omega)$. Both sets of points still remain spaced by exact period $T = 2\pi/\omega$, so the full-period decrement $\ln(s(t_1)/s(t_1 + T)) = kT$ remains exact!
5. **Discrete aliasing of high frequencies:** Fitting extrema from sampled data requires at least two samples per cycle ($\Delta t < T/2$, the Nyquist threshold); undersampling disguises a high-frequency wave as a slow aliased sinusoid (explored quantitatively in Module 15).

## 5. Worked Example: Sinusoid Fit, Damped Envelope, Phasor Reduction, and Inverse Composite

Suppose a harmonic signal reaches a peak of $22\text{ m}$ at $t = 3\text{ s}$ and its immediately following trough of $6\text{ m}$ at $t = 9\text{ s}$.

1. **Sinusoidal parameter inversion:** Amplitude $A = (22 - 6)/2 = 8\text{ m}$, midline $D = (22 + 6)/2 = 14\text{ m}$, period $T = 2(9 - 3) = 12\text{ s}$, angular frequency $B = \frac{2\pi}{12} = \frac{\pi}{6}\text{ rad/s}$, and cosine phase shift $C = 3\text{ s}$, yielding $y(t) = 8\cos\!\left(\frac{\pi}{6}(t - 3)\right) + 14$.
2. **Principal inverse evaluation:** To compute $\arcsin(\sin(5\pi/6))$, observe $\sin(5\pi/6) = 1/2$. Because $5\pi/6 \notin [-\pi/2, \pi/2]$, select the unique angle in $[-\pi/2, \pi/2]$ with sine $1/2$: $\arcsin(\sin(5\pi/6)) = \pi/6$.
3. **Mixed inverse-trigonometric evaluation:** For $\tan(\arccos(-5/13))$, let $\theta = \arccos(-5/13) \in (\pi/2, \pi]$. Then $\cos\theta = -5/13$, $\sin\theta = +\sqrt{1 - 25/169} = +12/13$, and $\tan\theta = \frac{12/13}{-5/13} = -\frac{12}{5}$.
4. **Phasor check:** Rewriting $-4\cos(3t) + 4\sqrt{3}\sin(3t)$ gives $R = \sqrt{16 + 48} = 8$, $\cos\phi = -1/2$, $\sin\phi = \sqrt{3}/2 \implies \phi = 2\pi/3$, collapsing the sum to $8\cos(3t - 2\pi/3)$.

## 6. Model Assumptions and Scope Boundaries

Damped exponential envelopes model idealized linear resistive damping with constant angular frequency $\omega$ and zero external forcing. Second-order differential equations, critical/overdamped bifurcation regimes, and forced resonance transfer functions belong to `differential-equations` and `feedback-control`.
