# Microcontroller Memory Maps, MMIO Registers, `volatile` Semantics, and Bitwise Control

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Unified Address Spaces and Memory-Mapped I/O (MMIO)

On typical 32-bit microcontrollers (such as ARM Cortex-M or RISC-V RV32IMAC cores), instructions, SRAM, and peripheral control registers share a single flat $2^{32}$-byte (4 GiB) byte-addressed space. An address span of length $S = 2^k$ bytes beginning at an aligned base $A_0$ (where $A_0 \bmod S = 0$) covers $[A_0,\, A_0 + S - 1]$. For example, a 1 KiB ($1024 = 2^{10}$ byte) peripheral aperture anchored at `0x40020000` ends at `0x400203FF`, and every word-wide (32-bit, 4-byte) register inside that aperture sits at offset $4n$ for integer $n \in \{0, 1, \dots, 255\}$.

Unlike normal SRAM cells, reads and writes to MMIO addresses carry hardware side effects. Reading a status register may clear a latched interrupt flag, while writing a data register launches a serial shift or toggles a physical pin driver. Consequently, software must respect three hardware-enforced rules:

1. **Access Width and Natural Alignment:** Most peripheral buses (e.g., APB/AHB-Lite) require 32-bit word accesses at addresses divisible by 4, or throw a bus fault on unaligned or narrow byte/halfword writes if the peripheral bridge omits byte-lane strobes.
2. **Compiler Optimization Suppression (`volatile`):** An optimizing C compiler assumes normal memory changes only when the current thread writes to it. Without `volatile` on the dereferenced pointer (`*(volatile uint32_t *)addr`), the compiler may hoist a status-register poll out of a `while` loop, merge two consecutive configuration writes into one, or eliminate an apparently unread store.
3. **Hardware Ordering Beyond `volatile`:** The C `volatile` qualifier prevents compiler reordering and caching of *that* object's accesses relative to other `volatile` accesses, yet does not emit CPU memory-barrier instructions (`DMB`, `DSB`, `fence`) or guarantee that a peripheral bridge buffer drains before the next instruction executes.

## 2. Atomic Bit Manipulation vs. Read-Modify-Write Hazards

Suppose an output port data register `ODR` controls 16 GPIO pins simultaneously. A naive firmware update `GPIOA->ODR |= (1U << 5)` compiles into three discrete bus transactions: (1) load `ODR` into a core register, (2) OR bit 5 in the ALU, and (3) store the result back to `ODR`. If a higher-priority interrupt service routine (ISR) preempts between steps (1) and (3) and modifies bit 2 of `ODR`, step (3) writes back the stale pre-ISR value of bit 2, silently clobbering the ISR's pin state.

Hardware peripherals solve this concurrency hazard with **write-only atomic bit-set/reset registers** (`BSRR`) or bit-band aliases. Writing `(1U << 5)` to the lower 16 bits of `BSRR` sets pin 5 in one bus cycle without reading `ODR`; writing `(1U << (5 + 16))` to the upper 16 bits clears pin 5 atomically. Because writes to `0` bits in `BSRR` have no effect, concurrent main-loop and ISR updates to disjoint pins never corrupt one another.

## 3. Structure Padding and Packed vs. Explicit-Offset Register Overlays

When mapping C `struct` overlays onto MMIO banks, ABI alignment rules insert silent padding bytes whenever a larger-alignment member follows a smaller-alignment member. For a sequence `{uint8_t mode; uint32_t ctrl; uint16_t div;}`, `ctrl` requires 4-byte alignment (offset `0x04`, inserting 3 padding bytes after `mode`), `div` sits at offset `0x08`, and `sizeof(struct)` rounds up to the largest member alignment (`4`), giving `12` bytes instead of `7`. Explicit `uint32_t` register slots with `RESERVED` arrays—verified by `_Static_assert(offsetof(...))`—prevent misaligned bus faults and unportable `__packed` byte-splitting.

