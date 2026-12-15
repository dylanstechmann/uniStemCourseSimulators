# Foundation Uplift, Seismic Hydrodynamic Coupling, and Strap/Tie-Beam Transfer

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or seismic site-certification authority.

## 1. Hydrostatic Buoyancy and Mat Uplift Equilibrium

Deep basements, utility vaults, and below-grade pump rooms extending beneath seasonal floodwater or high groundwater tables experience upward Archimedes hydrostatic pressure $u_w = \gamma_w h_w$ ($\gamma_w = 9.81\text{ kN/m}^3$) across mat area $A_{\text{mat}}$, producing total uplift force $U_w = \gamma_w h_w A_{\text{mat}}$. Because transient live loads may be absent during a flood event, uplift safety factor $FS_{\text{up}}$ compares permanent structural dead weight $W_{\text{dead}}$ plus verified tension anchors $T_{\text{anchor}}$ (or extra concrete ballast slab thickness $t_{\text{bal}}$) against $U_w$:

$$FS_{\text{up}} = \frac{W_{\text{dead}} + T_{\text{anchor}}}{U_w}, \qquad t_{\text{bal}} = \frac{FS_{\text{req}}\,U_w - W_{\text{dead}}}{\gamma_c\,A_{\text{mat}}}.$$

## 2. Simplified Seismic Cyclic Stress Ratio (CSR) and Soil-Structure Interaction

Saturated loose cohesionless sands subjected to cyclic earthquake shear can build excess pore-water pressure until effective stress vanishes (liquefaction). In simplified Seed–Idriss screening at depth $z \le 9.15\text{ m}$, peak earthquake shear stress normalized by initial vertical effective stress defines the cyclic stress ratio $\text{CSR}$:

$$r_d = 1 - 0.00765\,z, \qquad \text{CSR} = 0.65\left(\frac{a_{\max}}{g}\right)\left(\frac{\sigma_{v0}}{\sigma'_{v0}}\right) r_d.$$

Depth reduction factor $r_d < 1$ reflects soil-column deformability attenuating rigid-body inertia, while shallow groundwater amplifies $\sigma_{v0} / \sigma'_{v0}$ because seismic shear scales with total overburden mass whereas frictional skeleton resistance depends on effective stress. Separately, flexible foundation compliance introduces soil–structure interaction (SSI) that generally lengthens effective structural period $\tilde{T} > T$ and adds foundation damping.

## 3. Property-Line Strap-Footing Tie-Beam Equilibrium

When an exterior column sits directly on a property line ($x_1 = 0$), centering an isolated footing beneath it is impossible without encroaching off-site. Placing the exterior footing centroid inward at $x_{f1} > 0$ creates eccentricity; linking it with a rigid grade strap beam to an interior column at $x_2$ transfers that overturning couple so the exterior footing receives uniform soil reaction $R_1$:

$$R_1\,(x_2 - x_{f1}) = P_1\,x_2 \implies R_1 > P_1, \qquad R_2 = P_1 + P_2 - R_1.$$

## 4. Worked Example: Mat Uplift, CSR Screening, and Strap Footing

1. **Mat uplift:** A $216.0\text{ m}^2$ basement mat submerged $h_w = 3.20\text{ m}$ sustains $U_w = 9.81(3.20)(216.0) = 6780.7\text{ kN}$. With $W_{\text{dead}} = 6100\text{ kN}$ and 12 tension anchors at $280\text{ kN}$ ($3360\text{ kN}$), $FS_{\text{up}} = 9460 / 6780.7 = 1.395$. Without anchors, achieving $FS_{\text{up}} = 1.25$ via $\gamma_c = 23.5\text{ kN/m}^3$ concrete ballast requires $t_{\text{bal}} = (1.25 \times 6780.7 - 6100)/(23.5 \times 216.0) = 0.468\text{ m}$.
2. **CSR and strap:** At $z = 6.00\text{ m}$ ($a_{\max}/g = 0.24$, $\sigma_{v0} = 114.0\text{ kPa}$, $\sigma'_{v0} = 74.8\text{ kPa}$), $r_d = 0.9541$ and $\text{CSR} = 0.65(0.24)(114.0/74.8)(0.9541) = 0.2269$. For an exterior column $P_1 = 620.0\text{ kN}$ at $x = 0$, $x_{f1} = 0.60\text{ m}$, and $x_2 = 6.00\text{ m}$, $R_1 = 620.0(6.00)/5.40 = 688.89\text{ kN}$.

## 5. Model Assumptions and Scope Boundaries

Uplift screening neglects perimeter wall-soil side friction unless anchored positively. Simplified $\text{CSR}$ screens cyclic demand conceptually without replacing cyclic triaxial testing, SPT/CPT clean-sand corrections, or licensed seismic design sign-off.
