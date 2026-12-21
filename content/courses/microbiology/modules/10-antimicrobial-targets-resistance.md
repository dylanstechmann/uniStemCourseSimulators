# Mechanistic Antimicrobial Targets, In Vitro Susceptibility, and Resistance Kinetics

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Molecular Mechanisms of Antimicrobial Action and Resistance

Antimicrobial compounds inhibit or kill prokaryotic cells by exploiting structural and biochemical differences between bacterial macromolecular targets and eukaryotic host counterparts (**selective toxicity**). Major mechanistic target classes include:

- **Cell-wall biosynthesis:** $\beta$-lactams (penicillins, cephalosporins, carbapenems) mimic the D-Ala-D-Ala dipeptide stem and covalently acylate active-site serine residues of penicillin-binding proteins (PBPs), blocking peptidoglycan transpeptidation so continued autolysin remodeling under internal turgor triggers osmotic lysis. Glycopeptides sterically sequester D-Ala-D-Ala termini directly, preventing both transglycosylation and transpeptidation.
- **Protein synthesis (70S ribosome):** Aminoglycosides bind the 16S rRNA decoding site on the 30S subunit to induce translational misreading and misfolded membrane proteins; tetracyclines sterically block aminoacyl-tRNA docking at the 30S A-site; macrolides and lincosamides occlude the 50S nascent-peptide exit tunnel.
- **Nucleic-acid synthesis and folate metabolism:** Fluoroquinolones stabilize covalent DNA gyrase and topoisomerase IV cleavage complexes, converting transient enzymatic nicks into lethal double-strand breaks; rifamycins bind the $\beta$-subunit of bacterial RNA polymerase to halt transcription initiation; sulfonamides and trimethoprim sequentially inhibit dihydropteroate synthase and dihydrofolate reductase in *de novo* tetrahydrofolate synthesis.

Biochemical resistance falls into four distinct physical mechanisms: (i) **enzymatic inactivation** (such as serine or metallo-$\beta$-lactamases hydrolyzing the $\beta$-lactam ring, or aminoglycoside-modifying transferases), (ii) **target-site modification or bypass** (low-affinity PBP2a, 23S rRNA methylation, *gyrA* quinolone-resistance point substitutions), (iii) **reduced envelope influx** (loss or narrowing of Gram-negative outer-membrane porins such as OmpF/OmpC), and (iv) **active proton-motive-force-driven efflux** (RND-family tripartite pumps spanning inner membrane, periplasm, and outer membrane).

## 2. In Vitro Broth Microdilution, MIC/MBC, and Checkerboard FICI

In standardized *in vitro* laboratory models (strictly mathematical and non-clinical), the **minimum inhibitory concentration ($\text{MIC}$)** is the lowest nominal concentration preventing visible turbidity over a fixed endpoint incubation, whereas the **minimum bactericidal concentration ($\text{MBC}$)** is the lowest concentration causing a $\ge 3\text{-log}_{10}$ ($\ge 99.9\%$) drop in viable $\text{CFU/mL}$ relative to initial inoculum. Bactericidal compounds collapse viable counts near the growth-arrest threshold ($\text{MBC}/\text{MIC} \le 4$), whereas bacteriostatic compounds halt net division without rapid killing ($\text{MBC}/\text{MIC} \gg 4$).

When evaluating two compounds $A$ and $B$ jointly in an *in vitro* two-dimensional checkerboard grid, the **fractional inhibitory concentration index ($\text{FICI}$)** compares the combined inhibitory coordinates $(C_{A,\text{comb}}, C_{B,\text{comb}})$ against each agent's standalone $\text{MIC}$:

$$\text{FICI} = \frac{C_{A,\text{comb}}}{\text{MIC}_A} + \frac{C_{B,\text{comb}}}{\text{MIC}_B}.$$

Geometrically, the line $\text{FICI} = 1$ is the straight **Loewe additivity isobole** connecting $(0, \text{MIC}_B)$ and $(\text{MIC}_A, 0)$ (exact behavior if $A$ and $B$ were dilutions of the same compound). Because standard broth microdilution uses discrete twofold concentration steps (introducing $\pm 1$ well quantization uncertainty), conservative *in vitro* consensus bands classify $\text{FICI} \le 0.50$ as **synergy** (strongly bowed-inward isobole), $0.50 < \text{FICI} \le 4.0$ as **indifference / additivity**, and $\text{FICI} > 4.0$ as **antagonism** (bowed-outward isobole).

