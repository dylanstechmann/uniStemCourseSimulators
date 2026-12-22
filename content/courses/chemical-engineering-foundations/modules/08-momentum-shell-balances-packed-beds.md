# Momentum shell balances, packed beds and compressible bounds

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional fluids $A$ and $B$ with no line sizing, pump rating, relief-valve sizing, or plant operating claims.

## 1. From Empirical Friction Factors to Microscopic Momentum Transport

Macroscopic friction-head relations summarize wall drag through a single dimensionless factor $f_D$, concealing how velocity profiles form inside ducts, how viscous and inertial losses trade off in porous catalytic beds, and why acoustic wave speed bounds compressible gas flows. Shell momentum balances derive exact laminar stress and velocity fields from Newton's second law and constitutive viscosity; the Ergun correlation generalizes flow resistance across porous packed media; and isentropic gas dynamics establishes sonic choking ceilings.

## 2. First-Principles Derivation

### A. Cylindrical Shell Momentum Balance, Hagen–Poiseuille, and Laminar $f_D = 64/\mathrm{Re}$

Consider steady, fully developed, incompressible, laminar flow of a Newtonian fluid (constant density $\rho$ and dynamic viscosity $\mu$) in a horizontal circular conduit of inner radius $R$ and length $L$ driven by pressure drop $\Delta P = P_{\text{in}} - P_{\text{out}} > 0$. Construct an annular cylindrical shell of inner radius $r$, outer radius $r + \Delta r$, and length $L$. At steady state with zero axial acceleration (fully developed $v_z = v_z(r)$ only), net viscous shear force on the lateral cylindrical faces balances net pressure force on the annular end faces:

$$\left.(2\pi r L\,\tau_{rz})\right|_{r} - \left.(2\pi r L\,\tau_{rz})\right|_{r + \Delta r} + (2\pi r\,\Delta r)(P_{\text{in}} - P_{\text{out}}) = 0.$$

Dividing by $2\pi L\,\Delta r$ and taking $\Delta r \to 0$ yields the exact **cylindrical shear-stress differential equation**:

$$\frac{\mathrm{d}(r\,\tau_{rz})}{\mathrm{d}r} = \frac{\Delta P}{L}\,r \implies \tau_{rz}(r) = \frac{\Delta P}{2 L}\,r + \frac{C_1}{r}.$$

Because momentum flux must stay finite at the axis $r = 0$, $C_1 = 0$, proving a **strictly linear shear-stress profile** peaking at the wall ($\tau_w = R\,\Delta P / (2 L)$). Substituting Newton's law of viscosity $\tau_{rz} = -\mu\,\frac{\mathrm{d}v_z}{\mathrm{d}r}$ and integrating with the no-slip boundary condition $v_z(R) = 0$ produces the **parabolic laminar velocity profile**:

$$\frac{\mathrm{d}v_z}{\mathrm{d}r} = -\frac{\Delta P}{2\mu L}\,r \implies v_z(r) = \frac{\Delta P\,R^2}{4\mu L}\left[1 - \left(\frac{r}{R}\right)^2\right] = v_{\max}\left[1 - \left(\frac{r}{R}\right)^2\right].$$

Integrating across the circular cross section gives volumetric flow $Q$ (**Hagen–Poiseuille law**) and area-averaged velocity $v_{\text{avg}}$:

$$Q = \int_{0}^{R} 2\pi r\,v_z(r)\,\mathrm{d}r = \frac{\pi R^4\,\Delta P}{8\mu L}, \qquad v_{\text{avg}} = \frac{Q}{\pi R^2} = \frac{\Delta P\,R^2}{8\mu L} = \frac{1}{2}\,v_{\max}.$$

Notice two dramatic consequences: first, $Q \propto R^4$ means halving conduit radius cuts flow sixteenfold at fixed $\Delta P/L$; second, substituting $\tau_w = \frac{R\Delta P}{2L} = \frac{4\mu v_{\text{avg}}}{R} = \frac{8\mu v_{\text{avg}}}{D}$ into the Darcy friction definition $f_D = \frac{8\tau_w}{\rho v_{\text{avg}}^2}$ proves from first principles the exact laminar friction law:

