# Interrupt Architecture, Vector Latency, Jitter, and Worst-Case Execution Time (WCET)

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Hardware Interrupt Entry, Stacking, and Tail-Chaining

When an external peripheral asserts an interrupt request (`IRQ`), deterministic embedded controllers execute a hardware entry sequence before the first instruction of the Interrupt Service Routine (`ISR`) retires:
1. **Synchronizer and arbitration latency ($C_{\text{sync}}$):** Asynchronous GPIO/bus lines pass through 2-flip-flop synchronizers and the interrupt controller (such as an NVIC or PLIC) prioritizes pending requests.
2. **Instruction completion / pipeline drain ($C_{\text{drain}}$):** The core finishes or aborts the currently executing instruction (multi-cycle multiply/divide or uninterruptible load/store-multiple sequences bound $C_{\text{drain,max}}$).
3. **Hardware context stacking & vector fetch ($C_{\text{stack}}$):** Microcontrollers automatically push caller-saved registers (`PC`, `PSR`, `LR`, `R0..R3`, `R12` — 8 words on ARMv7-M) onto the stack while fetching the ISR start address from the vector table in parallel.

Under best-case zero-wait-state SRAM, nominal hardware latency is $L_{\text{hw}} = (C_{\text{sync}} + C_{\text{drain}} + C_{\text{stack}}) / f_{\text{clk}}$. Two hardware optimizations tighten back-to-back overhead:
- **Tail-chaining:** If another IRQ is pending when an ISR exits, hardware skips unstacking and re-stacking, transitioning directly to the next ISR in ~6 cycles instead of ~24 cycles.
- **Late arrival:** If a higher-priority IRQ arrives during context stacking of a lower-priority IRQ, the controller switches vector fetch mid-stacking to service the higher-priority ISR first without repeating the stack push.

## 2. Worst-Case Interrupt Latency and Release Jitter

Hardware entry time alone severely underestimates **worst-case interrupt latency** $L_{\max}$ seen by a target ISR. Three software/arbitration interference terms add directly to $L_{\max}$:
1. **Critical-section interrupt masking ($t_{\text{crit}}$):** The longest contiguous interval during which lower-priority kernel code disables global interrupts (or masks up to the target IRQ priority).
2. **Higher-priority ISR interference ($t_{\text{hp}}$):** Worst-case cumulative execution time of any higher-priority ISRs (plus any non-preemptible equal-priority ISR already active).
3. **Memory/DMA bus stalls ($t_{\text{bus}}$):** Wait states incurred if the vector table or stack resides in slower flash memory or contends with an active DMA burst.

Combining best-case latency $L_{\min}$ (zero masking, no contention, minimum drain) and worst-case latency $L_{\max}$ defines **interrupt release jitter**:

$$L_{\max} = t_{\text{crit}} + t_{\text{hp}} + t_{\text{bus}} + L_{\text{hw,max}}, \qquad J_{\text{IRQ}} = L_{\max} - L_{\min}.$$

In sampled-data control loops (module 11) and real-time schedulers (module 8), high $J_{\text{IRQ}}$ introduces variable phase lag even when average latency looks small.

## 3. Static WCET Analysis, Loop Bounds, and IPET

Every real-time schedulability proof requires a safe upper bound on task/ISR execution time: **Worst-Case Execution Time (WCET)** $\ge$ true maximum execution time across all valid inputs and hardware initial states. Measuring observed execution times across random test runs only finds a *lower bound* (High-Water Mark), never a guaranteed WCET, because rare cache conflicts and branch combinations may never trigger during bench runs.

Static WCET analysis models a function as a **Control-Flow Graph (CFG)** of basic blocks $b_i$, each assigned a microarchitectural execution bound $c_i$ cycles and execution count $x_i$:

$$\text{WCET}_{\text{cycles}} = \max_{\text{feasible paths}} \sum_{i} c_i x_i,$$

