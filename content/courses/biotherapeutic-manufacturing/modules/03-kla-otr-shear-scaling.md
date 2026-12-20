# Gas–Liquid Mass Transfer ($k_La$), Oxygen Transfer Rate (OTR), and Hydrodynamic Shear Scaling

**Course:** Biotherapeutic Manufacturing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or physical facility commissioning claims.

## 1. Oxygen Transfer Rate (OTR) vs. Oxygen Uptake Rate (OUR)

Because dissolved oxygen solubility in aqueous culture media at $37\,^\circ\text{C}$ under air is low ($C^* \approx 0.20\text{–}0.22\text{ mmol/L}$), continuous sparging and agitation are required to prevent hypoxia. Across the gas–liquid film, the volumetric oxygen transfer rate (OTR) is proportional to the volumetric mass-transfer coefficient $k_La$ [$\text{h}^{-1}$] and concentration driving force $(C^* - C_L)$:

$$\text{OTR} = k_La\,(C^* - C_L) \quad [\text{mmol}/(\text{L}\cdot\text{h})].$$

At quasi-steady dissolved oxygen concentration $C_L$, OTR must match the cellular oxygen uptake rate $\text{OUR} = q_{O_2}\,X_v$, where $q_{O_2}$ is specific oxygen consumption (e.g., $\text{pmol}/(\text{cell}\cdot\text{h}) = \text{mmol}/(10^9\text{ cells}\cdot\text{h})$). Setting $\text{OTR} = \text{OUR}$ yields the minimum required mass-transfer coefficient:

$$k_La_{\min} = \frac{q_{O_2}\,X_v}{C^* - C_L}.$$

## 2. Van't Riet $k_La$ Correlation and Impeller Power Scaling

In turbulent stirred bioreactors, empirical Van't Riet correlations relate $k_La$ to gassed power input per liquid volume $(P_g/V)$ and superficial gas velocity $v_s = Q_g / A_{\text{tank}}$:

$$k_La = K\,\left(\frac{P_g}{V}\right)^{\alpha}\,v_s^{\beta},$$

with typical exponents $\alpha \approx 0.40\text{–}0.70$ and $\beta \approx 0.40\text{–}0.60$. Ungassed impeller power in the fully turbulent regime obeys $P = N_p\,\rho\,N^3\,D_i^5$, where $N_p$ is the impeller power number, $N$ is rotational speed [$\text{s}^{-1}$], and $D_i$ is impeller diameter.

## 3. Kolmogorov Microscale and Geometric Scale-Up Conflicts

Mammalian cells lack rigid cell walls and suffer hydrodynamic membrane damage when turbulent eddies shrink toward cell diameters ($12\text{–}20\,\mu\text{m}$). Energy dissipation per unit mass $\varepsilon = P_g / (\rho V)$ [$\text{m}^2/\text{s}^3$] sets the smallest viscous Kolmogorov eddy length scale $\eta$:

$$\eta = \left(\frac{\nu^3}{\varepsilon}\right)^{1/4}, \qquad \nu = \frac{\mu}{\rho}.$$

Safe operation generally maintains $\eta$ well above the cell diameter (typically $> 30\text{–}50\,\mu\text{m}$). Meanwhile, maximum local shear around impeller blades scales with impeller tip speed $v_{\text{tip}} = \pi N D_i$. Under geometric similarity ($V \propto D_i^3$), scaling from diameter $D_1$ to $D_2 = s D_1$ creates an unavoidable multi-criteria conflict:
- **Constant $P/V$:** Requires $N^3 D_i^2 = \text{const}$, so $N \propto s^{-2/3}$, causing $v_{\text{tip}} \propto s^{1/3}$ to **increase** and raising local tip shear at large scale.
- **Constant $v_{\text{tip}}$:** Requires $N \propto s^{-1}$, causing $P/V \propto N^3 D_i^2 \propto s^{-1}$ to **drop** inversely with scale, degrading $k_La$ and lengthening mixing time $\theta_{\text{mix}}$.
- **Constant $\text{Re}$:** Requires $N \propto s^{-2}$, dropping $P/V \propto s^{-4}$, which is practically unusable for oxygen delivery at production scale.

## 4. First-Principles Derivation: Two-Film Oxygen Transfer, Van't Riet Scale-Up Laws, and Kolmogorov Shear Bounds

### 4.1 Whitman Two-Film Resistance and Liquid-Side Oxygen Control

