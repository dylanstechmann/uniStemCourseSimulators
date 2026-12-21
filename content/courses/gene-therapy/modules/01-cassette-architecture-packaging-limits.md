# Expression Cassette Architecture, Packaging Capacity Limits, and Promoter–Payload Stoichiometry

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Nucleic Acid Packaging Volume and Cassette Length Budgets

Every viral and non-viral gene-delivery platform faces a physical nucleotide ceiling imposed by internal cavity geometry, electrostatic repulsion, and elastic bending work. For a linear ssDNA or dsDNA genome confined inside an icosahedral capsid of internal radius $R_{\text{in}}$, cavity volume scales as $V_{\text{cav}} = \frac{4}{3}\pi R_{\text{in}}^3$. In canonical recombinant adeno-associated virus (AAV) models, two inverted terminal repeats (ITRs, $145\text{ bp}$ each) occupy $290\text{ bp}$ of fixed overhead, leaving a finite payload budget inside a nominal $L_{\max} = 4700\text{ nt}$ ceiling:

$$L_{\text{payload,max}} = L_{\max} - 2 L_{\text{ITR}}, \qquad f_{\text{pack}} = \frac{L_{\text{cassette}}}{L_{\max}}.$$

When $f_{\text{pack}} > 1$, over-packaged genomes undergo heterogeneous $5'$ truncation as the packaging motor stalls against rising internal pressure. Modeling full-length survival above $L_{\max}$ via excess length $\Delta L = \max(0, L_{\text{cassette}} - L_{\max})$ and characteristic truncation scale $L_{\text{trunc}}$ gives:

$$\eta_{\text{intact}} = \exp\!\left(-\frac{\Delta L}{L_{\text{trunc}}}\right).$$

Capsid platforms span nearly an order of magnitude in capacity: synthetic lentiviral RNA dimers accommodate $L_{\max} \approx 8500\text{–}9500\text{ nt}$ between $5'$ and $3'$ LTRs (with titer falling off smoothly near the ceiling), whereas helper-dependent adenoviral (HD-AdV) backbones carry $> 30\text{ kb}$ of dsDNA and enforce a **lower** packaging bound ($f_{\text{pack,min}} \approx 0.75$) requiring inert stuffer DNA to preserve capsid stability.

## 2. Cis-Regulatory Element Overhead and Bicistronic Stoichiometry

An expression cassette is a modular base-pair sum of non-coding regulatory blocks and coding sequences (CDS):

$$L_{\text{cassette}} = L_{\text{ITR,tot}} + L_{\text{prom}} + L_{\text{intron}} + L_{\text{Kozak}} + L_{\text{CDS}} + L_{\text{WPRE}} + L_{\text{polyA}}.$$

Mammalian promoters span compact ubiquitous cores ($\approx 250\text{–}600\text{ bp}$) to cell-selective enhancer–promoter assemblies ($> 1800\text{ bp}$), so every base pair added for specificity compresses the CDS budget one-for-one. Swapping a $550\text{ bp}$ WPRE for a $247\text{ bp}$ WPRE3 and a $490\text{ bp}$ bGH poly(A) for a $120\text{ bp}$ synthetic poly(A) reclaims $> 650\text{ bp}$ without changing the encoded protein.

For co-expressing two transgenes $A$ and $B$ from one promoter, two canonical linkers govern relative protein stoichiometry $S_{B/A} = P_B / P_A$:

1. **Internal Ribosome Entry Site (IRES, $\approx 500\text{–}600\text{ bp}$):** Cap-dependent translation drives cistron $A$ at rate $k_A$, while internal initiation drives cistron $B$ at attenuated efficiency $\alpha_{\text{IRES}} \in [0.15, 0.40]$, yielding $S_{B/A} = \alpha_{\text{IRES}}\,(k_{\text{deg},A} / k_{\text{deg},B})$.
2. **Viral 2A Skipping Peptide ($\approx 54\text{–}66\text{ bp}$):** One ribosome translates $A\text{-2A-}B$ continuously and skips peptide-bond formation at the C-terminal Gly–Pro motif with efficiency $\eta_{\text{skip}} \approx 0.85\text{–}0.95$, saving $\sim 500\text{ bp}$ and enforcing near-equimolar synthesis ($S_{B/A} \approx \eta_{\text{skip}}$ for equal protein half-lives) at the cost of a short C-terminal 2A tag on $A$ and fraction $(1 - \eta_{\text{skip}})$ of uncleaved fusion.

