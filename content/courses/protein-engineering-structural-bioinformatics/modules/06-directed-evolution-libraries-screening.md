# Directed-Evolution Combinatorial Libraries, Codon Degeneracy & Poisson Screening Coverage

## Learning aims

Even the smallest $100$-residue globular protein spans $20^{100} \approx 1.27 \times 10^{130}$ possible amino-acid sequences—a combinatorial space vastly larger than the number of atoms in the observable universe. Directed protein evolution navigates this sequence landscape iteratively by constructing focused combinatorial libraries and screening or selecting improved variants. Designing a library that is *actually* sampled by a given experimental throughput requires rigorous combinatorics and probability theory. In this module we compute exact variant-space explosion across $k$-site mutagenesis, evaluate degenerate codon schemes (`NNN`, `NNK`, `NDT`, `22c-trick`) for stop-codon truncation losses and amino-acid redundancy skew, derive the Patrick-Firth Poisson screening coverage equation ($F_{\mathrm{cov}} = 1 - \exp(-N/M)$), and calculate the harsh oversampling penalty required to capture rare single-codon amino-acid combinations.

## Combinatorial explosion and focused library design

For a polypeptide of length $L$ where $k$ distinct positions are mutated simultaneously to any of the $19$ non-wild-type canonical amino acids, the exact number of unique $k$-mutant protein variants is:

$$N_{\mathrm{var}}(L, k) = \binom{L}{k}\,19^k = \frac{L!}{k!\,(L - k)!}\,19^k.$$

Check how violently $N_{\mathrm{var}}$ grows for a modest $L = 100$-residue synthetic enzyme domain:
- Single mutants ($k = 1$): $100 \times 19 = 1{,}900$ variants (easily covered completely in a small plate screen!).
- Double mutants ($k = 2$): $\binom{100}{2} \times 19^2 = 4{,}950 \times 361 = 1{,}786{,}950$ variants (far beyond $96$-well plate screening, requiring microfluidics or display selection!).
- Triple mutants ($k = 3$): $\binom{100}{3} \times 19^3 = 161{,}700 \times 6{,}859 = 1.109 \times 10^{9}$ variants (already exceeding standard bacterial transformation limits!).

This combinatorial explosion explains the core principle of semi-rational protein engineering (CASTing / ISM): rather than mutagenizing the entire protein blindly, structural bioinformatics and coevolution identify $2$ to $4$ high-leverage active-site or interface positions at a time, compressing library size into a screenable window while still capturing local pairwise epistasis!

## Derivation: Degenerate codons, stop-codon attrition, and Patrick-Firth Poisson coverage

### 1. Degenerate codon schemes and full-length stop-free yield

When saturating $m$ chosen sites at the DNA level, the genetic code's unequal degeneracy (leucine, serine, and arginine carry $6$ codons each, whereas methionine and tryptophan carry only $1$ codon each) introduces both **premature stop codons** and **sampling skew**:
- **`NNN`** ($N \in \{\mathrm{A,C,G,T}\}$): $D = 4^3 = 64$ codons per site, including $3$ stop codons ($p_{\mathrm{stop}} = 3/64 = 4.6875\%$) and a $6:1$ codon-frequency ratio between the most and least abundant amino acids.
- **`NNK` / `NNS`** ($K \in \{\mathrm{G,T}\}$, $S \in \{\mathrm{C,G}\}$): $D = 4 \times 4 \times 2 = 32$ codons per site, encoding all $20$ amino acids with only $1$ amber stop codon (`TAG`, $p_{\mathrm{stop}} = 1/32 = 3.125\%$) and reducing max-to-min codon skew from $6:1$ to $3:1$.
- **`NDT`** ($D \in \{\mathrm{A,G,T}\}$): $D = 4 \times 3 \times 1 = 12$ codons encoding $12$ balanced, chemically diverse amino acids (polar, nonpolar, charged, aromatic) with **zero stop codons** ($p_{\mathrm{stop}} = 0$) and $1:1$ uniform stoichiometry!
- **`22c-trick`** (mixed `NDT` + `VHG` + `TGG` primers): $D = 22$ codons encoding all $20$ amino acids with **zero stop codons** and nearly uniform representation ($2:1$ maximum skew for Val/Leu).

