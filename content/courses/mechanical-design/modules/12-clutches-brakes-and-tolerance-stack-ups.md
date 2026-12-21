# Clutches, Brakes, and Precision Tolerance Stack-Ups

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no automotive braking certification (FMVSS/ECE) or metrology-lot release sign-off.

## 1. Annular Disk Clutches and Brakes: Uniform Wear vs. Uniform Pressure

Friction clutches and caliper/disk brakes couple rotating inertias or absorb kinetic energy via axial clamping force $F$ pressing across $N$ friction interface pairs between inner radius $r_i$ and outer radius $r_o$ with Coulomb friction coefficient $f$. Two bounding radial contact-pressure distributions bracket transmitted torque capacity $T$:

1. **Uniform Pressure** (new, rigid, unworn linings with uniform $p(r) = p_0$):
   $$T_{\text{press}} = \frac{2}{3}\,N\,f\,F\,\frac{r_o^3 - r_i^3}{r_o^2 - r_i^2}.$$
2. **Uniform Wear** (run-in linings satisfying $p(r)\,r = p_{\max}\,r_i = \text{const}$):
   $$T_{\text{wear}} = \frac{1}{2}\,N\,f\,F\,(r_o + r_i).$$

Because outer-radius slip speed is faster, run-in wear removes material preferentially near $r_o$ and shifts pressure inward toward $r_i$, shrinking the effective friction radius. Consequently, **uniform wear is always more conservative** ($T_{\text{wear}} < T_{\text{press}}$) and governs design torque rating after initial break-in.

## 2. Frictional Heat Dissipation and Adiabatic Temperature Rise

Every slipping engagement or deceleration converts mechanical energy $E_c$ into interfacial heat inside the steel rotor or brake drum of mass $m_d$ and specific heat $c_p$. Over a brief single engagement ($t \sim 0.5\text{–}3\text{ s}$) where convective cooling is negligible, the **adiabatic bulk temperature rise** bounds thermal margin against lining fade and surface thermal checking:

$$\Delta T = \frac{E_c}{m_d\,c_p} \quad [\text{K}].$$

## 3. Worst-Case vs. Statistical RSS Tolerance Stack-Ups

Every machined feature varies within bilateral tolerances $\pm t_j$. Along a linearized 1D assembly loop $G = \sum_j s_j X_j$ (sensitivity signs $s_j = \pm 1$), nominal gap is $G_{\text{nom}} = \sum_j s_j \mu_j$, bounded by either deterministic **worst-case** addition ($T_{\text{WC}} = \sum |s_j| t_j$) or independent Gaussian **root-sum-square (RSS)** addition ($T_{\text{RSS}} = \sqrt{\sum s_j^2 t_j^2}$).

## 4. First-Principles Derivation

### A. Annular Clutch Torque Integrals, Optimal Ratio $r_i/r_o$, and Engagement Energy

Consider a single annular friction interface ($r_i \le r \le r_o$) under axisymmetric pressure $p(r)$. An elemental ring of radius $r$ and width $dr$ has area $dA = 2\pi r\,dr$, carrying normal load $dF = 2\pi r\,p(r)\,dr$ and friction torque $dT = f\,r\,dF = 2\pi f r^2\,p(r)\,dr$. Integrating across $[r_i, r_o]$ for both limiting regimes:

1. **Uniform Pressure ($p(r) = p_0 = \text{const}$):**
   $$F = 2\pi p_0 \int_{r_i}^{r_o} r\,dr = \pi p_0(r_o^2 - r_i^2), \qquad T_1 = 2\pi f p_0 \int_{r_i}^{r_o} r^2\,dr = \frac{2}{3}\pi f p_0(r_o^3 - r_i^3).$$
   Eliminating $p_0 = F / [\pi(r_o^2 - r_i^2)]$ and multiplying by $N$ friction faces yields $T_{\text{press}} = \frac{2}{3} N f F \frac{r_o^3 - r_i^3}{r_o^2 - r_i^2}$.
