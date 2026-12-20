# Interrupt Controllers (NVIC), Preemption Latency, Tail-Chaining, and Critical Sections

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Hardware Exception Entry, Stacking, and Tail-Chaining

When a peripheral asserts an interrupt request (IRQ) line, a Nested Vectored Interrupt Controller (NVIC) compares its configured priority against the currently executing priority level. On ARM Cortex-M architectures, **numerically lower priority integers represent higher urgency** (priority `0` preempts priority `3`). Before branching to the ISR, hardware automatically pushes an 8-word exception frame (`r0–r3`, `r12`, `lr`, `pc`, `xpsr`) onto the active stack—taking $T_{\text{stack}}$ cycles (typically 12 cycles without wait states, or more with FPU lazy stacking)—while simultaneously fetching the ISR vector address.

Two hardware optimizations shorten back-to-back interrupt overheads:
- **Tail-Chaining:** If a pending IRQ has lower or equal priority to an active ISR, or arrives just as an ISR finishes, the NVIC skips unstacking the 8 registers and re-stacking them for the next ISR, reducing the inter-ISR transition to $T_{\text{tail}} \approx 6$ cycles instead of $T_{\text{unstack}} + T_{\text{stack}} \approx 24$ cycles.
- **Late Arrival:** If a higher-priority IRQ asserts during the stacking phase of a lower-priority IRQ, the hardware continues the in-progress stacking and swaps the vector fetch to the higher-priority handler with zero wasted stacking cycles.

## 2. Preemption Priority vs. Sub-Priority Grouping

The NVIC divides each priority byte (say, $P$ implemented bits, $2^P$ levels) into a **preemption priority** field (upper bits) and a **sub-priority** field (lower bits). Only a strictly lower numeric preemption priority can interrupt an already-running handler. Sub-priority breaks ties solely among simultaneously pending interrupts of identical preemption priority—it never triggers nested preemption.

## 3. Worst-Case Interrupt Latency and Release Jitter

Consider a high-priority control ISR of priority `1` triggered periodically by a hardware timer. What is its worst-case latency $L_{\text{max}}$ from hardware edge assertion to the first useful instruction of the ISR? Four additive hardware and software terms contribute:

$$L_{\text{max}} = T_{\text{crit,max}} + T_{\text{bus/inst}} + T_{\text{higher}} + T_{\text{stack}},$$

where:
1. $T_{\text{crit,max}}$ is the longest interval during which software masks interrupts (e.g., via `PRIMASK` or `BASEPRI` set to $\le 1$) in either foreground code or another handler.
2. $T_{\text{bus/inst}}$ is the completion time of an uninterruptible multi-cycle instruction or locked bus burst (e.g., `LDM`/`STM` if non-restartable, or flash wait-state stall).
3. $T_{\text{higher}}$ is the worst-case execution time of any strictly higher-priority (`0`) ISR (plus its stacking/unstacking overhead) that preempts or runs immediately ahead of priority `1`.
4. $T_{\text{stack}}$ is the hardware context-stacking time for priority `1` itself.

Meanwhile, the best-case latency $L_{\text{min}} = T_{\text{stack}}$ occurs when the CPU is unmasked and idle in thread mode. The difference $J_{\text{rel}} = L_{\text{max}} - L_{\text{min}}$ is the **interrupt release jitter**. If a critical section masks all interrupts globally (`__disable_irq()` / `PRIMASK = 1`) for $40\text{ }\mu\text{s}$ to copy a display buffer, every timing-critical motor or ADC ISR suffers $40\text{ }\mu\text{s}$ of release jitter—even if its priority is `0` (unless Non-Maskable Interrupts are used, which carry severe reentrancy hazards). Using `BASEPRI` to mask only RTOS-level interrupts (`priority >= 4`) keeps fast hardware ISRs (`priority 0–3`) completely unblocked, eliminating $T_{\text{crit,max}}$ for hard real-time peripherals.