$$f_D = \frac{8(8\mu v_{\text{avg}}/D)}{\rho v_{\text{avg}}^2} = \frac{64\,\mu}{\rho v_{\text{avg}} D} = \frac{64}{\mathrm{Re}}, \qquad \text{valid only for } \mathrm{Re} = \frac{\rho v_{\text{avg}} D}{\mu} < 2100.$$

### B. Packed-Bed Hydraulic Radius and Dimensionless Ergun Crossover

Inside a packed bed of uniform spheres (particle diameter $D_p$, specific surface area per particle volume $a_v = 6/D_p$, void fraction $\varepsilon$, superficial velocity $v_0 = Q/A_{\text{bed}}$), fluid moves through tortuous void channels at mean interstitial velocity $v_i = v_0 / \varepsilon$ with characteristic hydraulic radius

$$R_h = \frac{\text{void volume}}{\text{wetted particle surface}} = \frac{\varepsilon}{a_v(1 - \varepsilon)} = \frac{\varepsilon\,D_p}{6(1 - \varepsilon)}.$$

Replacing pipe diameter by $4 R_h$ and velocity by $v_i = v_0/\varepsilon$ inside laminar Hagen–Poiseuille scaling yields the viscous **Blake–Kozeny** term (empirical tortuosity prefactor $150$), while adding turbulent wake form drag yields the inertial **Burke–Plummer** term (prefactor $1.75$). Summing both limits forms the **Ergun equation**:

$$\frac{\Delta P}{L} = 150\,\frac{(1 - \varepsilon)^2}{\varepsilon^3}\,\frac{\mu v_0}{D_p^2} + 1.75\,\frac{1 - \varepsilon}{\varepsilon^3}\,\frac{\rho v_0^2}{D_p}.$$

Defining the modified **packed-bed particle Reynolds number** $\mathrm{Re}_p$ and dimensionless **Ergun friction factor** $f_p$ collapses both regimes onto one universal curve:

$$\mathrm{Re}_p = \frac{\rho v_0 D_p}{\mu(1 - \varepsilon)}, \qquad f_p = \frac{\Delta P}{L}\,\frac{D_p}{\rho v_0^2}\,\frac{\varepsilon^3}{1 - \varepsilon} = \frac{150}{\mathrm{Re}_p} + 1.75.$$

From this dimensionless form, the exact **inertial pressure-drop fraction** $\phi_{\text{inert}}$ is immediately

$$\phi_{\text{inert}} = \frac{\Delta P_{\text{inert}}}{\Delta P_{\text{tot}}} = \frac{1.75\,\mathrm{Re}_p}{150 + 1.75\,\mathrm{Re}_p},$$

revealing that viscous and inertial losses contribute equally at $\mathrm{Re}_{p,\text{eq}} = 150/1.75 \approx 85.71$. Both terms scale with $\varepsilon^{-3}$, so even small bed compaction escalates $\Delta P/L$ steeply.

### C. Isentropic Compressible Flow and Sonic Choked Pressure Ratio

When gas speed approaches the acoustic speed $c = \sqrt{\gamma R_g T / M_w}$ (where $\gamma = c_p / c_v$ and Mach number $M = v / c$), density changes exceed $5\%$ above $M \approx 0.3$ and incompressible balances fail. For steady, adiabatic, frictionless (isentropic) ideal-gas expansion from stagnation state $(T_0, P_0)$ to static state $(T, P)$ at velocity $v$:

$$c_p T + \frac{v^2}{2} = c_p T_0 \implies \frac{T_0}{T} = 1 + \frac{v^2}{2 c_p T} = 1 + \frac{\gamma - 1}{2}\,M^2,$$

