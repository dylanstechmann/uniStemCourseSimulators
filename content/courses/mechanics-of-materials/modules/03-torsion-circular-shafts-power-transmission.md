# Torsion of Circular Shafts, Indeterminate Torque Sharing, Thin-Walled Tubes, and Power Transmission

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Circular Shaft Kinematics, Polar Moment of Inertia, and Torsional Shear

Under pure twisting moment $T$, an axisymmetric circular shaft experiences zero cross-sectional warping: planar sections remain flat and rotate rigidly by twist angle $\phi(x)$ while radial lines remain straight. A longitudinal generator at radius $\rho$ tilts by shear strain $\gamma(\rho) = \rho\,d\phi/dx$. Within linear elasticity ($\tau = G\gamma$), shear stress varies linearly with radius, and moment equilibrium $T = \int_A \rho\,\tau(\rho)\,dA$ yields the circular torsion formulas:

$$\tau(\rho) = \frac{T\,\rho}{J}, \qquad \frac{d\phi}{dx} = \frac{T(x)}{G\,J(x)}, \qquad J = \frac{\pi}{2}\left(r_o^4 - r_i^4\right) = \frac{\pi}{32}\left(D_o^4 - D_i^4\right).$$

Here $J$ is the polar second moment of area ($r_i = 0$ for a solid bar). Because shear stress vanishes at the centerline and peaks at $\rho = r_o$, hollow circular shafts place material at large radius where it resists torque most effectively, dramatically improving torsional stiffness and strength per unit mass.

## 2. Statically Indeterminate Shafts and Power-Transmission Sizing

When a stepped shaft is clamped at both ends under an interior torque $T_0$, or when a solid core and concentric outer sleeve share a rigid coupling flange, static equilibrium $\sum T_x = 0$ must be paired with twist compatibility: $\phi_{\text{total}} = \sum \frac{T_i L_i}{G_i J_i} = 0$ for a fixed-fixed series shaft, or $\phi_{\text{core}} = \phi_{\text{sleeve}}$ for parallel coaxial shafts. Each shaft segment acts as a torsional spring of stiffness $k_{T,i} = G_i J_i / L_i$, so parallel members divide torque proportionally to $k_{T,i}$ whereas fixed-fixed series segments divide torque inversely to torsional flexibility $L_i / (G_i J_i)$.

For a rotating drive shaft transmitting steady mechanical power $\mathcal{P}$ ($\text{W} = \text{N}\cdot\text{m/s}$) at angular velocity $\omega = 2\pi N_{\text{rpm}} / 60$ ($\text{rad/s}$), steady torque is:

$$T = \frac{\mathcal{P}}{\omega} = \frac{\mathcal{P}}{2\pi f}.$$

At fixed power, doubling shaft speed halves both torque $T$ and peak shear stress $\tau_{\max}$.

## 3. Bredt–Batho Torsion of Thin-Walled Closed Tubes vs. Open Sections

Solid non-circular shafts warp axially out of plane under twist, violating $\tau = T\rho/J$. However, for a single-cell thin-walled closed tube whose wall thickness satisfies $t(s) \ll \sqrt{A_m}$ around enclosed median-line area $A_m$, membrane shear flow $q = \tau(s)\,t(s)$ stays uniform along the perimeter and satisfies the Bredt–Batho relations:

$$q = \frac{T}{2 A_m}, \qquad \tau(s) = \frac{T}{2\,t(s)\,A_m}, \qquad \phi = \frac{T\,L}{4\,G\,A_m^2}\oint \frac{ds}{t(s)}.$$

Slitting the closed wall longitudinally interrupts the continuous perimeter shear loop, converting the tube into an open thin-walled section whose torsional rigidity collapses by a factor proportional to $(t/R)^2$, governed by $J_{\text{open}} \approx \frac{1}{3}\sum b_i t_i^3$ and $\tau_{\max} \approx T t_{\max} / J_{\text{open}}$.

## 4. First-Principles Derivation

### A. Axisymmetric Kinematic Compatibility and Hollow-vs-Solid Efficiency Proof