## 3. First-Principles Derivation: Elastic–Electrostatic Capsid Free Energy, Overshoot Decay, and Bicistronic Mass Balance

### 3.1 Inverse-Volume Packing Fraction and Hexagonal Spool Spacing

Model a nucleic acid chain of contour length $L_{\text{contour}}$ ($0.34\text{ nm/bp}$ for dsDNA) and hydrated cylindrical radius $a \approx 1.0\text{ nm}$ packed inside a spherical cavity of radius $R_{\text{in}}$ ($V_{\text{cav}} = \frac{4}{3}\pi R_{\text{in}}^3$). The DNA volume $V_{\text{DNA}} = \pi a^2 L_{\text{contour}}$ sets the inverse-volume packing fraction:

$$\phi_{\text{pack}} = \frac{V_{\text{DNA}}}{V_{\text{cav}}} = \frac{3 a^2 L_{\text{contour}}}{4 R_{\text{in}}^3}.$$

At high density ($\phi_{\text{pack}} \gtrsim 0.35$), confined DNA forms coaxial hexagonal spools with inter-axial spacing $d_s$ and unit-cell area $A_{\text{hex}} = \frac{\sqrt{3}}{2} d_s^2$. Conserving cavity volume ($L_{\text{contour}} A_{\text{hex}} \approx V_{\text{cav}}$) yields the inverse-square-root spacing law:

$$d_s(L_{\text{contour}}) = \sqrt{\frac{2 V_{\text{cav}}}{\sqrt{3}\,L_{\text{contour}}}} = \sqrt{\frac{8\pi R_{\text{in}}^3}{3\sqrt{3}\,L_{\text{contour}}}} \propto \phi_{\text{pack}}^{-1/2}.$$

Doubling genome length contracts $d_s$ by $1/\sqrt{2}$, compressing anionic phosphate backbones into strong short-range repulsion.

### 3.2 Worm-Like Chain Bending Energy and Electrostatic Repulsion

In the worm-like chain (WLC) elasticity model, curving a chain of persistence length $l_p$ ($\approx 50\text{ nm}$ for dsDNA; $\approx 2\text{–}4\text{ nm}$ for ssDNA) to local curvature $\kappa(s) = 1/R(s)$ costs bending free energy $F_{\text{bend}} = \frac{1}{2} k_B T\,l_p \int_0^{L_{\text{contour}}} \kappa(s)^2\,ds$. For effective spool radius $R_{\text{eff}} \le R_{\text{in}}$:

$$\frac{F_{\text{bend}}}{k_B T} = \frac{l_p\,L_{\text{contour}}}{2 R_{\text{eff}}^2}.$$

In Tzlil–Kindt–Gelbart osmotic-stress models, electrostatic–hydration repulsion per unit length decays over screening length $c \approx 0.28\text{ nm}$:

$$u_{\text{int}}(d_s) = \sqrt{3}\,F_0\,c\,(d_s^2 + c\,d_s)\,\exp\!\left(-\frac{d_s}{c}\right).$$

Summing $F_{\text{pack}} = F_{\text{bend}} + L_{\text{contour}} u_{\text{int}}(d_s)$ and differentiating gives the resisting force opposing packaging:

$$f_{\text{load}}(L_{\text{contour}}) = \frac{\partial F_{\text{pack}}}{\partial L_{\text{contour}}} = \frac{k_B T\,l_p}{2 R_{\text{eff}}^2} + u_{\text{int}}(d_s) + L_{\text{contour}}\,\frac{du_{\text{int}}}{dd_s}\,\frac{dd_s}{dL_{\text{contour}}}.$$

Because $dd_s/dL_{\text{contour}} = -d_s/(2 L_{\text{contour}}) < 0$ and $du_{\text{int}}/dd_s < 0$, the last term escalates exponentially as $d_s$ falls below $\sim 2.8\text{ nm}$; once $f_{\text{load}}$ hits motor stall force $f_{\text{stall}}$, encapsidation arrests at sharp capacity $L_{\max}$.

### 3.3 Overshoot Truncation ODE and Bicistronic Mass Balance

