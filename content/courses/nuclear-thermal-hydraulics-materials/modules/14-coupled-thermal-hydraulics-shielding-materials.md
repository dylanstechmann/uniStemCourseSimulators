# Coupled Thermal-Hydraulic, Shielding, and Fuel-Materials Design Margins

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Six Coupled Algebraic Screening Equations

Engineering feasibility across thermal-hydraulics, radiation shielding, and materials endurance links shared design levers—especially linear heat rate $q'$, mass flux $G$, decay power $\dot{Q}_{\text{dec}}$, shield thickness $(t_1, t_2)$, and fast fluence $\phi_{\text{fast}} t_{\text{yr}}$—into six coupled screening relations:

1. **Channel exit void fraction:** $\alpha_{\text{exit}} = \frac{1}{1 + \frac{1 - x_e}{x_e}\frac{\rho_g}{\rho_f} S}$.
2. **Boiling-crisis margin:** $\text{MDNBR} = \frac{q''_{\text{CHF}}}{q''_{\text{peak}}}$.
3. **Passive natural-circulation decay-heat loop temperature rise:**
   $$\Delta T_{\text{nc}} = \left(\frac{\dot{Q}_{\text{dec}}^2 R_{\text{loop}}}{2 \rho_0^2 \beta g c_p^2 \Delta z_{\text{th}}}\right)^{1/3}.$$
