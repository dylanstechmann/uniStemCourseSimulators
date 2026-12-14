# Case Analysis: Load-Path, Bearing-Capacity, and Settlement Identifiability in Modular Sites

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no forensic legal opinion, PE seal, or building-code certification.

## 1. Inverse Degeneracy in Foundation and Load-Path Observations

In forward structural and geotechnical modeling, given loads ($D, L, M$), soil parameters ($c', \phi', C_c, C_r, \sigma'_p, H_{\text{dr}}$), and member stiffnesses, we predict edge bearing pressure $q_{\max}$, settlement $S_c(t)$, and deflection $\delta$. In post-construction monitoring or forensic diagnosis, however, the inverse problem arises: observed settlement, tilt, or beam cracking rarely points uniquely to a single physical parameter!

Consider three classic **identifiability degeneracies** in construction engineering:

1. **Footing edge-pressure confounding ($P$ vs. $M$):** Measuring a single peak contact pressure $q_{\max} = \frac{P}{B^2}\left(1 + \frac{6e}{B}\right)$ gives one scalar equation in two unknowns—vertical load $P$ and moment $M = P e$. A lightly loaded footing under large wind eccentricity can exhibit the exact same $q_{\max}$ as a heavily loaded concentric footing, even though one sits near uplift ($e \to B/6$) while the other threatens deep-seated shear bearing! Measuring both edges ($q_{\max}$ and $q_{\min}$) decouples them because $P = \frac{B^2}{2}(q_{\max} + q_{\min})$ and $M = \frac{B^3}{12}(q_{\max} - q_{\min})$.
2. **Consolidation magnitude–history confounding ($C_c, C_r, \sigma'_p$):** Observing a single end-of-consolidation settlement $S_c = 45\text{ mm}$ under one load step $\Delta\sigma'_v$ cannot distinguish an overconsolidated stiff clay that crossed $\sigma'_p$ partway through loading from a softer normally consolidated clay with smaller $C_c$. Similarly, observing time-to-50% settlement $t_{50} = \frac{0.197 H_{\text{dr}}^2}{c_v}$ determines only the ratio $H_{\text{dr}}^2 / c_v$: doubling $H_{\text{dr}}$ (single vs. double drainage) while quadrupling $c_v$ produces the *exact same* settlement-time curve!
3. **Roof/wall thermal and flexural non-uniqueness:** A measured heat-loss flux $q'' = U_{\text{eff}} \Delta T$ cannot distinguish high cavity conductivity from localized stud thermal bridging without infrared thermography or multi-point surface thermocouples, just as a midspan beam deflection reflects flexural stiffness $EI$ rather than ultimate steel yield capacity $M_n = A_s f_y (d - a/2)$.

## 2. Designing Orthogonal Diagnostics to Break Degeneracies

Breaking model degeneracy requires an **orthogonal observation** sensitive to a different combination of parameters:
- **Opposite-edge pressure or tilt:** Measuring $q_{\min}$ alongside $q_{\max}$ (or column rotation $\theta$ alongside axial shortening) separates $P$ from $M$ immediately.
- **Multi-stage oedometer increments or piezometer pore-pressure profiles:** Loading across multiple stress increments brackets $\sigma'_p$ and separates $C_r$ from $C_c$; measuring pore-pressure isochrones $u_e(z, t)$ reveals whether drainage exits one face ($H_{\text{dr}} = H_0$) or both faces ($H_{\text{dr}} = H_0/2$), decoupling $H_{\text{dr}}$ from $c_v$.
- **Unbraced-length vs. section-depth checks:** Observing flexural capacity vs. buckling stability distinguishes strength-controlled yielding ($A_s f_y$) from stiffness-controlled instability ($EI / L_b^2$).

## 3. Worked Example: Separating Load–Moment and Drainage–Diffusivity Pairs

1. **Confounded footing pressures:** Two synthetic square footings ($B = 2.50\text{ m}$, area $6.25\text{ m}^2$) both register $q_{\max} = 144.0\text{ kPa}$ at one edge:
   - Footing `A`: concentric $P_A = 900.0\text{ kN}$, $M_A = 0 \implies q_{\max,A} = 900.0 / 6.25 = 144.0\text{ kPa}$, and opposite edge $q_{\min,A} = 144.0\text{ kPa}$.
   - Footing `B`: eccentric $P_B = 562.5\text{ kN}$, $M_B = 140.625\text{ kN}\cdot\text{m}$ ($e = 0.250\text{ m} \implies 6e/B = 0.60$) gives $q_{\max,B} = (562.5 / 6.25)(1.60) = 90.0(1.60) = 144.0\text{ kPa}$, yet opposite edge drops to $q_{\min,B} = 90.0(0.40) = 36.0\text{ kPa}$.
   From a single-edge pressure sensor reading $144.0\text{ kPa}$, `A` and `B` are indistinguishable; adding the opposite-edge reading exposes a $108.0\text{ kPa}$ gradient across `B`!
2. **Confounded consolidation time curves:** Clay stratum `1` ($H_0 = 4.00\text{ m}$, doubly drained $H_{\text{dr},1} = 2.00\text{ m}$, $c_{v,1} = 2.00\text{ m}^2/\text{yr}$) and clay stratum `2` ($H_0 = 4.00\text{ m}$, singly drained $H_{\text{dr},2} = 4.00\text{ m}$, $c_{v,2} = 8.00\text{ m}^2/\text{yr}$) both yield identical ratio $H_{\text{dr}}^2 / c_v = 2.00\text{ yr}$ and identical $t_{50} = 0.197(2.00) = 0.394\text{ yr}$. Only checking whether pore pressure at the bottom interface drains ($u_e = 0$) or remains zero-flux ($\partial u_e / \partial z = 0$) breaks the $4\times$ ambiguity in $c_v$.

## 4. Model Assumptions and Non-Operational Boundaries

Identifiability examples here treat soil and structural parameters as spatially uniform within idealized 1D/planar equations. Real forensic engineering requires material coring, non-destructive testing, and licensed structural/geotechnical judgment. All cases are synthetic pedagogical exercises; no legal liability assessment, forensic certification, or permit remediation plan is provided.
