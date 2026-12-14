# Antigen Processing, MHC Class I vs. II Pathways, and Peptide-MHC Binding Thermodynamics

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Compartmental Segregation of MHC Class I and Class II Processing

T cells do not recognize native three-dimensional proteins in solution; alpha-beta T-cell receptors (TCRs) bind short linear peptides presented inside the polymorphic cleft of major histocompatibility complex (MHC) molecules. Two topologically segregated processing pathways match antigen origin to effector lineage:
- **MHC Class I pathway (cytosolic surveillance):** Intracellular proteins (including viral proteins or defective ribosomal products) are polyubiquitinated and cleaved by the proteasome or immunoproteasome into 8–11 amino acid peptides. The heterodimeric transporter associated with antigen processing (TAP1/TAP2) pumps peptides into the endoplasmic reticulum (ER) lumen via ATP hydrolysis, where the peptide-loading complex (tapasin, ERp57, calreticulin) loads high-affinity peptides onto nascent MHC Class I heavy chain + $\beta_2$-microglobulin dimers.
- **MHC Class II pathway (endosomal surveillance):** Endocytosed extracellular proteins enter acidifying endolysosomes cleaved by cathepsins into longer 13–25 residue peptides. MHC Class II $\alpha\beta$ heterodimers assemble in the ER with the invariant chain (Ii, CD74), whose CLIP segment blocks premature groove loading. After endosomal trafficking cleaves Ii down to CLIP, the non-classical chaperone HLA-DM catalyzes CLIP release and accelerates exchange of weakly bound peptides for kinetically stable high-affinity binders.

Cross-presentation in specialized conventional dendritic cells bridges these two compartments by routing internalized exogenous antigens into the cytosolic proteasomal or vacuolar Class I pathway, enabling CD8+ priming against antigens not directly synthesized inside the antigen-presenting cell.

## 2. Peptide-MHC Binding Free Energy and Anchor-Pocket Thermodynamics

At physiological temperature $T = 310.0\text{ K}$ ($RT = 8.31446 \times 10^{-3} \times 310.0 = 2.5775\text{ kJ/mol}$), the equilibrium dissociation constant $K_d$ (expressed relative to standard state $c^\circ = 1\text{ M}$) defines the standard binding free energy:

$$\Delta G^\circ = RT \ln\!\left(\frac{K_d}{c^\circ}\right) \quad [\text{kJ/mol}].$$

Because $K_d \ll 1\text{ M}$ for stable peptide-MHC complexes (typically $1\text{ nM}$ to $1\ \mu\text{M}$), $\Delta G^\circ$ is strongly negative (around $-35$ to $-55\text{ kJ/mol}$). An allelic polymorphism or anchor-residue substitution that shifts $K_d$ from $K_{d,\text{wt}}$ to $K_{d,\text{mut}}$ changes binding free energy by:

$$\Delta \Delta G^\circ = \Delta G_{\text{mut}}^\circ - \Delta G_{\text{wt}}^\circ = RT \ln\!\left(\frac{K_{d,\text{mut}}}{K_{d,\text{wt}}}\right).$$

For example, a tenfold loss in binding affinity at $310.0\text{ K}$ corresponds to $\Delta \Delta G^\circ = 2.5775 \ln(10) = +5.935\text{ kJ/mol}$. Because MHC molecules are co-dominantly expressed and highly polymorphic specifically at the peptide-binding pockets (P2, P9 in Class I; P1, P4, P6, P9 in Class II), each allele enforces a distinct binding motif while presenting a broad overlapping peptidome across an individual's heterozygous loci.

## 3. Competitive Peptide Loading and Kinetic Stability Half-Life

Inside the ER or endosome, a target peptide $P$ competes with an abundant pool of endogenous self-peptides $C$ for unoccupied MHC grooves. At binding equilibrium, the fractional occupancy of MHC molecules bearing target peptide $P$ is given by the competitive Langmuir expression:

$$\theta_P = \frac{[P]/K_{d,P}}{1 + [P]/K_{d,P} + [C]/K_{d,C}}.$$

Notice that high competitor load ($[C]/K_{d,C} \gg 1$) suppresses $\theta_P$ unless $[P]/K_{d,P}$ is comparable to or larger than $[C]/K_{d,C}$. Once a pMHC complex reaches the plasma membrane (where free soluble peptide concentrations are negligible), effective presentation duration is governed not by equilibrium $K_d$ alone, but by kinetic dissociation half-life:

$$t_{1/2} = \frac{\ln(2)}{k_{\text{off}}}.$$

HLA-DM acts as a kinetic catalyst: it accelerates $k_{\text{off}}$ disproportionately for poorly anchored peptides (lowering their effective $t_{1/2}$ during endosomal residence) while permitting stable peptides with slow $k_{\text{off}}$ to survive editing and reach the surface.

## 4. Worked Example: Synthetic Peptide-MHC Complex `SynthMHC-3`

Consider a synthetic Class I allele `SynthMHC-3` at $T = 310.0\text{ K}$ ($RT = 2.5775\text{ kJ/mol}$) binding a viral-model peptide $P$ at $[P] = 40.0\text{ nM}$ with $K_{d,P} = 10.0\text{ nM}$ and surface $k_{\text{off}} = 4.0 \times 10^{-5}\text{ s}^{-1}$, competing against an endogenous peptide pool at $[C] = 2.0\ \mu\text{M}$ with $K_{d,C} = 500\text{ nM}$.

1. **Standard binding free energy of peptide $P$:** Converting $K_{d,P} = 1.0 \times 10^{-8}\text{ M}$,
   $$\Delta G^\circ = 2.5775 \ln(1.0 \times 10^{-8}) = 2.5775 \times (-18.4207) = -47.48\text{ kJ/mol}.$$
2. **Anchor-mutation penalty:** If a P2 anchor mutant increases $K_d$ from $10.0\text{ nM}$ to $250\text{ nM}$ (a 25-fold increase),
   $$\Delta \Delta G^\circ = 2.5775 \ln(25.0) = +8.297\text{ kJ/mol}.$$
3. **Competitive MHC occupancy:** Compute dimensionless ratios $[P]/K_{d,P} = 40.0 / 10.0 = 4.00$ and $[C]/K_{d,C} = 2000 / 500 = 4.00$. Thus:
   $$\theta_P = \frac{4.00}{1 + 4.00 + 4.00} = \frac{4.00}{9.00} = 0.4444.$$
4. **Surface complex half-life:**
   $$t_{1/2} = \frac{\ln(2)}{4.0 \times 10^{-5}\text{ s}^{-1}} = 17329\text{ s} \approx 4.81\text{ h}.$$

## 5. Model Assumptions and Non-Operational Boundaries

Competitive Langmuir loading neglects non-equilibrium peptide-exchange chaperones (tapasin/HLA-DM catalysis), ER/endosomal peptide supply fluxes, and pMHC recycling/endocytosis. All allelic IDs (`SynthMHC-3`) and affinities are synthetic educational models; this reading provides no HLA tissue-typing clinical advice, peptide vaccine design, or human dosing calculations.
