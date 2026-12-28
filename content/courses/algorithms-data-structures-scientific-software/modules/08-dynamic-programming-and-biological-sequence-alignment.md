# Dynamic Programming, Optimal Substructure & Biological Sequence Alignment (Needleman–Wunsch / Smith–Waterman)

## Learning aims

Divide-and-conquer works best when recursive subproblems are completely disjoint—merging two independent halves of an array never computes the same subarray twice. In scientific optimization and bioinformatics, however, recursive subproblems overlap exponentially: aligning two 1,000-base DNA sequences naively branches into more than $2^{1000}$ duplicate sub-alignments! **Dynamic programming (DP)** collapses exponential trees into polynomial DAG evaluations whenever a problem possesses both **overlapping subproblems** and **optimal substructure**—yet knowing *when* optimal substructure breaks (such as longest simple paths in cyclic graphs) is just as critical as writing table transitions.

This module establishes the formal DAG formulation of dynamic programming, derives **Needleman–Wunsch global alignment** and **Smith–Waterman local alignment** recurrences, formulates **Gotoh's three-matrix affine gap penalty** model capturing biological insertion/deletion physics, derives **Hirschberg's divide-and-conquer $O(\min(m, n))$ linear-space alignment** trick that shrinks gigabyte DP tables down to kilobytes, and quantifies DP cell-throughput timing budgets.

## Optimal substructure and DAG state-space decomposition

A problem yields to dynamic programming when an optimal solution can be assembled from optimal solutions to smaller subproblems whose dependency graph is a **Directed Acyclic Graph (DAG)**. Evaluating subproblems in topological order (bottom-up tabulation) or via memoized recursion guarantees each state is solved exactly once:

$$
\text{Runtime} = (\text{number of distinct states}) \times (\text{amortized work per state transition}).
$$

Contrast two deceptively similar graph problems to see why **optimal substructure must always be proven rather than assumed**:
- **Shortest simple path (nonnegative weights):** Satisfies optimal substructure! If $s \leadsto u \leadsto t$ is a shortest path, $s \leadsto u$ and $u \leadsto t$ cannot share any other vertex (otherwise excising the loop lowers or preserves cost), so the two subproblems are independent!
- **Longest simple path (unweighted directed/undirected graphs):** **Fails optimal substructure!** Requiring vertex-disjointness couples the subproblem $s \leadsto u$ to the exact set of vertices already consumed by $u \leadsto t$—an independent optimal $s \leadsto u$ path may reuse vertices forbidden in $u \leadsto t$, which is why Longest Simple Path is NP-hard!

## Derivation: Needleman–Wunsch, Smith–Waterman, Gotoh affine gaps, and Hirschberg space reduction

Let $X = x_1 x_2 \dots x_m$ and $Y = y_1 y_2 \dots y_n$ be two biological sequences (DNA nucleotides or protein residues) scored with match/mismatch substitution function $s(a, b)$ and linear gap penalty $d > 0$ (scoring `-d` per inserted or deleted symbol).

### 1. Needleman–Wunsch global sequence alignment

Define $F(i, j)$ as the maximum global alignment score of prefixes $X[1..i]$ and $Y[1..j]$. Boundary conditions charge gaps against an empty string: $F(i, 0) = -i d$ and $F(0, j) = -j d$. Every valid alignment ending at $(i, j)$ ends in exactly one of three mutually exclusive columns—aligning $x_i$ with $y_j$, aligning $x_i$ with a gap, or aligning a gap with $y_j$:

$$
F(i, j) = \max\Bigl\{\,F(i - 1, j - 1) + s(x_i, y_j),\;\; F(i - 1, j) - d,\;\; F(i, j - 1) - d\,\Bigr\}.
$$

Tabulating $F(i, j)$ across $(m + 1)(n + 1)$ cells runs in $\Theta(m n)$ time and $\Theta(m n)$ traceback space, ending at $F(m, n)$.

### 2. Smith–Waterman local sequence alignment

When searching for a conserved functional motif buried inside two otherwise unrelated genes, global alignment penalizes the flanking mismatch regions heavily. **Smith–Waterman** permits an alignment to start fresh at any $(i, j)$ with score $0$ by adding a zero floor to the recurrence (with zero-initialized boundaries $H(i, 0) = H(0, j) = 0$):

$$
H(i, j) = \max\Bigl\{\,0,\;\; H(i - 1, j - 1) + s(x_i, y_j),\;\; H(i - 1, j) - d,\;\; H(i, j - 1) - d\,\Bigr\}.
$$

The optimal local alignment score equals $\max_{i, j} H(i, j)$, and traceback halts the instant a cell hits $0$.

### 3. Biological realism: Gotoh's three-matrix affine gap penalties

Biologically, a single 7-base polymerase slippage event creates one contiguous gap of length $L = 7$ far more readily than seven separate 1-base indels. Linear gap scoring penalizes both identically ($7 d$). **Affine gap penalties** charge a higher **gap-opening cost** $\gamma_{\mathrm{open}}$ plus a smaller **gap-extension cost** $\gamma_{\mathrm{ext}}$ per residue:

$$
g(L) = \gamma_{\mathrm{open}} + L\,\gamma_{\mathrm{ext}} \qquad (L \ge 1).
$$

