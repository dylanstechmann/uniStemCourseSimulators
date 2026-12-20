# Z-Transform: Region of Convergence, Unit-Circle Stability, Partial Fractions, and Transfer Functions

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or control-certification claims.

## 1. Bilateral Z-Transform and Annular Regions of Convergence

The bilateral Z-transform maps a discrete-time sequence $x[n]$ onto the complex $z$-plane ($z = r e^{j\omega}$):

$$X(z) = \sum_{n=-\infty}^{\infty} x[n]\,z^{-n}, \qquad \mathrm{ROC} = \left\{z \in \mathbb{C} : \sum_{n=-\infty}^{\infty} |x[n]|\,|z|^{-n} < \infty\right\}.$$

Evaluating $X(z)$ on the unit circle $z = e^{j\omega}$ ($|z| = 1$) recovers the DTFT whenever $|z| = 1$ lies inside the ROC. Analogous to vertical strips in the $s$-plane, Z-transform ROCs form **concentric annuli** centered at $z = 0$ containing no poles: exterior disks $|z| > R_+$ for right-sided sequences, interior disks $|z| < R_-$ for left-sided sequences, and rings $R_+ < |z| < R_-$ for two-sided sequences. Specifically, the fundamental causal and anti-causal geometric pairs share the same rational form:

$$a^n u[n] \longleftrightarrow \frac{1}{1 - a z^{-1}} \; (|z| > |a|), \qquad -a^n u[-n-1] \longleftrightarrow \frac{1}{1 - a z^{-1}} \; (|z| < |a|).$$

## 2. Difference Equations and Rational Transfer Functions

Applying the shift property $\mathcal{Z}\{x[n - k]\} = z^{-k} X(z)$ to an LCCDE $\sum_{k=0}^N a_k y[n - k] = \sum_{m=0}^M b_m x[n - m]$ under initial rest produces the rational transfer function:

$$H(z) = \frac{Y(z)}{X(z)} = \frac{\sum_{m=0}^{M} b_m z^{-m}}{\sum_{k=0}^{N} a_k z^{-k}}.$$

For causal BIBO-stable systems (all poles $|p_k| < 1$), DC gain equals $H(1)$ and steady-state step response converges to $H(1)$ via the Discrete-Time Final-Value Theorem $\lim_{n\to\infty} y[n] = \lim_{z\to 1} (1 - z^{-1}) Y(z)$, valid iff all poles of $(1 - z^{-1}) Y(z)$ lie strictly inside $|z| < 1$.

## 3. First-Principles Derivation

### A. Laurent Series Convergence and Annular ROC Geometry Proof

Split the bilateral $z$-transform into its negative-power (causal, $n \ge 0$) and positive-power (anti-causal, $m = -n \ge 1$) series with radial coordinate $r = |z|$:

$$S(r) = \sum_{n=-\infty}^{\infty} |x[n]|\,r^{-n} = \underbrace{\sum_{n=0}^{\infty} |x[n]|\,\left(\frac{1}{r}\right)^n}_{S_+(r)} + \underbrace{\sum_{m=1}^{\infty} |x[-m]|\,r^m}_{S_-(r)}.$$

Both halves are ordinary power series—$S_+(r)$ in $w = z^{-1}$ and $S_-(r)$ in $z$. By the **Cauchy–Hadamard root test**:
1. $S_+(r)$ converges absolutely for $|w| = r^{-1} < R_+^{-1}$, i.e., **outside the circle $r > R_+$**, where $R_+ = \limsup_{n\to\infty} |x[n]|^{1/n}$.
2. $S_-(r)$ converges absolutely **inside the circle $r < R_-$**, where $R_- = \left(\limsup_{m\to\infty} |x[-m]|^{1/m}\right)^{-1}$.

Therefore $X(z)$ is a **Laurent series** converging uniformly on every compact subset of the open annulus:

$$\mathrm{ROC} = \left\{z \in \mathbb{C} : R_+ < |z| < R_-\right\},$$

which is empty if $R_+ \ge R_-$, cannot contain any poles (since Laurent series are analytic throughout their open convergence annulus), and depends solely on $|z|$. For finite-duration sequences supported on $[N_1, N_2]$, both sums terminate, so the ROC is the entire $z$-plane except possibly $z = 0$ (if $N_2 > 0$) and $z = \infty$ (if $N_1 < 0$).

### B. Conformal Mapping $s = \sigma + j\omega \mapsto z = e^{s T_s}$ (LHP $\to$ Unit Disk)

Comparing the Laplace transform of an ideally sampled signal $x_s(t) = \sum_{n=-\infty}^{\infty} x(n T_s)\,\delta(t - n T_s)$ with the bilateral $z$-transform of $x[n] = x(n T_s)$:

$$X_s(s) = \sum_{n=-\infty}^{\infty} x(n T_s)\,e^{-s n T_s} = \left.\sum_{n=-\infty}^{\infty} x[n]\,z^{-n}\right|_{z = e^{s T_s}} = X(e^{s T_s}).$$

Writing $s = \sigma + j\omega$ gives the exact polar coordinates of $z = e^{s T_s} = e^{\sigma T_s}\,e^{j\omega T_s}$, i.e., radius $r = e^{\sigma T_s}$ and angle $\Omega = \omega T_s$:
- **Open Left-Half $s$-Plane ($\sigma < 0$):** $0 < e^{\sigma T_s} < 1$, mapping strictly **inside the open unit disk** $|z| < 1$.
- **Imaginary Axis ($\sigma = 0$):** $e^{0} = 1$, wrapping the infinite $j\omega$-axis periodically around the **unit circle $|z| = 1$** once per sampling strip $\omega \in [-\omega_s/2, \omega_s/2]$ (visualizing aliasing directly as many-to-one wrapping!).
- **Open Right-Half $s$-Plane ($\sigma > 0$):** $e^{\sigma T_s} > 1$, mapping strictly **outside the unit circle** $|z| > 1$.
- **Constant Damping Ratio Rays:** A continuous pole ray $s = -\zeta\omega_n + j\omega_n\sqrt{1 - \zeta^2}$ traces a logarithmic spiral $r = \exp\!\left(-\frac{\zeta}{\sqrt{1-\zeta^2}}\Omega\right)$ spiraling inward from $z = 1$ toward $z = 0$.

### C. Causal Stability ($|p_k| < 1$) and Partial-Fraction / Cauchy-Residue Inversion

Intersecting **causality** (exterior ROC $|z| > \max_k |p_k|$) with **$\ell^1$ BIBO stability** (unit circle $|z| = 1 \subset \mathrm{ROC}$, since $\sum |h[n]|\,1^{-n} = \|h\|_{\ell^1} < \infty$) proves immediately that a causal rational DT LTI system is BIBO stable if and only if every pole satisfies **$|p_k| < 1$**.

To invert $X(z)$ rigorously, integrate $X(z)\,z^{n-1}$ counterclockwise along any simple closed contour $C$ lying entirely inside the annular ROC $R_+ < |z| < R_-$. Using Cauchy's integral formula $\frac{1}{2\pi j}\oint_C z^{n - m - 1}\,dz = \delta[n - m]$ yields:

$$x[n] = \frac{1}{2\pi j}\oint_C X(z)\,z^{n - 1}\,dz.$$

For a proper rational function $X(z) = \sum_{k=1}^{N} \frac{A_k}{1 - p_k z^{-1}} = \sum_{k=1}^{N} \frac{A_k z}{z - p_k}$ with simple poles $p_k$ and residues $A_k = \left.(1 - p_k z^{-1}) X(z)\right|_{z = p_k}$:
- If $|p_k| < |z|$ on $C$ (pole lies **inside** $C$, so ROC is exterior $|z| > |p_k|$): expanding $\frac{1}{1 - p_k z^{-1}} = \sum_{n=0}^{\infty} p_k^n z^{-n}$ proves the pole contributes the causal geometric mode $+A_k p_k^n u[n]$.
- If $|p_k| > |z|$ on $C$ (pole lies **outside** $C$, so ROC is interior $|z| < |p_k|$): rewriting $\frac{1}{1 - p_k z^{-1}} = -\frac{p_k^{-1} z}{1 - p_k^{-1} z} = -\sum_{m=1}^{\infty} p_k^{-m} z^m$ proves the pole contributes the anti-causal geometric mode $-A_k p_k^n u[-n - 1]$.

Notice the mandatory minus sign on every anti-causal term; omitting it corrupts both impulse values for $n < 0$ and total $\ell^1$ norms across annular ROCs.

## 4. Quantitative Scaling & Regime Comparison

| Pole Location & ROC Geometry | Sequence Support | Unit Circle $|z| = 1$ in ROC? | Transient Envelope / Stability |
| --- | --- | --- | --- |
| All $|p_k| < 1$, ROC $|z| > r_{\max}$ | Causal ($n \ge 0$) | Yes | BIBO stable; decays as $r_{\max}^n$ |
| $r_1 < 1 < r_2$, ROC $r_1 < |z| < r_2$ | Two-sided ($n \in \mathbb{Z}$) | Yes | Non-causal, BIBO stable; $r_1^n u[n]$ & $r_2^n u[-n-1]$ |
| Any $|p_k| > 1$, ROC $|z| > r_{\max}$ | Causal ($n \ge 0$) | No | Unstable; diverges exponentially as $r_{\max}^n$ |
| All $|p_k| > 1$, ROC $|z| < r_{\min}$ | Anti-causal ($n < 0$) | Yes | Anti-causal, BIBO stable; decays as $r_{\min}^{-|n|}$ |
| Pole on $|p_k| = 1$ (e.g. $z = e^{\pm j\omega_0}$) | Either side | No | Unstable ($\|h\|_{\ell^1} = \infty$); undamped oscillation |

