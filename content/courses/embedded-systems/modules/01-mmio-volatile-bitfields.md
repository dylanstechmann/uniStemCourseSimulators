# Microcontroller Memory Maps, MMIO Registers, `volatile` Semantics, and Bitwise Control

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 4. Worked Example: Synthetic Peripheral Bank Sizing and Bitfield Masking

Consider a synthetic timer-and-GPIO peripheral bank anchored at base address `0x40014000` with `4` KiB (`4096` bytes) allocated, containing 32-bit registers at word offsets `0x00` (`CTRL`), `0x04` (`STAT`), `0x08` (`PRESC`), and `0x0C` (`BSRR`).

1. **Last Byte Address:** $A_{\text{end}} = \text{0x40014000} + 4096 - 1 = \text{0x40014000} + \text{0x0FFF} = \text{0x40014FFF}$.
2. **Bitfield Update:** Suppose `CTRL` currently holds `0x00001A34`, and bits `[7:4]` encode a 4-bit clock-divide selector that must change from `3` (`0b0011`) to `9` (`0b1001`) while preserving all other bits. Using mask `M = 0xFu << 4 = 0x000000F0`, clearing and inserting yields:
   $$\text{CTRL}_{\text{new}} = (\text{0x00001A34} \mathbin{\&} \sim\text{0x000000F0}) \mid (\text{9u} \ll 4) = \text{0x00001A04} \mid \text{0x00000090} = \text{0x00001A94}.$$
3. **Atomic Pin Action:** To set pin 11 and simultaneously clear pin 3 via a 32-bit `BSRR` (bits `[15:0]` set, bits `[31:16]` reset), firmware writes `(1u << 11) | (1u << (3 + 16)) = 0x00080800` in a single atomic 32-bit store.

## 5. Model Assumptions and Scope Boundaries

This treatment assumes strongly ordered device-memory attributes (`nGnRnE` / uncacheable MMIO regions) configured in the MPU or memory-map decoder. If a peripheral window is mistakenly mapped as write-back cacheable normal memory, `volatile` alone cannot flush dirty cache lines to hardware pins. All register maps above are synthetic instructional examples; vendor silicon errata and safety-certified driver qualification (ISO 26262 / DO-178C) are outside course scope.
