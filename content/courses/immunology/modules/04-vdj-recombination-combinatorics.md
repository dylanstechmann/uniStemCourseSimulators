# V(D)J Recombination Combinatorics, the 12/23 Rule, and Repertoire Bounds

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Combinatorial Gene-Segment Assembly and the 12/23 Rule

Unlike germline-encoded PRRs, B-cell receptors (immunoglobulins) and T-cell receptors achieve anticipatory recognition through somatic DNA rearrangement during lymphocyte development. Each receptor heterodimer pairs a heavy (or TCR $\beta$) chain assembled from Variable ($V$), Diversity ($D$), and Joining ($J$) gene segments with a light (or TCR $\alpha$) chain assembled from $V$ and $J$ segments alone. With $V_H, D_H, J_H$ functional heavy-chain segments and $V_L, J_L$ light-chain segments, pure combinatorial germline diversity (under independent pairing) is:

$$N_{\text{comb}} = (V_H \cdot D_H \cdot J_H) \times (V_L \cdot J_L).$$

Every rearranging segment is flanked by conserved recombination signal sequences (RSSs)—a heptamer (`CACAGTG`) and nonamer (`ACAAAAACC`) separated by a 12-bp (one helical turn) or 23-bp (two turns) spacer. RAG1/RAG2 enforces the **12/23 rule**, cleaving efficiently only between one 12-bp RSS and one 23-bp RSS. Because $V_H$ and $J_H$ carry 23-bp RSSs while $D_H$ is flanked on both sides by 12-bp RSSs, direct $V_H$-to-$J_H$ joining is forbidden, enforcing ordered $D_H \to J_H$ then $V_H \to DJ_H$ assembly.

## 2. Reading-Frame Survival, Allelic Exclusion, and Junctional Diversity

RAG1/2 generates coding-end hairpins opened asymmetrically by Artemis (yielding palindromic **P-nucleotides**), trimmed by exonucleases, and extended template-independently by terminal deoxynucleotidyl transferase (**TdT**), inserting random **N-nucleotides** prior to NHEJ ligation. Because N-nucleotide insertions and deletions occur without frame awareness, a single junction is in-frame with probability $p_{\text{frame}} = 1/3$ (slightly lowered by in-frame stop codons). On a diploid heavy-chain locus governed by **allelic exclusion**, pre-BCR signaling from one productive chain halts rearrangement on the second allele, giving single-attempt diploid survival:

$$P_{\text{prod,2-allele}} = 1 - (1 - p_1)^2,$$

where $p_1$ is single-allele success probability. For $p_1 = 1/3$, $P_{\text{prod,2-allele}} = 5/9 \approx 0.5556$. Junctional variation concentrates in CDR3; adding $L_{N,\text{eff}}$ random nucleotide positions multiplies sequence space as:

$$N_{\text{total}} = N_{\text{comb}} \times M_{\text{junction}}, \qquad M_{\text{junction}} \sim 4^{L_{N,\text{eff}}}.$$

## 3. Finite Host Repertoire Sampling vs. Theoretical Combinatorics

Because $N_{\text{total}}$ reaches $10^{11}\text{–}10^{15}$—far above total host naive clone count $N_{\text{cells}}$—only a small fraction of sequence space is instantiated simultaneously. Under uniform sampling across $M$ equally probable specificities, the expected fraction captured by $N_{\text{cells}}$ independent naive clones is:

$$f_{\text{sampled}} = 1 - \left(1 - \frac{1}{M}\right)^{N_{\text{cells}}} \approx 1 - \exp\!\left(-\frac{N_{\text{cells}}}{M}\right).$$

When $N_{\text{cells}} \ll M$, $f_{\text{sampled}} \approx N_{\text{cells}}/M \ll 1$, so genetically identical hosts share mostly high-probability near-germline "public" clonotypes while maintaining largely distinct "private" repertoires.

## 4. First-Principles Derivation: Junctional Entropy and Out-of-Frame Allelic Exclusion

### 4.1 Combinatorial and P/N-Nucleotide Shannon Entropy

Counting raw sequence cardinality $N_{\text{total}}$ overstates *effective* receptor diversity whenever gene-segment usage or TdT nucleotide composition is non-uniform. From information theory, a repertoire probability distribution $\{p(\sigma)\}$ over generated nucleotide sequences $\sigma$ has Shannon entropy (in bits) and effective uniform-equivalent cardinality:

$$H(\sigma) = -\sum_{\sigma} p(\sigma) \log_2 p(\sigma), \qquad N_{\text{eff}} = 2^{H(\sigma)}.$$

Assuming independent segment choice, exonuclease trimming, palindromic P-nucleotides, and TdT N-nucleotide insertions across a junction, entropy decomposes additively by the chain rule:

$$H_{\text{total}} = H_{\text{comb}} + H_{\text{trim/P}} + H_{N}.$$

For uniform germline segments, $H_{\text{comb}} = \log_2(V_H D_H J_H V_L J_L)$. Now examine $L_N$ independent TdT-inserted nucleotides drawn from base probabilities $\{p_A, p_C, p_G, p_T\}$. Because TdT exhibits pronounced biochemical GC bias ($p_G \approx p_C > p_A \approx p_T$), the entropy per inserted nucleotide is strictly bounded below 2 bits:

$$H_{\text{base}} = -\sum_{b \in \{A,C,G,T\}} p_b \log_2 p_b \le \log_2(4) = 2\text{ bits/nt}.$$

When the insertion length $L_N$ itself is a geometric random variable $P(L_N = k) = (1 - q) q^k$ with mean $\bar{L}_N = q/(1 - q)$, total N-region entropy adds the length-distribution entropy $H(L_N)$ to the conditional sequence entropy:

$$H_N = H(L_N) + \bar{L}_N H_{\text{base}}, \qquad H(L_N) = -\log_2(1 - q) - \frac{q}{1 - q}\log_2 q.$$

At the amino-acid level, distinct nucleotide CDR3 pathways can converge onto the same translated sequence (**convergent recombination**), so $H_{\text{AA}} = H_{\text{nt}} - H(\text{path} \mid \text{AA}) < H_{\text{nt}}$. Public clonotypes correspond precisely to sequences with minimal N-additions and high convergent path multiplicity.

### 4.2 Exact Out-of-Frame $2/3$ Allelic Exclusion Survival and Non-Productive Footprint

Each independent heavy-chain $V_H \to DJ_H$ junction shifts the reading frame by $\Delta \ell \pmod 3 \in \{0, 1, 2\}$. Because random TdT insertions and exonuclease deletions randomize $\Delta \ell$ uniformly modulo 3, an arbitrary rearrangement is **out-of-frame** with probability $q_{\text{out}} = 2/3$ and in-frame with probability $1/3$. Including the probability $f_{\text{no-stop}}$ that the random N-region introduces no premature stop codon (UAA, UAG, UGA among 64 triplets; roughly $(61/64)^{L_N/3}$), single-allele productivity is $p_1 = \frac{1}{3} f_{\text{no-stop}} \approx 0.28\text{–}0.33$.

Under ordered sequential allelic exclusion (rearrange allele 1; stop if productive; otherwise attempt allele 2; apoptose if both fail), three mutually exclusive developmental outcomes occur:
1. **Allele 1 productive, Allele 2 germline ($V_H^+ / V_H^0$):** probability $p_1$.
2. **Allele 1 non-productive, Allele 2 productive ($V_H^- / V_H^+$):** probability $(1 - p_1) p_1$.
3. **Both alleles non-productive ($V_H^- / V_H^-$; cell death):** probability $(1 - p_1)^2$.

Total diploid survival is therefore $P_{\text{prod}} = p_1 + (1 - p_1)p_1 = 1 - (1 - p_1)^2$. Conditioning on surviving mature B cells yields a testable genomic signature of allelic exclusion—the fraction of mature lymphocytes carrying one out-of-frame heavy-chain allele alongside their functional allele:

$$f_{\text{1-out-of-frame} \mid \text{surv}} = \frac{(1 - p_1) p_1}{p_1 + (1 - p_1) p_1} = \frac{1 - p_1}{2 - p_1}.$$

At $p_1 = 1/3$, exactly $(2/3)/(5/3) = 40\%$ of mature B cells retain a non-productive $VDJ^-$ rearrangement on their silent chromosome and $60\%$ remain in germline/DJ configuration. By contrast, light-chain loci permit multiple sequential $V\text{–}J$ rearrangements across both $\kappa$ alleles and then both $\lambda$ alleles ($m$ independent attempts), raising survival to $P_{\text{prod},L} = 1 - (1 - p_L)^m \to 1$ as $m$ grows and enabling receptor editing of autoreactive specificities.

## 5. Worked Example: Synthetic Receptor Locus `SynthVDJ-4`