## 4. First-Principles Derivation

### A. MMIO Bus-Transaction Timing and Bridge Wait-State Accumulation

Consider a CPU core running at frequency $f_{\text{cpu}}$ issuing an MMIO load or store across a synchronous AHB-to-APB peripheral bridge whose peripheral bus runs at divided clock $f_{\text{apb}} = f_{\text{cpu}} / D_{\text{apb}}$ (with integer ratio $D_{\text{apb}} \ge 1$). A non-posted bus transfer traverses an address phase ($N_{\text{addr}} \ge 1$ bus cycles), a bridge clock-domain handoff ($N_{\text{sync}}$ core cycles to align with the next rising `PCLK` edge, taking up to $D_{\text{apb}} - 1$ core cycles in the worst case), and a peripheral data phase lasting $(N_{\text{setup}} + N_{\text{access}} + N_{\text{wait}})$ APB cycles (for standard APB, $N_{\text{setup}} = 1$ and $N_{\text{access}} = 1$, giving $2 + N_{\text{wait}}$ APB cycles):

$$T_{\text{mmio,read}} = \frac{N_{\text{addr}} + N_{\text{sync}}}{f_{\text{cpu}}} + \frac{2 + N_{\text{wait}}}{f_{\text{apb}}} = \frac{N_{\text{addr}} + N_{\text{sync}} + D_{\text{apb}}(2 + N_{\text{wait}})}{f_{\text{cpu}}}.$$

For a **posted write** into a device-memory write buffer (`Device-nGnRE` or an internal bus-bridge FIFO), the CPU retires the store instruction as soon as the address and data latch into the bridge buffer ($T_{\text{retire}} \approx 1 / f_{\text{cpu}}$), hiding the APB drain latency $T_{\text{drain}} = D_{\text{apb}}(2 + N_{\text{wait}}) / f_{\text{cpu}}$ behind subsequent ALU instructions. However, if firmware immediately clears a peripheral interrupt flag (`TIM->SR = 0`) and returns from the ISR (`BX LR`), the posted store may still sit in the write buffer while the NVIC re-samples the peripheral IRQ line! Because the flag has not yet cleared inside the timer register, the NVIC triggers a **spurious duplicate interrupt** unless software executes a read-back of the same peripheral register (forcing a synchronous non-posted stall) followed by `DSB`, guaranteeing $T_{\text{drain}}$ completes before exception return.

### B. `volatile` Abstract-Machine Ordering vs. CPU Store-Buffer Reordering

The C abstract machine defines `volatile` solely as an observable side-effect sequence between `volatile`-qualified accesses within a single thread. Let $V_1, V_2$ denote `volatile` accesses and $N_1, N_2$ denote ordinary non-`volatile` SRAM accesses (such as filling a DMA descriptor payload). A conforming compiler must preserve the program-order edge $V_1 \prec_{\text{comp}} V_2$, yet remains free to reorder an ordinary store $N_1$ across a `volatile` store $V_1$ (turning `buf[0] = x; DMA->GO = 1;` into `DMA->GO = 1; buf[0] = x;` unless a compiler barrier `asm volatile("" ::: "memory")` or C11 atomic release is present).

Even when the compiler emits machine instructions in exact program order $N_1 \prec_{\text{prog}} V_1$, hardware with a store buffer or non-strongly-ordered bus matrix can commit the two writes out of order across distinct memory ports:

$$\text{Program order: } \text{STR}(N_1, \text{SRAM}) \prec_{\text{prog}} \text{STR}(V_1, \text{MMIO}) \not\Longrightarrow \text{Bus visibility: } N_1 \prec_{\text{bus}} V_1.$$

