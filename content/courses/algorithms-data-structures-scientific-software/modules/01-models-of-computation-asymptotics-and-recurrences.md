# Models of Computation, Asymptotic Bounds & Master / Akra–Bazzi Recurrences

## Learning aims

Introductory programming courses often treat runtime analysis as a quick visual tally of nested `for` loops: one loop means linear, two loops mean quadratic, and anything faster is labeled efficient. That rule of thumb breaks down immediately when you engineer scientific software—genomic read indexers, 3D robotic collision queries, sparse linear solvers, or real-time autonomous-laboratory schedulers. An algorithm that appears asymptotically optimal in an idealized comparison model can lose by an order of magnitude to a radix pass in the Word-RAM model; conversely, a divide-and-conquer recursion whose subproblems split unevenly into $n / 2$ and $n / 4$ chunks falls completely outside the textbook three-case Master Theorem and demands the generalized Akra–Bazzi integral theorem.

This opening module establishes the formal mathematical foundation for the rest of the course. You will formalize the **Word-RAM** and **decision-tree comparison** models of computation, prove the $\Omega(n \log n)$ comparison-sorting lower bound using Stirling's approximation, distinguish asymptotic classes ($O, \Omega, \Theta, o, \omega$) cleanly without hand-waving constant factors, apply the **Master Theorem** including its regularity condition and extended polylogarithmic Case 2, solve unequal-split divide-and-conquer recurrences via the **Akra–Bazzi method**, and quantify finite-size crossover speedups such as Strassen's sub-cubic matrix recursion.

## Models of computation and asymptotic order classes

Rigorous algorithm analysis begins by specifying **which primitive operations cost unit time** and **what word width** the machine natively manipulates. Two idealized abstract machines anchor scientific software design:

- **Word-RAM model:** Memory is an indexed array of $w$-bit words where $w \ge \lceil \log_2 n \rceil$ so any pointer or index into an $n$-element input fits in a single machine word. Arithmetic ($+, -, \times, \div$), bitwise logic, indirect array indexing `A[i]`, and conditional branches each cost $\Theta(1)$ time. Crucially, integer radix sort and hash-table indexing exploit $w$-bit word parallelism and are therefore *not* restricted by comparison-based lower bounds.
- **Comparison (decision-tree) model:** Keys are opaque elements supporting only pairwise order tests $a_i \le a_j$. Any deterministic comparison-based algorithm on $n$ elements corresponds to a binary decision tree whose internal nodes represent pairwise comparisons and whose leaves represent distinct output permutations.

Given nonnegative cost functions $f(n)$ and $g(n)$ defined on positive input sizes $n \in \mathbb{Z}_{>0}$, asymptotic notation isolates growth rates independent of compiler flags and clock frequency:

$$
f(n) \in O\bigl(g(n)\bigr) \iff \exists\,c > 0,\; n_0 \ge 1 \text{ such that } 0 \le f(n) \le c\,g(n) \text{ for all } n \ge n_0,
$$

$$
f(n) \in \Omega\bigl(g(n)\bigr) \iff \exists\,c > 0,\; n_0 \ge 1 \text{ such that } 0 \le c\,g(n) \le f(n) \text{ for all } n \ge n_0,
$$

$$
f(n) \in \Theta\bigl(g(n)\bigr) \iff f(n) \in O\bigl(g(n)\bigr) \text{ and } f(n) \in \Omega\bigl(g(n)\bigr).
$$

Strict bounds $f(n) \in o(g(n))$ and $f(n) \in \omega(g(n))$ correspond to $\lim_{n \to \infty} f(n)/g(n) = 0$ and $\infty$, respectively. Engineers must always distinguish **worst-case** upper bounds ($O$) from **tight** characterizations ($\Theta$) and **best-case** inputs: stating that insertion sort runs in $O(n^2)$ is true even on already-sorted arrays (where it takes $\Theta(n)$), whereas calling it $\Theta(n^2)$ on all inputs is mathematically false.

## Derivation: comparison lower bounds, Master Theorem, and Akra–Bazzi integral

### 1. Decision-tree lower bound for comparison sorting

Any correct comparison-based sorting algorithm must distinguish all $n!$ distinct permutations of $n$ unique keys. Because each binary comparison has at most two outcomes, a decision tree of height $h$ has at most $2^h$ leaves. Requiring $2^h \ge n!$ and applying Stirling's lower bound $n! > (n / e)^n$ yields:

$$
h \ge \lceil \log_2(n!) \rceil \ge n \log_2 n - n \log_2 e = \Omega(n \log n).
$$

