# Module 3: Nanocarrier Architectures — Liposomes, Micelles, LNPs & Encapsulation Stoichiometry

**Scope notice:** All lipid ratios, $\text{N/P}$ ratios, and encapsulation efficiencies below are synthetic accounting examples. This module does not supply synthesis recipes, microfluidic mixing settings, clinical dosing protocols, GMP batch-release criteria, or regulatory guidance.

## Learning objectives

1. Predict amphiphile self-assembly morphology (spherical micelle, cylindrical micelle, bilayer vesicle, or inverted phase) using Israelachvili's critical packing parameter.
2. Quantify thermodynamic disassembly risk for micelles versus kinetic entrapment for bilayers, and compute liposomal lipid count, internal lumen volume, and LNP $\text{N/P}$ charge stoichiometry.
3. Reconcile encapsulation efficiency ($\text{EE}$), drug loading ($\text{DL}$), drug-to-lipid ratio ($\text{D/L}$), and total mass-balance recovery ($\text{MBR}$) across feed, encapsulated, and unencapsulated fractions.

## Amphiphile packing geometry and thermodynamic versus kinetic stability

Soft nanocarriers self-assemble from amphiphiles whose hydrophobic tails minimize aqueous exposure while hydrophilic headgroups maximize hydration and mutual electrostatic or steric separation. **Israelachvili's critical packing parameter** $P$ compares the effective hydrophobic tail volume $v$ to the cylinder defined by optimal interfacial headgroup area $a_0$ and critical fully extended chain length $l_c$:

$$P = \frac{v}{a_0 l_c}.$$

Geometric cone-versus-cylinder packing dictates equilibrium curvature:
- **$P < \frac{1}{3}$ (conical amphiphiles, single tail, bulky headgroup):** Pack into high-curvature spherical micelles (e.g., PEG-lipids, lysolipids, many block-copolymer surfactants).
- **$\frac{1}{3} < P < \frac{1}{2}$ (truncated cones):** Form elongated cylindrical or worm-like micelles.
- **$\frac{1}{2} < P < 1$ (nearly cylindrical double-tailed phospholipids such as phosphatidylcholine):** Favor flexible planar sheets that close into hollow spherical bilayers—**liposomes**—eliminating exposed hydrophobic rims.
- **$P > 1$ (inverted cones, small headgroup, bulky polyunsaturated or branched tails):** Promote negative curvature and inverted hexagonal ($H_{\text{II}}$) non-lamellar phases. Ionizable lipid nanoparticles (LNPs) exploit this geometry when protonated lipids ion-pair with anionic endosomal membrane phospholipids (Module 9).

Architecture governs dilution stability in large fluid compartments. Surfactant and uncrosslinked polymeric micelles remain in dynamic reversible equilibrium with dissolved free unimers above the **critical micelle concentration ($\text{CMC}$)**. When a micellar stock of concentration $C_0$ is diluted by a volume factor $D_{\text{dil}}$ into a circulation compartment such that $C_{\text{total}} = C_0 / D_{\text{dil}} < \text{CMC}$, micelles thermodynamically disassemble into unimers and release hydrophobic cargo prematurely. By contrast, double-tailed phospholipid liposomes and multi-component LNPs exhibit ultra-low monomer aqueous solubilities (sub-nanomolar effective $\text{CMC}$), conferring kinetic stability against simple dilution unless disrupted by shear, serum lipases, or amphiphile exchange.

## First-Principles Derivation

### Bilayer geometric lipid count, lumen volume, and inner-to-outer leaflet asymmetry

Consider a spherical unilamellar liposome of outer radius $R$, hydrophobic-plus-headgroup bilayer thickness $t_b$, and average interfacial area per lipid molecule $a_0$. The vesicle shell comprises two concentric spherical monolayers: an outer leaflet of area $A_{\text{out}} = 4\pi R^2$ and an inner leaflet bounding the aqueous lumen at radius $R_{\text{in}} = R - t_b$ with area $A_{\text{in}} = 4\pi (R - t_b)^2$. Assuming equal headgroup packing area $a_0$ on both leaflets (a standard first-order geometric estimate; extreme curvature slightly perturbs $a_0$), the total lipid count per vesicle is:

$$N_{\text{lip}} = \frac{A_{\text{out}} + A_{\text{in}}}{a_0} = \frac{4\pi\left[R^2 + (R - t_b)^2\right]}{a_0}.$$

The fraction of total lipids residing on the outer leaflet is $f_{\text{out}} = \frac{R^2}{R^2 + (R - t_b)^2}$, which exceeds $50\%$ for small vesicles ($58.1\%$ at $R = 30\text{ nm}$ with $t_b = 4.5\text{ nm}$), quantifying the curvature packing strain of small unilamellar vesicles. Meanwhile, the internal aqueous lumen volume scales with the **inner** radius cubed:

$$V_{\text{in}} = \frac{4}{3}\pi (R - t_b)^3.$$