For $\Delta L = L_{\text{cassette}} - L_{\max} > 0$, near-stall genomes experience constant premature-termination hazard $\mu_{\text{trunc}} = 1/L_{\text{trunc}}$ per excess base pair, yielding:

$$\frac{dS}{d(\Delta L)} = -\frac{1}{L_{\text{trunc}}}\,S(\Delta L), \qquad S(0) = 1 \implies \eta_{\text{intact}}(\Delta L) = \exp\!\left(-\frac{\Delta L}{L_{\text{trunc}}}\right).$$

For bicistronic translation from shared mRNA $M$, steady-state mass balances for cleaved monomers $P_A, P_B$ and uncleaved 2A fusion $P_{AB}$ obey:

$$\frac{dP_A}{dt} = \eta_{\text{skip}}\,k_A M - k_{\text{deg},A} P_A, \qquad \frac{dP_B}{dt} = \eta_{\text{skip}}\,k_A M - k_{\text{deg},B} P_B, \qquad \frac{dP_{AB}}{dt} = (1 - \eta_{\text{skip}})\,k_A M - k_{\text{deg},AB} P_{AB}.$$

Setting derivatives to zero proves $S_{B/A}^{\text{2A}} = k_{\text{deg},A}/k_{\text{deg},B}$ and cleaved fraction $P_B^*/(P_A^* + P_{AB}^*) = \eta_{\text{skip}}$ (when $k_{\text{deg},A} = k_{\text{deg},AB}$), whereas IRES yields $S_{B/A}^{\text{IRES}} = \alpha_{\text{IRES}}\,(k_{\text{deg},A}/k_{\text{deg},B})$ with zero fusion species.

## 4. Worked Example: Synthetic Cassette Budget, Oversize Truncation, and WLC Bending Penalty

Consider a synthetic AAV-like cassette containing $2 \times 145 = 290\text{ bp}$ ITRs, a $680\text{ bp}$ promoter, a $140\text{ bp}$ chimeric intron, a $3050\text{ bp}$ dual-cistron CDS joined by a $60\text{ bp}$ 2A linker ($\eta_{\text{skip}} = 0.92$), a $250\text{ bp}$ minimal WPRE3, and a $130\text{ bp}$ synthetic poly(A) signal.

1. **Total cassette length and fill fraction:**
   $$L_{\text{cassette}} = 290 + 680 + 140 + 3050 + 60 + 250 + 130 = 4600\text{ bp}, \qquad f_{\text{pack}} = \frac{4600}{4700} = 0.9787.$$
   Remaining headroom before the $4700\text{ bp}$ nominal ceiling is $100\text{ bp}$.
2. **Effect of replacing the $60\text{ bp}$ 2A peptide with a $580\text{ bp}$ IRES:**
   Total length rises to $4600 - 60 + 580 = 5120\text{ bp}$, giving $\Delta L = 420\text{ bp}$ ($f_{\text{pack}} = 1.0894$). With truncation scale $L_{\text{trunc}} = 350\text{ bp}$, intact full-length genome survival drops to:
   $$\eta_{\text{intact}} = \exp\!\left(-\frac{420}{350}\right) = e^{-1.20} = 0.3012\quad (30.12\%).$$
3. **2A stoichiometry with unequal protein turnover:** If $\eta_{\text{skip}} = 0.92$ and $k_{\text{deg},A} = k_{\text{deg},B} = k_{\text{deg},AB}$, then $92\%$ of polypeptides separate cleanly while $8\%$ remain as uncleaved fusion. If instead protein $B$ degrades twice as fast as protein $A$ ($k_{\text{deg},B} = 2 k_{\text{deg},A}$), steady-state cleaved ratio drops to $S_{B/A}^{\text{2A}} = 0.50$ despite equimolar synthesis.
4. **WLC elastic bending work for an equivalent dsDNA spool:** For a $4600\text{ bp}$ dsDNA contour ($L_{\text{contour}} = 4600 \times 0.34 = 1564\text{ nm}$, $l_p = 50.0\text{ nm}$) wound at effective radius $R_{\text{eff}} = 9.50\text{ nm}$ inside a cavity of radius $R_{\text{in}} = 11.0\text{ nm}$ ($V_{\text{cav}} = 5575\text{ nm}^3$, $a = 1.0\text{ nm}$):
   $$\phi_{\text{pack}} = \frac{3(1.0)^2(1564)}{4(11.0)^3} = 0.881\text{ (dsDNA steric limit)}, \qquad \frac{F_{\text{bend}}}{k_B T} = \frac{50.0 \times 1564}{2 \times 9.50^2} = 433.2\ k_B T.$$
   This $\sim 433\,k_B T$ bending penalty—even before adding electrostatic repulsion—explains why small $R_{\text{in}} \approx 10\text{–}11\text{ nm}$ parvovirus capsids package flexible single-stranded DNA ($l_p \approx 2\text{–}3\text{ nm}$, smaller radius $a$) rather than rigid full-length dsDNA, and why self-complementary (scAAV) hairpins cut usable payload capacity roughly in half ($\approx 2.3\text{ kb}$).

