# Integral Angular Momentum, Turbomachinery Euler Equation, and Bernoulli/EGL/HGL

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no rotating-machinery certification or flow-meter calibration claims.

## 1. Control-Volume Angular Momentum and the Euler Turbomachinery Equation

Taking the cross product of position $\mathbf{r}$ with linear momentum in Reynolds Transport Theorem gives the integral angular momentum balance about a fixed origin or shaft axis:
$$\sum \mathbf{M}_O = \frac{d}{dt} \int_{\text{CV}} (\mathbf{r} \times \mathbf{V})\rho\, d\forall + \int_{\text{CS}} (\mathbf{r} \times \mathbf{V})\rho (\mathbf{V}_r \cdot \hat{\mathbf{n}})\, dA.$$
For steady axisymmetric flow through a rotating pump or turbine impeller turning at angular speed $\omega$, shaft torque exerted on the fluid is $T_{\text{shaft}} = \dot{m}(r_2 V_{\theta 2} - r_1 V_{\theta 1})$, where $V_{\theta} = V \cos\alpha$ is the absolute tangential (swirl) velocity at inlet radius $r_1$ and outlet radius $r_2$. Multiplying by $\omega$ gives ideal hydraulic shaft power $\dot{W}_{\text{ideal}} = \rho g Q H_i$, yielding the **Euler turbomachinery head equation**:
$$H_i = \frac{\omega}{g}\left(r_2 V_{\theta 2} - r_1 V_{\theta 1}\right).$$
With backward-curved blade angle $\beta_2$ measured from the negative tangential direction and radial exit velocity $V_{r2} = Q / (2\pi r_2 b_2)$, velocity triangles relate tangential swirl to tip speed $U_2 = \omega r_2$ via $V_{\theta 2} = U_2 - V_{r2} \cot\beta_2$.

## 2. Bernoulli's Equation, Stagnation Pressure, and Flowmeters

Along a streamline in **steady, inviscid, incompressible** flow with conservative gravity forces, integrating Euler's differential momentum equation yields Bernoulli's conservation of mechanical energy per unit weight (head):
$$\frac{p}{\rho g} + \frac{V^2}{2g} + z = H = \text{constant along a streamline}.$$
Three distinct pressures appear in fluid instrumentation: **static pressure** $p$ sensed perpendicular to streamlines, **dynamic pressure** $\frac{1}{2}\rho V^2$, and **stagnation (total) pressure** $p_0 = p + \frac{1}{2}\rho V^2$ measured when a fluid parcel decelerates isentropically to rest at the nose of a Pitot probe. Thus a Pitot-static tube reads local speed directly via $V = \sqrt{2(p_0 - p)/\rho}$.

For a horizontal Venturi meter converging from diameter $D_1$ to throat $D_2$, combining continuity $A_1 V_1 = A_2 V_2$ with ideal Bernoulli gives $V_{2,\text{ideal}} = \sqrt{\frac{2(p_1 - p_2)}{\rho\{1 - (D_2/D_1)^4\}}}$, and multiplying by an empirical discharge coefficient $C_d \in (0.95, 0.99)$ accounts for minor viscous wall friction: $Q = C_d A_2 V_{2,\text{ideal}}$.

## 3. Energy Grade Line (EGL) and Hydraulic Grade Line (HGL)

Representing mechanical energy terms graphically as heads ($\text{m}$) provides an immediate system diagnostic:
- **Hydraulic Grade Line (HGL):** $\text{HGL} = \frac{p}{\rho g} + z$, corresponding to the height liquid would rise in an open piezometer tap.
- **Energy Grade Line (EGL):** $\text{EGL} = \frac{p}{\rho g} + \frac{V^2}{2g} + z = \text{HGL} + \frac{V^2}{2g}$, strictly above HGL by the velocity head $V^2/(2g)$ whenever $V > 0$.

Across frictionless contractions or nozzles, kinetic head $V^2/(2g)$ increases, so EGL stays horizontal while HGL drops steeply toward the exit jet; whenever a jet discharges freely into atmosphere at $p = p_{\text{atm}}$, HGL coincides with the jet elevation $z_{\text{jet}}$. Viscous friction and irreversible minor losses always slope EGL downward in the flow direction, whereas only external shaft work (a pump) can raise EGL vertically upward.

## 4. First-Principles Derivation

### A. Angular Momentum RTT and Euler Turbomachinery Head Characteristic

