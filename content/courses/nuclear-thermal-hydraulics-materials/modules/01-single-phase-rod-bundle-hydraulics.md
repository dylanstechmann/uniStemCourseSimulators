# Single-Phase Core Hydraulics, Friction Losses, and Rod-Bundle Hydraulic Diameter

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Subchannel Geometry and Hydraulic Diameter in Fuel Rod Lattices

Heat generated inside cylindrical nuclear fuel rods transfers across metallic cladding into pressurized axial coolant streams flowing through parallel subchannels bounded by neighboring pins. Preliminary core hydraulics partitions an infinite periodic rod array into repeating geometric **unit cells**—most commonly **square-pitch** lattices (water-cooled assemblies) or **triangular-pitch** (hexagonal) lattices (tightly packed liquid-metal and gas-cooled bundles)—defined by center-to-center pitch $P$, cladding outer diameter $D$, and pitch-to-diameter ratio $P/D > 1$.

Reducing a non-circular inter-rod flow cross-section to an equivalent circular tube uses the **hydraulic diameter** $D_h = 4 A_f / P_w$, where $A_f$ is flow cross-sectional area and $P_w$ is wetted perimeter. Defining channel **mass flux** $G = \dot{m} / A_f = \rho v$ ($\text{kg/(m}^2\cdot\text{s)}$) and Reynolds number $Re = G D_h / \mu$ allows single-phase friction and heat-transfer closures to be written in standard duct coordinates. However, scalar $D_h$ smears out circumferential wall-shear variations between narrow rod-to-rod gaps ($P - D$) and open subchannel cusps. When $P/D < 1.15$, secondary turbulent vortices and gap velocity defects shift bundle friction factors away from circular-pipe curves, motivating geometry corrections such as Rehme's method.

## 2. First-Principles Derivation

### 2.1 Subchannel Hydraulic Diameter for Square vs. Triangular Rod Lattices

In an infinite **square-pitch** lattice of pitch $P$ and rod diameter $D$, connecting four adjacent rod centers forms a square cell of area $P^2$. Each corner encloses a $90^\circ$ ($1/4$-circle) rod sector, so the four corners together occupy exactly one full rod cross-section ($\pi D^2 / 4$) and perimeter ($\pi D$). Subtracting the solid rod area yields the square-pitch flow area, wetted perimeter, and hydraulic diameter:

$$A_{f,\square} = P^2 - \frac{\pi D^2}{4}, \qquad P_{w,\square} = \pi D,$$

$$D_{h,\square} = \frac{4 A_{f,\square}}{P_{w,\square}} = \frac{4 P^2 - \pi D^2}{\pi D} = D\left[\frac{4}{\pi}\left(\frac{P}{D}\right)^2 - 1\right].$$

In an infinite **triangular-pitch** (hexagonal) lattice of equal $P$ and $D$, connecting three mutually adjacent rod centers forms an equilateral triangle of side $P$, altitude $\frac{\sqrt{3}}{2} P$, and area $\frac{\sqrt{3}}{4} P^2$. Each interior vertex subtends $60^\circ$ ($1/6$ of a circle), so three vertices enclose $3 \times \frac{1}{6} = \frac{1}{2}$ of one rod: solid area $\frac{\pi D^2}{8}$ and wetted perimeter $\frac{\pi D}{2}$. Forming $4 A_f / P_w$ gives:

$$A_{f,\triangle} = \frac{\sqrt{3}}{4} P^2 - \frac{\pi D^2}{8}, \qquad P_{w,\triangle} = \frac{\pi D}{2},$$

$$D_{h,\triangle} = \frac{4 A_{f,\triangle}}{P_{w,\triangle}} = \frac{\sqrt{3} P^2 - \frac{\pi}{2} D^2}{\frac{\pi}{2} D} = D\left[\frac{2\sqrt{3}}{\pi}\left(\frac{P}{D}\right)^2 - 1\right].$$

Comparing lattice prefactors exposes a strict geometric inequality: $\frac{4}{\pi} \approx 1.2732$ (square) versus $\frac{2\sqrt{3}}{\pi} \approx 1.1027$ (triangular). Because hexagonal packing achieves higher rod volume fraction at any fixed $P/D > 1$:

$$\frac{D_{h,\triangle}}{D_{h,\square}} = \frac{\frac{2\sqrt{3}}{\pi}(P/D)^2 - 1}{\frac{4}{\pi}(P/D)^2 - 1} < 1 \qquad \text{for all } \frac{P}{D} > 1.$$

In the touching-rod limit ($P/D \to 1$), $D_{h,\square}/D \to 0.2732$ whereas $D_{h,\triangle}/D \to 0.1027$—less than $38\%$ of the square cusp diameter. Triangular bundles therefore incur substantially larger frictional resistance per unit length at equal $G$ and $P/D$.

### 2.2 Differential 1D Axial Momentum Balance and Pressure-Drop Decomposition

