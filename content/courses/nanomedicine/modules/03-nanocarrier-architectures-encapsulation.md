# Module 3: Nanocarrier Architectures — Liposomes, Micelles, LNPs & Encapsulation Stoichiometry

**Scope notice:** All lipid ratios, N/P ratios, and encapsulation efficiencies below are synthetic accounting examples. This module does not supply synthesis recipes, microfluidic mixing settings, or clinical formulation guidance.

## Learning objectives

1. Predict amphiphile self-assembly morphology (spherical micelle, cylindrical micelle, or bilayer vesicle) using Israelachvili's critical packing parameter.
2. Quantify thermodynamic disassembly risk for micelles versus kinetic entrapment for bilayers and compute liposomal lipid count and internal aqueous volume.
3. Reconcile encapsulation efficiency (EE), drug loading (DL), drug-to-lipid ratio (D/L), and total mass-balance recovery across feed, encapsulated, and unencapsulated fractions.

## Amphiphile packing geometry and carrier architectures

Self-assembled soft nanocarriers fall into distinct structural classes governed by amphiphile geometry and thermodynamic vs kinetic stability. Israelachvili's packing parameter relates hydrophobic tail volume v, optimal headgroup area a_0, and critical tail length l_c:

P = v / (a_0 l_c).

When P < 1/3 (large headgroup, single tail), molecules pack into high-curvature spherical micelles. When 1/3 < P < 1/2, cylindrical or worm-like micelles form. When 1/2 < P < 1 (two tails, balanced headgroup such as phosphatidylcholine), planar or closed bilayer vesicles—liposomes—are favored because cylindrical curvature frustrates tail packing. When P > 1 (small headgroup, bulky polyunsaturated or branched tails), inverted hexagonal or non-lamellar phases emerge, which are intentionally leveraged inside ionizable lipid nanoparticles (LNPs) upon endosomal acidification.

Architecture dictates stability upon dilution. Polymeric or surfactant micelles exist in dynamic equilibrium with free unimers above their critical micelle concentration (CMC). If a micellar suspension at concentration C_0 is diluted into a large volume such that C_total < CMC, micelles thermodynamically disassemble into unimers, dumping encapsulated hydrophobic cargo prematurely. By contrast, bilayer liposomes and core-crosslinked or LNP nanoparticles have negligible free-lipid solubility (effectively sub-nanomolar CMC), so they remain kinetically intact upon dilution unless disrupted by shear, serum lipases, or surfactant exchange.

## Liposome geometry and LNP charge stoichiometry

Consider a spherical unilamellar liposome of outer radius R = 50 nm, bilayer thickness t_b = 4.5 nm, and mean lipid headgroup area a_0 = 0.65 nm². Counting both outer leaflet (radius R) and inner leaflet (radius R − t_b = 45.5 nm):

N_lip ≈ 4 π [ R² + (R − t_b)² ] / a_0 = 4π (2500 + 2070.25) / 0.65 ≈ 88,354 lipids per vesicle.

The internal aqueous lumen radius is R_in = R − t_b = 45.5 nm, giving an internal aqueous volume V_in = (4/3)π (45.5 × 10⁻⁹ m)³ = 3.946 × 10⁻²² m³ = 3.946 × 10⁻¹⁹ L. This geometric limit explains why small liposomes carry far less passive aqueous solute per lipid than larger vesicles unless active remote-loading (such as pH-gradient ion trapping) precipitates drug inside the lumen.

For nucleic-acid LNPs, complexation relies on the dimensionless N/P ratio: moles of ionizable/cationic amine nitrogen atoms (N) divided by moles of nucleic-acid phosphate groups (P). Each nucleotide carries approximately one phosphate (~330 g/mol average per nucleotide). If 1.0 mg of synthetic nucleic acid contains 1.0 × 10⁻³ / 330 = 3.03 × 10⁻⁶ mol phosphate, achieving N/P = 6.0 with a mono-amine ionizable lipid requires 6.0 × 3.03 × 10⁻⁶ = 1.82 × 10⁻⁵ mol of ionizable lipid.

## Encapsulation efficiency, drug loading, and mass balance

Three distinct dimensionless metrics quantify payload incorporation and must never be conflated:

EE (%) = (m_encap / m_feed) × 100%,
DL (%) = [ m_encap / (m_encap + m_carrier) ] × 100%,
D/L = m_encap / m_carrier.

Here m_feed is initial drug mass added, m_encap is drug retained in purified carriers, and m_carrier is total carrier excipient mass (e.g., lipids or polymer). Notice that high EE does not imply high DL: adding excess lipid raises EE toward 100% while driving DL and D/L downward, forcing a larger total excipient burden per unit payload.

Mass-balance closure provides an essential conservation check after purification (dialysis or size-exclusion chromatography):

MBR (%) = [ (m_encap + m_free) / m_feed ] × 100%,

where m_free is unencapsulated drug recovered in the filtrate. If m_feed = 10.0 mg, m_encap = 6.5 mg, and m_free = 2.0 mg, then EE = 65.0%, whereas MBR = 85.0%, leaving 1.5 mg (15.0%) unaccounted for (e.g., adsorbed to membranes, degraded, or mis-assayed). Reporting EE alone without checking MBR hides systematic payload loss.

## Common mistakes

- Confusing Encapsulation Efficiency (m_encap / m_feed) with Drug Loading (m_encap / (m_encap + m_carrier)).
- Using outer radius R instead of inner radius R − t_b when computing liposome internal aqueous volume.
- Ignoring dilution below CMC when evaluating micellar stability in large volume compartments.
- Omitting unencapsulated filtrate mass m_free and thereby failing to verify mass-balance recovery.

## Comparator link

Compare carrier architectures and biomedical polymer/lipid systems with [MIT OCW 3.051J](https://ocw.mit.edu/courses/3-051j-materials-for-biomedical-applications-spring-2006/pages/syllabus/).
