# Fluid, heat and mass transfer model concepts

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional fluids and species $A$, $B$, and $S$ with no line sizing, pump rating, exchanger rating, or operating claims.

## 1. Unified Driving-Force and Resistance Architecture

Transport phenomena unify momentum, thermal energy, and species mass transfer through a shared constitutive structure: a steady flux equals a thermodynamic or mechanical driving force divided by an effective transport resistance. However, every reduced transport formula is valid only inside explicit geometry, flow-regime, property-basis, and boundary-condition limits.

Three foundational concepts anchor introductory transport models:
- **Fluid continuity and mechanical energy:** For steady incompressible flow of volumetric rate $Q$ through cross-sectional area $A$, area-averaged speed satisfies $v = Q/A$ (for synthetic $Q = 0.020\text{ m}^3/\text{s}$ and $A = 0.005\text{ m}^2$, $v = 4\text{ m/s}$). Continuity constrains kinematics but never supplies frictional losses on its own.
- **Pump–system curve intersection:** A **system curve** plots required head versus flow (static elevation/pressure head plus flow-dependent friction head), whereas an idealized **pump curve** plots supplied head versus flow. Their intersection gives a conditional operating point for those two declared curves alone—never a pump selection, cavitation check, or equipment rating.
- **Series heat and mass resistances:** One-dimensional steady conduction across planar layers and convective films adds resistances in series along a single transfer path; two-film interphase mass transfer adds phase resistances weighted by the equilibrium partition slope.

## 2. First-Principles Derivation

### A. Extended Mechanical Energy Balance and Darcy–Fanning Friction Relation

Integrating the steady incompressible Navier–Stokes momentum equation along a streamtube of constant density $\rho$ with shaft head $h_p$ added by a pump and viscous dissipation represented as friction head loss $h_f \ge 0$ gives the **extended mechanical energy balance**:

$$\frac{P_2 - P_1}{\rho g} + \frac{\alpha_2 v_2^2 - \alpha_1 v_1^2}{2g} + (z_2 - z_1) = h_p - h_f,$$

where $\alpha_k$ is the kinetic-energy profile correction factor ($\alpha = 2$ for laminar parabolic flow; $\alpha \approx 1.05$ for fully turbulent flow). For straight circular pipe of length $L$ and diameter $D$, dimensional analysis and wall-shear force balance ($\Delta P_{\text{fric}}\frac{\pi D^2}{4} = \tau_w \pi D L$) yield the **Darcy–Weisbach** head-loss relation:

$$h_f = \frac{\Delta P_{\text{fric}}}{\rho g} = f_D\,\frac{L}{D}\,\frac{v^2}{2g}, \qquad f_D = 4\,f_F = \frac{8\,\tau_w}{\rho v^2}.$$

The factor of 4 separating Darcy friction factor $f_D$ from Fanning friction factor $f_F$ is a classic unit-convention hazard. With synthetic $f_D = 0.020$, $L/D = 100$, $v = 2\text{ m/s}$, and $g = 10\text{ m/s}^2$, $h_f = 0.020 \times 100 \times 4 / (2 \times 10) = 0.4\text{ m}$.

### B. Composite Series Thermal Resistance and Two-Film Mass Resistance

Under 1D steady heat transfer with zero internal generation, uniform heat rate $\dot{Q}$ traverses inner convection ($h_i, A_i$), wall conduction ($k_w$), and outer convection ($h_o, A_o$). Equating $\dot{Q}$ across each layer and summing temperature drops yields:

$$\dot{Q} = \frac{T_{\infty,i} - T_{\infty,o}}{R_{\text{tot}}}, \qquad R_{\text{tot}} = \frac{1}{h_i A_i} + R_{\text{wall}} + \frac{1}{h_o A_o},$$

where $R_{\text{wall}} = \frac{\Delta x}{k_w A}$ for a planar wall of thickness $\Delta x$ and $R_{\text{wall}} = \frac{\ln(r_o/r_i)}{2\pi k_w L}$ for a cylindrical tube wall of length $L$. Defining overall conductance $U A = R_{\text{tot}}^{-1}$ shows why any quoted overall coefficient $U_o$ must declare its reference area $A_o$: $U_o A_o = U_i A_i$.

In steady dilute interphase mass transfer of generic species $A$ between gas ($y$) and liquid ($x$) obeying linear interfacial equilibrium $y_i = m x_i$, matching molar fluxes $N_A = k_y(y - y_i) = k_x(x_i - x)$ and eliminating the unmeasured interface state $(x_i, y_i)$ yields the exact **two-film resistance addition law**:

$$N_A = K_y\,(y - m x), \qquad \frac{1}{K_y} = \frac{1}{k_y} + \frac{m}{k_x}, \qquad \frac{1}{K_x} = \frac{1}{k_x} + \frac{1}{m k_y}.$$

