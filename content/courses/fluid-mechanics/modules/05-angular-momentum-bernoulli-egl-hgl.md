# Integral Angular Momentum, Turbomachinery Euler Equation, and Bernoulli/EGL/HGL

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no rotating-machinery certification or flow-meter calibration claims.

## 1. Control-Volume Angular Momentum and the Euler Turbomachinery Equation

Taking the cross product of position $\mathbf{r}$ with linear momentum in Reynolds Transport Theorem gives the integral angular momentum balance about a fixed origin or shaft axis:
$$\sum \mathbf{M}_0 = \frac{d}{dt} \int_{\text{CV}} (\mathbf{r} \times \mathbf{V})\rho\, d\forall + \int_{\text{CS}} (\mathbf{r} \times \mathbf{V})\rho (\mathbf{V}_r \cdot \hat{\mathbf{n}})\, dA.$$
For steady axisymmetric flow through a rotating pump or turbine impeller turning at angular speed $\omega$, shaft torque exerted on the fluid is $T_{\text{shaft}} = \dot{m}(r_2 V_{\theta 2} - r_1 V_{\theta 1})$, where $V_{\theta} = V \cos\alpha$ is the absolute tangential (swirl) velocity at inlet radius $r_1$ and outlet radius $r_2$. Multiplying by $\omega$ gives ideal hydraulic shaft power $\dot{W}_{\text{ideal}} = \rho g Q H_i$, yielding the **Euler turbomachinery head equation**:
$$H_i = \frac{\omega}{g}\left(r_2 V_{\theta 2} - r_1 V_{\theta 1}\right).$$
With radial-flow blade angle $\beta_2$ measured backward from the negative tangential direction and radial exit velocity $V_{r2} = Q / (2\pi r_2 b_2)$, velocity triangles relate tangential swirl to tip speed $U_2 = \omega r_2$ via $V_{\theta 2} = U_2 - V_{r2} \cot\beta_2$.

## 2. Bernoulli's Equation, Stagnation Pressure, and Flowmeters

Along a streamline in **steady, inviscid, incompressible** flow with conservative gravity forces, integrating Euler's differential momentum equation yields Bernoulli's conservation of mechanical energy per unit weight (head):
$$\frac{p}{\rho g} + \frac{V^2}{2g} + z = H = \text{constant along a streamline}.$$
Three distinct pressures appear in fluid instrumentation: **static pressure** $p$ sensed perpendicular to streamlines, **dynamic pressure** $\frac{1}{2}\rho V^2$, and **stagnation (total) pressure** $p_0 = p + \frac{1}{2}\rho V^2$ measured when a fluid parcel decelerates isentropically to rest at the nose of a Pitot probe. Thus a Pitot-static tube reads local speed directly via $V = \sqrt{2(p_0 - p)/\rho}$.

For a horizontal Venturi meter converging from diameter $D_1$ to throat $D_2$, combining continuity $A_1 V_1 = A_2 V_2$ with ideal Bernoulli gives $V_{2,\text{ideal}} = \sqrt{\frac{2(p_1 - p_2)}{\rho[1 - (D_2/D_1)^4]}}$, and multiplying by an empirical discharge coefficient $C_d \in (0.95, 0.99)$ accounts for minor viscous wall friction: $Q = C_d A_2 V_{2,\text{ideal}}$.

## 3. Energy Grade Line (EGL) and Hydraulic Grade Line (HGL)

Representing mechanical energy terms graphically as heads ($\text{m}$) provides an immediate system diagnostic:
- **Hydraulic Grade Line (HGL):** $\text{HGL} = \frac{p}{\rho g} + z$, corresponding to the height liquid would rise in an open piezometer tap.
- **Energy Grade Line (EGL):** $\text{EGL} = \frac{p}{\rho g} + \frac{V^2}{2g} + z = \text{HGL} + \frac{V^2}{2g}$, strictly above HGL by the velocity head $V^2/(2g)$ whenever $V > 0$.

Across frictionless contractions or nozzles, kinetic head $V^2/(2g)$ increases, so EGL stays horizontal while HGL drops steeply toward the exit jet; whenever a jet discharges freely into atmosphere at $p = p_{\text{atm}}$, HGL coincides with the jet elevation $z_{\text{jet}}$. Viscous friction and irreversible minor losses always slope EGL downward in the flow direction, whereas only external shaft work (a pump) can raise EGL vertically upward.

## 4. Worked Example: Horizontal Venturi Discharge Measurement

Water ($\rho = 998\text{ kg/m}^3$) flows through a horizontal Venturi meter ($D_1 = 0.160\text{ m}$, $D_2 = 0.080\text{ m}$, $C_d = 0.980$) producing $\Delta p = p_1 - p_2 = 24.0\text{ kPa}$:
1. **Diameter ratio term:** $\beta_d = D_2/D_1 = 0.500$, so $1 - \beta_d^4 = 1 - 0.0625 = 0.9375$.
2. **Ideal throat velocity:**
   $$V_{2,\text{ideal}} = \sqrt{\frac{2 \times 24{,}000}{998 \times 0.9375}} = \sqrt{51.3026} = 7.163\text{ m/s}.$$
3. **Actual volumetric flow rate:** $A_2 = \pi(0.080)^2 / 4 = 5.0265 \times 10^{-3}\text{ m}^2$, giving
   $$Q = 0.980 \times 5.0265 \times 10^{-3} \times 7.163 = 0.03528\text{ m}^3/\text{s} = 35.28\text{ L/s}.$$

## 5. Model Assumptions and Scope Boundaries

Bernoulli's equation fails across viscous boundary layers, shocks, shaft work devices, separated wakes, unsteady accelerations, or compressible high-Mach flows ($M > 0.3$). Whenever crossing streamlines in rotational flow, the Bernoulli constant varies from one streamline to another.
