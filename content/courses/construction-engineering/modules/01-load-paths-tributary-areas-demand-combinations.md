# Structural Load Paths, Tributary Areas, and Demand–Capacity Combinations

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, building-code permit, or operational construction claims.

## 1. Gravity and Lateral Load Paths in Framed Facilities

Every structural assembly channels forces from roof and floor decks through secondary purlins or joists, primary girders, vertical columns, and lateral bracing down into foundation footings and the supporting soil. Tracing a **load path** requires geometric partitioning of surface pressures into line loads and concentrated reactions alongside static equilibrium ($\sum \mathbf{F} = \mathbf{0}$, $\sum \mathbf{M} = \mathbf{0}$) at every transfer joint.

For a rectangular framing bay of beam span $L$ and girder tributary spacing $s_{\text{trib}}$ supporting a uniform surface pressure $q$ ($\text{kN/m}^2$), the tributary area carried by one interior beam is:

$$A_{\text{trib}} = s_{\text{trib}} L, \qquad w = q \, s_{\text{trib}} \quad [\text{kN/m}].$$

When a simply supported beam carries uniform line load $w$ over span $L$, its end shear reactions are $V_{\max} = w L / 2$ and its midspan bending moment is $M_{\max} = w L^2 / 8$. An interior girder supporting $n$ equally spaced interior beams transfers concentrated point loads (or approximated equivalent line loads) into supporting columns, accumulating axial compression down each story. Notice that tributary-area partitioning is a geometric equilibrium approximation: it assumes uniform pressure, negligible two-way slab continuity across unequal spans, and pin-ended load transfer without rotational restraint.

## 2. Unfactored Demand Components and Equivalent Seismic Base Shear

In synthetic first-principles structural screening, service-level demands are separated by physical origin and temporal persistence:
- **Dead load ($D$):** permanent self-weight of slabs, framing members, roofing, and fixed mechanical equipment ($\text{kN/m}^2$ or $\text{kN}$), computed from volume times unit weight ($\gamma_c \approx 24.0\text{ kN/m}^3$ for normal-weight concrete, $\gamma_s \approx 77.0\text{ kN/m}^3$ for structural steel).
- **Live load ($L$):** variable occupancy, movable equipment, or staging storage loads that vary in space and time.
- **Wind load ($W$):** aerodynamic stagnation pressure $q_z = \frac{1}{2} \rho_{\text{air}} V_{\text{ref}}^2$ scaled by exposure and shape pressure coefficients $C_p$ acting normal to roof and wall surfaces.
- **Equivalent lateral seismic base shear ($E$ or $V_b$):** inertial horizontal demand induced by ground acceleration, modeled in first-order static screening as:

$$V_b = C_s W_{\text{eff}},$$

where $W_{\text{eff}}$ is the effective seismic weight (typically permanent dead load plus fixed equipment weight) and $C_s$ is a dimensionless synthetic seismic response coefficient capturing site period and damping. Because lateral forces act at elevated roof and floor diaphragms, they generate overturning moments $M_{\text{OT}} = \sum F_i h_i$ that couple directly into foundation uplift and edge bearing pressures.

## 3. Factored Demand Combinations and Capacity-to-Demand Ratios

Because dead loads have smaller statistical scatter than transient live, wind, or seismic demands, synthetic limit-state combinations apply distinct load multipliers $\gamma_i$ to test distinct failure scenarios:

$$U_1 = 1.4\,D,$$
$$U_2 = 1.2\,D + 1.6\,L,$$
$$U_3 = 1.2\,D + 1.0\,W + 0.5\,L,$$
$$U_4 = 1.2\,D + 1.0\,E + 0.5\,L,$$
$$U_5 = 0.9\,D + 1.0\,W \quad \text{(uplift/overturning check)}.$$

Notice the dual role of dead load $D$: in gravity combinations ($U_1, U_2$) dead load adds to downward demand ($\gamma_D \ge 1.2$), whereas in overturning or net-uplift checks ($U_5$) dead load provides stabilizing gravity ballast, so a reduced factor $0.9\,D$ guards against overestimating permanent mass.

