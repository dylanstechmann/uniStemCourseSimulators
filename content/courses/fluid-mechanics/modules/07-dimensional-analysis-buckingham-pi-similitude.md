# Dimensional Analysis, Buckingham Pi Theorem, and Dynamic Similitude

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no wind-tunnel qualification or aerodynamic certification claims.

## 1. Dimensional Homogeneity and the Buckingham Pi Theorem

Every valid physical equation must be dimensionally homogeneous: every additive term must share identical fundamental dimensions ($M$, $L$, $T$, $\Theta$). If a fluid process depends on $n$ physical variables $q_1, q_2, \dots, q_n$ whose dimensional exponent matrix has rank $r$ (typically $r = 3$ when $M, L, T$ all appear), the **Buckingham Pi Theorem** guarantees that the relationship reduces without loss of generality to $k = n - r$ independent dimensionless groups:
$$\Pi_1 = \phi(\Pi_2, \Pi_3, \dots, \Pi_k).$$

To construct $\Pi$ groups systematically via the repeating-variable method, select $r$ dimensionally independent repeating variables that span all $r$ base dimensions (commonly a length $L$ or $D$, a velocity $V$, and a density $\rho$), never choosing the primary dependent output variable as a repeating variable. Combining each remaining variable with powers of the repeating set yields dimensionless groups whose exponents are solved by linear algebra.

## 2. Canonical Dimensionless Numbers in Fluid Mechanics

Dimensionless groups represent ratios of physical forces, fluxes, or timescales:
- **Reynolds number** $Re = \frac{\rho V L}{\mu} = \frac{V L}{\nu}$: inertial forces / viscous forces (governs laminar–turbulent transition and pipe/drag friction).
- **Froude number** $Fr = \frac{V}{\sqrt{g L}}$: inertial forces / gravitational forces (governs free-surface waves, ship resistance, and open-channel flow).
- **Mach number** $M = \frac{V}{c}$: flow speed / acoustic speed (governs compressibility, choking, and shock waves).
- **Weber number** $We = \frac{\rho V^2 L}{\sigma}$: inertial forces / surface-tension forces (governs droplet breakup, atomization, and capillary waves).
- **Strouhal number** $St = \frac{f L}{V}$: oscillation or vortex-shedding frequency normalized by convective timescale $L/V$.
- **Euler / Pressure coefficient** $Eu = \frac{\Delta p}{\rho V^2}$ (or $C_p = \frac{\Delta p}{\frac{1}{2}\rho V^2}$): pressure forces / inertial forces.

## 3. Geometric, Kinematic, and Dynamic Similitude

To predict prototype performance from a scaled laboratory model, three nested conditions are required:
1. **Geometric similitude:** all model lengths and roughness heights scale uniformly by $L_m / L_p = \lambda_L$.
2. **Kinematic similitude:** streamline shapes and velocity ratios match at homologous locations.
3. **Dynamic similitude:** all governing independent $\Pi$ numbers match between model and prototype ($Re_m = Re_p$, $Fr_m = Fr_p$, $M_m = M_p$), forcing dependent $\Pi_1$ groups (such as $C_D$ or $Eu$) to be equal:
$$\frac{\Delta p_p}{\rho_p V_p^2} = \frac{\Delta p_m}{\rho_m V_m^2}, \qquad F_p = F_m \left(\frac{\rho_p}{\rho_m}\right)\left(\frac{V_p}{V_m}\right)^2\left(\frac{L_p}{L_m}\right)^2.$$

When both viscous and free-surface gravity forces act simultaneously (such as a surface ship), matching $Fr$ requires $V_m / V_p = (L_m / L_p)^{1/2}$, whereas matching $Re$ in the same fluid ($\nu_m = \nu_p$) requires $V_m / V_p = (L_p / L_m)$. No single ordinary fluid can satisfy both simultaneously for $L_m < L_p$ (requiring $\nu_m / \nu_p = (L_m/L_p)^{3/2}$); naval towing tanks therefore match $Fr$ to scale wave-making drag and correct viscous skin friction analytically.

## 4. Worked Example: Pressurized Wind-Tunnel Reynolds Scaling

A $1:10$ geometrically scaled airfoil ($L_m / L_p = 0.100$) is tested in a pressurized wind tunnel with $\rho_m / \rho_p = 5.00$ and $\mu_m = \mu_p$ to simulate a low-speed prototype at $V_p = 30.0\text{ m/s}$:
1. **Reynolds matching:** $\frac{\rho_m V_m L_m}{\mu_m} = \frac{\rho_p V_p L_p}{\mu_p}$ gives
   $$V_m = V_p \left(\frac{L_p}{L_m}\right)\left(\frac{\rho_p}{\rho_m}\right)\left(\frac{\mu_m}{\mu_p}\right) = 30.0 \times 10.0 \times \frac{1}{5.00} \times 1.00 = 60.0\text{ m/s}.$$
2. **Mach check:** At $V_m = 60.0\text{ m/s}$ ($M_m \approx 0.17 < 0.3$), incompressible similarity remains valid.
3. **Force scaling:** If the model measures drag $F_{D,m} = 45.0\text{ N}$, then
   $$F_{D,p} = 45.0 \left(\frac{1}{5.00}\right)\left(\frac{30.0}{60.0}\right)^2 (10.0)^2 = 45.0 \times 0.200 \times 0.250 \times 100 = 225\text{ N}.$$

## 5. Model Assumptions and Scope Boundaries

Similitude assumes identical surface-roughness ratios ($\varepsilon_m/L_m = \varepsilon_p/L_p$), negligible facility wall-blockage interference, and freedom from secondary transition or cavitation mismatches. Dimensional analysis identifies dimensionless structure but cannot determine the functional form $\phi(\Pi_2, \dots)$ without experiment or governing equations.
