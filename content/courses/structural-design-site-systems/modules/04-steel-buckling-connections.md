# Steel Tension, Compression Buckling, and Bolted/Welded Connections

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or weld fabrication sign-off.

## 1. Tension Members: Yielding vs. Shear-Lag Fracture

Axial steel tension members must satisfy both ductile gross-section yielding along the member length ($\phi_t = 0.90$) and brittle net-section fracture across bolt holes at end connections ($\phi_t = 0.75$):

$$\phi_t P_{n,\text{yield}} = 0.90\,F_y\,A_g, \qquad \phi_t P_{n,\text{rupture}} = 0.75\,F_u\,U\,A_n,$$

where $A_g$ is gross cross-sectional area, $A_n$ is net area deducting punched/drilled bolt holes (plus staggered-line corrections), and shear-lag factor $U = 1 - \bar{x}/l \le 1.0$ captures non-uniform stress flow when load enters only part of the cross section (such as a single angle leg bolted to a gusset plate over connection length $l$ with eccentricity $\bar{x}$). Block shear rupture combining tension fracture and shear yielding along bolt-line perimeters provides an additional end limit state.

## 2. AISC Euler–Johnson Flexural Column Buckling

Real hot-rolled steel columns contain thermal residual stresses (compressive stresses up to $\sim 0.3 F_y$ at flange tips from uneven mill cooling) plus small initial out-of-straightness ($\delta_0 \approx L/1000$). Consequently, intermediate-slenderness columns yield prematurely in compressed flange tips before reaching ideal elastic Euler buckling stress $F_e = \frac{\pi^2 E}{(KL/r)^2}$. Evaluating governing effective slenderness ratio $KL/r = \max(K_x L_x/r_x,\, K_y L_y/r_y)$, the inelastic-to-elastic boundary sits at $KL/r = 4.71\sqrt{E/F_y}$ (equivalent to $F_y / F_e = 2.25$):

$$F_{cr} = \begin{cases} \left(0.658^{F_y / F_e}\right) F_y, & \dfrac{KL}{r} \le 4.71\sqrt{\dfrac{E}{F_y}}\quad (\text{inelastic}), \\[8pt] 0.877\,F_e, & \dfrac{KL}{r} > 4.71\sqrt{\dfrac{E}{F_y}}\quad (\text{elastic}), \end{cases} \qquad \phi_c P_n = 0.90\,F_{cr}\,A_g.$$

In the elastic regime, raising steel yield grade $F_y$ provides zero increase in column capacity $0.877 F_e A_g$ because elastic stability depends solely on Young's modulus $E$ and slenderness geometry $KL/r$.

## 3. Bolted Shear-Bearing vs. Slip-Critical Joints and Fillet Welds

For high-strength bolted joints ($\phi = 0.75$), bearing-type connections compare bolt shear across $m$ shear planes ($R_n = m\,F_{nv}\,A_b$) against plate bolt-hole bearing and tear-out ($R_n = \min(1.2 L_c t F_u,\, 2.4 d t F_u)$). Where cyclic load reversal, fatigue, or oversized holes demand zero service-load joint slip, slip-critical connections rely on pretensioned clamping friction rather than bolt-shank bearing.

Fillet welds of equal leg size $w$ fail in shear across the minimum $45^\circ$ effective throat thickness $t_e = (\sqrt{2}/2)w \approx 0.707\,w$. For electrode tensile strength $F_{\text{EXX}}$, design shear capacity over total effective weld length $L_w$ ($\phi_w = 0.75$) is:

$$\phi_w R_n = 0.75\,(0.60\,F_{\text{EXX}})\,(0.707\,w\,L_w).$$

## 4. First-Principles Derivation: Elastic-to-Inelastic Buckling, LTB $C_b$ Factor, and Eccentric Connector Groups

### 4.1 Euler Eigenvalue Buckling, Tangent-Modulus Inelasticity, and AISC Continuity

