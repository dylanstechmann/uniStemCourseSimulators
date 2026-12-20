# Open-Channel Flow: Specific Energy, Froude Criticality, Manning Uniform Flow, and Hydraulic Jump

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no floodplain regulatory, spillway licensing, or civil-infrastructure certification claims.

## 1. Froude Number, Specific Energy, and Critical Choking

Free-surface open-channel flow is driven by gravity rather than pressure confinement, with long-wave surface celerity $c_w = \sqrt{g y_h}$ where hydraulic depth is $y_h = A / T_{\text{top}}$. The channel Froude number $\mathrm{Fr} = V / \sqrt{g y_h}$ separates **subcritical** ($\mathrm{Fr} < 1$, tranquil flow allowing upstream wave propagation), **critical** ($\mathrm{Fr} = 1$), and **supercritical** ($\mathrm{Fr} > 1$, rapid flow sweeping all surface disturbances downstream).

Mechanical energy measured relative to the channel bed defines **specific energy**:
$$E = y + \frac{V^2}{2g} = y + \frac{Q^2}{2 g A(y)^2}.$$
For fixed unit discharge $q = Q / b$ in a rectangular channel, minimizing $E(y)$ yields critical depth $y_c = (q^2/g)^{1/3}$ and $E_{\min} = \frac{3}{2}y_c$. Two alternate depths ($y_{\text{sub}} > y_c$ and $y_{\text{super}} < y_c$) share every $E > E_{\min}$. Over a smooth frictionless bottom bump of height $\Delta z_b$, subcritical depth *drops* as flow accelerates, whereas supercritical depth *rises*; if $\Delta z_b > E_1 - E_{\min}$, the flow **chokes** and upstream depth must rise.

## 2. Uniform Open-Channel Flow and the Hydraulic Jump

When bed slope $S_0 = \sin\theta \approx \tan\theta$ balances bed friction ($S_f = S_0$) at constant **normal depth** $y_n$, empirical SI resistance gives **Manning's equation**:
$$V = \frac{1}{n} R_h^{2/3} S_0^{1/2}, \qquad Q = \frac{1}{n} A R_h^{2/3} S_0^{1/2},$$
where $n$ is Manning's roughness coefficient ($\text{s}/\text{m}^{1/3}$, valid strictly in SI units with numerator $1.0$), $A$ is flow cross-sectional area, and $R_h = A / P_w$ is hydraulic radius. For a trapezoidal channel of bottom width $b$, depth $y$, and side slopes $m$ horizontal to $1$ vertical, $A = (b + m y) y$ and $P_w = b + 2 y \sqrt{1 + m^2}$.

When rapid supercritical flow ($\mathrm{Fr}_1 > 1$) meets a downstream subcritical control, an abrupt turbulent **hydraulic jump** raises depth from $y_1$ to $y_2 > y_1$. Intense roller turbulence invalidates Bernoulli across the jump; instead, momentum conservation yields the **Belanger conjugate-depth equation** and exact mechanical head loss:
$$\frac{y_2}{y_1} = \frac{1}{2}\left(\sqrt{1 + 8\,\mathrm{Fr}_1^2} - 1\right), \qquad h_L = E_1 - E_2 = \frac{(y_2 - y_1)^3}{4 y_1 y_2} > 0.$$

## 3. First-Principles Derivation

### A. Specific Energy Minimization, Criticality ($\mathrm{Fr} = 1$), and Bump Choking

In a rectangular channel of width $b$ and fixed unit discharge $q = Q / b = V y$, specific energy is a smooth function of depth alone:
$$E(y) = y + \frac{q^2}{2 g y^2}.$$
Differentiating with respect to $y$ gives:
$$\frac{dE}{dy} = 1 - \frac{q^2}{g y^3} = 1 - \frac{V^2}{g y} = 1 - \mathrm{Fr}^2, \qquad \frac{d^2 E}{dy^2} = \frac{3 q^2}{g y^4} > 0.$$
Because $d^2 E/dy^2 > 0$ everywhere for $y > 0$, $E(y)$ has a unique global minimum where $dE/dy = 0$, proving that minimum specific energy occurs precisely at $\mathrm{Fr} = 1$:
$$y_c = \left(\frac{q^2}{g}\right)^{1/3}, \qquad V_c = \sqrt{g y_c}, \qquad E_{\min} = y_c + \frac{q^2}{2 g y_c^2} = y_c + \frac{1}{2}y_c = \frac{3}{2}y_c.$$
For frictionless steady flow over a gentle bed elevation variation $z_b(x)$, total head $H = E + z_b$ is conserved ($dE/dx + dz_b/dx = 0$). Applying the chain rule $\frac{dE}{dy}\frac{dy}{dx} = -\frac{dz_b}{dx}$ yields the exact free-surface response equation:
$$\frac{dy}{dx} = \frac{-dz_b/dx}{1 - \mathrm{Fr}^2}.$$
Over a rising bed step ($dz_b/dx > 0$), subcritical flow ($\mathrm{Fr} < 1$) gives $dy/dx < 0$ (water surface dips), whereas supercritical flow ($\mathrm{Fr} > 1$) gives $dy/dx > 0$ (water surface swells). If bump height exceeds the available specific-energy margin $\Delta z_{b,\max} = E_1 - E_{\min}$, no real depth satisfies $E(y) = E_1 - \Delta z_b$; the crest pins at critical depth $y_c$ and a positive surge propagates upstream to raise $E_1$.