Consider a circular cylinder of length $L$ under pure end couples $T$. Because the geometry and loading are invariant under arbitrary rotation about the $x$-axis and under end-to-end reversal, any axial out-of-plane warping $u_x(\rho)$ would have to reverse sign when the shaft is flipped end-for-end while preserving the identical positive torque; hence $u_x(\rho) \equiv 0$, proving cross sections remain strictly planar. Likewise, circumferential symmetry forces any curved spoke to invert its curvature upon reversal, proving radial lines remain straight.

Focus on an infinitesimal cylindrical shell of radius $\rho$ and length $dx$. If the right face rotates by $d\phi$ relative to the left face, a longitudinal surface line element $AB$ of length $dx$ shifts circumferentially by $\rho\,d\phi$, tilting through engineering shear strain:

$$\gamma(\rho) = \lim_{dx \to 0} \frac{\rho\,d\phi}{dx} = \rho\,\frac{d\phi}{dx}.$$

Notice this kinematic relation holds even into the plastic regime because it relies solely on axisymmetry. Within linear elasticity ($\tau = G\gamma$), $\tau(\rho) = G\,\rho\,(d\phi/dx)$. Integrating the torque contributed by concentric annular rings $dA = 2\pi\rho\,d\rho$ gives:

$$T = \int_A \rho\,\tau(\rho)\,dA = G\,\frac{d\phi}{dx}\int_{r_i}^{r_o} \rho^2 (2\pi\rho\,d\rho) = G\,\frac{d\phi}{dx}\,\frac{\pi}{2}\left(r_o^4 - r_i^4\right) = G J\,\frac{d\phi}{dx}.$$

Solving for twist rate $d\phi/dx = T / (GJ)$ and integrating along $x$ proves $\phi = \int_0^L \frac{T(x)}{G J(x)}\,dx$ and $\tau(\rho) = T\rho/J$.

Now compare a hollow circular shaft (outer radius $r_o$, inner radius $r_i = \beta r_o$ with $0 < \beta < 1$) against a solid shaft (radius $r_s$) having the **identical cross-sectional area** (same mass per unit length): $A = \pi r_s^2 = \pi r_o^2(1 - \beta^2) \implies r_s^2 = r_o^2(1 - \beta^2)$. Taking the ratio of polar moments proves the exact stiffness-per-mass gain:

$$\frac{J_{\text{hollow}}}{J_{\text{solid}}} = \frac{\frac{\pi}{2}r_o^4(1 - \beta^4)}{\frac{\pi}{2}r_s^4} = \frac{r_o^4(1 - \beta^2)(1 + \beta^2)}{r_o^4(1 - \beta^2)^2} = \frac{1 + \beta^2}{1 - \beta^2}.$$

At $\beta = 0.80$, a hollow tube delivers $(1 + 0.64)/(1 - 0.64) = 4.56$ times the torsional rigidity of a solid bar of identical weight!

### B. Bredt–Batho First and Second Theorems for Closed Thin-Walled Cells

Isolate a small wall patch of axial length $dx$ and perimeter arc length $ds$ on a prismatic closed thin-walled tube whose wall thickness $t(s)$ may vary smoothly around the loop. Because the cross section carries pure torque with zero axial force or bending ($\sigma_x = 0$), longitudinal equilibrium on the wall patch requires shear force entering at coordinate $s$ to equal shear force leaving at $s + ds$:

$$\tau_{xs}(s)\,t(s)\,dx - \left(\tau_{xs} t + \frac{d(\tau_{xs} t)}{ds}ds\right)dx = 0 \implies \frac{d}{ds}\!\left(\tau\,t\right) = 0.$$

By Cauchy stress symmetry ($\tau_{sx} = \tau_{xs}$), the tangential **shear flow** $q \equiv \tau(s)\,t(s)$ (units $\text{N/m}$) is strictly constant around the entire closed perimeter, regardless of wall-thickness variations.