since $c_p = \frac{\gamma}{\gamma - 1}\frac{R_g}{M_w}$. Applying the isentropic ideal-gas relation $P/P_0 = (T/T_0)^{\gamma/(\gamma - 1)}$ gives

$$\frac{P}{P_0} = \left(1 + \frac{\gamma - 1}{2}\,M^2\right)^{-\frac{\gamma}{\gamma - 1}}.$$

Evaluating at the sonic throat ($M = 1$) where mass flux $G = \rho v$ reaches its thermodynamic maximum proves the **critical choked pressure ratio** and choked mass flux scaling:

$$\frac{P^*}{P_0} = \left(\frac{2}{\gamma + 1}\right)^{\frac{\gamma}{\gamma - 1}}, \qquad G^* = P_0\sqrt{\frac{\gamma M_w}{R_g T_0}}\left(\frac{2}{\gamma + 1}\right)^{\frac{\gamma + 1}{2(\gamma - 1)}}.$$

Lowering downstream backpressure below $P^*$ cannot propagate pressure signals upstream against sonic outflow, so $G$ saturates at $G^*$ proportional to $P_0/\sqrt{T_0}$.

## 3. Quantitative Scaling and Regime Comparison

| Momentum Flow Regime | Controlling Dimensionless Group | Governing Pressure-Drop / Flux Law | Key Sensitivity Scaling | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Laminar circular tube | $\mathrm{Re} = \frac{\rho v_{\text{avg}} D}{\mu} < 2100$ | $Q = \frac{\pi R^4 \Delta P}{8\mu L}$; $f_D = 64/\mathrm{Re}$ | $Q \propto R^4$, $\Delta P \propto \mu v / R^2$ | Applying laminar formula at $\mathrm{Re} > 2100$ or dropping factor 8 |
| Viscous packed bed (Blake–Kozeny) | $\mathrm{Re}_p = \frac{\rho v_0 D_p}{\mu(1-\varepsilon)} < 10$ | $\frac{\Delta P}{L} \approx 150\frac{(1-\varepsilon)^2}{\varepsilon^3}\frac{\mu v_0}{D_p^2}$ | Linear in $v_0$; $\propto \varepsilon^{-3} D_p^{-2}$ | Ignoring porosity sensitivity $\varepsilon^{-3}$ |
| Transitional / inertial packed bed | $\mathrm{Re}_p \gtrsim 85.7$ ($\phi_{\text{inert}} \ge 50\%$) | $f_p = \frac{150}{\mathrm{Re}_p} + 1.75$; $\phi_{\text{inert}} = \frac{1.75\mathrm{Re}_p}{150 + 1.75\mathrm{Re}_p}$ | Approaches $\Delta P \propto \rho v_0^2 / D_p$ | Dropping $(1-\varepsilon)$ from $\mathrm{Re}_p$ or omitting inertial term |
| Subsonic incompressible gas | $M = v/c < 0.3$ | Constant-$\rho$ Bernoulli / Darcy ($\Delta\rho/\rho < 5\%$) | $\Delta P \propto \rho v^2$ | Neglecting density drop across long high-$\Delta P$ gas lines |
| Choked compressible nozzle | $M = 1$, $P_{\text{back}} \le P^*$ | $\frac{P^*}{P_0} = \left(\frac{2}{\gamma + 1}\right)^{\frac{\gamma}{\gamma-1}}$; $G^* \propto P_0/\sqrt{T_0}$ | Independent of $P_{\text{back}}$ below $P^*$ | Extrapolating incompressible $G \propto \sqrt{\Delta P}$ past sonic choke |

## 4. Worked Examples

### Example A: Hagen–Poiseuille, Ergun Packed Bed, and Choked Mach Ratio

