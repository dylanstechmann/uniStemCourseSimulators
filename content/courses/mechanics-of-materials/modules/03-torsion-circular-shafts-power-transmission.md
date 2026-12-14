# Torsion of Circular Shafts, Indeterminate Torque Sharing, Thin-Walled Tubes, and Power Transmission

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Circular Shaft Kinematics, Polar Moment of Inertia, and Torsional Shear

Under pure twisting torque $T$, an axisymmetric circular shaft deforms without cross-sectional warping: planar cross sections remain planar and rotate rigidly by twist angle $\phi(x)$. A longitudinal line on the surface at radius $\rho$ shears through angle $\gamma(\rho) = \rho\,d\phi/dx$. Applying Hooke's law in shear ($\tau = G\gamma$) within the linear-elastic regime produces a linear radial shear stress distribution, $\tau(\rho) = G\,\rho\,d\phi/dx$. Integrating moment equilibrium $T = \int_A \rho\,\tau(\rho)\,dA = G\,\frac{d\phi}{dx}\int_A \rho^2\,dA$ yields the classical torsion relations:

$$\tau(\rho) = \frac{T\,\rho}{J}, \qquad \frac{d\phi}{dx} = \frac{T(x)}{G\,J(x)}, \qquad J = \frac{\pi}{2}\left(r_o^4 - r_i^4\right) = \frac{\pi}{32}\left(D_o^4 - D_i^4\right).$$

Here $J$ is the polar second moment of area ($r_i = 0$ for a solid circular shaft). Because $\tau$ vanishes at the axis and peaks at $\rho = r_o$, hollow circular shafts remove lightly stressed core material while retaining most of $J$, yielding markedly higher strength-to-weight and stiffness-to-weight ratios than solid shafts of equal cross-sectional area.

## 2. Statically Indeterminate Shafts and Power-Transmission Sizing

When a stepped shaft is clamped at both ends and loaded by an interior torque $T_0$, or when a core shaft and coaxial outer sleeve share a rigid flange, static equilibrium $\sum T_x = 0$ is supplemented by twist compatibility: $\phi_{\text{total}} = \sum \frac{T_i L_i}{G_i J_i} = 0$ for a fixed-fixed shaft, or $\phi_{\text{core}} = \phi_{\text{sleeve}}$ for parallel coaxial members. Each shaft segment behaves like a torsional spring with stiffness $k_{T,i} = G_i J_i / L_i$, so parallel members carry torque in direct proportion to $k_{T,i}$ while series fixed-fixed segments carry end reactions inversely proportional to torsional flexibility $L_i / (G_i J_i)$.

In rotating drive trains delivering steady mechanical power $\mathcal{P}$ (in watts, $\text{W} = \text{N}\cdot\text{m/s}$) at angular velocity $\omega = 2\pi N_{\text{rpm}} / 60$ ($\text{rad/s}$), shaft torque is:

$$T = \frac{\mathcal{P}}{\omega} = \frac{\mathcal{P}}{2\pi f}.$$

At fixed power, doubling shaft speed halves transmitted torque $T$ and reduces both $\tau_{\max}$ and twist rate $d\phi/dx$ by half.

## 3. Bredt-Batho Torsion of Thin-Walled Closed Tubes vs. Open Sections

Non-circular solid bars warp out of plane under torsion, invalidating $\tau = T\rho/J$. However, for a single-cell thin-walled closed tube of wall thickness $t(s) \ll \sqrt{A_m}$ enclosing median-line area $A_m$, longitudinal equilibrium across any wall strip forces the shear flow $q = \tau(s)\,t(s)$ to remain constant around the perimeter. Integrating moment equilibrium around the enclosed cell gives the Bredt-Batho formulas:

$$q = \frac{T}{2 A_m}, \qquad \tau(s) = \frac{T}{2\,t(s)\,A_m}, \qquad \phi = \frac{T\,L}{4\,G\,A_m^2}\oint \frac{ds}{t(s)}.$$

By contrast, slitting the closed wall lengthwise transforms the cross section into an open thin-walled profile whose torsional rigidity drops by a factor proportional to $(t/R)^2 \ll 1$, governed approximately by $J_{\text{open}} \approx \frac{1}{3}\sum b_i t_i^3$ with peak shear $\tau_{\max} \approx T t / J_{\text{open}}$. Closed cells carry torsion via perimeter membrane shear flow; open profiles carry torsion only through narrow wall-thickness shear gradients.

## 4. Worked Example: Power Shaft and Slit-vs-Closed Box Comparison

Consider a synthetic hollow steel shaft ($G = 78.0\text{ GPa}$, $L = 2.00\text{ m}$, $r_o = 36.0\text{ mm}$, $r_i = 24.0\text{ mm}$) transmitting $\mathcal{P} = 150.0\text{ kW}$ at $1200\text{ rpm}$ ($\omega = 40\pi = 125.664\text{ rad/s}$):

1. **Torque and polar moment:** $T = \frac{150{,}000}{125.664} = 1193.7\text{ N}\cdot\text{m}$, and $J = \frac{\pi}{2}(0.036^4 - 0.024^4) = 2.1173 \times 10^{-6}\text{ m}^4$.
2. **Peak shear stress and twist:** $\tau_{\max} = \frac{1193.7 \times 0.036}{2.1173 \times 10^{-6}} = 20.30\text{ MPa}$, and $\phi = \frac{1193.7 \times 2.00}{7.80 \times 10^{10} \times 2.1173 \times 10^{-6}} = 0.01446\text{ rad}$ ($0.828^\circ$).
3. **Closed thin-walled box check:** A closed square tube ($a_m = 100\text{ mm}$, $t = 3.0\text{ mm}$, $A_m = 0.0100\text{ m}^2$) carrying $T = 1193.7\text{ N}\cdot\text{m}$ develops $\tau = \frac{1193.7}{2(0.0030)(0.0100)} = 19.90\text{ MPa}$, whereas slitting one side reduces $J_{\text{eff}}$ to $\frac{1}{3}(4 \times 0.100)(0.003)^3 = 3.60 \times 10^{-9}\text{ m}^4$ and elevates shear to $995\text{ MPa}$, far beyond elastic limits.

## 5. Model Boundaries

Circular-shaft torsion neglects keyway stress concentrations and end-flange restraint warping; Bredt-Batho theory assumes thin walls free from local web buckling under shear. These synthetic models do not represent dynamic shaft whirl, cyclic gear-tooth shock, or drivetrain qualification.
