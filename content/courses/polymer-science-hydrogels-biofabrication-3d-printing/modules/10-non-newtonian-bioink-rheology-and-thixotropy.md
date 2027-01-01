# Non-Newtonian Bioink Rheology: Power-Law & Herschel–Bulkley Flow, Yield Stress & Thixotropic Recovery

## Learning aims

Extrusion bioprinting demands a paradoxical pair of rheological properties from the exact same cell-laden hydrogel bioink: **inside a fine $200\text{–}400\ \mu\mathrm{m}$ nozzle**, the ink must flow smoothly at low pressure so wall shear stresses stay benign for encapsulated cells; **milliseconds later on the print bed**, the extruded filament must arrest instantaneously, resist gravitational slumping under stacked upper layers, and retain sharp open pores without fusing into a puddle! A Newtonian liquid can never satisfy both demands simultaneously—making viscosity low enough for gentle extrusion causes immediate collapse on the bed, whereas raising Newtonian viscosity enough to delay slumping triggers lethal nozzle pressures.

Successful bioinks resolve this contradiction through three engineered non-Newtonian mechanisms: **shear thinning** (power-law index $n < 1$), a finite **yield stress** ($\tau_y > \rho g H$ in a Herschel–Bulkley viscoplastic fluid), and **rapid thixotropic recovery** (measured by three-interval thixotropy tests, 3ITT). This module formulates Ostwald–de Waele power-law and Herschel–Bulkley constitutive equations, derives the hydrostatic slump yield-stress floor, models first-order thixotropic modulus recovery $G'(t)$, and quantifies filament shape fidelity using the Ouyang printability index $Pr = L^2 / (16 A)$. All rheological parameters and printability metrics are `synthetic-original` computational teaching models from an AI-assisted personal hobby/learning STEM project; they remain unreviewed, formative-only, strictly non-clinical, and non-GMP.

## Shear thinning, yield stress, and time-dependent thixotropy

Polymer solutions and physically associated bioinks (alginate–nanocellulose, GelMA–Laponite, hyaluronic-acid guest-host gels, Pluronic F-127 micelles) reorganize dramatically under steady shear rate $\dot{\gamma}$:

1. **Ostwald–de Waele power-law fluid:** Over intermediate-to-high shear rates spanning nozzle extrusion ($\dot{\gamma} \sim 10^1\text{–}10^3\ \mathrm{s^{-1}}$), chain alignment, disentanglement, and breakup of physical micro-aggregates follow:
   $$
   \tau = K \dot{\gamma}^n, \qquad \eta(\dot{\gamma}) = \frac{\tau}{\dot{\gamma}} = K \dot{\gamma}^{n - 1},
   $$
   where $K$ is the consistency index ($\mathrm{Pa\cdot s^n}$) and $n$ is the dimensionless flow-behavior index: $n < 1$ is **shear thinning** (pseudoplastic, desired for bioinks, typically $n \approx 0.2\text{–}0.6$), $n = 1$ recovers Newtonian viscosity $\eta = K$, and $n > 1$ is **shear thickening** (dilatant, hazardous in narrow nozzles because viscosity and wall shear explode with flow rate!).

2. **Herschel–Bulkley viscoplastic fluid:** Adding a jammed particulate, nanocellulose, microgel, or physical-network backbone imparts a **yield stress** $\tau_y$ below which the material behaves as a solid ($\dot{\gamma} = 0$ for $|\tau| \le \tau_y$) and above which it flows with shear-thinning rheology:
   $$
   \tau = \tau_y + K \dot{\gamma}^n \qquad (\tau > \tau_y).
   $$
   Setting $n = 1$ collapses Herschel–Bulkley to the linear Bingham plastic model ($\tau = \tau_y + \eta_p \dot{\gamma}$).

## Derivation: Hydrostatic slump floor, 3ITT thixotropic recovery & Ouyang printability $Pr$

### 1. Hydrostatic gravity-slumping criterion

