# Glass Transition ($T_g$), Fox Equation, WLF Time–Temperature Superposition & Physical Aging

## Learning aims

Drop the temperature of an amorphous thermoplastic such as poly(lactic-co-glycolic acid) (PLGA) or poly(methyl methacrylate) below its **glass transition temperature** $T_g$, and its shear modulus rockets three orders of magnitude—from a soft $1\ \mathrm{MPa}$ rubbery melt to a rigid $1\text{–}3\ \mathrm{GPa}$ amorphous glass—without forming a single crystal! In biofabrication, $T_g$ dictates whether a fused-filament or melt-electrowritten biodegradable scaffold stays stiff inside a $310.15\ \mathrm{K}$ ($37^\circ\mathrm{C}$) incubator or slumps catastrophically after absorbing $10\%$ water that plasticizes its backbone, how fast printed filaments sinter together across melt-extrusion weld lines, and why amorphous scaffolds stored weeks below $T_g$ become unexpectedly brittle through **physical aging**.

This module explains the kinetic free-volume nature of vitrification, derives and applies the **Fox equation** for miscible random copolymers and plasticized blends (strictly in absolute Kelvin!), quantifies chain-end free-volume depression via the **Flory–Fox equation** $T_g(M_n) = T_{g,\infty} - K_{\mathrm{FF}}/M_n$, derives the **Williams–Landel–Ferry (WLF)** time–temperature superposition equation from Doolittle free-volume viscosity, and analyzes reversible free-volume relaxation during physical aging below $T_g$. All polymer transition temperatures and shift factors are `synthetic-original` computational teaching models from an AI-assisted personal hobby/learning STEM project; they remain unreviewed, formative-only, strictly non-clinical, and non-GMP.

## Kinetic vitrification and the free-volume picture

Unlike crystal melting ($T_m$), which is a true first-order equilibrium thermodynamic phase transition accompanied by latent heat $\Delta H_m$ and a discontinuous jump in specific volume, the **glass transition** ($T_g$) is a **kinetic arrest** of cooperative segmental motion. As an amorphous melt cools, thermal contraction shrinks **fractional free volume** $f(T) = (v - v_{\mathrm{occ}}) / v$ (unoccupied interstitial space needed for $5\text{–}20$ repeat units to execute cooperative crankshaft rotations). When segmental relaxation time $\tau(T)$ overtakes the experimental cooling timescale (conventionally $\tau \sim 100\ \mathrm{s}$ in differential scanning calorimetry at $10\ \mathrm{K/min}$), polymer segments fall out of thermodynamic equilibrium and freeze into a disordered amorphous glass with frozen-in excess free volume $f_g \approx 0.025$! Because $T_g$ is kinetic rather than equilibrium, cooling ten times faster or probing at higher oscillatory frequency shifts apparent $T_g$ upward by roughly $3\text{–}7\ \mathrm{K}$ per decade.

## Derivation: Fox copolymer/plasticizer law, Flory–Fox & WLF superposition

### 1. Fox equation and Flory–Fox chain-end depression

For a homogeneous miscible random copolymer (such as PLGA blending lactide mass fraction $w_1$ and glycolide mass fraction $w_2 = 1 - w_1$) or a molecularly dissolved polymer–plasticizer mixture (such as water hydrating a hydrophilic polyester or gelatin film), assuming additive specific volume thermal expansion yields the **Fox equation**:

$$
\frac{1}{T_g} = \frac{w_1}{T_{g,1}} + \frac{w_2}{T_{g,2}}, \qquad T_g, T_{g,1}, T_{g,2} \text{ strictly in Kelvin (K)!}
$$

Never plug Celsius values into the Fox equation: $1/T$ arises from reciprocal absolute thermal expansion ratios, so Celsius numbers produce nonsensical singularities near $0^\circ\mathrm{C}$! Because liquid water has an extraordinarily low amorphous glass transition ($T_{g,\mathrm{water}} \approx 136\ \mathrm{K}$), even $5\text{–}10\ \mathrm{wt\%}$ absorbed water slashes $T_g$ of dry hydrophilic polymers by $30\text{–}60\ \mathrm{K}$—frequently pulling a dry room-temperature glass right below $310.15\ \mathrm{K}$ physiological incubator temperature!

