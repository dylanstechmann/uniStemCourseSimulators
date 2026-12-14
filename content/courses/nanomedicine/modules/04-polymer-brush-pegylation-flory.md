# Module 4: Polymer-Brush Stealth & PEGylation — Flory Radius & Mushroom-to-Brush Regimes

**Scope notice:** All polymer molecular weights, graft densities, and steric parameters below are synthetic teaching values. This module does not authorize real surface modification protocols or biological safety claims.

## Learning objectives

1. Compute the Flory radius R_F and mean anchor spacing D from polymer molecular weight and surface grafting density.
2. Distinguish mushroom, intermediate overlap, and extended polymer-brush regimes using the dimensionless overlap ratio D/R_F and dimensionless coverage σ π R_F².
3. Evaluate Alexander–de Gennes brush thickness scaling and explain the physical trade-off between opsonin exclusion and ligand accessibility.

## Chain dimensions and grafting geometry

Grafting hydrophilic flexible polymers such as poly(ethylene glycol) (PEG) onto a nanoparticle surface creates a conformational entropy penalty when approaching plasma proteins compress the chains. Each PEG repeat unit (–CH₂CH₂O–) has molar mass M_0 = 44 g/mol and effective Kuhn/monomer step length a ≈ 0.35 nm. A chain of molar mass M_w contains N = M_w / 44 repeat units. For example, 2000 g/mol PEG (PEG2k) has N = 2000 / 44 ≈ 45.45 monomers, while 5000 g/mol PEG (PEG5k) has N ≈ 113.6 monomers.

In a good aqueous solvent where excluded-volume repulsion swells the coil, the unperturbed coil size is the Flory radius:

R_F = a N^(3/5).

(Under ideal θ-solvent conditions, coil size scales as a N^(1/2), which is smaller.) For PEG2k with a = 0.35 nm and N = 45.45, R_F = 0.35 × (45.45)^0.6 = 0.35 × 9.880 = 3.458 nm. For PEG5k (N = 113.6), R_F = 0.35 × (113.6)^0.6 ≈ 5.98 nm.

Surface grafting density σ (chains per nm²) is related to adsorbed mass per area Γ (kg/m²) by σ = Γ N_A / M_w (with unit conversion 10⁻¹⁸ m²/nm²). On a lattice, the average distance between adjacent anchor points is:

D = σ^(−1/2).

If σ = 0.25 chains/nm², then D = (0.25)^(−1/2) = 2.0 nm. Comparing anchor spacing D to coil size R_F determines whether neighboring chains are isolated or crowding one another.

## Mushroom vs brush regimes

Two equivalent geometric criteria classify grafted chains:
- **Mushroom regime (D > R_F, or σ π R_F² < 1):** Chains do not overlap laterally; each chain forms an isolated hemispherical coil of height ~R_F, leaving patches of bare nanoparticle surface wider than D between coils through which small proteins (diameter 3–6 nm) can diffuse and adsorb.
- **Brush regime (D < R_F, typically D < R_F / 2 or σ π R_F² ≫ 1):** Lateral crowding forces chains to stretch radially outward perpendicular to the surface. Under Alexander–de Gennes scaling for planar or weakly curved brushes (L ≪ R_particle):

L_brush ≈ N a (a / D)^(2/3) = N a^(5/3) σ^(1/3).

**Worked calculation:** Suppose PEG2k (N = 45.45, a = 0.35 nm, R_F = 3.458 nm) is grafted at σ = 0.040 chains/nm² vs σ = 0.36 chains/nm².
At σ = 0.040 nm⁻², D = (0.040)^(−1/2) = 5.00 nm. Since D = 5.00 nm > R_F = 3.458 nm (and D/R_F = 1.45), the chains sit in the isolated **mushroom** regime—gaps up to ~5 nm allow albumin or complement proteins to reach the core.
At σ = 0.36 nm⁻², D = (0.36)^(−1/2) = 1.667 nm. Now D < R_F (D/R_F = 0.482), and L_brush ≈ 45.45 × 0.35 × (0.35 / 1.667)^(2/3) = 15.91 × (0.210)^(0.6667) = 15.91 × 0.3534 = 5.62 nm. Because D = 1.67 nm is smaller than typical serum protein diameters (4–10 nm) and the brush extends 5.6 nm, steric compression imposes an energetic barrier exceeding several k_B T against protein penetration.

## Stealth vs targeting and curvature limits

Increasing σ and PEG length does not improve performance monotonically. First, on highly curved small nanoparticles (R_particle < 15 nm), available volume expands outward as (1 + L/R_particle)², relaxing chain stretching compared with a flat surface (Daoud–Cotton spherical brush scaling). Second, excessive PEG density can bury short targeting ligands conjugated to the core, or induce anti-PEG IgM recognition upon repeated exposure, accelerating clearance rather than prolonging circulation. Third, in liposomes, incorporating too much PEG-lipid (> ~8–10 mol%) destabilizes bilayers into mixed micelles because PEG-lipids have small packing parameters P < 1/3.

## Common mistakes

- Using ideal-chain scaling N^(1/2) instead of good-solvent Flory scaling N^(3/5) when modeling hydrated PEG at 37 °C.
- Confusing D = σ^(−1/2) with 1/σ (area per chain vs linear spacing).
- Treating the mushroom-to-brush crossover as a guarantee of zero protein adsorption rather than a continuous steric barrier modulated by brush defects and particle curvature.

## Comparator link

Compare polymer surface physics and steric stabilization with [MIT OCW 3.052](https://ocw.mit.edu/courses/3-052-nanomechanics-of-materials-and-biomaterials-spring-2007/pages/syllabus/).
