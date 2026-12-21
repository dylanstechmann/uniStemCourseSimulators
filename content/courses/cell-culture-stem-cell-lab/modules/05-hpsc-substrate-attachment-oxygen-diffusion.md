# hPSC/iPSC Substrate Attachment Mechanics and Aggregate Oxygen Reaction–Diffusion Limits

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative instructional reading using synthetic pedagogical models; provides no wet-lab culture recipe, feeder-free coating SOP, clinical cell-therapy manufacturing standard, or biological assay validation.

## 1. Conceptual Overview: Competing Mechanical and Transport Windows in Pluripotent Culture

Feeder-free maintenance of human pluripotent stem cells (hPSCs) and 3D aggregate/organoid suspension culture sit inside a tight biophysical feasibility corridor. On coated two-dimensional substrates, cells must build sufficient integrin–ligand adhesion strength to survive fluid shear stresses generated during medium aspiration and replenishment. In three-dimensional suspension clumps, embryoid bodies, or early organoids, cell–cell contacts protect against dissociation-induced apoptosis (anoikis), yet growing aggregate radius $R$ lengthens the inward diffusion path for dissolved oxygen until central cells become hypoxic.

This reading derives from first principles (1) equilibrium Langmuir receptor–ligand occupancy for immobilized extracellular-matrix (ECM) coatings, (2) parallel-plate Poiseuille wall shear stress from the Navier–Stokes equation, (3) spherical Krogh/Fick reaction–diffusion oxygen profiles, maximum normoxic radii $R_{\max}$, Thiele moduli, and partial hypoxic-core onset radii $r_{\text{crit}}$, and (4) geometric penetration scaling across planar slabs, cylinders, and spheres.

## 2. First-Principles Derivation: Receptor–Ligand Binding and Parallel-Plate Laminar Shear

### 2.1 Kinetic Derivation of the Langmuir Surface-Occupancy Isotherm

Consider cell-surface integrin receptors $R$ binding reversibly to immobilized ECM ligands $L$ (such as vitronectin or recombinant laminin motifs) at accessible surface concentration $[L]$, with forward association rate constant $k_{\text{on}}$ and dissociation rate constant $k_{\text{off}}$:

$$R + L \xrightleftharpoons[k_{\text{off}}]{k_{\text{on}}} RL.$$

The net rate of receptor–ligand complex formation is

$$\frac{d[RL]}{dt} = k_{\text{on}}[R][L] - k_{\text{off}}[RL].$$

Enforcing total accessible receptor conservation $[R]_{\text{tot}} = [R] + [RL]$ and setting $d[RL]/dt = 0$ at dynamic binding equilibrium yields $k_{\text{on}}([R]_{\text{tot}} - [RL])[L] = k_{\text{off}}[RL]$. Defining the equilibrium dissociation constant $K_d = k_{\text{off}} / k_{\text{on}}$ and solving for fractional receptor occupancy $\theta = [RL] / [R]_{\text{tot}}$ gives the **Langmuir isotherm**:

$$\theta = \frac{[L]}{K_d + [L]}.$$

Two limiting regimes govern coating sensitivity: when $[L] \ll K_d$, occupancy scales linearly with coating density ($\theta \approx [L]/K_d$), making attachment highly sensitive to lot-to-lot adsorption variation; when $[L] \gg K_d$, receptors approach saturation ($\theta \to 1$), providing robustness against minor ligand loss.

### 2.2 Navier–Stokes Derivation of Parallel-Plate Wall Shear Stress

Once anchored, colonies experience hydrodynamic drag during fluid flow in microfluidic perfusion chips, parallel-plate flow chambers, or tilted dish washes. Model steady, incompressible, fully developed laminar flow of Newtonian culture medium (viscosity $\mu$) along the $x$-axis between two stationary flat plates separated by gap height $h$ ($y \in [-h/2, +h/2]$) with channel width $w \gg h$. Under these conditions the $x$-momentum Navier–Stokes equation reduces to a balance between axial pressure gradient and transverse viscous shear:

$$\mu \frac{d^2 u_x}{dy^2} = \frac{dP}{dx} = -\frac{\Delta P}{L}.$$

