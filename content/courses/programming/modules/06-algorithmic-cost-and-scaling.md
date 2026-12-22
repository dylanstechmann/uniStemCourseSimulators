# How long will it take? Algorithmic cost, scaling and choosing data structures for research code

Research code is usually written once and run on growing data. A script that takes a second on a pilot dataset can take hours on the full one, not because the computer is slow but because the work grows faster than the data. Thinking about cost in terms of how operations scale with input size — asymptotic big-O notation — predicts this before it happens and points to the change that matters: usually a better algorithm or data structure, not a faster machine. Formally, a nonnegative operation count $T(n)$ satisfies $T(n) = O(g(n))$ if there exist constants $c > 0$ and $n_0 \ge 1$ such that

$$
0 \le T(n) \le c\,g(n) \qquad \text{for all } n \ge n_0.
$$

This lesson estimates run times for common patterns with synthetic sizes and a stated assumption about speed.

## Learning objectives

By the end of this lesson, you should be able to:

1. Count the operations of simple loops and express their growth with big-O notation.
2. Estimate run time from an operation count and a stated rate, and predict how it scales when the input grows.
3. Choose data structures and algorithms (hash-based lookup, sorting with binary search, vectorized operations) that change the scaling, and decide when optimization is worth it.

## Counting operations

```python
def close_pairs(points, threshold):
    hits = []
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            if distance(points[i], points[j]) < threshold:
                hits.append((i, j))
    return hits
```

The inner body runs once for every unordered pair $(i, j)$ with $0 \le i < j < n$:

$$
C(n) = \sum_{i=0}^{n-1} \sum_{j=i+1}^{n-1} 1 = \sum_{i=0}^{n-1} (n - 1 - i) = \frac{n(n - 1)}{2} = \frac{1}{2}n^2 - \frac{1}{2}n = \Theta(n^2).
$$

For $n = 10{,}000$ cells in an image, that is $C(10^4) = 10^4(9999)/2 = 49{,}995{,}000$ distance computations. This is **$O(n^2)$**: multiplying $n$ by $\alpha$ scales the leading term by $\alpha^2$, so doubling $n$ roughly quadruples the work.

**Estimating time.** Assume, as a synthetic planning figure, that the loop body runs at rate $r = 10^7\;\text{ops/s}$ in an interpreted language. Then the runtime estimate and its scaling ratio under $n \mapsto \alpha n$ are

$$
T(n) \approx \frac{C(n)}{r} = \frac{49{,}995{,}000}{10^7\;\text{s}^{-1}} \approx 5.0\;\text{s}, \qquad \frac{T(\alpha n)}{T(n)} \approx \alpha^2.
$$

At $n = 100{,}000$ ($\alpha = 10$), it takes about $10^2 = 100$ times longer, roughly $500\;\text{s}$ (about $8$ minutes). The constant (how fast each operation is) matters, but the exponent dominates as data grow.

## Growth rates to recognize

| Pattern | Growth | Example |
|---|---|---|
| single pass over data | $O(n)$ | sum, mean, filter |
| sort | $O(n \log n)$ | ranking genes by $p$-value |
| binary search in sorted data | $O(\log n)$ | find a position in a sorted list |
| all pairs | $O(n^2)$ | pairwise distances, naive duplicate check |
| all subsets | $O(2^n)$ | exhaustive feature selection |

## Data structures change the exponent

**Membership tests.** Checking whether an item is in a Python list of length $n$ scans it sequentially: $O(n)$ per query, averaging $n/2$ comparisons per match (and $n$ for misses). Checking $q = 10{,}000$ identifiers against a list of $n = 1{,}000{,}000$ costs roughly

$$
C_{\text{list}}(n, q) \approx q \cdot \frac{n}{2} = 10^4 \times \frac{10^6}{2} = 5.0 \times 10^9\;\text{comparisons},
$$

about $500\;\text{s}$ ($8$ minutes) at the assumed rate $r = 10^7\;\text{ops/s}$. A `set` or `dict` uses hashing: each lookup is $O(1)$ on average, so building the hash table once and running $q$ queries costs $O(n + q)$ overall — about $10{,}000$ lookup operations once built, effectively instant. Converting the list to a set costs $O(n)$ once and pays for itself after a handful of queries.

**Sorting plus binary search.** If data are sorted once in $O(n \log n)$ time, binary search halves the remaining search interval at every comparison ($S(n) = S(\lfloor n/2 \rfloor) + 1$), giving a worst-case bound of

$$
S(n) \le \lceil \log_2 n \rceil \implies S(10^6) \le \lceil \log_2(10^6) \rceil = \lceil 19.93 \rceil = 20\;\text{steps},
$$

instead of up to $1{,}000{,}000$ sequential comparisons.

**Spatial structures.** For "pairs closer than a threshold $R$", binning points into a grid with cell width $R$ means each point is compared only with points in its own cell and adjacent neighbor cells ($3^d$ cells in $d$ dimensions); for evenly spread points at bounded density, this reduces the cost from $O(n^2)$ to near $O(n)$.

**Vectorization.** Libraries such as NumPy execute loops in compiled code. The operation count $C(n)$ is unchanged, but the per-operation cost $c$ can drop by one to two orders of magnitude compared with a Python loop. Vectorization changes the constant factor, not the asymptotic exponent: an $O(n^2)$ algorithm vectorized is still $O(n^2)$ and can run out of memory building an $n \times n$ array ($8 n^2$ bytes in float64).

## When to optimize

Measure first. A profiler shows where time is actually spent, which is often not where it was expected. Optimize the part that dominates, keep the slow, obviously correct version as a test reference (see the testing lesson), and check that the fast version gives the same answers. Readable code that finishes in time is better than fast code that is wrong.

## Common mistakes

- Testing speed on a small sample and assuming linear scaling.
- Using `in` on a large list inside a loop.
- Building an $n \times n$ matrix when only nearby pairs are needed.
- Optimizing before profiling, or without a correctness check.

## Worked example

**Problem.** A pipeline deduplicates sample IDs by checking each new ID against a growing list. It takes $2\;\text{s}$ for $n_1 = 5{,}000$ IDs. Roughly how long for $n_2 = 50{,}000$, and what fixes it?

**Step 1.** Each check scans the list accumulated so far, so the total work is $\sum_{k=0}^{n-1} k \approx \frac{1}{2}n^2 = O(n^2)$.

**Step 2.** Scaling the input size by $\alpha = n_2 / n_1 = 10$ multiplies quadratic work by $\alpha^2 = 100$:

$$
T_{\text{list}}(n_2) \approx T_{\text{list}}(n_1)\left(\frac{n_2}{n_1}\right)^2 = 2\;\text{s} \times 10^2 = 200\;\text{s}.
$$

**Step 3.** Keeping seen IDs in a `set` makes each membership check $O(1)$ on average, so total work becomes $O(n)$: $50{,}000$ IDs take roughly $10$ times as long as $5{,}000$ under the set-based code, a fraction of a second. Confirm by timing both versions on the same input and checking that they produce the same output.

## Limits of this lesson

The operation rate is a synthetic planning number; real speed depends on language, hardware, memory access and libraries. Big-O describes asymptotic growth, not exact wall-clock times.
