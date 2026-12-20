# Reynolds Transport Theorem and Integral Mass and Linear Momentum Balances

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural anchor certification or piping-code design claims.

## 1. The Reynolds Transport Theorem (RTT)

Physical conservation laws (mass, linear momentum, angular momentum, energy) apply directly to a fixed-identity **system** of matter, whereas engineering devices (pumps, nozzles, bends, turbines) are analyzed more conveniently using an open **control volume** (CV) bounded by a control surface (CS). For any extensive property $B$ and corresponding intensive property $b = dB/dm$, the Reynolds Transport Theorem links the Lagrangian system rate of change to Eulerian CV integrals:
$$\frac{DB_{\text{sys}}}{Dt} = \frac{d}{dt} \int_{\text{CV}} \rho b\, d\forall + \int_{\text{CS}} \rho b (\mathbf{V}_r \cdot \hat{\mathbf{n}})\, dA,$$
where $\hat{\mathbf{n}}$ is the outward unit normal on CS and $\mathbf{V}_r = \mathbf{V} - \mathbf{V}_{\text{CS}}$ is the fluid velocity measured relative to the control surface. For a stationary, non-deforming control volume, $\mathbf{V}_r = \mathbf{V}$ and the time derivative moves inside the volume integral as $\partial (\rho b)/\partial t$.

## 2. Integral Mass Conservation (Continuity)

Setting $B = m$ ($b = 1$) gives $Dm_{\text{sys}}/Dt = 0$, yielding the control-volume continuity equation:
$$\frac{d}{dt} \int_{\text{CV}} \rho\, d\forall + \sum_{\text{out}} \dot{m} - \sum_{\text{in}} \dot{m} = 0, \qquad \dot{m} = \int_A \rho (\mathbf{V}_r \cdot \hat{\mathbf{n}})\, dA.$$
For steady, incompressible flow through one-dimensional uniform ports, density cancels and volumetric flow rates balance directly: $\sum Q_{\text{out}} = \sum Q_{\text{in}}$ where $Q = A \bar{V}$. In unsteady tank-filling or draining problems, the CV storage term $\rho A_{\text{tank}}\,dh/dt$ equals net inlet minus outlet volume flow rate.

## 3. Integral Linear Momentum and Moving Control Volumes

Setting $B = m\mathbf{V}$ ($b = \mathbf{V}$) gives Newton's second law for an inertial (non-accelerating) control volume:
$$\sum \mathbf{F}_{\text{on CV}} = \frac{d}{dt} \int_{\text{CV}} \rho\mathbf{V}\, d\forall + \int_{\text{CS}} \rho\mathbf{V} (\mathbf{V}_r \cdot \hat{\mathbf{n}})\, dA.$$
External forces $\sum \mathbf{F}$ include **body forces** (CV weight $\mathbf{W}$) and **surface forces**: gauge pressure integrals $-\int_{\text{CS}} p_{\text{gauge}}\hat{\mathbf{n}}\,dA$ (uniform atmospheric pressure integrates to zero over any closed surface) plus structural support reaction $\mathbf{R}$ exerted by walls/bolts on the fluid inside the CV.

When velocity varies across a duct cross section, using cross-sectional average speed $\bar{V}$ underestimates momentum flux unless multiplied by the momentum flux correction factor $\beta$:
$$\int_A \rho u^2\, dA = \beta \dot{m} \bar{V}, \qquad \beta = \frac{1}{A} \int_A \left(\frac{u}{\bar{V}}\right)^2 dA \ge 1.$$
For a parabolic laminar Poiseuille pipe profile, $\beta = 4/3 \approx 1.333$; for flat turbulent profiles, $\beta \approx 1.01\text{–}1.04$.

