# Foundation Seepage, Underdrainage, and Utility Trenching

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no OSHA trenching authorization or dewatering permit compliance.

## 1. 2D Flow-Net Darcy Seepage and Exit Piping Safety

Excavations and retaining cutoff walls intersecting groundwater tables induce steady 2D saturated seepage governed by Laplace's equation ($\nabla^2 h = 0$) in isotropic homogeneous media. Graphical or numerical solutions construct orthogonal families of $N_f$ flow channels and $N_d$ equal head-loss equipotential drops across total head difference $\Delta H$. Total volumetric seepage flow $Q$ along cutoff wall length $L$ with hydraulic conductivity $k$ is:

$$q = k\,\Delta H\,\frac{N_f}{N_d}\quad [\text{m}^2/\text{s}], \qquad Q = q\,L\times 1000\quad [\text{L/s}].$$

Because each equipotential drop dissipates identical head $\Delta H / N_d$, the exit hydraulic gradient $i_e = \frac{\Delta H}{N_d\,l_{\text{exit}}}$ peaks immediately adjacent to the downstream face of the sheet pile where the final flow-net square has shortest exit length $l_{\text{exit}}$. When upward seepage drag balances submerged soil grain weight, effective intergranular stress vanishes and sand boils (piping failure) initiate at critical gradient $i_c = (G_s - 1)/(1 + e)$, defining piping safety factor $FS_{\text{pipe}} = i_c / i_e$.

## 2. Terzaghi Granular Underdrain Filter Criteria

Subsurface foundation drains and retaining-wall heel collectors require graded granular filters that simultaneously stop base-soil fines from washing into perforated pipes (retention/piping stability) while providing ample pore space to prevent backpressure buildup (permeability criterion):

$$D_{15,\text{filter}} \le 5\,d_{85,\text{soil}} \quad (\text{retention}), \qquad D_{15,\text{filter}} \ge 5\,d_{15,\text{soil}} \quad (\text{permeability}).$$

## 3. Braced Trench Earth Pressures and Marston Conduit Arching

Unlike cantilevered retaining walls that tilt freely outward to mobilize a triangular Rankine wedge, braced utility trenches use rigid upper struts that restrain top movement and arch lateral earth stresses upward. The Terzaghi–Peck apparent pressure envelope for braced sand cuts of depth $H$ models a uniform rectangular pressure $p_a = 0.65\,K_a\,\gamma\,H$, allocating tributary strut loads across horizontal spacing $s_h$ and strut levels. Below backfill surface, narrow-trench rigid conduits experience Marston positive soil arching: upward shear friction mobilized along stationary native trench walls carries part of the settling soil prism weight, reducing conduit vertical load below $\gamma B_d H$.

## 4. First-Principles Derivation: Laplace 2D Flow Nets, Critical Piping Gradient, and Dupuit–Forchheimer Underdrain Drawdown

### 4.1 Laplace 2D Seepage PDE, Conformal Flow-Net Squares, and Anisotropic Transform

In steady incompressible saturated flow through rigid porous soil with hydraulic head $h(x, z) = z + u/\gamma_w$, Darcy's constitutive law relates specific discharge vector $\mathbf{v} = (v_x, v_z)$ to head gradient via principal hydraulic conductivities $(k_x, k_z)$:

$$v_x = -k_x \frac{\partial h}{\partial x}, \qquad v_z = -k_z \frac{\partial h}{\partial z}.$$

Imposing local fluid mass conservation $\nabla \cdot \mathbf{v} = \frac{\partial v_x}{\partial x} + \frac{\partial v_z}{\partial z} = 0$ yields the elliptic steady seepage PDE:

$$k_x \frac{\partial^2 h}{\partial x^2} + k_z \frac{\partial^2 h}{\partial z^2} = 0.$$

In isotropic soil ($k_x = k_z = k$), this becomes Laplace's equation $\nabla^2 h = 0$, admitting conjugate harmonic velocity potential $\Phi = -k h$ and stream function $\Psi$ satisfying the Cauchy–Riemann equations $\frac{\partial \Phi}{\partial x} = \frac{\partial \Psi}{\partial z}$ and $\frac{\partial \Phi}{\partial z} = -\frac{\partial \Psi}{\partial x}$, which proves $\nabla \Phi \cdot \nabla \Psi = 0$ (equipotentials and streamlines intersect strictly at right angles). Partitioning total head drop $\Delta H$ into $N_d$ equal intervals $\delta h = \Delta H / N_d$ and total discharge $q$ into $N_f$ equal flow channels $\delta q = q / N_f$, Darcy's law across a single curvilinear element of length $l$ along flow and width $b$ across flow gives:

$$\delta q = k\,\frac{\delta h}{l}\,b = k\,\frac{\Delta H}{N_d}\,\left(\frac{b}{l}\right).$$