To relate $q$ to applied torque $T$, choose an arbitrary interior pole $O$ and denote the perpendicular lever arm from $O$ to the tangent line at arc element $ds$ as $r_\perp(s)$. The shear force $q\,ds$ generates torque $dT = r_\perp(s)\,q\,ds$. Geometrically, the shaded triangle joining $O$ to the endpoints of $ds$ has area $dA_m = \frac{1}{2}r_\perp(s)\,ds$, so $r_\perp(s)\,ds = 2\,dA_m$. Integrating around the closed median contour yields Bredt's first theorem:

$$T = \oint q\,r_\perp(s)\,ds = 2 q \oint dA_m = 2 A_m\,q \implies q = \frac{T}{2 A_m}, \qquad \tau(s) = \frac{T}{2 A_m\,t(s)}.$$

To derive the twist rate $d\phi/dx$ (Bredt's second theorem), equate external torsional work over an axial slice $dx$, $dW = \frac{1}{2}T\,d\phi$, to the internal elastic shear strain energy stored in the wall volume $dV = t(s)\,ds\,dx$:

$$\frac{1}{2}T\,d\phi = \oint \frac{\tau(s)^2}{2 G}\,t(s)\,ds\,dx = \frac{dx}{2 G}\oint \frac{q^2}{t(s)}\,ds = \frac{T^2\,dx}{8 G A_m^2}\oint \frac{ds}{t(s)}.$$

Canceling $\frac{1}{2}T$ yields the twist rate and effective torsional constant $J_{\text{closed}}$:

$$\frac{d\phi}{dx} = \frac{T}{4 G A_m^2}\oint \frac{ds}{t(s)}, \qquad J_{\text{closed}} = \frac{4 A_m^2}{\oint \frac{ds}{t(s)}}.$$

### C. Closed vs. Slit-Open Collapse Ratio and Fully Plastic Torque Reserve

For a circular thin-walled tube of mean radius $R$ and uniform thickness $t \ll R$, $A_m = \pi R^2$ and $\oint ds/t = 2\pi R / t$, giving $J_{\text{closed}} = 2\pi R^3 t$. If a narrow longitudinal slit cuts the wall open, shear flow cannot circulate around the perimeter; Prandtl's membrane analogy yields $J_{\text{open}} = \frac{1}{3}(2\pi R)t^3$. Dividing the two shows:

$$\frac{J_{\text{closed}}}{J_{\text{open}}} = 3\left(\frac{R}{t}\right)^2, \qquad \frac{\tau_{\text{open}}}{\tau_{\text{closed}}} = 3\left(\frac{R}{t}\right).$$

At $R/t = 20$, slitting the tube drops torsional stiffness by a factor of $1200$ and multiplies peak shear stress by $60$. Finally, for an elastic–perfectly-plastic solid circular shaft yielding at $\tau_y$, first yield occurs at $T_y = \frac{\pi}{2}r_o^3\tau_y$, whereas full plastic penetration across the entire cross section gives $T_p = \int_0^{r_o} \rho\,\tau_y(2\pi\rho\,d\rho) = \frac{2\pi}{3}r_o^3\tau_y = \frac{4}{3}T_y$, a plastic torque shape factor of $4/3$.

## 5. Quantitative Scaling & Regime Comparison

| Torsional Cross Section | Effective Rigidity $J_{\text{eff}}$ | Peak Shear Stress $\tau_{\max}$ | Primary Breakdown Mechanism |
| --- | --- | --- | --- |
| Solid circular shaft (radius $R$) | $\frac{\pi}{2}R^4$ | $\frac{2 T}{\pi R^3}$ | Keyway / shoulder fillet stress concentration; outer yielding ($T_p = \frac{4}{3}T_y$) |
| Hollow circular shaft ($\beta = r_i / r_o$) | $\frac{\pi}{2}r_o^4(1 - \beta^4)$ | $\frac{2 T}{\pi r_o^3(1 - \beta^4)}$ | Local wall shear buckling when $r_o / t$ becomes very large ($\gtrsim 30\text{–}50$) |
| Closed thin-walled single cell | $\frac{4 A_m^2}{\oint ds / t}$ | $\frac{T}{2 A_m t_{\min}}$ | Re-entrant corner stress concentration; shear wall buckling |
| Open thin-walled slit profile | $\frac{1}{3}\sum b_i t_i^3$ | $\frac{T\,t_{\max}}{J_{\text{open}}}$ | Warping restraint near clamped ends (Vlasov bimoment stiffening) |
| Solid rectangular bar ($b \ge t$) | $c_1 b t^3$ ($c_1 \in [0.141, 0.333]$) | $\frac{T}{c_2 b t^2}$ (midpoint of long side!) | Non-circular cross-sectional warping invalidates $T\rho / J$ |

## 6. Worked Example: Power Shaft and Slit-vs-Closed Box Comparison

Consider a synthetic hollow steel shaft ($G = 78.0\text{ GPa}$, $L = 2.00\text{ m}$, $r_o = 36.0\text{ mm}$, $r_i = 24.0\text{ mm}$) transmitting $\mathcal{P} = 150.0\text{ kW}$ at $1200\text{ rpm}$ ($\omega = 40\pi = 125.664\text{ rad/s}$):

1. **Torque and polar moment:** $T = \frac{150{,}000}{125.664} = 1193.7\text{ N}\cdot\text{m}$, and $J = \frac{\pi}{2}(0.036^4 - 0.024^4) = 2.1173 \times 10^{-6}\text{ m}^4$.
2. **Peak shear stress and twist:** $\tau_{\max} = \frac{1193.7 \times 0.036}{2.1173 \times 10^{-6}} = 20.30\text{ MPa}$, and $\phi = \frac{1193.7 \times 2.00}{7.80 \times 10^{10} \times 2.1173 \times 10^{-6}} = 0.01446\text{ rad}$ ($0.828^\circ$).
3. **Closed vs. slit square box:** A closed square tube ($a_m = 100\text{ mm}$, $t = 3.0\text{ mm}$, $A_m = 0.0100\text{ m}^2$) carrying $T = 1193.7\text{ N}\cdot\text{m}$ develops $\tau = \frac{1193.7}{2(0.0030)(0.0100)} = 19.90\text{ MPa}$ and $J_{\text{closed}} = \frac{4(0.0100)^2}{0.400/0.003} = 3.00 \times 10^{-6}\text{ m}^4$. Slitting one wall reduces $J_{\text{open}} = \frac{1}{3}(0.400)(0.003)^3 = 3.60 \times 10^{-9}\text{ m}^4$ (an $833\times$ stiffness drop) and raises shear stress to $995\text{ MPa}$, far beyond elastic yield.

## 7. Model Breakdown & Experimental Confounders

1. **Warping restraint at clamped flanges:** Non-circular closed tubes (e.g., rectangular boxes with unequal wall thicknesses) and open channels naturally warp axially under Saint-Venant torsion; welding them rigidly to thick end plates suppresses warping locally, inducing axial normal stresses and stiffening short spans ($L / b < 5$).
2. **Keyway, spline, and shoulder-fillet stress concentrations:** Power-transmission shafts rarely have smooth prismatic exteriors; machined keyways and abrupt diameter transitions produce elastic torsional stress concentration factors $K_{ts} \approx 1.5\text{–}3.0$ that govern fatigue cracking.
3. **Torsional wall buckling in ultra-thin tubes:** Increasing $R/t$ indefinitely to chase stiffness-to-weight eventually triggers diagonal compression wrinkles along the $45^\circ$ compressive principal stress direction well below shear yield $\tau_y$.
4. **Dynamic torsional resonance and drivetrain torque spikes:** Steady power $T = \mathcal{P}/\omega$ overlooks reciprocating-engine firing harmonics, startup inertia impulses, and critical whirling speeds that amplify instantaneous shaft torque well above steady-state values.

All shaft geometries, moduli, and torque budgets above are synthetic instructional models and imply no ASME drivetrain qualification, fatigue certification, or commercial hardware release.
