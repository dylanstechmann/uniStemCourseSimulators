# Amortized Analysis: Dynamic Arrays, Potential Functions & Hash Table Load Factors

## Learning aims

Scientific pipelines routinely push millions of sensor detections, graph edges, or genomic $k$-mers into dynamically growing containers and hash tables without knowing final cardinalities upfront. If you evaluate a dynamic array (`std::vector` or Python `list`) purely by its worst-case single-operation cost, every `append` looks like $O(n)$ because a resize copies the entire buffer—suggesting $n$ appends should take $O(n^2)$ time! Yet in practice, geometric growth finishes $n$ appends in $\Theta(n)$ total time. Similarly, choosing a hash table's load-factor ceiling $\alpha = n / m$ casually—say letting an open-addressing table creep from $\alpha = 0.50$ to $\alpha = 0.90$—multiplies unsuccessful probe counts fivefold and causes violent latency spikes inside real-time laboratory ingestion loops.

This module formalizes **amortized analysis** using the **aggregate**, **accounting**, and **potential-function** methods, derives exact resizing costs and contraction hysteresis bounds ($\alpha_{\min} = 25\%$) that prevent push-pop thrashing, and analyzes **chaining** versus **open-addressing** hash-table expected probe complexity $E[\text{probes}] = m / (m - n)$ as a function of load factor $\alpha$.

## Aggregate, accounting, and potential-function amortized bounds

Unlike average-case analysis (which averages over random inputs or random coin flips), **amortized analysis** provides a deterministic **worst-case guarantee over any sequence of $T$ operations** starting from an empty structure. Even if occasional expensive operations take $\Theta(n)$ work, the total cost of $T$ operations never exceeds $\sum_{t=1}^T \hat{c}_t$.

Three equivalent mathematical lenses establish amortized bounds:

1. **Aggregate method:** Compute an exact upper bound $T_{\mathrm{total}}(N)$ on the worst-case sum of actual costs $c_1 + c_2 + \dots + c_N$, and define the amortized cost per operation as $T_{\mathrm{total}}(N) / N$.
2. **Accounting (banker's) method:** Assign each operation an amortized charge $\hat{c}_t$ that may exceed actual cost $c_t$; store the surplus $\hat{c}_t - c_t$ as prepaid credit on specific elements so total stored credit never drops below zero.
3. **Potential (physicist's) method:** Define a scalar potential function $\Phi(D_t) \in \mathbb{R}$ mapping the entire data-structure state $D_t$ after operation $t$ to stored energy, satisfying $\Phi(D_0) = 0$ and $\Phi(D_t) \ge \Phi(D_0)$ for all reachable states $D_t$. The amortized cost of operation $t$ is:

$$
\hat{c}_t = c_t + \Phi(D_t) - \Phi(D_{t-1}).
$$

Telescoping the sum across all $T$ operations cancels every intermediate potential term cleanly:

$$
\sum_{t=1}^T c_t = \sum_{t=1}^T \hat{c}_t - \bigl(\Phi(D_T) - \Phi(D_0)\bigr) \le \sum_{t=1}^T \hat{c}_t,
$$

precisely because $\Phi(D_T) \ge \Phi(D_0)$ guarantees that total actual work can never exceed total amortized charge!

## Derivation: dynamic table hysteresis and hash-table load factors

### 1. Dynamic array doubling and exact write counts

Consider a dynamic array starting at capacity $m = 1$ with $n = 0$ stored items. Whenever an `append` arrives on a full buffer ($n = m$), the allocator allocates a new contiguous array of capacity $2 m$, copies all $m$ existing elements, and writes the incoming item. Across $n = 2^k$ sequential appends, doublings occur right before items $2, 3, 5, \dots, 2^{k-1} + 1$, copying $1 + 2 + 4 + \dots + 2^{k-1} = 2^k - 1 = n - 1$ elements in addition to the $n$ primary writes:

$$
W_{\mathrm{total}}(2^k) = n + \sum_{j=0}^{k-1} 2^j = n + (n - 1) = 2 n - 1.
$$

Using the potential function $\Phi(D) = 2 n - m$ (valid whenever $n \ge m / 2$, so $\Phi \ge 0$):
- **Non-resizing append ($n < m$):** Actual cost $c = 1$, $n \to n + 1$, $m$ unchanged, so $\Delta \Phi = 2$ and $\hat{c} = 1 + 2 = 3 = O(1)$.
- **Doubling append ($n = m$):** Actual cost $c = m + 1$ ($m$ copies plus $1$ write). Before resizing, $\Phi_{\mathrm{old}} = 2 m - m = m$; after resizing to capacity $2 m$ with $m + 1$ items, $\Phi_{\mathrm{new}} = 2(m + 1) - 2 m = 2$. Thus $\Delta \Phi = 2 - m$ and:

$$
\hat{c} = (m + 1) + (2 - m) = 3 = O(1).
$$

### 2. Contraction hysteresis: why halving at $n = m / 2$ fails while $n = m / 4$ succeeds

What happens if we also shrink the buffer to preserve memory? A naive engineer halves capacity immediately when occupancy hits $n = m / 2$. Suppose the array just doubled from $m/2$ to $m$ on an `append` (leaving $n = m/2 + 1$). Now an adversary alternates one `pop` (dropping to $m/2$, triggering an $O(m)$ shrink to $m/2$) and one `append` (filling $m/2$, triggering an $O(m)$ double back to $m$)! Every single operation triggers a full buffer copy, destroying $O(1)$ amortized time and causing $\Theta(n^2)$ thrashing.

The cure is **contraction hysteresis**: double at $\alpha = n / m = 1$ ($100\%$), and halve capacity only when occupancy drops to $\alpha_{\min} = n / m = 1 / 4$ ($25\%$). Immediately after either a doubling or a halving, the table sits at exactly $\alpha = 1 / 2$ ($50\%$), guaranteeing at least $m / 4$ operations before the next resize can occur. Define the piecewise potential:

$$
\Phi(D) = \begin{cases} 2 n - m & \text{if } \alpha \ge \tfrac{1}{2}, \\ \tfrac{m}{2} - n & \text{if } \alpha < \tfrac{1}{2}. \end{cases}
$$

Clearly $\Phi(D) \ge 0$ everywhere and $\Phi = 0$ at $\alpha = 1 / 2$. When a `pop` triggers halving at $n = m / 4$, actual cost is $c = m / 4 + 1$, while potential drops from $\Phi_{\mathrm{old}} = m/2 - m/4 = m/4$ to $\Phi_{\mathrm{new}} = 0$, giving $\hat{c} = O(1)$ for every mixed sequence of pushes and pops!

### 3. Hash-table load factors: chaining versus open addressing

Let a hash table store $n$ keys across $m$ buckets or slots, defining **load factor** $\alpha = n / m$.

- **Separate chaining:** Under the Simple Uniform Hashing Assumption (SUHA), each key hashes independently and uniformly across $m$ bucket linked lists. Each bucket has expected length $\alpha = n / m$. An unsuccessful search inspects the bucket header plus all $\alpha$ keys in that chain, while a successful search inspects roughly $1 + \alpha / 2$ items:

$$
E[\text{inspections}_{\mathrm{unsucc,chain}}] = 1 + \alpha = 1 + \frac{n}{m}.
$$

- **Open addressing (uniform probing):** All keys live directly inside the $m$-slot array ($n < m$, $\alpha < 1$) to maximize cache locality. Under ideal uniform probing, every probe hits an occupied slot with probability at most $\alpha = n / m$, forming a geometric trial with termination probability $1 - \alpha$:

$$
E[\text{probes}_{\mathrm{unsucc,open}}] \le \frac{1}{1 - \alpha} = \frac{1}{1 - n / m} = \frac{m}{m - n}.
$$

Notice the rational divergence as $n \to m$: unlike chaining (which degrades linearly with $\alpha$), open addressing blows up hyperbolically as $(1 - \alpha)^{-1}$! Pushing $\alpha$ from $0.50$ to $0.90$ increases probes $5\times$, and pushing to $0.99$ explodes probes to $100$—and linear probing suffers even worse primary clustering ($\approx \frac{1}{2}(1 + (1 - \alpha)^{-2})$).

## Fully worked example

Verify five concrete amortized and hashing calculations directly aligned with our Module 2 practice bank:

1. **Exact primitive writes in a doubling dynamic array ($n = 16$ pushes from $m = 1$):**
   Doublings copy $1 + 2 + 4 + 8 = 15$ elements; adding $16$ primary writes gives:
   $$
   W_{\mathrm{total}}(16) = 2(16) - 1 = 31.0\text{ primitive writes}.
   $$
   (For $n = 32$ sequential pushes, $W_{\mathrm{total}}(32) = 2(32) - 1 = 63.0$ primitive writes.)

2. **Open-addressing expected unsuccessful probes at $\alpha = 0.800$:**
   $$
   E[\text{probes}] = \frac{1}{1 - 0.800} = \frac{1}{0.200} = 5.00\text{ probes}.
   $$
   In general symbolic form with $n$ keys and $m$ slots, $E[\text{probes}] = m / (m - n)$.

3. **Separate chaining expected unsuccessful inspections ($n = 1200$ keys, $m = 400$ buckets):**
   Load factor is $\alpha = 1200 / 400 = 3.00$, giving:
   $$
   E[\text{inspections}] = 1 + 3.00 = 4.00\text{ bucket/node inspections}.
   $$

4. **Dynamic array hysteresis floor ($\alpha_{\min}$ before contraction):**
   Halving when $n = m / 4$ sets minimum pre-contraction occupancy at:
   $$
   \alpha_{\min} = 100 \times \frac{1}{4} = 25.0\%.
   $$

5. **Open-addressing load-factor surge ratio ($\alpha = 0.90$ vs. $\alpha = 0.50$):**
   At $\alpha = 0.90$, $E[\text{probes}] = 1 / 0.10 = 10.0$; at $\alpha = 0.50$, $E[\text{probes}] = 1 / 0.50 = 2.00$. Their ratio is:
   $$
   \frac{10.0}{2.00} = 5.00\text{-fold probe inflation}.
   $$

## Regimes and model breakdown

Three engineering realities separate textbook amortized bounds from production scientific software:

- **Real-time worst-case latency spikes:** Amortized $O(1)$ hides individual $O(n)$ resize stalls! Hard-real-time robotics loops or streaming data-acquisition buffers either pre-allocate fixed capacity or use **incremental de-amortized rehashing** (migrating two buckets per insert between old and new tables) so worst-case per-frame latency stays $O(1)$.
- **Adversarial hash-collision attacks (HashDoS):** SUHA assumes keys are independent of the hash function. Fixed unseeded hashes (e.g., plain polynomial rolling hashes) allow adversarial or structured scientific inputs to collapse every key into one bucket, degrading lookups from $O(1)$ to $\Theta(n)$ (audited in Module 17). Production hash tables rely on keyed universal hashing (SipHash / Robin Hood / SwissTable) to defeat worst-case clustering.
- **Tombstone pollution in open addressing:** Deleting keys in linear or quadratic probing requires tombstone markers so probe chains stay intact; uncleaned tombstones inflate effective $\alpha$ toward $1$ even when live keys are scarce, requiring periodic table compaction.

All container models, synthetic probe counts, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