Constructing **curvilinear squares** ($b = l$ everywhere) eliminates local geometry from every cell so summing over all $N_f$ channels proves $q = k \Delta H (N_f / N_d)$. When stratified soils exhibit horizontal anisotropy ($k_h > k_v$), rescaling horizontal coordinate $\tilde{x} = x\sqrt{k_v/k_h}$ transforms the PDE back into isotropic Laplace form $\frac{\partial^2 h}{\partial \tilde{x}^2} + \frac{\partial^2 h}{\partial z^2} = 0$, preserving flow-net orthogonality in the transformed section with equivalent isotropic conductivity:

$$k_{\text{eq}} = \sqrt{k_h k_v}, \qquad q = \sqrt{k_h k_v}\,\Delta H\,\frac{N_f}{N_d}.$$

### 4.2 Vertical Effective-Stress Proof of Quick Condition and Critical Piping Gradient $i_c$

Consider a vertical column of saturated cohesionless soil of height $z$ and unit cross-sectional area experiencing upward 1D hydraulic gradient $i = \Delta h / z$ at the downstream toe of an excavation. Total vertical stress at depth $z$ equals saturated soil weight $\sigma_v = \gamma_{\text{sat}} z$, while total pore-water pressure combines static submergence plus upward excess seepage head:

$$u(z) = \gamma_w \left(z + \Delta h\right) = \gamma_w (1 + i) z.$$

Applying Terzaghi's effective-stress principle $\sigma'_v = \sigma_v - u(z)$ yields:

$$\sigma'_v(z) = \left(\gamma_{\text{sat}} - \gamma_w\right) z - i\,\gamma_w z = \left(\gamma' - i\,\gamma_w\right) z.$$

The term $j = i \gamma_w$ represents the upward volumetric seepage drag force per unit soil volume acting directly on the mineral skeleton. Zero-effective-stress fluidization ("quick" boiling condition, $\sigma'_v = 0$) occurs precisely when upward seepage drag equals submerged buoyant unit weight $\gamma' = \frac{G_s - 1}{1 + e}\gamma_w$:

$$i_c\,\gamma_w = \gamma' \implies i_c = \frac{\gamma'}{\gamma_w} = \frac{G_s - 1}{1 + e}.$$

For typical quartz sands ($G_s \approx 2.65$, $e \approx 0.65$), $i_c \approx 1.00$; whenever exit gradient $i_e$ approaches $i_c$, shear strength $\tau_f = \sigma'_v\tan\phi'$ collapses to zero, mobilizing backward piping erosion beneath cutoff walls.

### 4.3 Dupuit–Forchheimer Unconfined Underdrain Drawdown Parabola

To size parallel perforated foundation subdrains spaced $L$ apart resting on a horizontal impermeable clay stratum at elevation $z = 0$ with constant drain water level $h_0$ and steady vertical infiltration recharge $R$ (in $\text{m/s}$), invoke the **Dupuit–Forchheimer assumptions**: (i) water-table slope $dh/dx$ is small so streamlines are nearly horizontal, and (ii) horizontal hydraulic gradient equals the free-surface slope $dh/dx$ uniformly over saturated depth $h(x)$.

By steady horizontal mass balance across a vertical slice from the symmetric midpoint ($x = L/2$, where $q = 0$) to coordinate $x$:

$$q(x) = -k\,h(x)\,\frac{dh}{dx} = R\left(x - \frac{L}{2}\right) \implies \frac{d}{dx}\left(h^2\right) = \frac{R}{k}\left(L - 2x\right).$$

Integrating directly from the left drain boundary ($x = 0$, $h(0) = h_0$) proves the Dupuit–Forchheimer drawdown parabola (also known as the Hooghoudt ellipse equation):

$$h^2(x) - h_0^2 = \frac{R}{k}\left(L x - x^2\right) \implies h(x) = \sqrt{h_0^2 + \frac{R}{k}\left(L x - x^2\right)}.$$

Evaluating at the midpoint $x = L/2$ establishes peak mid-drain groundwater mounding $h_{\max}$ and maximum allowable drain spacing $L_{\max}$ to preserve basement slab dry freeboard:

$$h_{\max} = \sqrt{h_0^2 + \frac{R L^2}{4 k}}, \qquad L_{\max} = 2\sqrt{\frac{k\left(h_{\max}^2 - h_0^2\right)}{R}}.$$

Doubling drain spacing $L$ quadruples the head-squared mounding term $h_{\max}^2 - h_0^2$, highlighting the strong quadratic sensitivity of dewatering performance to underdrain spacing.

## 5. Worked Example: Flow-Net Seepage, Piping, Underdrain Mounding, and Trench Struts