Specifically, if `SRAM` sits behind a write-back cache or slow bank arbiter while `MMIO` reaches the peripheral over a fast unbuffered AHB path, the peripheral observes `DMA->GO = 1` before `buf[0]` arrives in SRAM. Inserting a hardware Data Memory Barrier (`DMB` on ARM, `fence w, o` on RISC-V) enforces a global visibility boundary: every store before the barrier must become visible to all observers (CPU, DMA, peripherals) before any store after the barrier issues. A Data Synchronization Barrier (`DSB`) is strictly stronger, stalling instruction fetch/execution until all prior bus transactions complete.

### C. Atomic Read-Modify-Write Race Probability Under Interrupt Preemption

Quantify the reliability hazard of non-atomic `GPIO->ODR |= mask` versus single-store `BSRR`. In machine code, `ODR |= mask` executes `LDR r0, [r1]` $\to$ `ORR r0, r0, #mask` $\to$ `STR r0, [r1]`. Let $N_{\text{rmw}}$ denote the number of core clock cycles between the latching of `LDR` on the bus and the commit of `STR` (typically $N_{\text{rmw}} = 3\text{–}6$ cycles including bus wait states). Any preempting ISR arriving inside this **vulnerability window** $t_{\text{vuln}} = N_{\text{rmw}} / f_{\text{cpu}}$ that modifies another bit of the same `ODR` register will have its write silently overwritten when foreground code resumes and executes `STR`.

Model asynchronous ISR arrivals as a stationary Poisson process with mean rate $\lambda_{\text{isr}}$ ($\text{s}^{-1}$). During a single foreground RMW update, the probability that zero preempting ISRs arrive inside $t_{\text{vuln}}$ is $\exp(-\lambda_{\text{isr}} t_{\text{vuln}})$, so the per-update corruption probability is:

$$P_{\text{race}} = 1 - \exp\!\left(-\lambda_{\text{isr}} t_{\text{vuln}}\right) \approx \lambda_{\text{isr}} \frac{N_{\text{rmw}}}{f_{\text{cpu}}} \qquad (\text{for }\lambda_{\text{isr}} t_{\text{vuln}} \ll 1).$$

If the foreground loop performs $R_{\text{rmw}}$ updates per second over continuous runtime $T$, the total number of RMW operations is $M = R_{\text{rmw}} T$. Assuming independent arrival phases across updates, the cumulative probability of suffering at least one silent pin-state corruption is:

$$P_{\text{corrupt}}(T) = 1 - \left(1 - P_{\text{race}}\right)^{R_{\text{rmw}} T} = 1 - \exp\!\left(-R_{\text{rmw}} \lambda_{\text{isr}} t_{\text{vuln}} T\right).$$

For a single-write `BSRR` instruction, no prior read state is carried across instructions ($N_{\text{rmw}} = 0 \implies t_{\text{vuln}} = 0$), collapsing $P_{\text{corrupt}}(T) = 0$ identically for all $T$. By contrast, even a seemingly tiny $P_{\text{race}} = 4 \times 10^{-5}$ at $R_{\text{rmw}} = 5{,}000\text{ s}^{-1}$ gives a mean time between silent corruptions of only $\text{MTTC} = (R_{\text{rmw}} \lambda_{\text{isr}} t_{\text{vuln}})^{-1} = 5\text{ s}$—explaining why RMW bugs pass short bench tests yet fail unpredictably during sustained field runs.

## 5. Quantitative Scaling & Regime Comparison