### B. Uniform-Flow Force Balance and Derivation of Chezy–Manning Resistance

Consider a steady, uniform reach of length $L$ inclined at small bed slope $S_0 = \sin\theta$. Because depth and velocity are spatially constant, upstream and downstream hydrostatic pressure forces cancel and convective momentum flux vanishes. Balancing the downslope gravity component of water weight against average perimeter bed shear stress $\tau_0$ gives:
$$\rho g A L S_0 = \tau_0 P_w L \implies \tau_0 = \rho g \frac{A}{P_w} S_0 = \rho g R_h S_0.$$
Substituting the Darcy–Weisbach friction relation $\tau_0 = \frac{f}{8}\rho V^2$ immediately proves the **Chezy uniform-flow equation**:
$$V = \sqrt{\frac{8g}{f}}\,\sqrt{R_h S_0} = C\sqrt{R_h S_0}, \qquad C \equiv \sqrt{\frac{8g}{f}}.$$
In wholly rough open channels with bed roughness height $k_s$, the empirical Strickler power-law approximation to Nikuradse's logarithmic resistance scales $f^{-1/2} \propto (R_h / k_s)^{1/6}$, which sets $C = R_h^{1/6} / n$ (in SI units, $n \approx 0.04\,k_s^{1/6}$). Substituting $C = R_h^{1/6}/n$ into Chezy's law recovers Manning's formula $V = \frac{1}{n} R_h^{2/3} S_0^{1/2}$ and explains why $n$ carries hidden dimensions $\text{s}/\text{m}^{1/3}$.

### C. Belanger Conjugate-Depth Momentum Proof and Hydraulic-Jump Head Loss

Draw a stationary control volume enclosing a hydraulic jump on a horizontal, frictionless rectangular apron ($b = \text{const}$) between uniform hydrostatic stations 1 ($\mathrm{Fr}_1 > 1$) and 2 ($\mathrm{Fr}_2 < 1$). Net horizontal pressure force equals the difference in hydrostatic thrusts $\frac{1}{2}\rho g b y_1^2 - \frac{1}{2}\rho g b y_2^2$, which must balance momentum flux $\rho b q (V_2 - V_1) = \rho b q^2 (1/y_2 - 1/y_1)$. Dividing by $\rho g b$ shows that the **specific force** $M(y) = \frac{y^2}{2} + \frac{q^2}{g y}$ is strictly conserved across the jump:
$$\frac{y_1^2}{2} + \frac{q^2}{g y_1} = \frac{y_2^2}{2} + \frac{q^2}{g y_2} \implies \frac{1}{2}(y_2 - y_1)(y_2 + y_1) = \frac{q^2}{g}\frac{y_2 - y_1}{y_1 y_2}.$$
Dividing out the non-trivial jump factor $(y_2 - y_1) \neq 0$ produces the exact momentum identity:
$$\frac{q^2}{g} = \frac{1}{2} y_1 y_2 (y_1 + y_2).$$
Dividing by $y_1^3$ and substituting $\mathrm{Fr}_1^2 = q^2 / (g y_1^3)$ yields a quadratic equation in the depth ratio $\xi = y_2 / y_1$:
$$\xi^2 + \xi - 2\,\mathrm{Fr}_1^2 = 0 \implies \frac{y_2}{y_1} = \frac{1}{2}\left(\sqrt{1 + 8\,\mathrm{Fr}_1^2} - 1\right),$$
selecting the positive physical root. Next, evaluate the mechanical energy head loss $h_L = E_1 - E_2 = (y_1 - y_2) + \frac{q^2}{2g}\left(\frac{1}{y_1^2} - \frac{1}{y_2^2}\right)$. Substituting $\frac{q^2}{g} = \frac{1}{2}y_1 y_2(y_1 + y_2)$ directly:
$$h_L = (y_1 - y_2) + \frac{y_1 y_2 (y_1 + y_2)}{4}\frac{(y_2 - y_1)(y_2 + y_1)}{y_1^2 y_2^2} = (y_2 - y_1)\left\{\frac{(y_2 + y_1)^2}{4 y_1 y_2} - 1\right\} = \frac{(y_2 - y_1)^3}{4 y_1 y_2}.$$
Because the Second Law requires $h_L \ge 0$, the cubic numerator $(y_2 - y_1)^3$ proves rigorously that only $y_2 > y_1$ ($\mathrm{Fr}_1 > 1 \to \mathrm{Fr}_2 < 1$) is physically possible—a spontaneous subcritical-to-supercritical "negative jump" would create mechanical energy out of heat and is forbidden.