Chain ends also inject free volume because terminal monomers possess extra translational freedom compared to tethered interior monomers. Since chain-end number density scales as $2 \rho N_A / M_n$, equating total free volume at $T_g(M_n)$ to the universal threshold $f_g$ gives the **Flory–Fox molecular-weight equation**:

$$
T_g(M_n) = T_{g,\infty} - \frac{K_{\mathrm{FF}}}{M_n}.
$$

Consequently, during bulk hydrolytic degradation of PLGA scaffolds (Module 14), chain scission lowers $M_n$ steadily, depressing $T_g(M_n)$ while water simultaneously plasticizes the matrix—triggering abrupt scaffold collapse once hydrated $T_g$ drops below $310.15\ \mathrm{K}$!

### 2. Doolittle free-volume viscosity and the Williams–Landel–Ferry (WLF) equation

Above $T_g$ (roughly across $T_g < T < T_g + 100\ \mathrm{K}$), cooperative segmental mobility follows the empirical **Doolittle free-volume law** $\eta(T) = A \exp(B / f(T))$ with linear free-volume expansion $f(T) = f_{\mathrm{ref}} + \alpha_f (T - T_{\mathrm{ref}})$. Defining the horizontal time–temperature superposition **shift factor** $a_T = \tau(T) / \tau(T_{\mathrm{ref}}) \approx \eta(T) / \eta(T_{\mathrm{ref}})$ and taking base-10 logarithms yields:

$$
\log_{10} a_T = \frac{B}{2.303}\!\left(\frac{1}{f_{\mathrm{ref}} + \alpha_f(T - T_{\mathrm{ref}})} - \frac{1}{f_{\mathrm{ref}}}\right) = \frac{-C_1 (T - T_{\mathrm{ref}})}{C_2 + (T - T_{\mathrm{ref}})},
$$

where $C_1 = B / (2.303\,f_{\mathrm{ref}})$ and $C_2 = f_{\mathrm{ref}} / \alpha_f$ (with universal glass-referenced values $C_1^g \approx 17.44$ and $C_2^g \approx 51.6\ \mathrm{K}$ when $T_{\mathrm{ref}} = T_g$). Every relaxation time shifts identically in a **thermorheologically simple** polymer:

$$
\tau(T) = a_T\,\tau(T_{\mathrm{ref}}), \qquad G'(\omega, T) = G'(a_T \omega, T_{\mathrm{ref}}).
$$

Notice how dramatically WLF beats simple Arrhenius scaling near $T_g$: warming just $15\text{–}20\ \mathrm{K}$ above $T_g$ routinely accelerates chain diffusion and printed-layer weld-line healing by $10^3\text{–}10^5\times$!

### 3. Physical aging (structural enthalpy/volume relaxation below $T_g$)

Below $T_g$, a quenched amorphous glass sits trapped above its extrapolated equilibrium liquid density with excess free volume. Over hours, days, and months (aging time $t_e$), local segmental rearrangements gradually densify the glass toward equilibrium (Struik physical aging), shifting creep relaxation times upward as $t_{\mathrm{rel}} \propto t_e^\mu$ ($\mu \approx 1$). Densification raises modulus and yield stress while suppressing plastic shear yielding—turning ductile freshly printed amorphous thermoplastics progressively more brittle during shelf storage! Unlike chemical hydrolysis, **physical aging is completely reversible**: briefly annealing above $T_g$ erases thermal history and restores equilibrium free volume.

## Fully worked example

Evaluate five synthetic glass-transition and WLF superposition benchmarks:

1. **Fox equation for PLGA 50:50 vs. 75:25 ($T_{g,\mathrm{PLA}} = 330.0\ \mathrm{K}$, $T_{g,\mathrm{PGA}} = 310.0\ \mathrm{K}$):**
   For PLGA 50:50 ($w_1 = w_2 = 0.500$):
   $$
   \frac{1}{T_g} = \frac{0.500}{330.0} + \frac{0.500}{310.0} = 0.0015152 + 0.0016129 = 0.0031281\ \mathrm{K^{-1}} \implies T_g = 319.69\ \mathrm{K}.
   $$
   For lactide-rich PLGA 75:25 ($w_1 = 0.750$, $w_2 = 0.250$):
   $$
   \frac{1}{T_g} = \frac{0.750}{330.0} + \frac{0.250}{310.0} = 0.0022727 + 0.0008065 = 0.0030792\ \mathrm{K^{-1}} \implies T_g = 324.76\ \mathrm{K}.
   $$

2. **Flory–Fox end-group depression ($T_{g,\infty} = 335.0\ \mathrm{K}$, $K_{\mathrm{FF}} = 100{,}000\ \mathrm{K\cdot g/mol}$, $M_n = 10{,}000\ \mathrm{g/mol}$):**
   $$
   T_g = 335.0 - \frac{100{,}000}{10{,}000} = 335.0 - 10.0 = 325.0\ \mathrm{K}.
   $$

3. **WLF shift exponent $\log_{10} a_T$ and relaxation speedup ($C_1 = 12.0$, $C_2 = 51.6\ \mathrm{K}$, $T - T_{\mathrm{ref}} = +17.2\ \mathrm{K}$, $\tau(T_{\mathrm{ref}}) = 40.0\ \mathrm{s}$):**
   $$
   \log_{10} a_T = \frac{-(12.0)(17.2)}{51.6 + 17.2} = \frac{-206.4}{68.8} = -3.000 \implies a_T = 10^{-3.000} = 0.001000,
   $$
   $$
   \tau(T) = (0.001000)(40.0\ \mathrm{s}) = 0.0400\ \mathrm{s} = 40.0\ \mathrm{ms}.
   $$

4. **Water plasticization of a dry bioresorbable polymer ($w_{\mathrm{water}} = 0.100$ at $136.0\ \mathrm{K}$, $w_{\mathrm{poly}} = 0.900$ at $360.0\ \mathrm{K}$):**
   $$
   \frac{1}{T_g} = \frac{0.100}{136.0} + \frac{0.900}{360.0} = 0.0007353 + 0.0025000 = 0.0032353\ \mathrm{K^{-1}} \implies T_g = 309.09\ \mathrm{K}.
   $$
   Absorbing just $10\%$ water pulls $T_g$ $51\ \mathrm{K}$ downward—below physiological $310.15\ \mathrm{K}$, causing immediate rubbery softening upon immersion!

## Regimes and model breakdown

Applying Fox and WLF relations without verifying microstructure creates four common failures:

- **Phase-separated block copolymers and semicrystalline polymers:** The Fox equation holds ONLY for single-phase miscible blends or random copolymers! Immiscible diblock copolymers (such as polystyrene-b-polybutadiene or phase-separated polyurethane elastomers) display **two distinct $T_g$ transitions** rather than one harmonic average, while semicrystalline PCL ($T_g \approx 213\ \mathrm{K}$, $T_m \approx 333\ \mathrm{K}$) derives its room-temperature rigidity from crystallites rather than vitrification.
- **Thermorheological complexity breaking WLF:** Multi-phase blends, semicrystalline melts near $T_m$, and reversible physically associated hydrogels violate single-shift-factor WLF superposition because crystalline melting, hydrogen-bond dissociation, and segmental Rouse modes follow different temperature dependencies.
- **High-temperature Arrhenius crossover:** Above roughly $T_g + 100\ \mathrm{K}$ (relevant inside high-temperature thermoplastic extrusion nozzles), free volume becomes abundant and viscosity transitions from super-Arrhenius WLF back to ordinary Arrhenius $\eta \propto \exp(E_a / (R T))$.
- **Confinement shifts in electrospun nanofibers:** In sub-$100\ \mathrm{nm}$ electrospun fibers or ultrathin films, high surface-to-volume ratios add mobile free-surface layers that depress apparent $T_g$ relative to bulk pellets.

All transition temperatures, WLF constants, and plasticization shifts above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical or regulatory claims.
