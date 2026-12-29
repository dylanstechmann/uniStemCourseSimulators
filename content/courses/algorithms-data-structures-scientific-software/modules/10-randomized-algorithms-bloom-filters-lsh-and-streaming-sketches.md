# Randomized Algorithms, Bloom Filters, Locality-Sensitive Hashing & Streaming Sketches

## Learning aims

High-throughput DNA sequencers, mass spectrometers, and continuous robotics telemetry streams generate billions of unique $k$-mers, spectral peaks, and frame signatures—far too large to fit inside exact hash tables in workstation RAM! Storing $10^9$ exact 64-bit keys in a hash table with $50\%$ load factor requires $> 16\ \mathrm{GB}$ of memory just for the keys before any metadata. Yet scientific pipelines frequently tolerate a tiny, mathematically bounded **one-sided false-positive error** (say $0.8\%$) or a $3\%$ cardinality estimate error in exchange for **$10\times$–$100\times$ memory compression** and $O(1)$ cache-resident streaming updates!

This module distinguishes **Las Vegas** from **Monte Carlo** randomized algorithms and derives exact closed-form sizing and accuracy bounds for the four workhorse probabilistic data structures of modern scientific computing: **Bloom filters** (optimal hash count $k^* = (m / n)\ln 2$, false-positive probability $p_{\mathrm{fp}}$, and true-negative specificity), **MinHash Locality-Sensitive Hashing (LSH)** S-curve banding $P(s) = 1 - (1 - s^r)^b$, **Count–Min Sketches** ($w = \lceil e / \varepsilon \rceil$, $d = \lceil \ln(1 / \delta) \rceil$), and **HyperLogLog** cardinality estimators ($\mathrm{RSE} \approx 1.04 / \sqrt{m}$).

## Las Vegas versus Monte Carlo randomization

Randomized algorithms inject private random bits independent of the input to defeat worst-case adversaries (like sorted quicksort inputs or HashDoS collision floods) or compress massive state spaces:

- **Las Vegas algorithms** (e.g., Randomized Quicksort, Randomized Quickselect, Universal Hashing) **always return the exact correct output**; randomness governs only their **runtime**, which stays fast with high probability on *every* input.
- **Monte Carlo algorithms** (e.g., Bloom filters, Count–Min sketches, Miller–Rabin primality tests, MinHash LSH) run in **strict deterministic bounded time/space**, trading a small, controllable **error probability** $\delta$ or $\varepsilon$ that can be amplified exponentially small by independent repetition.

## Derivation: Bloom filters, LSH banding, Count–Min sketches, and HyperLogLog

### 1. Bloom filter false-positive probability, specificity, and optimal $k^*$

A **Bloom filter** represents a set $S$ of $n$ keys inside a bit array of length $m$ bits (initially all $0$) using $k$ independent uniform hash functions $h_1, \dots, h_k : U \to \{0, \dots, m - 1\}$. Inserting $x$ sets all $k$ bits $B[h_j(x)] \leftarrow 1$; querying $y$ returns **"possibly in $S$"** iff all $k$ bits $B[h_j(y)]$ equal $1$, and **"definitely not in $S$"** if any bit is $0$.

- **Zero false negatives:** Because bits are only ever set from $0$ to $1$ (never cleared!), every inserted key $x \in S$ always has all $k$ bits equal to $1$. (Naively clearing bits to support deletion destroys shared bits of colliding keys and immediately introduces false negatives—requiring a **Counting Bloom Filter** if deletions are needed!)
- **False-positive probability $p_{\mathrm{fp}}$:** After inserting $n$ keys ($k n$ independent random bit probes), the probability that a fixed bit remains $0$ is $(1 - 1 / m)^{k n} \approx e^{-k n / m}$. A non-member query $y \notin S$ triggers a false positive when all $k$ of its hashed bits happen to be $1$:

