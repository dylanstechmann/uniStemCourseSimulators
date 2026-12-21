# Dimensional Analysis, Buckingham Pi-Theorem, Similitude Scaling, and Prototype Distortion

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Dimensional Homogeneity and the Buckingham Pi-Theorem

Every physically valid engineering equation must remain dimensionally homogeneous across fundamental base units (typically Mass $M$, Length $L$, Time $T$, Temperature $\Theta$, and Electric Current $I$). Given $n$ governing physical variables $(q_1, q_2, \dots, q_n)$ spanning $r$ independent fundamental dimensions—where $r = \text{rank}(D)$ is the linear-algebraic rank of the $r_{\text{raw}} \times n$ dimensional exponent matrix $D$—the **Buckingham $\Pi$-theorem** proves that any dimensionally homogeneous physical law reduces to $k = n - r$ independent dimensionless groups $\Pi_1, \dots, \Pi_k$:

$$f(q_1, q_2, \dots, q_n) = 0 \iff \Phi(\Pi_1, \Pi_2, \dots, \Pi_{n-r}) = 0.$$

Selecting $r$ **repeating variables** whose submatrix has nonzero determinant (spanning all $r$ independent base dimensions without forming a dimensionless group among themselves) lets each remaining variable $q_j$ be non-dimensionalized by solving a linear system of dimensional exponents: $\Pi_j = q_j \prod_{i=1}^{r} q_i^{a_{ij}}$. Collapsing a 6-variable problem spanning 3 base dimensions into 3 $\Pi$-groups reduces an $m$-level test campaign from $m^6$ runs to $m^3$ runs—an exponential reduction in experimental cost and test-rig time.

## 2. Geometric, Kinematic, and Dynamic Similitude

Scaled physical prototypes predict full-scale ("prototype," subscript $p$) behavior from reduced-scale ("model," subscript $m$) measurements only when three nested similitude levels hold:

1. **Geometric similitude:** Every linear dimension scales by a single constant ratio $L_m / L_p = \lambda_L$, including boundary thicknesses and relative surface roughness $\varepsilon / L$.
2. **Kinematic similitude:** Velocity and acceleration vectors at corresponding spatial points maintain fixed scale ratios across homologous times, matching time-scale ratios (for periodic vortex shedding or oscillating linkages, the Strouhal number $St = f L / V$).
3. **Dynamic similitude:** Ratios of all active physical forces match identically between model and full scale—requiring every governing dimensionless group (Reynolds $Re = \rho V L / \mu$, Froude $Fr = V / \sqrt{g L}$, Euler $Eu = \Delta p / (\rho V^2)$, Weber $We = \rho V^2 L / \sigma$, or Mach $Ma = V / c$) to satisfy $\Pi_{i,m} = \Pi_{i,p}$.

When viscous and inertial forces govern flow in the same fluid ($\rho_m = \rho_p$, $\mu_m = \mu_p$), matching $Re_m = Re_p$ forces velocity scaling $V_m / V_p = L_p / L_m = 1/\lambda_L$: a $1:5$ geometric model demands $5\times$ higher test speed. Conversely, matching Froude number $Fr_m = Fr_p$ under Earth gravity ($g_m = g_p$) forces $V_m / V_p = \sqrt{\lambda_L}$: smaller models run *slower*, not faster.

## 3. First-Principles Derivation: Nullspace Construction, Force Scaling, and Distortion Bounds

### 3.1 Rank–Nullity Proof of the Buckingham $\Pi$-Theorem

Express the dimension of each physical variable $q_j$ ($j = 1, \dots, n$) as a power product over $r_{\text{raw}}$ fundamental base units $B_1, \dots, B_{r_{\text{raw}}}$:

$$[q_j] = \prod_{i=1}^{r_{\text{raw}}} B_i^{D_{ij}},$$

collecting the exponents into the $r_{\text{raw}} \times n$ dimensional matrix $D$. Consider any candidate power-law monomial $\Pi = \prod_{j=1}^{n} q_j^{\alpha_j}$. Its net dimension is:

$$[\Pi] = \prod_{i=1}^{r_{\text{raw}}} B_i^{\sum_{j=1}^{n} D_{ij}\alpha_j}.$$

Therefore, $\Pi$ is strictly dimensionless ($[\Pi] = 1$) if and only if the exponent vector $\boldsymbol{\alpha} = (\alpha_1, \dots, \alpha_n)^T$ lies in the nullspace of $D$:

$$D\,\boldsymbol{\alpha} = \mathbf{0}.$$

By the **Rank–Nullity Theorem** of linear algebra, the dimension of $\ker(D)$ equals $k = n - \text{rank}(D) = n - r$. Reorder columns so $D = [D_R \mid D_N]$, where $D_R$ is an invertible $r \times r$ block corresponding to the $r$ repeating variables ($\det D_R \neq 0$, guaranteeing those $r$ variables cannot themselves form a dimensionless product) and $D_N$ holds the remaining $k = n - r$ non-repeating variables. Setting the non-repeating exponents to the $k \times k$ identity matrix yields the exact basis matrix of exponents for all $k$ independent $\Pi$-groups:

$$\boldsymbol{\alpha}_R = -D_R^{-1} D_N.$$

*Explicit manifold derivation:* For pipe/manifold pressure drop $\Delta p = f(D, L, V, \rho, \mu)$ ($n = 6$ variables, base units $M, L, T$), choose repeating variables $(D, V, \rho)$ and non-repeating variables $(\Delta p, L, \mu)$:

$$D_R = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 1 & -3 \\ 0 & -1 & 0 \end{pmatrix}, \qquad D_N = \begin{pmatrix} 1 & 0 & 1 \\ -1 & 1 & -1 \\ -2 & 0 & -1 \end{pmatrix}, \qquad \det(D_R) = +1 \neq 0.$$

Because $\det(D_R) = 1 \neq 0$, $(D, V, \rho)$ is a valid repeating basis. Inverting $D_R$ gives:

$$D_R^{-1} = \begin{pmatrix} 3 & 1 & 1 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{pmatrix} \implies -D_R^{-1} D_N = \begin{pmatrix} 0 & -1 & -1 \\ -2 & 0 & -1 \\ -1 & 0 & -1 \end{pmatrix}.$$

Reading off the three columns immediately produces the complete dimensionless basis:

$$\Pi_1 = \Delta p\,D^0 V^{-2} \rho^{-1} = \frac{\Delta p}{\rho V^2} = Eu, \qquad \Pi_2 = \frac{L}{D}, \qquad \Pi_3 = \frac{\mu}{\rho V D} = Re^{-1}.$$

Thus any dimensionally consistent manifold pressure law takes the exact form $Eu = \Phi(Re, L/D)$, collapsing six variables into three groups. Note that $\text{rank}(D)$ can occasionally be *less* than the number of apparent base units (for example, in static mechanics where $M$ and $T$ appear only in the ratio $M T^{-2}$ of force), so always check the actual matrix rank $r = \text{rank}(D)$!

### 3.2 Reynolds–Froude Conflict and Quantified Distortion Ratio

In free-surface hydrodynamics (spillways, ship hulls, sloshing tanks), both inertial/viscous ratio ($Re = V L / \nu$) and inertial/gravity ratio ($Fr = V / \sqrt{g L}$) act simultaneously. Equating model and prototype groups defines two independent velocity scale ratios ($\lambda_L = L_m / L_p$, $\lambda_\nu = \nu_m / \nu_p$, $\lambda_g = g_m / g_p$):

$$\text{From } Re_m = Re_p:\; \frac{V_m}{V_p} = \frac{\lambda_\nu}{\lambda_L}; \qquad \text{From } Fr_m = Fr_p:\; \frac{V_m}{V_p} = \lambda_g^{1/2}\,\lambda_L^{1/2}.$$

Simultaneous matching requires equating both velocity ratios, which imposes a rigid fluid-property constraint:

$$\lambda_\nu = \frac{\nu_m}{\nu_p} = \lambda_g^{1/2}\,\lambda_L^{3/2}.$$

Under Earth gravity ($\lambda_g = 1$), a $1:4$ scale model requires $\nu_m / \nu_p = (0.25)^{3/2} = 0.125$, and a $1:16$ model requires $\nu_m / \nu_p = 1/64 = 0.0156$—a kinematic viscosity far below practical low-viscosity liquids! If water is used at both scales ($\lambda_\nu = 1$) and the test matches Froude number ($Fr_m = Fr_p$), the resulting **Reynolds distortion ratio** is:

$$\frac{Re_m}{Re_p} = \frac{V_m L_m}{V_p L_p} = \lambda_L^{1/2}\,\lambda_L = \lambda_L^{3/2} \iff \frac{Re_p}{Re_m} = \left(\frac{L_p}{L_m}\right)^{3/2}.$$

Conversely, forcing Reynolds matching in water distorts Froude number by $Fr_m / Fr_p = \lambda_L^{-3/2}$. Designers resolve this trade-off either by matching the dominant group while ensuring the distorted group remains in an asymptotic insensitive regime (for example, fully rough turbulent flow where $Eu$ is nearly independent of $Re$), or by separating drag into a Froude-scaled wave component and an analytical Reynolds-corrected friction component (Froude's method) quantified via a **distortion factor** $\delta_D = \Pi_{1,p} / \Pi_{1,m}$.

### 3.3 Dynamic Pressure, Force, Power, and Structural Scaling

When dynamic similarity holds ($Eu_m = Eu_p$), pressure drop, hydrodynamic force $F \propto \Delta p\,L^2$, and fluid power $P = F V$ scale directly from $\lambda_\rho = \rho_m / \rho_p$, $\lambda_V = V_m / V_p$, and $\lambda_L = L_m / L_p$:

$$\frac{\Delta p_p}{\Delta p_m} = \frac{\rho_p}{\rho_m}\left(\frac{V_p}{V_m}\right)^2, \qquad \frac{F_p}{F_m} = \frac{\rho_p}{\rho_m}\left(\frac{V_p}{V_m}\right)^2 \left(\frac{L_p}{L_m}\right)^2, \qquad \frac{P_p}{P_m} = \frac{\rho_p}{\rho_m}\left(\frac{V_p}{V_m}\right)^3 \left(\frac{L_p}{L_m}\right)^2.$$

Under same-fluid Reynolds matching ($\lambda_\rho = 1$, $V_m / V_p = 1/\lambda_L$), note the remarkable cancellation in force: $F_p / F_m = \lambda_L^2 \cdot \lambda_L^{-2} = 1$! The scaled model experiences the *exact same total drag force* as the full-scale prototype, while its pressure load scales up by $\lambda_L^{-2}$ and its test power scales up by $\lambda_L^{-1}$—a critical structural-mount safety check in high-speed water or wind tunnels.

## 4. Quantitative Scaling and Regime Comparison

All ratios below express Model / Prototype ($q_m / q_p$) as functions of geometric length scale $\lambda_L = L_m / L_p < 1$, assuming identical fluid properties ($\rho_m = \rho_p$, $\nu_m = \nu_p$, $c_m = c_p$) and Earth gravity ($g_m = g_p$), or identical elastic material ($E_m = E_p$, $\rho_m = \rho_p$) for structural vibration:

| Dominant Similitude Regime | Velocity $V_m / V_p$ | Time $t_m / t_p$ | Pressure $\Delta p_m / \Delta p_p$ | Force $F_m / F_p$ | Power $P_m / P_p$ | Distorted Secondary Group |
| --- | --- | --- | --- | --- | --- | --- |
| Reynolds ($Re_m = Re_p$, same fluid) | $\lambda_L^{-1}$ | $\lambda_L^{2}$ | $\lambda_L^{-2}$ | $1$ | $\lambda_L^{-1}$ | $Fr_m/Fr_p = \lambda_L^{-3/2}$; $Ma_m/Ma_p = \lambda_L^{-1}$ |
| Froude ($Fr_m = Fr_p$, Earth $g$) | $\lambda_L^{1/2}$ | $\lambda_L^{1/2}$ | $\lambda_L$ | $\lambda_L^{3}$ | $\lambda_L^{7/2}$ | $Re_m/Re_p = \lambda_L^{3/2}$ (laminar transition risk) |
| Mach ($Ma_m = Ma_p$, same gas) | $1$ | $\lambda_L$ | $1$ | $\lambda_L^{2}$ | $\lambda_L^{2}$ | $Re_m/Re_p = \lambda_L$ (unless tunnel pressurized) |
| Weber ($We_m = We_p$, same fluid) | $\lambda_L^{-1/2}$ | $\lambda_L^{3/2}$ | $\lambda_L^{-1}$ | $\lambda_L$ | $\lambda_L^{1/2}$ | $Re_m/Re_p = \lambda_L^{1/2}$; $Fr_m/Fr_p = \lambda_L^{-1}$ |
| Elastic Vibration (same $E, \rho$) | $1$ (wave speed) | $\lambda_L$ ($f_m/f_p = \lambda_L^{-1}$) | $1$ (stress $\sigma$) | $\lambda_L^{2}$ (for equal strain) | $\lambda_L^{2}$ | Gravity sag scales as $\lambda_L$ (distorted) |

## 5. Worked Example: Synthetic Pump-Manifold Scale Model

Consider a $1:4$ geometrically scaled synthetic manifold test ($\lambda_L = L_m / L_p = 0.250$) using water at $20^\circ\text{C}$ for both model and full scale ($\rho_m = \rho_p = 998\text{ kg/m}^3$, $\mu_m = \mu_p$). The full-scale design operates at bulk velocity $V_p = 1.50\text{ m/s}$ and characteristic diameter $D_p = 0.200\text{ m}$:

1. **Dimensional-group count:** Relating $\Delta p = f(D, L, V, \rho, \mu)$ involves $n = 6$ variables across $r = 3$ independent base dimensions ($M, L, T$), leaving $k = 6 - 3 = 3$ independent $\Pi$-groups: $Eu = \Delta p/(\rho V^2)$, $L/D$, and $Re = \rho V D / \mu$.
2. **Reynolds-matched model velocity:** Setting $Re_m = Re_p$ with identical fluid properties gives $V_m = V_p (D_p / D_m) = 1.50 \times 4 = 6.00\text{ m/s}$.
3. **Euler pressure-drop scaling:** If the model test measures $\Delta p_m = 48.0\text{ kPa}$ across the manifold at $V_m = 6.00\text{ m/s}$, matching Euler number $Eu_p = Eu_m$ yields:
   $$\Delta p_p = 48.0\text{ kPa} \times \left(\frac{1.50}{6.00}\right)^2 = \frac{48.0}{16} = 3.00\text{ kPa}.$$
4. **Distortion & mounting check:** Although pressure is $16\times$ higher in the scale rig, total pressure force $F \propto \Delta p\,D^2$ matches full scale ($16 \times (1/4)^2 = 1.00$), while pumping power in the $1:4$ model is $4\times$ higher than full scale! Furthermore, if local velocity peaks drop static pressure below water vapor pressure ($p_v \approx 2.3\text{ kPa}$), cavitation number $\sigma_{\text{cav}} = (p_{\text{ref}} - p_v)/(\frac{1}{2}\rho V^2)$ breaks dynamic similarity unless tunnel back-pressure is elevated.

## 6. Model Breakdown and Experimental Confounders

1. **Omitted Physical Mechanisms:** Buckingham $\Pi$ only organizes the variables the analyst lists. Leaving out vapor pressure $p_v$ (cavitation), fluid compressibility $c$ (when Reynolds-scaled $V_m$ exceeds $Ma \approx 0.3$ in air!), or surface tension $\sigma$ (small capillary passages) silently invalidates prototype extrapolation.
2. **Unscaled Surface Roughness ($\varepsilon / D$ Distortion):** Standard machining or 3D-printing finishes leave fixed absolute roughness $\varepsilon$ (e.g., $10\,\mu\text{m}$). Shrinking diameter $D$ by $10\times$ without polishing increases relative roughness $\varepsilon / D$ by $10\times$, prematurely tripping boundary layers and inflating measured friction losses.
3. **Regime Transition Across Distorted $Re$:** If Froude scaling lowers model Reynolds number below the laminar–turbulent transition ($Re_c$), boundary-layer separation shifts drastically relative to the turbulent full-scale prototype unless boundary-layer trip strips are added and validated.
4. **Facility Blockage and Wall Interference:** Mounting a scaled prototype in a narrow test section accelerates bypass flow by $1/(1 - A_{\text{model}}/A_{\text{tunnel}})$, biasing measured pressure drop and drag unless area blockage stays below $\sim 5\%$ or validated blockage corrections are applied.

## 7. Assumptions and Scope Boundaries

Buckingham $\Pi$ analysis identifies dimensionless functional structure without determining empirical constants or nonlinear forms, which still require experimentation or PDE simulation. Exact similitude neglects compressibility, cavitation inception, thermal property drift, and surface-roughness distortion unless represented by explicit $\Pi$-groups. All scaling laws here are synthetic engineering prototyping exercises and exclude biological allometry, clinical or human dosing scaling, PE design certification, or regulatory airworthiness/plant qualification.
