# Steady One-Dimensional Conduction and Thermal Resistance Networks

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational pressure-vessel certification or clinical thermal-therapy claims.

## 1. Fourier's Law and Continuum Energy Conservation

Conduction transports thermal energy down temperature gradients through molecular collisions in fluids, phonon lattice vibrations in dielectrics, and free-electron scattering in metals without bulk macroscopic motion. Formulated empirically by Jean-Baptiste Joseph Fourier, the conductive heat flux vector $\mathbf{q}''$ ($\text{W/m}^2$) in an isotropic medium is linearly proportional to the negative local temperature gradient:

$$\mathbf{q}'' = -k\,\nabla T,$$

where $k$ ($\text{W}/(\text{m}\cdot\text{K})$) is thermal conductivity—a strictly positive thermophysical property whose minus sign enforces heat flow from high to low temperature in accordance with the Second Law of Thermodynamics. In general, $k$ spans nearly five orders of magnitude across engineering media: from stagnant gases and aerogels ($0.015\text{–}0.04\text{ W}/(\text{m}\cdot\text{K})$) and polymeric insulators ($0.1\text{–}0.4\text{ W}/(\text{m}\cdot\text{K})$) through structural ceramics ($1\text{–}30\text{ W}/(\text{m}\cdot\text{K})$) to pure metals such as aluminum and copper ($200\text{–}400\text{ W}/(\text{m}\cdot\text{K})$).

When conduction operates in steady state ($\partial T/\partial t = 0$) with zero internal heat generation ($\dot{q} = 0$) along a single orthogonal coordinate, total heat rate $q$ ($\text{W}$) is spatially conserved across every isothermal surface. This invariance yields an exact mathematical isomorphism with DC electrical circuits: temperature difference $\Delta T$ acts as voltage, heat rate $q$ acts as current, and geometry-dependent thermal resistance $R_{\text{th}} = \Delta T / q$ ($\text{K/W}$) replaces electrical resistance.

## 2. First-Principles Derivation

### 2.1 Heat Diffusion PDE in Planar, Cylindrical, and Spherical Coordinates

Apply conservation of thermal energy to a stationary differential control volume $dV$ of density $\rho$, specific heat $c_p$, and volumetric heat generation rate $\dot{q}$ ($\text{W/m}^3$): net conductive inflow minus outflow plus internal generation equals the rate of thermal energy storage:

$$-\nabla \cdot \mathbf{q}'' + \dot{q} = \rho c_p \frac{\partial T}{\partial t}.$$

Substituting Fourier's law $\mathbf{q}'' = -k\,\nabla T$ yields the general heat diffusion equation $\nabla \cdot (k\,\nabla T) + \dot{q} = \rho c_p\,\partial T/\partial t$. For uniform constant conductivity $k$, dividing by $k$ introduces the **thermal diffusivity** $\alpha = k / (\rho c_p)$ ($\text{m}^2/\text{s}$), which measures how rapidly temperature disturbances diffuse relative to local sensible heat capacity:

$$\nabla^2 T + \frac{\dot{q}}{k} = \frac{1}{\alpha}\frac{\partial T}{\partial t}.$$

Writing the divergence of the 1D conductive flux across orthogonal differential shells of cross-sectional area $A(\xi)$ (where $A(x) = A$ for a plane wall, $A(r) = 2\pi r L$ for a cylinder of length $L$, and $A(r) = 4\pi r^2$ for a sphere) yields a unified 1D coordinate family with geometric index $n \in \{0, 1, 2\}$:

$$\frac{1}{\xi^n}\frac{\partial}{\partial \xi}\left(k\,\xi^n \frac{\partial T}{\partial \xi}\right) + \dot{q} = \rho c_p \frac{\partial T}{\partial t}, \qquad n = \begin{cases} 0 & \text{planar } (\xi = x), \\ 1 & \text{cylindrical } (\xi = r), \\ 2 & \text{spherical } (\xi = r). \end{cases}$$

