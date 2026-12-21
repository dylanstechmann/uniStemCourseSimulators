# Thin-Walled Pressure Vessels and Combined Axial, Torsional, Flexural, and Pressure Loading

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Thin-Walled Cylindrical and Spherical Pressure Vessels

A pressurized shell qualifies as **thin-walled** when its radius-to-wall-thickness ratio satisfies $r / t \ge 10$, ensuring radial stress variation across the wall remains modest relative to mean membrane stress. Cutting a closed cylindrical shell of radius $r$ and thickness $t$ holding internal gauge pressure $p$ along longitudinal and transverse planes yields two principal membrane stresses away from end caps, welds, and nozzles:

$$\sigma_\theta = \frac{p\,r}{t} \quad (\text{hoop / circumferential}), \qquad \sigma_a = \frac{p\,r}{2 t} \quad (\text{axial / longitudinal}),$$

so hoop tension is twice axial tension ($\sigma_\theta = 2\sigma_a$). On the outer free wall $\sigma_r = 0$, whereas on the inner pressurized bore $\sigma_r = -p$, which is at least an order of magnitude smaller than $\sigma_\theta$ whenever $r/t \ge 10$. By generalized Hooke's law, hoop and axial membrane strains give internal volume expansion:

$$\frac{\Delta V}{V} = 2\varepsilon_\theta + \varepsilon_a = \frac{p\,r}{E\,t}\left(\frac{5}{2} - 2\nu\right).$$

In a closed thin-walled spherical shell, full symmetry yields equal biaxial membrane tension $\sigma_1 = \sigma_2 = \frac{p r}{2 t}$ across every great-circle cut and relative volume expansion $\frac{\Delta V}{V} = 3\varepsilon = \frac{3 p r}{2 E t}(1 - \nu)$.

## 2. Combined Loading Stress Superposition at Critical Surface Points

Shafts, pressurized pipes, and structural brackets routinely carry axial force $P$, torque $T$, biaxial bending moments $(M_y, M_z)$, transverse shear $(V_y, V_z)$, and internal gauge pressure $p$ simultaneously. Within small-strain linear elasticity, individual internal-load stresses superpose algebraically on the outer tangent plane $(x, \theta)$ or $(x, y)$ at any candidate surface point $(y, z)$:

$$\sigma_x = \frac{P}{A} + \frac{p\,r_m}{2 t} - \frac{M_z\,y}{I_z} + \frac{M_y\,z}{I_y}, \qquad \sigma_\theta = \frac{p\,r_m}{t}, \qquad \tau_{x\theta} = \frac{T\,r_o}{J} \pm \frac{V\,Q}{I\,t_{\text{wall}}}.$$

Crucially, bending normal stress peaks at extreme fibers where transverse shear vanishes, whereas transverse shear peaks at the neutral axis where bending stress vanishes; torsional shear $T r_o / J$ acts uniformly around a circular exterior. Evaluating multiple candidate perimeter stations is therefore mandatory before declaring a governing stress state.

## 3. First-Principles Derivation

### A. Thin-Walled Cylindrical and Spherical Membrane Equilibrium Proof

Consider a closed thin-walled cylindrical vessel of inner radius $r$ and wall thickness $t \ll r$ pressurized internally to gauge pressure $p$ (ambient exterior $p_o = 0$). First make two transverse cuts separated by axial length $\Delta x$ and slice the cylinder longitudinally along a diametral plane into upper and lower half-shells. Static force balance on the upper fluid–shell free body normal to the cut plane equates upward pressure thrust across the projected diameter rectangle ($2 r\,\Delta x$) to the downward hoop tension carried by the two longitudinal wall strips (total cut area $2 t\,\Delta x$):

$$\sum F_y = p\,(2 r\,\Delta x) - 2\,\sigma_\theta\,(t\,\Delta x) = 0 \implies \sigma_\theta = \frac{p\,r}{t}.$$

Next make a single transverse cut perpendicular to the cylinder axis away from the end caps. Axial force equilibrium equates the pressure force acting over the circular end cap area ($\pi r^2$) to the longitudinal wall stress acting over the annular cross section ($2\pi r t$, neglecting $O(t^2)$):

$$\sum F_x = \sigma_a\,(2\pi r t) - p\,(\pi r^2) = 0 \implies \sigma_a = \frac{p\,r}{2 t}.$$