2. **Uniform Wear (Archard wear rate $\dot{w} \propto p\,v = p\,\omega r = \text{const} \implies p(r)\,r = p_{\max}\,r_i$):**
   $$F = 2\pi p_{\max} r_i \int_{r_i}^{r_o} dr = 2\pi p_{\max} r_i (r_o - r_i), \qquad T_1 = 2\pi f p_{\max} r_i \int_{r_i}^{r_o} r\,dr = \pi f p_{\max} r_i (r_o^2 - r_i^2).$$
   Eliminating $p_{\max} r_i = F / [2\pi(r_o - r_i)]$ and noting $(r_o^2 - r_i^2)/(r_o - r_i) = r_o + r_i$ recovers $T_{\text{wear}} = \frac{1}{2} N f F (r_o + r_i)$.

To prove $T_{\text{wear}} < T_{\text{press}}$ for every $0 < r_i < r_o$, form their difference:

$$T_{\text{press}} - T_{\text{wear}} = N f F\left[\frac{2(r_o^3 - r_i^3)}{3(r_o^2 - r_i^2)} - \frac{r_o + r_i}{2}\right] = N f F\,\frac{(r_o - r_i)^2}{6(r_o + r_i)} > 0.$$

Next, maximize wear-regime torque $T_1 = \pi f p_{\max} r_i (r_o^2 - r_i^2)$ over inner radius $r_i$ at fixed outer envelope $r_o$ and allowable lining pressure $p_{\max}$:

$$\frac{dT_1}{dr_i} = \pi f p_{\max}\left(r_o^2 - 3 r_i^2\right) = 0 \implies \frac{r_i}{r_o} = \frac{1}{\sqrt{3}} \approx 0.5774.$$

At $r_i < 0.577\,r_o$, peak inner pressure rises so sharply that permissible $F$ shrinks faster than friction area grows.

Now derive the exact **transient thermal energy dissipated** when a driving shaft ($I_1$, initial speed $\omega_1$) engages a driven inertia ($I_2$, initial speed $\omega_2$) under constant friction torque $T$ with zero external torques during lock-up ($0 \le t \le t_s$). Rotational Newton's second law gives $\dot{\omega}_1 = -T/I_1$ and $\dot{\omega}_2 = +T/I_2$, so relative slip speed decays linearly: $\omega_{\text{rel}}(t) = (\omega_1 - \omega_2) - T\left(\frac{1}{I_1} + \frac{1}{I_2}\right)t$, reaching zero slip at lock-up time $t_s = \frac{I_1 I_2(\omega_1 - \omega_2)}{T(I_1 + I_2)}$. Integrating instantaneous slip power $T\,\omega_{\text{rel}}(t)$ over $[0, t_s]$ yields:

$$E_c = \int_{0}^{t_s} T\,\omega_{\text{rel}}(t)\,dt = \frac{1}{2}\,T\,(\omega_1 - \omega_2)\,t_s = \frac{1}{2}\,\frac{I_1\,I_2}{I_1 + I_2}\,(\omega_1 - \omega_2)^2.$$

Notice that $E_c$ is **strictly independent of clutch torque $T$** (a higher torque locks up faster at higher peak power but dissipates identical total joules!). In the constant-speed motor limit ($I_1 \to \infty, \omega_2 = 0$), $E_c = \frac{1}{2} I_2 \omega_1^2$: exactly $50\%$ of total motor work accelerates the load while the other $50\%$ inevitably converts into clutch heat.

### B. Self-Energizing vs. Self-Locking Drum Shoe-Brake Moment Balance

Consider an internal-expanding rigid brake shoe pivoted at pin $A$ (distance $a$ from drum center $O$, radius $r$) with lining arc $[\theta_1, \theta_2]$ measured from line $OA$, actuated by force $F$ at perpendicular lever arm $c$ from pin $A$. Small shoe rotation $\delta\psi$ about $A$ compresses lining radially as $\delta_n(\theta) \propto a\sin\theta$, giving sinusoidal pressure $p(\theta) = p_a \frac{\sin\theta}{(\sin\theta)_{\max}}$. Taking moments of the normal pressure force $dN = p(\theta)\,b\,r\,d\theta$ and tangential friction force $f\,dN$ about pivot pin $A$ defines two positive geometric integrals:

$$M_N = \frac{p_a\,b\,r\,a}{(\sin\theta)_{\max}}\int_{\theta_1}^{\theta_2}\sin^2\theta\,d\theta, \qquad M_f = \frac{f\,p_a\,b\,r}{(\sin\theta)_{\max}}\int_{\theta_1}^{\theta_2}\sin\theta\,(r - a\cos\theta)\,d\theta.$$

Depending on drum rotation direction relative to pivot $A$, friction moment $M_f$ either *assists* actuation force $F$ (**self-energizing / leading shoe**) or *opposes* $F$ (**de-energizing / trailing shoe**):

$$F_{\text{self-energizing}} = \frac{M_N - M_f}{c}, \qquad F_{\text{de-energizing}} = \frac{M_N + M_f}{c}.$$

Because $M_f \propto f$, a self-energizing shoe dramatically amplifies braking torque per unit pedal force—but creates a dangerous **self-locking instability** whenever $M_f \ge M_N$ ($F \le 0$): the shoe grabs violently into the drum without external actuation. Safe brake geometry must maintain $M_f < 0.7\,M_N$ even at the highest wet/hot friction spike $f_{\max}$.

### C. Worst-Case vs. Statistical RSS Tolerance Stack-Up with Covariance & Drift

Let an assembly clearance $G = g(X_1, \dots, X_k)$ be expanded linearly around nominal dimensions $\mu_j$ with sensitivities $s_j = \partial g / \partial X_j$ ($s_j = \pm 1$ for 1D stacks): $\Delta G = \sum_{j=1}^k s_j\,\Delta X_j$.

