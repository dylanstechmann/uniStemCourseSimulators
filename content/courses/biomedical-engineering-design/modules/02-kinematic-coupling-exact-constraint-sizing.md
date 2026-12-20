# Kinematic Coupling, Exact Constraint, and Precision Actuator Sizing

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Exact Constraint Theory and Maxwell Three-Vee Couplings

Removable optical assay cartridges, interchangeable microscope objectives, and modular microfluidic manifolds must seat repeatedly to sub-micron precision without manual realignment. A rigid body in three-dimensional Euclidean space possesses six independent degrees of freedom: three translations $(x, y, z)$ and three rotations $(\theta_x, \theta_y, \theta_z)$. Under **Maxwell's exact-constraint principle**, constraining a body with exactly $C = 6$ linearly independent point-contact normals locks every rigid-body motion without geometric overconstraint, parasitic bending, or thermal binding:

$$\text{DOF} = 6 - C.$$

When $C < 6$, the cartridge remains underconstrained and free to drift along the unconstrained screw axes; when $C > 6$, inevitable machining tolerances force the structure to deform elastically to close redundant contacts, turning temperature gradients and clamping-force variations into non-repeatable positional shifts.

A symmetric **Maxwell three-vee kinematic coupling** places three spherical balls (radius $R$) spaced at $120^\circ$ intervals around a coupling pitch circle into three radial $90^\circ$ vee-grooves whose flat walls incline at angle $\theta = 45^\circ$ from the horizontal plane. Each ball contacts two groove flats, yielding $3 \times 2 = 6$ point contacts. Under a centered axial preload $P_{\text{pre}}$ directed normal to the coupling plane, vertical force equilibrium across the six identical contact normals gives:

$$6\,F_n \sin 45^\circ = P_{\text{pre}} \implies F_n = \frac{P_{\text{pre}}}{6 \cdot (\sqrt{2}/2)} = \frac{P_{\text{pre}}}{3\sqrt{2}}.$$

Because the three vee-grooves point radially toward the coupling centroid, uniform isotropic thermal expansion slides all three balls symmetrically outward along the groove bisectors, leaving the centroid invariant—a major advantage over asymmetric Kelvin cone-vee-flat couplings when ambient temperature drifts.

## 2. First-Principles Derivation: Constraint Counting, Hertzian Contact Mechanics, and Repeatability

### 2.1 Exact-Constraint Independence and Screw-Axis Non-Degeneracy

Counting $C = 6$ point contacts is necessary but *not* sufficient for exact constraint; the six unit contact-normal wrenches must span the six-dimensional force-moment space $\mathbb{R}^6$. Writing the $i$-th point contact at position $\mathbf{r}_i$ with inward unit normal $\hat{\mathbf{n}}_i$, static equilibrium against an arbitrary external wrench $(\mathbf{F}_{\text{ext}}, \mathbf{M}_{\text{ext}})^T$ requires:

$$\mathbf{W}\,\mathbf{f}_n = \begin{bmatrix} \hat{\mathbf{n}}_1 & \cdots & \hat{\mathbf{n}}_6 \\ \mathbf{r}_1 \times \hat{\mathbf{n}}_1 & \cdots & \mathbf{r}_6 \times \hat{\mathbf{n}}_6 \end{bmatrix} \begin{bmatrix} F_{n1} \\ \vdots \\ F_{n6} \end{bmatrix} = -\begin{bmatrix} \mathbf{F}_{\text{ext}} \\ \mathbf{M}_{\text{ext}} \end{bmatrix}.$$

The coupling is strictly exact-constrained if and only if the $6 \times 6$ **constraint wrench matrix** $\mathbf{W}$ has full rank ($\det \mathbf{W} \neq 0$) and every unilateral contact stays in compression ($F_{ni} > 0$). If all six normals are parallel, coplanar, or intersect a common spatial line, $\det \mathbf{W} = 0$ and the mechanism suffers an instantaneous mobility despite having $C = 6$ contacts. For a Maxwell coupling with ball centers at radius $R_c$ and groove half-angles $\alpha = 45^\circ$, orienting the grooves radially ensures the three pairs of contact planes form an equilateral triangle of tangent lines (never converging on a single line except when groove walls are purely vertical), maximizing rotational stiffness and keeping $\mathbf{W}$ well conditioned.

