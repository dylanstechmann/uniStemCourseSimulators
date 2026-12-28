# Case Analysis: Worst-Case Adversarial Inputs, Race-Condition Audits & Safety-Critical Scope Boundaries

## Learning aims

A scientific pipeline benchmark that reproduces a nominal latency reading to three significant figures can still diagnose the completely wrong engineering failure—leading a team to rewrite a lock-free queue while an adversarial hash-collision attack stays wide open, or vice versa! Across performance debugging and reliability auditing, engineers routinely hit **structural parameter non-identifiability**: measuring wall-clock latency at a single batch size $x_0$ and fixed thread count $P_0$ lumps algorithmic quadratic slowdown $a_{\mathrm{hash}} x_0^2$ and thread-contention serialization $b_{\mathrm{lock}} P_0$ into one scalar sum, leaving the sensitivity Jacobian strictly rank-deficient! Meanwhile, rare non-deterministic **concurrency data races (Heisenbugs)** escape casual 10-run CI checks effortlessly unless quantified probabilistically and hunted with sanitizers and deterministic schedule replay.

This culminating case analysis proves **Jacobian rank-1 degeneracy** at a single benchmark operating point $(x_0, P_0)$, computes exact **discrimination signal-to-noise ratios (SNR)** separating adversarial-hashing **Model M1** from mutex-contention **Model M2** across orthogonal input-scaling (**Probe A**) and single-thread isolation (**Probe B**) experiments, quantifies **rare race-condition detection probability** across stress-test runs, enforces **conservative worst-case dual defenses** before probes run, and closes our fourteen-week curriculum with an unambiguous **non-safety-critical software scope audit** (NO DO-178C / IEC 62304 / ISO 26262 / IEC 61508).

## Case narrative: one $28.0\ \mathrm{ms}$ latency regression, two conflicting root causes

During an autonomous-lab integration rehearsal processing batch size $x_0 = 2.00$ (measured in thousands of keyed telemetry records, so $x_0^2 = 4.00$) across $P_0 = 4$ worker threads, an ingestion stage regresses to mean wall-clock latency $T_{\mathrm{obs}} = 28.00\ \mathrm{ms}$ with repeated-trial timing noise standard deviation $\sigma_T = 0.250\ \mathrm{ms}$. Modeling the stage with a two-parameter linear-in-parameters latency law separating quadratic hash-bucket chaining from linear per-thread mutex contention gives:

$$
T(x, P) = a_{\mathrm{hash}}\,x^2 + b_{\mathrm{lock}}\,P.
$$

Two sub-teams propose diametrically opposite diagnoses that both match the baseline observation $(x_0 = 2.00,\; P_0 = 4)$ identically:

- **Model M1 (Adversarial hash-collision $\Theta(n^2)$ blow-up / clean low-contention locking):** Assigns $a_{\mathrm{hash},1} = 6.00\ \mathrm{ms/k^2}$ and $b_{\mathrm{lock},1} = 1.00\ \mathrm{ms/thread}$, predicting $6.00(4.00) + 1.00(4) = 24.00 + 4.00 = 28.00\ \mathrm{ms}$—exact match!
- **Model M2 (Mutex lock-contention serialization / clean $O(1)$ hashing):** Assigns $a_{\mathrm{hash},2} = 1.00\ \mathrm{ms/k^2}$ and $b_{\mathrm{lock},2} = 6.00\ \mathrm{ms/thread}$, predicting $1.00(4.00) + 6.00(4) = 4.00 + 24.00 = 28.00\ \mathrm{ms}$—identical match!

Notice the dramatic operational stakes: if Team 1 is right, a $1.5\times$ larger laboratory batch ($x_1 = 3.00\ \mathrm{k}$) explodes runtime to **$58.00\ \mathrm{ms}$** (consuming nearly the entire $60.0\ \mathrm{ms}$ pipeline budget on one ingestion step!) and demands **keyed universal hashing (SipHash) or tree-bucket fallback**; whereas if Team 2 is right, $x_1 = 3.00\ \mathrm{k}$ stays at **$33.00\ \mathrm{ms}$** while adding threads worsens contention—demanding **per-thread lock-free sharding and `alignas(64)` cache-line padding**!

## Derivation: Jacobian rank deficiency, orthogonal probes, and rare race-detection bounds

### 1. Structural rank-1 non-identifiability at a single $(x_0, P_0)$ operating point