## 3. First-Principles Derivation: Pharmacodynamic Hill $E_{\max}$ Curves and Periplasmic Diffusion–Hydrolysis Coupling

### 3.1 Four-Parameter Hill $E_{\max}$ Net-Growth Model (Strictly Mathematical *In Vitro* Model)

Single-number endpoint $\text{MIC}$ values compress an entire concentration–response curve into one threshold and cannot distinguish slow static arrest from steep rapid killing. Regoes and co-workers formulated a purely mathematical *in vitro* pharmacodynamic model relating net bacterial exponential growth rate $\psi(C)$ ($\text{h}^{-1}$, where $\frac{dN}{dt} = \psi(C)\,N$) to constant external concentration $C$:

$$\psi(C) = \psi_{\max} - E(C), \qquad E(C) = \frac{(\psi_{\max} - \psi_{\min})\,(C / \text{EC}_{50})^\kappa}{1 + (C / \text{EC}_{50})^\kappa}.$$

Here $\psi_{\max} > 0$ is the uninhibited exponential growth rate at $C = 0$, $\psi_{\min} < 0$ is the asymptotic maximal kill rate as $C \to \infty$, $\kappa > 0$ is the Hill cooperativity exponent, and $\text{EC}_{50}$ is the concentration producing half-maximal drug effect. Let $\text{zMIC}$ denote the exact pharmacodynamic zero-net-growth concentration where $\psi(\text{zMIC}) = 0$. Setting $\psi(\text{zMIC}) = 0$ solves directly for $\text{EC}_{50}$ in terms of $\text{zMIC}$:

$$\psi_{\max} = \frac{(\psi_{\max} - \psi_{\min})\,(\text{zMIC} / \text{EC}_{50})^\kappa}{1 + (\text{zMIC} / \text{EC}_{50})^\kappa} \quad \Longrightarrow \quad \left(\frac{\text{zMIC}}{\text{EC}_{50}}\right)^\kappa = \frac{\psi_{\max}}{-\psi_{\min}} \quad \Longrightarrow \quad \text{EC}_{50} = \text{zMIC}\left(\frac{-\psi_{\min}}{\psi_{\max}}\right)^{1/\kappa}.$$

Substituting $\left(\frac{C}{\text{EC}_{50}}\right)^\kappa = \left(\frac{C}{\text{zMIC}}\right)^\kappa \left(\frac{\psi_{\max}}{-\psi_{\min}}\right)$ back into $\psi(C)$ eliminates $\text{EC}_{50}$ and yields the canonical **Regoes–Hill net-growth equation**:

$$\psi(C) = \psi_{\max} - \frac{(\psi_{\max} - \psi_{\min})\,(C / \text{zMIC})^\kappa}{(C / \text{zMIC})^\kappa - \psi_{\min} / \psi_{\max}}.$$

Verify all three asymptotic boundaries directly (remembering $\psi_{\min} < 0$, so $-\psi_{\min}/\psi_{\max} > 0$):
1. At $C = 0$: the fraction vanishes, recovering $\psi(0) = \psi_{\max}$.
2. At $C = \text{zMIC}$: $(C/\text{zMIC})^\kappa = 1$, giving $\psi(\text{zMIC}) = \psi_{\max} - \frac{\psi_{\max} - \psi_{\min}}{1 - \psi_{\min}/\psi_{\max}} = \psi_{\max} - \psi_{\max} = 0$.
3. As $C \to \infty$: the fraction approaches $\psi_{\max} - \psi_{\min}$, giving $\psi(\infty) = \psi_{\min} < 0$.

Inspecting the slope across $\text{zMIC}$ reveals why Hill exponent $\kappa$ separates dynamic killing classes mathematically: when $\kappa$ is small ($\kappa \approx 0.8\text{–}1.2$), $\psi(C)$ approaches $\psi_{\min}$ gradually over a wide concentration range above $\text{zMIC}$ (making duration spent above $\text{zMIC}$ dominant in time-kill models); when $\kappa$ is large ($\kappa \ge 2.5$), $\psi(C)$ plunges steeply toward $\psi_{\min}$ immediately above $\text{zMIC}$ (concentration-sensitive switching).

### 3.2 Periplasmic Diffusion–Hydrolysis Coupling and the Inoculum Effect