## 4. First-Principles Derivation

### A. Worst-Case Interrupt Latency Decomposition ($t_{\text{lat}}$)

Let an interrupt request $\mathcal{I}_k$ with preemption priority $p_k$ assert at wall-clock instant $t = 0$. Partition the timeline from assertion to execution of the first instruction of $\mathcal{I}_k$ into four mutually exclusive blocking phases:

1. **Software Critical-Section Masking ($t_{\text{crit}}$):** If the CPU entered a masking region (`PRIMASK = 1` or `BASEPRI` $\le p_k$) one cycle prior to $t = 0$, the NVIC holds $\mathcal{I}_k$ pending for at most the maximum duration $t_{\text{crit}}$ across all code paths that mask level $p_k$.
2. **Non-Preemptible Instruction, Bus-Stall & Higher/Equal-Priority Masking ($t_{\text{mask}}$):** Once unmasked, the core must finish or abandon any atomic bus cycle (`t_{\text{bus/inst}}`), and any active or simultaneously pending strictly higher-priority ISRs $j$ with $p_j < p_k$ (plus an already-running equal-preemption-priority ISR if $\mathcal{I}_k$ cannot preempt it) run to completion before $\mathcal{I}_k$ starts.
3. **Hardware Context Stacking ($t_{\text{stack}}$):** If the core transitions from Thread Mode, the NVIC saves the caller-saved frame (`8` words $= 32\text{ B}$ basic, or `26` words $= 104\text{ B}$ with FPU active) onto the stack while fetching the vector from flash/ITCM.
4. **Tail-Chained Inter-ISR Transition ($t_{\text{tail}}$):** When $\mathcal{I}_k$ immediately follows a completing higher- or equal-priority ISR rather than Thread Mode, hardware replaces full unstack-plus-restack with a single tail-chain state switch of $t_{\text{tail}}$ cycles (e.g., `6` cycles).

Combining the thread-mode critical entry path and the back-to-back preemption/tail-chaining path bounds total worst-case interrupt entry latency by:

$$t_{\text{lat}} = t_{\text{crit}} + t_{\text{mask}} + t_{\text{stack}} + t_{\text{tail}},$$

where $t_{\text{stack}}$ accounts for the initial thread-to-handler entry when a higher-priority ISR begins the nested chain and $t_{\text{tail}}$ captures the final handoff into $\mathcal{I}_k$ (when no higher-priority ISR runs ahead of $\mathcal{I}_k$, $t_{\text{tail}} = 0$ and the expression reduces directly to $L_{\text{max}} = T_{\text{crit,max}} + T_{\text{bus/inst}} + T_{\text{higher}} + T_{\text{stack}}$). Critically, moving an ISR above `BASEPRI` drives $t_{\text{crit}} \to 0$, leaving only deterministic hardware and strictly higher-priority execution terms.

### B. Nested Preemption Stack-Depth Ceiling

Suppose an embedded system partitions its interrupt vectors across $M$ distinct **preemption priority levels** $p \in \{0, 1, \dots, M-1\}$, where level $p$ contains the subset of ISRs $\mathcal{I}_p$ (which may differ in sub-priority). Let each ISR $k \in \mathcal{I}_p$ push a hardware exception frame of size $S_{\text{hw},k}$ bytes (typically $32\text{ B}$ for integer-only handlers, $104\text{ B}$ if FPU registers `s0–s15` and `fpscr` are stacked, plus up to $4\text{ B}$ for 8-byte stack alignment padding) and consume $S_{\text{local},k}$ bytes of compiler-allocated frame, callee-saved registers, and deepest nested helper call stack.

**Theorem (Single-Active-Per-Level Stack Bound):** *Because an interrupt at preemption level $p$ can only be preempted by an interrupt at strictly lower numeric preemption level $p' < p$ (never by another interrupt at level $p$, regardless of sub-priority), at most one ISR from each preemption level $p$ can simultaneously reside on the Main Stack (`MSP`).*

