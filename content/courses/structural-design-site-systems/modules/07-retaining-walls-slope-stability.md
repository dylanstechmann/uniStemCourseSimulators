# Retaining Wall Lateral Earth Pressures and Slope Stability

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or geotechnical field sign-off.

## 1. Rankine and Coulomb Lateral Earth Pressures

Retaining walls resist lateral soil thrust generated as backfill yields slightly away from the stem (active state) or moves into the soil mass (passive state). For a frictionless vertical wall retaining horizontal cohesionless backfill ($\phi'$, $c' = 0$), Rankine conjugate stress ratios give active and passive lateral earth pressure coefficients:

$$K_a = \tan^2\left(45^\circ - \frac{\phi'}{2}\right) < 1, \qquad K_p = \tan^2\left(45^\circ + \frac{\phi'}{2}\right) = \frac{1}{K_a} > 1.$$

When wall-backfill interface friction $\delta > 0$ acts upward on the active soil wedge, Coulomb wedge equilibrium tilts the resultant thrust and slightly lowers $K_a$ below the frictionless Rankine value. In cohesive backfill ($c' > 0$), Rankine active pressure drops by $2 c' \sqrt{K_a}$, creating a theoretical tensile zone down to crack depth $z_c = 2 c' / (\gamma\sqrt{K_a})$ where soil tension vanishes and vertical tension cracks can admit surface water.

Uniform surface surcharge $q_s$ adds constant horizontal effective stress $K_a q_s$ over full height $H$. Crucially, if drainage clogs and groundwater rises to depth $z_w < H$, buoyant effective weight $\gamma' = \gamma_{\text{sat}} - \gamma_w$ governs soil stress below $z_w$ while hydrostatic pore pressure $u(z) = \gamma_w (z - z_w)$ acts at full unit coefficient $K_w = 1.0$, roughly doubling total lateral thrust and driving wall instability. Perforated weepholes and free-draining granular backfill exist precisely to preserve drained conditions.

## 2. Cantilever Retaining Wall Stability and Infinite-Slope Safety

External stability of a gravity or cantilever retaining wall requires checking overturning about the toe, sliding along the base, and base bearing eccentricity:

$$FS_{OT} = \frac{\sum M_R}{\sum M_O}, \qquad FS_{SL} = \frac{(\sum V)\tan\delta_b + c_a B + P_p}{P_a}.$$

For shallow translational slides parallel to a planar slope of inclination $\beta$ with groundwater seepage parallel to the slope surface up to ground elevation over vertical failure depth $z$, infinite-slope effective-stress equilibrium yields:

$$FS = \frac{c' + (\gamma_{\text{sat}} - \gamma_w)\,z\,\cos^2\beta\,\tan\phi'}{\gamma_{\text{sat}}\,z\,\sin\beta\,\cos\beta}.$$

## 3. Worked Example: Partially Submerged Wall Thrust and Seeping Slope

1. **Partially submerged wall:** A $5.00\text{ m}$ vertical wall retains sand ($\phi' = 32.0^\circ$, $K_a = \tan^2 29^\circ = 0.3073$) with $q_s = 15.0\text{ kPa}$ and water table at $z_w = 3.00\text{ m}$ ($\gamma_{\text{dry}} = 18.0\text{ kN/m}^3$, $\gamma_{\text{sat}} = 20.0\text{ kN/m}^3$, $\gamma' = 10.19\text{ kN/m}^3$). Effective active stresses are $\sigma'_{h}(0) = 4.61\text{ kPa}$, $\sigma'_{h}(3) = 21.20\text{ kPa}$, and $\sigma'_{h}(5) = 27.46\text{ kPa}$. Integrating soil trapezoids yields $38.72 + 48.66 = 87.38\text{ kN/m}$, and adding hydrostatic water thrust $\frac{1}{2}(9.81)(2.00)^2 = 19.62\text{ kN/m}$ gives total lateral thrust $P_a = 107.00\text{ kN/m}$.
2. **Infinite slope:** For $\beta = 24.0^\circ$, $z = 2.80\text{ m}$, $c' = 6.00\text{ kPa}$, $\phi' = 28.0^\circ$, and $\gamma_{\text{sat}} = 19.6\text{ kN/m}^3$, resisting shear strength is $6.00 + (9.79)(2.80)(0.8346)(0.5317) = 18.16\text{ kPa}$ and driving shear stress is $19.6(2.80)(0.4067)(0.9135) = 20.39\text{ kPa}$, yielding $FS = 0.891$.

## 4. Model Assumptions and Scope Boundaries

Rankine and infinite-slope models assume planar failure surfaces, homogeneous isotropic strength, and steady hydrostatic or slope-parallel seepage. Deep rotational slip surfaces and tied-back excavation anchors require multi-slice limit equilibrium outside this synthetic module.
