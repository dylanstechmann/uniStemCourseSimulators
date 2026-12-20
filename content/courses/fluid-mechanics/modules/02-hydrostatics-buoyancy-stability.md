# Hydrostatics, Manometry, Submerged-Surface Forces, and Metacentric Stability

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no marine classification, dam-safety licensing, or structural certification claims.

## 1. Hydrostatic Equilibrium and Manometry

In a fluid at rest (or undergoing rigid-body translation without relative shear), viscous stresses vanish identically and Newton's second law reduces to the static pressure gradient balance:
$$\nabla p = \rho \mathbf{g}.$$
Taking the $z$-axis vertically upward ($\mathbf{g} = -g\hat{\mathbf{k}}$), pressure depends solely on elevation: $dp/dz = -\rho g$. For an incompressible liquid of constant density $\rho$, integrating downward by depth $h = z_0 - z$ gives the hydrostatic distribution $p = p_0 + \rho g h$, independent of container shape (the hydrostatic paradox). For a compressible ideal gas ($p = \rho R T$) in an isothermal atmosphere at temperature $T_0$, separating variables yields exponential decay $p(z) = p_0 \exp\{-g z / (R T_0)\}$.

Manometers exploit connected fluid columns at equal elevation within a continuous static phase. Walking along a U-tube or differential manometer from station $1$ to station $2$ and adding $+\rho_i g \Delta h_i$ for downward steps and $-\rho_i g \Delta h_i$ for upward steps directly relates unknown pressure differences to measured meniscus deflections $\Delta h$. When measuring small pressure drops, inclining the gauge leg at angle $\theta$ to the horizontal amplifies meniscus travel $L = \Delta h / \sin\theta$ for higher reading resolution.

## 2. Submerged Planar Gates, Buoyancy, and Metacentric Stability

On a flat planar gate of area $A$ inclined at angle $\theta$ beneath a free liquid surface (atmospheric pressure canceling across front and back), the resultant hydrostatic force equals centroid gauge pressure times area, $F_R = \rho g h_c A$, acting below the centroid at slant center of pressure $y_{cp} = y_c + I_{xx,c}/(y_c A)$. For curved surfaces, horizontal force equals the force on the vertical projection and vertical force equals the weight of fluid above the surface.

Integrating hydrostatic pressure over any submerged volume $\forall_{\text{sub}}$ yields Archimedes' upward buoyant force $F_B = \rho_f g \forall_{\text{sub}}$ through the center of buoyancy $B$. Under a small roll angle $\delta\phi$, the waterplane second moment $I_0$ shifts $B$ laterally to intersect the centerline at metacenter $M$ with metacentric radius $BM = I_0/\forall_{\text{sub}}$ and metacentric height
$$GM = KB + BM - KG = \frac{I_0}{\forall_{\text{sub}}} - BG.$$
Static small-angle roll stability requires $GM > 0$, producing a restoring moment $W \cdot GM \sin(\delta\phi)$.

## 3. First-Principles Derivation

### A. Differential Hydrostatic Equilibrium and Stratified Atmospheres

Consider an infinitesimal fluid box of volume $d\forall = dx\,dy\,dz$ at rest, so all shear stresses vanish ($\tau_{ij} = 0$ for $i \neq j$) and Pascal's law ensures normal stress is isotropic ($\sigma_{ij} = -p\,\delta_{ij}$). Expanding pressure across opposite faces in each coordinate direction gives net surface force:
$$d\mathbf{F}_{\text{surf}} = \left(-\frac{\partial p}{\partial x}\hat{\mathbf{i}} - \frac{\partial p}{\partial y}\hat{\mathbf{j}} - \frac{\partial p}{\partial z}\hat{\mathbf{k}}\right)dx\,dy\,dz = -(\nabla p)\,d\forall.$$
Balancing this surface force against gravitational body force $d\mathbf{F}_{\text{body}} = \rho\mathbf{g}\,d\forall$ for zero acceleration ($\mathbf{a} = \mathbf{0}$) proves fundamental hydrostatic equilibrium:
$$\nabla p = \rho \mathbf{g}.$$
When $\mathbf{g} = -g\hat{\mathbf{k}}$, $\partial p / \partial x = \partial p / \partial y = 0$ (isobars are horizontal planes) and $dp/dz = -\rho g$. Substituting the ideal gas law $\rho = p/(RT)$ into $dp/dz = -\rho g$ for a troposphere with constant linear temperature lapse rate $T(z) = T_0 - \Lambda z$ yields:
$$\frac{dp}{p} = -\frac{g}{R(T_0 - \Lambda z)}\,dz \implies \frac{p(z)}{p_0} = \left(1 - \frac{\Lambda z}{T_0}\right)^{\frac{g}{R\Lambda}}.$$
Taking L'Hôpital's limit as $\Lambda \to 0$ recovers the isothermal exponential atmosphere $p(z) = p_0 \exp\{-g z / (R T_0)\}$.

