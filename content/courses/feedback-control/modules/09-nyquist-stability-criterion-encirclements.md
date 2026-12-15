# Cauchy Argument Principle and the Nyquist Stability Criterion

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Cauchy's Argument Principle and the Nyquist Contour

Bode gain and phase margins cannot test open-loop unstable plants ($P > 0$) or conditionally stable systems with multiple crossovers. The **Nyquist Stability Criterion** resolves all LTI loops—including pure time delays—by applying Cauchy's Argument Principle to $F(s) = 1 + L(s)$, whose zeros are the closed-loop poles ($Z$) and whose poles are the open-loop poles ($P$).

Trace $s$ clockwise around the **Nyquist D-contour** enclosing the entire open right half-plane ($\text{Re}(s) > 0$), taking small right-half-plane semicircular detours of radius $\varepsilon \to 0^+$ around any open-loop poles on the imaginary axis (including $s = 0$). Whenever $s$ traverses an $R$-radius detour counter-clockwise around a pole of multiplicity $m$ at the origin ($s = \varepsilon e^{j\theta}$ from $-90^\circ$ to $+90^\circ$), the Nyquist image $L(s)$ sweeps clockwise through $m \times 180^\circ$ at infinite radius!

Mapping the D-contour through $L(s)$ shifts $F(s) = 1 + L(s)$ encirclements of the origin into encirclements of the critical point $-1 + j0$:

$$Z = N + P,$$

where:
- $P$ is the number of open-loop poles of $L(s)$ strictly inside the open RHP ($\text{Re}(s) > 0$).
- $N$ is the net number of **clockwise** encirclements of $-1 + j0$ by the Nyquist plot of $L(s)$ (counter-clockwise encirclements count as negative).
- $Z$ is the number of closed-loop RHP poles; closed-loop internal stability (assuming no unstable pole-zero cancellations) requires **$Z = 0$**, i.e., **$N = -P$** (exactly $P$ net counter-clockwise encirclements of $-1 + j0$).

## 2. Conditional Stability and Graphical Margins on the Nyquist Plane

When $L(s)$ crosses the negative real axis multiple times, a loop can be **conditionally stable**: stable only within a bounded gain interval $K_1 < K < K_2$, where reducing $K$ below $K_1$ actually *destabilizes* the loop just as raising $K$ above $K_2$ does. In the Nyquist plane ($s = j\omega$), stability margins read directly as geometry around $-1 + j0$:
- **Gain margin:** If $L(j\omega_{pc}) = -r < 0$ on the negative real axis, $\text{GM} = 1/r$.
- **Phase margin:** Angle between the negative real axis and the ray from the origin to the intersection of $L(j\omega)$ with the unit circle $|L| = 1$.
- **Minimum distance to critical point:** $d_{\min} = \inf_\omega |1 + L(j\omega)| = \frac{1}{\|S\|_\infty} = \frac{1}{M_s}$, which bounds the worst-case sensitivity peak even when $\text{GM}$ and $\text{PM}$ look individually generous!

## 3. Worked Example: Open-Loop Unstable Plant Stabilization and Indented Contour

Consider an open-loop unstable synthetic plant $G_p(s) = \frac{2.0}{s - 1.0}$ ($P = 1$ open-loop RHP pole) under proportional gain $K > 0$, so $L(s) = \frac{2K}{s - 1}$.
- At $s = j\omega$: $L(j\omega) = \frac{2K(-1 - j\omega)}{\omega^2 + 1}$. At $\omega = 0$, $L(j0) = -2K$ on the negative real axis; as $\omega \to +\infty$, $L(j\omega) \to 0$ along the negative imaginary axis (quadrant III). Completing the mirror image for $\omega < 0$ traces a full circle centered at $(-K, 0)$ of radius $K$, passing through $0$ and $-2K$ **counter-clockwise** as $\omega$ increases from $-\infty$ to $+\infty$!
- Why counter-clockwise? Checking $\omega = +1$: $\text{Im}(L(j1)) = -K < 0$ (below the real axis), while at $\omega = -1$: $\text{Im}(L(-j1)) = +K > 0$ (above the real axis), so traversing from $\omega = -\infty \to 0 \to +\infty$ moves from $0 \to +jK$ (upper half) $\to -2K \to -jK \to 0$, which is **counter-clockwise**!
- Consequently, if $-2K < -1$ (i.e., $K > 0.50$), the critical point $-1 + j0$ lies inside the circle, giving $N = -1$ (one counter-clockwise encirclement). Then $Z = N + P = -1 + 1 = 0$, proving closed-loop stability for all $K > 0.50$. Conversely, for $0 < K < 0.50$, $-1$ lies outside the circle ($N = 0 \implies Z = 1$, unstable). A naive Bode reading at $K = 1$ ($|L| = 2/1 > 1$ at $\omega=0$, crossing $|L|=1$ at $\omega_{gc}=\sqrt{3}$ with $\angle L = -120^\circ$, $\text{PM}=+60^\circ$) would miss this instability boundary without checking $P = 1$ via Nyquist.

## 4. Model Assumptions and Scope Boundaries

The Nyquist criterion requires strictly proper or proper rational functions (or stable delay factors $e^{-s\tau_d}$) with no un-canceled RHP pole-zero cancellations between $G_c$ and $G_p$. All models here are synthetic mathematical exercises.