For a vane translating steadily at speed $V_v$ along an incoming jet of speed $V_j > V_v$, placing an inertial CV around the vane with constant velocity $\mathbf{V}_{\text{CS}} = V_v\hat{\mathbf{i}}$ yields relative inlet speed $V_{r} = V_j - V_v$ and mass capture rate $\dot{m}_r = \rho A_j (V_j - V_v)$. Deflecting the relative jet by angle $\theta$ requires the vane to exert force $F_x = -\dot{m}_r (V_j - V_v)(1 - \cos\theta)$ on the fluid, so the fluid pushes forward on the vane with $+\dot{m}_r (V_j - V_v)(1 - \cos\theta)$.

## 4. First-Principles Derivation

### A. Derivation of Reynolds Transport Theorem from the 3D Leibniz Rule

Let a material fluid system occupy moving volume $\forall_{\text{sys}}(t)$ that coincides instantaneously with a chosen control volume $\forall_{\text{CV}}(t)$ at time $t$. Over a short interval $\Delta t$, the material boundary moves at local fluid velocity $\mathbf{V}$, while the control surface moves at $\mathbf{V}_{\text{CS}}$. For any smooth integrand $f(\mathbf{x}, t) = \rho b$, the 3D Leibniz integral rule differentiates a time-dependent volume integral as:
$$\frac{d}{dt}\iiint_{\forall(t)} f(\mathbf{x}, t)\,d\forall = \iiint_{\forall(t)} \frac{\partial f}{\partial t}\,d\forall + \iint_{\partial\forall(t)} f\,(\mathbf{V}_{\partial\forall}\cdot\hat{\mathbf{n}})\,dA,$$
where $(\mathbf{V}_{\partial\forall}\cdot\hat{\mathbf{n}}\,\Delta t)\,dA$ is the signed shell volume swept out by boundary element $dA$ over $\Delta t$. Applying the Leibniz rule first to the material system ($\mathbf{V}_{\partial\forall} = \mathbf{V}$) and then to the moving/deforming control volume ($\mathbf{V}_{\partial\forall} = \mathbf{V}_{\text{CS}}$) at the instant $\forall_{\text{sys}}(t) = \forall_{\text{CV}}(t)$ gives:
$$\frac{DB_{\text{sys}}}{Dt} = \iiint_{\text{CV}} \frac{\partial(\rho b)}{\partial t}\,d\forall + \iint_{\text{CS}} \rho b\,(\mathbf{V}\cdot\hat{\mathbf{n}})\,dA,$$
$$\frac{d}{dt}\iiint_{\text{CV}(t)} \rho b\,d\forall = \iiint_{\text{CV}} \frac{\partial(\rho b)}{\partial t}\,d\forall + \iint_{\text{CS}} \rho b\,(\mathbf{V}_{\text{CS}}\cdot\hat{\mathbf{n}})\,dA.$$
Subtracting the second identity from the first eliminates the local volume time derivative and introduces the relative flux velocity $\mathbf{V}_r = \mathbf{V} - \mathbf{V}_{\text{CS}}$, proving the general Reynolds Transport Theorem:
$$\frac{DB_{\text{sys}}}{Dt} = \frac{d}{dt}\iiint_{\text{CV}(t)} \rho b\,d\forall + \iint_{\text{CS}(t)} \rho b\,(\mathbf{V}_r\cdot\hat{\mathbf{n}})\,dA.$$
For a fixed control volume ($\mathbf{V}_{\text{CS}} = \mathbf{0}$), applying the Gauss divergence theorem to the surface integral immediately recovers the differential conservation form $\frac{\partial(\rho b)}{\partial t} + \nabla\cdot(\rho b \mathbf{V})$ integrated over CV.

### B. Gauge-Pressure Reduction and Exact Momentum Flux Factor $\beta$

