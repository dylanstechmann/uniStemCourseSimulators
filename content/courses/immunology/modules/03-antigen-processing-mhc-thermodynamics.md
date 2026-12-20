# Antigen Processing, MHC Class I vs. II Pathways, and Peptide-MHC Binding Thermodynamics

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Compartmental Segregation of MHC Class I and Class II Processing

Alpha-beta TCRs recognize short linear peptides bound inside polymorphic major histocompatibility complex (MHC) grooves rather than folded native proteins:
- **MHC Class I (cytosolic surveillance):** Intracellular proteins are proteasomally cleaved into 8–11 amino acid peptides, pumped into the ER by ATP-driven TAP1/TAP2, and loaded onto MHC Class I heavy chain + $\beta_2$-microglobulin dimers by the tapasin/ERp57/calreticulin peptide-loading complex.
- **MHC Class II (endosomal surveillance):** Internalized extracellular proteins are cleaved by endolysosomal cathepsins into 13–25 residue peptides. Nascent MHC Class II $\alpha\beta$ dimers assemble in the ER with invariant chain (Ii/CD74), leaving CLIP in the groove until endosomal chaperone **HLA-DM** catalyzes CLIP release and exchanges weak binders for kinetically stable peptides.

Dendritic-cell cross-presentation routes exogenous antigens into the Class I pathway to prime CD8+ T cells.

## 2. Peptide-MHC Binding Free Energy and Anchor-Pocket Thermodynamics

At physiological temperature $T = 310.0\text{ K}$ ($RT = 2.5775\text{ kJ/mol}$), dissociation constant $K_d$ (relative to $c^\circ = 1\text{ M}$) defines standard binding free energy and allelic/anchor mutational penalties:

$$\Delta G^\circ = RT \ln\!\left(\frac{K_d}{c^\circ}\right), \qquad \Delta\Delta G^\circ = RT \ln\!\left(\frac{K_{d,\text{mut}}}{K_{d,\text{wt}}}\right).$$

A tenfold affinity loss costs $+5.935\text{ kJ/mol}$ at $310.0\text{ K}$. Co-dominant MHC polymorphism concentrates in anchor pockets (P2/P9 in Class I; P1/P4/P6/P9 in Class II), diversifying the presented peptidome across individuals.

## 3. Competitive Peptide Loading and Kinetic Stability Half-Life

Inside the ER or endosome, target peptide $P$ competes against endogenous self-peptides $C$ for vacant MHC clefts, while plasma-membrane persistence is governed by kinetic dissociation half-life:

$$\theta_P = \frac{[P]/K_{d,P}}{1 + [P]/K_{d,P} + [C]/K_{d,C}}, \qquad t_{1/2} = \frac{\ln(2)}{k_{\text{off}}}.$$

HLA-DM acts as a kinetic editor, accelerating $k_{\text{off}}$ disproportionately for poorly anchored peptides while permitting slow-$k_{\text{off}}$ complexes to persist on the cell surface.

## 4. First-Principles Derivation: Competitive Partition Function, Cheng-Prusoff $IC_{50}$-to-$K_d$, and Kinetic Stability Selection

### 4.1 Grand-Canonical Partition Function for Competitive MHC Groove Occupancy

Consider a single MHC cleft $M$ occupying mutually exclusive states: empty ($M$), bound to target peptide $P$ ($MP$), or bound to competing self-peptides $C_j$ ($MC_j$, $j = 1, \dots, m$). Mass-action equilibrium gives $[MP] = [M][P]/K_{d,P}$ and $[MC_j] = [M][C_j]/K_{d,C_j}$ with $K_{d,i} = c^\circ \exp\![\,\Delta G_i^\circ/(RT)]$. Conserved total MHC concentration $M_T = [M] + [MP] + \sum_j [MC_j]$ yields the binding partition function $Z$ and fractional occupancy:

$$Z = 1 + \frac{[P]}{K_{d,P}} + \sum_{j=1}^{m} \frac{[C_j]}{K_{d,C_j}}, \qquad \theta_P = \frac{[P]/K_{d,P}}{Z}.$$

Lumping endogenous competitors into $[C]/K_{d,C} \equiv \sum_j [C_j]/K_{d,C_j}$ recovers the competitive Langmuir isotherm. By equality of chemical potentials at equilibrium, $\mu_{MP}^\circ = \mu_M^\circ + \mu_P^\circ + RT\ln(K_{d,P}/c^\circ)$, separating enthalpy and entropy via $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$ gives the van 't Hoff sensitivity $\frac{d\ln K_d}{d(1/T)} = \frac{\Delta H^\circ}{R}$. Because conserved peptide-backbone hydrogen bonds (anchoring N- and C-termini in closed Class I grooves, or lining open-ended Class II $\alpha$-helices) contribute nearly independently of anchor-pocket side-chain burial, single anchor substitutions perturb $\Delta G^\circ$ approximately additively ($\Delta\Delta G^\circ \approx \sum_{\text{pockets}} \Delta\Delta G_{\text{pocket}}^\circ$), allowing position-specific scoring matrices to approximate $\ln K_d$ across allelic motifs.