Starting from the differential linear momentum balance of a material particle of mass $dm$ in an inertial frame, taking $\mathbf{r} \times d\mathbf{F} = \mathbf{r} \times \frac{D(\mathbf{V}\,dm)}{Dt}$ and noting $\frac{D\mathbf{r}}{Dt} \times \mathbf{V} = \mathbf{V} \times \mathbf{V} = \mathbf{0}$ yields $\sum \mathbf{M}_O = \frac{D\mathbf{H}_{\text{sys}}}{Dt}$, where $\mathbf{H}_{\text{sys}} = \int_{\text{sys}} (\mathbf{r} \times \mathbf{V})\rho\,d\forall$ and all internal action–reaction torques cancel pairwise. Applying Reynolds Transport Theorem with intensive property $\mathbf{b} = \mathbf{r} \times \mathbf{V}$ gives:
$$\sum \mathbf{M}_O = \frac{d}{dt}\iiint_{\text{CV}} (\mathbf{r}\times\mathbf{V})\rho\,d\forall + \iint_{\text{CS}} (\mathbf{r}\times\mathbf{V})\rho\,(\mathbf{V}_r\cdot\hat{\mathbf{n}})\,dA.$$
For a steady axisymmetric impeller surrounded by a stationary CV aligned with shaft axis $\hat{\mathbf{k}}$, pressure forces on axisymmetric casings pass through the shaft axis (zero axial torque), leaving only shaft torque $T$ acting on the fluid. Evaluating the axial moment-of-momentum flux at inlet radius $r_1$ and exit radius $r_2$ proves the **Euler turbomachinery equation**:
$$T = \dot{m}\left(r_2 V_{\theta 2} - r_1 V_{\theta 1}\right), \qquad \dot{W}_{\text{ideal}} = T\omega = \dot{m}\left(U_2 V_{\theta 2} - U_1 V_{\theta 1}\right),$$
where $U = \omega r$ is blade speed. Dividing $\dot{W}_{\text{ideal}}$ by weight flow rate $\dot{m} g = \rho g Q$ gives $H_i = (U_2 V_{\theta 2} - U_1 V_{\theta 1})/g$. With zero inlet pre-swirl ($V_{\theta 1} = 0$) and velocity-triangle exit swirl $V_{\theta 2} = U_2 - V_{r2}\cot\beta_2 = U_2 - \frac{Q\cot\beta_2}{2\pi r_2 b_2}$, ideal pump head varies linearly with discharge:
$$H_i(Q) = \frac{U_2^2}{g} - \frac{U_2 \cot\beta_2}{2\pi r_2 b_2 g}\,Q.$$
Backward-curved blades ($\beta_2 < 90^\circ$, $\cot\beta_2 > 0$) produce a self-stabilizing falling head curve ($dH_i/dQ < 0$), whereas forward-curved blades ($\beta_2 > 90^\circ$) exhibit rising power demand that can overload drive motors at high flow.

### B. Streamline Integration of Euler's Equation and Cross-Streamline Pressure Gradients

In an inviscid fluid ($\mu = 0$), Euler's differential momentum equation reads $\rho\left(\frac{\partial\mathbf{V}}{\partial t} + (\mathbf{V}\cdot\nabla)\mathbf{V}\right) = -\nabla p - \rho g\nabla z$. Projecting onto natural orthogonal streamline coordinates—unit tangent $\hat{\mathbf{s}}$ along $\mathbf{V}$ and unit principal normal $\hat{\mathbf{n}}$ pointing toward the center of curvature (radius $\mathcal{R}$)—gives steady acceleration $\mathbf{a} = V\frac{\partial V}{\partial s}\hat{\mathbf{s}} + \frac{V^2}{\mathcal{R}}\hat{\mathbf{n}}$:
$$\rho V \frac{\partial V}{\partial s} = -\frac{\partial p}{\partial s} - \rho g \frac{\partial z}{\partial s}, \qquad \frac{\rho V^2}{\mathcal{R}} = -\frac{\partial p}{\partial n} - \rho g \frac{\partial z}{\partial n}.$$
Dividing the tangential equation by constant $\rho$ and integrating along a streamline $ds$ proves **Bernoulli's equation**:
$$\frac{\partial}{\partial s}\!\left(\frac{p}{\rho} + \frac{V^2}{2} + g z\right) = 0 \implies \frac{p}{\rho g} + \frac{V^2}{2g} + z = H(\psi).$$
Meanwhile, the normal equation proves that pressure *increases* outward away from the center of curvature ($\partial p / \partial n < 0$ toward the center): streamlines cannot curve without a transverse pressure gradient balancing centripetal acceleration. Substituting the Lamb identity $(\mathbf{V}\cdot\nabla)\mathbf{V} = \nabla(V^2/2) + \boldsymbol{\omega}\times\mathbf{V}$ into steady Euler momentum yields Crocco's incompressible form:
$$\nabla\!\left(\frac{p}{\rho} + \frac{V^2}{2} + g z\right) = \mathbf{V} \times \boldsymbol{\omega},$$
proving that Bernoulli head $H$ is identical across *all* streamlines only when the flow is irrotational ($\boldsymbol{\omega} = \mathbf{0}$).

### C. Steady-Flow Mechanical Energy Equation (SFEE) and EGL/HGL Head Balance