Why does combining moderate outer-membrane porin loss with a periplasmic $\beta$-lactamase raise *in vitro* $\text{MIC}$ far more than either mechanism alone? Model a Gram-negative periplasm at steady state where passive porin influx $J_{\text{in}} = P_{\text{om}}\,A\,(C_{\text{ext}} - C_{\text{peri}})$ balances enzymatic Michaelis–Menten hydrolysis $v = \frac{V_{\max}\,C_{\text{peri}}}{K_m + C_{\text{peri}}}$ (with $V_{\max} = k_{\text{cat}}[E]_0$):

$$P_{\text{om}}\,A\,(C_{\text{ext}} - C_{\text{peri}}) = \frac{V_{\max}\,C_{\text{peri}}}{K_m + C_{\text{peri}}}.$$

Let $C^*_{\text{peri}}$ be the target PBP saturation concentration required to halt cell-wall cross-linking (set strictly by PBP affinity). Solving directly for the required external concentration $C_{\text{ext}}$ gives the **Zimmermann–Rosselet resistance equation**:

$$C_{\text{ext}} = C^*_{\text{peri}} + \frac{V_{\max}\,C^*_{\text{peri}}}{P_{\text{om}}\,A\,(K_m + C^*_{\text{peri}})}.$$

In the linear sub-saturating enzyme regime ($C^*_{\text{peri}} \ll K_m$), $C_{\text{ext}} \approx C^*_{\text{peri}}\!\left(1 + \frac{k_{\text{cat}}[E]_0}{P_{\text{om}}\,A\,K_m}\right)$. Notice the multiplicative synergy between enzymatic catalytic efficiency ($k_{\text{cat}}/K_m$) and barrier restriction ($1 / P_{\text{om}}$): cutting porin permeability $10$-fold while expressing a moderate $\beta$-lactamase amplifies external resistance proportionally to $1/P_{\text{om}}$!

At the population scale, when $X$ enzyme-producing cells per unit volume hydrolyze bulk medium substrate at rate $\frac{dC}{dt} = -X\,v(C)$, raising initial inoculum density $X_0$ by $100$-fold accelerates bulk drug depletion $100$-fold: surviving cells degrade $C(t)$ below $\text{zMIC}$ before lethal extinction completes, elevating the apparent endpoint $\text{MIC}$—the **inoculum effect**.

## 4. Quantitative Scaling and Regime Comparison

The table contrasts synthetic *in vitro* pharmacodynamic and enzymatic regimes strictly as mathematical models:

| *In Vitro* Assay or Kinetic Regime | Governing Parameter / Criterion | Quantitative Behavior | Mechanistic Interpretation |
| --- | --- | --- | --- |
| Bacteriostatic profile | $\psi_{\min} \approx 0$ ($\text{MBC}/\text{MIC} \gg 4$) | Growth arrest without rapid lysis | Reversible translation or folate blockade |
| Steep bactericidal Hill model | $\kappa \ge 2.5$, $\psi_{\min} \ll 0$ | Rapid switch from $\psi_{\max}$ to $\psi_{\min}$ near $\text{zMIC}$ | Concentration-sensitive *in vitro* time-kill curve |
| Shallow bactericidal Hill model | $\kappa \approx 1.0$, $\psi_{\min} < 0$ | Broad transition window above $\text{zMIC}$ | Time-above-$\text{zMIC}$ dominated killing |
| Checkerboard synergy | $\text{FICI} \le 0.50$ | Bowed-inward isobole ($\ge 4\times$ drop each) | Orthogonal pathway or influx/enzyme blockade |
| Checkerboard indifference | $0.50 < \text{FICI} \le 4.0$ | Near-linear Loewe isobole within $\pm 1$ dilution | Additive or non-interacting targets |
| Checkerboard antagonism | $\text{FICI} > 4.0$ | Bowed-outward isobole | e.g., static arrest shielding against lysis-dependent agent |
| Periplasmic hydrolysis coupling | $\frac{k_{\text{cat}}[E]_0}{P_{\text{om}} A K_m} \gg 1$ | $C_{\text{ext}} \propto (k_{\text{cat}}/K_m) / P_{\text{om}}$ | Multiplicative barrier + enzyme resistance |

## 5. Worked Example: Checkerboard FICI, $\beta$-Lactamase Velocity, and Hill Net-Growth Check