## 4. Quantitative Scaling & Regime Comparison

| Open-Channel Flow Regime | Froude / Slope Criterion | Depth Relation | Surface / Dissipation Behavior |
| --- | --- | --- | --- |
| Subcritical (tranquil) | $\mathrm{Fr} < 1$, $y > y_c$ | $y_n > y_c$ (mild slope $S_0 < S_c$) | Downstream control; bump lowers surface |
| Critical transition | $\mathrm{Fr} = 1$, $y = y_c$ | $y_c = (q^2/g)^{1/3}$, $E = \frac{3}{2}y_c$ | Maximum $q$ at fixed $E$; waves stand stationary |
| Supercritical (rapid) | $\mathrm{Fr} > 1$, $y < y_c$ | $y_n < y_c$ (steep slope $S_0 > S_c$) | Upstream control; bump raises surface |
| Weak / undular jump | $1.0 < \mathrm{Fr}_1 < 2.5$ | $y_2/y_1 \approx 1.0\text{–}3.1$ | Low dissipation ($< 18\%$ of $E_1$); wavy tail |
| Steady / strong jump | $4.5 \le \mathrm{Fr}_1 \le 9.0$ | $y_2/y_1 \approx 5.9\text{–}12.2$ | Effective stilling basin ($45\text{–}70\%$ $E_1$ lost) |

## 5. Worked Example: Synthetic Hydraulic Jump Dissipation

Water flows along a horizontal rectangular apron ($b = 3.00\text{ m}$) at upstream depth $y_1 = 0.400\text{ m}$ and velocity $V_1 = 6.50\text{ m/s}$ ($g = 9.81\text{ m/s}^2$):
1. **Upstream Froude number:** $\mathrm{Fr}_1 = \frac{6.50}{\sqrt{9.81 \times 0.400}} = 3.281 > 1$ (supercritical).
2. **Downstream conjugate depth:**
   $$y_2 = \frac{0.400}{2}\left(\sqrt{1 + 8(3.281)^2} - 1\right) = 0.200(9.339 - 1) = 1.668\text{ m}.$$
3. **Jump head loss:**
   $$h_L = \frac{(1.668 - 0.400)^3}{4 \times 0.400 \times 1.668} = \frac{2.038}{2.668} = 0.764\text{ m}.$$
Checking energy dissipation fraction: $E_1 = 0.400 + 6.50^2/(2 \times 9.81) = 2.553\text{ m}$, so the jump dissipates $0.764 / 2.553 = 29.9\%$ of incoming specific energy into turbulent heat.

## 6. Model Breakdown & Experimental Confounders

1. **Steep-slope non-hydrostatic pressure:** On spillways inclined above $\theta \gtrsim 10^\circ$, streamline curvature and bed slope reduce hydrostatic pressure by $\cos\theta$ and introduce centripetal pressure terms absent from 1D specific energy and Belanger formulas.
2. **Air entrainment (bulking) in high-$\mathrm{Fr}$ jumps:** Above $\mathrm{Fr}_1 \gtrsim 6$, intense roller aeration mixes $20\text{–}40\%$ air by volume into the flow, inflating measured free-surface depth above clear-water conjugate $y_2$ and altering effective fluid density.
3. **Compound floodplains and composite roughness:** When flow overtops a main channel onto vegetated banks, abrupt jumps in wetted perimeter $P_w$ make a single cross-sectional $R_h$ non-monotonic, requiring divided-channel conveyance summation rather than lumped Manning $n$.
4. **Movable-bed sediment transport and bedforms:** Erodible alluvial channels dynamically reshape bed ripples and dunes as discharge changes, causing effective Manning $n$ to vary with flow stage rather than staying constant.

All open-channel calculations here are synthetic instructional models and provide no floodplain regulatory, spillway/dam safety licensing, or civil-infrastructure certification claims.