subject to structural flow-conservation constraints ($x_{\text{in}} = x_{\text{out}}$ at each node) and **explicit developer loop bounds** ($x_{\text{body}} \le N_{\max} \cdot x_{\text{header}}$) — a formulation known as **Implicit Path Enumeration Technique (IPET)**. Without finite loop bounds, WCET is undecidable in general.

## 4. Cache/Pipeline Timing Anomalies

In simple in-order cores without speculation and with deterministic Tightly Coupled Memory (TCM / scratchpad SRAM), local worst-case choices (always assuming cache miss) compose monotonically into a sound global WCET. In out-of-order superscalar or dynamically scheduled processors, however, **timing anomalies** break monotonicity: a local L1 cache *hit* on instruction $A$ can cause $A$ to occupy an execution port earlier, delaying an independent branch $B$ and creating a *longer* total trace than if $A$ had missed! Consequently, hard real-time embedded cores favor in-order pipelines, static branch prediction, locked caches or TCM, and deterministic bus arbiters.

## 5. First-Principles Derivation

### A. Exact Worst-Case Interrupt Latency, Jitter, and Tail-Chaining Savings

Consider an external interrupt `IRQ_k` arriving asynchronously to a processor at frequency $f_{\mathrm{clk}}$. Because the signal is unsynchronized, the 2-flip-flop synchronizer plus controller arbitration adds $C_{\mathrm{sync}}$ cycles, the currently executing instruction requires between $C_{\mathrm{drain,min}}$ and $C_{\mathrm{drain,max}}$ cycles to complete or abort cleanly, and hardware context stacking plus vector fetch costs $C_{\mathrm{stack}}$ cycles. Adding worst-case software/bus interference—critical-section masking $t_{\mathrm{crit}}$, non-preemptible or higher-priority ISR service $t_{\mathrm{hp}}$, and flash/DMA bus stalls $t_{\mathrm{bus}}$—yields the exact best-case, worst-case, and peak-to-peak release jitter bounds:

$$L_{\min} = \frac{C_{\mathrm{sync}} + C_{\mathrm{drain,min}} + C_{\mathrm{stack}}}{f_{\mathrm{clk}}}, \qquad L_{\max} = t_{\mathrm{crit}} + t_{\mathrm{hp}} + t_{\mathrm{bus}} + \frac{C_{\mathrm{sync}} + C_{\mathrm{drain,max}} + C_{\mathrm{stack}}}{f_{\mathrm{clk}}},$$

$$J_{\mathrm{IRQ}} = L_{\max} - L_{\min} = t_{\mathrm{crit}} + t_{\mathrm{hp}} + t_{\mathrm{bus}} + \frac{C_{\mathrm{drain,max}} - C_{\mathrm{drain,min}}}{f_{\mathrm{clk}}}.$$

Notice that constant hardware stacking cancels out of $J_{\mathrm{IRQ}}$—software critical sections $t_{\mathrm{crit}}$ and higher-priority ISR preemption $t_{\mathrm{hp}}$ dominate release jitter! When $m$ back-to-back interrupts pend simultaneously, standard exception handling pays $m(C_{\mathrm{stack}} + C_{\mathrm{unstack}})$ overhead cycles, whereas **tail-chaining** pays one initial stack push, $(m - 1) C_{\mathrm{tc}}$ transition cycles, and one final unstack:

$$\Delta C_{\mathrm{saved}}(m) = (m - 1)\left(C_{\mathrm{stack}} + C_{\mathrm{unstack}} - C_{\mathrm{tc}}\right).$$

### B. Static Abstract-Interpretation WCET Path-Merging Soundness