## 5. Worked Example: Causal Partial Fractions, Two-Sided Annular $\ell^1$ Norm, and DC Gain

1. **Causal Partial-Fraction Inversion:** Let $H(z) = \frac{1 + 0.1 z^{-1}}{(1 - 0.5 z^{-1})(1 + 0.2 z^{-1})}$ with ROC $|z| > 0.5$. Residues are $A_1 = \frac{1 + 0.2}{1 + 0.4} = \frac{6}{7}$ and $A_2 = \frac{1 - 0.5}{1 + 2.5} = \frac{1}{7}$, so $h[n] = \frac{6}{7}(0.5)^n u[n] + \frac{1}{7}(-0.2)^n u[n]$ and $h[2] = \frac{1.54}{7} = 0.220$.
2. **IIR DC Gain:** For causal stable $H(z) = \frac{0.2(1 + z^{-1})^2}{1 - 0.4 z^{-1} + 0.2 z^{-2}}$, $H(1) = \frac{0.8}{0.8} = 1.0$.
3. **Two-Sided Annular ROC Inversion & Exact $\ell^1$ Norm:** Let $X(z) = \frac{2.4}{(1 + 0.4 z^{-1})(1 - 2.0 z^{-1})}$ with annular ROC $0.4 < |z| < 2.0$ (BIBO stable because $|z| = 1$ sits inside the annulus). Computing residues gives:
   $$A_1 = \left.\frac{2.4}{1 - 2.0 z^{-1}}\right|_{z=-0.4} = \frac{2.4}{1 + 5.0} = 0.4, \qquad A_2 = \left.\frac{2.4}{1 + 0.4 z^{-1}}\right|_{z=2.0} = \frac{2.4}{1 + 0.2} = 2.0.$$
   Pole $p_1 = -0.4$ is inside the ROC (causal) while $p_2 = 2.0$ is outside (anti-causal):
   $$x[n] = 0.4(-0.4)^n u[n] - 2.0(2.0)^n u[-n - 1].$$
   Summing magnitudes over $n \ge 0$ and $m = -n \ge 1$ ($2.0^{-m} = 0.5^m$) yields exact $\ell^1$ norm:
   $$\|x\|_{\ell^1} = \sum_{n=0}^{\infty} 0.4(0.4)^n + \sum_{m=1}^{\infty} 2.0(0.5)^m = \frac{0.4}{0.6} + 2.0\left(\frac{0.5}{0.5}\right) = \frac{2}{3} + 2 = \frac{8}{3} \approx 2.6667,$$
   strictly larger than $|X(1)| = |2.4 / (1.4 \times (-1.0))| \approx 1.7143$.

## 6. Model Breakdown & Practical Signal-Chain Confounders

1. **Clustered poles near $|z| = 1$ under finite word length:** High-sample-rate narrowband IIR filters pack poles near $z = 1$ ($r = 1 - \epsilon$); quantizing direct-form coefficients by $\Delta a$ shifts pole radii as $O((\Delta a)^{1/N})$, risking instability unless implemented as cascaded second-order sections.
2. **Repeated-pole multiplicity breakdown:** Simple-pole residue formulas fail when $(1 - p z^{-1})^m$ ($m \ge 2$) appears, which generates polynomial-weighted transients $\binom{n + m - 1}{m - 1} p^n u[n]$ that peak before decaying.
3. **Unilateral vs. bilateral initial-state omission:** Bilateral $z^{-1} Y(z)$ assumes initial rest; nonzero filter memory $y[-1]$ requires unilateral $\mathcal{Z}_+\{y[n - 1]\} = z^{-1} Y_+(z) + y[-1]$ to predict turn-on click transients accurately.
4. **Impulse-invariance aliasing in $z = e^{s T_s}$ mapping:** Because $z = e^{s T_s}$ wraps vertical strips of height $\omega_s$ onto the unit circle many-to-one, discretizing non-bandlimited analog filters (such as high-pass or bandstop prototypes) via $z = e^{s T_s}$ aliases their high-frequency tail into the passband—motivating the bilinear transform in Module 12.

All $z$-plane rational models and worked inversions here are original synthetic teaching examples with no hardware firmware qualification, embedded control certification, or clinical diagnostic claims.
