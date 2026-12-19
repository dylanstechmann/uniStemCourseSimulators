# Module 6: Intravascular Transport & Margination — Stokes Drag, Péclet Number & MPS Clearance

**Scope notice:** Flow velocities, shear rates, and clearance constants in this module are synthetic microvascular models. This module does not supply clinical pharmacokinetics or human vascular intervention guidance.

## Learning objectives

1. Calculate nanoparticle diffusivity via the Stokes–Einstein relation and evaluate particle Péclet numbers in shear flow.
2. Explain how size and shape govern radial margination toward vessel walls versus convective entrainment in the core stream.
3. Quantify competing intravascular clearance limits: renal glomerular cutoff, wall hydrodynamic drag detachment, and mononuclear phagocyte system (MPS) sequestration.

## Brownian diffusion and shear Péclet number

Inside a microvessel, a nanoparticle of hydrodynamic radius R_h undergoes both random thermal Brownian motion and convective advection by plasma flow. The Stokes–Einstein translational diffusivity in a fluid of dynamic viscosity η is:

D = k_B T / (6 π η R_h).

At T = 310 K (k_B T = 4.28 × 10⁻²¹ J) and synthetic plasma viscosity η = 1.2 × 10⁻³ Pa·s, a particle with R_h = 50 nm = 5.0 × 10⁻⁸ m has D = (4.28 × 10⁻²¹) / (6π × 1.2 × 10⁻³ × 5.0 × 10⁻⁸) = 3.78 × 10⁻¹² m²/s (3.78 µm²/s). Its root-mean-square 1D diffusion distance over t = 10 s is √(2 D t) = √(75.6) ≈ 8.7 µm—comparable to capillary radius, yet much smaller than arteriole or venule radii (50–200 µm).

Comparing shear advection to Brownian diffusion defines the particle shear Péclet number:

Pe_shear = γ̇ R_h² / D,

where γ̇ is local fluid shear rate (s⁻¹). In a Poiseuille vessel of radius R_v and volumetric flow rate Q, wall shear rate is γ̇_w = 4 Q / (π R_v³). For γ̇_w = 500 s⁻¹, R_h = 50 nm, and D = 3.78 × 10⁻¹² m²/s:
Pe_shear = 500 × (5.0 × 10⁻⁸)² / (3.78 × 10⁻¹²) = 3.31 × 10⁻⁴ ≪ 1.
Because Pe_shear ≪ 1 for sub-100 nm spheres, Brownian motion dominates over particle-scale shear rotation, whereas at the vessel scale (channel half-height H = 50 µm, mean velocity U = 5 mm/s), the convective Péclet number Pe_v = U H / D = (0.005 × 5 × 10⁻⁵) / (3.78 × 10⁻¹²) ≈ 6.6 × 10⁴ ≫ 1, meaning convection outpaces radial diffusion across large vessels.

## Margination and wall shear detachment

To bind vascular endothelium, carriers must first **marginate** from the cell-free plasma core to the vessel wall. Sub-100 nm nanoparticles rely on red-blood-cell (RBC) volume exclusion and shear-induced dispersion rather than inertial lift, which scales weakly for nanoscale objects. Larger particles (500 nm–2 µm) or high-aspect-ratio ellipsoids experience stronger RBC-collision-driven margination toward the cell-free layer, but once tethered at the wall, they suffer much larger hydrodynamic drag force:

F_drag ≈ 6 π η R_h y_c γ̇_w f_wall,

where y_c ≈ R_h is the center-of-mass height above the wall and f_wall ≈ 1.7 accounts for wall proximity. Thus F_drag scales as R_h² γ̇_w! Doubling particle radius quadruples the fluid shear force trying to peel the carrier off endothelial receptors.

## Competing clearance sinks: renal cutoff vs MPS

Two size-dependent physiological filters bracket the intravascular circulation window:
- **Renal glomerular filtration (< ~5–6 nm hydrodynamic diameter):** Ultra-small carriers pass rapidly through glomerular fenestrations, yielding short plasma half-lives unless bound to serum proteins.
- **Mononuclear phagocyte system (MPS, liver Kupffer cells and splenic macrophages):** Larger carriers (> 150–200 nm), rigid aggregates, or unshielded hydrophobic/charged particles are rapidly opsonized and sequestered in liver and spleen sinusoids.

In a simplified linear first-order competing clearance model, total plasma elimination rate constant is k_elim = k_renal + k_MPS + k_target. If k_renal = 0.02 h⁻¹, k_MPS = 0.35 h⁻¹, and k_target = 0.03 h⁻¹, the fraction reaching target before clearance is only k_target / k_elim = 0.03 / 0.40 = 7.5%, even before tissue penetration barriers act.

## Common mistakes

- Using particle radius in nanometers without converting to meters in Stokes–Einstein or Pe_shear calculations.
- Assuming smaller particles always marginate faster than larger particles, ignoring RBC-driven exclusion and wall-layer dynamics.
- Forgetting that wall drag scales with R_h² (radius times center-of-mass distance from wall), creating a sharp detachment penalty for oversized carriers.

## Comparator link

Compare vascular transport and endothelial interactions with [MIT OCW 20.441J](https://ocw.mit.edu/courses/20-441j-biomaterials-tissue-interactions-fall-2009/pages/syllabus/).
