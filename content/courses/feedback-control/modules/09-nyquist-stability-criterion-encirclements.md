# Cauchy Argument Principle and the Nyquist Stability Criterion

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. Beyond Bode Margins: Why Nyquist Is Universally Required

Reading stability directly from positive Bode gain and phase margins ($\mathrm{GM} > 1$, $\mathrm{PM} > 0^\circ$) works only for open-loop stable, minimum-phase plants with single crossovers. When a plant is **open-loop unstable** ($P > 0$, such as an inverted pendulum, magnetic levitation stage, or exothermic reactor), contains pure transport delays $e^{-s\tau_d}$, or crosses the $-180^\circ$ line multiple times (**conditionally stable** loops), frequency-domain stability must be established from the **Nyquist Stability Criterion** in the complex $L(s)$-plane.

## 2. First-Principles Derivation: Cauchy Principle of the Argument, Indented Contours, and Sensitivity Geometry

### 2.1 Cauchy's Principle of the Argument and $Z = N + P$

Consider the return-difference rational (or meromorphic) function $F(s) = 1 + L(s)$, where $L(s) = G_c(s)G_p(s) = N_L(s)/D_L(s)$. Writing $F(s) = \frac{D_L(s) + N_L(s)}{D_L(s)}$ reveals two exact structural facts:
1. The **zeros** of $F(s)$ are the closed-loop poles (roots of $1 + L(s) = 0$).
2. The **poles** of $F(s)$ are identically the open-loop poles of $L(s)$ (roots of $D_L(s) = 0$).

Let $\Gamma_D$ be a closed simple contour traversed **clockwise** around the entire open right half-plane ($\mathrm{Re}(s) > 0$), passing through no poles or zeros of $F(s)$. Locally near any zero $z_i$ of multiplicity $m_i$, $F'(s)/F(s) \approx +m_i / (s - z_i)$, whereas near any pole $p_k$ of multiplicity $r_k$, $F'(s)/F(s) \approx -r_k / (s - p_k)$. Applying Cauchy's Residue Theorem around the *clockwise* contour $\Gamma_D$ (which introduces a minus sign relative to standard counter-clockwise orientation) yields:

