# Internal Pipe Flow: Moody Chart, Colebrook–White Friction, Minor Losses, and Pipe Networks

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no municipal water-main code or piping-certification claims.

## 1. Entrance Length, Darcy–Weisbach Head Loss, and the Moody Chart

Upon entering a pipe with uniform velocity, viscous wall boundary layers grow inward until they merge at the centerline after the hydrodynamic entrance length: $L_e / D \approx 0.06\,\mathrm{Re}_D$ for laminar flow ($\mathrm{Re}_D < 2300$), and $L_e / D \approx 10\text{–}40$ for turbulent flow ($\mathrm{Re}_D > 4000$). Downstream in the fully developed region, mechanical energy head loss $h_f$ over length $L$ and diameter $D$ is quantified by the **Darcy–Weisbach equation**:
$$h_f = f \frac{L}{D} \frac{V^2}{2g},$$
where $f = 8\tau_w / (\rho V^2)$ is the dimensionless Darcy friction factor. In laminar circular-pipe flow, Hagen–Poiseuille yields $f = 64 / \mathrm{Re}_D$, independent of small wall roughness $\varepsilon / D$.

In turbulent flow, eddies transport momentum across the core while a thin viscous sublayer $\delta_v \sim 5\nu/u_*$ blankets the wall. The implicit **Colebrook–White equation** spans the smooth-to-rough turbulent Moody chart, while the explicit **Haaland formula** matches Colebrook within $\pm 1.5\%$:
$$\frac{1}{\sqrt{f}} = -2.0 \log_{10}\!\left(\frac{\varepsilon/D}{3.7} + \frac{2.51}{\mathrm{Re}_D\sqrt{f}}\right), \qquad \frac{1}{\sqrt{f}} = -1.8 \log_{10}\!\left\{\left(\frac{\varepsilon/D}{3.7}\right)^{1.11} + \frac{6.9}{\mathrm{Re}_D}\right\}.$$
At very high $\mathrm{Re}_D$, roughness peaks protrude above the vanishing viscous sublayer ($\varepsilon \gg \delta_v$); $f$ becomes independent of $\mathrm{Re}_D$ (**wholly rough regime**), so $h_f \propto V^2$.

## 2. Minor Losses, Non-Circular Ducts, and Pipe Networks

Valves, elbows, entrances, expansions, and contractions induce flow separation and swirling dissipation quantified as local **minor losses**:
$$h_{L,\text{minor}} = K_L \frac{V^2}{2g}, \qquad h_{L,\text{tot}} = \left(f\frac{L}{D} + \sum K_L\right)\frac{V^2}{2g}.$$
For turbulent flow in non-circular ducts (rectangular HVAC ducts, annuli), replacing $D$ with the **hydraulic diameter** $D_h = 4 A_c / P_w$ (cross-sectional area $A_c$ over wetted perimeter $P_w$) maps $\mathrm{Re}_{D_h}$ and $\varepsilon / D_h$ onto the Moody chart accurately, though laminar non-circular friction depends on aspect ratio (e.g., $f\,\mathrm{Re}_{D_h} = 56.9$ for a square duct and $96.0$ for infinite parallel plates). In **series pipes**, $Q_1 = Q_2$ and $h_{L,\text{tot}} = h_{L,1} + h_{L,2}$; in **parallel pipes** sharing junctions $A$ and $B$, $h_{L,1} = h_{L,2} = h_A - h_B$ and $Q_{\text{tot}} = Q_1 + Q_2$.

## 3. First-Principles Derivation

### A. Reynolds-Averaged Turbulent Shear Stress and Exact Linear Pipe Stress Profile

