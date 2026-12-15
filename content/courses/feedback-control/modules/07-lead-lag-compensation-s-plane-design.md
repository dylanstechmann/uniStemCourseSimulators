# Lead, Lag, and Lead-Lag Compensator Design in the $s$-Plane

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Phase-Lead Compensator Structure and Maximum Phase Lead

When pure proportional gain cannot place closed-loop poles at desired transient specifications $(\zeta, \omega_n)$ because the uncompensated root locus bypasses the target region $s_d$, a **first-order phase-lead compensator** reshapes the locus by adding net positive phase near $s_d$:

$$C_{\text{lead}}(s) = K_c\,\frac{s + z_c}{s + p_c} = K_c\,\frac{1}{\alpha}\,\frac{\alpha\tau s + 1}{\tau s + 1}, \qquad 0 < z_c < p_c, \quad \alpha = \frac{z_c}{p_c} < 1.$$

Because the zero $-z_c$ sits closer to the origin than the pole $-p_c$, the phase contribution $\phi(j\omega) = \arctan(\omega/z_c) - \arctan(\omega/p_c) > 0$ peaks at the **geometric mean frequency** $\omega_m = \sqrt{z_c p_c}$, where the maximum achievable phase lead $\phi_m$ depends solely on the pole-zero ratio $\alpha = z_c/p_c$:

$$\sin\phi_m = \frac{1 - \alpha}{1 + \alpha} \iff \alpha = \frac{1 - \sin\phi_m}{1 + \sin\phi_m}, \qquad |C_{\text{lead}}(j\omega_m)| = \frac{K_c}{\sqrt{\alpha}}\quad (\text{zero-DC form } K_c \frac{1+\tau s}{1+\alpha\tau s}\text{ scaled by } \alpha).$$

At high frequencies ($\omega \gg p_c$), a lead compensator amplifies signals by $1/\alpha$ relative to DC, so excessive single-stage phase lead ($\phi_m > 65^\circ$, $\alpha < 0.05$) magnifies sensor noise and risks actuator saturation; two cascaded moderate lead stages are preferred when large phase boost is needed.

## 2. Root-Locus Angle-Deficiency Design Method

To force the closed-loop locus through a desired complex pole $s_d = -\sigma_d + j\omega_d$:
1. Evaluate the open-loop phase $\angle G_p(s_d)$ at $s_d$. The required compensator phase contribution is the **angle deficiency**:
   $$\phi_{\text{req}} = 180^\circ - \angle G_p(s_d) \quad (\text{mod } 360^\circ).$$
2. Place the lead zero $-z_c$ and pole $-p_c$ on the negative real axis so that $\angle(s_d + z_c) - \angle(s_d + p_c) = \phi_{\text{req}}$. A canonical geometric choice sets $z_c$ directly beneath $s_d$ ($z_c = \sigma_d$, contributing $+90^\circ$ so pole angle is $90^\circ - \phi_{\text{req}}$) or bisects the angle from $s_d$ to the origin for minimum $\alpha$ distortion.
3. Compute the required compensator gain $K_c$ from the magnitude condition $|C_{\text{lead}}(s_d)G_p(s_d)| = 1$.

## 3. Phase-Lag Compensation for Steady-State Accuracy

When transient poles are already satisfactory on the uncompensated locus—or after a lead stage establishes speed—but the steady-state error constant ($K_p$ or $K_v$) is too small by a factor $\beta > 1$, a **phase-lag compensator** boosts DC gain without materially disturbing dominant poles:

$$C_{\text{lag}}(s) = \frac{s + z_{\text{lag}}}{s + p_{\text{lag}}}, \qquad 0 < p_{\text{lag}} < z_{\text{lag}}, \quad \beta = \frac{z_{\text{lag}}}{p_{\text{lag}}} > 1.$$

Placing both $z_{\text{lag}}$ and $p_{\text{lag}}$ very close to the origin ($z_{\text{lag}} \ll |s_d|$) ensures that at the dominant closed-loop pole $s_d$:
- The angle contribution $\angle(s_d + z_{\text{lag}}) - \angle(s_d + p_{\text{lag}}) \approx 0^\circ$ (typically within $-2^\circ$ to $-5^\circ$), and
- The magnitude ratio $|(s_d + z_{\text{lag}})/(s_d + p_{\text{lag}})| \approx 1$,
while at $s \to 0$ the loop gain multiplies by $\frac{z_{\text{lag}}}{p_{\text{lag}}} = \beta$! Caution: the near-origin closed-loop pole near $-p_{\text{lag}}$ creates a small slow tail in the step response (though its residue is tiny when $z_{\text{lag}} \approx p_{\text{lag}}$ relative to $s_d$). Combining a lead stage with a lag stage produces a **lead-lag compensator** meeting both fast transient response and tight steady-state tracking.

## 4. Worked Example: Synthetic Lead-Lag Synthesis on a Double-Integrator Plant

Consider a synthetic frictionless positioning stage $G_p(s) = \frac{1}{s^2}$ whose uncompensated locus lies strictly on the $j\omega$-axis (marginally unstable for all $K > 0$). Suppose we desire dominant poles at $s_d = -2.0 + j2.0\text{ rad/s}$ ($\zeta = 0.707$, $\omega_n = 2.828\text{ rad/s}$) and velocity error constant $K_v \ge 10\text{ s}^{-1}$ (or finite acceleration constant $K_a$).
- At $s_d = -2 + j2$, $\angle G_p(s_d) = -2 \times 135^\circ = -270^\circ \equiv +90^\circ$. Satisfying $\angle C_{\text{lead}}(s_d) + 90^\circ = 180^\circ$ requires a lead phase contribution of $\phi_{\text{req}} = 90^\circ$. Choosing $z_c = 1.0$ gives $\angle(s_d + 1) = \angle(-1 + j2) = 116.57^\circ$, so the pole must sit at $\angle(s_d + p_c) = 116.57^\circ - 90^\circ = 26.57^\circ$, yielding $p_c = 2.0 + \frac{2.0}{\tan 26.57^\circ} = 6.00$ ($\alpha = 1/6$, $\phi_m = \arcsin(5/7) = 45.58^\circ$).
- By the magnitude condition, $K_c = \frac{|s_d|^2 |s_d + 6|}{|s_d + 1|} = \frac{8 \times \sqrt{20}}{\sqrt{5}} = 16.0$. The third real pole sits at $s = -2.0$ (since $s^3 + 6s^2 + 16s + 16 = (s+2)(s^2+4s+8)$), giving $K_a = 16/6 = 2.667\text{ s}^{-2}$. Adding a lag stage $\frac{s + 0.15}{s + 0.03}$ ($\beta = 5.0$) raises $K_a$ fivefold to $13.33\text{ s}^{-2}$ while shifting angle at $s_d$ by only $-1.9^\circ$.

## 5. Model Assumptions and Scope Boundaries

Lead-lag pole-zero placement relies on accurate knowledge of plant pole locations near crossover and assumes actuators tolerate high-frequency gain amplification $1/\alpha$ without saturating. All parameters are synthetic design exercises.
