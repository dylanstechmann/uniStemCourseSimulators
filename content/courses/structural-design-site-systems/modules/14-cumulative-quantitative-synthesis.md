# Cumulative Quantitative Synthesis: Multi-System Structural-Geotechnical-Hydrologic Limits

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or regulatory code compliance authority.

## 1. End-to-End Conservation and Demand-Capacity Chaining

Upper-division civil engineering requires tracing physical demands seamlessly across structural, geotechnical, and hydrologic boundaries while enforcing strict SI unit discipline:
1. **Superstructure:** Tributary dead and live pressures assemble into factored line loads $w_u = 1.2 w_D + 1.6 w_L$, bending moments $M_u = w_u L^2 / 8$, and LRFD capacity checks $\text{DCR}_{\text{RC}} = M_u / (\phi M_n)$ (keeping $\text{MPa}\cdot\text{mm}^2\cdot\text{mm} = \text{N}\cdot\text{mm} = 10^{-6}\text{ kN}\cdot\text{m}$). Compression columns transition from inelastic to elastic AISC buckling at $KL/r = 4.71\sqrt{E/F_y} = 113.4$ for $F_y = 345\text{ MPa}$.
2. **Substructure:** Column reactions transfer through shallow spread footings checked against Terzaghi bearing safety $FS_b = q_u / q_{\text{app}}$ and 1D consolidation settlement $\Delta H$, while site-grade retaining walls verify overturning $FS_{OT}$ and sliding $FS_{SL} = W\tan\delta_b / P_a$.
3. **Site hydrology:** Grading cover sets $\text{CN}$ and $C_{\text{comp}}$, driving SCS runoff depth $Q_d$ and detention outflow attenuation.

## 2. Asymptotic Physical Limits and Uncertainty Hierarchy

Every algebraic engineering model must satisfy limiting physical asymptotes:
- **Consolidation ($T_v \to \infty$):** Degree of consolidation $U_z \to 100\%$ and excess pore pressure $u_e \to 0$.
- **Footing eccentricity ($e \to B/2$):** Effective soil contact width $3(B/2 - e) \to 0$ and toe edge stress diverges.
- **Piping ($i_e \to i_c = (G_s - 1)/(1 + e)$):** Effective intergranular stress vanishes and boiling initiates.
- **Curve Number ($\text{CN} \to 100$):** Potential retention $S \to 0$, $I_a \to 0$, and $Q_d \to P$.
- **Slenderness ($KL/r \to \infty$):** Elastic Euler critical stress $F_e \propto (KL/r)^{-2} \to 0$.

When propagating parametric uncertainty across chained models, manufactured structural steel and batch-mixed concrete typically exhibit tight property scatter ($\text{COV} \approx 5\text{–}10\%$), whereas natural soil cohesion $c'$, friction $\phi'$, compressibility $C_c$, and hydraulic conductivity $k$ vary substantially across heterogeneous strata and sampling disturbance, dominating overall system variance.

## 3. Worked Example: Integrated Beam, Retaining Wall, and Synthesis Checks

1. **RC girder chain:** A $7.00\text{ m}$ simply supported beam ($w_D = 16.0\text{ kN/m}$, $w_L = 12.0\text{ kN/m}$) develops $w_u = 1.2(16) + 1.6(12) = 38.4\text{ kN/m}$ and $M_u = 38.4(49)/8 = 235.2\text{ kN}\cdot\text{m}$. With $A_s = 1500\text{ mm}^2$, $f_y = 420\text{ MPa}$, $f'_c = 30\text{ MPa}$, $b = 300\text{ mm}$, $d = 500\text{ mm}$, $a = 82.35\text{ mm}$, $\phi M_n = 260.06\text{ kN}\cdot\text{m}$, and $\text{DCR} = 235.2 / 260.06 = 0.9044$.
2. **Retaining wall and hydrology:** A $4.00\text{ m}$ drained wall ($\gamma = 19.0\text{ kN/m}^3$, $K_a = 0.307$, $W = 170.0\text{ kN/m}$, $\tan\delta_b = 0.50$) sustains $P_a = 46.66\text{ kN/m}$ and $FS_{SL} = 85.0 / 46.66 = 1.822$. Meanwhile, $\text{CN} = 75.0$ ($S = 84.67\text{ mm}$, $I_a = 16.93\text{ mm}$) under $P = 100.0\text{ mm}$ yields $Q_d = 41.14\text{ mm}$.

## 4. Model Assumptions and Scope Boundaries

Chaining linear or scalar approximations omits nonlinear soil–structure feedback and regional code calibration factors. All calculations remain synthetic educational exercises with zero PE stamping or permit authority.
