# Biological Sequence Representations & Log-Odds Substitution Matrices

## Learning aims

Biological sequences encode hereditary and functional information over discrete alphabets—four nucleotides $\{A, C, G, T\}$ for DNA (with $U$ replacing $T$ in RNA) and twenty canonical amino acids for proteins. Computational biology begins by transforming these discrete strings into probabilistic objects whose similarity, evolutionary divergence, and information content can be quantified rigorously. In this module we formalize sequence composition, reverse-complement symmetries, Shannon entropy and Kullback-Leibler divergence, and the log-odds statistical mechanics underlying Point Accepted Mutation (PAM) and Blocks Substitution Matrix (BLOSUM) scoring tables.

## Discrete sequence alphabets and composition statistics

A DNA sequence of length $L$ is a string $x = x_1 x_2 \cdots x_L \in \Sigma_{\mathrm{DNA}}^L$. Because double-stranded DNA is antiparallel and Watson-Crick complementary ($A \leftrightarrow T$, $C \leftrightarrow G$), any genomic interval possesses a reverse complement $\bar{x}$ defined by $\bar{x}_i = c(x_{L+1-i})$, where $c(\cdot)$ maps each nucleotide to its complement. Sequence storage and search pipelines must track strand orientation explicitly because a regulatory motif or open reading frame (ORF) can reside on either strand.

At the single-symbol level, composition is summarized by background letter frequencies $q_a = n_a / L$ for $a \in \Sigma$, where $\sum_{a \in \Sigma} q_a = 1$. For DNA, GC content is $f_{\mathrm{GC}} = q_G + q_C$. Chargaff's second parity rule approximates $q_A \approx q_T$ and $q_C \approx q_G$ along long single-stranded chromosomes, yet local GC islands, CpG dinucleotide depletion in vertebrate genomes, and codon usage bias strongly violate independent identically distributed (i.i.d.) nucleotide models. Dinucleotide odds ratios quantify first-order compositional bias:

$$\rho_{ab} = \frac{p_{ab}}{q_a q_b},$$

where $p_{ab}$ is the observed frequency of adjacent pair $ab$. Values $\rho_{\mathrm{CG}} \ll 1$ reflect evolutionary cytosine methylation and deamination rather than random sampling noise.

To measure sequence complexity or positional conservation across an aligned motif column, we use Shannon entropy $H$ (in bits, base 2) and position-specific information content $I$:

$$\begin{aligned}
H(p) &= -\sum_{a \in \Sigma} p_a \log_2 p_a, \\
I(p \,\|\, q) &= D_{\mathrm{KL}}(p \,\|\, q) = \sum_{a \in \Sigma} p_a \log_2 \!\left(\frac{p_a}{q_a}\right).
\end{aligned}$$

When the background distribution is uniform over four DNA bases ($q_a = 0.25$), $I = 2 - H(p)$ bits; a completely conserved column has $H = 0$ and $I = 2$ bits, whereas a completely uninformative uniform column has $H = 2$ and $I = 0$ bits.

## Evolutionary models: PAM versus BLOSUM substitution scoring

Comparing two sequences requires a principled way to score an aligned residue pair $(a, b)$. Simple identity scoring ($+1$ for match, $-1$ for mismatch) ignores biophysics: replacing isoleucine with valine preserves hydrophobicity and side-chain volume far better than replacing tryptophan with glycine. Log-odds substitution matrices solve this by comparing two competing generative hypotheses for an aligned pair $(a, b)$:

- **Homology model $M$:** residues $a$ and $b$ descended from a common ancestral residue and co-occur with target joint probability $p_{ab}$.
- **Random-chance (null) model $R$:** residues $a$ and $b$ were drawn independently from background frequencies with joint probability $q_a q_b$.

The two classical protein matrix families construct $p_{ab}$ differently:

1. **PAM (Dayhoff Markov extrapolation):** Count accepted point mutations between very closely related protein sequences ($\ge 85\%$ identity) to construct a one-step transition matrix $M^{(1)}$ representing $1$ accepted point mutation per $100$ residues (1 PAM). Higher evolutionary distances $k$ PAM are extrapolated by matrix exponentiation, $M^{(k)} = (M^{(1)})^k$, yielding joint probability $p_{ab}^{(k)} = q_a M_{ab}^{(k)}$. Thus **higher PAM numbers** (for example, PAM250) represent **more distant** evolutionary homologs.
2. **BLOSUM (Henikoff ungapped block clustering):** Start from conserved ungapped protein alignment blocks, cluster sequences sharing at least $X\%$ identity to reduce sampling redundancy, and count empirical pair frequencies directly across clusters without Markov extrapolation. Thus **lower BLOSUM numbers** (for example, BLOSUM45) pool more divergent blocks and represent **more distant** homologs, whereas BLOSUM62 and BLOSUM80 target moderate and close similarity respectively.

## Derivation: log-odds scoring and relative entropy of a substitution matrix

Consider an ungapped alignment of length $L$ between two sequences $x = x_1 \cdots x_L$ and $y = y_1 \cdots y_L$. Under the independent-site homology model $M$ and null model $R$, the likelihood ratio across all $L$ columns factorizes as a product:

$$\begin{aligned}
\frac{P(x, y \mid M)}{P(x, y \mid R)}
&= \prod_{i=1}^{L} \frac{p_{x_i y_i}}{q_{x_i} q_{y_i}} \\
\log_2 \frac{P(x, y \mid M)}{P(x, y \mid R)}
&= \sum_{i=1}^{L} \log_2 \!\left(\frac{p_{x_i y_i}}{q_{x_i} q_{y_i}}\right).
\end{aligned}$$

