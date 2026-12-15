# Kinematic Coupling, Exact Constraint, and Precision Actuator Sizing

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Exact Constraint Theory and Maxwell Three-Vee Couplings

A rigid body in three-dimensional space possesses six degrees of freedom (three translations $x, y, z$ and three rotations $\theta_x, \theta_y, \theta_z$). Under Maxwell's exact-constraint principle, supporting a removable biomedical optical cartridge or microfluidic stage at exactly $C = 6$ independent point contacts locks all six degrees of freedom without geometric overconstraint, thermal binding, or parasitic assembly distortion:

$$\text{DOF} = 6 - C.$$

When $C > 6$, manufacturing tolerances force parts to elastically deform to close redundant contacts, degrading repeatability. A symmetric three-ball Maxwell kinematic coupling places three hemispherical balls spaced at $120^\circ$ into three radial $90^\circ$ vee-grooves (groove walls inclined at $\theta = 45^\circ$ from horizontal). Under a centered axial preload $P_{\text{pre}}$, vertical equilibrium across the $6$ symmetric contact points requires:

$$6\,F_n\sin 45^\circ = P_{\text{pre}} \implies F_n = \frac{P_{\text{pre}}}{3\sqrt{2}}.$$

## 2. Hertzian Contact Stress and Elastic Deflection

Each ball-on-flat vee contact behaves locally as a sphere of radius $R$ pressing against a flat plane ($R_2 \to \infty$, so $R_{\text{eff}} = R$). Defining the combined contact modulus $E^*$:

$$\frac{1}{E^*} = \frac{1 - \nu_1^2}{E_1} + \frac{1 - \nu_2^2}{E_2},$$

classical Hertzian contact mechanics gives the circular contact patch radius $a$, peak compressive stress $\sigma_{\max}$, and normal approach deflection $\delta$:

$$a = \left(\frac{3\,F_n\,R_{\text{eff}}}{4\,E^*}\right)^{1/3}, \qquad \sigma_{\max} = \frac{3\,F_n}{2\pi a^2} = \frac{1}{\pi}\left(\frac{6\,F_n\,E^{*2}}{R_{\text{eff}}^2}\right)^{1/3}, \qquad \delta = \left(\frac{9\,F_n^2}{16\,R_{\text{eff}}\,E^{*2}}\right)^{1/3}.$$

Notice the weak cube-root scaling $\sigma_{\max} \propto F_n^{1/3} R_{\text{eff}}^{-2/3}$: doubling ball radius reduces peak compressive stress by $2^{-2/3} \approx 0.630$, making larger coupling spheres highly effective at preventing brinelling indentation in aluminum or polymer housings.

## 3. Precision Lead-Screw and Flexure Actuator Sizing

Linear sample stages and syringe pumps convert rotary motor torque into axial thrust $F_{\text{ax}}$ through a screw of lead $p$ (meters per revolution) and mechanical efficiency $\eta$. Balancing steady work per revolution ($2\pi T_{\text{steady}}\eta = F_{\text{ax}} p$) plus dynamic rotational acceleration $J_{\text{tot}}\alpha$ yields required motor torque:

$$T_{\text{req}} = \frac{F_{\text{ax}}\,p}{2\pi\,\eta} + J_{\text{tot}}\,\alpha.$$

To avoid backlash and stick-slip friction in sub-micron stages, designers frequently replace rolling bearings with monolithic parallel-leaf flexures. For $N_b$ identical rectangular blades of length $L$, thickness $t$, width $b$, and modulus $E$ guided at both ends, translational stiffness scales cubically with thickness:

$$k_{\text{flex}} = N_b\,\frac{E\,b\,t^3}{L^3}.$$

## 4. Worked Example: Three-Ball Maxwell Coupling Contact Analysis

Suppose a removable optical sensor head uses a three-ball $45^\circ$ Maxwell kinematic coupling with hardened steel balls ($R = 6.0\text{ mm}$, $E = 210\text{ GPa}$, $\nu = 0.30$) mating against hardened steel vee flats under centered axial preload $P_{\text{pre}} = 180\text{ N}$:

1. **Normal force per contact:** $F_n = \frac{180}{3\sqrt{2}} = 42.426\text{ N}$.
2. **Combined modulus:** $\frac{1}{E^*} = \frac{2(1 - 0.30^2)}{210 \times 10^9} \implies E^* = \frac{210}{1.82} = 115.38\text{ GPa}$.
3. **Peak Hertzian stress and normal deflection:**
   $$\sigma_{\max} = \frac{1}{\pi}\left(\frac{6(42.426)(1.1538 \times 10^{11})^2}{(0.0060)^2}\right)^{1/3} = 1791\text{ MPa},$$
   $$\delta = \left(\frac{9(42.426)^2}{16(0.0060)(1.1538 \times 10^{11})^2}\right)^{1/3} = 3.24\ \mu\text{m}.$$

## 5. Model Assumptions and Scope Boundaries

Hertzian equations assume linear-elastic, frictionless, non-conforming half-spaces with contact patch $a \ll R$ and no plastic yielding. Lead-screw efficiency $\eta$ must be bounded conservatively for start-stop static friction conditions. These structural sizing equations apply purely to benchtop instrument mechanisms and carry no clinical certification or sterilization validation claims.