1. **Seepage and piping:** A $40.0\text{ m}$ cutoff wall ($N_f = 4$, $N_d = 10$, $\Delta H = 5.20\text{ m}$, $k = 4.50 \times 10^{-5}\text{ m/s}$, $l_{\text{exit}} = 1.80\text{ m}$, $G_s = 2.68$, $e = 0.68$) produces $Q = 4.50 \times 10^{-5}(5.20)(0.4)(40.0)(1000) = 3.744\text{ L/s}$, $i_c = 1.68/1.68 = 1.000$, $i_e = 5.20/18.0 = 0.2889$, and $FS_{\text{pipe}} = 3.462$.
2. **Dupuit–Forchheimer underdrain midpoint head:** Parallel foundation subdrains spaced $L = 24.0\text{ m}$ apart on an impermeable stratum maintain drain head $h_0 = 0.60\text{ m}$ in sandy fill with $k = 1.20 \times 10^{-4}\text{ m/s}$ under steady vertical recharge $R = 3.00 \times 10^{-6}\text{ m/s}$. The mid-drain head-squared rise is $\frac{R L^2}{4 k} = \frac{3.00 \times 10^{-6} \times 576}{4 \times 1.20 \times 10^{-4}} = 3.60\text{ m}^2$, yielding midpoint groundwater height $h_{\max} = \sqrt{0.36 + 3.60} = 1.990\text{ m}$.
3. **Filter and braced trench:** Protecting soil with $d_{85} = 0.42\text{ mm}$ and $d_{15} = 0.060\text{ mm}$ bounds filter $D_{15} \in [0.30, 2.10]\text{ mm}$. A two-level braced sand trench ($H = 4.50\text{ m}$, $K_a = 0.333$, $\gamma = 18.8\text{ kN/m}^3$, $s_h = 3.00\text{ m}$) yields $p_a = 0.65(0.333)(18.8)(4.50) = 18.31\text{ kPa}$ and strut load $0.5(18.31)(4.50)(3.00) = 123.6\text{ kN}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Seepage / Excavation Regime | Controlling Parameter | Governing Scaling Law | Field Safety Implication |
| --- | --- | --- | --- |
| Isotropic 2D cutoff flow net | Shape factor $N_f/N_d$ | $q = k \Delta H (N_f/N_d)$ | Driving sheet piles deeper raises $N_d$, cutting both seepage $q$ and exit gradient $i_e$ |
| Anisotropic stratified soil | Conductivity ratio $k_h / k_v$ | $k_{\text{eq}} = \sqrt{k_h k_v}$, $\tilde{x} = x\sqrt{k_v/k_h}$ | Ignoring $k_h \gg k_v$ underestimates horizontal inflow and vertical exit head concentration |
| Quick / piping instability | Exit ratio $FS_{\text{pipe}} = i_c / i_e$ | $i_c = (G_s - 1)/(1 + e) \approx 1.0$ | Typical design demands $FS_{\text{pipe}} \ge 3$–$4$ or weighted inverted granular filter blankets |
| Granular filter band | Base soil $d_{15}, d_{85}$ | $5 d_{15} \le D_{15,\text{filter}} \le 5 d_{85}$ | Gap-graded base soils require multi-stage filters to prevent internal suffusion |
| Unconfined underdrain array | Recharge ratio $R / k$, spacing $L$ | $h_{\max}^2 = h_0^2 + R L^2 / (4 k)$ | Halving drain spacing cuts mid-span head-squared mounding by $4\times$ |
| Braced sand vs. soft-clay cut | Stability number $N_s = \gamma H / s_u$ | Sand: $p_a = 0.65 K_a \gamma H$ | Soft clays ($N_s > 4$) shift toward basal heave instability requiring deep toe embedment |

## 7. Model Breakdown & Field Confounders

Idealized isotropic Laplace flow nets, Dupuit parabolas, and Terzaghi–Peck strut envelopes break down under four field confounders:
1. **Preferential sand seams, root holes, and biological/iron ochre clogging:** High-permeability gravel lenses bypass uniform $k$ assumptions and focus piping gradients into localized boils, while iron bacteria or silt intrusion progressively clogs geotextile wraps and perforated drains over years of service.
2. **Radial convergence losses near small drain pipes:** Dupuit–Forchheimer neglects vertical streamline convergence into narrow perforated underdrains; when aquifer depth below the drain invert is appreciable, true mid-drain head exceeds Dupuit predictions unless Hooghoudt's equivalent-depth radial resistance correction is added.
3. **Excavation basal heave, strut preload, and thermal strut swings:** In braced excavations over soft clay or artesian aquifers, hydraulic uplift or plastic basal heave can fail the cut bottom before wall struts reach yield, while daily solar heating expands exposed steel struts and spikes axial strut loads.
4. **Non-operational scope boundaries:** All cutoff walls, flow nets, subdrains, and braced cuts above are synthetic instructional models; OSHA excavation competent-person sign-off, dewatering discharge permits, and PE geotechnical stamping are strictly excluded.