Integrating twice with respect to $y$ and applying symmetry ($\left.\frac{du_x}{dy}\right|_{y=0} = 0$) together with no-slip wall boundary conditions ($u_x(\pm h/2) = 0$) produces the parabolic Poiseuille velocity profile:

$$u_x(y) = \frac{1}{2\mu}\left(-\frac{dP}{dx}\right)\left(\frac{h^2}{4} - y^2\right).$$

Integrating $u_x(y)$ across the rectangular cross-section yields total volumetric flow rate $Q$:

$$Q = w \int_{-h/2}^{h/2} u_x(y)\,dy = \frac{w}{2\mu}\left(-\frac{dP}{dx}\right) \left[\frac{h^2 y}{4} - \frac{y^3}{3}\right]_{-h/2}^{h/2} = \frac{w h^3}{12\mu}\left(-\frac{dP}{dx}\right).$$

Evaluating the shear stress at either wall ($y = \pm h/2$), $\tau_w = \mu \left|\frac{du_x}{dy}\right|_{y=h/2} = \frac{h}{2}\left(-\frac{dP}{dx}\right)$, and substituting $-\frac{dP}{dx} = \frac{12\mu Q}{w h^3}$ yields the canonical **parallel-plate wall shear stress**:

$$\tau_w = \frac{6\,\mu\,Q}{w\,h^2}.$$

The inverse-square scaling $1/h^2$ makes wall shear extraordinarily sensitive to gap geometry: halving the liquid film or microchannel height $h$ at fixed flow rate $Q$ quadruples detachment shear stress on adherent colonies.

## 3. First-Principles Derivation: Spherical Aggregate Oxygen Reaction–Diffusion and Hypoxic-Core Onset

### 3.1 Spherical Shell Mass Balance and Parabolic Profile

Consider a dense, spherical hPSC clump or 3D organoid of radius $R$ bathed in well-mixed culture medium maintaining constant surface dissolved oxygen concentration $C(R) = C_0$. Inside the aggregate, oxygen diffuses radially with effective tissue diffusivity $D_{O_2}$ ($\text{cm}^2/\text{s}$) while respiring cells consume oxygen at constant zero-order volumetric rate $q_{O_2}$ ($\text{mM/s}$).

Construct a steady-state oxygen mole balance over an infinitesimal concentric spherical shell bounded by radii $r$ and $r + dr$ (surface area $4\pi r^2$, shell volume $4\pi r^2 dr$). Letting $J_r = -D_{O_2} \frac{dC}{dr}$ denote Fick's first law radial diffusive flux, equating net inward transport to local metabolic consumption gives

$$4\pi r^2 J_r\Big|_r - 4\pi (r + dr)^2 J_r\Big|_{r+dr} - 4\pi r^2 q_{O_2}\,dr = 0.$$

Dividing by $4\pi r^2 dr$ and letting $dr \to 0$ yields the steady spherical reaction–diffusion ODE:

$$-\frac{1}{r^2}\frac{d}{dr}\!\left(r^2 J_r\right) = q_{O_2} \implies \frac{D_{O_2}}{r^2}\frac{d}{dr}\!\left(r^2 \frac{dC}{dr}\right) = q_{O_2}.$$

Multiplying by $r^2 / D_{O_2}$ and integrating once gives

$$r^2 \frac{dC}{dr} = \frac{q_{O_2}}{3 D_{O_2}} r^3 + c_1 \implies \frac{dC}{dr} = \frac{q_{O_2}}{3 D_{O_2}} r + \frac{c_1}{r^2}.$$

Finite flux and spherical symmetry at the aggregate center require $\left.\frac{dC}{dr}\right|_{r=0} = 0$, forcing $c_1 = 0$. Integrating a second time from $r$ to the outer boundary $R$ where $C(R) = C_0$ produces the exact parabolic **Krogh/Fick concentration profile**:

$$C(r) = C_0 - \frac{q_{O_2}}{6 D_{O_2}}\left(R^2 - r^2\right).$$

### 3.2 Normoxic Radius Limit, Thiele Modulus, and Partial Hypoxic Core

Oxygen concentration reaches its minimum at the aggregate center $r = 0$, where $C(0) = C_0 - \frac{q_{O_2} R^2}{6 D_{O_2}}$. Requiring $C(0) \ge C_{\text{crit}}$ (where $C_{\text{crit}}$ is the hypoxic stress threshold below which oxidative metabolism is impaired, or $C_{\text{crit}} = 0$ for anoxia) defines the **maximum normoxic radius**:

$$R_{\max} = \sqrt{\frac{6\,D_{O_2}\,(C_0 - C_{\text{crit}})}{q_{O_2}}}.$$

Non-dimensionalizing $C/C_0$ and $r/R$ exposes the squared **Thiele modulus** $\phi^2 = \frac{q_{O_2} R^2}{D_{O_2} C_0}$, representing the ratio of metabolic reaction rate to diffusive oxygen supply rate:

$$\frac{C(0)}{C_0} = 1 - \frac{\phi^2}{6}.$$

Thus central anoxia ($C(0) = 0$) occurs precisely at $\phi^2 = 6$, while hypoxia ($C(0) \le C_{\text{crit}}$) occurs whenever $\phi^2 \ge 6(1 - C_{\text{crit}}/C_0)$.

What happens when $R$ slightly exceeds $R_{\max}$ while central concentration remains strictly positive ($0 < C(0) < C_{\text{crit}}$), so zero-order consumption still operates throughout the sphere? Setting $C(r_{\text{crit}}) = C_{\text{crit}}$ in the parabolic profile gives

$$C_0 - \frac{q_{O_2}}{6 D_{O_2}}(R^2 - r_{\text{crit}}^2) = C_{\text{crit}} \implies R^2 - r_{\text{crit}}^2 = \frac{6 D_{O_2}(C_0 - C_{\text{crit}})}{q_{O_2}} = R_{\max}^2.$$

Solving for the **hypoxic-core radius** $r_{\text{crit}}$ yields the remarkably clean Pythagorean relation

$$r_{\text{crit}} = \sqrt{R^2 - R_{\max}^2} \qquad \left(R_{\max} \le R < R_{\text{anox}} = \sqrt{\frac{6 D_{O_2} C_0}{q_{O_2}}}\right).$$

If $R$ grows even larger than $R_{\text{anox}}$, a necrotic anoxic dead core of radius $r_0$ forms with zero consumption inside ($r < r_0$) and zero flux at $r_0$, obeying the cubic shell balance $1 - 3(r_0/R)^2 + 2(r_0/R)^3 = (R_{\text{anox}}/R)^2$. By comparison across geometries, repeating the identical mass balance in a planar 1D cell sheet (thickness $2L$) or long cylinder (radius $R$) replaces the geometric factor $6$ in $R_{\max}$ by $2$ (planar slab) or $4$ (cylinder), explaining why spheres tolerate $\sqrt{3} \approx 1.73\times$ greater half-thickness than flat multilayers before developing core hypoxia.

## 4. Quantitative Scaling and Regime Comparison

The table below evaluates spherical hPSC aggregate oxygenation at $D_{O_2} = 2.00 \times 10^{-5}\text{ cm}^2/\text{s}$, $C_0 = 0.200\text{ mM}$, $C_{\text{crit}} = 0.020\text{ mM}$, and $q_{O_2} = 6.00 \times 10^{-2}\text{ mM/s}$ (giving $R_{\max} = 189.7\text{ }\mu\text{m}$ and $R_{\text{anox}} = 200.0\text{ }\mu\text{m}$).

| Aggregate radius $R$ ($\mu\text{m}$) | Ratio $\rho = R / R_{\max}$ | Thiele $\phi^2 = q_{O_2}R^2/(D_{O_2}C_0)$ | Center $C(0)$ ($\text{mM}$) | Hypoxic core $r_{\text{crit}}$ ($\mu\text{m}$) | Oxygenation regime |
| --- | --- | --- | --- | --- | --- |
| $50.0$ | $0.264$ | $0.375$ | $0.1875$ | $0$ | Fully normoxic; small-clump survival risk |
| $100.0$ | $0.527$ | $1.500$ | $0.1500$ | $0$ | Ideal normoxic aggregate window |
| $150.0$ | $0.791$ | $3.375$ | $0.0875$ | $0$ | Normoxic with moderate radial gradient |
| $189.7$ | $1.000$ | $5.400$ | $0.0200$ | $0$ | Critical onset of central hypoxia |
| $195.0$ | $1.028$ | $5.704$ | $0.0099$ | $45.0$ | Partial hypoxic core ($0 < C(0) < C_{\text{crit}}$) |
| $250.0$ | $1.318$ | $9.375$ | $0.0000$ (anoxic) | $> 140$ (dead core) | Severe anoxic/necrotic core; spontaneous differentiation |

