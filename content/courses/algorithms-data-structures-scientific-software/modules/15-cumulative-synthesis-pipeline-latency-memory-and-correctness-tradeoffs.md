# Cumulative Synthesis: End-to-End Autonomous Lab Pipeline Latency, Memory & Correctness Trade-Offs

## Learning aims

Individual course modules teach clean subsystem equations—BVH/Dijkstra front-end latency, Roofline arithmetic intensity, Brent's work-span parallel makespan, and Bloom filter false-positive probability. In a real autonomous-laboratory software pipeline, however, **every subsystem couples directly into its neighbors**! Dropping cache blocking inside a numerical reconstruction loop does not merely slow Link 2 by $2\times$—it inflates batch parallel work $W_{\mathrm{batch}} = k_{\mathrm{stage}} t_{\mathrm{kern}}$ and cascades straight through Link 3 until end-to-end frame latency breaches its $60.0\ \mathrm{ms}$ deadline. Doubling roadmap edge density in Link 1 lengthens the strictly serial front-end $t_{\mathrm{alg}}$ sitting outside the parallel pool—a bottleneck that adding $8$ or $16$ extra CPU cores can never shrink! And doubling incoming telemetry keys into a fixed-size Bloom filter does not double $p_{\mathrm{fp}}$—it detonates false positives nearly $17\times$ upward!

This cumulative synthesis module chains all five links of our baseline rehearsal pipeline **`R_PIPE_1`** (from Module 15) into one **coupled sensitivity ledger**. You will derive closed-form cross-link partial derivatives, compute exact perturbed outcomes for **cache-blocking loss**, **graph-density surges**, and **Bloom-filter stream overload**, distinguish mean Brent makespan from p99 tail-latency and worst-case correctness hazards, and motivate the adversarial identifiability audit in Module 17.

## Chaining all five pipeline subsystems around baseline `R_PIPE_1`

Recall baseline rehearsal pipeline **`R_PIPE_1`** (which clears all five synthetic screens cleanly):
- **Link 1 (`algorithmic_latency`):** $t_{\mathrm{query}} = 8.00\ \mathrm{ms}$, $t_{\mathrm{graph}} = 10.00\ \mathrm{ms} \implies t_{\mathrm{alg}} = 18.00\ \mathrm{ms}$ ($\le 25.0$), $u_{\mathrm{frame}} = 45.0\%$ ($\le 65.0\%$).
- **Link 2 (`roofline_memory`):** $B = 40.0\ \mathrm{GB/s}$, $I = 5.0\ \mathrm{ops/byte}$, $P_{\mathrm{peak}} = 320.0\ \mathrm{GFLOP/s} \implies P_{\mathrm{att}} = 200.0\ \mathrm{GFLOP/s}$, $W = 4.80\ \mathrm{GFLOP} \implies t_{\mathrm{kern}} = 24.00\ \mathrm{ms}$ ($\le 40.0$), $\eta_{\mathrm{roof}} = 62.5\%$ ($\ge 50.0\%$).
- **Link 3 (`parallel_schedule`):** $k_{\mathrm{stage}} = 4$, $T_\infty = 16.0\ \mathrm{ms}$, $P = 4 \implies W_{\mathrm{batch}} = 96.0\ \mathrm{ms}$, $T_{\mathrm{par}} = 36.00\ \mathrm{ms}$, coupled end-to-end latency $T_{\mathrm{e2e}} = 18.00 + 36.00 = 54.00\ \mathrm{ms}$ ($\le 60.0$), $\eta_{\mathrm{par}} = 66.67\%$ ($\ge 45.0\%$).
- **Link 4 (`probabilistic_memory`):** $m = 80\times 10^6\ \mathrm{bits}$, $n = 8\times 10^6$, $k = 7 \implies p_{\mathrm{fp}} = 0.8194\%$ ($\le 1.00\%$), $M_{\mathrm{tot}} = 330.0\ \mathrm{MB}$ ($\le 512.0$).
- **Link 5 (`software_economics`):** $C_{\mathrm{TCO}} = 780.0\ \mathrm{CU}$ ($\le 900.0$, $C_{\mathrm{lic}} = 0$), $\rho_{\mathrm{cov}} = 94.0\%$ ($\ge 90.0\%$).