Introducing a scaling factor $\lambda_s$ (for BLOSUM62, entries are scaled in half-bits by setting $\lambda_s = 2$ and rounding to the nearest integer), each matrix entry is defined by

$$\begin{aligned}
s(a, b) &= \mathrm{round}\!\left(\lambda_s \log_2 \frac{p_{ab}}{q_a q_b}\right), \\
\text{in half-bit units:}\quad s_{1/2}(a, b) &= \mathrm{round}\!\left(2 \log_2 \frac{p_{ab}}{q_a q_b}\right).
\end{aligned}$$

Two mathematical properties govern whether a substitution matrix is valid for local alignment (developed in Module 3). First, the **expected score of a random pair** must be strictly negative so random alignments do not drift upward linearly with sequence length:

$$E_R[s] = \sum_{a \in \Sigma} \sum_{b \in \Sigma} q_a q_b \, s(a, b) < 0.$$

Second, the **relative entropy** $H_{\mathrm{mat}}$ of the matrix equals the expected score per aligned position between true target homologs (in bits when unscaled):

$$H_{\mathrm{mat}} = \sum_{a \in \Sigma} \sum_{b \in \Sigma} p_{ab} \log_2 \!\left(\frac{p_{ab}}{q_a q_b}\right) > 0.$$

Because $D_{\mathrm{KL}}(p \,\|\, q \otimes q) \ge 0$ by Gibbs' inequality, true homologous columns have positive expected score while random pairs have negative expected score. The inverse of $H_{\mathrm{mat}}$ sets the minimum alignment length needed to distinguish a true homolog from random background at a given database size: a matrix with smaller $H_{\mathrm{mat}}$ (such as BLOSUM45) needs longer alignments to reach statistical significance than a high-entropy matrix (such as BLOSUM80), even though it tolerates more divergence per site.

## Fully worked example

Suppose a synthetic protein alignment block reports background frequencies $q_W = 0.015$ for tryptophan and $q_Y = 0.032$ for tyrosine, with homologous target co-occurrence probability $p_{WW} = 0.0090$ for aligned tryptophan self-pairs and $p_{WY} = 0.00192$ for tryptophan-tyrosine pairs.

1. **Unscaled log-odds score (in bits) for $(W, W)$:**

$$\begin{aligned}
\frac{p_{WW}}{q_W^2} &= \frac{0.0090}{(0.015)^2} = \frac{0.0090}{0.000225} = 40.0, \\
s_{\mathrm{bits}}(W, W) &= \log_2(40.0) = 5.3219\ \text{bits}.
\end{aligned}$$

In half-bit integer scaling ($\lambda_s = 2$), $2 \times 5.3219 = 10.6439$, which rounds to $+11$ half-bits. Notice why rare, structurally constrained residues like tryptophan receive the largest diagonal scores in BLOSUM62: observing two aligned tryptophans is $40$ times more probable under homology than under random pairing because $q_W^2$ is tiny.

2. **Unscaled and half-bit score for $(W, Y)$:**

$$\begin{aligned}
\frac{p_{WY}}{q_W q_Y} &= \frac{0.00192}{0.015 \times 0.032} = \frac{0.00192}{0.000480} = 4.0, \\
s_{\mathrm{bits}}(W, Y) &= \log_2(4.0) = 2.0000\ \text{bits}, \\
s_{1/2}(W, Y) &= \mathrm{round}(2 \times 2.0000) = +4\ \text{half-bits}.
\end{aligned}$$

3. **Motif column information content:** Consider a synthetic transcription-factor binding column with DNA nucleotide counts $[16, 2, 1, 1]$ across $20$ sites ($p = [0.80, 0.10, 0.05, 0.05]$) against uniform background $q = [0.25, 0.25, 0.25, 0.25]$. Its Shannon entropy is

$$\begin{aligned}
H(p) &= -\left(0.80 \log_2 0.80 + 0.10 \log_2 0.10 + 2 \times 0.05 \log_2 0.05\right) \\
     &= -\left(-0.2575 - 0.3322 - 0.4322\right) = 1.0219\ \text{bits}, \\
I(p \,\|\, q) &= 2.0000 - 1.0219 = 0.9781\ \text{bits}.
\end{aligned}$$

Thus the column provides nearly one bit of sequence specificity—equivalent to reducing the four-base uncertainty by roughly a factor of two.

## Regimes, model breakdown and non-clinical scope

Log-odds substitution matrices assume site-to-site independence, stationary background amino-acid composition, and reversible symmetric substitution rates. These assumptions break down in low-complexity repeats (such as polyglutamine tracts or coiled coils), transmembrane helices with strongly hydrophobic compositions, and non-stationary lineages with extreme AT or GC mutational skew. Applying a standard BLOSUM62 matrix to a compositionally biased low-complexity sequence inflates apparent similarity scores unless composition-based statistics or low-complexity masking is enabled. Furthermore, PAM extrapolations assume a time-homogeneous Markov chain across all sites, ignoring rate heterogeneity between buried protein cores and solvent-exposed loops.

All sequence counts, substitution probabilities, and motif columns in this module are synthetic-original instructional constructs designed to build quantitative fluency in probabilistic sequence scoring. They are strictly formative and non-clinical, and must not be used for clinical variant pathogenicity classification, diagnostic sequence interpretation, or therapeutic target validation.
