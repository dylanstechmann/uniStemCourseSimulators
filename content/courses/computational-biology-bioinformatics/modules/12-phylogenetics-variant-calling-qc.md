# Phylogenetic Tree Reconstruction & Variant-Calling Quality Control

## Learning aims

Comparing homologous sequences across species or across individuals within a population reveals evolutionary ancestry and genetic polymorphism. Yet raw sequence divergence systematically underestimates true evolutionary substitutions due to multiple hits at the same site, and raw sequencing mismatches mix genuine genetic variants with base-calling, alignment, and strand-bias artifacts. In this module we derive the Jukes-Cantor evolutionary distance correction, distance-based tree reconstruction via UPGMA and Neighbor-Joining (NJ), Fitch parsimony scoring, and Bayesian genotype-likelihood variant calling with core quality-control filters.

## Evolutionary substitution models and Jukes-Cantor distance

Consider two DNA sequences of length $L$ that diverged from a common ancestor $t$ time units ago (total evolutionary branch length $2t$). Let $p$ be the observed fraction of differing nucleotide sites ($p$-distance). Under the **Jukes-Cantor (JC69)** model, every base mutates to each of the other three bases at equal instantaneous rate $\alpha$ (total substitution rate $3\alpha$ per site per unit time). Solving the four-state symmetric continuous-time Markov chain $dP/dt = P Q$ yields the exact probability that two descendants differ after elapsed divergence $2t$:

$$\begin{aligned}
p &= \frac{3}{4}\Big(1 - \exp\!\big(-8 \alpha t\big)\Big).
\end{aligned}$$

Because expected total substitutions per site separating the two sequences is $d = 2 \times (3 \alpha t) = 6 \alpha t$, substituting $8 \alpha t = \frac{4}{3} d$ and inverting for $d$ yields the **Jukes-Cantor evolutionary distance**:

$$\begin{aligned}
1 - \frac{4}{3} p &= \exp\!\left(-\frac{4}{3} d\right), \\
d_{\mathrm{JC}} &= -\frac{3}{4} \ln\!\left(1 - \frac{4}{3} p\right), \qquad 0 \le p < \frac{3}{4}.
\end{aligned}$$

For small divergence ($p \ll 1$), Taylor expansion gives $d_{\mathrm{JC}} \approx p + \frac{2}{3} p^2 + \cdots \approx p$, because multiple hits at the same site are rare. As $p$ approaches $0.75$ (mutational saturation, where two unrelated random DNA sequences still agree at $25\%$ of sites by chance), $d_{\mathrm{JC}} \to \infty$ and variance diverges. When transition substitutions ($A \leftrightarrow G$, $C \leftrightarrow T$) occur faster than transversions, the **Kimura 2-parameter (K2P)** model generalizes JC69 using observed transition fraction $P$ and transversion fraction $Q$:

$$d_{\mathrm{K2P}} = -\frac{1}{2}\ln(1 - 2P - Q) - \frac{1}{4}\ln(1 - 2Q).$$

## Derivation: UPGMA, Neighbor-Joining, and Bayesian variant calling

### 1. Distance-based phylogeny: UPGMA vs. Neighbor-Joining

Given a pairwise distance matrix $D_{ij}$ over $N$ taxa:
- **UPGMA** (Unweighted Pair Group Method with Arithmetic Mean) iteratively joins the closest pair $(i, j)$, places their ancestor at height $D_{ij} / 2$, and averages distances to every remaining cluster weighted by cluster sizes. UPGMA is exact **only** if the true tree is *ultrametric* (obeys a strict molecular clock where every leaf is equidistant from the root). When evolutionary rates vary sharply across lineages (long-branch heterogeneity), UPGMA clusters slow-evolving taxa together erroneously!
- **Neighbor-Joining (NJ)** drops the molecular-clock assumption and reconstructs any *additive* unrooted tree accurately. Instead of picking the raw minimum $D_{ij}$, NJ minimizes the rate-adjusted criterion matrix $Q_{ij}$:

$$\begin{aligned}
r_i &= \sum_{k=1}^{N} D_{ik}, \\
Q_{ij} &= (N - 2) D_{ij} - r_i - r_j.
\end{aligned}$$

Subtracting $r_i + r_j$ prevents two distant long branches from artificially forcing short-branched unrelated taxa together. Once the minimum-$Q_{ij}$ pair $(f, g)$ is merged into a new node $u$, their individual branch lengths to $u$ and the updated distance to every remaining taxon $k$ are:

$$\begin{aligned}
\delta(f, u) &= \frac{1}{2} D_{fg} + \frac{r_f - r_g}{2(N - 2)}, \qquad \delta(g, u) = D_{fg} - \delta(f, u), \\
D_{uk} &= \frac{1}{2}\big(D_{fk} + D_{gk} - D_{fg}\big).
\end{aligned}$$

### 2. Maximum parsimony and Bayesian variant-calling likelihoods