Consider stacking $M$ layers of uncrosslinked hydrogel bioink of bulk density $\rho \approx 1{,}050\ \mathrm{kg/m^3}$ to total unsupported height $H$ before secondary covalent or ionic curing locks the scaffold permanently. The bottom filament bears uniaxial hydrostatic compressive stress $\sigma_z = \rho g H$ (generating maximum shear stress $\sim \rho g H / 2$, or conservatively $\tau_{y,\min} \approx \rho g H$ including overhang bending and capillary Laplace fusion pressure $2\gamma / R_f$):

$$
\tau_{y,\min} = \rho g H.
$$

Building a $15.0\ \mathrm{mm}$ tall free-standing construct in air therefore requires $\tau_y \ge 154.5\ \mathrm{Pa}$ (plus a safety factor $\mathrm{SF}_{\mathrm{slump}} = \tau_y / (\rho g H) \ge 1.25$) unless printed inside an embedded support bath such as FRESH (Module 15)!

### 2. Three-interval thixotropy test (3ITT) and structural recovery

Steady flow curves alone can mislead: a bioink with strong equilibrium yield stress $\tau_y = 200\ \mathrm{Pa}$ will still spread into flat ribbons if its internal microstructure takes $60\ \mathrm{s}$ to rebuild after leaving the high-shear nozzle! **Thixotropy** measures the finite time-dependent breakdown under shear and rebuilding at rest. In a **3ITT oscillatory protocol**:
- Interval 1 (rest): low oscillatory strain ($\gamma_0 = 1\%$) measures equilibrium baseline $G'_{\mathrm{eq}}$.
- Interval 2 (nozzle-shear mimic): high steady shear ($\dot{\gamma} = 100\text{–}500\ \mathrm{s^{-1}}$) disrupts physical crosslinks, dropping storage modulus down to $G'_0 \ll G'_{\mathrm{eq}}$.
- Interval 3 (recovery): instantaneous return to low strain tracks rebuilding, idealized by first-order recovery kinetics with characteristic time $\tau_{\mathrm{rec}}$:

$$
G'(t) = G'_{\mathrm{eq}} - \left(G'_{\mathrm{eq}} - G'_0\right)\exp\!\left(-\frac{t}{\tau_{\mathrm{rec}}}\right).
$$

High-fidelity bioinks target $> 80\%$ recovery within $5\text{–}10\ \mathrm{s}$ ($\tau_{\mathrm{rec}} \lesssim 5\ \mathrm{s}$).

### 3. Ouyang quantitative pore printability index $Pr$

Evaluating grid fidelity objectively requires moving beyond subjective visual photos. For a designed square grid pore, circularity $C = 4\pi A / L^2$ equals $1$ for a perfect circle and $\pi / 4 = 0.7854$ for a sharp square of side $a$ (area $A = a^2$, perimeter $L = 4 a$). Ouyang defined the dimensionless **printability index** $Pr = \frac{\pi}{4 C}$:

$$
Pr = \frac{L^2}{16 A}.
$$

- **$Pr = 1.00$:** Ideal sharp square pore (matched extrusion gelation and yield stress).
- **$Pr < 1.00$ (approaching $\pi/4 = 0.785$):** Under-gelled liquid-like bioink whose corners round off via surface tension and filament fusion.
- **$Pr > 1.00$:** Over-gelled brittle/fractured bioink whose irregular jagged edges lengthen perimeter $L$ relative to open area $A$.

## Fully worked example

Evaluate five synthetic non-Newtonian bioink rheology benchmarks:

1. **Power-law apparent viscosity ($K = 24.0\ \mathrm{Pa\cdot s^{0.5}}$, $n = 0.500$) at $\dot{\gamma} = 100.0$ vs. $400.0\ \mathrm{s^{-1}}$:**
   $$
   \eta(100.0\ \mathrm{s^{-1}}) = (24.0)(100.0)^{-0.500} = (24.0)(0.100) = 2.400\ \mathrm{Pa\cdot s},
   $$
   $$
   \eta(400.0\ \mathrm{s^{-1}}) = (24.0)(400.0)^{-0.500} = (24.0)(0.0500) = 1.200\ \mathrm{Pa\cdot s}.
   $$
   Quadrupling shear rate halves apparent viscosity cleanly!