Because transitioning from a match into a gap costs $\gamma_{\mathrm{open}} + \gamma_{\mathrm{ext}}$ while extending an already open gap costs only $\gamma_{\mathrm{ext}}$, a single DP table $F(i, j)$ loses the Markov property! **Gotoh's algorithm** restores exact $\Theta(m n)$ time by tracking **three coupled DP states** at every cell $(i, j)$:
- $M(i, j)$: best alignment ending in a matched/mismatched pair $(x_i, y_j)$;
- $I_x(i, j)$: best alignment ending with $x_i$ aligned to a gap in $Y$;
- $I_y(i, j)$: best alignment ending with a gap in $X$ aligned to $y_j$.

### 4. Hirschberg's $O(\min(m, n))$ linear-space exact alignment

If you only need the scalar score $F(m, n)$, keeping just two rolling rows requires only $2 \min(m, n)$ integers—yet recovering the full traceback path seemingly demands all $m n$ backpointers! For two $n = 40{,}000$-base viral genomes, $m n = 1.6 \times 10^9$ cells consumes $> 6\ \mathrm{GB}$ of RAM.

**Hirschberg's algorithm** recovers the **exact optimal alignment** in $\Theta(m n)$ time using only **$O(\min(m, n))$ linear space** by combining DP with divide-and-conquer:
1. Split $X$ at midpoint $i^* = \lfloor m / 2 \rfloor$.
2. Run forward two-row DP on $X[1..i^*]$ vs. $Y$ to get midpoint row scores $L[0..n]$, and reverse two-row DP on $X[i^*+1..m]$ vs. $Y$ to get $R[0..n]$—using only $2 n$ words of RAM!
3. Find the exact optimal crossing column $j^* = \arg\max_{0 \le j \le n} (L[j] + R[j])$ where the optimal path crosses row $i^*$.
4. Recurse independently on the top-left subrectangle $(i^*, j^*)$ and bottom-right subrectangle $(m - i^*, n - j^*)$.

Notice the total area across both recursive subproblems is $i^* j^* + (m - i^*)(n - j^*) \le \frac{1}{2} m n$, so total DP cell evaluations sum geometrically to $m n (1 + 1/2 + 1/4 + \dots) = 2 m n = \Theta(m n)$ while slashing peak memory by factor $m n / (2 \min(m, n)) = \max(m, n) / 2$!

## Fully worked example

Verify five concrete DP and bioinformatics alignment calculations matching our Module 8 practice bank:

1. **Needleman–Wunsch global alignment (`ACGT` vs. `ACT`, match `+2`, mismatch `-1`, linear gap `-2`):**
   Aligning `ACGT` against `AC-T` matches `A=A (+2)`, `C=C (+2)`, gaps `G/- (-2)`, and matches `T=T (+2)`:
   $$
   F(4, 3) = 2 + 2 - 2 + 2 = 4.00.
   $$
   (For `GATTAC` vs. `GATAC` with match `+3`, mismatch `-1`, linear gap `-2`, optimal alignment `GATTAC` / `GAT-AC` has 5 matches and 1 gap: $5(3) - 2 = 13.0$.)

2. **Smith–Waterman local alignment (`TTACGA` vs. `GGACGT`, match `+2`, mismatch `-2`, linear gap `-2`):**
   Flanking pairs `TT`/`GG` and `A`/`T` are clipped by the zero floor; the maximal local conserved substring is `ACG` vs. `ACG`:
   $$
   H_{\max} = 2 + 2 + 2 = 6.00.
   $$

3. **Hirschberg linear-space memory reduction ($m = n = 4000$ residues):**
   Full matrix stores $m n = 16{,}000{,}000$ integers while two-row Hirschberg stores $2 \min(m, n) = 8000$ integers:
   $$
   \text{Reduction factor} = \frac{m n}{2 n} = \frac{4000}{2} = 2000.0\text{-fold}.
   $$

4. **Affine gap penalty magnitude ($\gamma_{\mathrm{open}} = 5.0$, $\gamma_{\mathrm{ext}} = 1.0$, gap length $L = 7$):**
   $$
   g(7) = 5.0 + 7(1.0) = 12.0.
   $$

5. **DP matrix wall-clock timing ($m = n = 2000 \implies 4{,}000{,}000$ cells at $500{,}000$ cells/ms):**
   $$
   t_{\mathrm{DP}} = \frac{4{,}000{,}000}{500{,}000\ \mathrm{ms}^{-1}} = 8.00\ \mathrm{ms}.
   $$

## Regimes and model breakdown

Production bioinformatics aligners accelerate exact DP further across three regimes:

- **Banded DP & seed-and-extend (BLAST / minimap2):** Aligning whole human chromosomes ($3 \times 10^9$ bases) in $\Theta(m n)$ exact DP is computationally impossible ($10^{19}$ cells); real pipelines find exact $k$-mer minimizer seeds via hash tables (Module 2) and run SIMD-vectorized **banded DP** strictly within a narrow diagonal band $|i - j| \le w$ around each seed chain.
- **Anti-diagonal SIMD parallelism:** Because cell $(i, j)$ depends only on $(i - 1, j - 1)$, $(i - 1, j)$, and $(i, j - 1)$, every cell along an anti-diagonal $i + j = c$ is mutually independent and maps directly onto AVX2/NEON vector lanes (Module 11)!
- **Non-clinical scope:** Synthetic sequence scoring examples here illustrate dynamic programming recurrences only and do not constitute clinical variant calling or diagnostic bioinformatics software (no IEC 62304 clearance).

All alignment scores, synthetic throughput rates, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
