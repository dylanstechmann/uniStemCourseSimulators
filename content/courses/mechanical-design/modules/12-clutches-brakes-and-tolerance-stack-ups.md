# Clutches, Brakes, and Precision Tolerance Stack-Ups

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no automotive braking certification (FMVSS/ECE) or metrology-lot release sign-off.

## 1. Annular Disk Clutches and Brakes: Uniform Wear vs. Uniform Pressure

Friction clutches and caliper/disk brakes couple shafts or absorb kinetic energy via normal clamping force $F$ acting across $N$ friction interface pairs between inner radius $r_i$ and outer radius $r_o$ with friction coefficient $f$. Two bounding pressure profiles govern torque capacity $T$:

1. **Uniform Pressure (new, rigid, un-worn linings, $p = F / [\pi(r_o^2 - r_i^2)]$):**
   $$T_{\text{press}} = \frac{2}{3}\,N\,f\,F\,\frac{r_o^3 - r_i^3}{r_o^2 - r_i^2}.$$
2. **Uniform Wear (run-in linings, $p(r)\,r = p_{\max}\,r_i = \text{const}$, since wear rate $\propto p\,v \propto p\,r$):**
   Integrating radial strips yields $F = 2\pi\,p_{\max}\,r_i\,(r_o - r_i)$ and torque capacity:
   $$T_{\text{wear}} = \frac{1}{2}\,N\,f\,F\,(r_o + r_i).$$

Notice that **uniform wear is always more conservative** ($T_{\text{wear}} < T_{\text{press}}$) because outer-radius wear shifts contact pressure inward toward $r_i$, shrinking the effective friction moment arm! Designers therefore size clutches using $T_{\text{wear}}$ after run-in. Furthermore, because $p_{\max}$ rises sharply if $r_i$ becomes too small, maximum torque at fixed $r_o$ and allowable $p_{\max}$ occurs near $r_i / r_o = 1/\sqrt{3} \approx 0.577$.

## 2. Frictional Heat Dissipation per Engagement

Stopping a rotating inertia $I_{\text{eq}}$ from $\omega_1$ to $\omega_2$ (or slipping under constant torque) converts mechanical energy $E_c$ directly into heat inside the drum or rotor of mass $m_d$ and specific heat $c_p$. Neglecting convective cooling during a brief single stop ($t \sim 0.5\text{–}3\text{ s}$), the adiabatic bulk temperature rise is:

$$\Delta T = \frac{E_c}{m_d\,c_p} \quad [\text{K}],$$

which must remain safely below lining fade temperatures and thermal-cracking thresholds.

## 3. Worst-Case vs. Statistical RSS Tolerance Stack-Ups

Every fabricated component varies within bilateral tolerances $\pm t_j$. Along a 1D assembly loop $G = \sum_j s_j\,X_j$ (with sensitivity signs $s_j = \pm 1$ from the vector loop closure), the nominal gap is $G_{\text{nom}} = \sum_j s_j\,\mu_j$. Two stack-up bounds govern assembly clearance:

- **Worst-Case (Arithmetic) Stack:** Assumes every component sits simultaneously at its extreme tolerance limit:
  $$T_{\text{WC}} = \sum_{j=1}^{k} |s_j|\,t_j, \qquad G \in [G_{\text{nom}} - T_{\text{WC}}, \; G_{\text{nom}} + T_{\text{WC}}].$$
- **Root-Sum-Square (RSS) Statistical Stack:** If component dimensions $X_j$ are **independent** random variables centered near nominal with $t_j = 3\sigma_j$ ($C_p \ge 1.0$), variances add:
  $$\sigma_{\text{asm}} = \sqrt{\sum_{j=1}^{k} s_j^2\,\sigma_j^2}, \qquad T_{\text{RSS}} = 3\,\sigma_{\text{asm}} = \sqrt{\sum_{j=1}^{k} s_j^2\,t_j^2}.$$

RSS shrinks the predicted assembly spread dramatically as part count $k$ grows, lowering machining cost—but fails if parts come from drifted, correlated, or skewed tool batches ($C_{pk} < 1.0$).

## 4. Worked Example: Disk Clutch and 4-Part Tolerance Stack

Consider a single-plate double-sided clutch ($N = 2$ friction faces, $f = 0.30, F = 4000\text{ N}, r_i = 50.0\text{ mm}, r_o = 90.0\text{ mm}$):

1. **Uniform wear vs. uniform pressure:**
   $$T_{\text{wear}} = 0.5(2)(0.30)(4000)(0.090 + 0.050) = 168.0\text{ N}\cdot\text{m}, \qquad T_{\text{press}} = \frac{2}{3}(2)(0.30)(4000)\frac{0.090^3 - 0.050^3}{0.090^2 - 0.050^2} = 173.7\text{ N}\cdot\text{m}.$$
2. **4-part tolerance stack ($t = \pm 0.10, \pm 0.05, \pm 0.05, \pm 0.05\text{ mm}$):**
   Worst-case half-band is $T_{\text{WC}} = 0.250\text{ mm}$, whereas independent RSS half-band is $T_{\text{RSS}} = \sqrt{0.10^2 + 3(0.05)^2} = 0.1323\text{ mm}$.

## 5. Model Assumptions and Scope Boundaries

Uniform-wear clutch theory assumes rigid pressure plates, speed-independent dry friction $f$, and uniform heat partition into the rotor mass. RSS tolerance stacks require statistical independence and centered process distributions; correlated lot shifts invalidate pure RSS predictions. All examples are synthetic teaching models.