For a thin-walled sphere of radius $r$, any diametral cut exposes an identical annular wall area $2\pi r t$ resisting pressure across projected disk $\pi r^2$, proving equal biaxial tension $\sigma_1 = \sigma_2 = \frac{p r}{2 t}$ in every tangent direction.

To obtain the internal volumetric expansion of the cylinder, substitute $(\sigma_\theta, \sigma_a, \sigma_r \approx 0)$ into plane-stress generalized Hooke's law:

$$\varepsilon_\theta = \frac{\sigma_\theta - \nu\sigma_a}{E} = \frac{p r}{E t}\left(1 - \frac{\nu}{2}\right), \qquad \varepsilon_a = \frac{\sigma_a - \nu\sigma_\theta}{E} = \frac{p r}{E t}\left(\frac{1}{2} - \nu\right).$$

Since cylinder volume is $V = \pi r^2 L$, taking the logarithmic differential $\frac{dV}{V} = 2\frac{dr}{r} + \frac{dL}{L}$ and identifying hoop strain $\varepsilon_\theta = \frac{2\pi\,dr}{2\pi r} = \frac{dr}{r}$ and axial strain $\varepsilon_a = \frac{dL}{L}$ proves:

$$\frac{\Delta V}{V} = 2\varepsilon_\theta + \varepsilon_a = \frac{p r}{E t}\left[2\left(1 - \frac{\nu}{2}\right) + \left(\frac{1}{2} - \nu\right)\right] = \frac{p r}{E t}\left(\frac{5}{2} - 2\nu\right).$$

Note that for metals ($\nu \approx 0.30$), the cylindrical axial strain $\varepsilon_a = 0.20\,pr/(Et)$ is positive, whereas for an incompressible elastomer ($\nu \to 0.50$), $\varepsilon_a \to 0$ (the cylinder expands radially without lengthening!).

### B. Thin-Wall Validity Ceiling ($r / t \ge 10$) vs. Exact Lamé Thick-Wall Solution

When wall thickness $t$ is no longer negligible compared with inner radius $r_i$, radial stress $\sigma_r(r)$ varies smoothly from $-p$ at $r = r_i$ to $0$ at $r = r_o = r_i + t$, and hoop stress $\sigma_\theta(r)$ varies radially as well. In axisymmetric plane elasticity without body forces, radial equilibrium of a cylindrical sector requires:

$$\frac{d\sigma_r}{dr} + \frac{\sigma_r - \sigma_\theta}{r} = 0.$$

Coupling radial equilibrium with axisymmetric strain compatibility ($\varepsilon_r = du_r/dr$, $\varepsilon_\theta = u_r/r \implies \frac{d}{dr}(r\varepsilon_\theta) = \varepsilon_r$) and isotropic Hooke's law yields the Cauchy–Euler ODE $\frac{d^2 u_r}{dr^2} + \frac{1}{r}\frac{du_r}{dr} - \frac{u_r}{r^2} = 0$, whose general solution is $u_r(r) = C_1 r + C_2 / r$. Converting back to stresses yields Lamé's exact radial and hoop fields:

$$\sigma_r(r) = A - \frac{B}{r^2}, \qquad \sigma_\theta(r) = A + \frac{B}{r^2}.$$

Imposing boundary conditions $\sigma_r(r_i) = -p$ and $\sigma_r(r_o) = 0$ solves uniquely for $A = \frac{p r_i^2}{r_o^2 - r_i^2}$ and $B = \frac{p r_i^2 r_o^2}{r_o^2 - r_i^2}$, giving exact inner-bore and outer-wall hoop stresses:

$$\sigma_{\theta,\text{Lamé}}(r_i) = p\,\frac{r_o^2 + r_i^2}{r_o^2 - r_i^2}, \qquad \sigma_{\theta,\text{Lamé}}(r_o) = p\,\frac{2 r_i^2}{r_o^2 - r_i^2}.$$

Notice that the radial average across the wall equals $\frac{1}{t}\int_{r_i}^{r_o}\sigma_\theta(r)\,dr = \frac{p r_i}{t}$ identically! However, the peak tensile stress occurs at the **inner bore** ($r = r_i$). Writing $\eta = t / r_i$ so $r_o = r_i(1 + \eta)$ and expanding Lamé's peak inner-bore stress gives:

$$\frac{\sigma_{\theta,\text{Lamé}}(r_i)}{p} = \frac{2 + 2\eta + \eta^2}{2\eta + \eta^2} = \frac{1}{\eta} + \frac{1}{2} + \frac{\eta}{4} - O(\eta^2) = \frac{r_i}{t} + \frac{1}{2} + \frac{t}{4 r_i} - \dots = \frac{r_m}{t} + \frac{t}{4 r_i} - \dots$$

This asymptotic proof reveals two crucial facts: (1) using inner radius $p r_i/t$ underpredicts exact inner-bore hoop stress by $\sim 5.0\%$ at $r_i/t = 10$ ($\sigma_{\theta,\text{Lamé}}(r_i) = 10.524\,p$ vs. $10.00\,p$) and by $12.2\%$ at $r_i/t = 4$ ($4.556\,p$ vs. $4.00\,p$); (2) using the mean radius $r_m = r_i + t/2$ captures the $+1/2$ term automatically, keeping peak hoop error below $0.25\%$ at $r_i/t = 10$ and $1.2\%$ at $r_i/t = 4$, although it still omits the compressive radial stress $\sigma_r(r_i) = -p$ that increases inner-bore maximum shear $\tau_{\max}(r_i) = (\sigma_\theta - \sigma_r)/2 = p r_o^2 / (r_o^2 - r_i^2)$!

### C. Combined Axial–Bending–Torsion–Pressure Stress-Element Assembly

Consider a horizontal cantilevered thin-walled pressurized pipe (mean radius $r_m$, outer radius $r_o$, wall thickness $t$, area $A$, inertia $I$, polar moment $J = 2I$) subjected simultaneously to internal pressure $p$, axial compression $F_c$, vertical downward tip load $V$ (creating bending moment $M = V L$ and vertical shear $V$), and axial torque $T$. Two distinct outer-surface points compete for worst-case combined stress:
- **Top/bottom extreme bending fibers ($y = \pm r_o$, $z = 0$):** Bending stress reaches $\pm M r_o / I$ while transverse shear vanishes ($Q = 0$). At the compressed bottom fiber ($y = -r_o$ under hogging):
  $$\sigma_x = \frac{p r_m}{2 t} - \frac{F_c}{A} - \frac{M r_o}{I}, \qquad \sigma_\theta = \frac{p r_m}{t}, \qquad \tau_{x\theta} = \frac{T r_o}{J}.$$
  Here axial compression opposes axial pressure tension while widening the biaxial difference $|\sigma_\theta - \sigma_x|$, sharply increasing principal shear!
- **Neutral-axis side points ($y = 0$, $z = \pm r_o$):** Bending stress vanishes, while transverse shear peaks at $\tau_V = 2 V / A$ and **adds** directly to torsional shear on one side of the pipe while subtracting on the opposite side:
  $$\sigma_x = \frac{p r_m}{2 t} - \frac{F_c}{A}, \qquad \sigma_\theta = \frac{p r_m}{t}, \qquad \tau_{x\theta} = \frac{T r_o}{J} + \frac{2 V}{A}.$$

Because neither point universally dominates across all $(L/r_o, M/T, p)$ ratios, complete combined-loading analysis must assemble the full 2D plane-stress tensor $(\sigma_x, \sigma_\theta, \tau_{x\theta})$ at both candidate points before applying Mohr's circle or yield criteria.

## 4. Quantitative Scaling & Regime Comparison

| Vessel / Combined-Load Regime | Governing Ratio | Exact Stress / Error Scaling | Practical Breakdown Mode |
| --- | --- | --- | --- |
| Thin cylindrical membrane ($r_i / t \ge 10$) | $r_i / t = 10$ | $\sigma_{\theta,\text{Lamé}}(r_i) = 10.524\,p$; $p r_i/t$ error $5.0\%$; $p r_m/t$ error $0.23\%$ | End-cap discontinuity bending; nozzle stress concentrations |
| Moderately thick cylinder ($r_i / t = 4$) | $r_i / t = 4$ | $\sigma_{\theta,\text{Lamé}}(r_i) = 4.556\,p$; $\sigma_\theta(r_o) = 3.556\,p$ ($28\%$ wall gradient) | Inner-bore $\sigma_r = -p$ drives Tresca/von Mises yield first |
| Thin spherical shell | $r_i / t \ge 10$ | $\sigma = p r / (2 t)$; half the hoop stress of an equal-radius cylinder | Support-leg local bending; external vacuum buckling |
| Slender cantilevered shaft ($L / r_o \gg 5$) | $M / (V r_o) = L / r_o$ | Bending stress $\sigma_b / \tau_V \sim L / r_o \gg 1$ | Extreme-fiber bending + torsion + pressure governs |
| Stubby bracket / shaft ($L / r_o \lesssim 2$) | $L / r_o \lesssim 2$ | Transverse shear $\tau_V = 2 V / A$ rivals $\sigma_b$ | Neutral-axis additive shear ($\tau_T + \tau_V$) can govern |

