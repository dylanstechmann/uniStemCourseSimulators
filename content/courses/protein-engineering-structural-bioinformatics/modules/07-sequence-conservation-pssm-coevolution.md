# Sequence Conservation, Position-Specific Scoring Matrices (PSSMs) & Residue Coevolution

## Learning aims

Homologous protein families recorded across evolutionary time encode an extraordinary natural mutagenesis experiment: millions of years of purifying selection have preserved residues essential for folding stability and active-site geometry while permitting correlated compensatory substitutions across physically contacting pairs. Quantitative sequence analysis extracts this structural and functional information directly from a multiple sequence alignment (MSA) before a single structure is solved. In this module we derive Shannon column entropy and sequence-logo information content, construct pseudocount-regularized Position-Specific Scoring Matrices (PSSMs), derive pairwise Mutual Information ($\mathrm{MI}_{ij}$) and the Average Product Correction ($\mathrm{APC}_{ij}$) for phylogenetic background removal, introduce global Potts / Direct Coupling Analysis (DCA) models separating direct 3D spatial contacts from indirect transitive chains, and quantify effective alignment depth ($N_{\mathrm{eff}}$).

## Multiple sequence alignments and phylogenetic sequence reweighting

Suppose we assemble a multiple sequence alignment of $M$ homologous sequences of aligned length $L$, denoted $\sigma^{(m)} = (\sigma_1^{(m)}, \dots, \sigma_L^{(m)})$ for $m = 1, \dots, M$, over the $20$ canonical amino acids (plus gap state). Treating all $M$ rows as independent identically distributed draws from the family fitness landscape is nearly always wrong: public sequence databases over-represent heavily sequenced model clades! If $4{,}900$ of $5{,}000$ aligned sequences share $> 95\%$ identity, raw column counts reflect sampling bias rather than genuine evolutionary exploration.

To correct for phylogenetic redundancy, each sequence $m$ is assigned an inverse-cluster weight $w_m = 1 / m_m$, where $m_m$ counts how many sequences in the MSA share sequence identity above a clustering threshold (commonly $80\%$) with sequence $m$. The **effective alignment depth** $N_{\mathrm{eff}}$ is the sum of weights:

$$N_{\mathrm{eff}} = \sum_{m=1}^{M} w_m = \sum_{m=1}^{M} \frac{1}{m_m}.$$

A family with $M = 5{,}000$ near-identical sequences might have $N_{\mathrm{eff}} \approx 12$—far too shallow for reliable residue-pair coevolution—whereas $M = 800$ diverse homologs at $40\%$–$60\%$ pairwise identity yield $N_{\mathrm{eff}} \approx 750$, providing sharp coevolutionary contact resolution!

## Derivation: Shannon conservation, PSSM log-odds, MI-APC, and Potts direct couplings

### 1. Site conservation via Shannon entropy and information content

From weighted single-site amino-acid frequencies $p_i(a)$ at column $i$ ($\sum_{a=1}^{20} p_i(a) = 1$), the **Shannon entropy** $H_i$ (in bits) quantifies positional variability, and the **information content** $I_i$ (vertical height of a sequence logo column) measures deviation from a uniform $20$-amino-acid distribution ($\log_2(20) = 4.32193$ bits):

$$\begin{aligned}
H_i &= -\sum_{a=1}^{20} p_i(a)\log_2 p_i(a), \\
I_i &= \log_2(20) - H_i \approx 4.3219 - H_i.
\end{aligned}$$

Check the extremes:
- A strictly invariant catalytic residue ($p_i(a^*) = 1$, all others $0$) has $H_i = 0$ bits and maximal information content $I_i = 4.322$ bits.
- A position accepting $4$ equally frequent hydrophobic residues ($p_i = 0.25$ each) has $H_i = -4(0.25\log_2 0.25) = 2.000$ bits and $I_i = 2.322$ bits.
- A completely unconstrained loop position accepting all $20$ amino acids uniformly ($p_i = 1/20$) has $H_i = 4.322$ bits and $I_i = 0$ bits.

### 2. Pseudocount-regularized Position-Specific Scoring Matrices (PSSMs)

In finite alignments ($N$ effective observations at column $i$), an amino acid absent from the MSA has empirical frequency $n_i(a)/N = 0$, which would yield $-\infty$ log-odds! Adding Dirichlet/Laplace **pseudocounts** $\alpha > 0$ weighted by background proteome frequency $q(a)$ yields a regularized posterior probability $p_i(a)$ and log-odds PSSM entry $S_i(a)$ (in bits):

$$\begin{aligned}
p_i(a) &= \frac{n_i(a) + \alpha\,q(a)}{N + \alpha}, \\
S_i(a) &= \log_2\!\left(\frac{p_i(a)}{q(a)}\right).
\end{aligned}$$

