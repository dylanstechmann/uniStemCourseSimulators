# Interrupt Controllers (NVIC), Preemption Latency, Tail-Chaining, and Critical Sections

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 4. Worked Example: Synthetic NVIC Latency and Jitter Budget

A synthetic 64 MHz microcontroller (`15.625 ns` per clock cycle) executes a priority-1 ADC-complete ISR. Hardware stacking takes `12` cycles (`0.1875 us`) and an uninterruptible bus wait takes at most `4` cycles (`0.0625 us`). Priority-0 fault-sampling ISR executes at most `180` cycles total including entry/exit (`2.8125 us`) once per ADC trigger window, and a global `PRIMASK` critical section in a background logger lasts at most `640` cycles (`10.00 us`).

1. **Best-Case Latency:** $L_{\text{min}} = 12 / 64 = 0.1875\text{ }\mu\text{s}$.
2. **Worst-Case Latency:** $L_{\text{max}} = \frac{640 + 4 + 180 + 12}{64\text{ MHz}} = \frac{836}{64} = 13.0625\text{ }\mu\text{s}$.
3. **Release Jitter:** $J_{\text{rel}} = L_{\text{max}} - L_{\text{min}} = 13.0625 - 0.1875 = 12.875\text{ }\mu\text{s}$. Replacing global `PRIMASK` with `BASEPRI` set to threshold `2` eliminates the $10.00\text{ }\mu\text{s}$ masking term, cutting $L_{\text{max}}$ to $3.0625\text{ }\mu\text{s}$ and jitter to $2.875\text{ }\mu\text{s}$.

## 5. Model Assumptions and Scope Boundaries

This latency model assumes single-core deterministic flash/SRAM fetch latency without instruction-cache misses or branch-target buffer variability, and assumes non-nested priority-0 bursts occur at most once inside the arrival window.