Across $m$ independently saturated sites using a codon scheme with DNA degeneracy $D$ and single-site stop-codon probability $p_{\mathrm{stop}}$, the total DNA library size $M_{\mathrm{DNA}}$ and the fraction of full-length (stop-free) protein-coding sequences $f_{\mathrm{no\text{-}stop}}$ are:

$$\begin{aligned}
M_{\mathrm{DNA}} &= D^m, \\
f_{\mathrm{no\text{-}stop}} &= (1 - p_{\mathrm{stop}})^m.
\end{aligned}$$

Notice how rapidly stop-codon attrition compounds across multi-site libraries: saturating $m = 4$ sites with `NNN` wastes $1 - (61/64)^4 = 17.5\%$ of all clones as truncated fragments, and saturating $m = 10$ sites with `NNN` discards $38.1\%$! Meanwhile, comparing `NNN` against `NNK` across $m$ sites inflates DNA library size by $(64/32)^m = 2^m$ ($8$-fold larger at $m = 3$ sites, $16$-fold larger at $m = 4$ sites) without adding a single new amino acid!

### 2. Patrick-Firth Poisson screening coverage for uniform libraries

Suppose a combinatorial library contains $M$ equally probable distinct variants (uniform frequency $p_i = 1/M$ for every $i = 1, \dots, M$), and we screen $N$ clones independently with replacement. The probability that any single specific variant $i$ is **missed** in all $N$ draws is:

$$P(\text{miss } i) = \left(1 - \frac{1}{M}\right)^N \approx \exp\!\left(-\frac{N}{M}\right) \quad \text{for } M \gg 1.$$

By linearity of expectation, the expected fraction of unique library variants sampled at least once—the **library coverage $F_{\mathrm{cov}}$**—is:

$$\begin{aligned}
F_{\mathrm{cov}} &= 1 - \exp\!\left(-\frac{N}{M}\right), \\
N_{\mathrm{req}}(F_{\mathrm{cov}}) &= -M \ln(1 - F_{\mathrm{cov}}).
\end{aligned}$$

Evaluate the famous screening benchmarks immediately:
- Screening $N = 1\,M$ clones covers only $1 - e^{-1} = 63.21\%$ of variants (nearly $37\%$ of the library is never seen because of duplicate draws!).
- Screening $N = 3\,M$ clones achieves $1 - e^{-3} = 95.02\%$ coverage (the classic "$3\times$ oversampling" rule).
- Screening $N = 4.605\,M$ clones achieves $99.00\%$ coverage; $N = 5\,M$ achieves $1 - e^{-5} = 99.33\%$ coverage.

### 3. Rare-variant oversampling under codon redundancy bias

For non-uniform libraries such as `NNK`, expected average coverage $F_{\mathrm{cov}} = \frac{1}{M}\sum_i (1 - e^{-N p_i})$ conceals a severe tail bottleneck! Suppose the desired beneficial variant happens to combine rare single-codon residues (such as Trp and Met) across $m$ sites in an `NNK` library. Its exact probability per clone is $p_{\min} = (1/32)^m$. Capturing this rarest specific variant with probability at least $P_{\mathrm{target}}$ requires:

$$\begin{aligned}
1 - (1 - p_{\min})^N \ge P_{\mathrm{target}} \implies N_{\mathrm{rarest}} \approx -\frac{\ln(1 - P_{\mathrm{target}})}{p_{\min}}.
\end{aligned}$$

At $m = 2$ `NNK` sites, there are only $20^2 = 400$ distinct protein sequences, yet $p_{\min} = 1/1{,}024$—so reaching $95\%$ probability of seeing the rarest double mutant requires $N_{\mathrm{rarest}} = 1{,}024 \ln(20) = 3{,}068$ clones, which is $7.67\times$ the protein library size ($400$) rather than $3\times$! Using the `22c-trick` ($p_{\min} = 1/22^2 = 1/484$) cuts the screening burden for that identical rarest variant by more than half ($1{,}450$ clones).