$$\frac{1}{2\pi j} \oint_{\Gamma_D} \frac{F'(s)}{F(s)}\,ds = -(Z - P),$$

where $Z$ and $P$ are the numbers of zeros and poles of $F(s)$ strictly inside $\Gamma_D$ (counted with multiplicity). Since $\frac{F'(s)}{F(s)}\,ds = d\ln F(s) = d\ln|F(s)| + j\,d\arg F(s)$ and $|F(s)|$ returns to its initial value after one closed circuit, the contour integral equals $\frac{1}{2\pi}\Delta_{\Gamma_D}\arg F(s) = -N$, where **$N$ is the net number of clockwise encirclements of the origin $0 + j0$ by $F(\Gamma_D)$** (counter-clockwise encirclements count as negative). Equating the two expressions gives $-N = -(Z - P)$, i.e.:

$$Z = N + P.$$

Because $L(s) = F(s) - 1$ shifts the entire image curve rigidly left by $1$, clockwise encirclements of $0$ by $1 + L(s)$ are identically **clockwise encirclements of the critical point $-1 + j0$ by $L(s)$**! Closed-loop internal stability (assuming no unstable pole-zero cancellations between $G_c$ and $G_p$) holds if and only if $Z = 0$, which requires:

$$N = -P \qquad (\text{exact } P \text{ net counter-clockwise encirclements of } -1 + j0).$$

### 2.2 Indenting the Nyquist D-Contour Around Imaginary-Axis Poles

The standard D-contour consists of the upward imaginary axis $s = j\omega$ ($\omega \in (-R, +R)$) closed by a giant right-half-plane semicircle $s = R e^{j\theta}$ ($\theta: +\frac{\pi}{2} \to -\frac{\pi}{2}$, $R \to \infty$). Along the giant arc, any strictly proper $L(s)$ maps to $0 + j0$ (and any proper $L(s)$ maps to its constant feedthrough $L(\infty)$), contributing zero encirclements.

When $L(s)$ has a pole of multiplicity $m$ directly on the $j\omega$-axis—most commonly $m$ integrators at $s = 0$, so $L(s) \sim \frac{K}{s^m}$ as $s \to 0$—Cauchy's theorem forbids passing $\Gamma_D$ through that pole. We therefore indent $\Gamma_D$ by a small **right-half-plane semicircle** $s = \varepsilon e^{j\theta}$ ($\varepsilon \to 0^+$) traversed counter-clockwise from $\theta = -\frac{\pi}{2}$ to $\theta = +\frac{\pi}{2}$ so the origin pole lies *outside* $\Gamma_D$ (not counted in $P$). Evaluating $L(s)$ along that detour gives:

$$L(\varepsilon e^{j\theta}) \approx \frac{K}{\varepsilon^m} e^{-j m \theta} \qquad \left(\theta: -\frac{\pi}{2} \to +\frac{\pi}{2}\right).$$

As $\theta$ increases by $+\pi$, the image angle $-m\theta$ decreases by $-m\pi$, sweeping **clockwise through $m \times 180^\circ$ at infinite radius**! For example, a Type 1 plant ($m = 1$) closes at infinity with one $180^\circ$ clockwise arc from $\omega = 0^-$ to $\omega = 0^+$, whereas a Type 2 double integrator ($m = 2$) sweeps a full $360^\circ$ clockwise circle at infinity. (Purely imaginary poles at $\pm j\omega_0$ receive analogous right-hand detours sweeping $-180^\circ$ clockwise at infinity each.)

### 2.3 Conditional Stability and Geometric Mapping of $M_s$ to Distance $d_{\min}$

When $L(j\omega)$ crosses the negative real axis at multiple points (say $-r_1$ and $-r_2$ with $0 < r_2 < r_1$), scaling $L(s)$ by $K > 0$ stretches the plot radially so that $-1 + j0$ may lie inside a net $N = 0$ pocket only over a finite interval $K_1 < K < K_2$. Such a loop is **conditionally stable**: lowering gain below $K_1$ (for example, during actuator saturation!) destabilizes the loop just as raising gain above $K_2$ does.

Because the complex vector from $-1 + j0$ to any point $L(j\omega)$ on the Nyquist locus is precisely $1 + L(j\omega)$, its Euclidean length is $|1 + L(j\omega)| = 1/|S(j\omega)|$. Minimizing this distance over all frequencies defines the exact geometric relation to peak sensitivity $M_s = \|S\|_\infty$:

$$d_{\min} = \inf_{\omega \ge 0} \bigl|1 + L(j\omega)\bigr| = \frac{1}{\sup_{\omega \ge 0} |S(j\omega)|} = \frac{1}{M_s}.$$

Draw the **forbidden exclusion circle** of radius $d_{\min} = 1/M_s$ centered at $-1 + j0$. By elementary Euclidean geometry:
- The Nyquist locus cannot cross the negative real axis between $-1 + 1/M_s$ and $-1 - 1/M_s$, proving $\mathrm{GM} \ge \frac{1}{1 - 1/M_s} = \frac{M_s}{M_s - 1}$ (and lower gain margin $\le \frac{M_s}{M_s + 1}$).
- The intersection of the unit circle $|L| = 1$ with the circle of radius $1/M_s$ around $-1 + j0$ forms an isosceles triangle with sides $1$, $1$, and $1/M_s$, whose apex angle at the origin proves $\sin(\mathrm{PM}/2) \ge \frac{1}{2M_s} \implies \mathrm{PM} \ge 2\arcsin\!\left(\frac{1}{2M_s}\right)$.

A single scalar bound on $M_s$ (typically $M_s \le 1.6\text{–}2.0$) therefore simultaneously guarantees healthy gain margin, phase margin, and uniform protection against combined gain-and-phase perturbations!

## 3. Quantitative Scaling & Regime Comparison Table

| Open-Loop / Nyquist Structure | Open-Loop RHP Poles $P$ | Required Encirclements $N$ for $Z = 0$ | Infinite-Radius Indentation Sweep | Stability & Margin Characteristics |
| --- | --- | --- | --- | --- |
| Stable minimum-phase Type 0 | $P = 0$ | $N = 0$ (no encirclements) | None (finite DC point $L(0)$) | Unstable iff locus crosses left of $-1 + j0$ |
| Stable Type 1 ($1/s$ integrator) | $P = 0$ | $N = 0$ | $-180^\circ$ CW arc at $\infty$ | Closes from $+j\infty$ to $-j\infty$ in RHP |
| Stable Type 2 ($1/s^2$ double int.) | $P = 0$ | $N = 0$ | $-360^\circ$ CW circle at $\infty$ | Requires lead zero to dip below real axis before $-1$ |
| Single RHP pole ($P = 1$) | $P = 1$ | $N = -1$ (1 CCW) | None unless also origin pole | Stabilizable only above a nonzero minimum gain $K_{\min}$ |
| Double RHP poles ($P = 2$) | $P = 2$ | $N = -2$ (2 CCW) | None unless also origin pole | Needs lead zero to create two CCW wraps around $-1$ |
| Conditionally stable loop | $P = 0$ or $P > 0$ | $N = -P$ inside bounded pocket | Depends on origin multiplicity | Stable only for $K_1 < K < K_2$; saturation cuts effective $K$ |

## 4. Worked Example: Open-Loop Unstable Plant Stabilization ($P = 1$ and $P = 2$)

First consider an open-loop unstable synthetic plant $G_p(s) = \frac{2.0}{s - 1.0}$ ($P = 1$) under proportional gain $K > 0$, so $L(s) = \frac{2K}{s - 1}$. Evaluating along $s = j\omega$ gives $L(j\omega) = \frac{2K(-1 - j\omega)}{\omega^2 + 1}$. At $\omega = 0$, $L(j0) = -2K$; at $\omega = +1$, $L(j1) = -K - jK$ (lower half-plane); as $\omega \to +\infty$, $L(j\omega) \to 0$ along the negative imaginary axis. Completing the conjugate branch $\omega \in (-\infty, 0)$ in the upper half-plane traces a circle centered at $(-K, 0)$ of radius $K$ traversed **counter-clockwise**. Whenever $-2K < -1$ ($K > 0.50$), the circle encloses $-1 + j0$ once counter-clockwise ($N = -1$), giving $Z = N + P = -1 + 1 = 0$ (closed-loop stable); for $0 < K < 0.50$, $N = 0 \implies Z = 1$ (unstable).

Second, consider a $P = 2$ unstable plant stabilized by a lead zero, $L(s) = \frac{K(s + 5.0)}{(s - 1.0)(s - 3.0)}$. Rationalizing $L(j\omega) = K\frac{5 + j\omega}{(3 - \omega^2) - j4\omega}$ shows that the imaginary part is proportional to $\omega(3 - \omega^2) + 20\omega = \omega(23 - \omega^2)$, crossing the negative real axis at exact frequency $\omega_{pc} = \sqrt{23} = 4.796\text{ rad/s}$ with value $L(j\sqrt{23}) = K\frac{5 + j\sqrt{23}}{-20 - j4\sqrt{23}} = -\frac{K}{4}$. Placing $-K/4 < -1$ ($K > 4.0$) yields $N = -2$ counter-clockwise encirclements and $Z = -2 + 2 = 0$.

## 5. Model Breakdown & Physical Confounders

1. **Un-canceled RHP pole-zero cancellations hide in $L(s)$:** Evaluating $N = -P$ after canceling an unstable factor $(s - p)$ between $G_c$ and $G_p$ miscounts $P$ and falsely certifies an internally unstable loop as stable.
2. **Gain reduction during actuator saturation in conditionally stable loops:** In a loop stable only for $K_1 < K < K_2$, large disturbances saturate the actuator and reduce effective describing-function gain $K_{\text{eff}} < K_1$, triggering irreversible instability even though small-signal Nyquist stability holds.
3. **Direction of contour indentation around $j\omega$-axis poles:** Indenting into the *left* half-plane instead of the right half-plane pulls the origin pole inside $\Gamma_D$ (incrementing $P$ by $m$) and reverses the infinite arc sweep to $+m\cdot 180^\circ$ CCW; mixing conventions causes off-by-$m$ stability errors.
4. **High-frequency flexible resonances approaching $-1 + j0$:** Lightly damped structural modes appear as small circular loops protruding from the origin in the Nyquist plane; if unmodeled phase lag rotates one resonant lobe onto $-1 + j0$, the loop erupts into high-frequency oscillation despite wide low-frequency margins.

All transfer functions and Nyquist counts here are original synthetic teaching exercises providing no hardware commissioning, PLC safety certification, or clinical therapeutic dosing claims.
