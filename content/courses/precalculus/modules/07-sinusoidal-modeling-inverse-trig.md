# Sinusoidal Modeling, Phase Shifts, Damped-Oscillation Envelopes, and Inverse Trigonometric Principal Branches

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Sinusoidal Parameters and Fitting from Extrema

A general sinusoidal model written in factored phase-shift form is

$$y(t) = A\cos\bigl(B(t - C)\bigr) + D \qquad (A > 0,\; B > 0),$$

or equivalently with sine. Here $|A|$ is the **amplitude**, $D$ is the **vertical midline**, $T = \frac{2\pi}{B}$ is the **period**, $f = \frac{1}{T} = \frac{B}{2\pi}$ is the **frequency**, $B$ is the **angular frequency**, and $C$ is the **phase shift** (horizontal displacement of the cosine peak $t = C$). Writing $B t - \phi$ relates phase shift to phase angle $\phi$ via $C = \phi / B$.

When fitting a sinusoid to an observed maximum $(t_{\max}, y_{\max})$ and the immediately adjacent minimum $(t_{\min}, y_{\min})$, the half-period $|t_{\min} - t_{\max}|$ equals $T/2$, yielding $T = 2|t_{\min} - t_{\max}|$, $B = \frac{\pi}{|t_{\min} - t_{\max}|}$, $A = \frac{y_{\max} - y_{\min}}{2}$, and $D = \frac{y_{\max} + y_{\min}}{2}$.

## 2. Damped Harmonic Envelopes and Tangent/Secant Asymptotes

Multiplying a sinusoid by a decaying exponential creates a damped oscillation $s(t) = y_0 e^{-kt}\cos(\omega t - \phi)$ ($k > 0$). While the zero crossings remain spaced by $\pi/\omega$ (half the undamped period $T = 2\pi/\omega$), the instantaneous amplitude decays inside the symmetric envelope curves $\pm y_0 e^{-kt}$. By contrast, $\tan(Bx)$ and $\sec(Bx)$ are unbounded with vertical asymptotes wherever $\cos(Bx) = 0$, spaced every $\pi/B$ units.

## 3. Principal-Value Branches of Inverse Trigonometric Functions

Because trigonometric functions are periodic, they fail the horizontal line test on $\mathbb{R}$ and require canonical domain restrictions to define single-valued principal inverses:
- $y = \arcsin(x)$ for $x \in [-1, 1]$ returns $y \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ with $\sin y = x$.
- $y = \arccos(x)$ for $x \in [-1, 1]$ returns $y \in [0, \pi]$ with $\cos y = x$.
- $y = \arctan(x)$ for $x \in \mathbb{R}$ returns $y \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ with $\tan y = x$.

Evaluating composites such as $\arcsin(\sin\theta)$ returns $\theta$ only when $\theta \in [-\pi/2, \pi/2]$; for angles outside the principal range, one must locate the coterminal or supplementary angle sharing the same trigonometric value inside the principal interval. Right-triangle or quadrant diagrams evaluate mixed expressions like $\sin(\arccos(u))$ directly via $\sqrt{1 - u^2}$.

## 4. Worked Example: Sinusoid Fit, Damped Envelope, and Inverse Composite

Suppose a harmonic signal reaches a peak of $22\text{ m}$ at $t = 3\text{ s}$ and its next trough of $6\text{ m}$ at $t = 9\text{ s}$.

1. **Sinusoidal parameters:** $A = (22 - 6)/2 = 8\text{ m}$, $D = (22 + 6)/2 = 14\text{ m}$, $T = 2(9 - 3) = 12\text{ s}$, $B = \frac{2\pi}{12} = \frac{\pi}{6}\text{ rad/s}$, and cosine phase shift $C = 3\text{ s}$.
2. **Principal inverse evaluation:** To evaluate $\arcsin(\sin(5\pi/6))$, note $\sin(5\pi/6) = 1/2$, and the unique angle in $[-\pi/2, \pi/2]$ with sine $1/2$ is $\pi/6$.
3. **Mixed inverse-trig triangle:** For $\tan(\arccos(-5/13))$, let $\theta = \arccos(-5/13) \in (\pi/2, \pi]$. Then $\cos\theta = -5/13$, $\sin\theta = 12/13 > 0$, and $\tan\theta = -12/5$.

## 5. Model Assumptions and Scope Boundaries

Damped exponential envelopes model linear resistive damping without nonlinear frequency drift or forcing resonance. Differential equations governing second-order harmonic oscillators belong to `differential-equations`.
