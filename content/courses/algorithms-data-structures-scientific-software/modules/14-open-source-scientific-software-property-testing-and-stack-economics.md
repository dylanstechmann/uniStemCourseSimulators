# Open-Source Scientific Software Engineering: Property Testing, Reproducibility & Zero-License Stack Economics

## Learning aims

Fast algorithms are useless—and scientifically hazardous—if subtle edge-case bugs corrupt silent floating-point outputs, unpinned library updates change results six months after publication, or prohibitive commercial seat licenses lock student researchers and open autonomous laboratories out of reproducing experiments! Example-based unit tests (`assert sort([3, 1, 2]) == [1, 2, 3]`) catch only the tiny handful of edge cases an author thought to write down, missing integer overflows, NaN propagation, duplicate-key pivot traps, and associativity drift.

This module formalizes modern **open-source scientific software engineering**: **property-based testing** (QuickCheck/Hypothesis random generation + counterexample shrinking) and **metamorphic testing** (solving the scientific oracle problem when no closed-form exact answer exists), **cryptographic reproducibility contracts** (pinned lockfiles, fixed PRNG seeds, content-addressed SHA-256 input/output manifests, and containerized builds), **zero-license open-source scientific stack total-cost-of-ownership (TCO) economics** against per-seat proprietary suites, and the explicit **regulatory separation** between hobby/research open-source testing and safety-critical software assurance (DO-178C / IEC 62304 / ISO 26262 / IEC 61508).

## Property-based testing, metamorphic relations, and reproducibility contracts

### 1. Property-based testing and counterexample shrinking

Rather than asserting hardcoded input-output examples, **property-based testing** declares universal mathematical invariants that must hold across *all* valid inputs and uses a seeded generator to probe hundreds or thousands of edge cases automatically:
- **Sorting invariants:** output is non-decreasing AND is an exact multiset permutation of input (preserving every duplicate!).
- **Data-structure representation invariants:** after any random sequence of inserts/deletes, a Red-Black tree still obeys identical black-height on every root-to-leaf path, a min-heap still satisfies $H[\mathrm{parent}(i)] \le H[i]$, and a max-flow solution still satisfies flow conservation, capacity bounds, and residual cut equality $|f^*| = c(S^*, T^*)$.
- **Automatic shrinking:** The instant a random 200-element input violates an invariant, the framework systematically shrinks it down to a minimal 3-element counterexample (such as `[0, -0.0, NaN]`) that makes root-cause debugging immediate!

### 2. Metamorphic testing when no exact ground-truth oracle exists

Scientific simulations (nonlinear PDE solvers, Monte Carlo dose kernels, biological aligners on novel genomes) suffer the **oracle problem**: you often do not know the exact analytical solution on complex real inputs! **Metamorphic testing** bypasses the oracle problem by verifying exact algebraic **metamorphic relations** between related runs:
- **Permutation invariance:** Shuffling vertex labels in an undirected graph must leave MST total weight and max-flow value strictly identical!
- **Affine scaling / symmetry:** Doubling all nonnegative edge weights in a shortest-path graph must exactly double every shortest-path distance while preserving optimal paths; reversing both biological sequences $X, Y$ must preserve exact Needleman–Wunsch global alignment score!

### 3. Reproducible scientific software contracts

An analysis result is computationally reproducible only when four artifacts travel together in version control:
1. **Pinned dependency lockfile** (exact package versions and cryptographic wheel/source hashes, never unpinned `numpy>=1.0`);
2. **Explicit deterministic PRNG seeds** (and fixed reduction trees for parallel floating-point sums, Module 12);
3. **Content-addressed SHA-256 manifests** fingerprinting input CSVs, configuration files, and software commit hashes;
4. **Automated continuous integration (CI)** executing unit, property, and metamorphic regression suites cleanly on every change.

## Derivation: property-test detection probability and zero-license stack TCO economics

### 1. Probabilistic bug-detection power of random property trials

Suppose an unverified invariant edge case occurs on fraction $p \in (0, 1)$ of inputs drawn from a well-designed generator (skewed toward boundaries, duplicates, empty slices, and extreme exponents). Across $N$ independent property-test trials, the probability of missing the bug on all $N$ trials is $(1 - p)^N$, giving detection probability (in `%`):

$$
P_{\mathrm{detect}}(N, p) = 100\Bigl(1 - (1 - p)^N\Bigr)\%.
$$

Inverting for the required trial budget $N$ to reach target confidence $1 - \delta$ (e.g., $99\%$ confidence, $\delta = 0.01$) yields:

$$
N \ge \left\lceil \frac{\ln \delta}{\ln(1 - p)} \right\rceil.
$$

Notice a vital limitation: as $p \to 0$ (e.g., a 1-in-$10^6$ race condition or a specific 32-bit key collision), random testing alone struggles to reach $100\%$ certainty—complementing property testing with explicit adversarial fuzzing, sanitizers (ASan/UBSan/TSan), and mathematical invariant proofs is essential!

### 2. Amortized open-source stack cost and proprietary break-even seat count