Character-based **Fitch maximum parsimony** scores a fixed tree topology bottom-up in linear time by computing site-state label sets $S_v = S_L \cap S_R$ if nonempty, else $S_L \cup S_R$ while incrementing the parsimony substitution counter by $+1$. Maximum Likelihood (Felsenstein's pruning algorithm) instead sums over all ancestral states weighted by branch transition probabilities, avoiding parsimony's vulnerability to **long-branch attraction** (where two unrelated fast-evolving branches accumulate convergent mutations and falsely group together).

In **germline diploid variant calling**, at a genomic site with reference allele $R$ and alternate allele $A$, we evaluate three diploid genotypes $G \in \{RR, RA, AA\}$ given $D$ mapped reads containing $k$ alternate-allele observations and $D - k$ reference observations, assuming uniform per-base sequencing error rate $\varepsilon = 10^{-Q/10}$:

$$\begin{aligned}
P(\text{data} \mid G = RR) &\propto (1 - \varepsilon)^{D - k} \varepsilon^{k}, \\
P(\text{data} \mid G = RA) &\propto \left(\frac{1}{2}\right)^D, \\
P(\text{data} \mid G = AA) &\propto \varepsilon^{D - k} (1 - \varepsilon)^{k}.
\end{aligned}$$

Combining these likelihoods with genotype priors $P(G)$ via Bayes' rule produces the posterior genotype probability and variant quality score $\mathrm{QUAL} = -10 \log_{10} P(G = RR \mid \text{data})$. Essential variant-calling QC filters inspect:
- **Allele Balance ($\mathrm{AB} = k / D$):** a true germline heterozygote should cluster near $0.50$; an apparent heterozygous call with $\mathrm{AB} = 0.08$ at $100\times$ depth suggests sequencing error, alignment paralogy, or somatic mosaicism rather than a diploid germline heterozygote.
- **Strand Bias (Fisher Strand, FS):** true variants should appear on both forward and reverse read strands; variants confined to one strand are classic sequencing/adapter artifacts.
- **Mapping Quality ($\mathrm{MAPQ}$) and Read-Position Rank-Sum:** variants occurring exclusively near the $3'$ ends of low-MAPQ reads frequently stem from misalignment near indels.

## Fully worked example

1. **Jukes-Cantor distance correction:**
   Two synthetic homologous DNA sequences of length $L = 400$ bp differ at $120$ sites, so $p = 120 / 400 = 0.300$.

$$\begin{aligned}
1 - \frac{4}{3}(0.300) &= 1 - 0.400 = 0.600, \\
d_{\mathrm{JC}} &= -\frac{3}{4} \ln(0.600) = -0.75 \times (-0.51083) = 0.3831\ \text{substitutions/site}.
\end{aligned}$$

Because of hidden multiple hits, the JC-corrected evolutionary distance ($0.3831$) is $27.7\%$ larger than the raw observed difference ($0.300$).

2. **Neighbor-Joining $Q$-matrix and branch length calculation:**
   Suppose $N = 4$ synthetic taxa $(A, B, C, D)$ have pairwise distances $D_{AB} = 0.20$, $D_{AC} = 0.50$, $D_{AD} = 0.60$, $D_{BC} = 0.50$, $D_{BD} = 0.60$, $D_{CD} = 0.30$.
   Row sums are: $r_A = 1.30$, $r_B = 1.30$, $r_C = 1.30$, $r_D = 1.50$.
   For pair $(A, B)$:

$$\begin{aligned}
Q_{AB} &= (4 - 2)(0.20) - 1.30 - 1.30 = 0.40 - 2.60 = -2.20, \\
Q_{AC} &= 2(0.50) - 1.30 - 1.30 = -1.60, \\
Q_{CD} &= 2(0.30) - 1.30 - 1.50 = -2.20.
\end{aligned}$$

Joining $(A, B)$ into node $u$ gives equal branch lengths $\delta(A, u) = \frac{0.20}{2} + \frac{1.30 - 1.30}{4} = 0.10$, $\delta(B, u) = 0.10$, and reduced distances $D_{uC} = \frac{0.50 + 0.50 - 0.20}{2} = 0.40$, $D_{uD} = \frac{0.60 + 0.60 - 0.20}{2} = 0.50$.

3. **Bayesian heterozygous vs. reference likelihood ratio:**
   At a synthetic site with depth $D = 10$ reads, $k = 5$ alternate reads, $5$ reference reads, and uniform base error $\varepsilon = 0.01$ ($Q = 20$):

$$\begin{aligned}
\frac{P(\text{data} \mid G = RA)}{P(\text{data} \mid G = RR)}
&= \frac{(0.5)^{10}}{(0.99)^5 (0.01)^5}
= \frac{9.766 \times 10^{-4}}{0.9510 \times 10^{-10}}
= 1.027 \times 10^{7}.
\end{aligned}$$

Even with a conservative variant prior of $10^{-3}$, the posterior overwhelmingly favors the heterozygous genotype $RA$ over $RR$.

## Regimes, model breakdown and non-clinical scope

JC69 and Neighbor-Joining perform rapidly and reliably at moderate divergence ($p < 0.4$) with homogeneous base composition and no recombination. Phylogenetic inference breaks down under extreme mutational saturation ($p \to 0.75$), severe across-site rate heterogeneity (requiring discrete Gamma $+\Gamma$ models), horizontal gene transfer or recombination (where different genome segments have distinct genealogies, violating a single bifurcating tree), and long-branch attraction under parsimony. Likewise, naive diploid variant callers assume uniform error rates, $50/50$ allele balance, and uncontaminated diploid samples; somatic tumor mixtures, copy-number alterations, polyploidy, and low-complexity tandem repeats violate these assumptions and require specialized haplotype-assembly and matched-normal frameworks.

All sequences, distance matrices, and read-pileup allele counts in this module are synthetic-original instructional data. This package is strictly formative and non-clinical and must never be used for clinical germline/somatic variant pathogenicity interpretation, prenatal screening, or diagnostic genetic counseling.
