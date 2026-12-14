# Internal Pipe Flow: Moody Chart, Colebrook–White Friction, Minor Losses, and Pipe Networks

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no municipal water-main code or piping-certification claims.

## 1. Entrance Length, Darcy–Weisbach Head Loss, and the Moody Chart

Upon entering a pipe with uniform velocity, viscous wall boundary layers grow inward until they merge at the centerline after the hydrodynamic entrance length: $L_e / D \approx 0.06\,Re_D$ for laminar flow ($Re_D < 2300$), and $L_e / D \approx 10\text{–}40$ for turbulent flow ($Re_D > 4000$). Downstream in the fully developed region, mechanical energy head loss $h_f$ over length $L$ and diameter $D$ is quantified by the **Darcy–Weisbach equation**:
$$h_f = f \frac{L}{D} \frac{V^2}{2g},$$
where $f = 8\tau_w / (\rho V^2)$ is the dimensionless Darcy friction factor. In laminar circular-pipe flow, Hagen–Poiseuille yields $f = 64 / Re_D$, completely independent of wall relative roughness $\varepsilon / D$ (provided roughness elements are small compared with $D$).

In turbulent flow, turbulent eddies transport momentum across the core while a thin viscous sublayer $\delta_v \sim 5\nu/u_*$ blankets the wall. The implicit **Colebrook–White equation** captures the smooth-to-rough transition across the Moody chart:
$$\frac{1}{\sqrt{f}} = -2.0 \log_{10}\left(\frac{\varepsilon/D}{3.7} + \frac{2.51}{Re_D\sqrt{f}}\right).$$
To avoid root-finding iteration, the explicit **Haaland approximation** reproduces Colebrook within $\pm 1.5\%$:
$$\frac{1}{\sqrt{f}} = -1.8 \log_{10}\left[\left(\frac{\varepsilon/D}{3.7}\right)^{1.11} + \frac{6.9}{Re_D}\right].$$
At very high $Re_D$, roughness peaks protrude completely above the vanishing viscous sublayer ($\varepsilon \gg \delta_v$); $f$ becomes independent of $Re_D$ (the **wholly rough regime**), so $h_f \propto V^2$.

## 2. Minor Losses, Non-Circular Ducts, and Pipe Networks

Valves, elbows, entrances, expansions, and contractions induce flow separation and swirling dissipation quantified as local **minor losses**:
$$h_{L,\text{minor}} = K_L \frac{V^2}{2g}, \qquad h_{L,\text{tot}} = \left(f\frac{L}{D} + \sum K_L\right)\frac{V^2}{2g}.$$
For a sudden pipe expansion from area $A_1$ to $A_2$, integral momentum plus energy balances yield the exact Borda–Carnot loss $K_L = (1 - A_1/A_2)^2$ based on upstream velocity $V_1$.

For turbulent flow in non-circular ducts (rectangular HVAC ducts, annuli), replacing $D$ with the **hydraulic diameter**
$$D_h = \frac{4 A_c}{P_w}$$
(cross-sectional area $A_c$ over wetted perimeter $P_w$) maps $Re_{D_h}$ and $\varepsilon / D_h$ onto the Moody chart accurately, though laminar non-circular friction factors depend on aspect ratio (e.g., $f\,Re_{D_h} = 56.9$ for a square duct and $96.0$ for infinite parallel plates).

In **series pipes**, flow rate is shared ($Q_1 = Q_2$) and head losses add ($h_{L,\text{tot}} = h_{L,1} + h_{L,2}$). In **parallel pipes** sharing junctions $A$ and $B$, branch head losses are equal ($h_{L,1} = h_{L,2} = h_A - h_B$) and volumetric flows sum ($Q_{\text{tot}} = Q_1 + Q_2$).

## 3. Worked Example: Haaland Friction Factor and Total Head Loss

Water ($\nu = 1.00 \times 10^{-6}\text{ m}^2/\text{s}$) flows at $V = 2.50\text{ m/s}$ through a $D = 0.120\text{ m}$, $L = 120\text{ m}$ commercial pipe ($\varepsilon = 0.00018\text{ m}$) with $\sum K_L = 4.00$ ($g = 9.81\text{ m/s}^2$):
1. **Reynolds number and relative roughness:**
   $$Re_D = \frac{2.50 \times 0.120}{1.00 \times 10^{-6}} = 3.00 \times 10^5, \qquad \frac{\varepsilon}{D} = \frac{0.00018}{0.120} = 0.00150.$$
2. **Haaland friction factor:**
   $$\frac{1}{\sqrt{f}} = -1.8 \log_{10}\left[\left(\frac{0.00150}{3.7}\right)^{1.11} + \frac{6.9}{3.00 \times 10^5}\right] = -1.8\log_{10}(1.923 \times 10^{-4}) = 6.6889 \implies f = 0.02235.$$
3. **Total head loss:**
   $$h_{L,\text{tot}} = \left(0.02235 \times \frac{120}{0.120} + 4.00\right) \frac{2.50^2}{2 \times 9.81} = 26.35 \times 0.31855 = 8.39\text{ m}.$$

## 4. Model Assumptions and Scope Boundaries

Darcy–Weisbach correlations assume steady, incompressible, single-phase Newtonian flow in full pipes free of flashing or two-phase slugging. Hydraulic diameter $D_h$ gives good turbulent estimates ($\pm 10\%$) for moderate aspect ratios but fails in narrow acute corners or laminar ducts without shape corrections.