### 2.2 Hertzian Sphere-on-Plane Contact Radius, Peak Pressure, and Normal Stiffness

Because exact constraint concentrates the entire preload onto six nominal points, local elastic deformation governs both coupling stiffness and surface durability. Consider a sphere of radius $R_1$ pressed against a second sphere of radius $R_2$ (with $R_2 \to \infty$ for a flat vee-groove wall, giving effective curvature radius $R^* = \left(R_1^{-1} + R_2^{-1}\right)^{-1} = R_1$). Defining the **combined contact modulus** $E^*$ from the two materials' Young's moduli $E_1, E_2$ and Poisson ratios $\nu_1, \nu_2$:

$$\frac{1}{E^*} = \frac{1 - \nu_1^2}{E_1} + \frac{1 - \nu_2^2}{E_2}.$$

Inside a small circular contact patch of radius $a \ll R^*$, the undeformed vertical gap between a sphere and a flat plane is parabolic, $z(r) \approx r^2 / (2 R^*)$. Under normal approach $\delta$, elastic compatibility inside $r \le a$ requires the combined normal surface displacements $w_1(r) + w_2(r)$ to satisfy:

$$w_1(r) + w_2(r) = \delta - \frac{r^2}{2 R^*}.$$

Hertz solved the Boussinesq elastic half-space integral equation by showing that a **semi-ellipsoidal normal pressure distribution** $p(r) = p_0\sqrt{1 - (r/a)^2}$ produces an exact quadratic surface displacement inside $r \le a$:

$$w_1(r) + w_2(r) = \frac{\pi\,p_0}{4\,E^*\,a}\left(2 a^2 - r^2\right).$$

Equating coefficients of $r^0$ and $r^2$ between the geometric compatibility condition and the Boussinesq displacement field yields two exact algebraic identities simultaneously:

$$\delta = \frac{\pi\,a\,p_0}{2\,E^*}, \qquad \frac{1}{2 R^*} = \frac{\pi\,p_0}{4\,E^*\,a} \implies p_0 = \frac{2\,E^*\,a}{\pi\,R^*}, \qquad \delta = \frac{a^2}{R^*}.$$

Integrating the pressure distribution over the circular patch relates $p_0$ and $a$ to the normal contact load $F_n$:

$$F_n = \int_0^a p_0\sqrt{1 - \frac{r^2}{a^2}}\,2\pi r\,dr = \frac{2}{3}\pi a^2 p_0 \implies p_0 = \sigma_{\max} = \frac{3\,F_n}{2\pi a^2}.$$

Substituting $p_0 = \frac{2 E^* a}{\pi R^*}$ into $F_n = \frac{2}{3}\pi a^2 p_0 = \frac{4}{3} E^* a^3 / R^*$ and solving for $a$, $p_0$, and $\delta$ establishes the complete **Hertzian sphere-on-plane relations**:

$$a = \left(\frac{3\,F_n\,R^*}{4\,E^*}\right)^{1/3}, \qquad p_0 = \sigma_{\max} = \frac{1}{\pi}\left(\frac{6\,F_n\,E^{*2}}{R^{*2}}\right)^{1/3}, \qquad \delta = \frac{a^2}{R^*} = \left(\frac{9\,F_n^2}{16\,R^*\,E^{*2}}\right)^{1/3}.$$

Differentiating $F_n = \frac{4}{3} E^* \sqrt{R^*}\,\delta^{3/2}$ with respect to $\delta$ yields the nonlinear **tangent normal contact stiffness** $k_n$:

$$k_n = \frac{dF_n}{d\delta} = 2\,E^*\sqrt{R^*\,\delta} = 2\,E^*\,a = \left(6\,E^{*2}\,R^*\,F_n\right)^{1/3}.$$

Crucially, $k_n \propto F_n^{1/3}$ vanishes as $F_n \to 0$: an unpreloaded kinematic coupling has zero initial stiffness, which explains why adequate axial preload is mandatory to resist vibration and external operational loads without unseating. Furthermore, the maximum subsurface von Mises / shear stress occurs at depth $z \approx 0.48\,a$ beneath the contact center with $\tau_{\max} \approx 0.31\,p_0$, so ductile onset of yielding (brinelling) occurs around $p_0 \approx 1.6\,\sigma_y$, requiring hardened tool steel, silicon nitride ceramic, or tungsten carbide inserts when preloads are high.