Consider synthetic locus `SynthVDJ-4` with $V_H = 40$, $D_H = 25$, $J_H = 6$ (heavy) and $V_L = 35$, $J_L = 5$ (light).

1. **Combinatorial germline diversity:**
   $$N_{\text{comb}} = (40 \times 25 \times 6) \times (35 \times 5) = 6000 \times 175 = 1.050 \times 10^6.$$
2. **Junctional expansion:** Adding $L_N = 6$ heavy and $L_{N,L} = 2$ light random nucleotides multiplies raw nucleotide space by $4^8 = 65536$ to $N_{\text{total}} = 6.881 \times 10^{10}$.
3. **Shannon entropy with GC bias:** With $p_G = p_C = 0.35$ and $p_A = p_T = 0.15$, $H_{\text{base}} = -2(0.35\log_2 0.35 + 0.15\log_2 0.15) = 1.881\text{ bits/nt}$. Across 8 bases plus $\log_2(1.050 \times 10^6) = 20.00\text{ bits}$, $H_{\text{total}} = 20.00 + 8(1.881) = 35.05\text{ bits}$ ($N_{\text{eff}} = 2^{35.05} = 3.55 \times 10^{10}$, nearly half the uniform ceiling).
4. **Diploid survival and genomic footprint:** At $p_1 = 0.30$, $P_{\text{prod}} = 1 - (1 - 0.30)^2 = 0.5100$, and $(1 - 0.30)/(2 - 0.30) = 41.2\%$ of surviving cells carry one non-productive heavy allele.
5. **Repertoire sampling:** Sampling $N_{\text{cells}} = 4.0 \times 10^7$ naive clones across $M = 1.0 \times 10^8$ specificities covers $f_{\text{sampled}} = 1 - e^{-0.40} = 0.3297$.

## 6. Quantitative Scaling & Regime Comparison Table

| Repertoire Mechanism | Governing Metric / Ratio | Scaling Law | Immunological Consequence |
| --- | --- | --- | --- |
| Germline $V(D)J$ pairing | Segment counts $V, D, J$ | $H_{\text{comb}} = \log_2(V_H D_H J_H V_L J_L)$ | Baseline $\sim 20$ bits of encoded structural diversity |
| Uniform vs. GC-biased TdT | $H_{\text{base}} \le 2\text{ bits/nt}$ | $N_{\text{eff}} = 2^{\bar{L}_N H_{\text{base}}} < 4^{\bar{L}_N}$ | Biochemical bias narrows effective CDR3 sequence space |
| Heavy-chain allelic exclusion | 2 alleles, $p_1 \approx 1/3$ | $P_{\text{prod}} = 1 - (1 - p_1)^2 \approx 0.556$ | Enforces monospecificity at $\sim 44\%$ pre-B attrition cost |
| Light-chain $\kappa/\lambda$ editing | $m \ge 4$ sequential attempts | $P_{\text{prod},L} = 1 - (1 - p_L)^m$ | Rescues non-productive or self-reactive B-cell clones |
| Finite host sampling | $N_{\text{cells}} / M \ll 1$ | $f_{\text{sampled}} \approx 1 - e^{-N_{\text{cells}}/M}$ | Guarantees predominantly private repertoires across hosts |

## 7. Model Breakdown & Experimental Confounders

Simple independent-product and uniform-sampling models fail under four practical confounders:
1. **Non-uniform $V$-gene usage and 3D chromatin looping:** Chromatin topology and RSS heptamer/nonamer sequence divergence skew individual $V$-segment recombination probabilities by $> 50$-fold, depressing true $H_{\text{comb}}$ well below $\log_2 N_{\text{comb}}$.
2. **Codon degeneracy and convergent recombination:** Multiple nucleotide insertion/deletion paths produce identical CDR3 amino-acid motifs, creating a heavy-tailed power-law generation probability distribution $P_{\text{gen}}(\sigma)$ where uniform sampling formulas severely underestimate public-clone overlap.
3. **Thymic and bone-marrow selection pruning:** Central deletion and structural heavy-light pairing failures eliminate $> 90\%$ of generated thymocytes and a substantial fraction of naive B cells, carving deep holes in the expressed repertoire relative to pre-selection $P_{\text{gen}}$.
4. **Non-operational scope boundaries:** All locus sizes (`SynthVDJ-4`) are synthetic exercises; no repertoire-sequencing clinical diagnostics, gene-editing protocols, or therapeutic engineering recipes are provided.