1. **Laminar conduit:** With $R = 0.005\text{ m}$ ($D = 0.010\text{ m}$), $L = 2.0\text{ m}$, $\mu = 0.004\text{ Pa}\cdot\text{s}$, $\rho = 900\text{ kg/m}^3$, and $\Delta P = 640\text{ Pa}$,
   $$v_{\text{avg}} = \frac{(0.005)^2(640)}{8(0.004)(2.0)} = 0.25\text{ m/s}, \qquad \mathrm{Re} = \frac{900(0.25)(0.010)}{0.004} = 562.5 < 2100,$$
   confirming laminar flow and yielding $Q = \pi(0.005)^4(640)/[8(0.004)(2.0)] = 19.6350\text{ cm}^3/\text{s}$.
2. **Packed bed:** With $L = 2.0\text{ m}$, $\varepsilon = 0.40$, $D_p = 0.005\text{ m}$, $v_0 = 0.20\text{ m/s}$, $\mu = 0.001\text{ Pa}\cdot\text{s}$, and $\rho = 800\text{ kg/m}^3$, the porosity factors are $(1-\varepsilon)^2/\varepsilon^3 = 5.625$ and $(1-\varepsilon)/\varepsilon^3 = 9.375$, giving viscous gradient $6750\text{ Pa/m}$ plus inertial gradient $105000\text{ Pa/m}$ and total $\Delta P = 2.0 \times 111750 = 223.5\text{ kPa}$ ($\mathrm{Re}_p = 1333$).
3. **Choked pressure ratio:** For synthetic diatomic gas $\gamma = 1.40$, $P^*/P_0 = (2/2.40)^{1.40/0.40} = (5/6)^{3.5} \approx 0.528282$.

### Example B: Dimensionless Ergun Inertial Fraction

For a synthetic packed bed with $\rho = 800\text{ kg/m}^3$, $v_0 = 0.090\text{ m/s}$, $D_p = 0.0040\text{ m}$, $\mu = 0.0020\text{ Pa}\cdot\text{s}$, and $\varepsilon = 0.40$, first compute the modified particle Reynolds number including $(1 - \varepsilon) = 0.60$:

$$\mathrm{Re}_p = \frac{800 \times 0.090 \times 0.0040}{0.0020 \times (1 - 0.40)} = \frac{0.288}{0.0012} = 240.0.$$

Substituting into the dimensionless Ergun split:

$$\phi_{\text{inert}} = \frac{1.75 \times 240.0}{150 + 1.75 \times 240.0} \times 100 = \frac{420}{570} \times 100 \approx 73.6842\%.$$

Omitting $(1 - \varepsilon)$ lowers $\mathrm{Re}_p$ falsely to $144.0$ and understates the inertial share at $62.69\%$.

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Shell-balance, Ergun, and isentropic models break down under five physical confounders:
1. **Non-Newtonian rheology and entrance lengths:** Shear-thinning fluids flatten the laminar velocity profile ($v_{\max}/v_{\text{avg}} < 2$), and developing entry regions ($L_e/D \approx 0.05\,\mathrm{Re}$) exhibit higher wall shear than fully developed Poiseuille flow.
2. **Bed wall channeling and nonspherical packing:** When column-to-particle ratio $D_{\text{bed}}/D_p < 10$, elevated near-wall porosity bypasses flow around the core, and nonspherical particles require sphericity corrections $\psi_s D_p$.
3. **Fluidization and particle attrition:** In upflow beds, once $\Delta P/L$ reaches buoyant bed weight $(1 - \varepsilon)(\rho_p - \rho)g$, the bed lifts and fluidizes, invalidating rigid-packing Ergun equations.
4. **Frictional adiabatic (Fanno) and isothermal choking:** Wall friction in real ducts lowers stagnation pressure irreversibly and shifts isothermal choking down to $M = 1/\sqrt{\gamma} < 1$.
5. **Real-gas nonideality and two-phase flashing:** High-pressure compressibility ($Z \ne 1$) or flashing liquid droplets drastically alter acoustic speed and critical mass flux relative to ideal-gas formulas.

This original package element is part of an explicitly partial university-level survey. It is unreviewed and formative-only. All fluid parameters, geometries and scenarios are synthetic and fictional; generic labels A and B do not identify real chemicals. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied.