### 2.3 Kinematic-Coupling Repeatability, Lead-Screw Torque, and Flexure Beam Stiffness

During repeated seating, Coulomb friction coefficient $\mu_f$ along the groove faces resists tangential micro-slip as balls settle into their equilibrium troughs, producing a hysteresis deadband force $\Delta F_{\text{fric}} \sim \mu_f F_n$. Dividing this friction uncertainty by the Mindlin tangential contact stiffness $k_t \approx \frac{4 G^* a}{2 - \nu} \sim 0.8\,k_n$ yields an order-of-magnitude **repeatability error scale**:

$$\delta_{\text{rep}} \sim \frac{\mu_f\,F_n}{k_n} \propto \frac{\mu_f\,F_n^{2/3}}{E^{*2/3}\,R^{*1/3}}.$$

This scaling uncovers a central Slocum precision-design trade-off: raising preload $F_n$ increases coupling stiffness ($k_n \propto F_n^{1/3}$), yet *degrades* friction-limited repeatability as $F_n^{2/3}$ unless friction $\mu_f$ is minimized through polished ceramic-on-carbide surfaces, dry film lubricants, or dithered seating.

To drive linear optical or syringe stages with controlled axial force $F_{\text{ax}}$, rotary lead screws of lead $p$ ($\text{m/rev}$) and mechanical efficiency $\eta$ satisfy energy balance per revolution ($2\pi T_{\text{steady}}\eta = F_{\text{ax}} p$) plus inertial acceleration $J_{\text{tot}}\alpha$:

$$T_{\text{req}} = \frac{F_{\text{ax}}\,p}{2\pi\,\eta} + J_{\text{tot}}\,\alpha.$$

For sub-micron stages where sliding friction and backlash are unacceptable, monolithic **parallel-leaf flexures** guide motion purely by elastic bending. Modeling a single rectangular blade (length $L$, width $b$, thickness $t$, area moment $I = b t^3 / 12$) under fixed-guided boundary conditions ($v(0) = v'(0) = 0$ and $v'(L) = 0$) gives an antisymmetric bending moment $M(x) = F(L/2 - x)$. Integrating $EI v''(x) = M(x)$ twice yields tip deflection $v(L) = F L^3 / (12 E I) = F L^3 / (E b t^3)$, so $N_b$ parallel blades provide translational stiffness:

$$k_{\text{flex}} = N_b\,\frac{12\,E\,I}{L^3} = N_b\,\frac{E\,b\,t^3}{L^3}.$$

## 3. Quantitative Scaling & Regime Comparison Table

| Mechanism / Contact Regime | Key Scaling Exponent | Governing Equation | Design Validity Limit | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| Hertzian contact stress | $p_0 \propto F_n^{1/3} R^{*-2/3} E^{*2/3}$ | $p_0 = \frac{1}{\pi}\left(6 F_n E^{*2}/R^{*2}\right)^{1/3}$ | $a \ll R^*$; $p_0 < 1.6\,\sigma_y$ | Subsurface shear brinelling permanently indents vee grooves |
| Hertzian normal stiffness | $k_n \propto F_n^{1/3} R^{*1/3} E^{*2/3}$ | $k_n = 2 E^* a = (6 E^{*2} R^* F_n)^{1/3}$ | Unilateral compression ($F_n > 0$) | Preload lift-off under external moment causes gross tilt error |
| Kinematic repeatability | $\delta_{\text{rep}} \propto \mu_f F_n^{2/3} E^{*-2/3} R^{*-1/3}$ | $\delta_{\text{rep}} \sim \mu_f F_n / k_n$ | Non-galling smooth surfaces ($\mu_f \lesssim 0.2$) | High friction or excessive preload traps seating hysteresis |
| Precision lead-screw drive | $T_{\text{steady}} \propto F_{\text{ax}} p / \eta$ | $T_{\text{req}} = F_{\text{ax}} p / (2\pi\eta) + J_{\text{tot}}\alpha$ | Self-locking when $\tan\lambda < \mu_{\text{th}}$ | Stick-slip stiction at start-up or low-efficiency galling |
| Parallel-leaf flexure | $k_{\text{flex}} \propto t^3 / L^3$ | $k_{\text{flex}} = N_b E b t^3 / L^3$ | Small stroke ($\delta \ll L$); $\sigma_{\max} < \sigma_y / n_s$ | Parasitic shortening arc ($\Delta y \approx 0.6\,\delta^2/L$) or fatigue |