When $m \ll 1$ (highly soluble solute), $m/k_x$ vanishes and gas-film resistance $1/k_y$ controls; when $m \gg 1$ (sparingly soluble solute), liquid-film resistance $m/k_x$ controls.

### C. Differential Derivation of LMTD and Countercurrent Effectiveness–NTU

Consider a steady adiabatic countercurrent heat exchanger with constant overall coefficient $U$, constant heat capacity rates $C_h = \dot{m}_h c_{p,h}$ (hot) and $C_c = \dot{m}_c c_{p,c}$ (cold), and no phase change. Across differential area $\mathrm{d}A$ moving from hot-inlet end 1 to hot-outlet end 2, both streams drop in temperature along the $+A$ coordinate:

$$\mathrm{d}\dot{Q} = -C_h\,\mathrm{d}T_h = -C_c\,\mathrm{d}T_c = U\,(T_h - T_c)\,\mathrm{d}A.$$

Defining local driving force $\theta(A) = T_h(A) - T_c(A)$ and subtracting the two energy equations yields a separable linear ODE:

$$\frac{\mathrm{d}\theta}{\mathrm{d}A} = \frac{\mathrm{d}T_h}{\mathrm{d}A} - \frac{\mathrm{d}T_c}{\mathrm{d}A} = -U\left(\frac{1}{C_h} - \frac{1}{C_c}\right)\theta.$$

Integrating from end 1 ($\theta = \Delta T_1$) to end 2 ($\theta = \Delta T_2$) across total area $A$ gives

$$\ln\left(\frac{\Delta T_2}{\Delta T_1}\right) = -U A\left(\frac{1}{C_h} - \frac{1}{C_c}\right).$$

Since overall balances satisfy $\frac{1}{C_h} - \frac{1}{C_c} = \frac{(T_{h,\text{in}} - T_{h,\text{out}}) - (T_{c,\text{out}} - T_{c,\text{in}})}{\dot{Q}} = \frac{\Delta T_1 - \Delta T_2}{\dot{Q}}$, substituting eliminates $C_h, C_c$ and proves the **Logarithmic Mean Temperature Difference (LMTD)** relation:

$$\dot{Q} = U A\,\Delta T_{\text{lm}}, \qquad \Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)}.$$

By L'Hôpital's rule, $\lim_{\Delta T_2 \to \Delta T_1} \Delta T_{\text{lm}} = \Delta T_1$, and by strict concavity of $\ln$, $\Delta T_{\text{lm}} < \frac{1}{2}(\Delta T_1 + \Delta T_2)$ whenever $\Delta T_1 \ne \Delta T_2$.

Now define $C_{\min} = \min(C_h, C_c)$, $C_{\max} = \max(C_h, C_c)$, capacity-rate ratio $C_r = C_{\min}/C_{\max} \in [0, 1]$, Number of Transfer Units $\mathrm{NTU} = U A / C_{\min}$, and thermal effectiveness $\varepsilon = \dot{Q} / \dot{Q}_{\max}$ where $\dot{Q}_{\max} = C_{\min}(T_{h,\text{in}} - T_{c,\text{in}})$. Writing $\Delta T_2 / \Delta T_1 = (1 - \varepsilon)/(1 - C_r \varepsilon)$ for the countercurrent arrangement and substituting into $\ln(\Delta T_2/\Delta T_1) = -\mathrm{NTU}(1 - C_r)$ solves explicitly for **countercurrent effectiveness**:

$$\varepsilon_{\text{cf}} = \frac{1 - \exp\!\left[-\mathrm{NTU}(1 - C_r)\right]}{1 - C_r \exp\!\left[-\mathrm{NTU}(1 - C_r)\right]} \quad (C_r < 1), \qquad \varepsilon_{\text{cf}} = \frac{\mathrm{NTU}}{1 + \mathrm{NTU}} \quad (C_r = 1).$$

By identical integration with opposite sign for $C_c$, **cocurrent (parallel-flow)** effectiveness is bounded strictly below unity whenever $C_r > 0$:

$$\varepsilon_{\text{pf}} = \frac{1 - \exp\!\left[-\mathrm{NTU}(1 + C_r)\right]}{1 + C_r} < \frac{1}{1 + C_r}.$$

Countercurrent flow permits temperature cross ($T_{c,\text{out}} > T_{h,\text{out}}$) and approaches $\varepsilon_{\text{cf}} \to 1$ as $\mathrm{NTU} \to \infty$, whereas parallel flow saturates asymptotically at $(1 + C_r)^{-1}$.

## 3. Quantitative Scaling and Regime Comparison