In the linear momentum balance, absolute pressure $p = p_{\text{atm}} + p_g$ enters the surface force integral as $-\iint_{\text{CS}} p\,\hat{\mathbf{n}}\,dA$. By the Gauss gradient theorem, any spatially uniform constant $p_{\text{atm}}$ integrates to zero over every closed control surface:
$$-\iint_{\text{CS}} p_{\text{atm}}\,\hat{\mathbf{n}}\,dA = -\iiint_{\text{CV}} \nabla p_{\text{atm}}\,d\forall = \mathbf{0}.$$
Hence replacing absolute pressures by gauge pressures $p_g = p - p_{\text{atm}}$ at all ports is exact and automatically removes ambient air pressure acting on the exterior walls of a bend or nozzle.

To quantify non-uniform velocity profiles across circular pipes of radius $R$, evaluate $\beta = \frac{1}{\pi R^2}\int_0^R (u/\bar{V})^2\,2\pi r\,dr$. For fully developed laminar Hagen–Poiseuille flow, $u(r)/\bar{V} = 2(1 - r^2/R^2)$. Letting $\xi = r^2/R^2$ ($d\xi = 2r\,dr/R^2$) gives:
$$\beta_{\text{lam}} = \int_0^1 4(1 - \xi)^2\,d\xi = 4\left[\frac{-(1-\xi)^3}{3}\right]_0^1 = \frac{4}{3}.$$
By Cauchy–Schwarz, $\beta \ge 1$ universally with equality only for uniform plug flow; neglecting $\beta$ in laminar jet or pipe-bend momentum balances underpredicts momentum thrust by $25\%$. By contrast, a turbulent $1/7$-power pipe profile $u/u_{\max} = (1 - r/R)^{1/7}$ has $\bar{V}/u_{\max} = 49/60$ and yields $\beta_{\text{turb}} = 50/49 \approx 1.020$.

### C. Moving Control Volume Force and Vane Power Optimization

For a single frictionless vane moving at constant speed $V_v$ in the same direction as an open atmospheric jet ($p_g = 0$ on all jet faces) of speed $V_j$ and area $A_j$, the control volume moving at $\mathbf{V}_{\text{CS}} = V_v\hat{\mathbf{i}}$ is inertial. Along the smooth vane, Bernoulli in the moving frame preserves relative exit speed $|\mathbf{V}_{r,2}| = |\mathbf{V}_{r,1}| = V_j - V_v$. Because the vane captures only relative mass flux $\dot{m}_r = \rho A_j (V_j - V_v)$, the $x$-momentum balance in the moving CV gives fluid force on the vane:
$$F_{\text{vane},x} = \rho A_j (V_j - V_v)^2 (1 - \cos\theta).$$
The mechanical shaft power extracted by a **single** translating vane is $\dot{W}_{\text{single}} = F_{\text{vane},x} V_v = \rho A_j (1 - \cos\theta)\,V_v(V_j - V_v)^2$. Setting $d\dot{W}_{\text{single}}/dV_v = 0$ yields $(V_j - V_v)(V_j - 3 V_v) = 0 \implies V_v^* = V_j / 3$ (maximum efficiency $16/27 \approx 59.3\%$ for a $180^\circ$ return). By contrast, a continuous **Pelton-wheel cascade** of buckets intercepts the full stationary nozzle mass flow $\dot{m}_{\text{nozzle}} = \rho A_j V_j$, yielding $\dot{W}_{\text{cascade}} = \rho A_j V_j (V_j - V_v) V_v (1 - \cos\theta)$, whose optimum lies at $V_v^* = V_j / 2$ (ideal hydraulic efficiency approaching $100\%$ for $\theta \to 180^\circ$).

## 5. Quantitative Scaling & Regime Comparison