Positive log-odds ($S_i(a) > 0$) indicate amino acid $a$ is enriched above random proteome expectation at position $i$ (frequently correlating with stabilizing **consensus mutations** in thermostability engineering!), whereas strongly negative log-odds ($S_i(a) \ll 0$) flag deleterious substitutions selected against across evolution.

### 3. Pairwise Mutual Information and Average Product Correction (APC)

Single-site PSSMs treat all columns independently and therefore miss epistatic pairs (such as a conserved buried salt bridge where $\text{Asp}_i\text{–Lys}_j$ and $\text{Lys}_i\text{–Asp}_j$ both preserve folding stability while single-charge reversals fail!). Pairwise **Mutual Information** ($\mathrm{MI}_{ij}$, in bits) measures statistical dependence between columns $i$ and $j$ from their joint frequency table $p_{ij}(a, b)$:

$$\begin{aligned}
\mathrm{MI}_{ij} &= \sum_{a=1}^{20}\sum_{b=1}^{20} p_{ij}(a, b)\,\log_2\!\left(\frac{p_{ij}(a, b)}{p_i(a)\,p_j(b)}\right) = H_i + H_j - H_{ij} \ge 0.
\end{aligned}$$

Unfortunately, raw $\mathrm{MI}_{ij}$ is heavily contaminated by shared phylogenetic ancestry and column entropy: two high-entropy columns that drifted together along a deep phylogenetic branch display inflated $\mathrm{MI}_{ij}$ even when separated by $3.0\ \mathrm{nm}$ in 3D space! Dunn, Wahl, and Gloor's **Average Product Correction (APC)** estimates each pair's background phylogenetic/entropic baseline from the product of row-mean MI values divided by the global alignment mean $\overline{\mathrm{MI}}$:

$$\begin{aligned}
\mathrm{APC}_{ij} &= \frac{\overline{\mathrm{MI}}_i\,\overline{\mathrm{MI}}_j}{\overline{\mathrm{MI}}}, \\
\mathrm{MI}^{\mathrm{APC}}_{ij} &= \mathrm{MI}_{ij} - \mathrm{APC}_{ij}.
\end{aligned}$$

### 4. Global Potts models / Direct Coupling Analysis (DCA)

Even after APC background subtraction, local pairwise MI suffers from **transitive correlation confounding**: if residue $A$ directly contacts $B$ and $B$ directly contacts $C$ ($A \leftrightarrow B \leftrightarrow C$), mutations in $A$ induce correlated compensatory shifts in $B$, which in turn shift $C$, generating a strong false-positive $\mathrm{MI}_{AC} > 0$ even though $A$ and $C$ never touch in 3D!

**Direct Coupling Analysis (DCA)** resolves transitive chains by fitting a global maximum-entropy **Potts statistical-physics model** simultaneously over all $L$ positions:

$$\begin{aligned}
P(\sigma_1, \dots, \sigma_L) &= \frac{1}{Z}\,\exp\!\big(-E(\sigma)\big), \\
E(\sigma) &= -\sum_{i=1}^{L} h_i(\sigma_i) - \sum_{1 \le i < j \le L} J_{ij}(\sigma_i, \sigma_j).
\end{aligned}$$

Here $h_i(\sigma_i)$ are local single-site fields and $J_{ij}(\sigma_i, \sigma_j)$ are **direct pairwise couplings** (analogous to precision-matrix entries $\Sigma^{-1}$ rather than marginal covariance $\Sigma$ in Gaussian statistics!). In the chain $A \leftrightarrow B \leftrightarrow C$, the Potts model assigns large couplings $J_{AB}$ and $J_{BC}$ while driving the indirect coupling $J_{AC} \to 0$, turning MSA coevolution into high-precision 3D distance restraints and zero-shot mutational effect predictors ($\Delta E = E(\sigma_{\mathrm{mut}}) - E(\sigma_{\mathrm{wt}})$)!

## Fully worked example

Analyze a synthetic multiple sequence alignment of benign model esterase homologs (`SynEst-Family`):

1. **PSSM log-odds score (base and variant):**
   At conserved pocket position $i = 42$, amino acid $a$ appears with smoothed frequency $p_i(a) = 0.40$ against background proteome frequency $q(a) = 0.05$:

$$\begin{aligned}
S_i(a) &= \log_2\!\left(\frac{0.40}{0.05}\right) = \log_2(8.0) = +3.00\ \text{bits}.
\end{aligned}$$

   (At a less enriched position with $p_i(a) = 0.32$ and $q(a) = 0.08$, the score is $\log_2(4.0) = +2.00\ \text{bits}$.)