| Transport Regime | Dimensionless Group | Governing Scaling Law | Physical Interpretation | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Laminar pipe friction | $\mathrm{Re} = \frac{\rho v D}{\mu} < 2100$ | $f_D = 64/\mathrm{Re}$, $\Delta P \propto \mu v / D^2$ | Viscous momentum diffusion controls drag | Confusing Darcy $f_D$ with Fanning $f_F = f_D/4$ |
| Fully rough turbulent flow | $\mathrm{Re} > 4000$, high $\epsilon/D$ | $f_D \approx f_D(\epsilon/D)$, $\Delta P \propto \rho v^2 / D$ | Inertial eddies and wall roughness dominate | Applying smooth-tube or laminar $64/\mathrm{Re}$ formula |
| Balanced countercurrent exchanger | $C_r = 1$, $\mathrm{NTU} = UA/C_{\min}$ | $\varepsilon = \frac{\mathrm{NTU}}{1 + \mathrm{NTU}}$; $\Delta T_1 = \Delta T_2$ | Uniform driving force; diminishing return at high $\mathrm{NTU}$ | Evaluating $0/0$ in LMTD instead of taking limit $\Delta T_1$ |
| Phase-change / condenser limit | $C_r \to 0$ ($C_{\max} \to \infty$) | $\varepsilon = 1 - \exp(-\mathrm{NTU})$ (all geometries) | Isothermal boiling/condensing stream fixes one side | Using $C_r > 0$ formula with unmodeled sensible subcooling |
| Interphase mass transfer | $\mathrm{Bi}_m$ / film ratio $\frac{m k_y}{k_x}$ | $1/K_y = 1/k_y + m/k_x$ | Larger resistance controls overall flux | Adding resistances on mismatched mole vs mass bases |

## 4. Worked Examples

### Example A: Ideal Exchanger LMTD Comparison

For synthetic terminal temperature differences $\Delta T_1 = 40\text{ K}$ and $\Delta T_2 = 20\text{ K}$,

$$\Delta T_{\text{lm}} = \frac{40 - 20}{\ln(40 / 20)} = \frac{20}{\ln 2} \approx 28.8539008\text{ K}.$$

Using the arithmetic mean $30\text{ K}$ overstates the true driving force by $3.97\%$ (and diverges rapidly as $\Delta T_1/\Delta T_2$ increases).

### Example B: Countercurrent vs Cocurrent Effectiveness–NTU

Consider a synthetic single-pass countercurrent heat exchanger with $\mathrm{NTU} = 2.0$ and capacity-rate ratio $C_r = 0.50$. Computing the dimensionless exponent $\mathrm{NTU}(1 - C_r) = 2.0 \times 0.50 = 1.0$:

$$\varepsilon_{\text{cf}} = \frac{1 - e^{-1.0}}{1 - 0.50\,e^{-1.0}} = \frac{1 - 0.367879}{1 - 0.183940} = \frac{0.632121}{0.816060} \approx 0.774601.$$

At the exact same $\mathrm{NTU} = 2.0$ and $C_r = 0.50$, a cocurrent parallel-flow unit achieves only $\varepsilon_{\text{pf}} = (1 - e^{-3.0}) / 1.50 \approx 0.633475$ and can never exceed $(1 + 0.50)^{-1} = 0.6667$ regardless of area.

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Reduced transport models break down under five major engineering confounders:
1. **Correlation domain extrapolation:** Applying a forced-convection or friction correlation outside its validated $\mathrm{Re}$, $\mathrm{Pr}$, $\mathrm{Sc}$, roughness, or geometry range yields invalid numbers even when positive.
2. **Variable properties and phase change inside a single $U$:** Temperature-dependent viscosity, fouling resistance buildup, or partial boiling/condensation violates constant-$U$, constant-$c_p$ LMTD and NTU derivations.
3. **Multipass flow distortion:** Shell-and-tube or crossflow exchangers require geometric correction factors $F_T < 1$ on $\Delta T_{\text{lm}}$ (or flow-specific $\varepsilon\text{–}\mathrm{NTU}$ relations); applying pure countercurrent $\varepsilon_{\text{cf}}$ overpredicts heat transfer.
4. **Chemical reaction inside the mass-transfer film:** Fast reaction steepens concentration gradients and enhances flux above physical $k_x$, invalidating simple nonreactive two-film resistance addition.
5. **Multiphase or compressible pipe flow:** Flashing, gas–liquid slip, entrance lengths, and fitting losses invalidate constant-density straight-pipe Darcy calculations.

This original reading is part of an explicitly partial university-level survey. It is unreviewed and formative-only. Every process, stream, property and observation is synthetic and fictional; generic labels A, B and S do not identify real chemicals. Worked precision supports reproducible arithmetic, not measurement accuracy. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied. Qualified scientific, engineering, safety and instructional review remains unresolved.
