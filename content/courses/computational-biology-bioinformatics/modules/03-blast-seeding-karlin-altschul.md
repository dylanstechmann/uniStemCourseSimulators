# BLAST Heuristic Seeding & Karlin-Altschul E-Value Statistics

## Learning aims

Searching a single $1{,}000$-residue query protein against a database of $10^{10}$ residues via exact Smith-Waterman dynamic programming requires $10^{13}$ cell updates—far too slow for interactive exploration. The Basic Local Alignment Search Tool (BLAST) accelerates database search by orders of magnitude using a seed-and-extend heuristic, while grounding hit significance in the extreme-value statistics of Karlin and Altschul. In this module we derive seed-hit sensitivity and specificity trade-offs, ungapped Karlin-Altschul $E$-values and bit scores, effective search-space edge corrections, and the relationship between $E$-values and $p$-values.

## Seed-and-extend heuristic architecture

BLAST trades guaranteed DP optimality for near-linear search speed through three stages:

1. **Word seeding (indexing):** Decompose the query of length $m$ into overlapping $k$-mers (words of length $w$, typically $w = 11$ for nucleotide BLASTN or $w = 3$ for protein BLASTP). For protein searches, instead of requiring exact identity, BLAST compiles a *neighborhood* of all $w$-mers scoring at least a threshold $T$ against each query $w$-mer under the chosen substitution matrix (e.g., BLOSUM62). Decreasing $w$ or $T$ increases sensitivity to distant homologs while increasing the number of random seed hits and runtime.
2. **Two-hit ungapped extension:** Modern BLASTP requires *two* non-overlapping neighborhood hits on the same alignment diagonal within distance $A$ before triggering ungapped extension. Extension continues outward in both directions until the running score drops more than $X$ below the best score seen so far (the X-drop heuristic), producing a High-Scoring Segment Pair (HSP).
3. **Gapped alignment and statistical evaluation:** HSPs surpassing a triggering score undergo banded gapped dynamic programming around the seed diagonal, and final alignments are ranked by their statistical expectation value ($E$-value).

The probability of missing a true homologous ungapped region of length $L$ with per-position match identity $p$ can be analyzed cleanly for exact seeds of length $w$. Across $L - w + 1$ overlapping positions, a simplified non-overlapping block bound with $b = \lfloor L / w \rfloor$ disjoint blocks gives a lower bound on detection probability:

$$P(\text{at least one exact } w\text{-mer match}) \ge 1 - \left(1 - p^w\right)^{\lfloor L / w \rfloor}.$$

Spaced seeds (such as `111010010100110111` of weight $w = 11$ spanning span $18$) decorrelate overlapping seed failures and achieve higher sensitivity than contiguous $11$-mers at identical random false-hit rate $4^{-11}$.

## Derivation: Karlin-Altschul extreme-value statistics and bit scores

Consider comparing two independent random sequences of lengths $m$ and $n$ using a local substitution matrix $s(a, b)$ whose expected random score is negative ($E_R[s] < 0$) and which contains at least one positive entry. Karlin and Altschul proved that for large $m$ and $n$, the number of distinct ungapped local alignments achieving raw score at least $S$ follows an approximate Poisson distribution with mean $E$ (the **expectation value** or $E$-value):

$$\begin{aligned}
E &= K m' n' \exp(-\lambda S), \\
\text{where}\quad m' &= m - \ell_{\mathrm{edge}}, \qquad n' = n - N_{\mathrm{seq}} \ell_{\mathrm{edge}},
\end{aligned}$$

and $\lambda > 0$ is the unique positive root of the moment-generating equation

$$\sum_{a \in \Sigma} \sum_{b \in \Sigma} q_a q_b \exp\big(\lambda s(a, b)\big) = 1.$$

Here $K \in (0, 1)$ corrects for the correlation among overlapping alignments starting near the same cell (so clusters of nearby local hits are counted as one excursion), and $m', n'$ are the **effective query and database lengths** adjusted for edge effects $\ell_{\mathrm{edge}} \approx \ln(K m n) / H_{\mathrm{mat}}$, reflecting that a high-scoring alignment cannot begin too close to the boundary of a sequence.

Because raw score $S$ depends on the arbitrary scaling of the substitution matrix ($\lambda$ and $K$), BLAST converts $S$ into a standardized **bit score** $S'$:

$$\begin{aligned}
S' &= \frac{\lambda S - \ln K}{\ln 2}, \\
\lambda S - \ln K &= S' \ln 2 \implies K \exp(-\lambda S) = 2^{-S'}, \\
E &= m' n' \, 2^{-S'}.
\end{aligned}$$

This bit-score transformation is remarkably clean: every additional $1$ bit in $S'$ halves the $E$-value, and every additional $10$ bits divides $E$ by $2^{10} = 1{,}024$. Furthermore, $S'$ is invariant to database size—comparing two alignments' bit scores compares intrinsic sequence similarity directly, whereas $E$-value scales linearly with effective search space $m' n'$.

Because the count of random HSPs with score $\ge S$ is Poisson($E$), the **Karlin-Altschul $p$-value**—the probability of observing *at least one* random hit with score $\ge S$ by chance—is

$$\begin{aligned}
P(\text{count} \ge 1) &= 1 - P(\text{count} = 0) = 1 - \exp(-E).
\end{aligned}$$

For small $E$ (specifically $E \le 0.01$), Taylor expansion yields $1 - \exp(-E) = E - E^2/2 + \cdots \approx E$, so $E$-values and $p$-values agree to within $0.5\%$. For large $E$ (such as $E = 2.0$), $E$ can exceed $1$ because it is an expected *count* of random hits, whereas $p = 1 - \exp(-2.0) = 0.8647$ remains bounded in $[0, 1]$.

## Fully worked example

Suppose a synthetic protein query with effective length $m' = 250$ residues is searched against a synthetic sequence database of effective length $n' = 4.0 \times 10^{7}$ residues using Karlin-Altschul parameters $\lambda = 0.318$ and $K = 0.134$. An ungapped alignment returns raw score $S = 110$.

1. **Compute the standardized bit score $S'$:**

$$\begin{aligned}
S' &= \frac{0.318 \times 110 - \ln(0.134)}{\ln 2} \\
   &= \frac{34.9800 - (-2.0099)}{0.693147} \\
   &= \frac{36.9899}{0.693147} = 53.365\ \text{bits}.
\end{aligned}$$

2. **Compute the $E$-value and $p$-value:**

$$\begin{aligned}
m' n' &= 250 \times 4.0 \times 10^{7} = 1.0 \times 10^{10}, \\
E &= 1.0 \times 10^{10} \times 2^{-53.365} = 1.0 \times 10^{10} \times 8.59 \times 10^{-17} = 8.59 \times 10^{-7}.
\end{aligned}$$

Alternatively directly from raw score: $E = 0.134 \times 1.0 \times 10^{10} \times \exp(-0.318 \times 110) = 1.34 \times 10^{9} \times 6.42 \times 10^{-16} = 8.60 \times 10^{-7}$. Because $E \ll 0.01$, $p = 1 - \exp(-E) \approx 8.6 \times 10^{-7}$.

3. **Effect of quadrupling database size:**
   If the synthetic database grows $4$-fold to $n' = 1.6 \times 10^{8}$ while the same alignment is found, the bit score $S' = 53.37$ bits is **unchanged**, whereas the $E$-value quadruples to $E_{\mathrm{new}} = 4 \times 8.60 \times 10^{-7} = 3.44 \times 10^{-6}$. To recover the original $E$-value in a $4$-fold larger database, the alignment requires $\log_2(4) = 2$ additional bits of score.

4. **Non-overlapping seed detection bound:**
   For a $60$-bp conserved DNA segment with $p = 0.85$ per-base identity and exact word length $w = 10$ ($b = 60/10 = 6$ disjoint blocks), the probability of matching a single $10$-mer is $0.85^{10} = 0.1969$, so the disjoint-block lower bound on having at least one seed hit is $1 - (1 - 0.1969)^6 = 0.7315$ ($73.2\%$). Shortening $w$ to $6$ ($b = 10$ blocks) raises the single-word probability to $0.85^6 = 0.3771$ and the bound to $1 - (1 - 0.3771)^{10} = 0.9912$ ($99.1\%$), at the cost of a $4^{4} = 256$-fold increase in random seed hits.

## Regimes, model breakdown and non-clinical scope

Strict Karlin-Altschul theory holds mathematically for **ungapped** alignments of i.i.d. random sequences. For **gapped** alignments, empirical simulation (islands method) confirms that maximum scores still obey a Gumbel extreme-value distribution with empirically tabulated gapped $(\lambda_g, K_g)$ parameters—provided gap penalties are high enough to keep the search in the *logarithmic* regime rather than the *linear* phase where alignments grow without bound. The statistical assumptions break down in compositionally biased regions (coiled coils, tandem repeats), in very short queries where edge corrections dominate, and when multiple queries are searched without adjusting for the number of queries (a multiple-testing issue treated formally in Module 7). Additionally, because BLAST is heuristic, a true homolog lacking any qualifying neighborhood seed word will be missed completely (false negative), even if its exact Smith-Waterman score would have been significant.

All queries, database sizes, Karlin-Altschul examples, and alignment scores in this module are synthetic-original teaching constructs. This module is strictly formative and non-clinical and does not authorize pathogen identification, clinical metagenomics, or diagnostic homology reporting.