Static WCET analyzers avoid exponential path enumeration over a CFG $G = (V, E)$ by propagating abstract microarchitectural states (e.g., cache-set must/may ages) over a finite join-semilattice $(\mathcal{L}, \sqsubseteq, \sqcup)$. Whenever two control-flow paths with abstract hardware states $s_1, s_2 \in \mathcal{L}$ merge at a basic block $b$, the analyzer applies a sound **join operator** $s_{\mathrm{join}} = s_1 \sqcup s_2$ satisfying $s_1 \sqsubseteq s_{\mathrm{join}}$ and $s_2 \sqsubseteq s_{\mathrm{join}}$. For cache **must-analysis** (lines guaranteed present across *all* paths), the join takes the set intersection and retains the *maximum* (oldest) LRU age:

$$\mathrm{Must}(s_1 \sqcup s_2) = \left\{\,(\ell, \max(a_1, a_2)) \;\middle|\; (\ell, a_1) \in s_1 \;\wedge\; (\ell, a_2) \in s_2\,\right\}.$$

Because any cache line guaranteed present in $s_1 \sqcup s_2$ is guaranteed present on every incoming concrete path, assigning hit latency only to $\mathrm{Must}$-lines and miss latency to all other accesses produces a **sound upper bound** $c_b^{\mathrm{abs}} \ge c_b^{\mathrm{true}}$ per block. Solving the IPET integer linear program over all flow-consistent counts $x_b$ then satisfies:

$$\mathrm{WCET}_{\mathrm{true}} = \max_{\text{feasible } \pi} \sum_{b \in \pi} c_b^{\mathrm{true}} \le \max_{\text{IPET feasible } \mathbf{x}} \sum_{b \in V} c_b^{\mathrm{abs}} x_b = \mathrm{WCET}_{\mathrm{static}},$$

where the over-approximation gap $\mathrm{WCET}_{\mathrm{static}} - \mathrm{WCET}_{\mathrm{true}}$ arises from infeasible path combinations and conservative cache-state joins.

### C. Cache-Related Preemption Delay (CRPD) Interference Term

When a higher-priority task or ISR $\tau_j$ preempts a lower-priority task $\tau_i$, $\tau_j$ evicts live cache blocks belonging to $\tau_i$, forcing extra cold reloads after $\tau_i$ resumes. Define:
- **Useful Cache Blocks ($\mathrm{UCB}_i$):** Cache lines already loaded by $\tau_i$ before preemption that may be reused by $\tau_i$ after resumption.
- **Evicting Cache Blocks ($\mathrm{ECB}_j$):** Cache lines accessed by the preempting task $\tau_j$ during its execution.

Under direct-mapped caches (or set-wise intersection for set-associative LRU), at most $|\mathrm{UCB}_i \cap \mathrm{ECB}_j|$ lines of $\tau_i$ can be evicted by a single preemption from $\tau_j$. Multiplying by the worst-case block reload time $\mathrm{BRT}$ (cycles or $\mu\mathrm{s}$ per cache miss) yields the **Cache-Related Preemption Delay (CRPD)** upper bound:

$$\gamma_{i,j} = \left|\mathrm{UCB}_i \cap \mathrm{ECB}_j\right| \cdot \mathrm{BRT}.$$

Including CRPD inflates effective task preemption cost in scheduling analysis from $C_j$ to $C_j + \gamma_{i,j}$ (or adds $\sum_{j \in \mathrm{hp}(i)} \lceil R_i / T_j \rceil \gamma_{i,j}$ inside Response-Time Analysis), explaining why frequent high-rate ISRs degrade low-priority task WCET even when their direct CPU utilization $C_j / T_j$ looks tiny!

### D. Quantitative Scaling & Regime Comparison