Decompose turbulent velocity and pressure into time-averaged means and zero-mean fluctuations: $u = \bar{u} + u'$, $v = \bar{v} + v'$, $p = \bar{p} + p'$. Averaging the nonlinear convective derivative $\overline{\partial(u v)/\partial y}$ in the steady incompressible $x$-momentum equation produces an extra momentum-flux divergence $-\frac{\partial}{\partial y}(-\rho\overline{u'v'})$. Even though $\overline{u'} = \overline{v'} = 0$, correlated turbulent eddies transporting low-speed fluid outward ($v' > 0, u' < 0$) and high-speed fluid wallward ($v' < 0, u' > 0$) yield $-\rho\overline{u'v'} > 0$—the apparent **Reynolds shear stress**. Total shear stress is therefore the sum of molecular and turbulent transport:
$$\tau_{\text{tot}}(y) = \mu\frac{d\bar{u}}{dy} - \rho\overline{u'v'}.$$
Applying an axial force balance to a steady, fully developed horizontal fluid cylinder of radius $r \le R$ and length $L$ proves that total shear varies strictly linearly with radius for *both* laminar and turbulent flow:
$$\Delta p\,(\pi r^2) = \tau_{\text{tot}}(r)\,(2\pi r L) \implies \tau_{\text{tot}}(r) = \frac{\Delta p\,r}{2L} = \tau_w \frac{r}{R}, \qquad \tau_w = \frac{\Delta p\,D}{4L}.$$
Setting $h_f = \Delta p / (\rho g) = \frac{4\tau_w L}{\rho g D}$ and defining the Darcy friction factor $f \equiv 8\tau_w / (\rho V^2)$ immediately proves the Darcy–Weisbach law $h_f = f\frac{L}{D}\frac{V^2}{2g}$.

### B. Logarithmic Law of the Wall to Prandtl–von Karman and Colebrook–White Friction

Define the **friction velocity** $u_* = \sqrt{\tau_w / \rho} = V\sqrt{f/8}$, dimensionless wall distance $y^+ = y u_* / \nu$, and dimensionless velocity $u^+ = \bar{u} / u_*$. Immediately next to a smooth wall ($y^+ < 5$, viscous sublayer), turbulent fluctuations vanish ($u' = v' = 0$) and $\tau_w \approx \mu\,d\bar{u}/dy$, integrating directly to $u^+ = y^+$. In the inertial overlap layer ($30 < y^+ \ll R^+$), Prandtl's mixing-length closure $\tau_w \approx \rho(\kappa y)^2 (d\bar{u}/dy)^2$ with von Karman constant $\kappa \approx 0.41$ gives $d\bar{u}/dy = u_* / (\kappa y)$, integrating to the universal **logarithmic law of the wall**:
$$u^+ = \frac{1}{\kappa}\ln y^+ + B \qquad (\kappa \approx 0.41,\; B \approx 5.0).$$
Approximating the bulk pipe velocity $V = \frac{1}{\pi R^2}\int_0^R \bar{u}(r)\,2\pi r\,dr$ by integrating the log-law across the radius ($y = R - r$) yields:
$$\frac{V}{u_*} = \frac{1}{\kappa}\ln\!\left(\frac{R u_*}{\nu}\right) + B - \frac{3}{2\kappa}.$$
Substituting $V / u_* = \sqrt{8/f}$ and $\frac{R u_*}{\nu} = \frac{1}{2}\mathrm{Re}_D\sqrt{f/8}$, converting $\ln$ to $\log_{10}$, and calibrating the additive constant to pipe data proves the **Prandtl–von Karman smooth-pipe friction law**:
$$\frac{1}{\sqrt{f}} = 2.0\log_{10}\!\left(\mathrm{Re}_D\sqrt{f}\right) - 0.8 = -2.0\log_{10}\!\left(\frac{2.51}{\mathrm{Re}_D\sqrt{f}}\right).$$
When sand-grain roughness height $\varepsilon$ exceeds the viscous sublayer ($\varepsilon^+ = \varepsilon u_* / \nu > 70$), the inner viscous scale $\nu/u_*$ is replaced by $\varepsilon$, yielding Nikuradse's wholly rough law $\frac{1}{\sqrt{f}} = -2.0\log_{10}(\frac{\varepsilon/D}{3.7})$. Colebrook and White blended these two exact asymptotic limits additively inside the logarithm to span commercial pipes across all turbulent $\mathrm{Re}_D$.

### C. Borda–Carnot Sudden-Expansion Minor Loss Proof

Consider steady, incompressible flow expanding abruptly from circular pipe area $A_1$ (velocity $V_1$, pressure $p_1$) into a larger pipe of area $A_2 > A_1$ (reattached uniform velocity $V_2$, pressure $p_2$). Draw a horizontal CV bounded by the expansion plane 1 (full area $A_2$) and downstream reattachment plane 2, neglecting short wall shear over the separation bubble. Because streamlines leave plane 1 nearly parallel inside the separated recirculation annulus, pressure across the entire face $A_2$ at plane 1 equals $p_1$. Continuity gives $V_2 = V_1(A_1/A_2)$. Applying axial CV linear momentum:
$$(p_1 - p_2) A_2 = \rho Q (V_2 - V_1) = \rho A_2 V_2 (V_2 - V_1) \implies \frac{p_1 - p_2}{\rho g} = \frac{V_2(V_2 - V_1)}{g}.$$
Notice pressure *rises* downstream ($p_2 > p_1$ since $V_2 < V_1$), but less than ideal Bernoulli predicts. Substituting this exact momentum pressure difference into the steady-flow energy equation $h_L = \frac{p_1 - p_2}{\rho g} + \frac{V_1^2 - V_2^2}{2g}$ proves the **Borda–Carnot loss theorem**:
$$h_L = \frac{2 V_2^2 - 2 V_1 V_2 + V_1^2 - V_2^2}{2g} = \frac{(V_1 - V_2)^2}{2g} = \left(1 - \frac{A_1}{A_2}\right)^2 \frac{V_1^2}{2g}.$$
Thus $K_L = (1 - A_1/A_2)^2$ is one of the rare minor-loss coefficients derivable strictly from first principles; in the submerged exit limit $A_2 \to \infty$, $K_L \to 1.00$, proving that all exit kinetic head $V_1^2/(2g)$ dissipates into tank turbulence.

## 4. Quantitative Scaling & Regime Comparison

| Pipe-Flow Regime | Reynolds & Roughness Criterion | Friction Law ($f$) | Head-Loss Velocity Scaling | Physical Dominant Mechanism |
| --- | --- | --- | --- | --- |
| Laminar Hagen–Poiseuille | $\mathrm{Re}_D < 2300$ | $f = 64 / \mathrm{Re}_D$ | $h_f \propto V^1$ (independent of $\varepsilon$) | Molecular viscous diffusion |
| Critical transition | $2300 \le \mathrm{Re}_D \le 4000$ | Intermittent puffs; large scatter | Unsteady jump between $V^1$ and $V^{1.8}$ | Subcritical disturbance growth |
| Smooth turbulent | $\mathrm{Re}_D > 4000$, $\varepsilon^+ < 5$ | Blasius $f \approx 0.316\,\mathrm{Re}_D^{-1/4}$ (to $10^5$) | $h_f \propto V^{1.75}$ | Viscous sublayer shields wall roughness |
| Transitional rough | $5 \le \varepsilon^+ \le 70$ | Colebrook–White / Haaland | $h_f \propto V^{1.8\text{–}2.0}$ | Partial roughness protrusion |
| Wholly rough turbulent | $\varepsilon^+ > 70$ | $f^{-1/2} = -2\log_{10}(\frac{\varepsilon/D}{3.7})$ | $h_f \propto V^2$ (independent of $\nu$) | Form drag on roughness peaks |

## 5. Worked Example: Haaland Friction Factor and Total Head Loss

Water ($\nu = 1.00 \times 10^{-6}\text{ m}^2/\text{s}$) flows at $V = 2.50\text{ m/s}$ through a $D = 0.120\text{ m}$, $L = 120\text{ m}$ commercial pipe ($\varepsilon = 0.00018\text{ m}$) with $\sum K_L = 4.00$ ($g = 9.81\text{ m/s}^2$):
1. **Reynolds number and relative roughness:**
   $$\mathrm{Re}_D = \frac{2.50 \times 0.120}{1.00 \times 10^{-6}} = 3.00 \times 10^5, \qquad \frac{\varepsilon}{D} = \frac{0.00018}{0.120} = 0.00150.$$
2. **Haaland friction factor:**
   $$\frac{1}{\sqrt{f}} = -1.8 \log_{10}\!\left\{\left(\frac{0.00150}{3.7}\right)^{1.11} + \frac{6.9}{3.00 \times 10^5}\right\} = -1.8\log_{10}(1.923 \times 10^{-4}) = 6.6889 \implies f = 0.02235.$$
3. **Total head loss:**
   $$h_{L,\text{tot}} = \left(0.02235 \times \frac{120}{0.120} + 4.00\right) \frac{2.50^2}{2 \times 9.81} = 26.35 \times 0.31855 = 8.39\text{ m}.$$

## 6. Model Breakdown & Experimental Confounders

1. **Close-coupled fitting interference:** Tabulated minor-loss coefficients $K_L$ assume $10\text{–}30\,D$ of straight pipe between fittings for flow reattachment; placing two elbows or a valve immediately downstream of a tee alters swirling separation so true $\sum K_L$ departs by $\pm 30\%$ from linear summation.
2. **Aging, scaling, and biofouling drift:** Mineral deposition simultaneously increases wall roughness $\varepsilon$ and shrinks internal diameter $D$; because $h_f \propto f / D^5$ at fixed $Q$, a $5\%$ diameter constriction raises pumping head loss by nearly $30\%$ even before roughness rises.
3. **High-aspect-ratio and laminar non-circular ducts:** Hydraulic diameter $D_h = 4A_c/P_w$ fails in laminar non-circular cross sections unless shape-corrected $f\,\mathrm{Re}_{D_h}$ is used, and loses accuracy in acute triangular corners where dead zones remain laminar alongside a turbulent core.
4. **Colebrook roughness uncertainty ($\pm 10\%$):** Commercial pipe equivalent sand-grain roughness $\varepsilon$ is an empirical hydraulic proxy rather than a profilometer average, limiting Moody chart accuracy to roughly $\pm 5\text{–}10\%$ even for clean single-phase pipes.

All pipe loops and calculations here are synthetic instructional models and provide no ASME pressure-piping certification, municipal water-main code stamping, or clinical vascular-flow guidance.
