# Case Analysis: Parameter Identifiability and Model Discrimination in Structural-Geotechnical Systems

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or field site-characterization authority.

## 1. Inverse Non-Uniqueness in Scalar Civil Observations

Matching a single scalar measurement rarely identifies multi-parameter physical models uniquely. Three classic structural-geotechnical-hydrologic degeneracies arise when engineers fit multi-parameter equations to single-point observations:
1. **Bearing capacity $(c', \phi')$ degeneracy:** At fixed footing width $B_1$ and embedment $D_f$, Terzaghi ultimate bearing pressure $q_u = 1.3 c' N_c(\phi') + (\gamma D_f) N_q(\phi') + 0.4 \gamma B_1 N_\gamma(\phi')$ defines a single curve in $(c', \phi')$ space. A cohesive-soft-friction clay-silt pair and a nearly cohesionless dense-sand pair can predict identical $q_u(B_1)$ yet diverge sharply at larger footing widths.
2. **Consolidation $(C_r, C_c, \sigma'_p)$ non-uniqueness:** A single oedometer load increment yielding total settlement $\Delta H$ integrates over both recompression and virgin branches without locating the preconsolidation knee $\sigma'_p$. Higher $\sigma'_p$ paired with steeper $C_c$ mimics lower $\sigma'_p$ with milder $C_c$.
3. **Runoff $(C, i)$ and $(\text{CN}, I_a)$ equivalence:** Observing a single storm peak discharge $Q_p$ or runoff depth $Q_d$ cannot separate land-cover retention $S$ from initial abstraction ratio $I_a / S$ or composite coefficient $C$.

## 2. Orthogonal Experimental Probes that Break Degeneracies

Resolving inverse degeneracies requires varying control variables orthogonal to the degenerate manifold:
- **Multi-width footing probes:** Because the $B$-slope $\partial q_u / \partial B = 0.4 \gamma N_\gamma(\phi')$ is independent of cohesion $c'$, measuring or testing two distinct footing widths $B_1 \ne B_2$ (or embedments $D_f$) breaks $(c', \phi')$ equivalence cleanly.
- **Incremental oedometer loops:** Stepping vertical effective stress across $\sigma'_p$ with an unload–reload cycle isolates elastic $C_r$ directly and reveals the break-in-slope at $\sigma'_p$ before measuring virgin $C_c$.
- **Multi-storm rainfall pairs:** Evaluating runoff across both moderate storms near $I_a$ and heavy storms ($P \gg S$) separates threshold abstraction $I_a$ from asymptotic slope $S$.

## 3. Worked Example: Multi-Width Bearing Discrimination (`G1` vs. `G2`)

Consider two synthetic square-footing soil models ($D_f = 1.00\text{ m}$, $\gamma = 18.0\text{ kN/m}^3$):
- **Model `G1`:** $c' = 20.0\text{ kPa}$, $\phi' = 25^\circ$ ($N_c = 20.72$, $N_q = 10.66$, $N_\gamma = 7.20$).
- **Model `G2`:** $c' = 2.17\text{ kPa}$, $\phi' = 32^\circ$ ($N_c = 35.49$, $N_q = 23.18$, $N_\gamma = 22.02$).

At $B_1 = 2.00\text{ m}$, both models match virtually identically: $q_u(\text{G1}) = 538.72 + 191.88 + 103.68 = 834.28\text{ kPa}$ and $q_u(\text{G2}) = 100.12 + 417.24 + 317.09 = 834.45\text{ kPa}$. Yet width sensitivity $\partial q_u / \partial B = 0.4 \gamma N_\gamma$ is $51.84\text{ kPa/m}$ for `G1` versus $158.54\text{ kPa/m}$ for `G2`. Enlarging probe width to $B_2 = 5.00\text{ m}$ separates predictions to $q_u(\text{G1}) = 989.80\text{ kPa}$ versus $q_u(\text{G2}) = 1310.08\text{ kPa}$—a clear $320.28\text{ kPa}$ gap.

## 4. Model Assumptions and Scope Boundaries

Orthogonal probes establish mathematical parameter identifiability within idealized deterministic equations; they confer zero PE structural stamping, municipal building permits, geotechnical field clearance, or clinical/human dosing authority.
