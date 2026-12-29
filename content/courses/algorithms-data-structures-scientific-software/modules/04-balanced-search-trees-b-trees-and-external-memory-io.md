# Balanced Search Trees (AVL / Red-Black / B-Trees) & External-Memory I/O Complexity

## Learning aims

Hash tables provide blazing $O(1)$ expected point lookups, yet they destroy key order: they cannot efficiently answer range queries ("return all mass-spectrometry peaks between $m/z = 412.1$ and $412.8$"), find predecessors/successors, or stream ordered telemetry windows without sorting from scratch. Unbalanced binary search trees (BSTs) preserve sorted order but degenerate into linked lists of height $\Theta(n)$ the moment timestamped laboratory readings arrive monotonically! Worse still, once scientific archives exceed main memory and spill onto NVMe SSDs or disk storage, pointer-chasing binary trees incur $\Theta(\log_2 n)$ separate random page faults—each costing orders of magnitude more than CPU instructions.

This module develops **height-balanced in-memory search trees (AVL and Red-Black)** alongside **disk- and cache-aware external-memory B-trees and multi-way merge sort**. You will prove exact AVL Fibonacci minimum-node counts $N(h) = F_{h+3} - 1$ and the $1.44 \log_2 n$ height ceiling, prove the Red-Black $2 \log_2(n + 1)$ bound and $O(1)$ update-rotation trade-off, derive the exact B-tree height bound $\lfloor \log_t((n + 1)/2) \rfloor$, and calculate external-memory I/O pass counts $\log_{M/B}(N / M)$ in the Aggarwal–Vitter disk model.

## In-memory balancing invariants: AVL versus Red-Black trees

Both AVL and Red-Black trees maintain the binary search tree ordering property while enforcing structural invariants that keep tree height $h = \Theta(\log n)$ across arbitrary insertion and deletion sequences:

- **AVL trees (strict height balance):** Every node $v$ enforces $|\mathrm{height}(\mathrm{left}(v)) - \mathrm{height}(\mathrm{right}(v))| \le 1$. Single (LL, RR) and double (LR, RL) rotations restore balance in $O(\log n)$ time. Insertions need at most $1$ single or double rotation, whereas deletions can propagate rebalancing rotations all the way up to the root ($\Theta(\log n)$ rotations).
- **Red-Black trees (relaxed black-height balance):** Every node is colored red or black subject to four invariants: (1) the root and `NIL` leaves are black; (2) no red node has a red child; (3) every root-to-`NIL` path contains the identical number of black nodes (**black-height** $bh$); and (4) rebalancing recolors locally while requiring at most **$2$ rotations on insertion** and at most **$3$ rotations on deletion** ($O(1)$ structural mutations!).

This distinction immediately governs container design in scientific software: **AVL trees** achieve tighter height ($\le 1.44 \log_2 n$), favoring read-heavy immutable or infrequently updated lookup indices; **Red-Black trees** tolerate slightly taller paths ($\le 2 \log_2(n+1)$) in exchange for $O(1)$ worst-case rotations per mutation, making them the default backing store of C++ `std::map`, Linux kernel timers, and write-heavy event queues.

## Derivation: Fibonacci AVL heights, Red-Black bounds, B-trees, and I/O passes

### 1. Exact AVL minimum node count and logarithmic height

Let $N(h)$ denote the **minimum** number of nodes in an AVL tree of height $h$ (using the convention that a single root node has height $h = 0$, so $N(0) = 1$, and a root with one child has $h = 1$, so $N(1) = 2$). To minimize nodes while maintaining height $h$, the root must connect a minimal subtree of height $h - 1$ on one side and height $h - 2$ on the other:

$$
N(h) = 1 + N(h - 1) + N(h - 2), \qquad N(0) = 1,\; N(1) = 2.
$$

Adding $1$ to both sides shows $N(h) + 1 = (N(h - 1) + 1) + (N(h - 2) + 1)$, which is precisely the Fibonacci recurrence shifted by three indices ($F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, F_5 = 5, \dots$):

$$
N(h) = F_{h + 3} - 1.
$$

Using Binet's asymptotic relation $F_k \approx \varphi^k / \sqrt{5}$ with golden ratio $\varphi = (1 + \sqrt{5})/2 \approx 1.6180$, any $n$-node AVL tree satisfies $n \ge N(h) > \varphi^h$, yielding:

$$
h < \log_\varphi(n + 2) \approx 1.4404 \log_2(n + 2).
$$

### 2. Red-Black tree height ceiling

By induction on height, any Red-Black subtree rooted at $x$ with black-height $bh(x)$ contains at least $2^{bh(x)} - 1$ internal nodes (attained when every node is black in a perfect binary tree). Because no two consecutive red nodes appear on any root-to-leaf path, at least half of the nodes along any simple path from the root to a `NIL` leaf must be black, meaning $bh(\text{root}) \ge h / 2$. Combining both inequalities:

$$
n \ge 2^{bh(\text{root})} - 1 \ge 2^{h / 2} - 1 \implies h \le 2 \log_2(n + 1).
$$

### 3. B-trees and external-memory (I/O) complexity