Consider an oxygen molecule transferring from a gas bubble at partial pressure $p_{O_2}$ across stagnant gas and liquid boundary films of mass-transfer coefficients $k_G$ and $k_L$ into bulk liquid at concentration $C_L$. Assuming instantaneous interfacial Henry equilibrium $p_i = H\,C_i$ (where $H$ is the Henry's-law constant and bulk equilibrium solubility is $C^* = p_{O_2}/H$), steady molar flux $N_{O_2}$ through both films in series satisfies:

$$N_{O_2} = k_G\,(p_{O_2} - p_i) = k_L\,(C_i - C_L) = K_L\,(C^* - C_L).$$

Eliminating the unobservable interfacial state $(p_i, C_i)$ gives the exact series resistance identity:

$$\frac{1}{K_L} = \frac{1}{k_L} + \frac{1}{H\,k_G}.$$

For sparingly soluble oxygen in water at $37\,^\circ\text{C}$, the dimensionless Henry partition ratio $H_{\text{cc}} = C_{\text{gas}}/C_{\text{liq}} \approx 38 \gg 1$ and gas-phase diffusivity exceeds liquid diffusivity by $\sim 10^4$, so $H k_G \gg k_L$ by more than two orders of magnitude. Consequently, gas-film resistance is negligible and overall transfer is strictly liquid-film controlled ($K_L \approx k_L$). Multiplying flux by specific gas–liquid interfacial area per unit liquid volume $a = 6\phi_g / d_{32}$ (where $\phi_g$ is gas holdup and $d_{32}$ is Sauter mean bubble diameter) produces the volumetric oxygen balance:

$$\frac{dC_L}{dt} = \text{OTR} - \text{OUR} = k_La\,(C^* - C_L) - q_{O_2}\,X_v.$$

In an abiotic gassing-out calibration ($X_v = 0$) starting from $C_L(0) = C_{L,0}$, exact integration gives $\ln\!\left(\frac{C^* - C_L(t)}{C^* - C_{L,0}}\right) = -k_La\,t$, allowing direct slope extraction of $k_La$ once probe response lag $\tau_p \ll (k_La)^{-1}$ is confirmed. Under active culture at quasi-steady dissolved oxygen ($dC_L/dt = 0$) above the critical hypoxia floor $C_{\text{crit}}$, oxygen transfer imposes a hard ceiling on supportable viable cell density:

$$X_{v,\max} = \frac{k_La\,(C^* - C_{\text{crit}})}{q_{O_2}}.$$

Raising headspace/sparge oxygen mole fraction $y_{O_2}$ (e.g., pure $\text{O}_2$ enrichment from $0.21$ to $1.00$) or hydrostatic pressure $P_{\text{tot}}(z) = P_{\text{head}} + \rho g z$ scales $C^*$ proportionally without altering turbulence, though excess $\text{O}_2$ enrichment without adequate air/$\text{N}_2$ sweep impairs $\text{CO}_2$ stripping.

### 4.2 Coupled Van't Riet $k_La$ and Geometric Scale-Up Exponents

Consider scaling a geometrically similar stirred bioreactor by linear factor $s = D_2 / D_1$ ($V_2 / V_1 = s^3$, tank cross-section $A_2 / A_1 = s^2$, impeller diameter $D_{i,2}/D_{i,1} = s$). In fully turbulent baffled vessels ($\text{Re}_i = \rho N D_i^2 / \mu > 10^4$), impeller power number $N_p$ is constant, so ungassed power density satisfies:

$$\frac{P}{V} \propto \frac{\rho\,N^3\,D_i^5}{D_i^3} = \rho\,N^3\,D_i^2.$$

Assuming gassed-to-ungassed power ratio $P_g / P$ is held approximately matched across scales, imposing a chosen hydrodynamic scale-up rule determines both $P_g/V$ and superficial gas velocity $v_s = Q_g / A_{\text{tank}}$:
- Under **constant volumetric aeration rate** ($\text{vvm} = Q_g / V = \text{const}$), gas flow scales as $Q_g \propto s^3$ while tank area scales as $s^2$, so superficial gas velocity increases linearly with tank height: $v_s \propto s$.
- Under **constant impeller tip speed** ($v_{\text{tip}} = \pi N D_i = \text{const}$), rotational speed drops as $N \propto s^{-1}$, forcing volumetric power density down as $P_g/V \propto s^{-3} s^2 = s^{-1}$.

Substituting both scale factors into Van't Riet's correlation $k_La = K (P_g/V)^\alpha v_s^\beta$ yields exact closed-form $k_La$ scale-up ratios:

$$\left.\frac{(k_La)_2}{(k_La)_1}\right|_{v_{\text{tip}},\,\text{vvm}} = s^{\beta - \alpha}, \qquad \left.\frac{(k_La)_2}{(k_La)_1}\right|_{P/V,\,\text{vvm}} = s^{\beta}, \qquad \left.\frac{(k_La)_2}{(k_La)_1}\right|_{v_{\text{tip}},\,v_s} = s^{-\alpha}.$$

Look closely at the first identity: when mammalian-cell shear protection constrains a large vessel to constant $v_{\text{tip}}$ at fixed vvm, $k_La$ actually **declines** with scale whenever $\alpha > \beta$ (typical of coalescing/protein-rich media where $\alpha \approx 0.55\text{–}0.70$, $\beta \approx 0.40\text{–}0.50$), even though $v_s$ rises linearly! Simultaneously, macromixing time scales inversely with impeller frequency ($\theta_m \propto N^{-1}$), growing as $s^{2/3}$ at constant $P/V$ and as $s^{1}$ at constant $v_{\text{tip}}$, producing vertical dissolved-oxygen and pH gradients in multi-thousand-liter vessels.

### 4.3 Kolmogorov Isotropic Turbulence Cascade and Cell-Damage Shear Bound

In Kolmogorov's 1941 cascade theory, mechanical energy injected by impeller blades at macroscale $L_e \sim D_i$ cascades without viscous loss through inertial eddies down to the dissipative microscale $\eta_K$, where local eddy Reynolds number reaches unity ($\text{Re}_K = v_K \eta_K / \nu = 1$) and kinetic energy converts to heat at rate $\varepsilon = P_g / (\rho V)$. Applying Buckingham-$\Pi$ dimensional analysis to $(\nu\text{ [m}^2\text{/s]}, \varepsilon\text{ [m}^2\text{/s}^3])$ uniquely determines the Kolmogorov length, velocity, time, and strain-rate scales:

$$\eta_K = \left(\frac{\nu^3}{\varepsilon}\right)^{1/4}, \qquad v_K = (\nu\,\varepsilon)^{1/4}, \qquad \tau_K = \left(\frac{\nu}{\varepsilon}\right)^{1/2}, \qquad \dot{\gamma}_K = \frac{1}{\tau_K} = \left(\frac{\varepsilon}{\nu}\right)^{1/2}.$$

The corresponding viscous micro-shear stress is $\tau_{\text{shear}} = \mu\,\dot{\gamma}_K = \sqrt{\rho\,\mu\,\varepsilon}$. Suspended mammalian cells experience minimal membrane tension from eddies much larger than their diameter ($\eta_K \gg d_{\text{cell}}$), because large eddies merely convect and rotate intact cells as rigid bodies. Conversely, when $\eta_K$ approaches $d_{\text{cell}}$ ($\eta_K \lesssim 1.5\text{–}2.0\,d_{\text{cell}}$), velocity differences across opposite poles of a single cell generate direct extensional and shear rupture. Inverting $\eta_K \ge \lambda_{\text{safe}}\,d_{\text{cell}}$ sets an explicit upper bound on tolerable local energy dissipation:

$$\varepsilon_{\max,\text{safe}} = \frac{\nu^3}{\left(\lambda_{\text{safe}}\,d_{\text{cell}}\right)^4}.$$

Crucially, turbulence inside stirred tanks is spatially inhomogeneous: local energy dissipation $\varepsilon_{\text{imp}}$ in the impeller discharge trailing vortices exceeds tank-average $\bar{\varepsilon} = P_g/(\rho V)$ by a factor $\Phi_{\varepsilon} = \varepsilon_{\text{imp}}/\bar{\varepsilon} \approx 10\text{–}50$ (lowest for low-shear axial hydrofoils, highest for radial Rushton turbines). Consequently, the minimum eddy length experienced by cells passing through the impeller swept zone shrinks by $\Phi_{\varepsilon}^{-1/4}$ while local shear stress amplifies by $\Phi_{\varepsilon}^{1/2}$.

## 5. Worked Example: Synthetic $k_La$ and Kolmogorov Eddy Scale

Consider a synthetic mammalian culture at $X_v = 20.0 \times 10^6\text{ cells/mL}$ with $q_{O_2} = 0.300\text{ pmol}/(\text{cell}\cdot\text{h})$, saturation $C^* = 0.210\text{ mmol/L}$, and target dissolved oxygen $C_L = 0.060\text{ mmol/L}$. Liquid properties are $\rho = 1005\text{ kg/m}^3$ and $\mu = 1.15 \times 10^{-3}\text{ Pa}\cdot\text{s}$, with gassed power density $P_g/V = 60.0\text{ W/m}^3$:

1. **OUR and required $k_La$:** $\text{OUR} = 0.300 \times 20.0 = 6.00\text{ mmol}/(\text{L}\cdot\text{h})$, requiring $k_La = \frac{6.00}{0.210 - 0.060} = 40.0\text{ h}^{-1}$.
2. **Bulk Kolmogorov eddy length and shear rate:** $\nu = \frac{1.15\times 10^{-3}}{1005} = 1.144 \times 10^{-6}\text{ m}^2/\text{s}$ and $\bar{\varepsilon} = \frac{60.0}{1005} = 0.05970\text{ m}^2/\text{s}^3$, so:
   $$\eta_K = \left(\frac{(1.144\times 10^{-6})^3}{0.05970}\right)^{1/4} = 7.08 \times 10^{-5}\text{ m} = 70.8\,\mu\text{m},$$
   with bulk shear rate $\dot{\gamma}_K = (0.05970 / 1.144\times 10^{-6})^{1/2} = 228.4\text{ s}^{-1}$ and stress $\tau_{\text{shear}} = 0.263\text{ Pa}$.
3. **Impeller-zone hotspot check:** If local blade-tip dissipation reaches $\varepsilon_{\text{imp}} = 25\,\bar{\varepsilon} = 1.493\text{ m}^2/\text{s}^3$, local microscale contracts by $25^{-1/4} = 0.447$ to $\eta_{K,\min} = 31.7\,\mu\text{m}$ (still above a $15\,\mu\text{m}$ cell diameter) while local viscous stress rises $5\times$ to $1.31\text{ Pa}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Scale-Up Criterion ($D_2 = s D_1$) | Impeller Speed $N$ | Tip Speed $v_{\text{tip}}$ | Power Density $P/V$ | Mixing Time $\theta_m$ | $k_La$ (at const. vvm) |
| --- | --- | --- | --- | --- | --- |
| Constant $P/V$ | $s^{-2/3}$ | $s^{+1/3}$ | $1$ | $s^{+2/3}$ | $s^{\beta}$ (rises) |
| Constant $v_{\text{tip}}$ | $s^{-1}$ | $1$ | $s^{-1}$ | $s^{+1}$ | $s^{\beta - \alpha}$ (falls if $\alpha > \beta$) |
| Constant mixing time $\theta_m$ | $1$ | $s^{+1}$ | $s^{+2}$ | $1$ | $s^{2\alpha + \beta}$ (extreme shear) |
| Constant impeller $\text{Re}_i$ | $s^{-2}$ | $s^{-1}$ | $s^{-4}$ | $s^{+2}$ | $s^{\beta - 4\alpha}$ (hypoxic collapse) |
| Constant bulk $\eta_K$ | $s^{-2/3}$ | $s^{+1/3}$ | $1$ | $s^{+2/3}$ | Matches constant $P/V$ |
| Pure $\text{O}_2$ enrichment (fixed hydro.) | $1$ | $1$ | $1$ | $1$ | Fixed $k_La$; $C^*$ up to $4.76\times$ |

## 7. Model Breakdown & Process Confounders

Standard two-film Van't Riet and isotropic Kolmogorov correlations break down under four bioprocess confounders:
1. **Bubble-bursting shear at the headspace interface:** In mammalian cultures sparged with micro-bubbles, energy dissipation during bubble film rupture at the air–liquid free surface can exceed bulk impeller $\bar{\varepsilon}$ by $10^3\text{–}10^4\times$ ($\eta_K < 5\,\mu\text{m}$); nonionic poloxamer surfactants mitigate cell-bubble attachment rather than impeller turbulence.
2. **Dissolved $\text{CO}_2$ stripping bottleneck at production scale:** Tall production bioreactors ($> 2000\text{ L}$) experience elevated hydrostatic pressure at the sparger and longer liquid circulation paths; reducing air sparge rate via pure $\text{O}_2$ enrichment satisfies OTR yet starves gas-phase sweep, driving $p\text{CO}_2 > 120\text{–}150\text{ mmHg}$ and depressing growth and glycosylation quality.
3. **Antifoam and surfactant $k_La$ suppression:** Adding silicone antifoam or poloxamer rigidifies bubble interfaces and promotes bubble coalescence, lowering both liquid film coefficient $k_L$ and specific area $a$ by $20\text{–}50\%$ at constant $P_g/V$ and $v_s$.
4. **Non-operational scope boundaries:** All $k_La$, power density, and Kolmogorov shear calculations are synthetic engineering approximations; no commercial vessel ASME certifications, sterile facility validations, or clinical production claims are supplied.