| CV Formulation / Flow Case | Control-Surface Motion ($\mathbf{V}_{\text{CS}}$) | Mass Flux Term | Momentum Flux Factor ($\beta$) | Key Physical Distinction |
| --- | --- | --- | --- | --- |
| Fixed pipe bend / nozzle | $\mathbf{V}_{\text{CS}} = \mathbf{0}$ | $\dot{m} = \rho A \bar{V}$ | $\beta \approx 1.02$ (turb), $4/3$ (lam) | Pressure + momentum thrust both load bolts |
| Single translating vane | Constant $V_v\hat{\mathbf{i}}$ | $\dot{m}_r = \rho A_j(V_j - V_v)$ | $\approx 1.00$ (free jet) | Optimal power at $V_v = V_j/3$ |
| Rotating bucket cascade (Pelton) | Local bucket speed $U$ | Full jet $\dot{m} = \rho A_j V_j$ | $\approx 1.00$ (free jet) | Optimal power at $U = V_j/2$ |
| Unsteady rocket / accelerating CV | $\mathbf{a}_{\text{CV}} \neq \mathbf{0}$ | $\dot{m}_e = \rho_e A_e V_{r,e}$ | $\approx 1.00$ | Must add inertial force $-\int_{\text{CV}}\rho\mathbf{a}_{\text{CV}}\,d\forall$ |
| Open free-jet impingement | Stationary plate | $\dot{m} = \rho A_j V_j$ | $\approx 1.00$ | $p_g = 0$ everywhere; pure momentum turn |

## 6. Worked Example: Horizontal 90-Degree Reducing Pipe Bend

Water ($\rho = 998\text{ kg/m}^3$) enters a horizontal $90^\circ$ reducing bend along $+x$ ($D_1 = 0.140\text{ m}$, $p_1 = 150\text{ kPa}$ gauge) and exits along $+y$ ($D_2 = 0.090\text{ m}$, $p_2 = 100\text{ kPa}$ gauge) at $Q = 0.0400\text{ m}^3/\text{s}$ ($\beta \approx 1.00$):
1. **Areas and velocities:** $A_1 = \frac{\pi(0.140)^2}{4} = 0.015394\text{ m}^2$, $V_1 = 2.598\text{ m/s}$; $A_2 = 0.006362\text{ m}^2$, $V_2 = 6.288\text{ m/s}$.
2. **Mass flow rate:** $\dot{m} = 998 \times 0.0400 = 39.92\text{ kg/s}$.
3. **$x$-momentum balance** (inlet $u_1 = V_1$, outlet $u_2 = 0$, $p_2$ acts purely in $y$):
   $$p_1 A_1 + R_x = \dot{m}(0 - V_1) \implies R_x = -p_1 A_1 - \dot{m} V_1 = -(150{,}000)(0.015394) - 39.92(2.598) = -2413\text{ N}.$$
The bolts must pull in the $-x$ direction with $2413\text{ N}$ ($2.413\text{ kN}$) to hold the bend stationary—note that $95.7\%$ of the anchoring load stems from static pressure $p_1 A_1$ rather than momentum change $\dot{m} V_1$.

## 7. Model Breakdown & Experimental Confounders

1. **Secondary Dean vortices at bend exits:** Curvature inside a tight $90^\circ$ elbow drives radial pressure gradients and counter-rotating Dean cells, distorting the exit velocity profile ($\beta > 1.05$) and making static wall pressure vary circumferentially across the outlet flange.
2. **Non-inertial frame omission:** Applying the standard inertial RTT to an accelerating vehicle, oscillating valve, or rotating impeller without adding fictitious inertial forces ($-\rho\mathbf{a}_{\text{CV}} - 2\rho\boldsymbol{\Omega}\times\mathbf{V}_r - \rho\boldsymbol{\Omega}\times(\boldsymbol{\Omega}\times\mathbf{r})$) violates Newton's second law.
3. **Jet air entrainment and splash loss:** Free liquid jets traveling several diameters before hitting a vane entrain ambient air and break into droplets, reducing effective momentum transfer and turning angle below ideal inviscid values.
4. **Axial pipe-wall tensile preload:** Cutting the CV through the fluid alone isolates the fluid-to-pipe reaction $\mathbf{R}$, whereas cutting through the pipe wall steel requires accounting for axial mechanical flange tension carried by adjoining pipe segments.

All worked calculations here are synthetic instructional models and provide no ASME pressure-piping certification, structural anchor stamping, or operational plant design approval.