## 5. Quantitative Scaling & Regime Comparison Table

| Packaging & Architecture Regime | Controlling Parameter / Criterion | Scaling Law | Physical & Functional Outcome |
| --- | --- | --- | --- |
| Sub-capacity AAV (ssDNA) | $f_{\text{pack}} \le 1.00$, $L \le 4.7\text{ kb}$ | $\phi_{\text{pack}} \propto a^2 L / R_{\text{in}}^3$ | High intact genome integrity; flexible ssDNA minimizes $F_{\text{bend}}$ |
| Self-complementary AAV (scAAV) | Intramolecular dsDNA hairpin | $L_{\text{usable}} \approx \frac{1}{2}(L_{\max} - 3 L_{\text{ITR}})$ | Bypasses second-strand synthesis at the expense of $\sim 2.3\text{ kb}$ payload cap |
| Oversized AAV overshoot | $\Delta L = L - L_{\max} > 0$ | $\eta_{\text{intact}} = \exp(-\Delta L / L_{\text{trunc}})$ | Exponential drop in intact genomes; heterogeneous $5'$ truncated fragments |
| Lentiviral RNA dimer | $L \approx 8.5\text{–}9.5\text{ kb}$ between LTRs | Reverse-transcription fall-off vs. $L$ | Larger transgene budget; intact infectious titer still declines smoothly with length |
| Under-packaged HD-AdV | $f_{\text{pack}} < f_{\text{pack,min}} \approx 0.75$ | Insufficient internal stabilizing pressure | Unstable capsids or genomic rearrangements; requires inert stuffer DNA |
| Bicistronic IRES vs. 2A | $\alpha_{\text{IRES}} < 1$ vs. $\eta_{\text{skip}} \approx 0.9$ | $S_{B/A} \propto (\alpha_{\text{IRES}}\text{ or }\eta_{\text{skip}})\frac{k_{\text{deg},A}}{k_{\text{deg},B}}$ | 2A saves $\sim 500\text{ bp}$ and balances synthesis; IRES avoids C-terminal residue tags |

## 6. Model Breakdown & Experimental Confounders

Linear base-pair accounting and continuum spool mechanics break down under four key experimental confounders:

1. **Sequence-specific secondary-structure stalling:** High-GC hairpins, palindromic shRNA stems, or repetitive motifs stall replication and packaging well below $4700\text{ bp}$, producing discrete truncated bands that violate smooth $\exp(-\Delta L/L_{\text{trunc}})$ scaling.
2. **Ionic screening and polyamine condensation:** Divalent cations ($\text{Mg}^{2+}$) and polyamines (spermine/spermidine) dramatically lower the electrostatic amplitude $F_0$ and Debye screening length, altering apparent capsid pressure and maximal tolerable packing fraction across buffer conditions.
3. **Partial-genome and chimeric packaging heterogeneity:** Oversized constructs generate overlapping $5'$ and $3'$ truncated fragments that can recombine inside co-transduced nuclei; bulk qPCR targeting a single internal amplicon therefore overestimates intact full-length genome fraction unless paired with long-read sequencing or dual-end ddPCR.
4. **Strict non-operational scope boundaries:** All cassette budgets, bending energies, and truncation scales are synthetic analytical teaching examples. Wet-lab plasmid cloning instructions, viral vector packaging recipes, clinical transgene selection, regulatory approval pathways, and human dosing calculations are strictly out of scope.
