# Capstone Project Guide: Synthetic Autonomous-Lab Scientific Software Pipeline Integration Audit

## Project purpose, context, and non-safety-critical scope

Real scientific and autonomous-laboratory software pipelines almost never miss real-time deadlines or corrupt experimental logs because one textbook sort routine had an off-by-one loop bound. They fail at the **system interfaces** connecting spatial geometry indexing, shortest-path graph planning, cache-blocked numerical kernels, work-span parallel DAG schedulers, probabilistic streaming deduplication filters, and long-term open-source maintenance budgets. Leaving a dense matrix reconstruction kernel unblocked slashes arithmetic intensity below the workstation Roofline ridge point, doubling single-core kernel runtime $t_{\mathrm{kern}}$ and cascading straight through Brent's parallel DAG schedule until end-to-end makespan $T_{\mathrm{e2e}}$ misses its $60.0\ \mathrm{ms}$ frame target—even when extra CPU cores are added. Trimming memory or licensing costs by shrinking a Bloom filter bit-array or cutting automated property tests passes the nominal RAM and `CU` caps while letting false-positive deduplication errors ($p_{\mathrm{fp}} > 1.00\%$) and untested edge cases ($\rho_{\mathrm{cov}} < 90.0\%$) silently corrupt experimental workflows.

This optional, ungraded capstone project integrates all fourteen weeks of our curriculum into one **five-link systems integration audit** of synthetic **open-source autonomous-lab scientific software pipeline candidates** executing a standardized frame of 3D spatial collision pruning, sparse roadmap planning, blocked numerical reconstruction, multi-core DAG scheduling, and high-throughput telemetry deduplication. Every candidate parameter, bandwidth ceiling, Bloom sizing, and `CU` cost figure is strictly `synthetic-original` and belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is unreviewed, formative-only, non-safety-critical, and strictly non-operational. Passing all five algebraic screens confers **NO DO-178C airborne software assurance**, **NO IEC 62304 medical-device software lifecycle compliance**, **NO ISO 26262 or IEC 61508 functional-safety sign-off**, **NO clinical or production deployment authorization**, zero academic credit, and zero HR credentialing. Your deliverable is a reproducible five-link Python or spreadsheet screening pipeline paired with a concise engineering memo saved privately in Case Studio milestones M1 through M5.

## Dataset map and synthetic provenance

Two `synthetic-original` LF-only CSV tables in `assignments/` drive the capstone workflow:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal software pipelines (`R_PIPE_1` and `R_PIPE_2`) whose complete step-by-step arithmetic appears in the separate worked reference `assignments/capstone-worked-example.md`. Verify your audit script against both rehearsal candidates first so every scaling factor (`ms` conversion on GFLOP/GFLOP/s, bits-to-megabytes conversion $8{,}000{,}000\ \mathrm{bits/MB}$, and cross-link propagation of $t_{\mathrm{alg}}$ and $t_{\mathrm{kern}}$ into Link 3) is confirmed before evaluating candidate rows.
- `assignments/capstone-candidates.csv` supplies four evaluation pipelines (`P_PIPE_1` through `P_PIPE_4`) engineered to isolate cascading algorithmic/Roofline failures, unique balanced optimality, dual-sided Bloom and test-coverage failures, and over-serialized parallel-efficiency / RAM / proprietary-license failures.

Both CSV files share twenty-five columns: `candidate_id`, `data_status`, `c_node_ms`, `log2_N`, `c_edge_ms`, `E_edges`, `log2_V`, `T_frame_ms`, `B_GB_s`, `I_op_B`, `P_peak_GFLOPS`, `W_GFLOP`, `k_stage`, `T_span_ms`, `P_cores`, `k_hash`, `n_items`, `m_bits`, `M_ws_MB`, `C_hw_CU`, `C_eng_CU`, `C_ci_CU`, `C_lic_CU`, `rho_cov_pct`, and `notes`. Every row is explicitly tagged `data_status = synthetic-original`.

## Derivation: the five coupled scientific-pipeline screening equations

Evaluate all five links independently from raw CSV columns and emit five separate boolean pass/fail verdicts. Never collapse distinct architectural bottlenecks into one weighted composite score: an inexpensive zero-license pipeline that clears `T_e2e = 54.0 ms` while silently dropping $4.66\%$ of novel assay frames via Bloom false positives or leaving $16\%$ of core invariants untested still fails as a trustworthy scientific software stack.

### Link 1: Algorithmic & graph-query real-time budget (`algorithmic_latency`)