4. **Two-layer fast-neutron shield transmission:** $T_n = \exp\!\left[-(\Sigma_{R,1} t_1 + \Sigma_{R,2} t_2)\right]$.
5. **Fuel centerline temperature (phonon conductivity integral, $f_p = (1 - p)/(1 + 1.5 p)$):**
   $$T_{cl} = \frac{(A + B T_s)\,\exp\!\left(\frac{B q'_{\text{peak}}}{4\pi f_p}\right) - A}{B}.$$
6. **Structural alloy void swelling:** $\frac{\Delta V}{V_0} = \max\!\left[0,\; S_0\,(\bar{\sigma}_D \phi_{\text{fast}} t_{\text{yr}}\,(3.1536 \times 10^7) - \text{dpa}_0)\right]$.

## 2. Tightly Coupled vs. Decoupled Sensitivity Levers

Identifying which design parameters couple multiple domains versus which act independently prevents counterproductive design iterations. Raising peak linear heat rate $q'_{\text{peak}}$ simultaneously raises surface heat flux $q''_{\text{peak}}$ (shrinking $\text{MDNBR}$) and drives exponential growth in fuel centerline temperature $T_{cl}$, while increasing fuel porosity $p$ degrades $f_p$ and amplifies $T_{cl}$ without improving hydraulics. Conversely, thickening the outer hydrogenous shield layer $t_2$ or elevating the passive heat sink $\Delta z_{\text{th}}$ resolves $T_n$ or $\Delta T_{\text{nc}}$ violations with zero penalty to $\text{MDNBR}$, $T_{cl}$, or structural swelling.

## 3. Worked Example: Synthetic Coupled Five-Domain Evaluation

Consider a synthetic concept with $x_e = 0.140$, $\rho_f = 740\text{ kg/m}^3$, $\rho_g = 36\text{ kg/m}^3$, $S = 1.65$, $q''_{\text{peak}} = 1.25\text{ MW/m}^2$, $q''_{\text{CHF}} = 2.25\text{ MW/m}^2$, $\dot{Q}_{\text{dec}} = 12.0\text{ MW}$, $R_{\text{loop}} = 2600\text{ m}^{-4}$, $\rho_0 = 780\text{ kg/m}^3$, $\beta = 1.40 \times 10^{-3}\text{ K}^{-1}$, $c_p = 4500\text{ J/(kg}\cdot\text{K)}$, $\Delta z_{\text{th}} = 8.00\text{ m}$, $\Sigma_{R,1} t_1 + \Sigma_{R,2} t_2 = 10.35$, $A = 0.0420\text{ m}\cdot\text{K/W}$, $B = 2.20 \times 10^{-4}\text{ m/W}$, $T_s = 680\text{ K}$, $q'_{\text{peak}} = 32{,}000\text{ W/m}$, $p = 0.050$ ($f_p = 0.88372$), $\bar{\sigma}_D = 8.50 \times 10^{-22}\text{ cm}^2$, $\phi_{\text{fast}} = 2.60 \times 10^{14}\text{ cm}^{-2}\cdot\text{s}^{-1}$, $t_{\text{yr}} = 3.00\text{ yr}$, $\text{dpa}_0 = 10.0$, and $S_0 = 0.250\%/\text{dpa}$:

- $\alpha_{\text{exit}} = 0.6698$, $\text{MDNBR} = 1.800$, $\Delta T_{\text{nc}} = 51.71\text{ K}$, $T_n = e^{-10.35} = 3.200 \times 10^{-5}$, $T_{cl} = 1450.77\text{ K}$, and $\Delta V/V_0 = 2.727\%$.

## 4. Assumptions and Boundaries

Algebraic screening neglects two-phase flashing inside natural-circulation risers, spatial axial flux coupling between void fraction and power shape, and temperature-dependent cladding creep. All constants are synthetic teaching numbers.


## 5. Deriving the Coupled Screens and Their Sensitivities

The void-fraction expression follows from a separated-flow, constant-slip mass-flux split. Let the vapor mass fraction be $x$, the liquid and vapor densities be $\rho_f$ and $\rho_g$, and let the slip ratio be $S=u_g/u_f$. For total mass flow $\dot m$ and channel area $A$, the phase mass flows are $\dot m_g=x\dot m$ and $\dot m_f=(1-x)\dot m$. Thus

$$u_g=\frac{x\dot m}{\rho_g\alpha A},\qquad
u_f=\frac{(1-x)\dot m}{\rho_f(1-\alpha)A},\qquad
S=\frac{u_g}{u_f}=\frac{x\rho_f(1-\alpha)}{(1-x)\rho_g\alpha}.$$

Solving for the void fraction gives

$$\alpha=\frac{x\rho_f}{x\rho_f+S(1-x)\rho_g}
=\frac{1}{1+S\frac{1-x}{x}\frac{\rho_g}{\rho_f}}.$$

The factor $S=1$ reduces to the homogeneous-equilibrium limit; for $S\ne1$ this is a separated-flow/constant-slip closure, not a homogeneous-mixture assumption. The derivation assumes a constant slip ratio across the channel and no flashing or phase change after the quality is specified. The last assumption is the weakest near the exit of a heated channel, where the quality changes along the length. A single exit-quality screen therefore does not resolve the axial void profile, and it cannot by itself demonstrate that a boiling crisis is avoided at every elevation.

The natural-circulation temperature rise is obtained by combining an energy balance with a buoyancy-driven momentum balance. The heat rate is $\dot Q_{\mathrm{dec}}=\dot m c_p\Delta T_{\mathrm{nc}}$, while the loop mass flow for a closed natural-circulation path scales as $\dot m\propto(\rho_0^2\beta g\Delta z_{\mathrm{th}}\Delta T_{\mathrm{nc}}/R_{\mathrm{loop}})^{1/2}$. Eliminating the mass flow gives

$$\Delta T_{\mathrm{nc}}\propto\left(\frac{\dot Q_{\mathrm{dec}}^2R_{\mathrm{loop}}}{\rho_0^2\beta g c_p^2\Delta z_{\mathrm{th}}}\right)^{1/3}.$$

The cube-root dependence is the important qualitative result: doubling decay heat raises the loop temperature rise by only a factor of about $2^{1/3}=1.26$, not by a factor of two, because the resulting density difference also increases the flow. The relation is still a screen. It ignores form losses that do not scale with the same exponent, two-phase flashing in the riser, and the possibility that the loop becomes flow-unstable before the calculated temperature rise is reached.

The fuel-temperature expression is a one-dimensional steady conduction solution with a phonon conductivity that falls as temperature rises. Using an exponential conductivity model $k(T)=1/(A+BT)$ and integrating Fourier's law from the pellet surface to the centerline gives the stated logarithmic result. The porosity factor $f_p$ multiplies the effective conductivity. For the synthetic numbers, the surface temperature is 680 K, the conductivity integral produces a centerline temperature of about 1450.77 K, and the gap between surface and centerline is larger than the surface-to-coolant drop. That split is a warning: a change in porosity or conductivity is not a small correction to the thermal margin in this example.

The swelling screen is deliberately piecewise. Below the incubation dose, the model returns zero; above it, swelling rises linearly with the dose increment. A real alloy has a transient regime, a dose-rate dependence, and a temperature window, none of which the screen resolves. The screen is useful because it preserves the two parameters that a single-dose measurement confounds: the incubation threshold and the post-incubation slope. It is not useful as a lifetime prediction.

A compact sensitivity table makes the coupling visible. A 10% increase in $q'_{\mathrm{peak}}$ raises the surface heat flux by 10%, reduces the DNBR proxy by roughly 9%, and increases the exponential fuel temperature rise by more than 10% because the exponent is linear in $q'$. A 10% increase in the passive-loop elevation raises the natural-circulation flow and lowers $\Delta T_{\mathrm{nc}}$ by roughly 3% through the cube root. A 10% increase in fast fluence raises swelling above the incubation threshold by 10% of the accumulated dose increment. These are not interchangeable margins. The design reviewer should state which lever is being moved and which screen is expected to respond.

## 6. Reading the Example as a Review Problem

The worked example passes the DNBR screen at 1.80, passes the transmission screen with a very small transmission, and passes the swelling screen with a 2.727% volume change under the declared model. It does not pass a real thermal-design review, because the centerline screen has no failure criterion and the gap conductance is a constant. A reviewer should ask whether the calculated centerline is close to a material limit, whether the fuel conductivity remains valid at that temperature, and whether the swelling proxy is being compared with a dimensional acceptance criterion that the model does not contain.

The most useful sensitivity is the one that changes the decision. If reducing the linear heat rate by 5% moves the centerline from 1450 K to a value that still exceeds a hypothetical limit, the thermal conclusion is robust to that change. If reducing the gap conductance by 20% moves the centerline across the limit, the conclusion is fragile. The model can support the second statement only when it reports the parameter range and the resulting temperature range. A single nominal pass is not enough.

The boundary of the exercise is therefore threefold: the equations are steady and lumped, the constants are synthetic, and the outputs are screening metrics rather than qualification criteria. Within that boundary, the coupled calculation is reproducible and useful. Outside it, a sentence that calls the concept "safe," "licensed," or "ready for operation" would be unsupported by the model.
