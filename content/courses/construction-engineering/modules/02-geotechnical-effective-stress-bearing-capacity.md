# Geotechnical Foundations I: Effective Stress, Terzaghi Bearing Capacity, and Eccentricity

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, geotechnical site clearance, or permit authority.

## 1. Effective Stress and Shallow-Footing Bearing Capacity

Soil is a three-phase porous skeleton of mineral grains, pore water, and air. Terzaghi's effective stress principle establishes that shear strength and compression of saturated soil depend on **effective vertical stress** $\sigma'_v = \sigma_v - u$, where $\sigma_v = \sum \gamma_i z_i$ is total overburden stress and $u = \gamma_w h_w$ ($\gamma_w = 9.81\text{ kN/m}^3$) is hydrostatic pore pressure. Below a static water table, effective stress increases at the buoyant unit weight $\gamma' = \gamma_{\text{sat}} - \gamma_w$, so rising groundwater lowers $\sigma'_v$ and bearing resistance without changing total overburden.

For a rigid footing of width $B$ and embedment depth $D_f$ bearing on soil with effective cohesion $c'$, friction angle $\phi'$, and bearing-capacity factors $N_c, N_q, N_\gamma$, Terzaghi's general shear equation yields ultimate gross pressure $q_{\text{ult}}$:

$$q_{\text{ult}} = c' N_c s_c + \bar{q} N_q + \frac{1}{2} \gamma' B N_\gamma s_\gamma, \qquad q_{\text{allow}} = \frac{q_{\text{ult}}}{\text{FS}},$$

where $\bar{q} = \sigma'_v(D_f)$ is effective base overburden, and shape factors equal $(s_c, s_\gamma) = (1.0, 1.0)$ for a continuous strip or $(1.3, 0.8)$ for a square pad. In undrained saturated clay ($\phi_u = 0$, $N_q = 1$, $N_\gamma = 0$, $N_c = 5.14\text{–}5.7$), capacity is nearly insensitive to $B$; in dry sand ($c' = 0$), capacity grows linearly with $D_f$ and $B$ and falls sharply when groundwater rises within depth $B$ beneath the footing.

## 2. Footing Eccentricity, Kern Limits, and Overturning

A rectangular footing ($B \times L$) carrying vertical load $P$ and moment $M$ along width $B$ has load eccentricity $e = M / P$. Under rigid-footing linear contact:

$$q_{\max,\min} = \frac{P}{B L}\left(1 \pm \frac{6 e}{B}\right) \quad \left(e \le \frac{B}{6}\right), \qquad q_{\max} = \frac{2 P}{3 L (B/2 - e)} \quad \left(\frac{B}{6} < e < \frac{B}{2}\right).$$

Inside the **middle-third kern** ($e \le B/6$), the full base stays compressed ($q_{\min} \ge 0$). Beyond $B/6$, soil cannot resist tension, causing lift-off and compressing contact to $B_{\text{eff}} = 3(B/2 - e)$. Independently, overturning stability compares resisting and overturning toe moments via $\text{FS}_{\text{OT}} = M_R / M_O$.

## 3. First-Principles Derivation: Effective Stress, Mohr–Coulomb Obliquity, Rankine Earth Pressure, and Prandtl–Terzaghi Bearing Factors

### 3.1 Intergranular Force Balance for Effective Stress

Pass a horizontal wavy plane of gross area $A$ exclusively through grain-to-grain contacts (total contact area $A_c$, fraction $a_c = A_c / A$) and water-filled voids ($A - A_c$). Balancing vertical total load $P = \sigma A$ against intergranular normal forces $\sum F_{n,i}$ and isotropic pore pressure $u$ gives:

$$\sigma A = \sum F_{n,i} + u(A - A_c) \implies \sigma = \frac{\sum F_{n,i}}{A} + u(1 - a_c).$$

Defining skeleton stress $\sigma' = \sum F_{n,i} / A$, minuscule mineral contact fractions ($a_c < 0.01$) drive $1 - a_c \to 1$, recovering Terzaghi's exact law $\sigma' = \sigma - u$ and submerged gradient $d\sigma'_v / dz = \gamma_{\text{sat}} - \gamma_w = \gamma'$.

### 3.2 Mohr–Coulomb Shear Envelope and Principal-Stress Failure Relation

At incipient failure under Mohr–Coulomb strength $\tau_f = c' + \sigma' \tan\phi'$, the Mohr effective-stress circle of center $p' = (\sigma'_1 + \sigma'_3)/2$ and radius $q' = (\sigma'_1 - \sigma'_3)/2$ is tangent to the failure line, whose horizontal intercept lies at $-c'\cot\phi'$. Right-triangle geometry from that intercept to the circle center and tangency point yields:

$$\sin\phi' = \frac{q'}{p' + c'\cot\phi'} = \frac{(\sigma'_1 - \sigma'_3)/2}{(\sigma'_1 + \sigma'_3)/2 + c'\cot\phi'}.$$

Solving for $\sigma'_1$ and applying $\frac{1 + \sin\phi'}{1 - \sin\phi'} = \tan^2(45^\circ + \phi'/2)$ establishes the general failure relation:

$$\sigma'_1 = \sigma'_3 \tan^2\!\left(45^\circ + \frac{\phi'}{2}\right) + 2 c' \tan\!\left(45^\circ + \frac{\phi'}{2}\right),$$

with slip planes inclined at $\theta_f = 45^\circ + \phi'/2$ from the major principal plane.

### 3.3 Rankine Active and Passive Lateral Earth Pressures

Behind a smooth vertical retaining wall of height $H$, vertical and horizontal planes are principal planes ($\sigma'_v, \sigma'_h$):
- **Active state (wall yields outward, $\sigma'_v = \sigma'_1$, $\sigma'_{ha} = \sigma'_3$):**
  $$K_a = \frac{1 - \sin\phi'}{1 + \sin\phi'} = \tan^2\!\left(45^\circ - \frac{\phi'}{2}\right), \qquad \sigma'_{ha}(z) = K_a \sigma'_v(z) - 2 c' \sqrt{K_a}.$$
  For dry cohesionless backfill ($\sigma'_v = \gamma z$, $c' = 0$) over wall panel width $L$, integrating triangular pressure gives active thrust $P_a = \frac{1}{2} K_a \gamma H^2 L$ at elevation $H/3$ and overturning toe moment:
  $$M_O = \int_0^H (H - z)\,K_a \gamma z L\,dz = \frac{1}{6} K_a \gamma H^3 L.$$
- **Passive state (wall pushes into soil, $\sigma'_{hp} = \sigma'_1$, $\sigma'_v = \sigma'_3$):**
  $$K_p = \frac{1 + \sin\phi'}{1 - \sin\phi'} = \tan^2\!\left(45^\circ + \frac{\phi'}{2}\right) = \frac{1}{K_a}, \qquad \sigma'_{hp}(z) = K_p \sigma'_v(z) + 2 c' \sqrt{K_p}.$$
  In cohesive backfill, tension cracks extend to depth $z_c = 2 c' / (\gamma \sqrt{K_a})$.

### 3.4 Prandtl–Reissner Log-Spiral Equilibrium and Terzaghi Bearing Capacity

Plastic shear beneath a strip footing links an active wedge under the base, a radial Prandtl fan bounded by a logarithmic spiral $r(\theta) = r_0 \exp(\theta \tan\phi')$ (whose resultant intergranular traction passes directly through the spiral pole), and a passive Rankine exit wedge under surcharge $\bar{q}$. Rotating principal stress by $\pi/2$ through the radial fan amplifies stress by $\exp(\pi \tan\phi')$ across the active-to-passive ratio $K_p$, yielding exact weightless Prandtl–Reissner factors:

$$N_q = e^{\pi \tan\phi'} \tan^2\!\left(45^\circ + \frac{\phi'}{2}\right), \qquad N_c = (N_q - 1)\cot\phi'.$$

Taking $\phi' \to 0$ via L'Hôpital's rule recovers Prandtl's exact undrained clay factor $N_c = 2 + \pi = 5.1416$. Superposing soil self-weight beneath the base contributes $\frac{1}{2}\gamma' B N_\gamma$ (with rough-base Terzaghi tables raising $N_c$ slightly to $5.7$ at $\phi' = 0$), giving $q_{\text{ult}} = c' N_c s_c + \bar{q} N_q + \frac{1}{2}\gamma' B N_\gamma s_\gamma$.

## 4. Worked Example: Square Footing Under Flooding and Rankine Overturning

Evaluate synthetic square footing `SynthPad-2` ($B = L = 2.50\text{ m}$, $D_f = 1.20\text{ m}$, $c' = 12.0\text{ kPa}$, $\gamma = 18.5\text{ kN/m}^3$, $\gamma_{\text{sat}} = 20.0\text{ kN/m}^3$, $N_c = 25.1$, $N_q = 12.7$, $N_\gamma = 9.7$, $s_c = 1.3$, $s_\gamma = 0.8$).

1. **Dry baseline ($D_w > D_f + B$):** $\bar{q} = 18.5(1.20) = 22.20\text{ kPa}$;
   $$q_{\text{ult}} = 12.0(25.1)(1.3) + 22.20(12.7) + 0.5(18.5)(2.50)(9.7)(0.8) = 391.56 + 281.94 + 179.45 = 852.95\text{ kPa},$$
   so $q_{\text{allow}} = 852.95 / 3.00 = 284.3\text{ kPa}$.
2. **Flooded case ($D_w = 0$):** $\gamma' = 20.0 - 9.81 = 10.19\text{ kN/m}^3$, $\bar{q} = 12.228\text{ kPa}$, dropping $q_{\text{ult,wet}} = 391.56 + 155.30 + 98.84 = 645.70\text{ kPa}$ ($24.3\%$ loss from buoyancy).
3. **Eccentricity check:** For $P = 600.0\text{ kN}$ and $M = 180.0\text{ kN}\cdot\text{m}$, $e = 0.300\text{ m} \le B/6 = 0.4167\text{ m}$, giving $q_{\max} = (600/6.25)(1 + 0.72) = 165.1\text{ kPa}$ and $q_{\min} = 26.88\text{ kPa}$.
4. **Rankine wall check:** Dry sand ($\phi' = 30^\circ$, $\gamma = 18.0\text{ kN/m}^3$) behind a $H = 3.00\text{ m}$, $L = 4.00\text{ m}$ wall has $K_a = 1/3$, $P_a = 108.0\text{ kN}$, and toe overturning moment $M_O = \frac{1}{6}(1/3)(18.0)(3.00^3)(4.00) = 108.0\text{ kN}\cdot\text{m}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Geotechnical Regime | Governing Parameter | Closed-Form Scaling | Physical Sensitivity |
| --- | --- | --- | --- |
| Undrained saturated clay | $\phi_u = 0$, $c_u > 0$ | $q_{\text{ult}} \approx c_u N_c s_c + \bar{q}$ ($N_c \approx 5.14\text{–}5.7$) | Nearly independent of width $B$; insensitive to static water rise |
| Dry cohesionless sand | $c' = 0$, $\phi' \in [30^\circ, 40^\circ]$ | $q_{\text{ult}} = \bar{q} N_q + \frac{1}{2}\gamma B N_\gamma s_\gamma$ | Steeply exponential in $\tan\phi'$; scales linearly with $D_f$ and $B$ |
| Submerged granular base | $D_w \le D_f$ | $\gamma \to \gamma' = \gamma_{\text{sat}} - \gamma_w \approx 0.5\gamma$ | Buoyancy cuts surcharge and wedge capacity by $\sim 45\%\text{–}50\%$ |
| Kern vs. lift-off footing | $e / B \le 1/6$ vs. $> 1/6$ | $q_{\max} \propto 1 + 6e/B$ vs. $(B/2 - e)^{-1}$ | Crossing $B/6$ triggers hyperbolic edge-pressure blow-up |
| Active vs. passive earth thrust | Wall yield direction | $K_a = \tan^2(45^\circ - \phi'/2)$, $K_p = 1/K_a$ | At $\phi' = 30^\circ$, $K_p/K_a = 9$, with passive mobilization needing larger movement |

## 6. Model Breakdown & Field Confounders

Classical Terzaghi bearing capacity, Rankine earth pressure, and rigid Winkler contact break down under four field confounders:
1. **Local and punching shear in loose deposits:** Loose sands or soft clays fail by local punching before a full log-spiral surface reaches ground level, cutting effective $N_c, N_q, N_\gamma$ sharply below general-shear values.
2. **Layered strata and eccentric effective-width coupling:** A soft clay layer within depth $1.5 B\text{–}2 B$ beneath a dense sand crust triggers punch-through failure, while Meyerhof effective width $B' = B - 2e$ couples eccentricity directly into $q_{\text{ult}}$.
3. **Wall friction, clogged drainage, and compaction lock-in:** Rough walls tilt thrust via Coulomb angle $\delta$, blocked weepholes add hydrostatic thrust $\frac{1}{2}\gamma_w H^2$ often exceeding $P_a$, and backfill compaction locks in stresses above $K_a$.
4. **Non-operational boundaries:** All soil values (`SynthPad-2`) are synthetic instructional inputs; real foundation design requires borings, laboratory testing, and licensed geotechnical review, with no site clearance, PE stamp, or excavation permit implied.