| Access / Synchronization Mechanism | Vulnerability Window $t_{\text{vuln}}$ | Compiler Reordering Guard | Hardware Bus / Cache Guard | Typical Failure Mode & Scaling |
| --- | --- | --- | --- | --- |
| Non-`volatile` MMIO pointer | N/A (eliminated) | None | None | Infinite spin loop; stores hoisted or deleted at `-O2` |
| `volatile` RMW (`ODR \|= mask`) | $N_{\text{rmw}} / f_{\text{cpu}}$ ($3\text{–}10$ cycles) | `volatile`-to-`volatile` only | None (`DMB`/`DSB` absent) | Silent ISR clobber with $P_{\text{corrupt}} = 1 - e^{-R_{\text{rmw}}\lambda_{\text{isr}} t_{\text{vuln}} T}$ |
| `volatile` + `PRIMASK` critical section | $0$ (IRQs masked) | Requires memory clobber | Needs `DSB` after unmask if timing critical | Eliminates RMW race but adds $t_{\text{crit}}$ jitter to all IRQs |
| Hardware atomic `BSRR` / bit-band store | $0$ (single bus write) | `volatile` preserves store | Posted write still needs `DSB`/read-back before ISR exit | Zero race across disjoint pins; write-only semantics |
| `Device-nGnRnE` + `DMB`/`DSB` barrier | $0$ for single store | Compiler barrier + `volatile` | Enforces global bus visibility & bridge drain | Slight pipeline stall ($2\text{–}12$ cycles), deterministic ordering |

## 6. Worked Example: Synthetic Peripheral Bank Sizing and Bitfield Masking

Consider a synthetic timer-and-GPIO peripheral bank anchored at base address `0x40014000` with `4` KiB (`4096` bytes) allocated, containing 32-bit registers at word offsets `0x00` (`CTRL`), `0x04` (`STAT`), `0x08` (`PRESC`), and `0x0C` (`BSRR`).

1. **Last Byte Address:** $A_{\text{end}} = \text{0x40014000} + 4096 - 1 = \text{0x40014000} + \text{0x0FFF} = \text{0x40014FFF}$.
2. **Bitfield Update:** Suppose `CTRL` currently holds `0x00001A34`, and bits `[7:4]` encode a 4-bit clock-divide selector that must change from `3` (`0b0011`) to `9` (`0b1001`) while preserving all other bits. Using mask `M = 0xFu << 4 = 0x000000F0`, clearing and inserting yields:
   $$\text{CTRL}_{\text{new}} = (\text{0x00001A34} \mathbin{\&} \sim\text{0x000000F0}) \mid (\text{9u} \ll 4) = \text{0x00001A04} \mid \text{0x00000090} = \text{0x00001A94}.$$
3. **Atomic Pin Action:** To set pin 11 and simultaneously clear pin 3 via a 32-bit `BSRR` (bits `[15:0]` set, bits `[31:16]` reset), firmware writes `(1u << 11) | (1u << (3 + 16)) = 0x00080800` in a single atomic 32-bit store.

## 7. Model Breakdown & Hardware/Timing Confounders

1. **MPU Memory-Type Misconfiguration (Write-Back Cacheable MMIO):** If an MPU region accidentally marks a peripheral aperture as Normal Write-Back Cacheable instead of `Device-nGnRnE`, a `volatile` status poll hits the L1 D-cache forever and a `BSRR` store lingers in a dirty cache line without reaching the physical pad.
2. **Write-Buffer Spurious Re-Entry on ISR Flag Clear:** On deeply pipelined Cortex-M7 cores with slow APB bridges ($D_{\text{apb}} = 4$), retiring a `TIM->SR = 0` write into the store buffer immediately before `BX LR` leaves the IRQ line asserted across exception exit, firing a phantom back-to-back interrupt unless a dummy read of `TIM->SR` plus `DSB` drains the bridge.
3. **C Bitfield Portability and Compiler Width Splitting:** Struct bitfields (`uint32_t div : 4;`) leave bit ordering, container access width, and RMW instruction emission implementation-defined; a compiler may emit an 8-bit `STRB` into a 32-bit-only peripheral register and trigger an imprecise bus fault.
4. **Destructive Read-to-Clear Side Effects:** Polling a status register whose read hardware clears latched flags (`W1C` vs `RC_W0`) inside a debugger memory watch window silently consumes interrupt events, masking bugs during interactive JTAG sessions that reappear in free-running silicon.

All register maps, bus-cycle timings, and race-rate examples above are synthetic instructional models; vendor silicon errata and safety-certified driver qualification (ISO 26262 / DO-178C / FDA medical-device standards) are explicitly outside course scope.
