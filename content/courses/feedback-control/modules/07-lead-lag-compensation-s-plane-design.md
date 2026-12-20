# Lead, Lag, and Lead-Lag Compensator Design in the $s$-Plane

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. Compensator Transfer Functions and Classical Motivation

Pure proportional gain shifts closed-loop poles strictly along the fixed uncompensated root locus, leaving speed, damping, and steady-state accuracy rigidly coupled. Dynamic first-order compensators break that coupling by inserting one real pole and one real zero:

$$C_{\text{lead}}(s) = K_c\,\frac{s + z_c}{s + p_c} = K_0\,\frac{T s + 1}{\alpha T s + 1} \quad \left(0 < z_c < p_c,\;\; \alpha = \frac{z_c}{p_c} < 1,\;\; T = \frac{1}{z_c}\right),$$

$$C_{\text{lag}}(s) = K_c\,\frac{s + z_{\text{lag}}}{s + p_{\text{lag}}} = K_0\,\frac{\beta T_L s + 1}{T_L s + 1} \quad \left(0 < p_{\text{lag}} < z_{\text{lag}},\;\; \beta = \frac{z_{\text{lag}}}{p_{\text{lag}}} > 1,\;\; T_L = \frac{1}{p_{\text{lag}}}\right).$$

Here $K_0 = K_c \alpha$ (lead) or $K_0 = K_c \beta$ (lag) is the DC gain at $s = 0$. Physically, a **phase-lead** network approximates band-limited derivative action (adding positive phase near crossover to accelerate settling and boost phase margin), whereas a **phase-lag** network approximates band-limited integral action (raising low-frequency gain by $\beta$ to cut steady-state error without destabilizing crossover).

## 2. First-Principles Derivation: Maximum Phase Lead, Lag Phase Budget, and Lead-Lag Synthesis

### 2.1 Exact Derivation of Maximum Phase Lead $\phi_m$ and Geometric-Mean Frequency $\omega_m$

Write the unity-DC-gain lead factor as $F_{\text{lead}}(j\omega) = \frac{1 + j\omega T}{1 + j\omega\alpha T}$ with $0 < \alpha < 1$. Its phase shift is $\phi(\omega) = \arctan(\omega T) - \arctan(\omega\alpha T) > 0$. Applying the tangent-difference identity $\tan(A - B) = \frac{\tan A - \tan B}{1 + \tan A \tan B}$ gives:

$$\tan\phi(\omega) = \frac{\omega T - \omega\alpha T}{1 + \alpha\omega^2 T^2} = \frac{(1 - \alpha)\omega T}{1 + \alpha\omega^2 T^2}.$$

To locate the maximum phase frequency $\omega_m$, differentiate $\tan\phi(\omega)$ with respect to dimensionless frequency $u = \omega T$ and set the derivative to zero:

$$\frac{d}{du}\!\left(\frac{(1 - \alpha)u}{1 + \alpha u^2}\right) = (1 - \alpha)\,\frac{(1 + \alpha u^2) - u(2\alpha u)}{(1 + \alpha u^2)^2} = \frac{(1 - \alpha)(1 - \alpha u^2)}{(1 + \alpha u^2)^2} = 0.$$

Solving $1 - \alpha u_m^2 = 0$ yields $u_m = \frac{1}{\sqrt{\alpha}}$, proving that peak phase lead always occurs at the **geometric mean** of the zero and pole break frequencies:

$$\omega_m = \frac{1}{T\sqrt{\alpha}} = \sqrt{z_c\,p_c}.$$

Substituting $u_m = 1/\sqrt{\alpha}$ back into $\tan\phi(\omega)$ gives $\tan\phi_m = \frac{1 - \alpha}{2\sqrt{\alpha}}$. Constructing a right triangle with opposite side $1 - \alpha$ and adjacent side $2\sqrt{\alpha}$ has hypotenuse $\sqrt{(1 - \alpha)^2 + 4\alpha} = \sqrt{(1 + \alpha)^2} = 1 + \alpha$, immediately proving the exact sine relation and its inverse:

$$\sin\phi_m = \frac{1 - \alpha}{1 + \alpha} \iff \alpha = \frac{1 - \sin\phi_m}{1 + \sin\phi_m}.$$

Evaluating the gain magnitude of $F_{\text{lead}}(j\omega)$ at $\omega = \omega_m$ gives:

$$\bigl|F_{\text{lead}}(j\omega_m)\bigr| = \sqrt{\frac{1 + u_m^2}{1 + \alpha^2 u_m^2}} = \sqrt{\frac{1 + 1/\alpha}{1 + \alpha}} = \frac{1}{\sqrt{\alpha}} \implies +10\log_{10}\!\left(\frac{1}{\alpha}\right)\text{ dB}.$$

