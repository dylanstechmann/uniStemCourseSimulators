# Mechanistic Antimicrobial Targets, In Vitro Susceptibility, and Resistance Kinetics

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Molecular Mechanisms of Antimicrobial Action and Resistance

Antimicrobial agents disrupt essential prokaryotic pathways absent or structurally diverged in eukaryotic hosts:
- **Cell-wall synthesis:** $\beta$-lactams acylate active-site serines of penicillin-binding proteins (PBPs), blocking peptidoglycan transpeptidation; glycopeptides sequester D-Ala-D-Ala pentapeptide termini.
- **Protein synthesis:** Aminoglycosides bind 16S rRNA on the 30S subunit to induce translational misreading; tetracyclines block aminoacyl-tRNA entry at the 30S A-site; macrolides occlude the 50S nascent-peptide exit tunnel.
- **Nucleic acid and folate pathways:** Fluoroquinolones stabilize DNA gyrase / topoisomerase IV cleavage complexes; rifamycins block bacterial RNA polymerase $\beta$-subunit initiation; sulfonamides and trimethoprim inhibit sequential steps in tetrahydrofolate synthesis.

Resistance arises mechanistically via enzymatic drug inactivation (e.g., $\beta$-lactamases hydrolyzing the $\beta$-lactam amide bond), target-site alteration (PBP2a acquisition, rRNA methylation, *gyrA* point mutations), reduced outer-membrane porin permeability, or proton-motive-force-driven multidrug efflux pumps.

## 2. In Vitro Broth Microdilution, FICI Synergy, and Enzymatic Hydrolysis

In standardized *in vitro* research assays (strictly distinct from human clinical therapy), the minimum inhibitory concentration ($\text{MIC}$) is the lowest concentration preventing visible turbidity over a fixed incubation window, whereas the minimum bactericidal concentration ($\text{MBC}$) marks a $\ge 3\text{-log}_{10}$ ($\ge 99.9\%$) reduction in viable $\text{CFU/mL}$. Bacteriostatic agents inhibit growth without rapid killing ($\text{MBC}/\text{MIC} \gg 4$), whereas bactericidal agents collapse viability near the $\text{MIC}$.

When testing two agents $A$ and $B$ jointly in an *in vitro* checkerboard matrix, the fractional inhibitory concentration index ($\text{FICI}$) quantifies pharmacodynamic interaction:

$$\text{FICI} = \frac{C_{A,\text{comb}}}{\text{MIC}_A} + \frac{C_{B,\text{comb}}}{\text{MIC}_B}.$$

Standard interpretive bands classify $\text{FICI} \le 0.50$ as **synergy**, $0.50 < \text{FICI} \le 4.0$ as **indifference / additivity**, and $\text{FICI} > 4.0$ as **antagonism**.

For enzymatic drug degradation by a purified $\beta$-lactamase at substrate concentration $[S]$ ($\mu\text{M}$), steady-state hydrolysis velocity $v$ obeys Michaelis-Menten saturation kinetics:

$$v = \frac{V_{\max}\,[S]}{K_m + [S]}, \qquad V_{\max} = k_{\text{cat}}\,[E]_0,$$

where catalytic efficiency $k_{\text{cat}}/K_m$ measures periplasmic clearance capacity at sub-saturating concentrations ($[S] \ll K_m$).

## 3. Concentration-Dependent vs. Time-Dependent Killing Curves

*In vitro* net bacterial growth rate $\psi(C)$ under antimicrobial concentration $C$ can be modeled with a four-parameter Hill $E_{\max}$ curve transitioning from $\psi_{\max}$ (uninhibited growth) through zero at the stationary threshold $\text{zMIC}$ to maximal bactericidal kill rate $\psi_{\min} < 0$. Steep Hill slopes ($\kappa > 2$) reflect rapid concentration-dependent switching once $C$ crosses $\text{zMIC}$, whereas shallow slopes yield time-above-MIC behavior.

## 4. Worked Example: Checkerboard FICI and $\beta$-Lactamase Hydrolysis

Consider an *in vitro* synthetic susceptibility assay where Agent A has $\text{MIC}_A = 12.0\ \mu\text{g/mL}$ and Agent B has $\text{MIC}_B = 24.0\ \mu\text{g/mL}$:

1. **Checkerboard combination:** Growth is inhibited at $C_A = 1.50\ \mu\text{g/mL}$ paired with $C_B = 3.00\ \mu\text{g/mL}$:
   $$\text{FICI} = \frac{1.50}{12.0} + \frac{3.00}{24.0} = 0.125 + 0.125 = 0.250 \le 0.50 \quad (\text{in vitro synergy}).$$
2. **Enzymatic resistance rate:** A purified enzyme variant with $V_{\max} = 80.0\ \mu\text{M/s}$ and $K_m = 20.0\ \mu\text{M}$ challenged with $[S] = 60.0\ \mu\text{M}$ hydrolyzes substrate at:
   $$v = \frac{80.0 \times 60.0}{20.0 + 60.0} = 60.0\ \mu\text{M/s}.$$

## 5. Model Assumptions and Scope Boundaries

Checkerboard FICI values depend on twofold serial dilution discretization, inoculum density (the inoculum effect), and single-time-point endpoints; Michaelis-Menten rates neglect product inhibition and periplasmic diffusion barriers. All parameters are strictly *in vitro* synthetic teaching models. Human/patient antibiotic dosing, pharmacokinetic/pharmacodynamic clinical breakpoints, FDA/EMA regulatory approvals, clinical trial design, and drug commercialization are explicitly excluded.
