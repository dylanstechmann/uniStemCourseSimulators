# Interrupt Architecture, Vector Latency, Jitter, and Worst-Case Execution Time (WCET)

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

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

## 5. Worked Example: Synthetic Controller `IntNode-W7`

Evaluate `IntNode-W7` clocked at $f_{\text{clk}} = 100.0\text{ MHz}$ ($T_{\text{clk}} = 10.0\text{ ns} = 0.010\,\mu\text{s}$). Target sensor `IRQ_A` has hardware entry overhead $C_{\text{sync}} + C_{\text{stack}} = 12\text{ cycles}$ ($0.120\,\mu\text{s}$), minimum instruction drain $C_{\text{drain,min}} = 1\text{ cycle}$, and maximum non-interruptible drain $C_{\text{drain,max}} = 8\text{ cycles}$ (multi-cycle division). A kernel critical section masks interrupts for $t_{\text{crit}} = 4.50\,\mu\text{s}$, one higher-priority safety timer `IRQ_HI` runs up to $3.20\,\mu\text{s}$ (entry+body+exit) at most once before `IRQ_A` starts, and flash/DMA stalls add at most $t_{\text{bus}} = 0.40\,\mu\text{s}$.

1. **Minimum and maximum interrupt latency:**
   $$L_{\min} = (12 + 1) \times 0.010\,\mu\text{s} = 0.130\,\mu\text{s},$$
   $$L_{\max} = 4.50 + 3.20 + 0.40 + (12 + 8) \times 0.010 = 8.10 + 0.200 = 8.30\,\mu\text{s}.$$
2. **Release jitter:** $J_{\text{IRQ}} = 8.30 - 0.130 = 8.17\,\mu\text{s}$.
3. **Static CFG WCET bound:** Suppose `ISR_A`'s body CFG has entry block $B_0$ (`18 cycles`), an unrolled/bounded loop running at most $N_{\max} = 12$ iterations over a body with an `if/else` diamond whose slower branch takes `24 cycles` (fast branch `10 cycles`, loop latch `6 cycles`), and exit block $B_{\text{end}}$ (`14 cycles`):
   $$\text{WCET}_{\text{body}} = 18 + 12 \times (24 + 6) + 14 = 18 + 360 + 14 = 392\text{ cycles}\;(3.92\,\mu\text{s}).$$

## 6. Model Assumptions and Non-Operational Boundaries

Latencies assume single-hit interference from `IRQ_HI` within the latency window and statically known loop bounds $N_{\max}$ free of unbounded recursion or dynamic heap allocation. WCET bounds derived here are analytical exercises, not certified timing proofs for automotive or avionics standards.
