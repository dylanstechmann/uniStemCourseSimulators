# Dimensional Analysis, Buckingham Pi Theorem, and Dynamic Similitude

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no wind-tunnel qualification or aerodynamic certification claims.

## 1. Dimensional Homogeneity and the Buckingham Pi Theorem

Every valid physical equation must be dimensionally homogeneous: every additive term must share identical fundamental dimensions ($M$, $L$, $T$, $\Theta$). If a fluid process depends on $n$ physical variables $q_1, q_2, \dots, q_n$ whose dimensional exponent matrix has rank $r$ (typically $r = 3$ when $M, L, T$ all appear), the **Buckingham Pi Theorem** guarantees that the relationship reduces without loss of generality to $k = n - r$ independent dimensionless groups:
$$\Pi_1 = \phi(\Pi_2, \Pi_3, \dots, \Pi_k).$$

To construct $\Pi$ groups systematically via the repeating-variable method, select $r$ dimensionally independent repeating variables that span all $r$ base dimensions (commonly a length $L$ or $D$, a velocity $V$, and a density $\rho$), never choosing the primary dependent output variable as a repeating variable. Combining each remaining variable with powers of the repeating set yields dimensionless groups whose exponents are solved by linear algebra.

## 2. Canonical Dimensionless Numbers in Fluid Mechanics

Dimensionless groups represent ratios of physical forces, fluxes, or timescales:
- **Reynolds number** $\mathrm{Re} = \frac{\rho V L}{\mu} = \frac{V L}{\nu}$: inertial forces / viscous forces (governs laminar–turbulent transition and pipe/drag friction).
- **Froude number** $\mathrm{Fr} = \frac{V}{\sqrt{g L}}$: inertial forces / gravitational forces (governs free-surface waves, ship resistance, and open-channel flow).
- **Mach number** $\mathrm{Ma} = \frac{V}{c}$: flow speed / acoustic speed (governs compressibility, choking, and shock waves).
- **Weber number** $\mathrm{We} = \frac{\rho V^2 L}{\sigma}$: inertial forces / surface-tension forces (governs droplet breakup, atomization, and capillary waves).
- **Strouhal number** $\mathrm{St} = \frac{f L}{V}$: oscillation or vortex-shedding frequency normalized by convective timescale $L/V$.
- **Euler / Pressure coefficient** $\mathrm{Eu} = \frac{\Delta p}{\rho V^2}$ (or $C_p = \frac{\Delta p}{\frac{1}{2}\rho V^2}$): pressure forces / inertial forces.

## 3. Geometric, Kinematic, and Dynamic Similitude

To predict prototype performance from a scaled laboratory model, three nested conditions are required:
1. **Geometric similitude:** all model lengths and roughness heights scale uniformly by $L_m / L_p = \lambda_L$.
2. **Kinematic similitude:** streamline shapes and velocity ratios match at homologous locations.
3. **Dynamic similitude:** all governing independent $\Pi$ numbers match between model and prototype ($\mathrm{Re}_m = \mathrm{Re}_p$, $\mathrm{Fr}_m = \mathrm{Fr}_p$, $\mathrm{Ma}_m = \mathrm{Ma}_p$), forcing dependent $\Pi_1$ groups (such as $C_D$ or $\mathrm{Eu}$) to be equal:
$$\frac{\Delta p_p}{\rho_p V_p^2} = \frac{\Delta p_m}{\rho_m V_m^2}, \qquad F_p = F_m \left(\frac{\rho_p}{\rho_m}\right)\left(\frac{V_p}{V_m}\right)^2\left(\frac{L_p}{L_m}\right)^2.$$

## 4. First-Principles Derivation

### A. Rank–Nullity Proof of the Buckingham $\Pi$ Theorem