Dividing lumen volume by total lipid count yields the passive trapped aqueous volume per lipid molecule:

$$\frac{V_{\text{in}}}{N_{\text{lip}}} = \frac{a_0}{3}\,\frac{(R - t_b)^3}{R^2 + (R - t_b)^2} \approx \frac{a_0 R}{6} \quad (R \gg t_b).$$

Because $V_{\text{in}} / N_{\text{lip}}$ grows linearly with $R$, passive aqueous encapsulation efficiency per mole of lipid drops steeply for ultra-small liposomes ($R < 35\text{ nm}$). Consequently, high drug-to-lipid loading inside sub-$100\text{ nm}$ liposomes typically relies on active remote-loading equilibria (such as transmembrane pH gradients that precipitate amphipathic weak bases inside the lumen) rather than simple passive trapping.

### Ionizable-lipid $\text{N/P}$ molar charge stoichiometry and coupling to $\text{DL}$

For nucleic-acid lipid nanoparticles, electrostatic complexation during assembly is parameterized by the dimensionless **$\text{N/P}$ ratio**: moles of ionizable amine nitrogen atoms ($n_N$) divided by moles of nucleic-acid backbone phosphate groups ($n_P$). Letting $m_{\text{NA}}$ be feed nucleic-acid mass, $M_{\text{nt}} \approx 330\text{ g/mol}$ be the average molar mass per nucleotide (one phosphate per nucleotide), and $\nu_N$ be the number of ionizable amine nitrogens per ionizable lipid molecule ($\nu_N = 1$ for a mono-amine lipid):

$$n_P = \frac{m_{\text{NA}}}{M_{\text{nt}}}, \qquad n_{\text{ion}} = \frac{(\text{N/P})\,n_P}{\nu_N} = \frac{(\text{N/P})\,m_{\text{NA}}}{\nu_N M_{\text{nt}}}.$$

In a multi-component LNP where the ionizable lipid comprises molar fraction $x_{\text{ion}}$ of total lipids (with the remaining $1 - x_{\text{ion}}$ being helper phospholipid, cholesterol, and PEG-lipid of weighted mean molar mass $\bar{M}_{\text{other}}$), total lipid mass is fixed directly by $\text{N/P}$:

$$m_{\text{lipid,total}} = n_{\text{ion}} \left(M_{\text{ion}} + \frac{1 - x_{\text{ion}}}{x_{\text{ion}}}\bar{M}_{\text{other}}\right) = \frac{(\text{N/P})\,m_{\text{NA}}}{\nu_N M_{\text{nt}}}\left(M_{\text{ion}} + \frac{1 - x_{\text{ion}}}{x_{\text{ion}}}\bar{M}_{\text{other}}\right).$$

Combining this stoichiometric identity with encapsulation efficiency $\text{EE} = m_{\text{encap}} / m_{\text{NA}}$ yields an exact algebraic closure linking $\text{N/P}$, $\text{EE}$, and drug-to-lipid mass ratio $\text{D/L}$:

$$\frac{\text{D}}{\text{L}} = \frac{m_{\text{encap}}}{m_{\text{lipid,total}}} = \frac{\text{EE}\,\nu_N M_{\text{nt}}}{(\text{N/P})\left(M_{\text{ion}} + \frac{1 - x_{\text{ion}}}{x_{\text{ion}}}\bar{M}_{\text{other}}\right)}.$$

Notice that $m_{\text{NA}}$ cancels completely: increasing $\text{N/P}$ from $3$ to $6$ doubles the lipid mass per unit nucleic acid, cutting the theoretical upper bound on $\text{D/L}$ in half even at $\text{EE} = 100\%$.

### Encapsulation efficiency, drug loading, and mass-balance closure

Three distinct ratios govern carrier payload accounting and must never be conflated:

$$\text{EE}\ (\%) = \frac{m_{\text{encap}}}{m_{\text{feed}}} \times 100\%, \qquad \text{DL}\ (\%) = \frac{m_{\text{encap}}}{m_{\text{encap}} + m_{\text{carrier}}} \times 100\%, \qquad \frac{\text{D}}{\text{L}} = \frac{m_{\text{encap}}}{m_{\text{carrier}}}.$$

Notice the exact algebraic conversion $\text{DL} = \frac{\text{D/L}}{1 + \text{D/L}}$ (as fractions), which proves $\text{DL}$ is always strictly smaller than $\text{D/L}$. Critically, $\text{EE}$ measures process capture of feed drug, whereas $\text{DL}$ and $\text{D/L}$ measure excipient burden per unit delivered payload. Flooding a batch with excess lipid raises $\text{EE}$ toward $100\%$ while simultaneously depressing $\text{DL}$ and $\text{D/L}$.