### B. Submerged Planar Gate Center-of-Pressure Proof via Parallel-Axis Theorem

Let $O$ lie on the intersection line between the extended plane of an inclined gate and the free liquid surface, with $x$ along the horizontal intersection line and $y$ down the incline at angle $\theta$. Atmospheric pressure cancels identically across the front and back of the gate, leaving differential gauge force $dF = \rho g (y\sin\theta)\,dA$. Integrating over the wetted area $A$ gives:
$$F_R = \rho g \sin\theta \int_A y\,dA = \rho g \sin\theta\,(y_c A) = p_c A,$$
by definition of the area centroid $y_c = \frac{1}{A}\int_A y\,dA$. Equating the moment of the resultant force $y_{cp} F_R$ about the $x$-axis through $O$ to the integrated distributed pressure moment yields:
$$y_{cp} F_R = \int_A y\,dF = \rho g \sin\theta \int_A y^2\,dA = \rho g \sin\theta\,I_{xx,O}.$$
Applying the parallel-axis theorem $I_{xx,O} = I_{xx,c} + y_c^2 A$ (where $I_{xx,c} = \int_A (y - y_c)^2\,dA$) and dividing by $F_R = \rho g \sin\theta\,y_c A$ proves:
$$y_{cp} = \frac{I_{xx,c} + y_c^2 A}{y_c A} = y_c + \frac{I_{xx,c}}{y_c A}.$$
An identical moment balance about the $y$-axis gives the lateral center-of-pressure coordinate $x_{cp} = x_c + I_{xy,c}/(y_c A)$, which simplifies to $x_{cp} = x_c$ whenever the gate possesses a vertical axis of symmetry ($I_{xy,c} = 0$).

### C. Gauss-Divergence Proof of Archimedes' Principle and Metacentric Height $GM$

For any body occupying submerged volume $\forall_{\text{sub}}$ with closed boundary surface $S$ (if floating, closing $S$ along the atmospheric waterplane adds zero net gauge pressure force), the total pressure force exerted by the surrounding static fluid is:
$$\mathbf{F}_B = -\oint_S p_g\,\hat{\mathbf{n}}\,dA = -\iiint_{\forall_{\text{sub}}} \nabla p_g\,d\forall = -\iiint_{\forall_{\text{sub}}} \rho_f \mathbf{g}\,d\forall = +\rho_f g \forall_{\text{sub}}\,\hat{\mathbf{k}},$$
by the Gauss divergence theorem and $\nabla p_g = \rho_f \mathbf{g}$. Taking moments about any reference origin shows $\mathbf{M}_B = -\oint_S (\mathbf{r} \times p_g\hat{\mathbf{n}})\,dA = \iiint_{\forall_{\text{sub}}} \mathbf{r} \times (-\rho_f \mathbf{g})\,d\forall = \mathbf{r}_B \times \mathbf{F}_B$, proving that $\mathbf{F}_B$ acts strictly through the displaced-volume centroid $B$.

Now heel a symmetric floating hull by an infinitesimal roll angle $\delta\phi$ about the longitudinal centerline $y_{\text{axis}}$ while holding displaced volume $\forall_{\text{sub}}$ constant (so the roll axis passes through the waterplane centroid). At transverse coordinate $x$ across the waterplane area $A_{\text{wp}}$, a submerged wedge strip of height $\delta z = x\,\delta\phi$ and area $dA$ adds local buoyant force $dF_w = \rho_f g (x\,\delta\phi)\,dA$ on the immersed side ($x > 0$) and removes the mirror wedge on the emerged side ($x < 0$). The total transverse buoyant moment shift relative to $B$ is:
$$\Delta M_B = \iint_{A_{\text{wp}}} x\,(\rho_f g x\,\delta\phi)\,dA = \rho_f g\,\delta\phi \iint_{A_{\text{wp}}} x^2\,dA = \rho_f g\,I_0\,\delta\phi.$$
Equivalently, shifting the buoyant force $F_B = \rho_f g \forall_{\text{sub}}$ laterally by distance $BB'$ creates moment $F_B \cdot BB'$. Equating both expressions yields $BB' = \frac{I_0}{\forall_{\text{sub}}}\,\delta\phi$. From the small-angle triangle $B M B'$, $BB' = BM\,\delta\phi$, proving:
$$BM = \frac{I_0}{\forall_{\text{sub}}}, \qquad GM = BM - BG = \frac{I_0}{\forall_{\text{sub}}} - BG.$$
The small-angle restoring moment is therefore $M_{\text{rest}} = W\,GM\,\delta\phi$, requiring $GM > 0$ for static roll stability.

