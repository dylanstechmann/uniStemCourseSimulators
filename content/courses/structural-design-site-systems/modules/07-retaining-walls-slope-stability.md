# Retaining Wall Lateral Earth Pressures and Slope Stability

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or geotechnical field sign-off.

## 1. Rankine and Coulomb Lateral Earth Pressures

Retaining walls resist lateral soil thrust generated as backfill yields slightly outward from the stem (active state, requiring wall tilt $\Delta/H \approx 0.001$–$0.004$ in sand) or moves into the soil mass (passive state, requiring $\sim 10\times$ larger displacement). For a frictionless vertical wall retaining horizontal cohesionless backfill ($\phi'$, $c' = 0$), Rankine conjugate stress ratios give active and passive lateral earth pressure coefficients:

$$K_a = \tan^2\!\left(45^\circ - \frac{\phi'}{2}\right) < 1, \qquad K_p = \tan^2\!\left(45^\circ + \frac{\phi'}{2}\right) = \frac{1}{K_a} > 1.$$

When wall–backfill interface friction $\delta > 0$ acts upward on the descending active soil wedge, Coulomb wedge equilibrium tilts the resultant thrust downward by angle $\delta$ and slightly lowers $K_a$ below the frictionless Rankine value. In cohesive backfill ($c' > 0$), Rankine active pressure drops by $2 c' \sqrt{K_a}$, creating a theoretical tensile zone down to crack depth $z_c = 2 c' / (\gamma\sqrt{K_a})$ where soil tension vanishes and vertical tension cracks can fill with rainwater.

Uniform surface surcharge $q_s$ adds constant horizontal effective stress $K_a q_s$ over full height $H$. Crucially, if drainage clogs and groundwater rises to depth $z_w < H$, buoyant effective weight $\gamma' = \gamma_{\text{sat}} - \gamma_w$ governs soil stress below $z_w$ while hydrostatic pore pressure $u(z) = \gamma_w (z - z_w)$ acts at full unit coefficient $K_w = 1.0$, roughly doubling total lateral thrust and driving wall failure. Perforated weepholes, chimney drains, and free-draining granular backfill exist specifically to keep pore pressure near zero.

## 2. Cantilever Retaining Wall Stability and Infinite-Slope Safety

External stability of a gravity or cantilever retaining wall requires checking overturning about the toe, sliding along the base, and base bearing eccentricity:

$$FS_{OT} = \frac{\sum M_R}{\sum M_O}, \qquad FS_{SL} = \frac{(\sum V)\tan\delta_b + c_a B + P_p}{P_a}.$$

For shallow translational slides parallel to a planar slope of inclination $\beta$ with groundwater seepage parallel to the slope surface up to ground elevation over vertical failure depth $z$, infinite-slope effective-stress equilibrium yields:

$$FS = \frac{c' + (\gamma_{\text{sat}} - \gamma_w)\,z\,\cos^2\beta\,\tan\phi'}{\gamma_{\text{sat}}\,z\,\sin\beta\,\cos\beta}.$$

## 3. First-Principles Derivation: Coulomb vs. Rankine Wedges, Wall Kern Checks, and Rotational Method of Slices

### 3.1 Rankine Mohr–Coulomb Envelope vs. Coulomb Trial-Wedge Maximization

In **Rankine theory**, horizontal wall relaxation reduces horizontal effective stress $\sigma'_h$ while vertical overburden $\sigma'_v = \gamma z$ stays fixed as the major principal stress ($\sigma'_1 = \sigma'_v$, $\sigma'_3 = \sigma'_h$) until Mohr's circle touches the Mohr–Coulomb failure envelope $\tau_f = c' + \sigma'\tan\phi'$. From the right triangle formed by the circle center $\frac{\sigma'_1 + \sigma'_3}{2}$, radius $\frac{\sigma'_1 - \sigma'_3}{2}$, and tangent point at angle $\phi'$:

$$\sin\phi' = \frac{(\sigma'_1 - \sigma'_3)/2}{(\sigma'_1 + \sigma'_3)/2 + c'\cot\phi'} \implies \sigma'_3 = \sigma'_1\frac{1 - \sin\phi'}{1 + \sin\phi'} - 2 c'\sqrt{\frac{1 - \sin\phi'}{1 + \sin\phi'}}.$$

Applying the trigonometric identity $\frac{1 - \sin\phi'}{1 + \sin\phi'} = \tan^2(45^\circ - \phi'/2) = K_a$ proves $\sigma'_a = K_a \sigma'_v - 2 c'\sqrt{K_a}$ with slip planes inclined at $45^\circ + \phi'/2$ from horizontal.

**Coulomb wedge theory** drops the frictionless-wall assumption and solves global rigid-body equilibrium of a triangular backfill wedge of weight $W(\alpha) = \frac{1}{2}\gamma H^2 \cot\alpha$ sliding along an arbitrary trial failure plane inclined at angle $\alpha$ above horizontal against a vertical wall with interface friction angle $\delta$ (horizontal backfill $i = 0$). Resolving force-triangle equilibrium between downward weight $W$, soil reaction $R$ inclined at $\phi'$ to the plane normal (angle $\alpha - \phi'$ from vertical), and wall thrust $P(\alpha)$ inclined at $\delta$ below horizontal gives:

$$P(\alpha) = \frac{1}{2}\gamma H^2 \cot\alpha\,\frac{\sin(\alpha - \phi')}{\cos(\alpha - \phi' - \delta)}.$$

Setting $\frac{dP}{d\alpha} = 0$ locates the critical slip plane $\alpha_{\text{cr}}$ that maximizes active thrust, yielding the closed-form vertical-wall Coulomb active earth pressure coefficient:

$$K_{a,\text{Coulomb}} = \frac{\cos^2\phi'}{\cos\delta\left[1 + \sqrt{\dfrac{\sin(\phi' + \delta)\sin\phi'}{\cos\delta}}\right]^2}, \qquad P_{ah} = \frac{1}{2} K_{a,\text{Coulomb}}\,\gamma H^2 \cos\delta.$$

When $\delta = 0$, $K_{a,\text{Coulomb}}$ reduces identically to Rankine's $\frac{1 - \sin\phi'}{1 + \sin\phi'} = \tan^2(45^\circ - \phi'/2)$. For passive resistance with large wall friction ($\delta > \phi'/3$), planar Coulomb wedges severely overestimate $K_p$ because true passive failure surfaces curve into log-spirals.

### 3.2 Cantilever Retaining-Wall Sliding, Overturning, and Middle-Third Kern Proof

Consider a cantilever retaining wall of base width $B$ retaining vertical soil block plus stem concrete with total vertical gravity weight $\sum V$ producing stabilizing moment $\sum M_R$ about the front toe, resisted against horizontal active thrust $P_{ah}$ (acting at elevation $\bar{y}_a$, driving overturning moment $\sum M_O = P_{ah}\bar{y}_a$). By moment equilibrium about the toe, the resultant upward soil reaction $R_v = \sum V$ acts at distance $\bar{x}$ behind the toe:

$$\bar{x} = \frac{\sum M_R - \sum M_O}{\sum V}, \qquad e = \frac{B}{2} - \bar{x}.$$

Modeling the base as a rigid strip under axial compression $\sum V$ and eccentric moment $M_e = (\sum V)e$, linear normal stress distribution across width $B$ gives $\sigma(x) = \frac{\sum V}{B} + \frac{M_e (x - B/2)}{B^3/12}$, so toe and heel pressures equal:

$$q_{\text{toe,heel}} = \frac{\sum V}{B}\left(1 \pm \frac{6 e}{B}\right).$$

Preventing zero-tension heel separation ($q_{\text{heel}} \ge 0$) enforces $1 - 6e/B \ge 0 \implies |e| \le B/6$ (the middle-third kern). Simultaneously, sliding stability along the base checks $FS_{SL} = (\sum V \tan\delta_b + c_a B)/P_{ah}$ (commonly omitting uncertain passive toe soil $P_p$ unless protected from scour) and overturning checks $FS_{OT} = \sum M_R / \sum M_O$.

### 3.3 Rotational Slope Stability: Ordinary (Fellenius) vs. Simplified Bishop Method of Slices

For deep rotational slides along a circular slip arc of radius $R$ passing through heterogeneous or cohesive-frictional soils, the sliding mass is partitioned into $n$ vertical slices of width $b_i$, total weight $W_i$, base inclination $\alpha_i$, base arc length $l_i = b_i / \cos\alpha_i$, and base pore-water pressure $u_i$. Global moment equilibrium about the circle center equates resisting shear moments along the arc to driving gravitational moments:

$$FS = \frac{\sum_{i=1}^{n} \left(c' l_i + N'_i \tan\phi'\right) R}{\sum_{i=1}^{n} W_i R \sin\alpha_i} = \frac{\sum_{i=1}^{n} \left(c' b_i \sec\alpha_i + N'_i \tan\phi'\right)}{\sum_{i=1}^{n} W_i \sin\alpha_i}.$$

The two classical slice formulations differ strictly in how they approximate interslice forces to solve effective base normal force $N'_i$:

1. **Ordinary Method of Slices (Fellenius):** Neglects resultant interslice forces entirely, resolving forces perpendicular to the slice base to obtain $N'_i = W_i \cos\alpha_i - u_i l_i$:

   $$FS_{\text{OMS}} = \frac{\sum_{i=1}^{n} \left[c' b_i \sec\alpha_i + \left(W_i \cos\alpha_i - u_i b_i \sec\alpha_i\right)\tan\phi'\right]}{\sum_{i=1}^{n} W_i \sin\alpha_i}.$$

   Because ignoring interslice normal thrusts underestimates $N'_i$ on deep curved arcs with high pore pressure, $FS_{\text{OMS}}$ is explicitly non-iterative but conservatively low by $10\%$–$20\%$.

2. **Simplified Bishop Method:** Assumes interslice forces are strictly horizontal ($\Delta X_i = 0$) and enforces **vertical force equilibrium** on each slice:

   $$W_i = \left(N'_i + u_i l_i\right)\cos\alpha_i + \frac{c' l_i + N'_i \tan\phi'}{FS}\,\sin\alpha_i.$$

   Solving explicitly for $N'_i$ and substituting into global moment equilibrium yields the implicit Bishop fixed-point equation:

   $$FS = \frac{\sum_{i=1}^{n} \dfrac{c' b_i + (W_i - u_i b_i)\tan\phi'}{m_{\alpha i}}}{\sum_{i=1}^{n} W_i \sin\alpha_i}, \qquad m_{\alpha i} = \cos\alpha_i + \frac{\sin\alpha_i \tan\phi'}{FS}.$$

   Starting from trial $FS_0 = FS_{\text{OMS}}$, fixed-point iteration typically converges within $3$–$5$ steps and matches rigorous Morgenstern–Price and Spencer full-equilibrium solutions within $\sim 2\%$ on circular slip surfaces.

## 4. Worked Example: Partially Submerged Wall, Seeping Slope, and 2-Slice Simplified Bishop Arc

1. **Partially submerged Rankine wall:** A $5.00\text{ m}$ vertical wall retains sand ($\phi' = 32.0^\circ$, $K_a = \tan^2 29^\circ = 0.3073$) with $q_s = 15.0\text{ kPa}$ and water table at $z_w = 3.00\text{ m}$ ($\gamma_{\text{dry}} = 18.0\text{ kN/m}^3$, $\gamma_{\text{sat}} = 20.0\text{ kN/m}^3$, $\gamma' = 10.19\text{ kN/m}^3$). Effective active stresses are $\sigma'_h(0) = 4.61\text{ kPa}$, $\sigma'_h(3) = 21.20\text{ kPa}$, and $\sigma'_h(5) = 27.46\text{ kPa}$. Integrating soil trapezoids yields $38.72 + 48.66 = 87.38\text{ kN/m}$, and adding hydrostatic water thrust $\frac{1}{2}(9.81)(2.00)^2 = 19.62\text{ kN/m}$ gives total lateral thrust $P_a = 107.00\text{ kN/m}$.
2. **Infinite slope:** For $\beta = 24.0^\circ$, $z = 2.80\text{ m}$, $c' = 6.00\text{ kPa}$, $\phi' = 28.0^\circ$, and $\gamma_{\text{sat}} = 19.6\text{ kN/m}^3$, resisting shear strength is $6.00 + (9.79)(2.80)(0.8346)(0.5317) = 18.16\text{ kPa}$ and driving shear stress is $19.6(2.80)(0.4067)(0.9135) = 20.39\text{ kPa}$, yielding $FS = 0.891$.
3. **Simplified Bishop 2-slice check:** Consider two slices along a synthetic circular arc ($c' = 10.0\text{ kPa}$, $\phi' = 28.0^\circ$, $\tan\phi' = 0.5317$) with $b_1 = b_2 = 4.00\text{ m}$, $W_1 = 220\text{ kN/m}$ ($\alpha_1 = 15^\circ$, $u_1 = 12.0\text{ kPa}$), and $W_2 = 340\text{ kN/m}$ ($\alpha_2 = 35^\circ$, $u_2 = 18.0\text{ kPa}$). Driving sum is $220\sin 15^\circ + 340\sin 35^\circ = 56.94 + 195.02 = 251.96\text{ kN/m}$. Slice numerators are $40 + (220 - 48)(0.5317) = 131.45\text{ kN/m}$ and $40 + (340 - 72)(0.5317) = 182.50\text{ kN/m}$. Iterating Bishop's $m_{\alpha i}$ to convergence yields $m_{\alpha 1} = 1.0858$, $m_{\alpha 2} = 1.0848$, and converged $FS = (121.07 + 168.24)/251.96 = 1.148$ (versus conservative $FS_{\text{OMS}} = 1.104$).

## 5. Quantitative Scaling & Regime Comparison Table

| Earth-Pressure / Slope Regime | Governing Parameter | Analytical Scaling Law | Geotechnical Implication |
| --- | --- | --- | --- |
| Drained Rankine vs. Coulomb active | Interface friction $\delta / \phi'$ | $K_{a,\text{Coulomb}} < K_{a,\text{Rankine}}$ by $\sim 5\%$–$12\%$ | Wall friction reduces horizontal thrust while adding stabilizing downward shear |
| Undrained / clogged backfill | Water level $H - z_w$ | Hydrostatic thrust $\frac{1}{2}\gamma_w (H - z_w)^2$ ($K_w = 1$) | Full submergence nearly doubles total lateral thrust over drained sand |
| Cohesive tension crack | $c', \gamma, K_a$ | $z_c = 2 c' / (\gamma\sqrt{K_a})$ | Water-filled tension cracks add $\frac{1}{2}\gamma_w z_c^2$ hydrostatic push behind wall |
| Wall external stability | Eccentricity $e/B$, $\tan\delta_b$ | $|e| \le B/6$ (kern); $FS_{SL} \propto \sum V / P_{ah}$ | Base key or wider heel slab (mobilizing soil weight) resolves sliding and kern failures |
| Infinite translational slope | Seepage height, slope $\beta$ | Saturated $FS \approx (\gamma'/\gamma_{\text{sat}})\tan\phi'/\tan\beta$ ($c'=0$) | Parallel surface seepage cuts cohesionless slope safety factor roughly in half |
| Rotational circular slope | Pore pressure ratio $r_u$, arc depth | Bishop $m_{\alpha i} = \cos\alpha_i + \sin\alpha_i\tan\phi'/FS$ | Bishop satisfies vertical + moment balance; OMS underestimates $FS$ on deep arcs |

## 6. Model Breakdown & Field Confounders

Rankine/Coulomb walls and 2D circular limit-equilibrium slices break down under four field confounders:
1. **Compaction-induced locked-in stresses and rigid basement walls:** Heavy vibratory rollers compacting backfill near rigid or braced stems induce lateral stresses exceeding $K_0 = 1 - \sin\phi'$ and well above active $K_a$, because the wall cannot deflect far enough to mobilize active shear.
2. **Non-circular composite slip surfaces and weak bedding seams:** Thin slickensided clay seams or inclined bedrock contacts force planar block-wedge failure modes where circular Bishop searches overestimate safety factors, requiring non-circular Janbu or Morgenstern–Price limit equilibrium.
3. **Seismic Mononobe–Okabe inertial thrust and transient rainfall infiltration:** Horizontal earthquake acceleration $k_h$ adds inertia to the active soil wedge and lifts the point of application above $H/3$, while intense storms rapidly erase unsaturated matric suction ($c_{\text{app}}$) in residual soils, triggering shallow slope failures.
4. **Non-operational scope boundaries:** All retaining walls, slice weights, and slope profiles above are synthetic instructional models; PE structural/geotechnical stamping, municipal permit submittals, OSHA excavation approvals, and field slope remediation sign-offs are strictly excluded.