In the **External-Memory (DAM) model**, a machine has fast internal RAM of size $M$ words and slow disk/SSD storage transferred exclusively in contiguous blocks (pages) of size $B$ words; performance is measured by the number of block transfers (**I/Os**). A **B-tree of minimum degree $t \ge 2$** aligns each node directly to one disk page (or cache-line block) by storing between $t - 1$ and $2 t - 1$ sorted keys (and $t$ to $2 t$ child pointers) in every non-root node, while the root stores at least $1$ key ($2$ children) whenever $n \ge 1$.

To maximize height $h$ for a given key count $n$, give the root $1$ key ($2$ children) and every non-root node the minimum $t - 1$ keys ($t$ children). Counting keys level by level yields:

$$
n \ge 1 + 2(t - 1) \sum_{i=0}^{h - 1} t^i = 1 + 2(t - 1)\frac{t^h - 1}{t - 1} = 2 t^h - 1.
$$

Solving directly for the worst-case B-tree height $h$ (number of disk page seeks below the root) gives:

$$
h \le \left\lfloor \log_t\!\left(\frac{n + 1}{2}\right) \right\rfloor.
$$

When $t = \Theta(B)$ (typically $t \in [50, 500]$ for 4 KB–16 KB SSD pages), even hundreds of millions of genomic annotations fit in height $3$ or $4$, slashing random seeks from $\sim 28$ in a binary tree down to just $3$ or $4$—and keeping the top two levels pinned in RAM reduces most lookups to a single SSD read!

### 4. Multi-way external merge sort I/O passes

To sort a dataset of $N$ records exceeding RAM capacity $M$ (with block size $B$), external merge sort first reads chunks of size $M$, sorts each chunk in RAM, and writes $R = N / M$ sorted runs to disk. Next, it performs **$(M / B)$-way merging**, holding one input page buffer for each active run plus an output page buffer. Each merge pass reduces the number of runs by a factor of $F = M / B$ (ignoring the one output buffer for asymptotic analysis), requiring:

$$
P_{\mathrm{merge}} = \left\lceil \log_{M / B}\!\left(\frac{N}{M}\right) \right\rceil \text{ merge passes, \qquad total I/O} = \Theta\!\left(\frac{N}{B} \log_{M / B}\frac{N}{B}\right).
$$

## Fully worked example

Evaluate five benchmark balanced-tree and external-memory calculations matching our Module 4 practice bank:

1. **B-tree maximum height ($t = 50$, $n = 249{,}999$ keys):**
   Notice $(n + 1) / 2 = 250{,}000 / 2 = 125{,}000 = 50^3$, giving exact height bound:
   $$
   h \le \log_{50}(125{,}000) = 3.00\text{ levels}.
   $$
   (For $t = 100$ and $n = 199{,}999{,}999$ keys, $(n + 1) / 2 = 100^4$, so $h \le \log_{100}(100^4) = 4.00$ levels—holding nearly 200 million keys in height $4$!)

2. **Minimum nodes in an AVL tree of height $h = 6$:**
   Computing $N(h) = 1 + N(h - 1) + N(h - 2)$ from $N(0) = 1, N(1) = 2$:
   $N(2) = 4,\; N(3) = 7,\; N(4) = 12,\; N(5) = 20,\; N(6) = 1 + 20 + 12 = 33.0$ nodes (matching $F_9 - 1 = 34 - 1 = 33$).

3. **Red-Black tree strict height ceiling ($n = 1023$ keys):**
   $$
   h_{\max} = 2 \log_2(1023 + 1) = 2 \log_2(1024) = 2 \times 10 = 20.0.
   $$

4. **Multi-way external merge sort passes ($R = 64$ initial runs, merge fan-in $M / B = 4$):**
   $$
   P_{\mathrm{merge}} = \log_4(64) = 3.00\text{ merge passes}.
   $$

5. **Synthetic SSD B-tree range-query latency ($h = 3$ internal seeks plus $1$ leaf page at $0.125\ \mathrm{ms}$/I/O):**
   $$
   t_{\mathrm{IO}} = (3 + 1) \times 0.125\ \mathrm{ms} = 0.500\ \mathrm{ms}.
   $$

## Regimes and model breakdown

Modern storage engines extend classical B-trees in three important directions:

- **B+ trees for range scans:** Production databases (SQLite, PostgreSQL, LMDB) store payload records exclusively in doubly linked leaf pages (**B+ trees**), packing even more separator keys per internal node (higher $t$) and turning large range scans into sequential leaf sweeps with zero backtracking up internal levels.
- **LSM-trees vs. B-trees under write-heavy telemetry:** Random in-place B-tree page updates amplify SSD write wear under millions of unsorted key writes per second. Log-Structured Merge-trees (LSM-trees) buffer writes sequentially in RAM and compact sorted runs asynchronously—trading slightly higher point-read amplification for massive sequential write throughput.
- **In-memory cache-line B-trees:** Even when an entire dataset fits in RAM, small-node B-trees (e.g., Rust `BTreeMap` with node size matching L1/L2 cache lines) routinely outperform pointer-chasing Red-Black trees by $2\times$–$4\times$ because intra-node binary/SIMD search exploits spatial cache locality!

All tree bounds, synthetic SSD timings, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
