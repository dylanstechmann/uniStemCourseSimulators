# Thin-Walled Pressure Vessels and Combined Axial, Torsional, Flexural, and Pressure Loading

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Thin-Walled Cylindrical and Spherical Pressure Vessels

A pressure vessel qualifies as **thin-walled** when its inner or mean radius-to-wall-thickness ratio satisfies $r / t \ge 10$ (so radial variation of hoop stress remains within roughly $5\%$ of the mean membrane stress). Cutting a closed circular cylindrical shell of mean radius $r$ and wall thickness $t$ holding internal gauge pressure $p$ along longitudinal and transverse planes yields two principal membrane stresses away from end caps or nozzles:

$$\sigma_\theta = \frac{p\,r}{t} \quad (\text{hoop / circumferential}), \qquad \sigma_x = \frac{p\,r}{2t} \quad (\text{axial / longitudinal}),$$

so hoop stress is exactly twice axial stress ($\sigma_\theta = 2\sigma_x$). On the outer wall surface $\sigma_r = 0$, while on the inner pressurized wall $\sigma_r = -p \ll \sigma_\theta$. By generalized Hooke's law, hoop and axial strains are $\varepsilon_\theta = \frac{pr}{Et}(1 - \nu/2)$ and $\varepsilon_x = \frac{pr}{Et}(1/2 - \nu)$, yielding relative internal volume expansion:

$$\frac{\Delta V}{V} = 2\varepsilon_\theta + \varepsilon_x = \frac{p\,r}{E\,t}\left(\frac{5}{2} - 2\nu\right).$$

For a thin-walled spherical shell, geometric symmetry gives equal biaxial membrane stresses $\sigma_1 = \sigma_2 = \frac{p r}{2 t}$ on any meridian plane and volumetric dilatation $\frac{\Delta V}{V} = 3\varepsilon = \frac{3 p r}{2 E t}(1 - \nu)$.

When $r/t < 10$ (thick-walled cylinders), uniform membrane approximations break down: radial equilibrium requires Lamé's radial variation $\sigma_\theta(r) = A + B/r^2$ and $\sigma_r(r) = A - B/r^2$, where peak hoop tension occurs at the inner bore and significantly exceeds $pr/t$.

## 2. Combined Loading Stress Superposition at Critical Surface Points

Real structural shafts, brackets, and pressurized conduits routinely transmit axial force $P$, torque $T$, bending moment $(M_y, M_z)$, transverse shear $(V_y, V_z)$, and internal pressure $p$ simultaneously. Within linear elasticity and small deformations, the individual stress components at any chosen surface point $(y, z)$ superpose algebraically onto a local $(x, \theta)$ or $(x, y)$ tangent plane:

$$\sigma_x = \frac{P}{A} + \frac{p\,r_m}{2t} - \frac{M_z\,y}{I_z} + \frac{M_y\,z}{I_y}, \qquad \sigma_\theta = \frac{p\,r_m}{t}, \qquad \tau_{x\theta} = \frac{T\,r_o}{J} \pm \frac{V\,Q}{I\,t_{\text{wall}}}.$$

Crucially, bending stress peaks at the extreme fibers away from the neutral axis (where transverse shear $VQ/(It)$ vanishes), whereas transverse shear peaks at the neutral axis (where bending stress vanishes). Torsional shear $\tau = Tr_o/J$ is uniform around the entire outer circumference of a circular shaft. Therefore, inspecting candidate critical points at both extreme bending fibers and neutral-axis side points is essential before claiming a maximum combined stress.

## 3. Worked Example: Pressurized Pipe Under Combined Bending, Axial Compression, and Torque

Consider a synthetic thin-walled steel pipe ($r_m = 100.0\text{ mm}$, $t = 5.0\text{ mm}$, $r_o = 102.5\text{ mm}$, $r_i = 97.5\text{ mm}$, $E = 200\text{ GPa}$, $\nu = 0.30$) carrying internal gauge pressure $p = 3.00\text{ MPa}$, axial compressive thrust $F_c = 90.0\text{ kN}$, bending moment $M = 14.0\text{ kN}\cdot\text{m}$, and torque $T = 12.0\text{ kN}\cdot\text{m}$:

1. **Section properties ($r_m/t = 20.0 \ge 10$):**
   $$A = 2\pi r_m t = 3141.6\text{ mm}^2, \qquad I = \pi(102.5^4 - 97.5^4)/4 = 1.5718 \times 10^7\text{ mm}^4, \qquad J = 3.1436 \times 10^7\text{ mm}^4.$$
2. **Pressure and axial/bending stresses at the compression-side extreme fiber ($y = +r_o$):**
   $$\sigma_\theta = \frac{3.00 \times 100.0}{5.0} = +60.00\text{ MPa}, \qquad \sigma_{x,p} = +30.00\text{ MPa},$$
   $$\sigma_x = 30.00 - \frac{90{,}000}{3141.6} - \frac{14.0 \times 10^6 \times 102.5}{1.5718 \times 10^7} = 30.00 - 28.65 - 91.30 = -89.95\text{ MPa}.$$
3. **Torsional shear at outer surface:**
   $$\tau_{x\theta} = \frac{12.0 \times 10^6 \times 102.5}{3.1436 \times 10^7} = 39.13\text{ MPa}.$$
   At the outer compression-side fiber, the plane-stress tensor is $(\sigma_x = -89.95\text{ MPa}, \sigma_\theta = +60.00\text{ MPa}, \tau_{x\theta} = 39.13\text{ MPa})$, producing a large biaxial stress difference $\sigma_\theta - \sigma_x = 149.95\text{ MPa}$.

## 4. Model Boundaries

Linear superposition fails if large axial compression causes beam-column $P$-$\Delta$ bending amplification or local shell wall buckling under external/axial compression. Membrane formulas exclude local stress spikes at end-cap welds, flanged nozzles, and saddle supports, and imply no ASME Boiler and Pressure Vessel Code qualification.