2. **Herschel–Bulkley shear stress ($\tau_y = 65.0\ \mathrm{Pa}$, $K = 15.0\ \mathrm{Pa\cdot s^{0.5}}$, $n = 0.500$, $\dot{\gamma} = 25.0\ \mathrm{s^{-1}}$):**
   $$
   \tau = 65.0 + (15.0)(25.0)^{0.500} = 65.0 + (15.0)(5.00) = 140.0\ \mathrm{Pa}.
   $$

3. **Minimum hydrostatic slump yield stress ($H = 15.0\ \mathrm{mm} = 0.0150\ \mathrm{m}$, $\rho = 1{,}050\ \mathrm{kg/m^3}$, $g = 9.81\ \mathrm{m/s^2}$):**
   $$
   \tau_{y,\min} = (1{,}050)(9.81)(0.0150) = 154.5\ \mathrm{Pa}.
   $$

4. **3ITT thixotropic recovery at $t = 5.00\ \mathrm{s}$ ($G'_0 = 120.0\ \mathrm{Pa}$, $G'_{\mathrm{eq}} = 920.0\ \mathrm{Pa}$, $\tau_{\mathrm{rec}} = 5.00\ \mathrm{s}$):**
   $$
   G'(5.00\ \mathrm{s}) = 920.0 - (920.0 - 120.0)\,e^{-5.00/5.00} = 920.0 - (800.0)(0.36788) = 625.7\ \mathrm{Pa},
   $$
   reaching $625.7 / 920.0 = 68.0\%$ of equilibrium stiffness after one time constant.

5. **Ouyang printability index ($L = 4.40\ \mathrm{mm}$, $A = 1.10\ \mathrm{mm^2}$):**
   $$
   Pr = \frac{4.40^2}{(16)(1.10)} = \frac{19.36}{17.60} = 1.100,
   $$
   diagnosing mild over-gelation / edge roughness relative to the $Pr = 1.00$ ideal square target.

## Regimes and model breakdown

Empirical power-law and Herschel–Bulkley fits break down at extreme shear rates and complex geometries:

- **Zero-shear and infinite-shear plateaus (Carreau–Yasuda):** The bare power law $\eta = K \dot{\gamma}^{n - 1}$ unphysically predicts $\eta \to \infty$ as $\dot{\gamma} \to 0$ and $\eta \to 0$ as $\dot{\gamma} \to \infty$; real uncrosslinked polymer solutions plateau smoothly at zero-shear viscosity $\eta_0$ and high-shear solvent floor $\eta_\infty$, captured by the Carreau–Yasuda model.
- **Apparent wall slip on smooth rheometer plates:** Concentrated microgel pastes and nanocellulose bioinks form a thin aqueous depletion film along smooth stainless-steel parallel plates, producing a false secondary plateau and underestimating true $\tau_y$ unless serrated or sandblasted plates are used!
- **Static vs. dynamic yield stress hysteresis:** Thixotropic bioinks require a higher **static yield stress** $\tau_{y,\mathrm{stat}}$ to break an aged network from rest than the **dynamic yield stress** $\tau_{y,\mathrm{dyn}}$ extrapolated from downward shear ramps; using only downward ramps underestimates starting extrusion pressure spikes.
- **Thermal rheology drift of gelatin / GelMA:** Gelatin-based bioinks cross a sharp physical coil-to-helix gelation window around $22\text{–}28^\circ\mathrm{C}$; even a $\pm 1.5\ \mathrm{K}$ syringe-barrel temperature swing can change viscosity tenfold and flip $Pr$ from $0.80$ (puddle) to $1.30$ (fractured chunk)!

All bioink constants, 3ITT curves, and printability benchmarks above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical or GMP claims.