Notice how steeply the hypoxic core expands once $R$ crosses $R_{\max}$: pushing radius just $2.8\%$ above $189.7\text{ }\mu\text{m}$ (to $195.0\text{ }\mu\text{m}$) already creates a $45.0\text{ }\mu\text{m}$ hypoxic core radius!

## 5. Worked Example: Normoxic Radius, Hypoxic Core, Wall Shear, and Ligand Occupancy

Take $D_{O_2} = 2.00 \times 10^{-5}\text{ cm}^2/\text{s}$, $C_0 = 0.200\text{ mM}$, $C_{\text{crit}} = 0.020\text{ mM}$, and $q_{O_2} = 6.00 \times 10^{-2}\text{ mM/s}$:
1. **Normoxic radius:** Converting units carefully, $R_{\max} = \sqrt{\frac{6(2.00 \times 10^{-5}\text{ cm}^2/\text{s})(0.180\text{ mM})}{6.00 \times 10^{-2}\text{ mM/s}}} = \sqrt{3.60 \times 10^{-4}\text{ cm}^2} = 0.01897\text{ cm} = 189.7\text{ }\mu\text{m}$ (diameter $\approx 379\text{ }\mu\text{m}$).
2. **Partial hypoxic core at $R = 195.0\text{ }\mu\text{m}$:** First verify $C(0) = 0.200 - \frac{0.0600}{6(2.00 \times 10^{-5})}(0.0195^2) = 0.200 - 0.1901 = 0.00988\text{ mM} > 0$, confirming zero-order kinetics still span the sphere. Then $r_{\text{crit}} = \sqrt{195.0^2 - 36000} = \sqrt{38025 - 36000} = \sqrt{2025} = 45.0\text{ }\mu\text{m}$.
3. **Parallel-plate wall shear:** For $\mu = 8.0 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $Q = 2.50 \times 10^{-7}\text{ m}^3/\text{s}$, $w = 0.010\text{ m}$, and $h = 4.00 \times 10^{-4}\text{ m}$, $\tau_w = \frac{6(8.0 \times 10^{-4})(2.50 \times 10^{-7})}{0.010(4.00 \times 10^{-4})^2} = 0.750\text{ Pa}$.
4. **Ligand occupancy:** At $[L] = 25\text{ nM}$ and $K_d = 15\text{ nM}$, equilibrium binding is $\theta = 25 / (15 + 25) = 0.625$.

## 6. Model Breakdown and Experimental Confounders

Idealized Langmuir, Poiseuille, and zero-order Krogh models simplify real stem-cell microenvironments in several consequential ways:
- **Michaelis–Menten oxygen kinetics:** Real mitochondrial respiration throttles smoothly at low oxygen according to $q(C) = q_{\max} C / (K_m + C)$ ($K_m \approx 1\text{–}5\text{ }\mu\text{M}$), eliminating the abrupt zero-order cutoff and smoothing the transition into hypoxia.
- **External liquid boundary-layer resistance:** In unstirred static wells, dissolved oxygen must diffuse through millimeters of bulk medium before reaching the aggregate surface, making actual $C(R)$ significantly lower than air-equilibrated $C_0$ (finite mass-transfer Biot number $Bi_m = k_L R / D_{O_2}$).
- **Integrin avidity and focal-adhesion maturation:** Real cell attachment involves cooperative integrin clustering, cytoskeletal tension, and force-dependent Bell-model bond dissociation rates rather than independent single-site Langmuir equilibrium.
- **Transient meniscus and aspiration shear spikes:** Tilting a plate or drawing fluid near a liquid–air meniscus generates transient capillary shear stresses orders of magnitude higher than steady parallel-plate flow predicts.
- **Scope boundary:** All diffusivities, shear rates, and binding constants are synthetic pedagogical parameters. This reading provides no wet-lab matrix-coating recipe, organoid bench SOP, GMP bioprocess specification, or clinical cell-manufacturing guidance.