## 5. Worked Example: Pressurized Pipe Under Combined Loading

Consider a synthetic thin-walled steel pipe ($r_m = 100.0\text{ mm}$, $t = 5.0\text{ mm}$, $r_o = 102.5\text{ mm}$, $r_i = 97.5\text{ mm}$, $E = 200\text{ GPa}$, $\nu = 0.30$) carrying internal gauge pressure $p = 3.00\text{ MPa}$, axial compressive thrust $F_c = 90.0\text{ kN}$, bending moment $M = 14.0\text{ kN}\cdot\text{m}$, and torque $T = 12.0\text{ kN}\cdot\text{m}$:

1. **Section properties ($r_m / t = 20.0 \ge 10$, $r_i / t = 19.5$):**
   $$A = \pi(102.5^2 - 97.5^2) = 3141.6\text{ mm}^2, \qquad I = \frac{\pi}{4}(102.5^4 - 97.5^4) = 1.5718 \times 10^7\text{ mm}^4, \qquad J = 3.1436 \times 10^7\text{ mm}^4.$$
2. **Pressure, axial, and bending stresses at the compression-side extreme fiber ($y = +r_o$):**
   $$\sigma_\theta = \frac{3.00 \times 100.0}{5.0} = +60.00\text{ MPa}, \qquad \sigma_{x,p} = +30.00\text{ MPa},$$
   $$\sigma_x = 30.00 - \frac{90{,}000}{3141.6} - \frac{14.0 \times 10^6 \times 102.5}{1.5718 \times 10^7} = 30.00 - 28.65 - 91.30 = -89.95\text{ MPa}.$$
3. **Torsional shear at outer wall:**
   $$\tau_{x\theta} = \frac{12.0 \times 10^6 \times 102.5}{3.1436 \times 10^7} = 39.13\text{ MPa}.$$
   The assembled outer-wall plane-stress state is $(\sigma_x = -89.95\text{ MPa}, \sigma_\theta = +60.00\text{ MPa}, \tau_{x\theta} = 39.13\text{ MPa})$, creating a severe biaxial stress spread $\sigma_\theta - \sigma_x = 149.95\text{ MPa}$. Cross-checking Lamé's exact inner-bore hoop stress gives $3.00 \times \frac{102.5^2 + 97.5^2}{102.5^2 - 97.5^2} = 60.04\text{ MPa}$, confirming $r_m / t = 20$ keeps membrane error below $0.07\%$.

## 6. Model Breakdown & Experimental Confounders

1. **Discontinuity bending at end caps, flanges, and nozzle cutouts:** Where a cylindrical shell meets a hemispherical or flat head, incompatible free radial expansions ($\varepsilon_{\theta,\text{cyl}} \neq \varepsilon_{\theta,\text{cap}}$) generate localized axisymmetric shell bending stresses over an edge attenuation length $\ell_{\text{edge}} \approx \sqrt{r t}$, routinely elevating local axial stress $1.5\text{–}3\times$ above membrane predictions.
2. **External-pressure and axial-compression shell buckling:** While internal pressure stabilizes cylindrical walls against wrinkling, external pressure (vacuum) or high axial compression induces catastrophic elastic diamond-pattern shell buckling at stresses far below $\sigma_y$.
3. **Outer-surface gauge blindness to inner-bore Lamé peaks:** Strain gauges bonded to the exterior of a thick-walled vessel ($r_i/t < 10$) measure only the lower outer hoop stress $\sigma_\theta(r_o)$ and cannot directly sense the steeper inner-bore hoop tension or compressive radial stress $\sigma_r(r_i) = -p$.
4. **Geometric $P$–$\Delta$ nonlinearity and weld-efficiency knockdowns:** High compressive thrust amplifies transverse beam deflection nonlinearly, and seam welds introduce residual stresses and microstructural heterogeneities excluded from ideal membrane equations.

All cylinder geometries, pressures, and combined loads here are synthetic instructional models and imply no ASME Boiler and Pressure Vessel Code qualification, pressure-vessel stamping, or hardware release.