Thus at $\omega_m$, the lead network delivers *exactly half* of its total high-frequency decibel boost $20\log_{10}(1/\alpha)$. Consequently, in frequency-domain synthesis, one locates the new crossover $\omega_{gc}'$ where the uncompensated plant has magnitude $-10\log_{10}(1/\alpha)\text{ dB}$ (i.e., $|G_p(j\omega_{gc}')| = \sqrt{\alpha}$) and places $\omega_m = \omega_{gc}'$ so $z_c = \omega_{gc}'\sqrt{\alpha}$ and $p_c = \omega_{gc}'/\sqrt{\alpha}$. Because high-frequency sensor noise is amplified by $1/\alpha$, single-stage lead designs rarely exceed $\phi_m \approx 60^\circ$ ($\alpha \approx 0.072$, $1/\alpha \approx 13.9$); larger phase boosts are split across two cascaded moderate stages.

### 2.2 Lag Compensator Low-Frequency Gain Boost Without Degrading Crossover Phase

Write the unity-high-frequency lag compensator as $C_{\text{lag}}(s) = \frac{s + z_{\text{lag}}}{s + p_{\text{lag}}}$ with $0 < p_{\text{lag}} < z_{\text{lag}}$ and $\beta = z_{\text{lag}}/p_{\text{lag}} > 1$. At DC ($s = 0$), $C_{\text{lag}}(0) = z_{\text{lag}}/p_{\text{lag}} = \beta$, multiplying the static error constant ($K_p$, $K_v$, or $K_a$) by $\beta$. At high frequencies near gain crossover $\omega_{gc} \gg z_{\text{lag}}$, factor $j\omega$ out of numerator and denominator:

$$C_{\text{lag}}(j\omega_{gc}) = \frac{1 - j(z_{\text{lag}}/\omega_{gc})}{1 - j(p_{\text{lag}}/\omega_{gc})} \implies \bigl|C_{\text{lag}}(j\omega_{gc})\bigr| \approx 1, \qquad \phi_{\text{lag}}(\omega_{gc}) \approx -\arctan\!\left(\frac{z_{\text{lag}}}{\omega_{gc}}\right) + \arctan\!\left(\frac{p_{\text{lag}}}{\omega_{gc}}\right).$$

Using the small-angle expansion $\arctan(x) \approx x$ gives the tight phase-loss budget:

$$\phi_{\text{lag}}(\omega_{gc}) \approx -\frac{180^\circ}{\pi}\,\frac{z_{\text{lag}}}{\omega_{gc}}\!\left(1 - \frac{1}{\beta}\right).$$

Choosing $z_{\text{lag}} \le \omega_{gc}/10$ (one decade below crossover) bounds the phase penalty strictly below $5.7^\circ$ for *any* $\beta > 1$! Equivalently, writing $C_{\text{lag}}(s) = \frac{1}{\beta}\frac{\beta T_L s + 1}{T_L s + 1}$ leaves DC gain unchanged while attenuating high-frequency gain by $1/\beta$ ($-20\log_{10}\beta\text{ dB}$) to pull crossover $\omega_{gc}$ downward into a higher-phase region of $G_p(j\omega)$.

### 2.3 Root-Locus Angle-Deficiency and Lead-Lag Synthesis

In the $s$-plane, forcing the root locus through desired dominant poles $s_d = -\sigma_d + j\omega_d$ proceeds in three exact steps:
1. Compute the **angle deficiency** $\phi_{\text{req}} = 180^\circ - \angle G_p(s_d) \pmod{360^\circ}$.
2. Choose $z_c$ and $p_c$ on the negative real axis so $\angle(s_d + z_c) - \angle(s_d + p_c) = \phi_{\text{req}}$ (either placing $z_c = \sigma_d$ directly beneath $s_d$ so $\angle(s_d + p_c) = 90^\circ - \phi_{\text{req}}$, or using the angle-bisector construction to maximize $\alpha = z_c/p_c$ and minimize noise gain).
3. Set gain $K_c = 1 / \bigl(|G_p(s_d)| \cdot |s_d + z_c| / |s_d + p_c|\bigr)$ from the magnitude condition, then cascade a near-origin lag stage $C_{\text{lag}}(s)$ with $z_{\text{lag}} \ll |s_d|$ if static error $e_{ss}$ remains above specification, forming a combined **lead-lag compensator**.

## 3. Quantitative Scaling & Regime Comparison Table