Compare two synthetic 3-year or annual scientific compute software models using arbitrary **synthetic unitless currency (`CU`)** (explicitly NOT live vendor quotes!):
- **Open-source zero-license stack (Python / Rust / C++ / GCC / LLVM / OpenBLAS / SciPy):** Incurs upfront engineering, CI, and container-packaging non-recurring engineering cost $C_{\mathrm{NRE}}$ (`CU`) plus modest per-workstation annual support/operations cost $C_{\mathrm{run}}$ (`CU/seat`), with **$0$ per-seat license fees**. Across $N$ workstations/seats, amortized per-seat cost declines hyperbolically:

$$
C_{\mathrm{seat,OSS}}(N) = C_{\mathrm{run}} + \frac{C_{\mathrm{NRE}}}{N}.
$$

- **Proprietary commercial scientific software suite:** Charges recurring per-seat license fee $C_{\mathrm{prop}}$ (`CU/seat`) with negligible local setup NRE. Equating total open-source cost $C_{\mathrm{NRE}} + N C_{\mathrm{run}}$ to proprietary cost $N C_{\mathrm{prop}}$ solves directly for the **break-even seat count** $N_{\mathrm{BE}}$:

$$
N_{\mathrm{BE}} = \frac{C_{\mathrm{NRE}}}{C_{\mathrm{prop}} - C_{\mathrm{run}}} \qquad (C_{\mathrm{prop}} > C_{\mathrm{run}}).
$$

Beyond $N > N_{\mathrm{BE}}$ seats (or multi-year deployments where per-seat licenses renew annually while open-source $C_{\mathrm{NRE}}$ is paid once!), zero-license open-source stacks both eliminate vendor lock-in and preserve transparent source inspectability—a huge advantage for reproducible open science!

## Fully worked example

Evaluate five benchmark software-engineering and stack-economics calculations matching our Module 14 practice bank:

1. **Amortized open-source stack cost per workstation ($C_{\mathrm{NRE}} = 3600\ \mathrm{CU}$, $C_{\mathrm{run}} = 20.0\ \mathrm{CU/seat}$, $N = 20$ seats):**
   $$
   C_{\mathrm{seat,OSS}}(20) = 20.0 + \frac{3600}{20} = 20.0 + 180.0 = 200.0\ \mathrm{CU/seat}.
   $$
   (Scaling the lab to $N = 60$ seats amortizes NRE threefold to $C_{\mathrm{seat,OSS}}(60) = 20.0 + 3600 / 60 = 80.0\ \mathrm{CU/seat}$!)

2. **Property-test bug-detection probability ($p = 0.030$, $N = 100$ trials):**
   $$
   P_{\mathrm{detect}}(100, 0.030) = 100\bigl(1 - (0.970)^{100}\bigr) = 100(1 - 0.0475525) = 95.245\%.
   $$
   (Notice the uncaptured failure complement is $4.755\%$; numerical grading applies a tight complement-scaled tolerance of $0.50\%$ so $100\%$ is strictly rejected!)

3. **Open-source versus proprietary seat break-even ($C_{\mathrm{NRE}} = 6400\ \mathrm{CU}$, $C_{\mathrm{run}} = 200\ \mathrm{CU/seat}$, $C_{\mathrm{prop}} = 1800\ \mathrm{CU/seat}$):**
   Annual per-seat savings is $1800 - 200 = 1600\ \mathrm{CU/seat}$, giving exact break-even:
   $$
   N_{\mathrm{BE}} = \frac{6400}{1800 - 200} = \frac{6400}{1600} = 4.00\text{ workstations}.
   $$
   Every seat beyond $4$ generates $1600\ \mathrm{CU}$/year net savings while keeping full source auditability!

4. **Reproducibility contract check:** Combining pinned lockfiles, fixed PRNG seeds, SHA-256 input manifests, and metamorphic property tests catches regression drift deterministically across Linux/x86/ARM build runners.

5. **Hidden maintenance cost awareness:** Setting $C_{\mathrm{run}} = 0$ naively underestimates real open-source TCO; responsible engineering budgets explicit ongoing CI, security-patching, and upstream maintenance hours inside $C_{\mathrm{ci}}$ and $C_{\mathrm{eng}}$ (enforced in Link 5 of our Capstone, Module 15).

## Regimes and model breakdown

Three engineering and regulatory boundaries separate open-source scientific research software from certified safety-critical systems:

- **Zero-license does NOT mean zero-cost:** Open-source stacks avoid commercial per-seat royalties yet require disciplined internal engineering ($C_{\mathrm{eng}}$), CI compute ($C_{\mathrm{ci}}$), and dependency hygiene; neglecting test coverage (`rho_cov < 90%`, Capstone `P_PIPE_3`) produces brittle, unreproducible code.
- **Probabilistic testing is not formal proof:** Passing $10{,}000$ Hypothesis property tests raises confidence dramatically yet never constitutes mathematical completeness or exhaustive state-space verification.
- **Strict non-safety-critical scope boundary:** Standard open-source unit/property testing and synthetic `CU` TCO comparisons explicitly **exclude** the rigorous requirements traceability, Modified Condition/Decision Coverage (MC/DC), independent verification, and tool qualification mandated by **DO-178C** (airborne software), **IEC 62304** (medical-device software), **ISO 26262** (automotive), and **IEC 61508** (industrial functional safety).

All cost buckets (`CU`), synthetic bug rates, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 certification and no academic credit.