No clever data structure or loop unrolling inside the comparison model can ever break $\lceil \log_2(n!) \rceil$ worst-case comparisons. For small concrete $n$, evaluating $\log_2(n!)$ directly gives the exact information-theoretic minimum comparison depth—far sharper than asymptotic notation alone when designing sorting networks for small SIMD register tiles.

### 2. Recursion trees and the Master Theorem

Consider a balanced divide-and-conquer recurrence splitting a problem of size $n$ into $a \ge 1$ subproblems of size $n / b$ ($b > 1$) with non-recursive combine work $f(n)$:

$$
T(n) = a\,T\!\left(\frac{n}{b}\right) + f(n).
$$

Unrolling the recursion tree to depth $L = \log_b n$ produces $a^i$ nodes at level $i$, each operating on size $n / b^i$, terminating at $a^{\log_b n} = n^{\log_b a}$ leaves of constant cost $\Theta(1)$. The **critical exponent** $c_{\mathrm{crit}} = \log_b a$ measures the asymptotic growth of leaf work $n^{\log_b a}$ relative to root combine work $f(n)$:

- **Case 1 (Leaf-dominated):** If $f(n) = O(n^{\log_b a - \varepsilon})$ for some constant $\varepsilon > 0$ (polynomially smaller than leaf work), geometric series summation concentrates the work at the leaves, giving $T(n) = \Theta(n^{\log_b a})$.
- **Case 2 (Balanced across levels, extended):** If $f(n) = \Theta(n^{\log_b a} \log^k n)$ for a constant $k \ge 0$, every level contributes roughly equally (or grows polylogarithmically toward the root), summing across $\log_b n$ levels to:

$$
T(n) = \Theta\!\left(n^{\log_b a}\,\log^{k+1} n\right).
$$

- **Case 3 (Root-dominated):** If $f(n) = \Omega(n^{\log_b a + \varepsilon})$ for some $\varepsilon > 0$ **and** the **regularity condition** $a f(n / b) \le \delta f(n)$ holds for some constant $\delta < 1$ and sufficiently large $n$, then work decays geometrically down the tree and $T(n) = \Theta(f(n))$.

Notice the famous **Master Theorem gap** between standard Cases 2 ($k = 0$) and 3: for $T(n) = 2 T(n / 2) + n \log_2 n$, $f(n)$ exceeds $n^{\log_2 2} = n$ only by a logarithmic factor—not by any polynomial factor $n^\varepsilon$—so Case 3 does not apply! Applying extended Case 2 ($k = 1$) or summing the recursion tree $\sum_{i=0}^{\log_2 n - 1} n (\log_2 n - i) = \Theta(n \log^2 n)$ resolves it cleanly.

### 3. Generalized unequal-split recurrences: the Akra–Bazzi theorem

Many real scientific algorithms—such as median-of-medians linear selection ($T(n) = T(n/5) + T(7n/10) + \Theta(n)$) or adaptive multi-resolution spatial partitioning—split inputs into unequal fractions $b_i \in (0, 1)$:

$$
T(n) = \sum_{i=1}^k a_i\,T(b_i n + h_i(n)) + g(n),
$$

where $a_i > 0$, $0 < b_i < 1$, $|h_i(n)| = O(n / \log^2 n)$ handles floor/ceiling rounding, and $g(n)$ satisfies a mild polynomial-growth regularity condition. The **Akra–Bazzi theorem** first solves for the unique real exponent $p$ satisfying the characteristic equation:

$$
\sum_{i=1}^k a_i\,b_i^p = 1,
$$

and then expresses the tight asymptotic solution directly as a single integral:

$$
T(n) = \Theta\!\left(n^p \left(1 + \int_1^n \frac{g(u)}{u^{p+1}}\,du\right)\right).
$$

Notice how Akra–Bazzi subsumes every case of the Master Theorem automatically! When $g(u) = u^p$, the integral evaluates to $\int_1^n u^{-1}\,du = \ln n$, recovering $\Theta(n^p \log n)$; when $g(u) = o(u^{p - \varepsilon})$, the integral converges to a constant, recovering $\Theta(n^p)$; and when $g(u) = \Theta(u^q)$ with $q > p$, the integral grows as $n^{q - p}$, yielding $\Theta(n^q)$.

### 4. Sub-cubic divide-and-conquer and finite-size crossover