Evaluating $n = 0, 1, 2$ explicitly gives the three canonical 1D heat diffusion PDEs:
- **Planar ($n = 0$):** $\frac{\partial^2 T}{\partial x^2} + \frac{\dot{q}}{k} = \frac{1}{\alpha}\frac{\partial T}{\partial t}$.
- **Cylindrical ($n = 1$):** $\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial T}{\partial r}\right) + \frac{\dot{q}}{k} = \frac{1}{\alpha}\frac{\partial T}{\partial t}$.
- **Spherical ($n = 2$):** $\frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial T}{\partial r}\right) + \frac{\dot{q}}{k} = \frac{1}{\alpha}\frac{\partial T}{\partial t}$.

### 2.2 Integration to Thermal Resistance Networks and Composite Bounds

At steady state with $\dot{q} = 0$ and constant $k$, the differential balance $\frac{d}{d\xi}\left(\xi^n \frac{dT}{d\xi}\right) = 0$ states that the total heat rate $q = -k A(\xi)\,\frac{dT}{d\xi}$ is strictly constant across the domain. Separating variables and integrating from inner boundary $(\xi_1, T_1)$ to outer boundary $(\xi_2, T_2)$ produces the exact temperature distribution and conductive resistance $R_{\text{th}} = (T_1 - T_2)/q$ for all three geometries:

1. **Plane wall** ($x \in [0, L]$, constant area $A$):
   $$q \int_0^L \frac{dx}{k A} = -\int_{T_1}^{T_2} dT \implies T(x) = T_1 - (T_1 - T_2)\frac{x}{L}, \qquad R_{\text{wall}} = \frac{L}{k A}.$$
2. **Hollow cylindrical shell** ($r \in [r_1, r_2]$, length $L$, area $2\pi r L$):
   $$q \int_{r_1}^{r_2} \frac{dr}{2\pi k L r} = T_1 - T_2 \implies T(r) = T_1 - (T_1 - T_2)\frac{\ln(r / r_1)}{\ln(r_2 / r_1)}, \qquad R_{\text{cyl}} = \frac{\ln(r_2 / r_1)}{2\pi k L}.$$
   Because area increases linearly with $r$, heat flux $q''_r = q/(2\pi r L)$ drops as $1/r$ and the temperature gradient $|dT/dr|$ is steepest at the inner surface $r_1$.
3. **Hollow spherical shell** ($r \in [r_1, r_2]$, area $4\pi r^2$):
   $$q \int_{r_1}^{r_2} \frac{dr}{4\pi k r^2} = T_1 - T_2 \implies T(r) = T_1 - (T_1 - T_2)\frac{r_1^{-1} - r^{-1}}{r_1^{-1} - r_2^{-1}}, \qquad R_{\text{sph}} = \frac{1}{4\pi k}\left(\frac{1}{r_1} - \frac{1}{r_2}\right).$$
   Notice that even as $r_2 \to \infty$, $R_{\text{sph}} \to 1/(4\pi k r_1)$ remains finite—explaining why a small heated sphere in a stagnant infinite medium sustains nonzero steady conduction ($Nu_D = 2$), whereas an infinite cylinder ($R_{\text{cyl}} \to \infty$) does not.

Coupling solid layers to convective fluids via Newton's law of cooling $q = h A (T_s - T_\infty)$ adds series resistances $R_{\text{conv}} = 1/(h A)$, while microscopic surface asperities between mating solids add thermal contact resistance $R_c = R''_{t,c}/A$ producing a discontinuous temperature jump $\Delta T_c = q R''_{t,c}/A$. In a series stack, every element carries identical $q$, so total resistance sums linearly ($R_{\text{tot}} = \sum R_i$). When a composite wall contains side-by-side materials of distinct conductivities, heat bends laterally in 2D; two 1D approximations rigorously bracket the true 2D effective resistance:
- **Isothermal transverse planes (lower bound $R_{\text{iso}}$):** forces parallel slices within each layer to share identical interface temperatures, minimizing resistance ($R_{\text{slice}}^{-1} = \sum R_j^{-1}$).
- **Adiabatic longitudinal partitions (upper bound $R_{\text{ad}}$):** blocks all cross-flow between parallel lanes, maximizing resistance ($R_{\text{ad}}^{-1} = \sum R_{\text{lane}}^{-1}$).

