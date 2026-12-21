# Krogh Cylinder Oxygen Transport and Tissue Diffusion-Reaction Bounds

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Cylindrical Diffusion-Reaction Balance (Krogh-Erlang Model)

Designing vascularized tissue scaffolds, hollow-fiber bioreactors, and perfused microphysiological chips requires sizing inter-channel spacing so metabolically active cells receive sufficient dissolved oxygen by radial diffusion from perfused conduits. In the classical **Krogh cylinder** idealization, a periodic hexagonal array of parallel capillaries or hollow fibers is approximated by non-overlapping coaxial tissue cylinders, each consisting of a central capillary boundary at radius $R_c$ surrounded by a metabolizing tissue annulus extending to outer radius $R_t$.

Assuming steady-state, purely radial Fickian diffusion with constant effective tissue diffusivity $D$ ($\text{m}^2/\text{s}$) and spatially uniform zero-order volumetric oxygen consumption rate $Q_0$ (often denoted $M_0$ in transport textbooks, with units $\text{mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$), radial species conservation obeys the cylindrical diffusion-reaction boundary-value problem:

$$\frac{1}{r}\frac{d}{dr}\left(r\frac{dC}{dr}\right) = \frac{Q_0}{D}, \qquad R_c \le r \le R_t,$$

subject to two boundary conditions:
- **Dirichlet capillary-wall concentration:** $C(R_c) = C_0$ (set by local dissolved blood or perfusate oxygen partial pressure via Henry's law $C_0 = \alpha_{\text{O}_2} P_{\text{O}_2}$).
- **Neumann outer symmetry (zero-flux) condition:** $\left.\frac{dC}{dr}\right|_{r = R_t} = 0$, expressing that adjacent Krogh cylinders draw oxygen from their own capillaries with zero net flux across the shared midpoint plane $r = R_t$.

## 2. First-Principles Derivation: Exact Radial Profile, Hypoxic Radius, and Axial Depletion

### 2.1 Annular Shell Balance and Closed-Form Radial Profile

Consider a thin coaxial cylindrical shell of inner radius $r$, thickness $\Delta r$, and axial length $\Delta z$. The net diffusive molar flow rate entering at $r$ minus leaving at $r + \Delta r$ must balance the volumetric metabolic consumption inside shell volume $2\pi r\,\Delta r\,\Delta z$:

$$\left.(2\pi r\,\Delta z\,J_r)\right|_r - \left.(2\pi r\,\Delta z\,J_r)\right|_{r+\Delta r} = Q_0\,(2\pi r\,\Delta r\,\Delta z).$$

Dividing by $2\pi\,\Delta r\,\Delta z$, taking $\Delta r \to 0$, and substituting Fick's first law $J_r = -D\frac{dC}{dr}$ directly yields the Krogh–Erlang ODE $\frac{d}{dr}\left(r\frac{dC}{dr}\right) = \frac{Q_0}{D} r$. Integrating once with respect to $r$ produces:

$$r\frac{dC}{dr} = \frac{Q_0}{2D} r^2 + A_1.$$

Enforcing the outer zero-flux symmetry condition $\left.\frac{dC}{dr}\right|_{r = R_t} = 0$ immediately determines the integration constant $A_1 = -\frac{Q_0 R_t^2}{2D}$, so:

$$\frac{dC}{dr} = \frac{Q_0}{2D}\left(r - \frac{R_t^2}{r}\right) \le 0 \quad \text{for all } R_c \le r \le R_t.$$

Because $r \le R_t$, the radial gradient is strictly non-positive everywhere, proving that concentration decreases monotonically outward from $R_c$ to its global minimum at $R_t$. Evaluating Fick's law at the capillary wall $r = R_c$ yields the required inward capillary-wall flux:

$$J(R_c) = -D\left.\frac{dC}{dr}\right|_{r = R_c} = \frac{Q_0\left(R_t^2 - R_c^2\right)}{2 R_c}.$$

Multiplying by capillary circumference $2\pi R_c$ recovers $2\pi R_c J(R_c) = \pi(R_t^2 - R_c^2)Q_0$, verifying global conservation per unit axial length independent of diffusivity $D$. Separating variables and integrating from $R_c$ to $r$ with $C(R_c) = C_0$ gives the exact **Krogh–Erlang radial concentration profile**:

$$C(r) = C_0 + \frac{Q_0}{2D}\int_{R_c}^r \left(\xi - \frac{R_t^2}{\xi}\right)d\xi = C_0 + \frac{Q_0}{4D}\left(r^2 - R_c^2\right) - \frac{Q_0 R_t^2}{2D}\ln\left(\frac{r}{R_c}\right).$$

### 2.2 Outer Drop, Dimensionless Damköhler Scaling, and Critical Hypoxic Radius $R_{\text{crit}}$

Evaluating $C(r)$ at $r = R_t$ defines the total radial concentration drop $\Delta C_{\text{drop}} = C_0 - C(R_t)$:

$$\Delta C_{\text{drop}} = \frac{Q_0 R_t^2}{4D}\left[2\ln\left(\frac{R_t}{R_c}\right) - 1 + \left(\frac{R_c}{R_t}\right)^2\right].$$

Introducing the dimensionless **diffusion-reaction Damköhler number** $Da = \frac{Q_0 R_t^2}{D C_0}$ and aspect ratio $\beta = R_t / R_c > 1$, the normalized outer concentration collapses to a universal dimensionless law:

$$\frac{C(R_t)}{C_0} = 1 - \frac{Da}{4}\left(2\ln\beta - 1 + \beta^{-2}\right).$$

An anoxic zone develops at the outer perimeter whenever $C(R_t) \le 0$. Setting $C(R_{\text{crit}}) = 0$ defines the **critical hypoxic radius** $R_{\text{crit}}$ as the unique root exceeding $R_c$ of the transcendental equation:

$$\frac{Q_0\,R_{\text{crit}}^2}{4D}\left[2\ln\left(\frac{R_{\text{crit}}}{R_c}\right) - 1 + \left(\frac{R_c}{R_{\text{crit}}}\right)^2\right] = C_0,$$

equivalently $Da_{\text{crit}}(\beta) = \frac{4}{2\ln\beta - 1 + \beta^{-2}}$. For typical bioreactor ratios $\beta = 10$, $2\ln(10) - 1 + 0.01 = 3.615$, capping $Da_{\text{crit}} = 1.106$; even when $Da$ is order unity, cylindrical geometric divergence makes the outer annulus go anoxic faster than a planar slab (where $C_{\text{slab}}(L) = C_0 - Q_0 L^2/(2D)$ allows $Da_{\text{slab,crit}} = 2$). Notice also the steep geometric penalty: because $\Delta C_{\text{drop}}$ scales as $R_t^2 \ln(R_t/R_c)$, doubling the inter-capillary spacing multiplies the oxygen drop by more than a factor of $4$.

### 2.3 Axial Convective-Diffusive Depletion Coupling and the Venous Lethal Corner

In a perfused channel of finite length $L$ carrying volumetric flow rate $Q_{\text{cap}}$, radial uptake strips dissolved oxygen out of the lumen along the axial coordinate $z \in [0, L]$. Neglecting axial diffusion relative to convection (valid whenever axial Péclet number $\mathrm{Pe}_z = \bar{v} L / D \gg 1$), a steady differential mass balance on a capillary slice $\Delta z$ gives:

$$Q_{\text{cap}}\frac{d C_{\text{tot}}(z)}{dz} = -2\pi R_c\,J(R_c, z) = -\pi\left(R_t^2 - R_c^2\right) Q_0,$$

where $C_{\text{tot}}(z)$ is total oxygen carried per unit perfusate volume. For an acellular buffer or plasma-like perfusate ($C_{\text{tot}} = C_b(z)$) feeding an unstarved zero-order tissue annulus ($C(r, z) > 0$ everywhere), the right-hand side is constant, integrating directly to a linear axial depletion profile:

$$C_b(z) = C_{\text{in}} - \frac{\pi\left(R_t^2 - R_c^2\right) Q_0}{Q_{\text{cap}}}\,z.$$

When carrier hemoglobin (or synthetic oxygen-binding perfluorocarbon/carrier molecules) is present, $C_{\text{tot}}(z) = C_b(z) + C_{\text{Hb,max}}\,\theta(C_b)$ with Hill binding saturation $\theta(C_b) = \frac{C_b^n}{C_{50}^n + C_b^n}$, so the carrier acts as an oxygen buffer that flattens $\frac{dC_b}{dz} = \frac{dC_{\text{tot}}/dz}{1 + C_{\text{Hb,max}}\,\theta'(C_b)}$ by the local slope factor $1 + C_{\text{Hb,max}}\,\theta'(C_b) \gg 1$. Because radial diffusion is quasi-steady at each axial slice ($\tau_{\text{rad}} = R_t^2/D \ll L/\bar{v}$), superimposing radial drop onto axial depletion identifies the **venous lethal corner** at $(r = R_t,\,z = L)$ as the single lowest-concentration point in the entire construct:

$$C_{\text{lethal}} = C(R_t, L) = C_{\text{in}} - \frac{\pi\left(R_t^2 - R_c^2\right) Q_0 L}{Q_{\text{cap}}} - \frac{Q_0 R_t^2}{4D}\left[2\ln\left(\frac{R_t}{R_c}\right) - 1 + \left(\frac{R_c}{R_t}\right)^2\right].$$

Ensuring $C_{\text{lethal}} > C_{\min}$ simultaneously constrains both channel spacing $R_t$ (radial diffusion) and flow-to-length ratio $Q_{\text{cap}}/L$ (axial convective capacity).

## 3. Quantitative Scaling & Regime Comparison Table

| Transport Regime | Dimensionless Group | Governing Relation | Design Validity Bound | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| Radial diffusion-limited annulus | Damköhler $Da = \frac{Q_0 R_t^2}{D C_0}$ | $\frac{C(R_t)}{C_0} = 1 - \frac{Da}{4}(2\ln\beta - 1 + \beta^{-2})$ | $Da < \frac{4}{2\ln\beta - 1 + \beta^{-2}}$ | Outer perimeter becomes anoxic ($R_t > R_{\text{crit}}$) |
| Axial convective depletion | Axial extraction $\frac{\pi(R_t^2 - R_c^2) Q_0 L}{Q_{\text{cap}} C_{\text{in}}}$ | $C_b(L) = C_{\text{in}} - \frac{\pi(R_t^2 - R_c^2)Q_0 L}{Q_{\text{cap}}}$ | $\mathrm{Pe}_z = \frac{\bar{v}L}{D} \gg 1$; no starvation | Venous end starves even when inlet radial $Da \ll 1$ |
| Planar slab vs. cylindrical Krogh | Curvature aspect $\beta = R_t / R_c$ | $\frac{\Delta C_{\text{cyl}}}{\Delta C_{\text{slab}}} \approx \frac{2\ln\beta - 1}{2(1 - \beta^{-1})^2}$ | $\beta \to 1$ recovers planar slab | Planar approximation vastly underpredicts drop for $\beta \ge 5$ |
| Michaelis–Menten saturation | Half-saturation $K_m / C_0$ | $Q(C) = \frac{Q_{\max} C}{K_m + C}$ | Zero-order valid only for $C(R_t) \gg K_m$ | Zero-order model predicts unphysical negative $C(r)$ |
| Carrier-buffered perfusate | Buffer slope $1 + C_{\text{Hb,max}}\theta'(C_b)$ | $\frac{dC_b}{dz} = \frac{-\pi(R_t^2 - R_c^2)Q_0}{Q_{\text{cap}}(1 + C_{\text{Hb,max}}\theta')}$ | Local chemical equilibrium | Acellular media require $30\text{–}50\times$ higher $Q_{\text{cap}}$ |

## 4. Worked Example: Tissue Cartridge Radial Drop, Hypoxic Radius, and Axial Depletion

Evaluate a synthetic perfused hepatic tissue construct with capillary radius $R_c = 4.0\ \mu\text{m}$, outer Krogh cylinder radius $R_t = 40.0\ \mu\text{m}$ ($\beta = 10.0$), inlet interface concentration $C_0 = 0.120\text{ mol/m}^3$ ($0.120\text{ mM}$), effective diffusivity $D = 2.00 \times 10^{-9}\text{ m}^2/\text{s}$, and uniform uptake $Q_0 = 0.080\text{ mol}/(\text{m}^3\cdot\text{s})$:

1. **Radial concentration drop and Damköhler number at the inlet ($z = 0$):**
   $$\Delta C_{\text{drop}} = \frac{0.080 \times (40.0 \times 10^{-6})^2}{4 \times 2.00 \times 10^{-9}}\left[2\ln(10.0) - 1 + 0.10^2\right] = 0.0160 \times 3.6152 = 0.05784\text{ mM},$$
   $$C(R_t, 0) = 0.120 - 0.05784 = 0.06216\text{ mM}, \qquad Da = \frac{0.080 \times (40.0 \times 10^{-6})^2}{2.00 \times 10^{-9} \times 0.120} = 0.5333.$$
2. **Capillary wall flux:**
   $$J(R_c) = \frac{0.080\left[(40.0 \times 10^{-6})^2 - (4.0 \times 10^{-6})^2\right]}{2(4.0 \times 10^{-6})} = 1.584 \times 10^{-5}\text{ mol}/(\text{m}^2\cdot\text{s}).$$
3. **Critical hypoxic radius $R_{\text{crit}}$ at $z = 0$:** Solving $\frac{0.080 R_{\text{crit}}^2}{8.00 \times 10^{-9}}\left[2\ln(R_{\text{crit}}/4.0\ \mu\text{m}) - 1 + (4.0\ \mu\text{m}/R_{\text{crit}})^2\right] = 0.120$ numerically gives $R_{\text{crit}} = 53.50\ \mu\text{m}$—only $33.8\%$ wider than the nominal $40.0\ \mu\text{m}$ radius!
4. **Axial depletion check:** If an acellular perfusate flows at $Q_{\text{cap}} = 2.00 \times 10^{-12}\text{ m}^3/\text{s}$ through length $L = 500\ \mu\text{m}$, axial drop is:
   $$\Delta C_{\text{axial}} = \frac{\pi\left[(40.0 \times 10^{-6})^2 - (4.0 \times 10^{-6})^2\right]\,(0.080)(500 \times 10^{-6})}{2.00 \times 10^{-12}} = 0.09953\text{ mM},$$
   driving the lumen wall at $z = L$ down to $0.02047\text{ mM} < \Delta C_{\text{drop}}$ and starving the venous lethal corner unless flow $Q_{\text{cap}}$ is raised or an oxygen carrier is added.

## 5. Model Breakdown & Engineering Confounders

1. **Zero-order breakdown and Michaelis–Menten nonlinearity:** As $C(r)$ falls toward the cellular Michaelis constant $K_m$ ($\sim 1\text{–}5\ \mu\text{M}$), actual uptake slows via $Q(C) = Q_{\max} C/(K_m + C)$, making the zero-order Krogh equation overestimate the anoxic core size and produce unphysical negative concentrations if $R_t > R_{\text{crit}}$.
2. **Lumen-side mass-transfer resistance (intracapillary Sherwood limit):** The boundary condition $C(R_c) = C_0$ ignores radial concentration gradients inside the perfusate lumen and across a finite-thickness hollow-fiber polymer wall, both of which lower the true tissue-interface concentration.
3. **Axial diffusion and countercurrent capillary shunting:** At low flow rates ($\mathrm{Pe}_z \lesssim 5$) or in closely spaced countercurrent vessel pairs, axial conduction and diffusive shunting between arterial and venous ends violate the uncoupled 1D slice approximation.
4. **Spatial heterogeneity of cell density and ECM tortuosity:** Proliferating cell clusters near channel walls locally raise $Q_0$ and lower effective diffusivity $D_{\text{eff}} = (\phi / \tau) D_0$, shrinking $R_{\text{crit}}$ over multi-day bioreactor culture.

All parameters and construct geometries in this module are original synthetic transport benchmarks and carry no clinical implantation, therapeutic perfusion dosing, or regulatory qualification claims.