Consider an initially straight, pinned-pinned elastic column of length $L$, flexural rigidity $EI$, and concentric compressive load $P$. Deflecting laterally by small transverse displacement $w(x)$ creates internal bending moment $M(x) = -EI w''(x) = P w(x)$, yielding the linear Sturm–Liouville eigenvalue problem:

$$w''(x) + \lambda^2 w(x) = 0, \qquad \lambda^2 = \frac{P}{EI}, \qquad w(0) = w(L) = 0.$$

The general solution $w(x) = C_1 \sin(\lambda x) + C_2 \cos(\lambda x)$ satisfies $w(0) = 0 \implies C_2 = 0$ and admits a nontrivial buckled mode $C_1 \ne 0$ only when $\sin(\lambda L) = 0$, giving fundamental eigenvalue $\lambda_1 = \pi/L$. Replacing physical length $L$ by effective inflection-point length $KL$ and cross-sectional inertia $I = A_g r^2$ proves the elastic Euler buckling stress:

$$P_e = \frac{\pi^2 EI}{(KL)^2} \implies F_e = \frac{P_e}{A_g} = \frac{\pi^2 E}{(KL/r)^2}.$$

When compressive stress plus flange-tip residual stress exceeds $F_y$, yielded cross-section fibers drop to zero incremental tangent stiffness ($E_t = 0$), reducing effective elastic core inertia $I_e < I$ (Engesser–Shanley tangent-modulus theory) so $F_{\text{cr,inelastic}} = \frac{\pi^2 E I_e / I}{(KL/r)^2} < F_e$. AISC encodes both residual-stress yielding and initial out-of-straightness ($0.877$ knockdown on ideal Euler capacity) via the exponential branch $F_{\text{cr}} = 0.658^{F_y/F_e} F_y$. Evaluating both branches and their derivatives with respect to $\eta = F_y/F_e$ at the transition point $\eta_0 = 2.25$ confirms smooth $C^1$ continuity:

$$0.658^{2.25} F_y = 0.3899\,F_y, \qquad 0.877\left(\frac{F_y}{2.25}\right) = 0.3898\,F_y,$$

and setting $\frac{F_y}{F_e} = \frac{F_y (KL/r)^2}{\pi^2 E} = 2.25$ directly yields the slenderness boundary:

$$\left(\frac{KL}{r}\right)_{\text{lim}} = \sqrt{2.25\,\pi^2\,\frac{E}{F_y}} = 1.5\pi\sqrt{\frac{E}{F_y}} \approx 4.712\sqrt{\frac{E}{F_y}}.$$

### 4.2 Lateral-Torsional Buckling (LTB) and Moment-Gradient Factor $C_b$