## 4. Worked Example: Three-Ball Maxwell Coupling Contact and Stiffness Audit

Evaluate a removable optical fluorescence cartridge seated on a symmetric three-ball $45^\circ$ Maxwell kinematic coupling with hardened steel spheres ($R = 6.00\text{ mm}$, $E = 210\text{ GPa}$, $\nu = 0.30$) mating against flat hardened steel vee grooves under centered axial preload $P_{\text{pre}} = 180\text{ N}$:

1. **Normal force per contact point:**
   $$F_n = \frac{P_{\text{pre}}}{3\sqrt{2}} = \frac{180}{3\sqrt{2}} = 42.43\text{ N}.$$
2. **Combined contact modulus $E^*$:**
   $$\frac{1}{E^*} = \frac{2\left(1 - 0.30^2\right)}{210 \times 10^9} = \frac{1.82}{210 \times 10^9} \implies E^* = 115.4\text{ GPa}.$$
3. **Contact patch radius $a$, peak Hertzian stress $p_0$, deflection $\delta$, and local normal stiffness $k_n$:**
   $$a = \left(\frac{3(42.426)(0.0060)}{4(1.1538 \times 10^{11})}\right)^{1/3} = 1.183 \times 10^{-4}\text{ m} = 118.3\ \mu\text{m},$$
   $$p_0 = \sigma_{\max} = \frac{3(42.426)}{2\pi(1.1828 \times 10^{-4})^2} = 1448\text{ MPa}, \qquad \delta = \frac{a^2}{R} = \frac{(1.1828 \times 10^{-4})^2}{0.0060} = 2.332\ \mu\text{m},$$
   $$k_n = 2\,E^*\,a = 2(1.1538 \times 10^{11})(1.1828 \times 10^{-4}) = 27.29 \times 10^6\text{ N/m} = 27.29\text{ N}/\mu\text{m}.$$
   Notice that $a / R = 0.0197 \ll 1$, validating the non-conforming half-space assumption, while $p_0 = 1448\text{ MPa}$ remains safely below the brinelling limit for HRC-60 hardened bearing steel ($\sigma_y \approx 1600\text{ MPa}$, yielding $1.6\sigma_y \approx 2560\text{ MPa}$) but would severely indent soft aluminum grooves ($\sigma_y \approx 275\text{ MPa}$).

## 5. Model Breakdown & Engineering Confounders

1. **Elastoplastic brinelling and wear fretting:** Once $p_0$ exceeds $\sim 1.6\,\sigma_y$, subsurface plastic flow forms permanent dimples in the vee flats; under repeated vibration, fretting corrosion generates oxide debris that elevates $\mu_f$ and degrades repeatability by an order of magnitude.
2. **Surface roughness and real contact area:** Hertzian equations assume atomically smooth spheres; machined roughness peaks (asperities) carry localized pressures higher than $p_0$ and soften initial normal stiffness $k_n$ at low preloads.
3. **Coupling-body structural compliance:** Total stage stiffness is the *series* combination of Hertzian contact stiffness $k_n$ and supporting housing bending stiffness $k_{\text{frame}}$ ($1/k_{\text{eff}} = 1/k_{\text{contacts}} + 1/k_{\text{frame}}$); thin polymer cartridge housings often dominate deflection long before the steel balls deform.
4. **Flexure stress stiffening and buckling:** At large displacements ($\delta / t > 1$), axial tension induced by fixed-guided arc shortening stiffens a parallel-leaf flexure nonlinearly, while compressive axial loads reduce $k_{\text{flex}}$ toward Euler buckling instability.

All structural sizing equations in this module apply exclusively to synthetic benchtop instrument mechanisms and carry no clinical certification, implantable bearing approval, or sterilization qualification claims.