Apply steady incompressible linear momentum conservation to a vertical constant-area subchannel slice of length $dz$, flow area $A_f$, and wetted perimeter $P_w$. Forces along $+z$ are net pressure $-A_f\,dp$, wall shear $-\tau_w P_w\,dz$, and fluid weight $-\rho g A_f\,dz$. Because constant $\rho$ and $A_f$ enforce constant mean velocity $v = G/\rho$, axial momentum-flux change vanishes ($d(\dot{m}v) = 0$):

$$-A_f\,dp - \tau_w P_w\,dz - \rho g A_f\,dz = 0 \implies -\frac{dp}{dz} = \tau_w \frac{P_w}{A_f} + \rho g.$$

Substituting $\frac{P_w}{A_f} = \frac{4}{D_h}$ and the **Darcy–Weisbach friction factor** $f_D = 4 f_F \equiv \frac{8\tau_w}{\rho v^2} = \frac{8\rho \tau_w}{G^2}$ gives the distributed wall-friction gradient:

$$\tau_w \frac{P_w}{A_f} = \left(\frac{f_D G^2}{8\rho}\right)\left(\frac{4}{D_h}\right) = \frac{f_D}{D_h}\frac{G^2}{2\rho}.$$

Mechanical **spacer grids** and mixing vanes obstruct the cross-section with projected blockage fraction $\varepsilon_b = A_{\text{grid}} / A_f$, creating discrete irreversible contraction–expansion losses represented by loss coefficients $K_i$ (modeled by Rehme's grid law $K_i = C_v \varepsilon_b^2$, with $C_v \approx 6\text{–}7$ at high $Re$). Integrating from inlet $z = 0$ to outlet $z = L$ across $N_s$ discrete form losses yields the canonical single-phase pressure-drop decomposition:

$$\Delta p_{\text{tot}} = \Delta p_{\text{fric}} + \Delta p_{\text{form}} + \Delta p_{\text{grav}} = f_D \frac{L}{D_h}\frac{G^2}{2\rho} + \left(\sum_{i=1}^{N_s} K_i\right)\frac{G^2}{2\rho} + \rho g L.$$

### 2.3 Turbulent Blasius/McAdams Closures and Pumping-Power Scaling

Approximating the implicit smooth-pipe Prandtl–Kármán law $1/\sqrt{f_D} = 2.0\log_{10}(Re\sqrt{f_D}) - 0.8$ yields two standard power-law closures:
- **Blasius** ($4 \times 10^3 < Re < 10^5$): $f_D = 0.316\,Re^{-0.25} \implies \Delta p_{\text{fric}} \propto G^{1.75} D_h^{-1.25} \mu^{0.25} \rho^{-1}$.
- **McAdams** ($3 \times 10^4 < Re < 10^6$): $f_D = 0.184\,Re^{-0.20} \implies \Delta p_{\text{fric}} \propto G^{1.80} D_h^{-1.20} \mu^{0.20} \rho^{-1}$.

Ideal pumping power per subchannel is $\dot{W}_{\text{pump}} = \frac{\dot{m}}{\rho}(\Delta p_{\text{fric}} + \Delta p_{\text{form}})$, giving severe velocity scaling:

$$\dot{W}_{\text{pump,fric}} \propto G^{2.80}, \qquad \dot{W}_{\text{pump,form}} \propto G^{3.00}.$$

Doubling mass flux $G$ increases smooth turbulent friction by $2^{1.80} = 3.482$, grid drag by $4.000$, and form-drag pumping power by $8.000$, whereas hydrostatic gravity $\rho g L$ remains unchanged.

## 3. Quantitative Scaling and Regime Comparison

| Hydraulic Regime / Geometry | Defining Relation / Range | Value or Scaling of $f_D$ or $D_h/D$ | Mass-Flux Scaling | Dominant Physical Control |
| --- | --- | --- | --- | --- |
| Square pitch ($P/D = 1.25$) | $D_{h,\square}/D = \frac{4}{\pi}(P/D)^2 - 1$ | $D_{h,\square}/D = 0.989$ | $\Delta p_{\text{fric}} \propto D_h^{-1.20}$ | Moderate cusp area; standard water lattice |
| Triangular pitch ($P/D = 1.25$) | $D_{h,\triangle}/D = \frac{2\sqrt{3}}{\pi}(P/D)^2 - 1$ | $D_{h,\triangle}/D = 0.723$ | $45.7\%$ higher $\Delta p_{\text{fric}}$ vs. square | Tighter packing; smaller cusp diameter |
| Tight triangular ($P/D = 1.05$) | Gap $(P - D)/D = 0.05$ | $D_{h,\triangle}/D = 0.216$ | Strong gap shear defect | Rehme geometry factor required |
| Laminar rod bundle | $Re < 2300$ | $f_D = C_{\text{lam}}(P/D)/Re$ ($64\text{–}136$) | $\Delta p_{\text{fric}} \propto G^{1.0}$ | Viscous diffusion; $P/D$-sensitive |
| Blasius smooth turbulent | $4 \times 10^3 < Re < 10^5$ | $f_D = 0.316\,Re^{-0.25}$ | $\Delta p_{\text{fric}} \propto G^{1.75}$, $\dot{W} \propto G^{2.75}$ | Thinning viscous sublayer |
| McAdams smooth turbulent | $3 \times 10^4 < Re < 10^6$ | $f_D = 0.184\,Re^{-0.20}$ | $\Delta p_{\text{fric}} \propto G^{1.80}$, $\dot{W} \propto G^{2.80}$ | High-$Re$ smooth cladding baseline |
| Rough wall / Spacer drag | High $\epsilon/D_h$ or blockage $\varepsilon_b$ | $f_D \to f_{\text{rough}}(\epsilon/D_h)$, $K_i \approx C_v \varepsilon_b^2$ | $\Delta p \propto G^{2.00}$, $\dot{W} \propto G^{3.00}$ | Inertial wake dissipation; $Re$-invariant |

## 4. Worked Example: Synthetic Interior Subchannel Pressure Drop and Lattice Comparison

Consider a synthetic square-pitch interior subchannel with $P = 12.6\text{ mm}$ and $D = 9.50\text{ mm}$ ($P/D = 1.3263$):

$$A_{f,\square} = (0.0126)^2 - \frac{\pi (0.00950)^2}{4} = 1.5876 \times 10^{-4} - 7.0882 \times 10^{-5} = 8.7878 \times 10^{-5}\text{ m}^2,$$

$$P_{w,\square} = \pi (0.00950) = 0.029845\text{ m}, \qquad D_{h,\square} = \frac{4(8.7878 \times 10^{-5})}{0.029845} = 11.778\text{ mm}.$$

Pressurized liquid coolant ($\rho = 740.0\text{ kg/m}^3$, $\mu = 9.00 \times 10^{-5}\text{ Pa}\cdot\text{s}$) flows upward through $L = 3.60\text{ m}$ at $G = 3200\text{ kg/(m}^2\cdot\text{s)}$ across spacers with $\sum K_i = 5.40$. Then $Re = (3200)(0.011778)/(9.00 \times 10^{-5}) = 4.188 \times 10^5$, $f_D = 0.184\,(4.188 \times 10^5)^{-0.20} = 0.01381$, and $\frac{G^2}{2\rho} = 6918.9\text{ Pa}$:

- Distributed friction: $\Delta p_{\text{fric}} = 0.01381 \times \frac{3.60}{0.011778} \times 6918.9 = 29.21\text{ kPa}$.
- Spacer form drag: $\Delta p_{\text{form}} = 5.40 \times 6918.9 = 37.36\text{ kPa}$.
- Hydrostatic gravity ($g = 9.81\text{ m/s}^2$): $\Delta p_{\text{grav}} = 740.0 \times 9.81 \times 3.60 = 26.13\text{ kPa}$.
- Total channel drop: $\Delta p_{\text{tot}} = 29.21 + 37.36 + 26.13 = 92.70\text{ kPa}$.

Repacking the same $D = 9.50\text{ mm}$ rods onto a triangular lattice at $P = 12.6\text{ mm}$ reduces hydraulic diameter to $D_{h,\triangle} = 9.50\left[\frac{2\sqrt{3}}{\pi}(1.3263)^2 - 1\right] = 8.927\text{ mm}$ ($24.2\%$ smaller), raising McAdams distributed friction at equal $G$ by $(11.778/8.927)^{1.20} = 1.395$ to $40.73\text{ kPa}$.

## 5. Model Breakdown and Engineering Confounders

- **Tight-lattice azimuthal shear defect ($P/D < 1.15$):** Scalar $D_h$ ignores circumferential shear variation between narrow gaps and open centers. At $P/D \to 1.02$, laminar $f_D Re$ falls below $64$, whereas for $P/D \approx 1.3$ it exceeds $100$; Rehme's turbulent bundle correction rescales friction via a laminar geometry parameter $G^*$.
- **Boundary-layer redevelopment after spacer grids:** Spacer grids strip and re-initiate boundary layers, elevating local friction over $10\text{–}20\,D_h$ downstream while decaying swirl from mixing vanes.
- **Cladding crud roughness:** Corrosion-product deposits introduce sand-grain roughness $\epsilon$, lifting $f_D$ off smooth McAdams toward the higher, $Re$-independent Colebrook–White plateau over an operating cycle.
- **Diabatic viscosity variation ($\mu_w < \mu_b$):** Lower liquid viscosity next to heated cladding reduces wall shear by $(\mu_w/\mu_b)^{0.14\text{–}0.25}$ relative to adiabatic friction until subcooled boiling bubbles add interfacial drag.
- **Edge/corner subchannels and parallel redistribution:** Shroud-bounded wall and corner subchannels have smaller $D_h$, driving lateral cross-flow under a shared plenum-to-plenum $\Delta p$.

This formulation assumes constant properties, fully developed flow between spacers, zero cross-flow, and zero subcooled void. All dimensions and loss coefficients are synthetic instructional parameters without operational or licensing relevance.