A front-end perception and planning frame queries a balanced BVH / KD-tree over $N$ spatial primitives (cost $c_{\mathrm{node}} \log_2 N$ in milliseconds) and executes binary-heap Dijkstra / A* over a sparse roadmap with $V$ vertices and $E$ edges (cost $c_{\mathrm{edge}} (E \log_2 V) / 1000$ in milliseconds), consuming fraction $u_{\mathrm{frame}}$ of the nominal frame period $T_{\mathrm{frame}}$:

$$
t_{\mathrm{query}} = c_{\mathrm{node}}\,\log_2(N), \qquad t_{\mathrm{graph}} = c_{\mathrm{edge}}\,\frac{E\,\log_2(V)}{1000}, \qquad t_{\mathrm{alg}} = t_{\mathrm{query}} + t_{\mathrm{graph}}, \qquad u_{\mathrm{frame}} = 100\,\frac{t_{\mathrm{alg}}}{T_{\mathrm{frame}}}.
$$

*Dual-sided synthetic screen 1 (`algorithmic_latency`):* $t_{\mathrm{alg}} \le 25.0\ \mathrm{ms}$ **and** $u_{\mathrm{frame}} \le 65.0\%$.

### Link 2: Cache-blocked Roofline kernel throughput & runtime (`roofline_memory`)

The numerical reconstruction stage executes $W_{\mathrm{GFLOP}}$ billion floating-point operations at cache-blocked arithmetic intensity $I_{\mathrm{op/B}}$ (operations per byte) on a node with sustained DRAM bandwidth $B_{\mathrm{GB/s}}$ and peak vector compute rate $P_{\mathrm{peak}}$ (GFLOP/s). Attained Roofline rate $P_{\mathrm{att}}$, single-core kernel runtime $t_{\mathrm{kern}}$ (converted from seconds to milliseconds by $\times 1000$), and peak-compute Roofline utilization $\eta_{\mathrm{roof}}$ are:

$$
P_{\mathrm{att}} = \min\bigl(B_{\mathrm{GB/s}}\,I_{\mathrm{op/B}},\; P_{\mathrm{peak}}\bigr), \qquad t_{\mathrm{kern}} = 1000\,\frac{W_{\mathrm{GFLOP}}}{P_{\mathrm{att}}}, \qquad \eta_{\mathrm{roof}} = 100\,\frac{P_{\mathrm{att}}}{P_{\mathrm{peak}}}.
$$

*Dual-sided synthetic screen 2 (`roofline_memory`):* $t_{\mathrm{kern}} \le 40.0\ \mathrm{ms}$ **and** $\eta_{\mathrm{roof}} \ge 50.0\%$.

### Link 3: Work-span parallel DAG scheduling & coupled end-to-end makespan (`parallel_schedule`)

Link 2's single-core kernel runtime $t_{\mathrm{kern}}$ feeds directly into a parallel batch stage of $k_{\mathrm{stage}}$ sub-kernels ($W_{\mathrm{batch}} = k_{\mathrm{stage}}\,t_{\mathrm{kern}}$) dispatched across $P_{\mathrm{cores}}$ threads with critical-path span $T_\infty$ under Brent's deterministic work-span schedule. Adding Link 1's serial algorithmic front-end $t_{\mathrm{alg}}$ yields the coupled end-to-end frame latency $T_{\mathrm{e2e}}$, while parallel efficiency $\eta_{\mathrm{par}}$ audits core utilization against over-provisioning:

$$
W_{\mathrm{batch}} = k_{\mathrm{stage}}\,t_{\mathrm{kern}}, \qquad T_{\mathrm{par}} = \frac{W_{\mathrm{batch}} - T_\infty}{P_{\mathrm{cores}}} + T_\infty, \qquad T_{\mathrm{e2e}} = t_{\mathrm{alg}} + T_{\mathrm{par}}, \qquad \eta_{\mathrm{par}} = 100\,\frac{W_{\mathrm{batch}}}{P_{\mathrm{cores}}\,T_{\mathrm{par}}}.
$$

*Dual-sided synthetic screen 3 (`parallel_schedule`):* $T_{\mathrm{e2e}} \le 60.0\ \mathrm{ms}$ **and** $\eta_{\mathrm{par}} \ge 45.0\%$. Notice how Link 3 enforces genuine cross-subsystem coupling: degrading either Link 1 ($t_{\mathrm{alg}}$) or Link 2 ($t_{\mathrm{kern}}$) pushes $T_{\mathrm{e2e}}$ upward even if Link 3's thread pool itself is unchanged.

### Link 4: Probabilistic Bloom deduplication accuracy & resident memory (`probabilistic_memory`)