Summing the worst-case frame across every active preemption level therefore yields the exact tight worst-case interrupt stack-depth ceiling:

$$S_{\text{irq,max}} = \sum_{p=0}^{M-1} \max_{k \in \mathcal{I}_p} \left(S_{\text{hw},k} + S_{\text{local},k}\right).$$

Notice two decisive engineering corollaries: (1) assigning six non-critical peripheral ISRs to the *same* preemption priority (distinguished only by sub-priority) collapses their combined stack demand from six summed frames down to a single $\max$, dramatically shrinking SRAM stack reservations; and (2) enabling FPU instructions inside an ISR jumps $S_{\text{hw},k}$ by $+72\text{ B}$ (or $+136\text{ B}$ if callee-saved `s16–s31` are also spilled) at every level where FPU usage occurs.

### C. Interrupt-Storm CPU Utilization Bound and Livelock Prevention

Interrupts execute strictly above all RTOS tasks regardless of task deadlines. If $m$ interrupt sources arrive with worst-case service time $C_i$ (including entry stacking, body execution, and unstacking/tail-chaining overhead) and minimum inter-arrival period $T_i$, the steady-state CPU utilization consumed purely in Handler Mode is:

$$U_{\text{irq}} = \sum_{i=1}^{m} \frac{C_i}{T_i}.$$

Suppose foreground RTOS tasks require baseline utilization $U_{\text{fg}}$. Stability against foreground starvation requires $U_{\text{irq}} + U_{\text{fg}} < 1$. Now suppose a malfunctioning external sensor, floating GPIO pin, or noisy communication line triggers an **interrupt storm** on source $s$ at arrival rate $f_{\text{storm}} = 1 / T_s$. Foreground code enters **receive livelock** (0% thread progress, tripping the watchdog) as soon as:

$$U_{\text{base}} + f_{\text{storm}} C_{\text{storm}} \ge 1 \quad \Longrightarrow \quad f_{\text{storm,max}} = \frac{1 - U_{\text{base}}}{C_{\text{storm}}},$$

where $U_{\text{base}} = U_{\text{fg}} + \sum_{i \ne s} C_i / T_i$. Over a finite transient burst of $b_s$ back-to-back edges (modeled by a leaky-bucket arrival curve $\alpha_s(\Delta t) = b_s + r_s \Delta t$), worst-case interrupt interference on any lower-priority task within interval $\Delta t$ is $I_s(\Delta t) = (b_s + \lfloor r_s \Delta t \rfloor) C_s$. Robust embedded drivers therefore enforce **hardware interrupt mitigation**—switching from edge-triggered IRQ to DMA, applying hardware input-glitch debouncing, or masking the offending IRQ inside its own ISR and re-enabling it from a bounded periodic timer tick (hybrid polling/NAPI throttling)—which enforces a hard minimum inter-arrival floor $T_{s,\min}$ independent of external pin noise.

## 5. Quantitative Scaling & Regime Comparison

