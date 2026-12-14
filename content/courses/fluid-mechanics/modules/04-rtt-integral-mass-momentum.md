# Reynolds Transport Theorem and Integral Mass and Linear Momentum Balances

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural anchor certification or piping-code design claims.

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
External forces $\sum \mathbf{F}$ include **body forces** (CV weight $\mathbf{W}$) and **surface forces**: gauge pressure integrals $-\int_{\text{CS}} p_{\text{gauge}}\hat{\mathbf{n}}\,dA$ (uniform atmospheric pressure integrates to zero over any closed surface!) plus structural support reaction $\mathbf{R}$ exerted by walls/bolts on the fluid inside the CV.

When velocity varies across a duct cross section, using cross-sectional average speed $\bar{V}$ underestimates momentum flux unless multiplied by the momentum flux correction factor $\beta$:
$$\int_A \rho u^2\, dA = \beta \dot{m} \bar{V}, \qquad \beta = \frac{1}{A} \int_A \left(\frac{u}{\bar{V}}\right)^2 dA \ge 1.$$
For a parabolic laminar Poiseuille pipe profile, $\beta = 4/3 \approx 1.333$; for flat turbulent profiles, $\beta \approx 1.01\text{–}1.04$.

For a vane translating steadily at speed $V_v$ along an incoming jet of speed $V_j > V_v$, placing an inertial CV around the vane with constant velocity $\mathbf{V}_{\text{CS}} = V_v\hat{\mathbf{i}}$ yields relative inlet speed $V_{r} = V_j - V_v$ and mass capture rate $\dot{m}_r = \rho A_j (V_j - V_v)$. Deflecting the relative jet by angle $\theta$ requires the vane to exert force $F_x = -\dot{m}_r (V_j - V_v)(1 - \cos\theta)$ on the fluid, so the fluid pushes forward on the vane with $+\dot{m}_r (V_j - V_v)(1 - \cos\theta)$.

## 4. Worked Example: Horizontal 90-Degree Reducing Pipe Bend

Water ($\rho = 998\text{ kg/m}^3$) enters a horizontal $90^\circ$ reducing bend along $+x$ ($D_1 = 0.140\text{ m}$, $p_1 = 150\text{ kPa}$ gauge) and exits along $+y$ ($D_2 = 0.090\text{ m}$, $p_2 = 100\text{ kPa}$ gauge) at $Q = 0.0400\text{ m}^3/\text{s}$ ($\beta \approx 1.00$):
1. **Areas and velocities:** $A_1 = \frac{\pi(0.140)^2}{4} = 0.015394\text{ m}^2$, $V_1 = 2.598\text{ m/s}$; $A_2 = 0.006362\text{ m}^2$, $V_2 = 6.288\text{ m/s}$.
2. **Mass flow rate:** $\dot{m} = 998 \times 0.0400 = 39.92\text{ kg/s}$.
3. **$x$-momentum balance** (inlet $u_1 = V_1$, outlet $u_2 = 0$, $p_2$ acts purely in $y$):
   $$p_1 A_1 + R_x = \dot{m}(0 - V_1) \implies R_x = -p_1 A_1 - \dot{m} V_1 = -(150{,}000)(0.015394) - 39.92(2.598) = -2413\text{ N}.$$
The bolts must pull in the $-x$ direction with $2413\text{ N}$ ($2.413\text{ kN}$) to hold the bend stationary.

## 5. Model Assumptions and Scope Boundaries

Steady inertial CV momentum assumes non-accelerating frames, negligible shear at port planes, and uniform gauge pressure across inlet/outlet cross sections. Atmospheric pressure cancels globally only when subtracted uniformly across all open boundaries. All worked calculations are synthetic instructional models.