A streaming telemetry deduplication Bloom filter sizes $m_{\mathrm{bits}}$ bits for $n_{\mathrm{items}}$ expected unique keys using $k_{\mathrm{hash}}$ independent hash functions, yielding analytical false-positive probability $p_{\mathrm{fp}}$ (in `%`) and total resident working memory $M_{\mathrm{tot}}$ (converting bits to decimal megabytes via $8{,}000{,}000\ \mathrm{bits/MB}$ plus resident working-set RAM $M_{\mathrm{ws}}$):

$$
p_{\mathrm{fp}} = 100\left(1 - e^{-k_{\mathrm{hash}}\,n_{\mathrm{items}} / m_{\mathrm{bits}}}\right)^{k_{\mathrm{hash}}}, \qquad M_{\mathrm{tot}} = \frac{m_{\mathrm{bits}}}{8{,}000{,}000} + M_{\mathrm{ws}}.
$$

*Dual-sided synthetic screen 4 (`probabilistic_memory`):* $p_{\mathrm{fp}} \le 1.00\%$ **and** $M_{\mathrm{tot}} \le 512.0\ \mathrm{MB}$.

### Link 5: Zero-license open-source TCO & automated property-test coverage (`software_economics`)

Sum all four synthetic 3-year total cost of ownership buckets—open hardware $C_{\mathrm{hw}}$, software engineering $C_{\mathrm{eng}}$, CI/reproducibility infrastructure $C_{\mathrm{ci}}$, and proprietary license fees $C_{\mathrm{lic}}$—in synthetic unitless currency (`CU`), and audit automated property-test invariant coverage $\rho_{\mathrm{cov}}$ (`%`):

$$
C_{\mathrm{TCO}} = C_{\mathrm{hw}} + C_{\mathrm{eng}} + C_{\mathrm{ci}} + C_{\mathrm{lic}}.
$$

*Dual-sided synthetic screen 5 (`software_economics`):* $C_{\mathrm{TCO}} \le 900.0\ \mathrm{CU}$ **and** $\rho_{\mathrm{cov}} \ge 90.0\%$.

## Fully worked example

Verify every equation, unit conversion, and cross-link propagation step end to end on rehearsal candidate `R_PIPE_1` from `assignments/capstone-rehearsal.csv` before auditing `P_PIPE_1` through `P_PIPE_4`:

1. **Link 1 (`algorithmic_latency`):** $t_{\mathrm{query}} = (0.50)(16) = 8.00\ \mathrm{ms}$ and $t_{\mathrm{graph}} = (0.25)(4000 \times 10) / 1000 = 10.00\ \mathrm{ms}$, giving $t_{\mathrm{alg}} = 18.00\ \mathrm{ms}$ ($\le 25.0\ \mathrm{ms}$) and $u_{\mathrm{frame}} = 100(18.00 / 40.0) = 45.0\%$ ($\le 65.0\%$) (**pass**).
2. **Link 2 (`roofline_memory`):** $B I = (40.0)(5.0) = 200.0\ \mathrm{GFLOP/s} < P_{\mathrm{peak}} = 320.0\ \mathrm{GFLOP/s}$, so $P_{\mathrm{att}} = 200.0\ \mathrm{GFLOP/s}$, $t_{\mathrm{kern}} = 1000(4.80 / 200.0) = 24.00\ \mathrm{ms}$ ($\le 40.0\ \mathrm{ms}$), and $\eta_{\mathrm{roof}} = 100(200.0 / 320.0) = 62.5\%$ ($\ge 50.0\%$) (**pass**).
3. **Link 3 (`parallel_schedule`):** $W_{\mathrm{batch}} = 4(24.00) = 96.00\ \mathrm{ms}$ and $T_{\mathrm{par}} = (96.00 - 16.0) / 4 + 16.0 = 36.00\ \mathrm{ms}$, yielding coupled end-to-end latency $T_{\mathrm{e2e}} = 18.00 + 36.00 = 54.00\ \mathrm{ms}$ ($\le 60.0\ \mathrm{ms}$) and parallel efficiency $\eta_{\mathrm{par}} = 100(96.00 / (4 \times 36.00)) = 66.67\%$ ($\ge 45.0\%$) (**pass**).
4. **Link 4 (`probabilistic_memory`):** Exponent $k n / m = 7(8\times 10^6) / (80\times 10^6) = 0.700$, giving $p_{\mathrm{fp}} = 100(1 - e^{-0.700})^7 = 0.8194\%$ ($\le 1.00\%$, true-negative specificity $99.1806\%$) and $M_{\mathrm{tot}} = 10.0 + 320.0 = 330.0\ \mathrm{MB}$ ($\le 512.0\ \mathrm{MB}$) (**pass**).
5. **Link 5 (`software_economics`):** $C_{\mathrm{TCO}} = 320.0 + 310.0 + 150.0 + 0.0 = 780.0\ \mathrm{CU}$ ($\le 900.0$) and $\rho_{\mathrm{cov}} = 94.0\%$ ($\ge 90.0\%$) (**pass**).