- **Deterministic Worst-Case:** Bounding $|\Delta X_j| \le t_j$ yields the exact triangle-inequality envelope $T_{\text{WC}} = \sum_{j=1}^k |s_j|\,t_j$ (guaranteed $100\%$ assembly yield regardless of distribution shape, but tightening each part tolerance as $t_j \propto 1/k$ drives machining costs sharply upward).
- **Exact Variance Propagation:** Treating $\Delta X_j$ as random variables with standard deviations $\sigma_j$ and pairwise covariances $\operatorname{Cov}(X_i, X_j) = \rho_{ij}\sigma_i\sigma_j$:
  $$\sigma_G^2 = \operatorname{Var}\!\left(\sum_{j=1}^k s_j X_j\right) = \sum_{j=1}^k s_j^2\,\sigma_j^2 + 2\sum_{1 \le i < j \le k} s_i s_j\,\rho_{ij}\,\sigma_i\sigma_j.$$
  Only when components are **mutually independent** ($\rho_{ij} = 0$) and **process-centered** at nominal ($C_{pk} = C_p = t_j / (3\sigma_j)$) does variance collapse to the pure **RSS half-band** ($99.73\%$ yield for Gaussian parts):
  $$T_{\text{RSS}} = 3\,\sigma_G = \sqrt{\sum_{j=1}^k s_j^2\,t_j^2}.$$
  For $k$ identical parts ($t_j = t$), $T_{\text{RSS}} / T_{\text{WC}} = 1 / \sqrt{k}$ (cutting predicted stack spread by $50\%$ at $k = 4$ and $68\%$ at $k = 10$). When real machine-tool wear causes mean shifts of up to $1.5\sigma$, empirical **modified RSS (Bender's inflation factor $C_f \approx 1.5$)** or Monte Carlo sampling corrects for optimistic independence assumptions.

## 5. Quantitative Scaling & Regime Comparison

| Subsystem / Tolerance Model | Controlling Condition | Governing Relation | Practical Risk / Trade-Off |
| --- | --- | --- | --- |
| Uniform-pressure clutch | Rigid new lining, $p = \text{const}$ | $T_{\text{press}} = \frac{2}{3} N f F \frac{r_o^3 - r_i^3}{r_o^2 - r_i^2}$ | Overestimates run-in torque capacity |
| Uniform-wear clutch | Run-in lining, $p r = \text{const}$ | $T_{\text{wear}} = \frac{1}{2} N f F (r_o + r_i)$, optimal $r_i / r_o = 0.577$ | Standard conservative rating |
| Self-energizing shoe brake | $M_f$ assists $F$ ($M_f < M_N$) | $F = (M_N - M_f) / c$ | Violent grab / self-lock if $M_f \ge M_N$ |
| Worst-case 1D stack | Zero-defect safety fits | $T_{\text{WC}} = \sum |s_j| t_j$ | High precision cost as part count $k$ grows |
| Statistical RSS stack | Independent, centered ($\rho_{ij} = 0, C_{pk} \ge 1$) | $T_{\text{RSS}} = \sqrt{\sum s_j^2 t_j^2} = T_{\text{WC}} / \sqrt{k}$ (equal $t$) | Non-conservative if batches drift or correlate |

## 6. Worked Example: Disk Clutch, Peak Pressure, and 4-Part Tolerance Stack

Consider a single-plate double-sided clutch ($N = 2$ friction faces, $f = 0.30, F = 4000\text{ N}, r_i = 50.0\text{ mm}, r_o = 90.0\text{ mm}$, $r_i / r_o = 0.556$ near the $0.577$ optimum):

1. **Uniform wear vs. uniform pressure torque:**
   $$T_{\text{wear}} = 0.5(2)(0.30)(4000)(0.090 + 0.050) = 168.0\text{ N}\cdot\text{m},$$
   $$T_{\text{press}} = \frac{2}{3}(2)(0.30)(4000)\frac{0.090^3 - 0.050^3}{0.090^2 - 0.050^2} = 172.6\text{ N}\cdot\text{m}.$$
   Peak inner-edge pressure under uniform wear is $p_{\max} = \frac{4000}{2\pi(0.050)(0.040)} = 0.318\text{ MPa}$ (versus uniform $p_0 = 0.227\text{ MPa}$).
2. **4-part 1D tolerance stack ($t = \pm 0.10, \pm 0.05, \pm 0.05, \pm 0.05\text{ mm}$):**
   Worst-case half-band is $T_{\text{WC}} = 0.10 + 3(0.05) = 0.250\text{ mm}$, whereas independent RSS gives $T_{\text{RSS}} = \sqrt{0.10^2 + 3(0.05)^2} = 0.1323\text{ mm}$—a $47\%$ narrower band provided all four parts are independently centered.

## 7. Model Breakdown & Field/Tribology Confounders

1. **Thermal fade and hot-spot thermoelastic instability (TEI):** Organic and semi-metallic linings lose $30\text{–}60\%$ of friction coefficient $f$ above $250\text{–}350\,^\circ\text{C}$ as binder resins outgas; nonuniform pressure focuses heating into glowing bands ("hot spotting") that warp rotors far before bulk adiabatic $\Delta T$ appears excessive.
2. **Stick–slip chatter and friction-velocity slope ($df/dv < 0$):** When static friction exceeds kinetic friction, negative damping excites torsional clutch judder or brake squeal.
3. **Correlated tool-wear drift in RSS stacks:** When multiple stacked washers or spacers come from the same worn CNC batch ($\rho_{ij} > 0$, shifted mean), the covariance term $+2\sum s_i s_j \rho_{ij} \sigma_i \sigma_j$ invalidates pure RSS and can push assembly interference rates orders of magnitude above $0.27\%$.
4. **3D geometric tolerances (GD&T) and thermal growth:** Perpendicularity, runout, and differential thermal expansion between aluminum housings and steel shafts introduce nonlinear clearances missed by purely 1D bilateral stack-ups.

All clutch geometries, brake moments, and tolerance stacks are original synthetic teaching models and provide no automotive braking certification or metrology-lot release sign-off.