$$
p_{\mathrm{fp}} \approx \left(1 - e^{-k n / m}\right)^k, \qquad \text{Specificity (true-negative rate)} = 1 - p_{\mathrm{fp}}.
$$

To minimize $p_{\mathrm{fp}}$ for a fixed bits-per-key budget $m / n$, let $q = e^{-k n / m}$ so $k = -(m / n)\ln q$ and $\ln p_{\mathrm{fp}} = -(m / n)(\ln q)\ln(1 - q)$. By symmetry around $q = 1 / 2$ (half the bit array filled with ones!), $\ln p_{\mathrm{fp}}$ attains its unique global minimum at $q^* = 1 / 2$, giving exact optimal hash count and minimum false-positive rate:

$$
k^* = \frac{m}{n}\ln 2 \approx 0.6931\,\frac{m}{n}, \qquad p_{\mathrm{fp}}^* = \left(\frac{1}{2}\right)^{k^*} \approx (0.6185)^{m / n}.
$$

Notice the practical rule of thumb: **$10$ bits per key** ($1.25$ bytes/key!) with $k = 7$ hashes achieves $p_{\mathrm{fp}} = 0.8194\%$ ($99.1806\%$ true-negative specificity)—over $10\times$ smaller than storing 64-bit hashes!

### 2. MinHash and Locality-Sensitive Hashing (LSH) S-curve banding

To find near-duplicate molecular fingerprints or genomic $k$-mer sets in high dimensions where KD-trees fail (Module 5), **MinHash** hashes each set $A$ via $b \cdot r$ random permutations; by symmetry, the collision probability of two sets equals their exact **Jaccard similarity** $s = |A \cap B| / |A \cup B|$.

Partitioning a signature vector of length $b r$ into **$b$ independent bands of $r$ rows each** hashes each band into a bucket. Two sets become a candidate pair if they match identically across **all $r$ rows in at least one of the $b$ bands**:
- Probability all $r$ rows match in one band: $s^r$.
- Probability a band fails to match: $1 - s^r$.
- Probability *none* of the $b$ bands match: $(1 - s^r)^b$.
- Candidate pair collision probability (the **LSH S-curve**):

$$
P_{\mathrm{cand}}(s) = 1 - \left(1 - s^r\right)^b, \qquad s_{\mathrm{thresh}} \approx \left(\frac{1}{b}\right)^{1 / r}.
$$

Tuning $(b, r)$ sharpens the step transition right around any target similarity threshold $s_{\mathrm{thresh}}$, slashing $O(N^2)$ pairwise comparisons down to sublinear retrieval!

### 3. Count–Min Sketch $(\varepsilon, \delta)$ frequency guarantees

To track item frequencies $a_i \ge 0$ in a nonnegative stream (total count $\|a\|_1 = \sum_i a_i$) using sublinear memory, a **Count–Min Sketch** maintains a $d \times w$ matrix of integer counters with $d$ pairwise-independent hash functions. Each arrival of item $i$ increments $C[j, h_j(i)]$ across all $j = 1, \dots, d$; querying returns $\hat{a}_i = \min_{1 \le j \le d} C[j, h_j(i)] \ge a_i$ (one-sided overestimation only!).

In any single row $j$, expected collision noise from other items is $E[X_j] \le \|a\|_1 / w$. Setting $w = \lceil e / \varepsilon \rceil$ gives Markov bound $\Pr[X_j \ge \varepsilon \|a\|_1] \le 1 / e$. Taking the minimum across $d = \lceil \ln(1 / \delta) \rceil$ independent rows multiplies failure probabilities across rows:

$$
\Pr\bigl[\hat{a}_i - a_i \ge \varepsilon\,\|a\|_1\bigr] \le \left(\frac{1}{e}\right)^d \le \delta \qquad \text{for } w = \left\lceil \frac{e}{\varepsilon} \right\rceil,\;\; d = \left\lceil \ln\!\left(\frac{1}{\delta}\right) \right\rceil.
$$