Assemble the unknown parameter vector $\boldsymbol{\theta} = [a_{\mathrm{hash}},\; b_{\mathrm{lock}}]^\top \in \mathbb{R}^2$. At the single operating point $(x_0 = 2.00,\; P_0 = 4)$, the scalar observation $y_0 = x_0^2 a_{\mathrm{hash}} + P_0 b_{\mathrm{lock}}$ has $1 \times 2$ sensitivity Jacobian:

$$
\mathbf{J}_1 = \begin{bmatrix} \dfrac{\partial y_0}{\partial a_{\mathrm{hash}}} & \dfrac{\partial y_0}{\partial b_{\mathrm{lock}}} \end{bmatrix} = \begin{bmatrix} x_0^2 & P_0 \end{bmatrix} = \begin{bmatrix} 4.00 & 4.00 \end{bmatrix}, \qquad \mathrm{rank}(\mathbf{J}_1) = 1 < 2.
$$

Because $\mathrm{rank}(\mathbf{J}_1) = 1$, the $2 \times 2$ Fisher information matrix $\mathbf{F} = \mathbf{J}_1^\top \mathbf{J}_1 / \sigma_T^2$ is strictly singular ($\det \mathbf{F} = 0$). Running **$100$ repeated benchmark trials** at $(x_0 = 2.00,\; P_0 = 4)$ shrinks standard error on the sum $28.00\ \mathrm{ms}$ by $10\times$ yet appends $100$ linearly dependent rows $[4.00,\; 4.00]$—leaving $\mathrm{rank}(\mathbf{J}) = 1$ forever!

### 2. Full-rank orthogonal probes: input scaling (Probe A) and thread isolation (Probe B)

Breaking structural degeneracy requires perturbing either input scale $x$ at fixed $P_0$ (**Probe A**) or thread count $P$ at fixed $x_0$ (**Probe B**), producing nonsingular $2 \times 2$ Jacobians:

$$
\mathbf{J}_{\mathrm{A}} = \begin{bmatrix} x_0^2 & P_0 \\ x_1^2 & P_0 \end{bmatrix}, \qquad \det(\mathbf{J}_{\mathrm{A}}) = P_0\bigl(x_0^2 - x_1^2\bigr) \neq 0 \quad (x_1 \neq x_0),
$$

$$
\mathbf{J}_{\mathrm{B}} = \begin{bmatrix} x_0^2 & P_0 \\ x_0^2 & P_1 \end{bmatrix}, \qquad \det(\mathbf{J}_{\mathrm{B}}) = x_0^2\bigl(P_1 - P_0\bigr) \neq 0 \quad (P_1 \neq P_0).
$$

Quantify each probe's statistical discrimination power via dimensionless **model-discrimination SNR**:

$$
\mathrm{SNR}_{\mathrm{disc}} = \frac{\left|T_{\mathrm{M1}} - T_{\mathrm{M2}}\right|}{\sigma_T}.
$$

### 3. Companion concurrency audit: non-deterministic race-condition detection probability

Suppose a subtle Time-of-Check-to-Time-of-Use (TOCTOU) or unsynchronized read-modify-write data race triggers independently with low per-run probability $p_{\mathrm{race}} \in (0, 1)$. Running $N$ independent CI executions observes **zero failures** with probability $(1 - p_{\mathrm{race}})^N$, yielding probability of catching at least one race failure (in `%`):

$$
P_{\mathrm{catch}}(N, p_{\mathrm{race}}) = 100\Bigl(1 - (1 - p_{\mathrm{race}})^N\Bigr)\%.
$$

Crucially, "zero failures in 50 runs" does NOT prove race-freedom: at $p_{\mathrm{race}} = 0.020$, $36.4\%$ of 50-run test suites pass completely green while shipping a live race bug! Production concurrency audits therefore pair stress repetitions with **ThreadSanitizer (TSan)** happens-before vector-clock instrumentation, Rust ownership/Send+Sync static type-checking, and deterministic schedule fuzzing (Loom / Shuttle).

## Fully worked example

Evaluate exact M1-versus-M2 separation across both orthogonal probes ($\sigma_T = 0.250\ \mathrm{ms}$) alongside the rare race-detection calculation matching our Module 17 practice bank:

1. **Orthogonal Probe A — Input-size scaling ($x_1 = 3.00\ \mathrm{k}$, $x_1^2 = 9.00$, fixed $P_0 = 4$):**
   - Determinant check: $\det(\mathbf{J}_{\mathrm{A}}) = 4(4 - 9) = -20 \neq 0$ (full rank 2).
   - Model M1 (adversarial hash-collision blow-up):
     $$
     T_{\mathrm{M1}}(3.00, 4) = (6.00)(9.00) + (1.00)(4) = 54.00 + 4.00 = 58.00\ \mathrm{ms}.
     $$
     (At an intermediate safer probe $x = 2.50\ \mathrm{k}$, $x^2 = 6.25$, M1 predicts $6.00(6.25) + 4.00 = 41.50\ \mathrm{ms}$.)
   - Model M2 (mutex lock contention):
     $$
     T_{\mathrm{M2}}(3.00, 4) = (1.00)(9.00) + (6.00)(4) = 9.00 + 24.00 = 33.00\ \mathrm{ms}.
     $$
   - Separation gap $|58.00 - 33.00| = 25.00\ \mathrm{ms}$, yielding overwhelming discrimination SNR:
     $$
     \mathrm{SNR}_{\mathrm{A}} = \frac{25.00\ \mathrm{ms}}{0.250\ \mathrm{ms}} = 100.0\,\sigma!
     $$

2. **Orthogonal Probe B — Single-thread isolation ($P_1 = 1$, fixed $x_0 = 2.00\ \mathrm{k}$):**
   - Determinant check: $\det(\mathbf{J}_{\mathrm{B}}) = 4(1 - 4) = -12 \neq 0$ (full rank 2).
   - Model M1: $T_{\mathrm{M1}}(2.00, 1) = 24.00 + 1.00 = 25.00\ \mathrm{ms}$.
   - Model M2: $T_{\mathrm{M2}}(2.00, 1) = 4.00 + 6.00 = 10.00\ \mathrm{ms}$.
   - Discrimination SNR: $|25.00 - 10.00| / 0.250 = 15.00 / 0.250 = 60.0\,\sigma$—cleanly separating both models while staying strictly *below* the $28.0\ \mathrm{ms}$ baseline latency!

3. **Rare TOCTOU race detection probability ($p_{\mathrm{race}} = 0.020$, $N = 200$ stress runs):**
   $$
   P_{\mathrm{catch}}(200, 0.020) = 100\bigl(1 - (0.980)^{200}\bigr) = 100(1 - 0.0175879) = 98.241\%.
   $$
   (With a $1.759\%$ residual miss probability, grading applies a tight complement-scaled tolerance of $0.35\%$ so $100\%$ is strictly rejected!)

4. **Conservative dual defense before probe completion:**
   Until Probes A and B resolve M1 versus M2, never average the two models ($a_{\mathrm{hash}} = 3.50,\; b_{\mathrm{lock}} = 3.50$) or assume only one mechanism! Conservative engineering **must enforce BOTH M1's worst-case algorithmic hardening (keyed randomized SipHash + balanced-tree bucket fallback against $\Theta(n^2)$ DoS) AND M2's worst-case concurrency hardening (lock-free sharded counters, cache-line padding, and TSan verification)** while reporting the unresolved attribution interval explicitly.

## Epistemic limits, residual confounders, and safety-critical scope audit

Even a $100.0\,\sigma$ separation between M1 and M2 establishes only **pairwise discrimination inside that two-parameter model family**—never exhaustive root-cause certainty! Three real-world software confounders sit outside $a_{\mathrm{hash}} x^2 + b_{\mathrm{lock}} P$: **garbage-collection or heap-allocator stop-the-world pauses**, **NUMA cross-socket memory bandwidth cliffs** when $P$ crosses a physical socket boundary, and **thermal CPU frequency throttling** across long stress runs—all requiring hardware performance counters (`perf stat`) and isolated pinned-core execution.

Finally, close this fourteen-week curriculum with an unambiguous **safety-critical scope audit**. This entire course package (`algorithms-data-structures-scientific-software`, version `0.2.0`) belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. Every algorithmic benchmark, virtual-lab CSV, synthetic `CU` TCO ledger, and capstone pipeline candidate is strictly `synthetic-original`, unreviewed, and formative-only. Nothing in these seventeen lessons—nor passing any practice item, virtual lab, or five-link capstone audit—confers **DO-178C airborne software assurance**, **IEC 62304 medical-device software lifecycle compliance**, **ISO 26262 automotive functional safety**, **IEC 61508 SIL functional-safety certification**, **clinical or production deployment authorization**, university academic credit, or HR credentialing. Safety-critical software operating on aircraft, medical implants, diagnostic pipelines, industrial robots, or nuclear/chemical controllers requires formal regulatory verification, independent MC/DC qualification, and certified human engineering sign-off strictly outside this educational simulation.