Applying RTT to the First Law of Thermodynamics for steady, incompressible pipe flow between stations 1 and 2, separating reversible shaft work into pump head $h_p = \dot{W}_p/(\dot{m} g)$ and turbine head $h_t = \dot{W}_t/(\dot{m} g)$, and grouping irreversible viscous internal-energy rise plus heat rejection into head loss $h_L = (u_2 - u_1 - q)/g \ge 0$ gives the **extended Bernoulli (steady-flow energy) equation**:
$$\frac{p_1}{\rho g} + \alpha_1\frac{\bar{V}_1^2}{2g} + z_1 + h_p = \frac{p_2}{\rho g} + \alpha_2\frac{\bar{V}_2^2}{2g} + z_2 + h_t + h_L,$$
where the kinetic-energy flux factor is $\alpha = \frac{1}{A}\int_A (u/\bar{V})^3\,dA$ ($\alpha = 2.00$ for laminar Poiseuille pipe flow, $\alpha \approx 1.05\text{–}1.10$ for turbulent pipes). Rearranging defines the exact grade-line evolution $\text{EGL}_2 = \text{EGL}_1 + h_p - h_t - h_L$: along any passive duct ($h_p = h_t = 0$), $\text{d}(\text{EGL})/\text{d}s = -S_f \le 0$ strictly decreases, whereas $\text{HGL} = \text{EGL} - \alpha\bar{V}^2/(2g)$ can rise locally across a diffuser whenever kinetic head converts back into static pressure faster than friction dissipates it.

## 5. Quantitative Scaling & Regime Comparison

| Energy / Momentum Model | Required Flow Assumptions | Governing Relation | Primary Departure Mechanism |
| --- | --- | --- | --- |
| Streamline Bernoulli | Steady, inviscid, incompressible, no shaft work | $p/(\rho g) + V^2/(2g) + z = H(\psi)$ | Viscous losses, turbulence, $M > 0.3$ |
| Global (irrotational) Bernoulli | Above plus $\boldsymbol{\omega} = \mathbf{0}$ | $H = \text{const}$ everywhere in domain | Boundary-layer vorticity and wakes |
| Steady-flow energy equation | Steady, incompressible, 1D ports | $\text{EGL}_1 + h_p = \text{EGL}_2 + h_t + h_L$ | Unsteady inertia $\int \frac{1}{g}\frac{\partial V}{\partial t}\,ds$ |
| Euler turbomachinery equation | Steady, axisymmetric, blade-congruent flow | $H_i = \frac{\omega}{g}(r_2 V_{\theta 2} - r_1 V_{\theta 1})$ | Blade slip factor, shock/incidence loss, leakage |
| Venturi discharge meter | High $\mathrm{Re}_D$, attached diffuser | $Q = C_d A_2 \sqrt{\frac{2\Delta p}{\rho(1 - \beta_d^4)}}$ | Low-$\mathrm{Re}$ viscous drop, throat cavitation |

## 6. Worked Example: Horizontal Venturi Discharge Measurement

Water ($\rho = 998\text{ kg/m}^3$) flows through a horizontal Venturi meter ($D_1 = 0.160\text{ m}$, $D_2 = 0.080\text{ m}$, $C_d = 0.980$) producing $\Delta p = p_1 - p_2 = 24.0\text{ kPa}$:
1. **Diameter ratio term:** $\beta_d = D_2/D_1 = 0.500$, so $1 - \beta_d^4 = 1 - 0.0625 = 0.9375$.
2. **Ideal throat velocity:**
   $$V_{2,\text{ideal}} = \sqrt{\frac{2 \times 24{,}000}{998 \times 0.9375}} = \sqrt{51.3026} = 7.163\text{ m/s}.$$
3. **Actual volumetric flow rate:** $A_2 = \pi(0.080)^2 / 4 = 5.0265 \times 10^{-3}\text{ m}^2$, giving
   $$Q = 0.980 \times 5.0265 \times 10^{-3} \times 7.163 = 0.03528\text{ m}^3/\text{s} = 35.28\text{ L/s}.$$

## 7. Model Breakdown & Experimental Confounders

1. **Impeller finite-blade slip and disk friction:** Real centrifugal pumps carry a finite blade count, allowing relative eddy circulation inside blade passages that lowers exit swirl below $V_{\theta 2,\text{ideal}}$ (Stodola slip factor $\sigma_s \approx 0.80\text{–}0.90$), while shroud disk friction and recirculation cut actual head well below $H_i(Q)$.
2. **Pitot yaw misalignment and static-tap burrs:** Pitching a Pitot-static probe beyond $\sim 10^\circ$ or leaving microscopic machining burrs on wall static pressure taps induces local streamline curvature ($\partial p/\partial n \neq 0$) that corrupts dynamic-pressure readings.
3. **Siphon and throat cavitation:** Whenever HGL drops below the local conduit elevation ($p_g < 0$) and absolute pressure approaches $p_v(T)$, vapor bubbles flash inside a Venturi throat or pump eye, invalidating single-phase Bernoulli discharge curves.
4. **Kinetic-energy factor $\alpha$ omission:** Setting $\alpha = 1$ across laminar or strongly swirling diffuser inlets understates kinetic head by up to a factor of two, skewing inferred head loss $h_L$.

All calculations here are synthetic instructional models and provide no rotating-machinery certification, ASME flow-meter calibration compliance, or operational plant guidance.
