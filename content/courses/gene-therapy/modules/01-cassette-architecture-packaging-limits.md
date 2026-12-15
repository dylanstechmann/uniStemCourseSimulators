# Expression Cassette Architecture, Packaging Capacity Limits, and Promoter–Payload Stoichiometry

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Nucleic Acid Packaging Volume and Cassette Length Budgets

Every viral and non-viral gene-delivery platform faces a physical nucleotide-length ceiling imposed by capsid internal geometry or hydrodynamic condensation stability. For a linear double-stranded DNA (dsDNA) or single-stranded DNA (ssDNA) genome packaged inside an icosahedral capsid of internal radius $R_{\text{in}}$, the maximum genomic contour length scales with available internal cavity volume $V_{\text{cav}} = \frac{4}{3}\pi R_{\text{in}}^3$. In canonical recombinant adeno-associated virus (AAV) models, the two inverted terminal repeats (ITRs, $145\text{ bp}$ each) occupy $290\text{ bp}$ of fixed structural overhead, leaving an effective payload budget inside a nominal $L_{\max} = 4700\text{ nt}$ capsid capacity:

$$L_{\text{payload,max}} = L_{\max} - 2 L_{\text{ITR}}, \qquad f_{\text{pack}} = \frac{L_{\text{cassette}}}{L_{\max}}.$$

When $f_{\text{pack}} > 1$, over-packaged genomes undergo heterogeneous $5'$ truncation during encapsidation. Modeling truncated genome fraction empirically above capacity threshold $L_{\max}$ as an exponential survival loss for excess length $\Delta L = \max(0, L_{\text{cassette}} - L_{\max})$ with characteristic truncation scale $L_{\text{trunc}}$ gives an intact full-length packaging efficiency:

$$\eta_{\text{intact}} = \exp\!\left(-\frac{\Delta L}{L_{\text{trunc}}}\right).$$

In contrast, synthetic lentiviral RNA dimer models accommodate larger cassettes ($L_{\max} \approx 8500\text{–}9500\text{ nt}$ between $5'$ and $3'$ LTRs), while helper-dependent adenoviral backbones can carry over $30\text{ kb}$ with stuffer DNA added to stay above a minimum packaging threshold ($f_{\text{pack,min}} \approx 0.75$) required for capsid stability.

## 2. Cis-Regulatory Element Overhead and Bicistronic Stoichiometry

An expression cassette is a modular sum of non-coding regulatory elements and coding sequences (CDS):

$$L_{\text{cassette}} = L_{\text{ITR,tot}} + L_{\text{prom}} + L_{\text{intron}} + L_{\text{Kozak}} + L_{\text{CDS}} + L_{\text{WPRE}} + L_{\text{polyA}}.$$

Because mammalian promoters vary widely in length—from compact ubiquitous promoters ($\approx 250\text{–}600\text{ bp}$) to large cell-type-selective enhancers ($> 1800\text{ bp}$)—expanding promoter specificity directly compresses the remaining coding sequence budget. Replacing a standard $550\text{ bp}$ woodchuck hepatitis virus post-transcriptional regulatory element (WPRE) with a minimal $247\text{ bp}$ WPRE3 variant or swapping a $490\text{ bp}$ bovine growth hormone poly(A) signal for a $120\text{ bp}$ synthetic poly(A) recovers hundreds of base pairs without altering the encoded polypeptide.

When two transgenes $A$ and $B$ must be co-expressed from a single promoter, two distinct architectures govern relative protein stoichiometry $S_{B/A} = P_B / P_A$:
1. **Internal Ribosome Entry Site (IRES, $\approx 500\text{–}600\text{ bp}$):** Cap-dependent translation of cistron $A$ occurs at rate $k_A$, whereas internal initiation on cistron $B$ proceeds at attenuated efficiency $\alpha_{\text{IRES}} < 1$ (typically $0.15\text{–}0.40$), giving $S_{B/A} = \alpha_{\text{IRES}}\,(k_{\text{deg},A}/k_{\text{deg},B})$ when mRNA is shared.
2. **Viral 2A Ribosomal Skipping Peptide ($\approx 54\text{–}66\text{ bp}$):** A single ribosome translates $A\text{-2A-}B$ continuously and skips peptide-bond formation at the C-terminal Gly–Pro motif with efficiency $\eta_{\text{skip}} \approx 0.85\text{–}0.95$, saving $\sim 500\text{ bp}$ and enforcing near-equimolar synthesis ($S_{B/A} \approx \eta_{\text{skip}}$ for equal protein half-lives), at the cost of leaving a short C-terminal 2A residue tag on protein $A$ and a fraction $(1 - \eta_{\text{skip}})$ of uncleaved fusion polypeptide.

## 3. Worked Example: Synthetic Cassette Budget and Oversize Truncation

Consider a synthetic AAV-like cassette with $2 \times 145 = 290\text{ bp}$ ITRs, a $680\text{ bp}$ promoter, a $140\text{ bp}$ chimeric intron, a $3050\text{ bp}$ dual-cistron CDS joined by a $60\text{ bp}$ 2A linker, a $250\text{ bp}$ minimal WPRE, and a $130\text{ bp}$ synthetic poly(A) signal.

1. **Total cassette length and fill fraction:**
   $$L_{\text{cassette}} = 290 + 680 + 140 + 3050 + 60 + 250 + 130 = 4600\text{ bp}, \qquad f_{\text{pack}} = \frac{4600}{4700} = 0.9787.$$
   Remaining headroom before the $4700\text{ bp}$ ceiling is $4700 - 4600 = 100\text{ bp}$.
2. **Effect of inserting a $580\text{ bp}$ IRES instead of the $60\text{ bp}$ 2A peptide:**
   The new length becomes $4600 - 60 + 580 = 5120\text{ bp}$, so $\Delta L = 5120 - 4700 = 420\text{ bp}$ ($f_{\text{pack}} = 1.0894$). With a synthetic truncation scale $L_{\text{trunc}} = 350\text{ bp}$, intact genome survival drops to:
   $$\eta_{\text{intact}} = \exp\!\left(-\frac{420}{350}\right) = e^{-1.20} = 0.3012\quad (30.12\%).$$
3. **2A stoichiometry:** If the 2A linker has $\eta_{\text{skip}} = 0.92$ and proteins $A$ and $B$ have equal degradation rates, $92\%$ of translated polypeptides separate cleanly while $8\%$ remain as an $A\text{-2A-}B$ fusion.

## 4. Model Assumptions and Scope Boundaries

Linear base-pair summation neglects secondary-structure hairpins (such as high-GC shRNA stems or inverted repeats) that can stall replication forks well below $4700\text{ bp}$, and the exponential truncation rule is an empirical teaching abstraction rather than a capsid crystal-structure simulation. All cassette parameters are synthetic analytical examples; wet-lab plasmid cloning, viral vector packaging recipes, clinical transgene selection, and human dosing are strictly out of scope.
