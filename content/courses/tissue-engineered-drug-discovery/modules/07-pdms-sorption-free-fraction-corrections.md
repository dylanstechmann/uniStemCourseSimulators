# PDMS Hydrophobic Sorption, Free-Fraction Shifts, and Alternative Chip Polymers

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Bulk Polymer Partitioning vs. Surface Adsorption

Polydimethylsiloxane (PDMS) dominates rapid soft-lithography prototyping of microfluidic tissue chips due to optical clarity and high gas permeability ($D_{\text{O}_2,\text{PDMS}} \approx 3.4 \times 10^{-9}\text{ m}^2/\text{s}$). However, unlike impermeable polystyrene or glass, PDMS behaves as a hydrophobic elastomeric bulk solvent that absorbs lipophilic small molecules throughout its elastomer volume rather than saturating at a surface monolayer.

Let $V_{\text{med}}$ denote the liquid medium volume inside a chip and $V_{\text{PDMS}}$ denote the accessible polymer sink volume. At partitioning equilibrium with dimensionless PDMS-to-medium partition coefficient $K_{\text{PDMS}} = C_{\text{PDMS}} / C_{\text{free}}$ (which correlates positively with $\log P$ and negatively with polar surface area), total added compound $M_{\text{tot}} = C_{\text{nom}} V_{\text{med}}$ distributes across free dissolved compound, protein-bound media fraction (with unbound media fraction $f_{u,\text{med}}$), and PDMS-sorbed compound:

$$M_{\text{tot}} = C_{\text{free}}\,\frac{V_{\text{med}}}{f_{u,\text{med}}} + K_{\text{PDMS}}\,C_{\text{free}}\,V_{\text{PDMS}}.$$

Solving for the **true unbound aqueous concentration** $C_{\text{free}}$ relative to nominal concentration $C_{\text{nom}}$ gives the fundamental sorption correction factor:

$$f_{\text{free,app}} = \frac{C_{\text{free}}}{C_{\text{nom}}} = \frac{1}{\frac{1}{f_{u,\text{med}}} + K_{\text{PDMS}}\,r_V}, \qquad r_V = \frac{V_{\text{PDMS}}}{V_{\text{med}}}.$$

In protein-free buffer ($f_{u,\text{med}} = 1$), this simplifies to $f_{\text{free,app}} = (1 + K_{\text{PDMS}}\,r_V)^{-1}$. Because thick PDMS slabs around microchannels often have $r_V \sim 10\text{–}100$, even moderate hydrophobicity ($K_{\text{PDMS}} = 5$) can sequester over $98\%$ of nominal drug, making an active compound appear falsely inactive!

## 2. Diffusive Penetration Depth and Transient Sorption Kinetics

Full-slab equilibrium is not instantaneous when PDMS thickness $H_{\text{slab}}$ is millimeters thick. Inside the elastomer, solute advances with characteristic sorption diffusivity $D_{\text{PDMS}}$ over assay duration $t$ to a diffusive penetration depth:

$$\delta_{\text{sorp}}(t) \approx \sqrt{2\,D_{\text{PDMS}}\,t}.$$

The **effective accessible PDMS volume** over short incubations is therefore $V_{\text{PDMS,eff}}(t) = A_{\text{wetted}}\,\min\left(\delta_{\text{sorp}}(t),\,H_{\text{slab}}\right)$. Because $\delta_{\text{sorp}}$ grows with $\sqrt{t}$, continuously perfusing fresh drug-containing medium at volumetric flow $Q$ eventually saturates the surface layer and pushes outlet recovery toward $100\%$ once convective supply $Q C_{\text{in}}$ exceeds diffusive uptake into PDMS.

## 3. Alternative Thermoplastic and Coated Chip Materials

Thermoplastics such as cyclic olefin copolymer (COC), cyclic olefin polymer (COP), polycarbonate, and glass eliminate bulk elastomer diffusion ($r_{V,\text{eff}} \to 0$ except for minor elastomer gaskets or tubing), raising $f_{\text{free,app}}$ toward $f_{u,\text{med}}$ at the cost of requiring dedicated oxygen-permeable membranes or faster perfusion to maintain normoxia.

## 4. Worked Example: Synthetic PDMS Sorption Free-Fraction and Penetration Audit

Consider a protein-free buffer ($f_{u,\text{med}} = 1.0$) dosed at $C_{\text{nom}} = 10.0\ \mu\text{M}$ into a PDMS microchannel with wetted wall area $A_{\text{wetted}} = 0.400\text{ cm}^2$, media volume $V_{\text{med}} = 2.00 \times 10^{-3}\text{ cm}^3$ ($2.00\ \mu\text{L}$), compound partition coefficient $K_{\text{PDMS}} = 4.50$, and $D_{\text{PDMS}} = 2.00 \times 10^{-7}\text{ cm}^2/\text{s}$ over $t = 3600\text{ s}$:

1. **Penetration depth:** $\delta_{\text{sorp}} = \sqrt{2 \times 2.00 \times 10^{-7} \times 3600} = \sqrt{1.44 \times 10^{-3}} = 0.03795\text{ cm}$ ($379.5\ \mu\text{m}$, smaller than a $2\text{ mm}$ slab).
2. **Effective PDMS-to-media ratio:** $V_{\text{PDMS,eff}} = 0.400 \times 0.03795 = 0.01518\text{ cm}^3$, giving $r_{V,\text{eff}} = 0.01518 / 2.00 \times 10^{-3} = 7.589$.
3. **True unbound concentration:** $f_{\text{free,app}} = \frac{1}{1 + 4.50 \times 7.589} = 0.02845$, so $C_{\text{free}} = 0.2845\ \mu\text{M}$ ($97.2\%$ lost to PDMS). Switching to a COC device with an elastomer gasket ($r_{V,\text{eff}} = 0.100$) raises $f_{\text{free,app}}$ to $1 / (1 + 4.50 \times 0.100) = 0.6897$ ($C_{\text{free}} = 6.90\ \mu\text{M}$).

## 5. Model Assumptions and Scope Boundaries

The equilibrium partitioning equation assumes linear Henry-regime solubility in PDMS without elastomer swelling, negligible evaporative solvent loss, and well-mixed bulk medium. Sorption corrections are synthetic bioassay calibration principles and do not justify clinical pharmacokinetic adjustments or regulatory bioequivalence claims.