Suppose a dimensionally homogeneous physical law $F(q_1, q_2, \dots, q_n) = 0$ involves $n$ positive physical variables expressed in $m$ fundamental dimensions $\{D_1, \dots, D_m\}$ (for mechanics, $m = 3$: $M, L, T$), so each variable has dimensional signature $[q_j] = \prod_{i=1}^{m} D_i^{d_{ij}}$. Arrange the exponents into the $m \times n$ **dimensional matrix** $\mathbf{D} = (d_{ij})$ of rank $r = \operatorname{rank}(\mathbf{D}) \le \min(m, n)$.

A power-law product $\Pi = q_1^{a_1} q_2^{a_2} \cdots q_n^{a_n}$ has dimension $\prod_{i=1}^{m} D_i^{\sum_{j=1}^n d_{ij} a_j}$, so $\Pi$ is dimensionless if and only if the exponent vector $\mathbf{a} = (a_1, \dots, a_n)^T \in \mathbb{R}^n$ lies in the null space (kernel) of $\mathbf{D}$:
$$\mathbf{D}\,\mathbf{a} = \mathbf{0}.$$
By the **Rank–Nullity Theorem** of linear algebra, the dimension of the null space—the exact maximum number of multiplicatively independent dimensionless groups—is:
$$k = \dim(\ker \mathbf{D}) = n - \operatorname{rank}(\mathbf{D}) = n - r.$$
Permute variables so the first $r$ columns form an invertible $r \times r$ basis (the repeating variables $q_1, \dots, q_r$) and partition $\mathbf{D} = [\,\mathbf{A} \mid \mathbf{B}\,]$. Rescaling the fundamental units so the repeating variables take numerical value $1$ transforms $F(q_1, \dots, q_n) = 0$ without loss of generality into $\Phi(\Pi_1, \dots, \Pi_{n-r}) = 0$, where each basis vector of $\ker\mathbf{D}$ sets one non-repeating exponent to $1$ and solves $\mathbf{a}_{\text{rep}} = -\mathbf{A}^{-1}\mathbf{b}_j$. Note a critical subtlety: if two base dimensions always enter in a fixed combination (e.g., $M$ and $T$ appearing only inside kinematic viscosity $\nu$ and acceleration $g$), then $r < m$ and one extra $\Pi$ group exists.

### B. Non-Dimensionalization of the Incompressible Navier–Stokes Equations

Rather than guessing relevant parameters, normalizing the governing differential equations and boundary conditions exposes every dynamically active $\Pi$ group directly. Introduce characteristic length $L$, freestream velocity $U$, forcing frequency $\omega_0$ (timescale $T_0 = 1/\omega_0$), and pressure scale $\Delta p_0$, defining dimensionless variables:
$$\mathbf{x}^* = \frac{\mathbf{x}}{L}, \qquad \mathbf{u}^* = \frac{\mathbf{u}}{U}, \qquad t^* = \omega_0 t, \qquad p^* = \frac{p - p_\infty}{\Delta p_0}, \qquad \nabla^* = L\nabla.$$
Substituting into the incompressible Navier–Stokes equation $\rho(\partial\mathbf{u}/\partial t + (\mathbf{u}\cdot\nabla)\mathbf{u}) = -\nabla p + \rho\mathbf{g} + \mu\nabla^2\mathbf{u}$ (with $\mathbf{g} = g\hat{\mathbf{e}}_g$) and dividing every term by the convective inertial scale $\rho U^2 / L$ gives:
$$\underbrace{\left(\frac{\omega_0 L}{U}\right)}_{\mathrm{St}}\frac{\partial\mathbf{u}^*}{\partial t^*} + (\mathbf{u}^*\cdot\nabla^*)\mathbf{u}^* = -\underbrace{\left(\frac{\Delta p_0}{\rho U^2}\right)}_{\mathrm{Eu}}\nabla^* p^* + \underbrace{\left(\frac{g L}{U^2}\right)}_{\mathrm{Fr}^{-2}}\hat{\mathbf{e}}_g + \underbrace{\left(\frac{\mu}{\rho U L}\right)}_{\mathrm{Re}^{-1}}\nabla^{*2}\mathbf{u}^*.$$
On a curved free surface of dimensionless mean curvature $\kappa^* = \kappa L$, the Young–Laplace normal-stress jump $\Delta p = \sigma\kappa$ normalizes as:
$$\mathrm{Eu}\,\Delta p^* = \underbrace{\left(\frac{\sigma}{\rho U^2 L}\right)}_{\mathrm{We}^{-1}}\kappa^*.$$
Thus two geometrically similar flows obey the *identical* boundary-value problem—guaranteeing full dynamic similitude—when $(\mathrm{St}, \mathrm{Eu}, \mathrm{Fr}, \mathrm{Re}, \mathrm{We})$ match. Furthermore, asymptotic regimes fall out immediately: at $\mathrm{Re} \gg 1$ the viscous term shrinks to $O(\mathrm{Re}^{-1})$ away from walls, whereas at $\mathrm{Re} \ll 1$ pressure must be rescaled as $\Delta p_0 = \mu U / L$ (setting $\mathrm{Eu} \cdot \mathrm{Re} = 1$) to balance viscous stress in Stokes flow.