## Fully worked example

Design a strictly computational combinatorial screening plan for a benign $100$-residue synthetic model reporter enzyme (`SynEst-1`):

1. **Full double-mutant sequence space ($L = 100, k = 2$):**

$$\begin{aligned}
N_{\mathrm{var}}(100, 2) &= \frac{100 \times 99}{2} \times 19^2 = 4{,}950 \times 361 = 1{,}786{,}950\ \text{unique double-mutant proteins}.
\end{aligned}$$

2. **Uniform Poisson screening coverage for a focused library ($M = 1{,}000$):**
   Screening $N = 3{,}000$ independent clones ($N/M = 3.0$) covers:

$$\begin{aligned}
F_{\mathrm{cov}}(3.0) &= 1 - \exp(-3.0) = 1 - 0.049787 = 0.95021 \quad (95.02\%).
\end{aligned}$$

   Increasing screening throughput to $N = 5{,}000$ clones ($N/M = 5.0$) raises expected coverage to $1 - \exp(-5.0) = 1 - 0.006738 = 0.99326$ ($99.33\%$)—cutting the missed fraction from $4.98\%$ down to $0.67\%$!

3. **Stop-free full-length yield across $m = 4$ `NNK` sites:**
   With $p_{\mathrm{stop}} = 1/32$ per site:

$$\begin{aligned}
f_{\mathrm{no\text{-}stop}} &= \left(\frac{31}{32}\right)^4 = (0.96875)^4 = 0.88074 \quad (88.07\%).
\end{aligned}$$

   Thus $11.93\%$ of transformants carry at least one premature amber stop codon.

4. **Capturing the rarest two-site `NNK` variant at $95\%$ probability and comparing `NNN` vs. `NNK`:**
   With $p_{\min} = (1/32)^2 = 1/1{,}024$:

$$\begin{aligned}
N_{\mathrm{rarest}} &= -1{,}024 \ln(1 - 0.95) = 1{,}024 \times 2.99573 = 3{,}067.6 \approx 3{,}068\ \text{clones}.
\end{aligned}$$

   Comparing a $3$-site `NNN` library ($64^3 = 262{,}144$ DNA variants) against a $3$-site `NNK` library ($32^3 = 32{,}768$ DNA variants) yields an exact library-size inflation factor of $64^3 / 32^3 = 2^3 = 8.0$-fold.

## Regimes, model breakdown and biosafety/non-clinical scope

The Patrick-Firth Poisson model assumes independent, unbiased sampling from the theoretical codon distribution and identical cellular growth rates across all library clones. In practice, three experimental biases shrink *effective* library diversity well below nominal transformant counts:
- **Wild-type template carryover and oligonucleotide synthesis skew:** Incomplete digestion of parental template or uneven nucleotide phosphoramidite coupling during degenerate primer synthesis can cause $20\%$–$50\%$ of clones to be wild-type or base-biased, inflating required screening depth substantially.
- **Growth-rate bias during library outgrowth:** Variants that fold poorly or burden host translation divide more slowly during outgrowth prior to screening, causing neutral or inactive clones to outcompete active mutants before the assay even runs.
- **Assay false-positive / noise floor:** In high-throughput screens, measurement CV ($\sigma_{\mathrm{assay}}$) limits detection of modest single-step gains ($1.2\times$–$1.5\times$); false-positive screening hits always require secondary purified-protein validation.

All combinatorial library sizes, codon tables, and coverage models in this module are strictly benign `synthetic-original` mathematical exercises on abstract teaching enzymes. This package is unreviewed, formative-only, non-clinical, and non-GMP; it contains zero wet-lab mutagenesis, PCR, cloning, or transformation recipes, and strictly excludes any pathogen, toxin, or gain-of-function protein evolution.
