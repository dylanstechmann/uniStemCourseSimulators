# Global & Local Dynamic Programming: Needleman-Wunsch, Smith-Waterman & Affine Gaps

## Learning aims

Pairwise sequence alignment seeks an optimal correspondence between two biological sequences $x = x_1 \cdots x_m$ and $y = y_1 \cdots y_n$ allowing matches, mismatches, and insertions or deletions (indels). Enumerating all possible alignments grows exponentially as $\binom{m+n}{m} \sim 4^n / \sqrt{\pi n}$ for equal lengths, making brute force impossible even for short genes. Dynamic programming (DP) exploits optimal substructure—every prefix of an optimal alignment is itself an optimal alignment of those prefixes—to compute the exact global or local optimum in polynomial $O(mn)$ time. This module derives Needleman-Wunsch global alignment, Smith-Waterman local alignment, Gotoh three-state affine-gap recurrences, and linear-space divide-and-conquer alignment.

## Global alignment (Needleman-Wunsch) and linear gap penalties

In **global alignment**, every residue of $x$ and $y$ must participate from position $1$ through the end of both sequences. Let $F(i, j)$ denote the optimal score of aligning prefix $x_1 \cdots x_i$ with prefix $y_1 \cdots y_j$ under a substitution score $s(a, b)$ and a linear gap penalty $d > 0$ (scoring $-d$ per inserted or deleted symbol). Boundary conditions initialize aligning a prefix against an empty string:

$$\begin{aligned}
F(0, 0) &= 0, \\
F(i, 0) &= -i d \quad (1 \le i \le m), \\
F(0, j) &= -j d \quad (1 \le j \le n).
\end{aligned}$$

The interior recurrence considers the three mutually exclusive ways the alignment can end at cell $(i, j)$: aligning $x_i$ with $y_j$, aligning $x_i$ with a gap, or aligning a gap with $y_j$:

$$F(i, j) = \max \begin{cases}
F(i-1, j-1) + s(x_i, y_j), & \text{(match / mismatch)} \\
F(i-1, j) - d, & \text{(gap in } y \text{)} \\
F(i, j-1) - d. & \text{(gap in } x \text{)}
\end{cases}$$

Once the $(m+1) \times (n+1)$ DP table is filled, $F(m, n)$ gives the optimal global score, and backtracking pointers from $(m, n)$ to $(0, 0)$ reconstruct an optimal alignment (multiple tied optimal alignments may exist whenever two branches achieve the same maximum).

## Local alignment (Smith-Waterman)

Two multidomain proteins often share a single conserved catalytic domain embedded within unrelated flanking regions. Global alignment would force unrelated flanks into mismatches and gaps, potentially obscuring a high-scoring conserved core. **Smith-Waterman local alignment** solves this by finding the highest-scoring alignment over *all* pairs of contiguous substrings $x_{a \dots i}$ and $y_{b \dots j}$.

Local alignment requires only two algorithmic changes to Needleman-Wunsch:
1. Initialize the first row and first column to zero: $H(i, 0) = 0$ and $H(0, j) = 0$.
2. Add a zero floor to the recurrence so any prefix with negative cumulative score can restart cleanly:

$$H(i, j) = \max \begin{cases}
0, & \text{(start new local alignment)} \\
H(i-1, j-1) + s(x_i, y_j), \\
H(i-1, j) - d, \\
H(i, j-1) - d.
\end{cases}$$

Backtracking begins at the **global maximum cell** $(i^*, j^*) = \arg\max_{i,j} H(i, j)$ rather than $(m, n)$, and terminates upon reaching a cell with $H = 0$. Crucially, local alignment requires that the expected score of aligning random residues be strictly negative ($E_R[s] < 0$, established in Module 1); otherwise the optimal local alignment would spuriously expand to cover the entire sequence regardless of homology.

## Derivation: Gotoh affine-gap dynamic programming and complexity bounds

Biologically, a single slippage or splicing event can insert or delete a contiguous block of $k$ residues at once. A linear penalty $-k d$ penalizes one gap of length $k$ identically to $k$ separate one-residue indels, misrepresenting evolutionary mechanics. An **affine gap penalty** separates the cost of initiating a gap (opening penalty $g_{\mathrm{open}} > 0$) from extending an already open gap (extension penalty $g_{\mathrm{ext}} > 0$):

$$\gamma(k) = g_{\mathrm{open}} + (k - 1) g_{\mathrm{ext}} \quad (k \ge 1),$$

or equivalently in alternative convention $\tilde{\gamma}(k) = \tilde{g}_{\mathrm{open}} + k g_{\mathrm{ext}}$ where $\tilde{g}_{\mathrm{open}} = g_{\mathrm{open}} - g_{\mathrm{ext}}$. Always check which convention a software tool or problem specifies before computing gap costs.

Naively searching over all prior gap lengths $k \in \{1, \dots, i\}$ at every cell increases runtime from $O(mn)$ to $O(mn(m+n))$. Gotoh's algorithm restores $O(mn)$ time by maintaining **three state matrices** recording the alignment state of the final column at $(i, j)$:
- $M(i, j)$: optimal score ending with $x_i$ aligned to $y_j$,
- $I_x(i, j)$: optimal score ending with $x_i$ aligned to a gap in $y$,
- $I_y(i, j)$: optimal score ending with a gap in $x$ aligned to $y_j$.