By the Cauchy–Schwarz inequality applied to harmonic versus arithmetic averages, $R_{\text{iso}} \le R_{\text{exact},2D} \le R_{\text{ad}}$, with equality only when conductivity ratios match across every layer.

### 2.3 Critical Radius of Insulation: Calculus Proof and Peak Enhancement Ratio

Wrapping a bare cylinder of radius $r_i$ with insulation of conductivity $k_{\text{ins}}$ out to outer radius $r_o$ in an external fluid with coefficient $h_o$ sets up a competition: conductive resistance rises logarithmically while exterior convective resistance falls inversely with surface area $2\pi r_o L$. Total outer thermal resistance per unit length is:

$$R'_{\text{tot}}(r_o) = \frac{\ln(r_o / r_i)}{2\pi k_{\text{ins}}} + \frac{1}{2\pi r_o h_o}.$$

Differentiating with respect to $r_o$ and setting the stationary condition equal to zero yields:

$$\frac{dR'_{\text{tot}}}{dr_o} = \frac{1}{2\pi k_{\text{ins}} r_o} - \frac{1}{2\pi h_o r_o^2} = \frac{1}{2\pi r_o^2}\left(\frac{r_o}{k_{\text{ins}}} - \frac{1}{h_o}\right) = 0 \implies r_{cr,\text{cyl}} = \frac{k_{\text{ins}}}{h_o}.$$

Checking the second derivative proves that this stationary point is a **strict minimum of resistance** (and therefore a **strict maximum of heat loss**):

$$\frac{d^2 R'_{\text{tot}}}{dr_o^2} = -\frac{1}{2\pi k_{\text{ins}} r_o^2} + \frac{1}{\pi h_o r_o^3} \implies \left.\frac{d^2 R'_{\text{tot}}}{dr_o^2}\right|_{r_o = r_{cr,\text{cyl}}} = \frac{1}{2\pi k_{\text{ins}} r_{cr,\text{cyl}}^2} > 0.$$

Repeating the identical calculus proof for an insulated sphere of outer radius $r_o$ with $R_{\text{tot}}(r_o) = \frac{1}{4\pi k_{\text{ins}}}(r_i^{-1} - r_o^{-1}) + \frac{1}{4\pi r_o^2 h_o}$ gives:

$$\frac{dR_{\text{tot}}}{dr_o} = \frac{1}{4\pi k_{\text{ins}} r_o^2} - \frac{1}{2\pi h_o r_o^3} = 0 \implies r_{cr,\text{sph}} = \frac{2 k_{\text{ins}}}{h_o}, \qquad \left.\frac{d^2 R_{\text{tot}}}{dr_o^2}\right|_{r_{cr,\text{sph}}} = \frac{1}{4\pi k_{\text{ins}} r_{cr,\text{sph}}^3} > 0.$$

Whenever a bare cylindrical wire or tube satisfies $r_i < r_{cr,\text{cyl}}$, adding insulation increases heat loss until $r_o = r_{cr,\text{cyl}}$. Dividing the bare convective resistance $R'_{\text{bare}} = 1/(2\pi r_i h_o)$ by the minimum resistance $R'_{\text{tot}}(r_{cr,\text{cyl}})$ yields the exact closed-form peak heat-loss enhancement ratio:

$$\frac{q'_{cr}}{q'_{\text{bare}}} = \frac{R'_{\text{bare}}}{R'_{\text{tot}}(r_{cr,\text{cyl}})} = \frac{1 / (2\pi r_i h_o)}{\frac{\ln(r_{cr}/r_i)}{2\pi k_{\text{ins}}} + \frac{1}{2\pi r_{cr} h_o}} = \frac{r_{cr} / r_i}{1 + \ln(r_{cr} / r_i)} > 1 \qquad \text{for all } r_{cr} > r_i.$$

Heat loss only drops below the bare-wire value once $r_o$ exceeds the break-even radius $r_{\text{be}} > r_{cr}$ defined implicitly by $\ln(r_{\text{be}}/r_i) = r_{cr}(r_i^{-1} - r_{\text{be}}^{-1})$.

## 3. Quantitative Scaling and Regime Comparison

| Geometry / Regime | Exact Temperature Profile $T(\xi)$ | Thermal Resistance $R_{\text{th}}$ | Critical Radius / Limit | Dominant Physical Control |
| --- | --- | --- | --- | --- |
| Planar wall ($n = 0$) | Linear in $x$ | $L / (k A)$ | No critical thickness ($A$ fixed) | Insulation always reduces $q$ |
| Hollow cylinder ($n = 1$) | Logarithmic in $r$ | $\ln(r_2 / r_1) / (2\pi k L)$ | $r_{cr,\text{cyl}} = k_{\text{ins}} / h_o$ | Inner-radius flux concentration; $R_{\text{cyl}} \to \infty$ as $r_2 \to \infty$ |
| Hollow sphere ($n = 2$) | Hyperbolic in $1/r$ | $(r_1^{-1} - r_2^{-1}) / (4\pi k)$ | $r_{cr,\text{sph}} = 2 k_{\text{ins}} / h_o$ | Finite infinite-medium limit $1/(4\pi k r_1)$ |
| Thin shell ($r_2 - r_1 = \delta \ll r_1$) | Quasi-linear ($\ln(1 + \delta/r_1) \approx \delta/r_1$) | Reduces to $\delta / (k A_{\text{mean}})$ | Curvature error $\mathcal{O}\left((\delta/r_1)^2\right)$ | Planar approximation valid when $\delta / r_1 < 0.1$ |
| Interface contact ($R''_{t,c}$) | Step jump $\Delta T_c = q'' R''_{t,c}$ | $R''_{t,c} / A$ ($10^{-5}\text{–}10^{-3}\text{ m}^2\cdot\text{K/W}$) | Decreases with contact pressure | Micro-asperity constriction and interstitial gas conductivity |
| Parallel 2D composite | Non-1D curved isotherms | $R_{\text{iso}} \le R_{\text{exact},2D} \le R_{\text{ad}}$ | Bounds diverge as $k_A/k_B \gg 1$ | Lateral thermal bridging across high-$k$ studs |

## 4. Worked Example: Composite Furnace Wall and Cylindrical Pipe

Consider a synthetic planar wall ($A = 2.00\text{ m}^2$) separating hot gas at $T_{\infty,1} = 900.0\text{ K}$ ($h_1 = 40.0\text{ W}/(\text{m}^2\cdot\text{K})$) from ambient air at $T_{\infty,2} = 300.0\text{ K}$ ($h_2 = 10.0\text{ W}/(\text{m}^2\cdot\text{K})$). The wall consists of a $0.050\text{ m}$ refractory layer ($k_A = 1.25\text{ W}/(\text{m}\cdot\text{K})$) and a $0.100\text{ m}$ insulation layer ($k_B = 0.250\text{ W}/(\text{m}\cdot\text{K})$) with interface contact resistance $R''_{t,c} = 0.0050\text{ m}^2\cdot\text{K/W}$:

1. **Resistances:** $R_{\text{conv},1} = \frac{1}{40.0(2.00)} = 0.0125\text{ K/W}$, $R_A = \frac{0.050}{1.25(2.00)} = 0.0200\text{ K/W}$, $R_c = \frac{0.0050}{2.00} = 0.0025\text{ K/W}$, $R_B = \frac{0.100}{0.250(2.00)} = 0.2000\text{ K/W}$, and $R_{\text{conv},2} = \frac{1}{10.0(2.00)} = 0.0500\text{ K/W}$.
2. **Total resistance and heat rate:** $R_{\text{tot}} = 0.2850\text{ K/W}$ (with insulation layer $B$ supplying $70.2\%$ of total resistance), giving $q = \frac{900.0 - 300.0}{0.2850} = 2105.3\text{ W}$ and interface temperature jump $\Delta T_c = 2105.3 \times 0.0025 = 5.26\text{ K}$.
3. **Critical radius check on a $r_i = 0.010\text{ m}$ tube** insulated with $k_{\text{ins}} = 0.160\text{ W}/(\text{m}\cdot\text{K})$ in $h_o = 8.00\text{ W}/(\text{m}^2\cdot\text{K})$: $r_{cr,\text{cyl}} = 0.160 / 8.00 = 0.020\text{ m} > r_i$. Adding $5\text{ mm}$ of insulation ($r_o = 0.015\text{ m}$) lowers total resistance per unit length from $R'_{\text{bare}} = 1.989\text{ m}\cdot\text{K/W}$ to $R'(0.015) = 0.403 + 1.326 = 1.730\text{ m}\cdot\text{K/W}$ ($15.0\%$ higher heat loss), and coating to $r_o = r_{cr} = 0.020\text{ m}$ maximizes heat loss at $q'_{cr}/q'_{\text{bare}} = 2 / (1 + \ln 2) = 1.181$ ($18.1\%$ enhancement).

## 5. Model Breakdown and Experimental Confounders

- **Temperature-dependent thermal conductivity $k(T)$:** Across a $600\text{ K}$ refractory gradient, $k(T)$ varies by $20\text{–}60\%$. Exact steady 1D integration replaces constant $k$ with the Kirchhoff mean conductivity $\bar{k} = \frac{1}{T_1 - T_2}\int_{T_2}^{T_1} k(T)\,dT$, curving the temperature profile even in a plane wall.
- **Parallel surface radiation at external boundaries:** In natural-convection air ($h_o \approx 5\text{–}10\text{ W}/(\text{m}^2\cdot\text{K})$), linearized radiative transfer $h_{\text{rad}} = \varepsilon \sigma (T_s + T_{\text{sur}})(T_s^2 + T_{\text{sur}}^2) \approx 5\text{–}8\text{ W}/(\text{m}^2\cdot\text{K})$ doubles effective $h_{\text{eff}} = h_o + h_{\text{rad}}$, cutting the true critical radius in half relative to a convection-only calculation.
- **Radius-dependent external convection $h_o(r_o)$:** In natural or forced cross-flow around cylinders, $h_o \propto r_o^{-m}$ ($m \approx 0.25\text{–}0.50$), which shifts the true stationary condition to $r_{cr} = (1 - m)\,k_{\text{ins}}/h_o(r_{cr})$ rather than constant-$h_o$ $k_{\text{ins}}/h_o$.
- **Thermal bridging and contact pressure hysteresis:** Structural bolts, studs, or uneven clamping create 2D bypass paths and spatially variable $R''_{t,c}$ that invalidate scalar 1D series summation; guarded hot-plate measurements require lateral guard heaters to suppress edge loss.
- **Anisotropy and porous radiative shunting:** Fibrous insulations and laminated composites exhibit tensor conductivity ($k_{\parallel} \neq k_{\perp}$) and internal pore radiation ($\propto T^3$) that scales apparent $k_{\text{eff}}$ sharply upward at elevated temperature.

All geometries, conductivities, and boundary parameters above are synthetic instructional models without operational pressure-vessel certification, refractory qualification, or clinical hyperthermia claims.