2. **Pseudocount smoothing for a shallow alignment ($N = 20$ effective sequences):**
   Suppose amino acid $a$ (background $q(a) = 0.05$) is observed $n_i(a) = 15$ times out of $N = 20$ sequences, with pseudocount weight $\alpha = 5.0$:

$$\begin{aligned}
p_i(a) &= \frac{15 + 5.0 \times 0.05}{20 + 5.0} = \frac{15.25}{25.0} = 0.6100.
\end{aligned}$$

   Notice how pseudocount regularization pulls the raw empirical estimate ($15/20 = 0.75$) modestly toward the background prior while preventing zero-count singularities for unobserved residues.

3. **Shannon entropy and information content:**
   A buried core position restricted equally to four hydrophobic residues ($\text{Val, Leu, Ile, Met}$, $p = 0.25$ each) has:

$$\begin{aligned}
H_i &= -4 \times (0.25 \log_2 0.25) = -4 \times (0.25 \times (-2.0)) = 2.000\ \text{bits}, \\
I_i &= \log_2(20) - 2.000 = 4.3219 - 2.000 = 2.322\ \text{bits}.
\end{aligned}$$

4. **Pairwise Mutual Information and APC correction for a charge-swap salt bridge:**
   Consider a two-state coevolving pair $(i, j)$ populated by $\text{D}$ and $\text{K}$ with joint probabilities $p(\mathrm{D,K}) = 0.45$, $p(\mathrm{K,D}) = 0.45$, $p(\mathrm{D,D}) = 0.05$, and $p(\mathrm{K,K}) = 0.05$ (uniform marginals $p_i(\mathrm{D}) = p_i(\mathrm{K}) = p_j(\mathrm{D}) = p_j(\mathrm{K}) = 0.50$, so $p_i p_j = 0.25$ for every cell):

$$\begin{aligned}
\mathrm{MI}_{ij} &= 2\big[0.45 \log_2(0.45 / 0.25)\big] + 2\big[0.05 \log_2(0.05 / 0.25)\big] \\
&= 0.90 \log_2(1.80) + 0.10 \log_2(0.20) \\
&= 0.90(0.84800) + 0.10(-2.32193) = 0.76320 - 0.23219 = 0.5310\ \text{bits}.
\end{aligned}$$

   Separately, for an MSA pair with raw $\mathrm{MI}_{ij} = 0.420$ bits, column means $\overline{\mathrm{MI}}_i = 0.180$ and $\overline{\mathrm{MI}}_j = 0.150$, and global mean $\overline{\mathrm{MI}} = 0.100$:

$$\begin{aligned}
\mathrm{APC}_{ij} &= \frac{0.180 \times 0.150}{0.100} = 0.270\ \text{bits}, \\
\mathrm{MI}^{\mathrm{APC}}_{ij} &= 0.420 - 0.270 = 0.150\ \text{bits}.
\end{aligned}$$

   Subtracting the $0.270$-bit phylogenetic baseline strips away nearly two-thirds of the raw correlation!

## Regimes, model breakdown and biosafety/non-clinical scope

Evolutionary sequence models excel for ancient, deeply sampled globular protein families ($N_{\mathrm{eff}} \gtrsim 5 L$) undergoing purifying selection on a conserved fold. They break down sharply in four regimes:
- **Orphan, de novo, or shallow families ($N_{\mathrm{eff}} \ll L$):** With too few diverse homologs, both PSSMs and Potts couplings overfit finite-sample noise and fail to resolve 3D contacts; protein language models partially amortize this via cross-family pretraining, yet still lose resolution on truly novel synthetic scaffolds.
- **Non-native engineering objectives:** Evolution optimized natural organismal fitness (which may include moderate instability for regulated turnover or natural substrate specificity), NOT industrial heat stability at $350\ \mathrm{K}$ or binding to an unnatural synthetic tag; consensus mutations sometimes *lower* catalytic activity if natural enzymes sacrificed stability for active-site flexibility.
- **Paralogous subfamily mixing:** Merging functionally diverged paralogs into a single MSA produces spurious coevolution couplings driven by lineage-specific specificity splits rather than intra-chain 3D contacts.
- **Homooligomeric and multi-state contacts:** Strong $J_{ij}$ couplings can reflect inter-chain dimer interfaces or alternative conformational states rather than a single static monomer fold.

All sequence tables, entropy calculations, and coevolutionary matrices in this module are strictly benign `synthetic-original` teaching exercises. This package is unreviewed, formative-only, non-clinical, and non-GMP; it excludes any pathogen surveillance, antigenic-escape, or hazardous protein design workflows.
