# Load Paths, Combined Stress States, Principal Stresses, and Stress Concentration

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no Professional Engineer (PE) stamp, code-certification claim, or operational manufacturing recipe.

## 1. Tracing Load Paths and Superposing Internal Stress Components

Every mechanical component transmits externally applied forces and moments from an input interface (such as a gear mesh, pulley, or actuator lug) through a continuous load path into reacting bearings, pins, or housing mounts. Design analysis begins by isolating sub-bodies with unambiguous free-body diagrams, computing internal resultants $(F_x, V_y, V_z, T_x, M_y, M_z)$ as functions of axial coordinate, and identifying candidate critical cross sections where internal loads peak or geometry changes abruptly.

For linear-elastic isotropic members obeying small-strain kinematics, stresses from simultaneous loadings superpose algebraically at the same material point $(x, y, z)$. On the outer surface of a circular shaft of outer diameter $d_o$ and inner diameter $d_i$ (with $d_i = 0$ for a solid bar), the cross-sectional area is $A = \frac{\pi}{4}(d_o^2 - d_i^2)$, the area second moment is $I = \frac{\pi}{64}(d_o^4 - d_i^4)$, and the polar second moment is $J = 2I$. At the critical fiber where bending tension aligns with axial tension ($y = d_o/2$):

$$\sigma_x = \frac{F_x}{A} + \frac{M y}{I}, \qquad \tau_{xy} = \frac{T r}{J}, \qquad \sigma_y = 0.$$

Notice why transverse shear $V Q / (I b)$ vanishes at the outer fiber where bending stress $\sigma_x$ is maximum, whereas transverse shear peaks at the neutral axis where bending stress is zero. A careful designer checks both locations rather than assuming a single point governs every cross section, especially in short stubby beams where $V$ is large relative to $M/d$.

## 2. Plane-Stress Transformation, Mohr's Circle, and 3D Principal Stresses

Because isotropic ductile yielding and brittle fracture depend on invariants of the stress tensor rather than the arbitrary $x$–$y$ coordinate axes, we rotate the plane-stress state $(\sigma_x, \sigma_y, \tau_{xy})$ to find the principal normal stresses $\sigma_1 \ge \sigma_2$ and the in-plane maximum shear stress $\tau_{\max,\text{in-plane}}$:

$$\sigma_{\text{avg}} = \frac{\sigma_x + \sigma_y}{2}, \qquad R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}, \qquad \sigma_{1,2} = \sigma_{\text{avg}} \pm R.$$

The principal orientation $\theta_p$ satisfies $\tan(2\theta_p) = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}$, while the planes of maximum in-plane shear lie $45^\circ$ away from the principal planes and carry normal stress $\sigma_{\text{avg}}$. Crucially, every free surface has a third principal stress $\sigma_3 = 0$ perpendicular to the surface! When $\sigma_1$ and $\sigma_2$ share the same sign (for example, $\sigma_1 = +120\text{ MPa}$ and $\sigma_2 = +40\text{ MPa}$ on a pressurized vessel wall), the **absolute maximum shear stress** across all 3D planes is governed by $\tau_{\text{abs,max}} = \frac{\sigma_{\max} - \sigma_{\min}}{2} = \frac{120 - 0}{2} = 60\text{ MPa}$, exceeding the in-plane radius $R = 40\text{ MPa}$.

## 3. Geometric Stress Concentration ($K_t$) at Discontinuities

Fillets, keyways, transverse oil holes, and retaining-ring grooves disturb smooth stress trajectories, elevating local elastic stress above the nominal net-section value $\sigma_{\text{nom}}$. The theoretical geometric stress concentration factor is defined purely by elastic geometry:

$$K_t = \frac{\sigma_{\max}}{\sigma_{\text{nom}}}, \qquad K_{ts} = \frac{\tau_{\max}}{\tau_{\text{nom}}}.$$

Two modeling subtleties matter in practice: first, always confirm whether a chart defines $\sigma_{\text{nom}}$ using the *reduced* net section (smaller diameter $d$, or gross width minus hole diameter $w - d_h$) rather than the gross section; second, under static loading of ductile metals, localized yielding at a sharp notch root redistributes stress plastically, whereas under brittle fracture or cyclic fatigue, $K_t$ (or notch-sensitivity-adjusted $K_f$) directly threatens survival.

## 4. Worked Example: Combined Shaft Stress State

Consider a synthetic solid steel shaft of diameter $d = 40.0\text{ mm}$ ($A = 1256.6\text{ mm}^2$, $I = 1.2566 \times 10^5\text{ mm}^4$, $J = 2.5133 \times 10^5\text{ mm}^4$) carrying axial tension $F_x = 30.0\text{ kN}$, bending moment $M = 600\text{ N}\cdot\text{m}$, and torque $T = 700\text{ N}\cdot\text{m}$:

1. **Nominal stress components at top tensile fiber ($r = 20.0\text{ mm}$):**
   $$\sigma_x = \frac{30{,}000}{1256.6} + \frac{600{,}000 \times 20.0}{1.2566 \times 10^5} = 23.87 + 95.49 = 119.37\text{ MPa}, \qquad \tau_{xy} = \frac{700{,}000 \times 20.0}{2.5133 \times 10^5} = 55.70\text{ MPa}.$$
2. **Mohr's circle center and radius ($\sigma_y = 0$):**
   $$\sigma_{\text{avg}} = \frac{119.37 + 0}{2} = 59.68\text{ MPa}, \qquad R = \sqrt{59.68^2 + 55.70^2} = 81.66\text{ MPa}.$$
3. **Principal stresses:** $\sigma_1 = 59.68 + 81.66 = 141.3\text{ MPa}$ and $\sigma_2 = 59.68 - 81.66 = -21.98\text{ MPa}$. Because $\sigma_1 > 0 > \sigma_2$ and $\sigma_3 = 0$, $\tau_{\text{abs,max}} = (\sigma_1 - \sigma_2)/2 = 81.66\text{ MPa}$.

## 5. Model Assumptions and Scope Boundaries

Elementary superposition assumes linear elasticity, small deflections (no $P$–$\Delta$ buckling amplification), Saint-Venant distance away from concentrated clamps, and isotropic homogeneous properties. All component loads and geometries are synthetic pedagogical constructs; this reading provides no Professional Engineer (PE) sign-off, ASME/ISO code compliance verification, or operational fabrication authorization.