### 4.2 Exact Derivation of the Cheng-Prusoff $IC_{50}$-to-$K_d$ Relation

In competitive MHC binding assays, unlabeled test peptide $P$ is titrated against a fixed concentration $[R]$ of labeled reporter peptide $R$ (known dissociation constant $K_{d,R}$). From the partition function above, reporter occupancy with and without competitor $P$ is:

$$\theta_R([P]) = \frac{[R]/K_{d,R}}{1 + [R]/K_{d,R} + [P]/K_{d,P}}, \qquad \theta_R(0) = \frac{[R]/K_{d,R}}{1 + [R]/K_{d,R}}.$$

By definition, $[P] = IC_{50}$ reduces reporter occupancy to exactly half its uninhibited baseline: $\theta_R(IC_{50}) = \frac{1}{2}\,\theta_R(0)$. Canceling $[R]/K_{d,R}$ and inverting both sides gives:

$$1 + \frac{[R]}{K_{d,R}} + \frac{IC_{50}}{K_{d,P}} = 2\left(1 + \frac{[R]}{K_{d,R}}\right) \implies K_{d,P} = \frac{IC_{50}}{1 + [R]/K_{d,R}}.$$

This **Cheng-Prusoff identity** proves that $IC_{50} \approx K_{d,P}$ holds strictly in the tracer limit $[R] \ll K_{d,R}$; whenever $[R] \ge K_{d,R}$, raw $IC_{50}$ overestimates intrinsic $K_{d,P}$ by the competition factor $1 + [R]/K_{d,R}$.

### 4.3 Kinetic Half-Life Stability Selection Ratio under Chaperone Editing

At equilibrium, two equally abundant peptides $A$ and $B$ partition across MHC grooves in inverse proportion to their dissociation constants ($[MA]_{\text{eq}}/[MB]_{\text{eq}} = K_{d,B}/K_{d,A}$). Inside the ER (tapasin) or late endosome (HLA-DM), however, loading is kinetically edited over finite residence window $\tau_{\text{edit}}$, and after export to the plasma membrane—where extracellular free peptide is negligible—complex surface density $C_i(t)$ obeys irreversible unimolecular decay $dC_i/dt = -k_{\text{off},i}^{\text{eff}}\,C_i$. Integrating from initial loaded pool $C_i(0)$ yields surviving fraction $S_i(\tau) = C_i(\tau)/C_i(0) = \exp(-k_{\text{off},i}^{\text{eff}}\,\tau)$. Combining initial equilibrium loading ratio $K_{d,B}/K_{d,A}$ with subsequent kinetic survival gives overall relative surface presentation:

$$\frac{C_A(\tau)}{C_B(\tau)} = \frac{C_A(0)}{C_B(0)} \frac{S_A(\tau)}{S_B(\tau)} \approx \frac{K_{d,B}}{K_{d,A}} \exp\!\left[\left(k_{\text{off},B}^{\text{eff}} - k_{\text{off},A}^{\text{eff}}\right)\tau\right].$$

Mechanistically, HLA-DM catalyzes peptide release by binding the peptide-MHC II $\alpha_1$ helix near pocket P1 and lowering the dissociation activation barrier $\Delta G^\ddagger_{\text{off}}$ by $\Delta\Delta G^\ddagger_{\text{DM},i}$, multiplying intrinsic off-rate by a susceptibility factor $\phi_i = \exp\![\,\Delta\Delta G^\ddagger_{\text{DM},i}/(RT)]$ so $k_{\text{off},i}^{\text{eff}} = \phi_i k_{\text{off},i}$. Because tightly anchored peptides resist HLA-DM conformational wedging ($\phi_A \approx 1$) whereas poorly anchored CLIP or cryptic self-peptides destabilize strongly ($\phi_B \gg 1$), the **kinetic stability selection ratio** comparing stable agonist $A$ to weak binder $B$ grows exponentially over editing and trafficking duration $\tau$:

$$\frac{S_A(\tau)}{S_B(\tau)} = \exp\!\left[\left(k_{\text{off},B}^{\text{eff}} - k_{\text{off},A}^{\text{eff}}\right)\tau\right] = 2^{\tau/t_{1/2,B} - \tau/t_{1/2,A}}.$$