## 4. Quantitative Scaling & Regime Comparison

| Hydrostatic Configuration | Governing Geometric / Physical Parameter | Analytical Formula | Stability / Validity Limit |
| --- | --- | --- | --- |
| Incompressible liquid column | Constant $\rho$, depth $h$ | $p = p_0 + \rho g h$ | Fails if density stratifies or $\rho g h / K_T \gtrsim 0.01$ |
| Stratified ideal-gas column | Scale height $H_s = R T_0 / g$ ($\approx 8.5\text{ km}$ air) | $p/p_0 = (1 - \Lambda z/T_0)^{g/(R\Lambda)}$ | Assumes ideal gas and steady thermal lapse $\Lambda$ |
| Inclined submerged planar gate | Centroid slant $y_c$, $I_{xx,c}$ | $F_R = \rho g h_c A$, $y_{cp} = y_c + I_{xx,c}/(y_c A)$ | Valid for uniform $\rho$ and matching dry-side $p_{\text{atm}}$ |
| Submerged neutrally buoyant body | Zero waterplane ($I_0 = 0$) | $GM = -BG = KB - KG$ | Stable solely if $B$ sits strictly above $G$ ($KB > KG$) |
| Floating surface hull | Waterplane inertia $I_0$, draft $T$ | $GM = KB + I_0/\forall_{\text{sub}} - KG$ | Linear $BM$ holds only for small heel ($\delta\phi \lesssim 10^\circ$) |

## 5. Worked Example: Vertical Rectangular Gate

Consider a vertical ($\theta = 90^\circ$) rectangular sluice gate of width $b = 2.00\text{ m}$ and height $L = 3.00\text{ m}$ holding water ($\rho = 1000\text{ kg/m}^3$) with its top edge submerged $1.00\text{ m}$ below the free surface:
1. **Centroid depth and area:** $A = 2.00 \times 3.00 = 6.00\text{ m}^2$, and $y_c = h_c = 1.00 + 3.00 / 2 = 2.50\text{ m}$.
2. **Resultant force:**
   $$F_R = 1000 \times 9.81 \times 2.50 \times 6.00 = 147{,}150\text{ N} = 147.15\text{ kN}.$$
3. **Center of pressure offset:** $I_{xx,c} = \frac{b L^3}{12} = \frac{2.00 \times 3.00^3}{12} = 4.50\text{ m}^4$, so
   $$y_{cp} - y_c = \frac{4.50}{2.50 \times 6.00} = 0.300\text{ m}, \qquad y_{cp} = 2.800\text{ m}.$$

## 6. Model Breakdown & Experimental Confounders

1. **Free-surface liquid sloshing inside partially filled tanks:** Unbaffled internal liquid cargo shifts toward the low side during roll, reducing effective metacentric height by a free-surface correction $\Delta GM_{\text{fs}} = -\sum \frac{\rho_{\text{tank}} I_{\text{tank}}}{\rho_f \forall_{\text{sub}}}$, which can drive a nominally stable hull ($GM_0 > 0$) to capsize.
2. **Large-angle hull nonlinearity:** Once deck edges submerge or bilges emerge at large heel angles ($\phi > 15^\circ$), the waterplane shape changes discontinuously and full righting-arm ($GZ$) curves replace linear $GM\sin\phi$.
3. **Thermal or salinity stratification:** In deep reservoirs or estuaries, vertical density gradients $\rho(z)$ invalidate constant-$\rho$ gate integrals and require piecewise or numerical integration of $\int \rho(z) g\,dz$.
4. **Manometer capillarity and fluid inertia:** Narrow glass manometer legs ($D \lesssim 4\text{ mm}$) introduce meniscus capillary bias unless identical bore diameters cancel both legs, while unsteady pressure pulsations excite liquid-column oscillations at natural frequency $\omega_n = \sqrt{2g/L_{\text{col}}}$.

All geometries and calculations here are synthetic teaching models and provide no marine classification, spillway/dam safety licensing, ASME vessel certification, or structural design approval.
