# Open-Channel Flow: Specific Energy, Froude Criticality, Manning Uniform Flow, and Hydraulic Jump

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no floodplain regulatory, spillway licensing, or civil-infrastructure certification claims.

## 1. Froude Number, Specific Energy, and Critical Choking

Free-surface open-channel flow is driven by gravity rather than pressure confinement, with surface wave celerity $c_w = \sqrt{g y_h}$ where hydraulic depth is $y_h = A / T_{\text{top}}$. The channel Froude number $Fr = V / \sqrt{g y_h}$ separates **subcritical** ($Fr < 1$, tranquil flow allowing upstream wave propagation), **critical** ($Fr = 1$), and **supercritical** ($Fr > 1$, rapid flow sweeping all surface waves downstream).

Mechanical energy measured relative to the channel bed defines **specific energy**:
$$E = y + \frac{V^2}{2g} = y + \frac{Q^2}{2 g A(y)^2}.$$
For fixed unit discharge $q = Q / b$ in a rectangular channel, minimizing $E(y)$ ($dE/dy = 1 - Fr^2 = 0$) yields the **critical depth** and minimum specific energy:
$$y_c = \left(\frac{q^2}{g}\right)^{1/3}, \qquad E_{\min} = \frac{3}{2} y_c.$$
Two alternate depths ($y_{\text{sub}} > y_c$ and $y_{\text{super}} < y_c$) share every $E > E_{\min}$. Over a smooth frictionless bottom bump of height $\Delta z_b$ ($E_2 = E_1 - \Delta z_b$), subcritical depth *drops* as flow accelerates, whereas supercritical depth *rises* as flow decelerates; if $\Delta z_b > E_1 - E_{\min}$, the flow **chokes** and upstream depth must rise.

## 2. Uniform Open-Channel Flow: Chezy and Manning Equations

When bed slope $S_0 = \sin\theta \approx \tan\theta$ balances bed friction ($S_f = S_0$) at constant **normal depth** $y_n$, empirical SI resistance gives **Manning's equation**:
$$V = \frac{1}{n} R_h^{2/3} S_0^{1/2}, \qquad Q = \frac{1}{n} A R_h^{2/3} S_0^{1/2},$$
where $n$ is Manning's roughness coefficient ($\text{s}/\text{m}^{1/3}$, dimensional—the $1.0$ numerator factor applies strictly in SI meters and seconds!), $A$ is flow cross-sectional area, and $R_h = A / P_w$ is hydraulic radius. For a trapezoidal channel of bottom width $b$, depth $y$, and side slopes $m$ horizontal to $1$ vertical:
$$A = (b + m y) y, \qquad P_w = b + 2 y \sqrt{1 + m^2}.$$

## 3. Hydraulic Jump and the Belanger Equation

When rapid supercritical flow ($Fr_1 > 1$) meets a downstream subcritical control, an abrupt turbulent transition—the **hydraulic jump**—raises depth from $y_1$ to $y_2 > y_1$ over a short horizontal apron. Because intense roller turbulence dissipates substantial mechanical energy, Bernoulli cannot cross a hydraulic jump. Instead, conserving horizontal momentum (hydrostatic pressure forces plus momentum flux) across a frictionless horizontal rectangular apron yields the **Belanger conjugate-depth equation**:
$$\frac{y_2}{y_1} = \frac{1}{2}\left(\sqrt{1 + 8 Fr_1^2} - 1\right).$$
Evaluating $E_1 - E_2$ using the conjugate relation gives the irreversible mechanical head loss dissipated inside the jump:
$$h_L = E_1 - E_2 = \frac{(y_2 - y_1)^3}{4 y_1 y_2} > 0.$$

## 4. Worked Example: Synthetic Hydraulic Jump Dissipation

Water flows along a horizontal rectangular apron ($b = 3.00\text{ m}$) at upstream depth $y_1 = 0.400\text{ m}$ and velocity $V_1 = 6.50\text{ m/s}$ ($g = 9.81\text{ m/s}^2$):
1. **Upstream Froude number:** $Fr_1 = \frac{6.50}{\sqrt{9.81 \times 0.400}} = 3.281 > 1$ (supercritical).
2. **Downstream conjugate depth:**
   $$y_2 = \frac{0.400}{2}\left(\sqrt{1 + 8(3.281)^2} - 1\right) = 0.200(9.339 - 1) = 1.668\text{ m}.$$
3. **Jump head loss:**
   $$h_L = \frac{(1.668 - 0.400)^3}{4 \times 0.400 \times 1.668} = \frac{2.038}{2.668} = 0.764\text{ m}.$$

## 5. Model Assumptions and Scope Boundaries

Manning's formula applies to steady, uniform, fully rough open-channel flow in rigid beds free of sediment transport or air entrainment. Belanger's conjugate equation assumes hydrostatic pressure upstream and downstream, uniform velocity profiles ($\beta = 1$), and negligible bed friction over the short jump length.