Standard block matrix multiplication solves $T_{\mathrm{std}}(n) = 8 T_{\mathrm{std}}(n/2) + \Theta(n^2)$, giving critical exponent $\log_2 8 = 3.00$ and $\Theta(n^3)$ work. Strassen's algebraic identity replaces $8$ recursive multiplications with $7$ plus $18$ block additions, yielding $T_{\mathrm{Str}}(n) = 7 T_{\mathrm{Str}}(n/2) + \Theta(n^2)$ with $\log_2 7 \approx 2.8074$. Ignoring additive overhead at $k$ levels of recursion ($n = 2^k$), the pure multiplicative leaf-count ratio grows geometrically as:

$$
\frac{L_{\mathrm{std}}(2^k)}{L_{\mathrm{Str}}(2^k)} = \left(\frac{8}{7}\right)^k.
$$

Because Strassen's $18$ matrix additions carry higher constant-factor and cache-bandwidth cost than standard blocked GEMM, real scientific libraries switch back to cache-blocked $\Theta(n^3)$ kernels once submatrix dimensions drop below a hardware-calibrated crossover size (often $n \approx 128$ to $512$).

## Fully worked example

Evaluate five benchmark complexity and recurrence problems matching our Module 1 practice bank:

1. **Master Theorem critical exponent ($T(n) = 8 T(n/2) + n^2$):**
   Here $a = 8$, $b = 2$, so the critical exponent is:
   $$
   c_{\mathrm{crit}} = \log_2 8 = 3.00.
   $$
   Because $f(n) = n^2 = O(n^{3 - \varepsilon})$ with $\varepsilon = 1 > 0$, Case 1 applies and $T(n) = \Theta(n^3)$. (In the alternate recurrence $T(n) = 9 T(n/3) + n$, $a = 9$, $b = 3$, giving $c_{\mathrm{crit}} = \log_3 9 = 2.00$ and Case 1 $\Theta(n^2)$.)

2. **Akra–Bazzi characteristic root ($T(n) = T(n/2) + 2 T(n/4) + n$):**
   Substitute $a_1 = 1, b_1 = 1/2$ and $a_2 = 2, b_2 = 1/4$ into the Akra–Bazzi equation and set $u = 2^{-p} > 0$:
   $$
   1 \cdot \left(\frac{1}{2}\right)^p + 2 \cdot \left(\frac{1}{4}\right)^p = 1 \implies u + 2 u^2 = 1 \implies (2 u - 1)(u + 1) = 0.
   $$
   Since $u > 0$, the unique root is $u = 1/2 \implies 2^{-p} = 1/2 \implies p = 1.00$. Integrating $\int_1^n (u / u^2)\,du = \ln n$ immediately gives $T(n) = \Theta(n \log n)$.

3. **Strassen recursive leaf-count speedup at $n = 64 = 2^6$ ($k = 6$ levels):**
   $$
   \frac{8^6}{7^6} = \left(\frac{8}{7}\right)^6 = \frac{262{,}144}{117{,}649} = 2.2289\text{-fold}.
   $$

4. **Comparison-sorting information-theoretic lower bound for $n = 8$ keys:**
   With $8! = 40{,}320$ permutations:
   $$
   \log_2(8!) = \log_2(40{,}320) = 15.299 \implies \lceil \log_2(8!) \rceil = 16\text{ worst-case comparisons}.
   $$

5. **Recursion-tree runtime estimate ($T(n) = 2 T(n/2) + c n$ at $n = 1024$):**
   With $a = 2, b = 2$, $n^{\log_2 2} = n$ matches $f(n) = c n$ (Master Case 2, $\Theta(n \log n)$). Across $\log_2(1024) = 10$ recursive combine levels, $W = n \log_2 n = 10{,}240$ unit steps; at synthetic step cost $0.00200\ \mathrm{ms}$ per step, total merge time is $10{,}240 \times 0.00200 = 20.48\ \mathrm{ms}$.

## Regimes and model breakdown

Asymptotic models intentionally abstract away physical hardware realities that can overturn theoretical rankings at practical scientific input sizes:

- **Memory hierarchy & cache misses:** Word-RAM charges $O(1)$ per random array access regardless of address, whereas real CPUs suffer a $100\times$ latency cliff when working sets spill from L1/L2 cache into DRAM (addressed systematically in Modules 4 and 11).
- **Hidden constant factors & numerical stability:** Strassen's recursion loses both speed at small $n$ and numerical backward stability on ill-conditioned scientific matrices compared to standard blocked BLAS-3 GEMM.
- **Adversarial vs. average-case inputs:** Worst-case upper bounds protect autonomous pipelines against pathological inputs, whereas unseeded deterministic pivots can suffer catastrophic quadratic slowdowns (audited in Modules 13 and 17).

All timing models, synthetic step constants, and worked examples in this lesson belong to a personal hobby and learning open-source STEM project developed with substantial AI assistance; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