Given a structural member's nominal capacity $R_n$ and resistance factor $\phi$ (for example, $\phi = 0.90$ in ductile flexure or $\phi = 0.75$ in shear), the factored design capacity is $\phi R_n$. Structural adequacy in a synthetic model is summarized by two reciprocal ratios:

$$\text{CDR} = \frac{\phi R_n}{R_u} \ge 1.0, \qquad \text{DCR} = \frac{R_u}{\phi R_n} \le 1.0,$$

where $R_u = \max_k U_k$ is the governing factored demand across all load combinations. A member with $\text{DCR} = 0.80$ uses $80\%$ of its factored capacity ($\text{CDR} = 1.25$), whereas $\text{DCR} > 1.0$ signals demand exceedance in the idealized model.

## 4. Worked Example: Interior Girder and Lateral Base-Shear Check

Consider a synthetic single-bay modular laboratory roof beam (`SynthFrame-1`) spanning $L = 8.00\text{ m}$ at tributary spacing $s_{\text{trib}} = 3.00\text{ m}$ ($A_{\text{trib}} = 24.0\text{ m}^2$). The unfactored surface pressures are $q_D = 3.50\text{ kN/m}^2$ (roofing + framing) and $q_L = 2.00\text{ kN/m}^2$ (maintenance live load), while uplift wind acts upward at $q_W = -2.40\text{ kN/m}^2$ (negative sign denotes upward suction).

1. **Unfactored line loads:**
   $$w_D = 3.50 \times 3.00 = 10.50\text{ kN/m}, \quad w_L = 2.00 \times 3.00 = 6.00\text{ kN/m}, \quad w_W = -2.40 \times 3.00 = -7.20\text{ kN/m}.$$
2. **Factored downward combinations:**
   - $U_1 = 1.4(10.50) = 14.70\text{ kN/m}$.
   - $U_2 = 1.2(10.50) + 1.6(6.00) = 12.60 + 9.60 = 22.20\text{ kN/m}$ (governs downward gravity).
3. **Factored midspan bending demand:**
   $$M_u = \frac{U_2 L^2}{8} = \frac{22.20 \times 8.00^2}{8} = 177.6\text{ kN}\cdot\text{m}.$$
4. **Capacity-to-demand ratio:** If the beam's nominal moment capacity is $M_n = 240.0\text{ kN}\cdot\text{m}$ with $\phi = 0.90$, then $\phi M_n = 216.0\text{ kN}\cdot\text{m}$, giving:
   $$\text{CDR} = \frac{216.0}{177.6} = 1.216, \qquad \text{DCR} = \frac{177.6}{216.0} = 0.8222.$$
5. **Uplift check ($U_5$):** $U_5 = 0.9(10.50) + 1.0(-7.20) = 9.45 - 7.20 = +2.25\text{ kN/m}$ (net downward), so wind suction does not reverse gravity bending on this roof bay. If a lighter roof had $w_D = 6.00\text{ kN/m}$, then $U_5 = 5.40 - 7.20 = -1.80\text{ kN/m}$, requiring uplift tie-downs and negative-moment capacity checks.

Separately, if the full facility effective seismic weight is $W_{\text{eff}} = 1800\text{ kN}$ and $C_s = 0.140$, the equivalent base shear is $V_b = 0.140 \times 1800 = 252.0\text{ kN}$, distributed equally across four symmetric braced bays as $63.0\text{ kN}$ per frame assuming a rigid roof diaphragm.

## 5. Model Assumptions and Non-Licensing Boundaries

Load-factor combinations and tributary areas simplify continuous three-dimensional structures into decoupled planar members. Flexible roof diaphragms, torsional eccentricity between center of mass and center of rigidity, second-order $P$-$\Delta$ sway magnification, and dynamic modal resonance can redistribute demands far beyond static tributary estimates. All load factors and coefficients above are synthetic educational models; this lesson confers no structural PE stamp, municipal building permit, or statutory code compliance verification.