An unbraced doubly symmetric I-beam bent about its strong axis ($x$) by uniform end moments $M_0$ can buckle simultaneously sideways (weak-axis bending $u$) and twist (angle $\phi$) between lateral braces spaced $L_b$ apart. Small-deflection equilibrium couples weak-axis flexure ($EI_y u'' + M_0 \phi = 0$) with Vlasov restrained torsion ($E C_w \phi''' - G J \phi' - M_0 u' = 0$), where $J$ is St. Venant torsional constant and $C_w$ is warping constant. Differentiating the torsion equation and substituting $u'' = -M_0 \phi / (EI_y)$ produces a fourth-order ODE with simply supported mode $\phi(z) = \phi_0 \sin(\pi z/L_b)$:

$$E C_w\left(\frac{\pi}{L_b}\right)^4 + G J\left(\frac{\pi}{L_b}\right)^2 - \frac{M_0^2}{E I_y} = 0 \implies M_{\text{cr},0} = \frac{\pi}{L_b}\sqrt{E I_y G J + \left(\frac{\pi E}{L_b}\right)^2 I_y C_w}.$$

Under uniform bending ($M(z) = M_0$), the entire compression flange carries maximum compressive stress over full length $L_b$ ($C_b = 1.0$). When shear causes the bending moment to vary linearly or parabolically along $L_b$, less of the compression flange is highly stressed, raising critical elastic buckling moment by the quarter-point Kirby–Nethercot moment-gradient factor $C_b \ge 1.0$:

$$M_{\text{cr}} = C_b\,M_{\text{cr},0}, \qquad C_b = \frac{12.5\,M_{\max}}{2.5\,M_{\max} + 3 M_A + 4 M_B + 3 M_C},$$

where $M_{\max}$ is peak absolute moment in the unbraced segment and $M_A, M_B, M_C$ are absolute moments at quarter-, mid-, and three-quarter points. For reverse-curvature double bending ($M_A = M_C = 0.5 M_{\max}, M_B = 0$), $C_b$ reaches $2.27$, more than doubling elastic LTB resistance relative to uniform single curvature.

### 4.3 Eccentric Bolt and Weld Group Elastic Vector-Sum vs. Instantaneous-Center Proof

Consider a rigid gusset plate fastened by $N$ identical bolts at coordinates $(x_i, y_i)$ relative to the bolt-group centroid ($\sum x_i = \sum y_i = 0$) carrying an in-plane factored vertical load $P_u$ at horizontal eccentricity $e$ (generating in-plane torque $M = P_u e$). Assuming linear-elastic bolt deformation proportional to rigid-plate rotation $\delta\theta$ around the centroid, each bolt's torsional shear force $R_{ti} = k r_i \delta\theta$ acts perpendicular to radius vector $\mathbf{r}_i = (x_i, y_i)$. Enforcing rotational equilibrium $\sum r_i R_{ti} = M$ solves $k\,\delta\theta = M / I_p$, where $I_p = \sum_{i=1}^{N} (x_i^2 + y_i^2)$ is the group polar moment of inertia. Decomposing $R_{ti}$ into Cartesian components and superposing direct uniform shear $R_{dy} = P_u/N$ yields the total elastic force on bolt $i$:

$$R_{xi} = \frac{M y_i}{I_p}, \qquad R_{yi} = \frac{P_u}{N} + \frac{M x_i}{I_p}, \qquad R_i = \sqrt{R_{xi}^2 + R_{yi}^2}.$$

The same polar-inertia proof applies verbatim to continuous fillet-weld lines by replacing discrete sums with line integrals $I_p = \int (x^2 + y^2)\,ds$ to compute peak unit shear stress per unit throat length. In inelastic design, ultimate capacity can instead be evaluated by the Instantaneous Center of Rotation (IC) method, locating pivot $(x_{\text{IC}}, y_{\text{IC}})$ iteratively via $\sum F_x = 0$, $\sum F_y = 0$, and $\sum M_{\text{IC}} = 0$ with nonlinear bolt load–deformation curves; elastic vector superposition always provides a conservative lower bound to inelastic IC capacity because outer bolts shed surplus load to inner bolts before rupture.

## 5. Worked Example: Column Buckling Regimes, Fillet Welds, and Eccentric Bolt Group

Consider steel with $F_y = 345\text{ MPa}$, $E = 200{,}000\text{ MPa}$ (transition $4.71\sqrt{200{,}000/345} = 113.4$), and section area $A_g = 9200\text{ mm}^2$:
1. **Inelastic column ($KL/r = 72.0 \le 113.4$):** $F_e = \pi^2(200{,}000)/72.0^2 = 380.77\text{ MPa}$, $F_{cr} = (0.658^{345/380.77})(345) = 236.22\text{ MPa}$, giving $\phi_c P_n = 0.90(236.22)(9200)\times 10^{-3} = 1955.9\text{ kN}$.
2. **Elastic column ($KL/r = 135.0 > 113.4$):** $F_e = \pi^2(200{,}000)/135.0^2 = 108.31\text{ MPa}$, $F_{cr} = 0.877(108.31) = 94.99\text{ MPa}$, giving $\phi_c P_n = 786.5\text{ kN}$.
3. **Fillet weld length:** Transferring $P_u = 540.0\text{ kN}$ via $w = 8.00\text{ mm}$ E70 welds ($F_{\text{EXX}} = 480\text{ MPa}$) yields unit resistance $0.75(288)(5.656) = 1221.7\text{ N/mm}$ and required length $L_w = 540{,}000 / 1221.7 = 442.0\text{ mm}$.
4. **Eccentric 4-bolt group:** Four bolts at $(x_i, y_i) = (\pm 60\text{ mm}, \pm 80\text{ mm})$ have $I_p = 4(60^2 + 80^2) = 40{,}000\text{ mm}^2$. Under downward $P_u = 120.0\text{ kN}$ at $e = 250.0\text{ mm}$ ($M = 30{,}000\text{ kN}\cdot\text{mm}$), direct shear is $R_{dy} = 30.0\text{ kN}$, torsional components on right-hand bolts ($x = +60\text{ mm}, y = \pm 80\text{ mm}$) are $R_{ty} = 45.0\text{ kN}$ and $R_{tx} = 60.0\text{ kN}$, giving peak bolt force $R_{\max} = \sqrt{75.0^2 + 60.0^2} = 96.05\text{ kN}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Steel Limit-State Regime | Controlling Parameter | Governing Scaling Law | Design Optimization Lever |
| --- | --- | --- | --- |
| Tension gross yield vs. fracture | $0.90 F_y A_g$ vs. $0.75 F_u U A_n$ | Shear lag $U = 1 - \bar{x}/l$ | Increase connection length $l$ or connect both angle legs to raise $U$ |
| Inelastic column buckling | $KL/r \le 4.71\sqrt{E/F_y}$ | $F_{cr} = (0.658^{F_y/F_e}) F_y$ | Higher $F_y$, wider $r_y$, or mid-height weak-axis bracing all raise capacity |
| Elastic column buckling | $KL/r > 4.71\sqrt{E/F_y}$ | $F_{cr} = 0.877 \pi^2 E / (KL/r)^2$ | Independent of $F_y$; only bracing ($KL$) or larger $r$ increases capacity |
| Short/plastic vs. elastic LTB | $L_b \le L_p$ vs. $L_b > L_r$ | $M_{\text{cr}} \propto C_b / L_b$ (torsion) to $C_b / L_b^2$ (warping) | Intermediate compression-flange bracing dramatically lifts $M_{\text{cr}}$ |
| Concentric vs. eccentric connector group | $e / r_{\max}$ ratio | $R_i = \sqrt{(M y_i/I_p)^2 + (P/N + M x_i/I_p)^2}$ | Spreading outer bolts increases $I_p$ quadratically ($r^2$), slashing peak bolt shear |
| Fillet weld orientation | Parallel ($0^\circ$) vs. transverse ($90^\circ$) | Base $0.60 F_{\text{EXX}} (0.707 w L_w)$ | Transverse fillet welds gain strength ($1.5\times$) at the cost of reduced ductility |

## 7. Model Breakdown & Field Confounders

Idealized steel column buckling, elastic LTB, and rigid-plate connector models break down under four field confounders:
1. **Local flange/web buckling and flexural-torsional warping:** Thin-walled slender sections (high $b_f/2t_f$ or $h/t_w$) buckle locally before reaching $F_{cr}$, while singly symmetric channels, angles, and tees twist during axial compression (flexural-torsional buckling) at loads below pure Euler $P_e$.
2. **Beam-column $P$-$M$ interaction and frame-sideway effective length $K$:** Real columns carry simultaneous axial load and bending moment while framing into finite-stiffness girders; assuming $K = 1.0$ in an unbraced sway frame severely overestimates buckling strength where true $K > 1.0$.
3. **Prying action and non-rigid gusset flexibility:** Flexible T-stub flanges or thin end plates deform under eccentric tension, generating additional prying forces in bolts beyond pure statics, while long bolted splices ($l > 1\text{ m}$) exhibit progressive end-bolt unbuttoning before interior bolts mobilize full shear.
4. **Non-operational scope boundaries:** All steel sections, buckling thresholds, and bolt/weld layouts above are synthetic instructional models; PE structural stamping, certified welding procedure qualification, bolt-tension inspection, and municipal permits are strictly excluded.