Using the convention $\gamma(k) = g_{\mathrm{open}} + (k-1)g_{\mathrm{ext}}$ (so opening a length-1 gap costs $g_{\mathrm{open}}$ and each additional residue costs $g_{\mathrm{ext}}$):

$$\begin{aligned}
M(i, j) &= s(x_i, y_j) + \max\big\{M(i-1, j-1),\; I_x(i-1, j-1),\; I_y(i-1, j-1)\big\}, \\
I_x(i, j) &= \max\big\{M(i-1, j) - g_{\mathrm{open}},\; I_x(i-1, j) - g_{\mathrm{ext}},\; I_y(i-1, j) - g_{\mathrm{open}}\big\}, \\
I_y(i, j) &= \max\big\{M(i, j-1) - g_{\mathrm{open}},\; I_y(i, j-1) - g_{\mathrm{ext}},\; I_x(i, j-1) - g_{\mathrm{open}}\big\}.
\end{aligned}$$

Each cell performs $O(1)$ comparisons, yielding exact time complexity $O(mn)$ and naive space complexity $O(mn)$ for storing backtracking matrices. For long chromosomes where $mn$ exceeds memory (for example, $m = n = 10^{5}$ requires $10^{10}$ entries, or roughly $40$ GB in 32-bit integers), **Hirschberg's divide-and-conquer algorithm** computes forward and reverse alignment scores in linear $O(\min(m, n))$ memory, finds the midpoint crossing $(m/2, j^*)$ maximizing $F_{\mathrm{fwd}}(m/2, j) + F_{\mathrm{rev}}(m/2, j)$, and recurses on the two subproblems. Total runtime across recursive subproblems sums as a geometric series:

$$T(m, n) \le c m n \left(1 + \frac{1}{2} + \frac{1}{4} + \cdots\right) = 2 c m n = O(mn),$$

preserving quadratic time while shrinking space from $O(mn)$ to $O(\min(m, n))$.

## Fully worked example

Consider aligning two synthetic DNA sequences $x = \texttt{ACGTA}$ ($m = 5$) and $y = \texttt{AGTA}$ ($n = 4$) with match $= +2$, mismatch $= -1$, and linear gap penalty $d = 2$.

1. **Needleman-Wunsch global alignment:**
   The optimal global alignment aligns `A-GTA` against `ACGTA` (4 matches and 1 gap in $y$):

   $$\begin{aligned}
   \texttt{x: } & \texttt{A C G T A} \\
   \texttt{y: } & \texttt{A - G T A}
   \end{aligned}$$

   Score check: $4 \times (+2) + 1 \times (-2) = 8 - 2 = +6$. Could an alignment with no gaps score higher? Because $m = 5$ and $n = 4$, every global alignment must contain at least $|m - n| = 1$ gap, so $4$ matches is the strict upper bound and $+6$ is globally optimal.

2. **Smith-Waterman local alignment on unrelated flanks:**
   Suppose $x = \texttt{TTTACGTGGG}$ and $y = \texttt{CCCACGTAAA}$ with match $= +2$, mismatch $= -2$, linear gap $d = 2$. The shared internal four-base block `ACGT` achieves local score $4 \times (+2) = +8$. Extending left by one mismatch (`T` vs `C`) drops the score to $8 - 2 = +6$, and extending right (`G` vs `A`) likewise drops it to $+6$. Hence Smith-Waterman returns `ACGT` aligned to `ACGT` with $H_{\max} = +8$, whereas global alignment across all $10$ bases suffers six flanking mismatches ($+8 - 12 = -4$).

3. **Affine-gap comparison:**
   Compare one contiguous gap of length $k = 5$ versus five separate single-residue gaps under $\gamma(k) = g_{\mathrm{open}} + (k-1)g_{\mathrm{ext}}$ with $g_{\mathrm{open}} = 6$ and $g_{\mathrm{ext}} = 1$:

   $$\begin{aligned}
   \text{Single length-5 gap:}\quad \gamma(5) &= 6 + (5 - 1)(1) = 10, \\
   \text{Five length-1 gaps:}\quad 5 \times \gamma(1) &= 5 \times 6 = 30.
   \end{aligned}$$

   The affine model charges $10$ instead of $30$, strongly favoring biologically realistic multi-residue deletions or exon skips over scattered single-base indels.

## Regimes, model breakdown and non-clinical scope

Pairwise dynamic programming is exact for additive scoring schemes, making it the gold standard when aligning two genes, proteins, or candidate exon models of modest length ($m, n \lesssim 10^{4}$). However, $O(mn)$ runtime becomes prohibitive for whole-genome database searches against billions of residues, motivating heuristic seed-and-extend methods (BLAST, Module 3) and FM-index read mappers (Module 5). Furthermore, standard pairwise DP cannot capture inversions, duplications, chromosomal translocations, or non-local RNA secondary-structure base-pairing dependencies (which require $O(n^3)$ context-free grammar algorithms like Nussinov or Zuker). Parameter sensitivity is also substantial: overly permissive gap penalties inflate spurious alignments, whereas overly strict penalties split genuine homologous domains.

All sequence strings, scoring weights, and DP examples in this module are synthetic-original teaching constructions. They are formative-only and do not constitute clinical sequence-alignment validation, diagnostic mutation calling, or reference-laboratory bioinformatics software qualification.