Purification (dialysis, ultrafiltration, or size-exclusion chromatography) separates encapsulated drug $m_{\text{encap}}$ from unencapsulated filtrate $m_{\text{free}}$. Conservation of mass defines **mass-balance recovery ($\text{MBR}$)** and unaccounted loss $m_{\text{loss}}$:

$$\text{MBR}\ (\%) = \frac{m_{\text{encap}} + m_{\text{free}}}{m_{\text{feed}}} \times 100\%, \qquad m_{\text{loss}} = m_{\text{feed}} - (m_{\text{encap}} + m_{\text{free}}).$$

Reporting $\text{EE}$ without verifying $\text{MBR} \approx 100\%$ hides membrane adsorption, precipitation, or chemical degradation during purification.

## Worked numerical checks

**1. Unilamellar liposome accounting:** For outer radius $R = 50\text{ nm}$, bilayer thickness $t_b = 4.5\text{ nm}$ ($R_{\text{in}} = 45.5\text{ nm}$), and $a_0 = 0.65\text{ nm}^2$:

$$N_{\text{lip}} = \frac{4\pi\left(50^2 + 45.5^2\right)}{0.65} = \frac{4\pi (4570.25)}{0.65} \approx 88{,}356\text{ lipids}, \qquad V_{\text{in}} = \frac{4}{3}\pi (45.5 \times 10^{-9}\text{ m})^3 = 3.946 \times 10^{-19}\text{ L}.$$

**2. LNP $\text{N/P}$ and $\text{DL}$ closure:** Suppose $1.0\text{ mg}$ of synthetic nucleic acid ($n_P = 1.0 \times 10^{-3} / 330 = 3.030 \times 10^{-6}\text{ mol}$) is complexed at $\text{N/P} = 6.0$ with a mono-amine ionizable lipid: required ionizable lipid is $6.0 \times 3.030 \times 10^{-6} = 1.818 \times 10^{-5}\text{ mol}$. In a separate batch with $m_{\text{feed}} = 10.0\text{ mg}$, $m_{\text{encap}} = 6.5\text{ mg}$, $m_{\text{free}} = 2.0\text{ mg}$, and $m_{\text{carrier}} = 32.5\text{ mg}$: $\text{EE} = 65.0\%$, $\text{D/L} = 0.200$, $\text{DL} = 6.5 / 39.0 = 16.67\%$, and $\text{MBR} = 85.0\%$ ($1.5\text{ mg}$ unaccounted).

## Quantitative Scaling & Design Trade-Off Table

Geometric scaling for spherical unilamellar liposomes ($t_b = 4.5\text{ nm}$, $a_0 = 0.65\text{ nm}^2$) illustrates why vesicular size strongly constrains passive aqueous capacity per lipid.

| Outer Radius $R$ (nm) | Inner Radius $R_{\text{in}}$ (nm) | Total Lipids $N_{\text{lip}}$ | Outer Leaflet Share $f_{\text{out}}$ (%) | Internal Volume $V_{\text{in}}$ ($\text{L}$) | Lumen per Lipid $V_{\text{in}}/N_{\text{lip}}$ ($\text{nm}^3/\text{lipid}$) | Architectural Trade-Off |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 30 | 25.5 | 29,971 | 58.06 | $6.95 \times 10^{-20}$ | 2.32 | High curvature strain and tiny passive lumen; superior ECM penetration |
| 50 | 45.5 | 88,356 | 54.70 | $3.95 \times 10^{-19}$ | 4.47 | Balanced bilayer stability and passive lumen; common synthetic baseline |
| 100 | 95.5 | 369,649 | 52.30 | $3.65 \times 10^{-18}$ | 9.87 | $>2\times$ trapped volume per lipid vs. $50\text{ nm}$, but elevated MPS clearance |
| 200 | 195.5 | 1,512,223 | 51.14 | $3.13 \times 10^{-17}$ | 20.70 | Near-planar bilayer with high lumen capacity; severe Renkin–Pappenheimer hindrance |

## Common mistakes

- Confusing Encapsulation Efficiency ($\text{EE} = m_{\text{encap}}/m_{\text{feed}}$) with Drug Loading ($\text{DL} = m_{\text{encap}}/(m_{\text{encap}} + m_{\text{carrier}})$) or $\text{D/L}$ ratio ($m_{\text{encap}}/m_{\text{carrier}}$).
- Using outer radius $R$ instead of inner lumen radius $R - t_b$ when computing liposomal trapped aqueous volume $V_{\text{in}}$.
- Treating micellar carriers as kinetically frozen without checking whether post-dilution concentration falls below the $\text{CMC}$.
- Reporting $\text{EE}$ without recovering unencapsulated filtrate $m_{\text{free}}$ to check whether $\text{MBR}$ closes near $100\%$.

## Comparator link

Compare carrier architectures and biomedical polymer/lipid systems with [MIT OCW 3.051J](https://ocw.mit.edu/courses/3-051j-materials-for-biomedical-applications-spring-2006/pages/syllabus/).