### C. Incomplete Similitude and Froude–Reynolds Distortion Bounds

For a surface ship or spillway model of geometric scale $\lambda_L = L_m / L_p < 1$, matching Froude number $\mathrm{Fr}_m = \mathrm{Fr}_p$ fixes the velocity scale strictly to $V_m / V_p = \lambda_L^{1/2}$ (assuming $g_m = g_p$). Substituting this Froude velocity into the Reynolds matching condition $\mathrm{Re}_m = \mathrm{Re}_p$ yields the required model-to-prototype kinematic viscosity ratio:
$$\frac{\nu_m}{\nu_p} = \frac{V_m L_m}{V_p L_p} = \lambda_L^{1/2}\,\lambda_L = \lambda_L^{3/2}.$$
For a $1:25$ ship model ($\lambda_L = 0.04$), simultaneous $\mathrm{Fr}$ and $\mathrm{Re}$ matching would require a testing liquid with $\nu_m / \nu_p = 0.04^{3/2} = 0.008$—far less viscous than any ordinary liquid (even mercury has $\nu / \nu_{\text{water}} \approx 0.11$). Consequently, towing tanks run in water ($\nu_m \approx \nu_p$) at matched $\mathrm{Fr}$, accepting a Reynolds distortion ratio:
$$\frac{\mathrm{Re}_p}{\mathrm{Re}_m} = \left(\frac{L_p}{L_m}\right)^{3/2}\frac{\nu_m}{\nu_p} \gg 1.$$
Using Froude's hypothesis to separate total drag coefficient into Reynolds-dependent friction $C_F(\mathrm{Re})$ and Froude-dependent residuary wave drag $C_R(\mathrm{Fr})$, $C_T = C_F(\mathrm{Re}) + C_R(\mathrm{Fr})$, matching $\mathrm{Fr}_m = \mathrm{Fr}_p$ sets $C_{R,p} = C_{R,m}$ and corrects the Reynolds scale-effect distortion via $C_{T,p} = C_{T,m} - \{C_F(\mathrm{Re}_m) - C_F(\mathrm{Re}_p)\}$.

## 5. Quantitative Scaling & Regime Comparison