| Timing / WCET Component | Governing Equation | Sensitivity to System Load | Deterministic Mitigation |
| --- | --- | --- | --- |
| Interrupt release jitter | $J_{\mathrm{IRQ}} = t_{\mathrm{crit}} + t_{\mathrm{hp}} + t_{\mathrm{bus}} + \Delta C_{\mathrm{drain}}/f_{\mathrm{clk}}$ | Linear in longest masked critical section | Selective priority masking (`BASEPRI`), short lockless ISRs |
| Back-to-back ISR burst | $\Delta C_{\mathrm{saved}} = (m - 1)(C_{\mathrm{stack}} + C_{\mathrm{unstack}} - C_{\mathrm{tc}})$ | Saves ~18 cycles per chained IRQ | Hardware NVIC tail-chaining & late arrival |
| Static IPET WCET bound | $\mathrm{WCET} = \max \sum_b c_b^{\mathrm{abs}} x_b$ | Sound upper bound; tightens with flow facts | Annotate loop bounds $N_{\max}$ and mutually exclusive paths |
| Preemption cache reload | $\gamma_{i,j} = |\mathrm{UCB}_i \cap \mathrm{ECB}_j| \cdot \mathrm{BRT}$ | Grows with preemption count $\lceil R_i/T_j \rceil$ | Cache way-partitioning or scratchpad TCM pinning |

## 6. Worked Example: Synthetic Controller `IntNode-W7`

Evaluate `IntNode-W7` clocked at $f_{\text{clk}} = 100.0\text{ MHz}$ ($T_{\text{clk}} = 10.0\text{ ns} = 0.010\,\mu\text{s}$). Target sensor `IRQ_A` has hardware entry overhead $C_{\text{sync}} + C_{\text{stack}} = 12\text{ cycles}$ ($0.120\,\mu\text{s}$), minimum instruction drain $C_{\text{drain,min}} = 1\text{ cycle}$, and maximum non-interruptible drain $C_{\text{drain,max}} = 8\text{ cycles}$ (multi-cycle division). A kernel critical section masks interrupts for $t_{\text{crit}} = 4.50\,\mu\text{s}$, one higher-priority safety timer `IRQ_HI` runs up to $3.20\,\mu\text{s}$ (entry+body+exit) at most once before `IRQ_A` starts, and flash/DMA stalls add at most $t_{\text{bus}} = 0.40\,\mu\text{s}$.

1. **Minimum and maximum interrupt latency:**
   $$L_{\min} = (12 + 1) \times 0.010\,\mu\text{s} = 0.130\,\mu\text{s},$$
   $$L_{\max} = 4.50 + 3.20 + 0.40 + (12 + 8) \times 0.010 = 8.10 + 0.200 = 8.30\,\mu\text{s}.$$
2. **Release jitter:** $J_{\text{IRQ}} = 8.30 - 0.130 = 8.17\,\mu\text{s}$.
3. **Static CFG WCET bound:** Suppose `ISR_A`'s body CFG has entry block $B_0$ (`18 cycles`), an unrolled/bounded loop running at most $N_{\max} = 12$ iterations over a body with an `if/else` diamond whose slower branch takes `24 cycles` (fast branch `10 cycles`, loop latch `6 cycles`), and exit block $B_{\text{end}}$ (`14 cycles`):
   $$\text{WCET}_{\text{body}} = 18 + 12 \times (24 + 6) + 14 = 18 + 360 + 14 = 392\text{ cycles}\;(3.92\,\mu\text{s}).$$

## 7. Model Breakdown & Microarchitectural Confounders

Simple additive latency and CRPD bounds break down under **domino effects** in non-LRU replacement policies (FIFO or pseudo-LRU caches where a single preemption permanently alters miss trajectories beyond $|\mathrm{UCB} \cap \mathrm{ECB}|$), **flash prefetch-buffer invalidations** across taken branches, and **interrupt storms** where an unthrottled faulty edge-triggered line re-fires faster than $t_{\mathrm{hp}}$, causing unbounded foreground livelock. Moreover, out-of-order timing anomalies prevent compositional per-block IPET sums unless pipeline states are exhaustively tracked across block boundaries. WCET bounds derived here are synthetic analytical teaching exercises, not certified timing proofs for automotive, avionics, industrial, or clinical standards (no ISO 26262, DO-178C, IEC 61508, or clinical claim).