| Compensator Stage | Pole–Zero Ordering | Crossover Magnitude & Phase Effect | DC Error Constant Effect | Bandwidth & Noise Trade-Off |
| --- | --- | --- | --- | --- |
| Phase-Lead ($\alpha = z_c/p_c < 1$) | $0 < z_c < p_c$ | $+\phi_m = \arcsin\frac{1-\alpha}{1+\alpha}$ at $\omega_m = \sqrt{z_c p_c}$; boost $1/\sqrt{\alpha}$ | Unchanged if $K_0$ fixed; raised if $K_c$ fixed | Raises $\omega_{BW}$, faster $t_s$; amplifies HF noise by $1/\alpha$ |
| Phase-Lag ($\beta = z_{\text{lag}}/p_{\text{lag}} > 1$) | $0 < p_{\text{lag}} < z_{\text{lag}} \ll \omega_{gc}$ | Gain $\approx 1$ (or $1/\beta$ attenuated); phase loss $< 6^\circ$ if $z_{\text{lag}} \le \omega_{gc}/10$ | Multiplies $K_p, K_v, K_a$ by $\beta$ | Preserves or lowers $\omega_{BW}$; attenuates HF noise; adds slow tail |
| Lead-Lag Cascade | $p_{\text{lag}} < z_{\text{lag}} \ll z_c < p_c$ | Lead supplies $+\phi_m$ at $\omega_{gc}'$; lag holds low-freq slope | Boosts DC accuracy by $\beta$ independently | Decouples fast transient speed from tight steady-state tracking |
| Two-Stage Lead | Identical $\alpha_1 = \alpha_2 = \sqrt{\alpha_{\text{eff}}}$ | Doubles peak lead $2\phi_{m,1}$ with smaller single-stage spread | Same total $1/\alpha_{\text{eff}}$ HF gain | Required when single-stage $\phi_{\text{req}} > 65^\circ$ |

## 4. Worked Example: Synthetic Lead-Lag Synthesis on a Double-Integrator Plant

Consider a synthetic frictionless positioning stage $G_p(s) = \frac{1}{s^2}$ whose uncompensated locus stays on the $j\omega$-axis for all $K > 0$. Target dominant poles at $s_d = -2.0 + j2.0\text{ rad/s}$ ($\zeta = 0.707$, $\omega_n = 2.828\text{ rad/s}$) and high acceleration constant $K_a \ge 12\text{ s}^{-2}$.
- **Lead angle deficiency:** At $s_d = -2 + j2$, $\angle G_p(s_d) = -2(135^\circ) = -270^\circ \equiv +90^\circ$, requiring $\phi_{\text{req}} = 90^\circ$. Choosing $z_c = 1.0$ yields $\angle(s_d + 1) = \angle(-1 + j2) = 116.57^\circ$, so $\angle(s_d + p_c) = 116.57^\circ - 90^\circ = 26.57^\circ \implies p_c = 2.0 + \frac{2.0}{\tan 26.57^\circ} = 6.00$. Here $\alpha = 1/6$, $\omega_m = \sqrt{6} = 2.449\text{ rad/s}$, and $\phi_m = \arcsin(5/7) = 45.58^\circ$.
- **Magnitude condition and lag boost:** $K_c = \frac{|s_d|^2|s_d + 6|}{|s_d + 1|} = \frac{8\sqrt{20}}{\sqrt{5}} = 16.0$. Expanding $s^3 + 6s^2 + 16s + 16 = (s + 2)(s^2 + 4s + 8)$ reveals a third closed-loop pole at $s = -2.0$ and $K_a = 16/6 = 2.667\text{ s}^{-2}$. Cascading lag stage $\frac{s + 0.15}{s + 0.03}$ ($\beta = 5.0$) raises $K_a$ fivefold to $13.33\text{ s}^{-2}$ while shifting angle at $s_d$ by only $-1.9^\circ$.

## 5. Model Breakdown & Physical Confounders

1. **Slow settling tail from lag pole-zero dipole:** Although a near-origin lag pole $-p_{\text{lag}}$ almost cancels $-z_{\text{lag}}$, its closed-loop pole sits close to $-z_{\text{lag}}$ with small but nonzero residue; on precision step commands, this creates a persistent $1\%\text{–}3\%$ slow tail that degrades strict $2\%$ settling time unless $z_{\text{lag}}$ is placed judiciously.
2. **High-frequency actuator saturation from aggressive lead ($\alpha \ll 0.1$):** Because $C_{\text{lead}}$ boosts step edges and sensor noise by $1/\alpha$, demanding $\phi_m > 65^\circ$ from one stage saturates amplifier voltage rails and erodes effective phase margin via describing-function gain reduction.
3. **Crossover shift under unmodeled plant poles:** Placing $\omega_m = \omega_{gc}'$ assumes $|G_p(j\omega)|$ is known accurately at the elevated crossover; an unmodeled high-frequency resonance or transport delay shifts $\omega_{gc}'$ away from $\omega_m$, forfeiting peak lead phase right where it is needed most.
4. **Right-half-plane zero obstruction:** Adding phase lead cannot stabilize an arbitrary bandwidth above a plant RHP zero $z_{\text{rhp}}$ because the lead gain boost pushes $\omega_{gc}'$ closer to $z_{\text{rhp}}$, where the RHP zero adds rapid phase lag that cancels the lead boost.

All transfer functions and design numbers here are original synthetic educational examples carrying no hardware commissioning, PLC safety certification, or clinical therapeutic dosing claims.