## Derivation: cross-link sensitivity elasticities and nonlinear cascades

Substitute Links 1 and 2 directly into Link 3 to expose the unified end-to-end latency equation inside the memory-bound regime ($B I < P_{\mathrm{peak}}$):

$$
T_{\mathrm{e2e}} = \underbrace{c_{\mathrm{node}}\log_2 N + c_{\mathrm{edge}}\frac{E \log_2 V}{1000}}_{t_{\mathrm{alg}}\;\text{(serial Link 1)}} + \underbrace{\frac{k_{\mathrm{stage}}}{P}\left(\frac{1000\,W}{B\,I}\right) + \left(1 - \frac{1}{P}\right)T_\infty}_{T_{\mathrm{par}}\;\text{(coupled Link 2 } \to \text{ Link 3)}}.
$$

Taking exact partial derivatives with respect to key architectural variables yields four stark design laws:

1. **Roofline-to-makespan hyperbolic cascade:** Because $t_{\mathrm{kern}} \propto I^{-1}$ below the ridge point $I^* = 8.0$, cutting arithmetic intensity $I$ in half doubles $t_{\mathrm{kern}}$ and adds $(k_{\mathrm{stage}} / P)\,\Delta t_{\mathrm{kern}}$ directly onto $T_{\mathrm{e2e}}$:
   $$
   \frac{\partial T_{\mathrm{e2e}}}{\partial I} = -\frac{k_{\mathrm{stage}}}{P}\,\frac{1000\,W}{B\,I^2}.
   $$
   Even if you double $P$ to compensate, Link 2 itself still fails $t_{\mathrm{kern}} \le 40\ \mathrm{ms}$ and $\eta_{\mathrm{roof}} \ge 50\%$ AND parallel efficiency $\eta_{\mathrm{par}}$ drops sharply as $(1 - 1/P) T_\infty$ dominates!

2. **Serial front-end & critical-path Amdahl floor:** Pushing $P \to \infty$ drives the parallelizable term to $0$, leaving an **irreducible latency floor**:
   $$
   \lim_{P \to \infty} T_{\mathrm{e2e}}(P) = t_{\mathrm{alg}} + T_\infty.
   $$
   On `R_PIPE_1`, $t_{\mathrm{alg}} + T_\infty = 18.0 + 16.0 = 34.0\ \mathrm{ms}$ regardless of whether you deploy $4$ or $400$ CPU cores! Any graph-density surge inflating $t_{\mathrm{alg}}$ adds **$1:1$ millisecond-for-millisecond** onto $T_{\mathrm{e2e}}$ with zero relief from multi-core hardware.

3. **Nonlinear Bloom filter false-positive explosion:** Differentiating $p_{\mathrm{fp}} = (1 - e^{-k n / m})^k$ with respect to stream load $n$ shows an exponential-power cliff:
   $$
   \frac{\partial p_{\mathrm{fp}}}{\partial n} = \frac{k^2}{m}\,e^{-k n / m}\bigl(1 - e^{-k n / m}\bigr)^{k - 1}.
   $$
   Near the optimal fill point $e^{-k n / m} = 1 / 2$, doubling $n$ moves the exponent from $-0.70$ to $-1.40$, pushing $(1 - e^{-x})^7$ upward by **$16.8\times$**! Reserving headroom in $m$ (or deploying scalable chained Bloom filters) is far cheaper than debugging silent downstream data corruption.

4. **Latency–memory–correctness triangle:** Shrinking memory ($m$ or tile size $b$) simultaneously worsens either probabilistic correctness ($p_{\mathrm{fp}}$) or Roofline bandwidth ($I \propto b$), while skipping property tests ($\rho_{\mathrm{cov}}$) trades short-term engineering hours ($C_{\mathrm{eng}}$) for latent correctness failures!

## Fully worked example

Quantify three concrete multi-subsystem perturbations around baseline `R_PIPE_1` matching our Module 16 practice bank:

1. **Perturbation A — Loss of cache blocking ($I : 5.0 \to 2.5\ \mathrm{ops/byte}$):**
   - Link 2: $P_{\mathrm{att}} = 40.0 \times 2.5 = 100.0\ \mathrm{GFLOP/s}$ ($\eta_{\mathrm{roof}} = 31.25\%$, failing $\ge 50\%$) and $t_{\mathrm{kern}} = 1000(4.80 / 100.0) = 48.00\ \mathrm{ms}$ (failing $\le 40.0\ \mathrm{ms}$).
   - Link 3 cascade: $W_{\mathrm{batch}} = 4(48.00) = 192.0\ \mathrm{ms}$, $T_{\mathrm{par}} = (192.0 - 16.0)/4 + 16.0 = 44.0 + 16.0 = 60.00\ \mathrm{ms}$, driving end-to-end makespan to:
     $$
     T_{\mathrm{e2e}} = 18.00 + 60.00 = 78.00\ \mathrm{ms} \quad (\text{failing } \le 60.0\ \mathrm{ms}!).
     $$
   - (Under a milder partial unblocking to $I = 3.2\ \mathrm{ops/byte}$, $P_{\mathrm{att}} = 128.0\ \mathrm{GFLOP/s}$, $t_{\mathrm{kern}} = 37.50\ \mathrm{ms}$, $W_{\mathrm{batch}} = 150.0\ \mathrm{ms}$, $T_{\mathrm{par}} = (150.0 - 16.0)/4 + 16.0 = 49.50\ \mathrm{ms}$, and $T_{\mathrm{e2e}} = 18.00 + 49.50 = 67.50\ \mathrm{ms}$—notice `t_kern = 37.5 ms` still clears `40 ms`, yet Link 2 fails `eta_roof = 40.0%` AND Link 3 still breaches `60.0 ms`!)

2. **Perturbation B — Roadmap graph density surge ($2\times$ edges, $E : 4000 \to 8000$):**
   - Link 1: $t_{\mathrm{graph}}$ doubles from $10.00$ to $20.00\ \mathrm{ms}$, pushing $t_{\mathrm{alg}} = 8.00 + 20.00 = 28.00\ \mathrm{ms}$ (failing $\le 25.0\ \mathrm{ms}$) and $u_{\mathrm{frame}} = 70.0\%$ (failing $\le 65.0\%$).
   - Link 3 cascade (with Link 2 untouched, $T_{\mathrm{par}} = 36.00\ \mathrm{ms}$):
     $$
     T_{\mathrm{e2e}} = 28.00 + 36.00 = 64.00\ \mathrm{ms} \quad (\text{failing } \le 60.0\ \mathrm{ms}!).
     $$
   - Remediation requires tightening graph pruning (consistent A\* / hierarchical contraction) or parallelizing independent queries—not merely buying more cores for Link 3!

3. **Perturbation C — Streaming Bloom filter overload ($2\times$ keys, $n : 8\times 10^6 \to 16\times 10^6$ at fixed $m = 80\times 10^6$, $k = 7$):**
   - Exponent doubles from $0.700$ to $1.400$:
     $$
     p_{\mathrm{fp}} = 100\bigl(1 - e^{-1.400}\bigr)^7 = 100(0.753403)^7 = 13.78\% \quad (16.8\times\text{ baseline } 0.8194\%!),
     $$
     shattering the $1.00\%$ ceiling and dropping true-negative specificity from $99.18\%$ down to $86.22\%$!

## Regimes and model breakdown

Mean-value steady-state models hide two severe production failure mechanisms that bridge directly into Module 17's case study:

- **Tail latency (p99/p99.9) vs. mean makespan:** Garbage-collection pauses, OS scheduler preemptions, dynamic hash-table resizes (Module 2), and cold page faults can keep *mean* $T_{\mathrm{e2e}}$ below $54\ \mathrm{ms}$ while sporadic p99.9 frames spike past $250\ \mathrm{ms}$!
- **Hidden root-cause ambiguity:** When an integrated pipeline suddenly regresses by $+20\ \mathrm{ms}$ at a fixed batch size and core count, observing one scalar latency metric cannot tell you whether an **adversarial quadratic input** hit a hash/sort kernel OR a **lock-contention race** stalled the thread pool—setting up Module 17's Jacobian identifiability audit!

All coupled pipeline perturbations, synthetic elasticities, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 certification and no academic credit.
