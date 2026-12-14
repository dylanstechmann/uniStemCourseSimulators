# Module 1: Nanoscale Scaling Laws — Surface-to-Volume Ratio, Kelvin Solubility & Laplace Pressure

**Scope notice:** This module uses synthetic model parameters to teach continuum nanoscale thermodynamics. It does not supply formulation recipes, synthesis protocols, clinical dosing, or regulatory guidance.

## Learning objectives

1. Quantify how surface-area-to-volume ratio and specific surface area scale inversely with particle radius for spherical and non-spherical carriers.
2. Apply the Kelvin (Ostwald–Freundlich) equation to calculate curvature-enhanced equilibrium solubility and identify the regime where Ostwald ripening destabilizes polydisperse suspensions.
3. Calculate Young–Laplace internal overpressure across curved interfaces and evaluate its mechanical impact on droplet and vesicle stability.

## Why geometry dominates at the nanoscale

Shrinking a carrier from a millimeter pellet to a 50 nm nanoparticle does not merely reduce total mass; it changes the physical balance between bulk volume energy and interfacial free energy. For a sphere of radius R, surface area A = 4πR² and volume V = (4/3)πR³, giving a geometric surface-to-volume ratio:

A / V = 3 / R.

When mass density ρ is constant, the specific surface area per unit mass is S_m = A / (ρ V) = 3 / (ρ R). Reducing particle radius by a factor of 100 (for instance from R = 5 µm to R = 50 nm) increases both A/V and S_m by a factor of 100. For a lipid or polymer nanoparticle with ρ = 1000 kg/m³ and R = 50 nm = 5.0 × 10⁻⁸ m, S_m = 3 / (1000 × 5.0 × 10⁻⁸) = 6.0 × 10⁴ m²/kg (60 m²/g). Every gram of carrier exposes tens of square meters of interface to surrounding solvent and dissolved macromolecules. Consequently, interfacial processes—solvent drag, surfactant partitioning, surface charge screening, and protein adsorption—become dominant rather than minor boundary corrections.

A useful sanity check compares surface-layer volume to total particle volume. If an outer molecular shell has thickness δ ≪ R, its fraction of total volume is approximately 3δ/R. For δ = 0.5 nm and R = 5 nm (diameter 10 nm), roughly 30% of the particle's molecular volume resides within the interfacial shell, whereas at R = 500 nm the shell is only 0.3%.

## Kelvin (Ostwald–Freundlich) curvature solubility

Molecules at a strongly convex surface possess fewer cohesive neighbors than molecules at a planar interface, raising their chemical potential. Balancing chemical potential across a curved interface of radius R and interfacial tension γ yields the Kelvin (Ostwald–Freundlich) equation for equilibrium solubility C(R) relative to the planar bulk solubility C_∞:

C(R) / C_∞ = exp( 2 γ V_m / (R_gas T R) ),

where V_m is the molar volume of the solute phase (m³/mol), γ is the solid–liquid or liquid–liquid interfacial tension (J/m² = N/m), R_gas = 8.314 J/(mol·K), and T is absolute temperature (K). Notice the dimensionless Kelvin length scale L_K = 2 γ V_m / (R_gas T). Whenever R is comparable to or smaller than a few times L_K, curvature strongly elevates local solubility.

**Worked numerical check:** Consider a synthetic poorly soluble crystal with C_∞ = 0.020 mol/m³, γ = 0.030 J/m², V_m = 2.0 × 10⁻⁴ m³/mol, and T = 310 K. Then 2 γ V_m / (R_gas T) = (2 × 0.030 × 2.0 × 10⁻⁴) / (8.314 × 310) = 4.656 × 10⁻⁹ m = 4.656 nm. At R = 25 nm, C(25 nm) / C_∞ = exp(4.656 / 25) = exp(0.1862) ≈ 1.205, a 20.5% solubility increase. At R = 250 nm, C(250 nm) / C_∞ = exp(0.01862) ≈ 1.019, less than 2%.

This difference creates a concentration gradient in any polydisperse suspension: smaller particles dissolve because the bulk continuous phase sits between C(R_large) and C(R_small), while solute diffuses and re-precipitates onto larger particles (Ostwald ripening). Under diffusion-limited Lifshitz–Slyozov–Wagner (LSW) scaling, mean cube radius grows linearly with time: R̄³(t) − R̄³(0) = K_LSW t.

## Young–Laplace pressure across curved interfaces

Interfacial tension also induces a hydrostatic pressure jump ΔP = P_in − P_out across a curved fluid–fluid interface. For a sphere of radius R:

ΔP = 2 γ / R.

For a synthetic nanoemulsion droplet with γ = 0.020 N/m and R = 40 nm = 4.0 × 10⁻⁸ m, ΔP = (2 × 0.020) / (4.0 × 10⁻⁸) = 1.0 × 10⁶ Pa = 1.0 MPa (about 10 bar). By contrast, a 40 µm droplet experiences only 1.0 kPa. High internal Laplace pressure accelerates solute partitioning, alters phase equilibria inside nanoemulsion cores, and drives mechanical rupture unless interfacial tension is lowered by amphiphiles or resisted by a rigid shell.

## Common mistakes

- Substituting particle diameter d instead of radius R into A/V = 3/R, ΔP = 2γ/R, or the Kelvin exponent (causing a factor-of-2 error).
- Mixing units in the Kelvin exponent (e.g., cm³/mol with J/m² and nm without converting all lengths to meters).
- Treating Kelvin solubility elevation as a permanent equilibrium in polydisperse suspensions rather than recognizing the resulting Ostwald ripening drift toward larger sizes.
- Extrapolating equilibrium continuum formulas below 1–2 nm where molecular granularity replaces a uniform surface tension γ.

## Comparator link

For broader nanomechanical surface-energy context, see the link-only comparator [MIT OCW 3.052 — Nanomechanics of Materials and Biomaterials](https://ocw.mit.edu/courses/3-052-nanomechanics-of-materials-and-biomaterials-spring-2007/pages/syllabus/).
