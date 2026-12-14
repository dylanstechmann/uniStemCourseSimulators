# Module 2: Colloidal Stability & Surface Charge — DLVO Potential & Zeta Potential

**Scope notice:** All ionic strengths, Hamaker constants, and surface potentials in this module are synthetic teaching values. Nothing here provides laboratory assay instructions, formulation approvals, or clinical claims.

## Learning objectives

1. Calculate the Debye screening length λ_D as a function of ionic strength and explain how physiological salt compresses the electrical double layer.
2. Evaluate total Derjaguin–Landau–Verwey–Overbeek (DLVO) interaction energy V_tot(h) by combining van der Waals attraction and screened electrostatic repulsion.
3. Interpret zeta potential ζ from electrophoretic mobility and explain why high |ζ| in deionized water does not guarantee stability in high-salt biological media.

## Electrical double layer and Debye screening

A charged nanoparticle suspended in an aqueous electrolyte attracts counter-ions and repels co-ions, forming an electrical double layer whose characteristic decay thickness is the Debye screening length λ_D = κ⁻¹:

κ⁻¹ = λ_D = √( ε_0 ε_r k_B T / (2 N_A e² I) ),

where ε_0 = 8.854 × 10⁻¹² F/m, ε_r is relative permittivity (~78.5 in water at 298 K), k_B = 1.3806 × 10⁻²³ J/K, N_A = 6.022 × 10²³ mol⁻¹, e = 1.602 × 10⁻¹⁹ C, and I = (1/2) Σ c_i z_i² is molar ionic strength expressed in mol/m³ (1 mM of 1:1 electrolyte corresponds to I = 1 mol/m³). At 298 K in water, this simplifies to the convenient scaling rule:

λ_D (nm) ≈ 0.304 / √( I_M ),

where I_M is ionic strength in mol/L (M). In low-salt 1 mM NaCl (I_M = 0.001 M), λ_D ≈ 0.304 / √0.001 ≈ 9.61 nm. At 150 mM physiological ionic strength (I_M = 0.150 M), λ_D ≈ 0.304 / √0.150 ≈ 0.785 nm. Raising ionic strength from 1 mM to 150 mM compresses the electrostatic shield by more than a factor of 12, collapsing the repulsive range to less than one nanometer.

## Total DLVO interaction energy

Classical DLVO theory models the pair interaction between two identical spheres of radius R separated by surface-to-surface gap h (with h ≪ R and κR ≫ 1) as the sum of non-retarded van der Waals attraction and linearized double-layer repulsion:

V_vdW(h) = − A_H R / (12 h),
V_elec(h) = 2 π ε_0 ε_r R ψ_0² exp(−κ h),
V_tot(h) = V_vdW(h) + V_elec(h),

where A_H is the effective Hamaker constant across the medium (typically 10⁻²¹ to 10⁻²⁰ J for polymeric/lipid carriers in water) and ψ_0 is the effective surface (or Stern/zeta) potential in volts. Because V_vdW scales as −1/h while V_elec decays exponentially as exp(−κh), van der Waals attraction always wins at very small separations (primary minimum, irreversible coagulation) unless a short-range steric barrier prevents contact. At intermediate separations (h ~ 1–5 nm), V_tot(h) may exhibit an energy barrier ΔV_max.

Kinetic stability depends on the ratio ΔV_max / (k_B T) through the Fuchs stability ratio W ≈ exp(ΔV_max / (k_B T)) (or more generally an integral over the barrier). At 310 K, k_B T = 4.28 × 10⁻²¹ J. An energy barrier of ΔV_max = 20 k_B T gives W ~ 4.9 × 10⁸, slowing aggregation by eight orders of magnitude compared with diffusion-limited Smoluchowski collisions. Conversely, if salt addition lowers ΔV_max below ~5 k_B T, thermal energy rapidly drives particles over the barrier into irreversible aggregation.

**Worked calculation:** Two synthetic spheres of radius R = 50 nm have A_H = 6.0 × 10⁻²¹ J and effective surface potential ψ_0 = −0.030 V in aqueous buffer at 298 K (ε_0 ε_r = 6.95 × 10⁻¹⁰ F/m, k_B T = 4.11 × 10⁻²¹ J). At h = 2.0 nm:
V_vdW = −(6.0 × 10⁻²¹ × 50 × 10⁻⁹) / (12 × 2.0 × 10⁻⁹) = −1.25 × 10⁻²⁰ J = −3.04 k_B T.
At I_M = 0.005 M (λ_D = 4.30 nm, κ = 0.2326 nm⁻¹), κh = 0.4651, exp(−κh) = 0.6281:
V_elec = 2π (6.95 × 10⁻¹⁰) (50 × 10⁻⁹) (0.030)² (0.6281) = 1.234 × 10⁻¹⁹ J = +30.0 k_B T, giving net repulsion V_tot = +27.0 k_B T (stable).
At I_M = 0.150 M (λ_D = 0.785 nm, κ = 1.274 nm⁻¹), κh = 2.548, exp(−κh) = 0.0782:
V_elec drops to 3.74 k_B T, so V_tot = −3.04 + 3.74 = +0.70 k_B T—far below the ~15–20 k_B T kinetic stability margin.

## Zeta potential and electrophoretic mobility

Because the true Stern potential cannot be measured directly, experiments report the zeta potential ζ at the hydrodynamic slipping plane from measured electrophoretic mobility μ_e = v_drift / E via Henry's equation:

μ_e = (2 ε_0 ε_r ζ / (3 η)) f(κ R),

where η is solvent viscosity and f(κR) transitions smoothly from 1.0 in the Hückel limit (κR ≪ 1) to 1.5 in the Smoluchowski limit (κR ≫ 1, yielding μ_e = ε_0 ε_r ζ / η). At 150 mM salt, a 50 nm nanoparticle has κR ≈ 64 ≫ 1, validating the Smoluchowski limit, whereas a 5 nm particle in 1 mM salt has κR ≈ 0.52 and requires Henry's intermediate factor f(κR) ≈ 1.03 rather than 1.5. Importantly, ζ is a shear-plane potential measured under specific pH and electrolyte conditions: reporting |ζ| = 35 mV in pure water does not imply electrostatic stability in physiological serum, where screening shrinks λ_D and multivalent ions compress or invert surface charge.

## Common mistakes

- Using molarity directly instead of ionic strength I = (1/2) Σ c_i z_i² for 2:1 or divalent salts (e.g., 10 mM CaCl₂ has I = 30 mM, not 10 mM).
- Applying the Smoluchowski limit (f = 1.5) to tiny particles at low ionic strength where κR < 1.
- Assuming high |ζ| measured in deionized water prevents salt-induced aggregation without checking κ⁻¹ and steric stabilization.

## Comparator link

Compare with continuum colloidal and interfacial interactions in [MIT OCW 3.052](https://ocw.mit.edu/courses/3-052-nanomechanics-of-materials-and-biomaterials-spring-2007/pages/syllabus/).