Consequently, even when two peptides share identical association rate $k_{\text{on}}$ and differ by only 5-fold in intrinsic $K_d$ (say $t_{1/2,B} = 1.0\text{ h}$ vs. $t_{1/2,A} = 5.0\text{ h}$), an 8-hour dendritic-cell migration from peripheral tissue to draining lymph node amplifies their presented surface ratio by $2^{8.0 - 1.6} = 2^{6.4} = 84.4$-fold on top of initial loading preference—quantitatively explaining why kinetic stability ($t_{1/2}$) predicts T-cell immunodominance more accurately than equilibrium $K_d$ alone.

## 5. Worked Example: Synthetic Peptide-MHC Complex `SynthMHC-3`

For synthetic Class I allele `SynthMHC-3` at $310.0\text{ K}$ ($RT = 2.5775\text{ kJ/mol}$), peptide $P$ ($[P] = 40.0\text{ nM}$, $K_{d,P} = 10.0\text{ nM}$, $k_{\text{off}} = 4.0 \times 10^{-5}\text{ s}^{-1}$) competes against endogenous $[C] = 2.0\ \mu\text{M}$ ($K_{d,C} = 500\text{ nM}$).

1. **Free energy and anchor penalty:** $\Delta G^\circ = 2.5775 \ln(1.0 \times 10^{-8}) = -47.48\text{ kJ/mol}$; a 25-fold P2 mutant ($250\text{ nM}$) incurs $\Delta\Delta G^\circ = 2.5775 \ln(25.0) = +8.297\text{ kJ/mol}$.
2. **Competitive occupancy and surface half-life:** $[P]/K_{d,P} = 4.00$ and $[C]/K_{d,C} = 4.00$ give $\theta_P = 4.00/(1 + 4.00 + 4.00) = 0.4444$; $t_{1/2} = \ln(2)/(4.0 \times 10^{-5}) = 17329\text{ s} \approx 4.81\text{ h}$.
3. **Cheng-Prusoff check:** Against reporter $[R] = 30.0\text{ nM}$ ($K_{d,R} = 10.0\text{ nM}$, factor $1 + [R]/K_{d,R} = 4.00$), a peptide with true $K_{d,P} = 25.0\text{ nM}$ reports an apparent $IC_{50} = 100.0\text{ nM}$.

## 6. Quantitative Scaling & Regime Comparison Table

| MHC Binding / Editing Regime | Dimensionless Criterion | Governing Equation | Immunological Consequence |
| --- | --- | --- | --- |
| Tracer competition assay | $[R]/K_{d,R} \ll 1$ | $K_{d,P} \approx IC_{50}$ | Raw $IC_{50}$ estimates intrinsic affinity directly |
| Saturated reporter competition | $[R]/K_{d,R} \ge 1$ | $K_{d,P} = \frac{IC_{50}}{1 + [R]/K_{d,R}}$ | Omitting Cheng-Prusoff inflates apparent $K_{d,P}$ |
| High self-peptide competition | $[C]/K_{d,C} \gg 1$ | $\theta_P \approx \frac{[P]/K_{d,P}}{[C]/K_{d,C}}$ | Abundant self-peptidome sets strict affinity floor |
| Kinetic chaperone editing | $(\Delta k_{\text{off}}^{\text{eff}})\tau \gg 1$ | $S_A/S_B = \exp\![\,(\Delta k_{\text{off}}^{\text{eff}})\tau]$ | Exponential selection of slow-off-rate immunodominant epitopes |
| Groove geometry bounds | Closed vs. open ends | Class I: 8–11 aa; Class II: 13–25 aa | ERAP length trimming vs. cathepsin overhang binding |

## 7. Model Breakdown & Experimental Confounders

Equilibrium Langmuir and Cheng-Prusoff models break down under four practical confounders:
1. **Tight-binding ligand depletion ($M_T \gtrsim K_{d,P}$):** When MHC concentration $M_T$ approaches $K_{d,P}$, free peptide depletes below added concentration and caps $IC_{50} \ge M_T/2$, compressing rankings of sub-nanomolar binders unless Morrison depletion corrections are applied.
2. **Incomplete kinetic equilibration:** Ultrastable pMHC complexes ($t_{1/2} > 24\text{ h}$) do not equilibrate during short incubations, making measured $IC_{50}$ reflect association-rate competition rather than thermodynamic $K_d$.
3. **Upstream processing and TAP/ERAP bottlenecks:** High-affinity peptides can remain cryptic *in vivo* if proteasomal cleavage destroys them, TAP1/TAP2 rejects their C-terminus, or ERAP1 over-trims them prior to ER loading.
4. **Non-operational scope boundaries:** All allelic IDs (`SynthMHC-3`) and affinities are synthetic educational models; this reading provides no HLA tissue-typing clinical advice, peptide vaccine design, or human dosing calculations.