| Interrupt Architecture / Policy | Latency Bound $L_{\text{max}}$ | Worst-Case `MSP` Stack Depth | Storm / Jitter Vulnerability |
| --- | --- | --- | --- |
| Flat non-nested IRQ (1 preemption level) | $t_{\text{crit}} + \max_{j \ne k} C_j + t_{\text{stack}}$ | $\max_k (S_{\text{hw},k} + S_{\text{local},k})$ | High latency for urgent ISRs blocked by long slow ISRs |
| Nested NVIC (`M` levels) + `PRIMASK` | $t_{\text{crit,global}} + \sum_{p < p_k} C_p + t_{\text{stack}}$ | $\sum_{p=0}^{M-1} \max_{k \in \mathcal{I}_p}(S_{\text{hw},k} + S_{\text{local},k})$ | Global `PRIMASK` injects jitter into every priority level |
| Nested NVIC + selective `BASEPRI` | $\sum_{p < p_k} C_p + t_{\text{stack}}$ (for $p_k < \text{BASEPRI}$) | Same $M$-level ceiling; isolated from `PSP` | Zero RTOS critical-section jitter on high-priority control ISRs |
| Unthrottled edge IRQ under pin storm | Unbounded when $\sum C_i / T_i \ge 1$ | Bounded by $M$ levels (no self-nesting) | Complete foreground livelock once $f_{\text{storm}} \ge (1 - U_{\text{base}})/C_{\text{storm}}$ |
| Timer-throttled IRQ / DMA offload | Bounded by $T_{\text{poll}}$ or half-buffer $B / R_s$ | Fixed 1-level frame | Caps $U_{\text{irq}} \le C_{\text{isr}} / T_{\text{min}}$ even under continuous fault edges |

## 6. Worked Example: Synthetic NVIC Latency and Jitter Budget

A synthetic 64 MHz microcontroller (`15.625 ns` per clock cycle) executes a priority-1 ADC-complete ISR. Hardware stacking takes `12` cycles (`0.1875 us`) and an uninterruptible bus wait takes at most `4` cycles (`0.0625 us`). Priority-0 fault-sampling ISR executes at most `180` cycles total including entry/exit (`2.8125 us`) once per ADC trigger window, and a global `PRIMASK` critical section in a background logger lasts at most `640` cycles (`10.00 us`).

1. **Best-Case Latency:** $L_{\text{min}} = 12 / 64 = 0.1875\text{ }\mu\text{s}$.
2. **Worst-Case Latency:** $L_{\text{max}} = \frac{640 + 4 + 180 + 12}{64\text{ MHz}} = \frac{836}{64} = 13.0625\text{ }\mu\text{s}$.
3. **Release Jitter:** $J_{\text{rel}} = L_{\text{max}} - L_{\text{min}} = 13.0625 - 0.1875 = 12.875\text{ }\mu\text{s}$. Replacing global `PRIMASK` with `BASEPRI` set to threshold `2` eliminates the $10.00\text{ }\mu\text{s}$ masking term, cutting $L_{\text{max}}$ to $3.0625\text{ }\mu\text{s}$ and jitter to $2.875\text{ }\mu\text{s}$.

## 7. Model Breakdown & Hardware/Timing Confounders

1. **Flash Wait States and Instruction-Cache Misses on Vector Fetch:** The textbook 12-cycle stacking time assumes zero-wait-state SRAM/TCM vector and handler fetches. When an infrequently triggered fault ISR resides in high-wait-state flash (`5` wait states at `168 MHz`) and misses the ART/I-cache, entry latency can double or triple unexpectedly.
2. **Lazy FPU Stacking Spikes (`ASPEN`/`LSPEN`):** On Cortex-M4F/M7 cores with lazy context preservation enabled, hardware reserves 18 FPU words without pushing them until the ISR executes its first floating-point instruction—at which point an abrupt `+17` cycle stall occurs mid-ISR unless FPU use is forbidden inside hard real-time handlers.
3. **Non-Interruptible Instructions and AHB Bus Contention:** Long `SDIV`/`UDIV` instructions (up to `12` cycles) or burst DMA transfers saturating the same SRAM bank where `MSP` lives delay exception stacking well beyond nominal datasheet cycle counts.
4. **Spurious Re-Entry and Missing Priority-Bit Shifts:** On Cortex-M NVICs implementing only the upper 3 or 4 bits of each priority byte, writing unshifted integers or failing to flush posted peripheral flag clears (`DSB`) causes unintended priority aliasing or duplicate ISR invocations.

All interrupt cycle counts, stack depths, and storm rates above are synthetic instructional models; multi-core GIC routing and functional-safety interrupt certification (ISO 26262 / DO-178C) are outside course scope.
