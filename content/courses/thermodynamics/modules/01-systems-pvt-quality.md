# Thermodynamic Systems, Equilibrium, P-v-T Surfaces, and Quality Interpolation

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical plant, boiler, or pressure-vessel operating claims.

## 1. Systems, Boundaries, and State Postulate

Classical thermodynamics tracks macroscopic energy and entropy transfers across well-defined boundaries. A **closed system** (control mass) encloses a fixed quantity of matter whose boundary may deform—such as a synthetic gas confined behind a frictionless piston—allowing heat $Q$ and work $W$ to cross without mass flow. An **open system** (control volume) encloses a geometric region through which mass streams enter and exit across control surfaces, carrying enthalpy, kinetic energy, and potential energy. An **isolated system** permits neither mass nor energy interaction across its boundary.

Macroscopic properties divide into **intensive properties** (independent of system extent, such as temperature $T$, pressure $P$, specific volume $v = V/m$, and specific internal energy $u = U/m$) and **extensive properties** (proportional to mass $m$, such as volume $V$, total internal energy $U$, and total entropy $S$). Dividing any extensive property by mass (or molar amount $N$) produces its intensive specific (or molar) counterpart.

Under the **state postulate**, the equilibrium state of a **simple compressible system**—a pure substance free of significant electrical, magnetic, gravitational, surface-tension, or motion effects—is uniquely fixed by **two independent, intensive thermodynamic properties**. Why two? One property characterizes thermal/internal excitation, while the second characterizes mechanical/volumetric compression. Careful verification of independence is essential: inside the two-phase liquid–vapor saturation dome, temperature and pressure are functionally coupled ($T = T_{\text{sat}}(P)$), so $(T, P)$ cannot independently fix a wet mixture state. Instead, one must pair $(T, v)$, $(P, v)$, $(T, x)$, or $(P, x)$, where $x$ is vapor quality.

## 2. Zeroth Law, Equilibrium, and P-v-T Property Surfaces

Thermodynamic **equilibrium** requires simultaneous **thermal equilibrium** (uniform temperature, no internal heat flow), **mechanical equilibrium** (force balance, no unbalanced pressure gradients), **phase equilibrium** (equal chemical potential across coexisting phases, stopping net mass transfer between liquid and vapor), and **chemical equilibrium** (zero net reaction affinity). The **Zeroth Law of Thermodynamics** establishes that thermal equilibrium is transitive: if system $A$ and system $B$ are each in thermal equilibrium with a reference thermometer $C$, then $A$ and $B$ are in thermal equilibrium with each other, justifying empirical temperature scales and the Kelvin absolute thermodynamic scale ($T\text{ [K]} = T\,[^\circ\text{C}] + 273.15$).

For a pure simple compressible substance, all equilibrium states lie on a continuous $P\text{-}v\text{-}T$ surface. Projecting that surface onto the $P\text{-}v$, $T\text{-}v$, and $P\text{-}T$ planes reveals key phase regions:
- **Subcooled (compressed) liquid:** at fixed $P$, $T < T_{\text{sat}}(P)$ and $v < v_f(T)$. Because liquids have small isothermal compressibility $\kappa_T$, compressed-liquid specific volume and internal energy are often approximated by saturated-liquid values at the same temperature ($v \approx v_f(T)$, $u \approx u_f(T)$), whereas enthalpy requires the pressure correction $h \approx h_f(T) + v_f(T)[P - P_{\text{sat}}(T)]$ when pressure differences exceed several megapascals.
- **Saturated liquid–vapor mixture:** bounded by the saturated-liquid line ($x = 0$, subscript $f$) and saturated-vapor line ($x = 1$, subscript $g$), meeting at the **critical point** $(T_c, P_c, v_c)$ where latent enthalpy $h_{fg} = h_g - h_f$ vanishes. Above $P_c$ and $T_c$ lies the **supercritical fluid** region where no discrete liquid–vapor meniscus forms.
- **Superheated vapor:** at fixed $P$, $T > T_{\text{sat}}(P)$ and $v > v_g(P)$ (equivalently, at fixed $T$, $P < P_{\text{sat}}(T)$).

## 3. Vapor Quality and Linear Property Interpolation

Inside the two-phase liquid–vapor dome, mass-weighted **vapor quality** $x$ is defined as the fraction of total mixture mass present as saturated vapor:

$$x = \frac{m_g}{m_{\text{total}}} = \frac{m_g}{m_f + m_g}, \qquad 0 \le x \le 1.$$

Quality is undefined outside the saturation dome (it does not exceed $1$ in superheated vapor or drop below $0$ in compressed liquid). Because total volume, internal energy, enthalpy, and entropy are extensive sums of the saturated liquid and saturated vapor phases, any specific property $y \in \{v, u, h, s\}$ follows the lever rule:

$$y = (1 - x)y_f + x y_g = y_f + x\,y_{fg}, \qquad y_{fg} \equiv y_g - y_f.$$

Solving for quality from a measured or specified property $y$ yields:

$$x = \frac{y - y_f}{y_g - y_f} = \frac{y - y_f}{y_{fg}}.$$

Notice a common pitfall: **mass fraction** $x$ is not **volume fraction** $\alpha_g = V_g / V_{\text{total}}$. Because $v_g$ is often orders of magnitude larger than $v_f$ at moderate pressures, a mixture with quality $x = 0.05$ can still be dominated by vapor volume! Specifically, $\alpha_g = \frac{x v_g}{(1 - x)v_f + x v_g}$.

When discrete tabular entries bracket a desired state $(T_1 < T < T_2)$ at fixed pressure (or pressure entries $P_1 < P < P_2$ at fixed temperature), **linear interpolation** approximates property $y(T)$ as:

$$y(T) \approx y_1 + \frac{T - T_1}{T_2 - T_1}(y_2 - y_1).$$

Linear interpolation is accurate only across narrow intervals without phase boundaries or critical-point curvature. Across the saturation curve itself, properties jump discontinuously in slope; never linearly interpolate across a phase boundary between liquid and superheated vapor. Double linear interpolation (bilinear interpolation) handles states between two tabulated pressures and two tabulated temperatures sequentially.

## 4. Worked Example: Synthetic Fluid `SynthFluid-1` Two-Phase and Superheated State Evaluation

Consider a synthetic pure working fluid `SynthFluid-1` tabulated at $P = 0.600\text{ MPa}$:
- Saturation properties at $0.600\text{ MPa}$: $T_{\text{sat}} = 432.0\text{ K}$, $v_f = 0.00110\text{ m}^3/\text{kg}$, $v_g = 0.3157\text{ m}^3/\text{kg}$, $h_f = 670.4\text{ kJ/kg}$, $h_{fg} = 2086.0\text{ kJ/kg}$, $s_f = 1.931\text{ kJ/(kg}\cdot\text{K)}$, $s_g = 6.760\text{ kJ/(kg}\cdot\text{K)}$.
- Superheated vapor entries at $0.600\text{ MPa}$: at $T_1 = 480.0\text{ K}$, $h_1 = 2860.0\text{ kJ/kg}$ and $v_1 = 0.3600\text{ m}^3/\text{kg}$; at $T_2 = 520.0\text{ K}$, $h_2 = 2948.0\text{ kJ/kg}$ and $v_2 = 0.3960\text{ m}^3/\text{kg}$.

**Part A (Wet Mixture Identification):** Suppose a rigid tank of volume $V = 0.250\text{ m}^3$ holds $m = 2.00\text{ kg}$ of `SynthFluid-1` at $P = 0.600\text{ MPa}$.
1. Specific volume is $v = V/m = 0.250 / 2.00 = 0.1250\text{ m}^3/\text{kg}$. Since $v_f = 0.00110 < 0.1250 < 0.3157 = v_g$, the state is a two-phase mixture at $T = T_{\text{sat}} = 432.0\text{ K}$.
2. Quality is:
   $$x = \frac{0.1250 - 0.00110}{0.3157 - 0.00110} = \frac{0.1239}{0.3146} = 0.3938.$$
3. Specific enthalpy and specific entropy are:
   $$h = 670.4 + 0.3938(2086.0) = 1491.9\text{ kJ/kg}, \qquad s = 1.931 + 0.3938(6.760 - 1.931) = 3.833\text{ kJ/(kg}\cdot\text{K)}.$$
4. Specific internal energy follows from $u = h - P v$:
   $$u = 1491.9 - (600.0\text{ kPa})(0.1250\text{ m}^3/\text{kg}) = 1491.9 - 75.0 = 1416.9\text{ kJ/kg}.$$

**Part B (Superheated Interpolation):** At $P = 0.600\text{ MPa}$ and $T = 495.0\text{ K}$ ($T > T_{\text{sat}}$), the interpolation weight is $w = (495.0 - 480.0)/(520.0 - 480.0) = 0.375$. Thus:
$$h(495.0\text{ K}) \approx 2860.0 + 0.375(2948.0 - 2860.0) = 2893.0\text{ kJ/kg}.$$

## 5. Model Boundaries and Non-Operational Scope

Pure-substance property surfaces assume local thermodynamic equilibrium, single-component chemical purity, negligible capillary curvature (large drops/bubbles), and quasi-static measurement. Near the critical point, isothermal compressibility diverges and linear table interpolation breaks down rapidly. All fluids and state tables in this lesson are synthetic teaching constructions; this reading provides no boiler inspection criteria, pressure-relief sizing, or physical plant operating procedures.
