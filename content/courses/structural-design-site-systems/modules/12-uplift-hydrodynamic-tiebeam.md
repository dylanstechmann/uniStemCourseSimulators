# Foundation Uplift, Seismic Hydrodynamic Coupling, and Strap/Tie-Beam Transfer

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or seismic site-certification authority.

## 1. Hydrostatic Buoyancy and Mat Uplift Equilibrium

Deep basements, utility vaults, and below-grade pump rooms extending beneath seasonal floodwater or high groundwater tables experience upward Archimedes hydrostatic pressure $u_w = \gamma_w h_w$ ($\gamma_w = 9.81\text{ kN/m}^3$) across mat area $A_{\text{mat}}$, producing total uplift force $U_w = \gamma_w h_w A_{\text{mat}}$. Because transient live loads may be absent during a flood event, uplift safety factor $FS_{\text{up}}$ compares permanent structural dead weight $W_{\text{dead}}$ plus verified tension anchors $T_{\text{anchor}}$ (or extra concrete ballast slab thickness $t_{\text{bal}}$) against $U_w$:

$$FS_{\text{up}} = \frac{W_{\text{dead}} + T_{\text{anchor}}}{U_w}, \qquad t_{\text{bal}} = \frac{FS_{\text{req}}\,U_w - W_{\text{dead}}}{\gamma_c\,A_{\text{mat}}}.$$

## 2. Simplified Seismic Cyclic Stress Ratio (CSR) and Soil-Structure Interaction

Saturated loose cohesionless sands subjected to cyclic earthquake shear can build excess pore-water pressure until effective stress vanishes (liquefaction). In simplified Seed–Idriss screening at depth $z \le 9.15\text{ m}$, peak earthquake shear stress normalized by initial vertical effective stress defines the cyclic stress ratio $\text{CSR}$:

$$r_d = 1 - 0.00765\,z, \qquad \text{CSR} = 0.65\left(\frac{a_{\max}}{g}\right)\left(\frac{\sigma_{v0}}{\sigma'_{v0}}\right) r_d.$$

Depth reduction factor $r_d < 1$ reflects soil-column deformability attenuating rigid-body inertia, while shallow groundwater amplifies $\sigma_{v0} / \sigma'_{v0}$ because seismic shear scales with total overburden mass whereas frictional skeleton resistance depends on effective stress. Separately, flexible foundation compliance introduces soil–structure interaction (SSI) that generally lengthens effective structural period $\tilde{T} > T$ and adds radiation and hysteretic foundation damping.

## 3. Property-Line Strap-Footing Tie-Beam Equilibrium

When an exterior column sits directly on a property line ($x_1 = 0$), centering an isolated footing beneath it is impossible without encroaching off-site. Placing the exterior footing centroid inward at $x_{f1} > 0$ creates eccentricity; linking it with a rigid grade strap beam to an interior column at $x_2$ transfers that overturning couple so the exterior footing receives uniform soil reaction $R_1$:

$$R_1\,(x_2 - x_{f1}) = P_1\,x_2 \implies R_1 > P_1, \qquad R_2 = P_1 + P_2 - R_1.$$

## 4. First-Principles Derivation: Buoyant Uplift vs. Anchor Pullout, Morison Hydrodynamic Flood Forces, and Strap/Pile Load-Transfer Equilibrium

### 4.1 Buoyant Hydrostatic Uplift Equilibrium vs. Dead Weight and Anchor-Pile Resistance

By Archimedes' principle, integrating hydrostatic water pressure $p(z) = \gamma_w (z - z_w)$ over the wetted boundary $\partial\Omega$ of a submerged watertight basement box via the Gauss divergence theorem yields net upward buoyancy equal to the weight of displaced water:

$$\mathbf{F}_b = -\oint_{\partial\Omega} p\,\mathbf{n}\,dA = -\int_{\Omega} \nabla p\,dV = +\gamma_w \mathcal{V}_{\text{sub}}\,\hat{\mathbf{k}} = \gamma_w h_w A_{\text{mat}}\,\hat{\mathbf{k}}.$$

Notice that when concrete ballast of thickness $t_{\text{bal}}$ is placed *below* the water table (deepening excavation by $t_{\text{bal}}$), only its *submerged* unit weight $\gamma'_c = \gamma_c - \gamma_w$ adds net resisting ballast; by contrast, pouring extra slab thickness *inside* an already fixed dry basement volume adds full dry weight $\gamma_c t_{\text{bal}} A_{\text{mat}}$ without increasing displaced volume $h_w A_{\text{mat}}$.

When headroom or excavation depth precludes pure gravity ballast, drilled tension anchor piles of diameter $D$ and bonded length $L_p$ transfer uplift into deeper competent strata via interface shaft friction $\tau_s(z) = \beta_s \sigma'_v(z)$ (where $\beta_s = K_s \tan\delta_p$). Integrating around the pile circumference proves single-pile ultimate uplift shaft resistance:

$$T_{\text{ult,pile}} = \pi D \int_0^{L_p} \beta_s\,\sigma'_v(z)\,dz, \qquad FS_{\text{up}} = \frac{W_{\text{dead}} + n_p\,T_{\text{allow,pile}}}{\gamma_w h_w A_{\text{mat}}}.$$

Crucially, because submergence simultaneously lowers $\sigma'_v(z)$ via buoyancy ($\gamma'$ instead of $\gamma_{\text{sat}}$), high floodwater both *increases* upward demand $U_w$ and *reduces* friction-pile shaft capacity $T_{\text{ult,pile}}$ unless piles are socketed into rock or verified against submerged effective overburden.

### 4.2 Morison Hydrodynamic Flood Drag and Inertia Force Derivation

During riverine overbank flooding or coastal surge, flowing water exerts lateral hydrodynamic loading on exposed structural piers, columns, and pilings. Treating an immersed structural member of frontal projected area $A = b_p h_f$ and displaced volume $\mathcal{V}$ in unsteady flow velocity $v(t)$ with fluid density $\rho$, **Morison's equation** superposes quadratic viscous/form drag (momentum deficit across the separated downstream wake) and Froude–Krylov plus added-mass fluid inertia (pressure gradient accelerating surrounding water around the obstacle):

$$F_H(t) = \underbrace{\frac{1}{2}\,C_d\,\rho\,A\,v(t)\left|v(t)\right|}_{\text{form drag } F_d} + \underbrace{C_m\,\rho\,\mathcal{V}\,\frac{dv}{dt}}_{\text{inertia } F_I},$$

where $C_d$ is the shape-dependent drag coefficient (roughly $1.2$ for smooth circular cylinders, $1.8$–$2.0$ for sharp-edged rectangular piers) and $C_m = 1 + C_a$ combines the ambient pressure-gradient Froude–Krylov term ($1$) with added-mass coefficient $C_a$ ($C_m \approx 2.0$ for circular cylinders).

For steady riverine flood flow ($\frac{dv}{dt} = 0$), inertia vanishes and lateral hydrodynamic load reduces to steady drag:

$$F_d = \frac{1}{2}\,C_d\,\rho\,A\,v^2.$$

Because flood velocity enters quadratically ($F_d \propto v^2$) and projected area grows linearly with flood depth ($A = b_p h_f$), doubling flood velocity quadruples horizontal drag and its overturning moment $M_{\text{hydro}} = F_d (h_f / 2)$ (or higher for logarithmic depth-varying velocity profiles where $v(z)$ peaks near the free surface), directly coupling lateral hydrodynamic overturning into foundation toe compression and windward anchor uplift.

### 4.3 Strap-Footing Tie-Beam Moment Equilibrium and Anchor-Group Tension Transfer

Idealize a rigid strap (tie) beam connecting exterior column $P_1$ (at property line $x = 0$) and interior column $P_2$ (at $x = x_2$) onto an exterior footing of centroid $x_{f1} = e_1$ (reaction $R_1$) and an interior footing centered directly under $P_2$ at $x = x_2$ (reaction $R_2$). Neglecting strap self-weight and soil pressure under the narrow raised tie-beam, enforcing rotational equilibrium about the interior column ($x = x_2$) and vertical equilibrium solves both footing reactions uniquely:

$$\sum M_{x_2} = 0 \implies R_1\left(x_2 - x_{f1}\right) - P_1 x_2 = 0 \implies R_1 = P_1\left(\frac{x_2}{x_2 - x_{f1}}\right),$$
$$R_2 = P_2 - P_1\left(\frac{x_{f1}}{x_2 - x_{f1}}\right).$$

Notice that the strap transfers an upward counter-weight pull $\Delta P = R_1 - P_1 = P_1 \frac{x_{f1}}{x_2 - x_{f1}}$ off the interior column $P_2$. Tracing shear $V(x)$ and bending moment $M(x)$ along the strap from $x = 0$ reveals constant negative (hogging) shear $V = -P_1$ between $x = 0$ and the start of the exterior footing, flipping to positive shear $V = +\Delta P$ across the clear span between footings, with peak hogging bending moment occurring where shear crosses zero inside the exterior footing:

$$M_{\text{hog,max}} = -P_1\left(x_{f1} - \frac{b_1}{2}\right) - \text{soil-block term} \approx -\Delta P\,(x_2 - x_{f1}) = -P_1\,x_{f1}\text{ (at point-reaction idealization)}.$$

Thus the strap beam requires heavy **top longitudinal tension steel** across the span, and under minimum interior column load ($0.9 D_2$), the designer must verify $R_2 > 0$ so the strap never uplifts the interior footing. Similarly, when lateral hydrodynamic or seismic overturning $M_{OT}$ acts on an anchor-pile group with pile coordinates $x_j$, elastic rigid-cap equilibrium $T_j = -\frac{W_{\text{dead}} - U_w}{n_p} + \frac{M_{OT} x_j}{\sum x_k^2}$ determines peak windward anchor tension demand.

## 5. Worked Example: Mat Uplift, Hydrodynamic Drag, CSR Screening, and Strap Footing

1. **Mat uplift:** A $216.0\text{ m}^2$ basement mat submerged $h_w = 3.20\text{ m}$ sustains $U_w = 9.81(3.20)(216.0) = 6780.7\text{ kN}$. With $W_{\text{dead}} = 6100\text{ kN}$ and $12$ tension anchors at $280\text{ kN}$ ($3360\text{ kN}$), $FS_{\text{up}} = 9460 / 6780.7 = 1.395$. Without anchors, achieving $FS_{\text{up}} = 1.25$ via $\gamma_c = 23.5\text{ kN/m}^3$ internal concrete ballast requires $t_{\text{bal}} = (1.25 \times 6780.7 - 6100)/(23.5 \times 216.0) = 0.468\text{ m}$.
2. **Hydrodynamic flood drag:** A rectangular concrete floodway pier of width $b_p = 1.40\text{ m}$ exposed to steady flood flow of depth $h_f = 3.50\text{ m}$ ($A = 4.90\text{ m}^2$), velocity $v = 3.20\text{ m/s}$, drag coefficient $C_d = 1.80$, and water density $\rho = 1000\text{ kg/m}^3$ resists lateral drag $F_d = \frac{1}{2}(1.80)(1000)(4.90)(3.20^2) = 45{,}158\text{ N} = 45.16\text{ kN}$, applying a base overturning moment of roughly $45.16(1.75) = 79.0\text{ kN}\cdot\text{m}$.
3. **CSR and strap footing:** At $z = 6.00\text{ m}$ ($a_{\max}/g = 0.24$, $\sigma_{v0} = 114.0\text{ kPa}$, $\sigma'_{v0} = 74.8\text{ kPa}$), $r_d = 0.9541$ and $\text{CSR} = 0.65(0.24)(114.0/74.8)(0.9541) = 0.2269$. For an exterior column $P_1 = 620.0\text{ kN}$ at $x = 0$, $x_{f1} = 0.60\text{ m}$, and $x_2 = 6.00\text{ m}$, $R_1 = 620.0(6.00)/5.40 = 688.89\text{ kN}$ (relieving $68.89\text{ kN}$ from the interior footing).

## 6. Quantitative Scaling & Regime Comparison Table

| Uplift / Hydrodynamic Regime | Controlling Parameter | Governing Scaling Law | Structural / Geotechnical Implication |
| --- | --- | --- | --- |
| Hydrostatic mat buoyancy | Submergence head $h_w$, mat area | $U_w = \gamma_w h_w A_{\text{mat}}$ | Internal ballast yields $\gamma_c$; below-water ballast yields only $\gamma'_c = \gamma_c - \gamma_w$ |
| Bonded tension anchor piles | Shaft factor $\beta_s$, submerged $\sigma'_v$ | $T_{\text{ult}} = \pi D \int \beta_s \sigma'_v\,dz$ | High floodwater simultaneously increases $U_w$ and lowers effective shaft friction |
| Steady hydrodynamic drag | Velocity $v$, shape $C_d$ | $F_d = \frac{1}{2} C_d \rho b_p h_f v^2$ | Rounded piers ($C_d \approx 1.2$) cut drag by $\sim 33\%$ vs. square faces ($1.8$) |
| Unsteady wave / surge impact | Acceleration $dv/dt$, volume $\mathcal{V}$ | $F_I = C_m \rho \mathcal{V} (dv/dt)$ | Breaking waves and debris dams multiply peak lateral loads beyond steady drag |
| Seismic liquefaction CSR | Groundwater depth ($\sigma_{v0}/\sigma'_{v0}$) | $\text{CSR} = 0.65(a_{\max}/g)(\sigma_{v0}/\sigma'_{v0}) r_d$ | Raising water table doubles $\sigma_{v0}/\sigma'_{v0}$ and sharply lowers liquefaction margin |
| Property-line strap footing | Lever ratio $x_{f1}/(x_2 - x_{f1})$ | $R_1 = P_1 x_2 / (x_2 - x_{f1})$ | Requires top flexural steel for hogging moment and $0.9 D_2$ uplift check on interior footing |

## 7. Model Breakdown & Field Confounders

Idealized buoyancy, Morison flood drag, Seed–Idriss CSR, and rigid strap-beam models break down under four field confounders:
1. **Debris accumulation, local bridge-pier scour, and breaking-wave slam:** Floating timber or vehicles lodged against piers multiply effective frontal area $A$ several-fold while horseshoe-vortex scour removes soil embedment around shallow footings and tension piles precisely during peak flood velocity.
2. **Uplift anchor group block failure and groundwater relief-valve failure:** Closely spaced tension anchors ($s_p < 3 D$) fail as a single monolithic soil block rather than summing individual shaft capacities, whereas mechanical pressure-relief floor drains can clog or backflow if floodwater carries suspended silt.
3. **Soil–structure kinematic interaction, strap-soil contact, and liquefaction lateral spreading:** Rigid strap beams poured directly on uncompacted grade without void forms can mobilize unintended soil bearing along the strap belly (altering shear and bending signs), while liquefied sloping ground induces large lateral kinematic pile thrusts absent from simplified scalar CSR screening.
4. **Non-operational scope boundaries:** All mat foundations, flood velocities, anchor capacities, and strap beams above are synthetic instructional models; PE structural/geotechnical stamping, municipal building permits, OSHA excavation sign-offs, and FEMA floodplain determinations are strictly excluded.
