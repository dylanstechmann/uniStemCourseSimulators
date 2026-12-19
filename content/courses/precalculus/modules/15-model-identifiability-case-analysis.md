# Case Analysis: Model Discrimination and Parameter Identifiability in Precalculus Systems

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Non-Uniqueness from Underdetermined Samples

Passing a curve through one or two observations rarely identifies a unique functional family or parameter pair. Consider two pervasive precalculus degeneracies:
1. **Linear vs. exponential two-point degeneracy:** Any two positive points $(t_1, y_1)$ and $(t_2, y_2)$ ($t_1 < t_2$, $y_2 \neq y_1$) are fit exactly by a unique straight line $L(t) = m t + b$ AND by a unique exponential curve $E(t) = A_0 e^{k t}$. Measuring at only two times cannot distinguish additive linear change from multiplicative exponential growth.
2. **Sinusoidal aliasing degeneracy:** Two sinusoids $y_1(t) = \cos(\omega_1 t)$ and $y_2(t) = \cos(\omega_2 t)$ evaluated only at discrete spacing $\Delta t$ produce identical samples whenever $(\omega_2 \pm \omega_1)\Delta t = 2\pi m$ for integer $m$. For example, sampling $\cos(\pi t)$ and $\cos(3\pi t)$ at integer times $t \in \mathbb{Z}$ yields $(-1)^t$ for both waves identically.

Similarly, a single total conic measurement or rational evaluation at one input leaves $(a, b)$ or numerator/denominator scale parameters non-unique.

## 2. Designing Orthogonal Perturbations to Break Degeneracy

To discriminate competing models rigorously without adding redundant points inside the same degenerate slice:
- **Linear vs. exponential:** Sample at a third point $t_3$ (such as midpoint or doubled step $2 t_2 - t_1$) or test whether $\ln y$ vs. $t$ has constant slope.
- **Sinusoidal aliasing:** Sample faster than the Nyquist threshold ($\Delta t < \frac{\pi}{\omega_{\max}}$)—for example at $t = 0.25$ for $\cos(\pi t)$ vs. $\cos(3\pi t)$—where phase separation is maximal.
- **Conic/rational separation:** Measure both an axial intercept and an off-axis point or asymptotic slope.

## 3. Worked Example: Two-Point Growth Degeneracy and Aliasing Separation

Suppose $L(t) = 10 + 5 t$ and $E(t) = 10 \cdot 2^{t/2}$ are compared, alongside $y_1(t) = \cos(\pi t)$ and $y_2(t) = \cos(3\pi t)$.

1. **Shared anchors:** At $t = 0$, $L(0) = E(0) = 10$; at $t = 2$, $L(2) = E(2) = 20$. Both pass through $(0, 10)$ and $(2, 20)$ exactly.
2. **Third-point separation at $t = 4$:** $L(4) = 30$, whereas $E(4) = 10 \cdot 2^2 = 40$, creating a $10$-unit discrepancy ($E(4) - L(4) = 10$).
3. **Aliasing separation at $t = 0.25$:** While $y_1(k) = y_2(k) = (-1)^k$ for all integers $k$, at $t = 0.25$ we obtain $y_1(0.25) = \cos(\pi/4) = \frac{\sqrt{2}}{2}$ and $y_2(0.25) = \cos(3\pi/4) = -\frac{\sqrt{2}}{2}$, separating the models by $|y_1(0.25) - y_2(0.25)| = \sqrt{2} \approx 1.4142$.

## 4. Model Assumptions and Scope Boundaries

All model-discrimination scenarios here are noise-free synthetic comparisons isolating algebraic identifiability. Statistical least-squares regression, confidence intervals, and residual variance belong to `statistics` and `numerical-methods`.