Contrast `R_PIPE_1` against rehearsal failure `R_PIPE_2`: it clears Link 4 (`p_fp = 0.9431%`, `M_tot = 330.0 MB`), yet fails Link 1 (`t_alg = 28.00 ms`, `u_frame = 70.0%`), Link 2 (`t_kern = 50.00 ms`, `eta_roof = 37.5%`), Link 3 (`T_e2e = 93.00 ms` despite `eta_par = 76.92%`), and Link 5 (`C_TCO = 1020.0 CU` due to `240.0 CU` proprietary licensing plus `rho_cov = 82.0%`).

## Self-assessment milestones (Case Studio M1–M5) and common pitfalls

Complete the five private self-assessment milestones documented in `rubrics/case-studio.json`:
- **Milestone M1 (Pipeline implementation):** Code all five coupled links with verified unit conversions (`s` to `ms`, `bits` to `MB`, Roofline `min` saturation) and `synthetic-original` provenance tags.
- **Milestone M2 (Rehearsal reconciliation):** Reproduce `R_PIPE_1` and `R_PIPE_2` against `assignments/capstone-worked-example.md` with five separate per-link pass/fail flags.
- **Milestone M3 (Candidate audit & uncertainty):** Screen `P_PIPE_1` through `P_PIPE_4`, verify `P_PIPE_2` as the unique all-pass candidate, diagnose the distinct failures of `P_PIPE_1`, `P_PIPE_3`, and `P_PIPE_4`, and propagate sensitivity bounds on $I_{\mathrm{op/B}}$, $T_\infty$, $n_{\mathrm{items}}$, and $C_{\mathrm{lic}}$.
- **Milestone M4 (Coupled sensitivity & identifiability):** Perturb cache-blocking intensity ($5.0 \to 2.5$ and $3.2\ \mathrm{ops/byte}$), graph density ($2\times$ edges), and Bloom stream load ($2\times$ keys) around `R_PIPE_1` (Lesson 16), and explain why a single operating point $(x_0 = 2.00\ \mathrm{k}, P_0 = 4)$ leaves adversarial hash collisions and mutex contention rank-1 unidentifiable (Lesson 17).
- **Milestone M5 (Scope & non-safety-critical limitations memo):** Document at least two architectural idealizations (for example, static Brent mean makespan omitting OS scheduling jitter and p99 tail latency, ideal Roofline ignoring TLB misses and NUMA remote hops, independent-hash Bloom approximation omitting hash-collision DoS, or synthetic `CU` TCO omitting formal regulatory V&V costs), propose an analytical bounding check for each, and explicitly disclaim DO-178C, IEC 62304, ISO 26262, IEC 61508 safety-critical certification, clinical or production deployment authorization, academic credit, and HR credentialing.

Watch out for four common calculation traps: (1) forgetting the $\min(\cdot, P_{\mathrm{peak}})$ ceiling in Link 2 when arithmetic intensity exceeds the Roofline ridge point; (2) forgetting to couple Link 1's $t_{\mathrm{alg}}$ and Link 2's $t_{\mathrm{kern}}$ into Link 3's $W_{\mathrm{batch}}$ and $T_{\mathrm{e2e}}$; (3) dividing Bloom filter bits by $10^6$ instead of $8 \times 10^6$ when converting bits to megabytes; and (4) checking only $C_{\mathrm{TCO}}$ in Link 5 or only $T_{\mathrm{e2e}}$ in Link 3, which misses `P_PIPE_3` failing $\rho_{\mathrm{cov}} = 84.0\% < 90.0\%$ and `P_PIPE_4` failing $\eta_{\mathrm{par}} = 28.74\% < 45.0\%$.

## Out of scope

Never present any passing synthetic capstone pipeline as qualified for DO-178C avionics, IEC 62304 medical-device software, ISO 26262 automotive control, IEC 61508 functional safety, clinical diagnostics, or production autonomous-lab actuation. This capstone exists exclusively for quantitative algorithmic complexity auditing, Roofline and work-span systems integration, unit hygiene, and disciplined epistemic scope management.