Consider an *in vitro* synthetic susceptibility dataset where Agent A has $\text{MIC}_A = 12.0\ \mu\text{g/mL}$ and Agent B has $\text{MIC}_B = 24.0\ \mu\text{g/mL}$:

1. **Checkerboard combination:** Growth is inhibited at $C_A = 1.50\ \mu\text{g/mL}$ paired with $C_B = 3.00\ \mu\text{g/mL}$:
   $$\text{FICI} = \frac{1.50}{12.0} + \frac{3.00}{24.0} = 0.125 + 0.125 = 0.250 \le 0.50 \quad (\text{in vitro synergy}).$$
2. **Purified $\beta$-lactamase hydrolysis rate:** An enzyme variant with $V_{\max} = 80.0\ \mu\text{M/s}$ and $K_m = 20.0\ \mu\text{M}$ challenged with $[S] = 60.0\ \mu\text{M}$ hydrolyzes substrate at:
   $$v = \frac{80.0 \times 60.0}{20.0 + 60.0} = 60.0\ \mu\text{M/s}.$$
3. **Hill $E_{\max}$ net-growth check:** For a synthetic strain with $\psi_{\max} = 0.800\text{ h}^{-1}$, $\psi_{\min} = -2.40\text{ h}^{-1}$, $\text{zMIC} = 2.00\ \mu\text{g/mL}$, and $\kappa = 2.00$, evaluating at $C = 2.00\ \mu\text{g/mL}$ confirms $\psi(2.00) = 0.800 - \frac{3.20(1)}{1 + 3.00} = 0.000\text{ h}^{-1}$, while doubling concentration to $C = 4.00\ \mu\text{g/mL}$ gives $(C/\text{zMIC})^2 = 4.00$ and:
   $$\psi(4.00) = 0.800 - \frac{3.20 \times 4.00}{4.00 + 3.00} = 0.800 - 1.8286 = -1.029\text{ h}^{-1}.$$

## 6. Model Breakdown and Experimental Confounders

*In vitro* susceptibility metrics and deterministic kill-rate curves fail systematically under five important confounders:

- **Twofold serial dilution discretization:** Standard microdilution tests discrete powers of $2$ ($\dots, 0.5, 1, 2, 4, 8\ \mu\text{g/mL}$). Because a true continuous $\text{zMIC}$ of $2.1\ \mu\text{g/mL}$ reads identically to $3.9\ \mu\text{g/mL}$ (both record $\text{MIC} = 4$), a $\pm 1$ well shift can double or halve $\text{FICI}$, which is precisely why indifference spans $(0.50, 4.0]$ rather than a sharp line at $1.0$.
- **Biphasic persister survival tails:** Even in genetically clonal cultures with no resistance mutations, a tiny metabolically dormant persister subpopulation ($10^{-5}\text{–}10^{-3}$) survives high concentrations of bactericidal agents, producing biphasic time-kill curves that cannot be described by a single exponential rate $\psi(C)$.
- **Inoculum density and drug degradation:** Both cellular enzyme hydrolysis (inoculum effect) and spontaneous chemical hydrolysis or plasticware adsorption alter free concentration $C(t)$ over $18\text{–}24\text{ h}$ incubation, causing nominal $C_0$ to overestimate actual exposure.
- **Growth-rate dependence of target lethality:** Cell-wall-active $\beta$-lactams kill proportionally to division rate $\mu$, so stationary or nutrient-starved cells display elevated phenotypic tolerance (higher apparent $\text{MBC}$) despite unchanged genetic $\text{MIC}$.
- **Strict gap between *in vitro* curves and *in vivo* biology:** Idealized well-mixed broth models omit plasma protein binding, tissue transport barriers, fluctuating concentration profiles, host immune clearance, and toxicity—none of which can be inferred from *in vitro* $\text{MIC}$, $\text{FICI}$, or $\psi(C)$ curves.

## 7. Scope Boundaries

All $\text{MIC}$, $\text{MBC}$, $\text{FICI}$, $\beta$-lactamase, and Hill $E_{\max}$ parameters above are strictly theoretical, synthetic *in vitro* mathematical models. Human or patient antibiotic dosing calculations, clinical pharmacokinetic/pharmacodynamic breakpoints, therapeutic regimen selection, FDA/EMA regulatory approvals, clinical trial design, drug commercialization, and wet-lab pathogen susceptibility culturing protocols are strictly excluded from this course.