| Similitude Strategy | Matched $\Pi$ Groups | Velocity Scale ($V_m / V_p$) | Force Scale ($F_p / F_m$) | Unmatched / Distorted Risk |
| --- | --- | --- | --- | --- |
| Incompressible wind tunnel | $\mathrm{Re}$ (via high $\rho_m$ or $V_m$) | $\frac{L_p}{L_m}\frac{\nu_m}{\nu_p}$ | $\frac{\rho_p}{\rho_m}\left(\frac{V_p}{V_m}\right)^2\left(\frac{L_p}{L_m}\right)^2$ | Compressibility onset if $\mathrm{Ma}_m > 0.3$ |
| Towing-tank ship / spillway | $\mathrm{Fr}$ (free-surface waves) | $(L_m / L_p)^{1/2}$ | $\frac{\rho_p}{\rho_m}(L_p / L_m)^3$ | $\mathrm{Re}_m \ll \mathrm{Re}_p$ laminar/friction bias |
| High-speed compressible tunnel | $\mathrm{Ma}$ and $\gamma$ | $(T_m / T_p)^{1/2}$ | $\frac{p_p}{p_m}(L_p / L_m)^2$ | Cryogenic cooling needed to match $\mathrm{Re}$ |
| Droplet / spray atomization | $\mathrm{We}$ and $\mathrm{Oh} = \sqrt{\mathrm{We}}/\mathrm{Re}$ | $(\sigma_m \rho_p L_p / (\sigma_p \rho_m L_m))^{1/2}$ | $\frac{\sigma_p}{\sigma_m}\frac{L_p}{L_m}$ | Gravity sagging if $\mathrm{Bo} = \mathrm{We}/\mathrm{Fr}^2$ diverges |
| Bluff-body vortex shedding | $\mathrm{St}$ and $\mathrm{Re}$ | Set by $\mathrm{Re}$ match | Inertial $\rho V^2 L^2$ | Shedding regime jump across drag crisis |

## 6. Worked Example: Pressurized Wind-Tunnel Reynolds Scaling

A $1:10$ geometrically scaled airfoil ($L_m / L_p = 0.100$) is tested in a pressurized wind tunnel with $\rho_m / \rho_p = 5.00$ and $\mu_m = \mu_p$ to simulate a low-speed prototype at $V_p = 30.0\text{ m/s}$:
1. **Reynolds matching:** $\frac{\rho_m V_m L_m}{\mu_m} = \frac{\rho_p V_p L_p}{\mu_p}$ gives
   $$V_m = V_p \left(\frac{L_p}{L_m}\right)\left(\frac{\rho_p}{\rho_m}\right)\left(\frac{\mu_m}{\mu_p}\right) = 30.0 \times 10.0 \times \frac{1}{5.00} \times 1.00 = 60.0\text{ m/s}.$$
2. **Mach check:** At $V_m = 60.0\text{ m/s}$ ($\mathrm{Ma}_m \approx 0.17 < 0.3$), incompressible similarity remains valid.
3. **Force scaling:** If the model measures drag $F_{D,m} = 45.0\text{ N}$, then
   $$F_{D,p} = 45.0 \left(\frac{1}{5.00}\right)\left(\frac{30.0}{60.0}\right)^2 (10.0)^2 = 45.0 \times 0.200 \times 0.250 \times 100 = 225\text{ N}.$$

## 7. Model Breakdown & Experimental Confounders

1. **Geometric roughness non-scaling ($\varepsilon_m / L_m \neq \varepsilon_p / L_p$):** Polishing a $1:50$ model cannot always scale surface roughness down by $50\times$, causing early boundary-layer transition or artificially high wholly rough drag on the model.
2. **Wind-tunnel blockage and wall boundary layers:** When model frontal area exceeds $\sim 5\%$ of test-section area, solid and wake blockage accelerate local velocity around the model, biasing $\mathrm{Eu}$ and $C_D$ high unless corrected.
3. **Omitted physics in the variable list:** Buckingham $\Pi$ only maps variables the analyst includes; forgetting vapor pressure $p_v$ (cavitation number $\mathrm{Ca}$) or acoustic speed $c$ ($\mathrm{Ma}$) yields a mathematically valid but physically incomplete scaling law.
4. **Capillary distortion in very small open-channel models:** Scaling hydraulic spillways below $1:100$ pushes water depths down to a few millimeters where surface tension ($\mathrm{We}$) and viscosity distort wave celerity and air entrainment.

All scaling studies here are synthetic pedagogical models and provide no wind-tunnel qualification, ship-classification, or aircraft airworthiness certification.