### 4. HyperLogLog (HLL) streaming distinct-element estimation

Counting exact distinct elements ($F_0$) in a stream requires $\Omega(n)$ bits deterministically. **HyperLogLog** hashes each key uniformly to a bit string, uses the first $p$ bits to select one of $m = 2^p$ registers, and records the maximum position $\rho$ of the first leading `1` bit among the remaining bits in that register (storing only 5–6 bits per register!). Combining all $m$ registers via a bias-corrected **harmonic mean** suppresses outlier spikes and achieves relative standard error:

$$
\mathrm{RSE}_{\mathrm{HLL}} \approx \frac{1.04}{\sqrt{m}}.
$$

Just $m = 1024$ registers ($\approx 768$ bytes total!) estimates billion-element stream cardinalities within $3.25\%$ standard error!

## Fully worked example

Evaluate five benchmark randomized sketch calculations matching our Module 10 practice bank:

1. **Bloom filter optimal hash count ($m / n = 10.0$ bits/key):**
   $$
   k^* = (10.0)\ln 2 = 10.0 \times 0.693147 = 6.931 \approx 7\text{ hash functions}.
   $$
   (At $m / n = 16.0$ bits/key, $k^* = 16.0 \ln 2 = 11.090 \approx 11$ hash functions.)

2. **Bloom filter true-negative specificity ($m / n = 10.0$, $k = 7$):**
   With $k n / m = 0.700$, $p_{\mathrm{fp}} = (1 - e^{-0.700})^7 = (0.503415)^7 = 0.008194$ ($0.8194\%$), yielding true-negative rejection specificity:
   $$
   \text{Specificity} = 100(1 - 0.008194) = 99.1806\%.
   $$
   (Because the complement is only $0.8194\%$, grading applies a tight complement-scaled tolerance of $0.20\%$ so $100\%$ is strictly rejected!)

3. **Count–Min Sketch minimum integer width ($\varepsilon = 0.0100$):**
   $$
   w = \left\lceil \frac{e}{0.0100} \right\rceil = \lceil 271.828 \rceil = 272\text{ columns}.
   $$

4. **MinHash LSH candidate pair probability ($b = 4$ bands, $r = 2$ rows, Jaccard $s = 0.500$):**
   $$
   100\,P_{\mathrm{cand}}(0.500) = 100\Bigl(1 - \bigl(1 - 0.500^2\bigr)^4\Bigr) = 100\bigl(1 - 0.75^4\bigr) = 100(1 - 0.316406) = 68.36\%.
   $$

5. **HyperLogLog relative standard error ($m = 1024$ registers):**
   With $\sqrt{1024} = 32$:
   $$
   \mathrm{RSE} = 100\,\frac{1.04}{32} = 3.25\%.
   $$

## Regimes and model breakdown

Probabilistic sketches require strict operational guardrails in scientific software:

- **Bloom filter capacity overflow:** Doubling inserted keys $n \to 2 n$ in a fixed-$m$ Bloom filter does NOT double $p_{\mathrm{fp}}$—it explodes non-linearly! For `R_PIPE_1` ($m/n = 10, k = 7$), doubling $n$ jumps $p_{\mathrm{fp}}$ from $0.8194\%$ to $13.78\%$ ($16.8\times$ worse, analyzed in Module 16)!
- **Signed updates break Count–Min guarantees:** Standard Count–Min assumes nonnegative increments $a_i \ge 0$; streams with negative deletions require a **Count Sketch** (taking the *median* of signed inner products) instead of the minimum.
- **Independent-hash correlation & adversarial queries:** Reusing weak linear-congruential hashes correlates Bloom filter bits; production systems use Kirsch–Mitzenmacher double hashing ($h_1(x) + j h_2(x) \bmod m$) backed by strong keyed 128-bit hashes (SipHash / XXH3).

All probabilistic bounds, synthetic streaming counts, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
