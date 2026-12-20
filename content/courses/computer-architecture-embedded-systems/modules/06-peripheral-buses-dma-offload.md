# Peripheral Buses (SPI, I2C, CAN, AXI), Framing Overhead, and DMA Burst Offload

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Synchronous, Open-Drain, Fieldbus, and On-Chip Bus Protocols

Embedded processors exchange sensor frames and actuator commands across distinct physical and protocol layers whose framing rules cap usable payload throughput far below raw clock speed:
- **SPI (Serial Peripheral Interface):** Full-duplex synchronous push-pull link (`SCLK`, `MOSI`, `MISO`, `CS_n`). Data transfers 1 payload bit per clock edge without per-byte addressing or ACK bits, achieving high wire efficiency ($\eta \approx 1.0$ inside an active `CS_n` burst, minus optional inter-frame chip-select guard intervals).
- **I2C (Inter-Integrated Circuit):** Two-wire half-duplex open-drain bus (`SDA`, `SCL`) with pull-up resistors. Every byte requires **9 clock cycles** (`8` data bits + `1` ACK/NACK bit), preceded by a `START` condition (`1` effective bit-time), a `7-bit` target address + `1-bit` R/W + `1` ACK (`9` clocks), and ended by a `STOP` condition (`1` bit-time). Transferring $N_{\text{bytes}}$ of payload therefore takes $9(N_{\text{bytes}} + 1) + 2$ bit-times (ignoring clock stretching).
- **CAN 2.0A / Classic CAN:** Differential multi-master bus using non-destructive bitwise arbitration (`ID` priority). A standard data frame carrying $N_{\text{bytes}} \in [0, 8]$ payload bytes adds `44` fixed protocol bits (`SOF`, `11-bit ID`, `RTR`, `IDE`, `r0`, `4-bit DLC`, `15-bit CRC`, `CRC delimiter`, `ACK`, `ACK delimiter`, `EOF`) plus `3` interframe space bits (`47` overhead bits total), **plus dynamic bit-stuffing**: whenever 5 consecutive identical bits appear across `SOF` through `CRC`, the transmitter inserts an opposite stuff bit (worst-case expanding the `34 + 8 N_bytes` bit stuffable region by $\lfloor (34 + 8 N_{\text{bytes}} - 1) / 4 \rfloor$ bits).
- **AXI4 (Advanced eXtensible Interface):** On-chip split-transaction memory-mapped interconnect with decoupled read/write address, data, and response channels. A single burst of $L_{\text{beats}}$ beats of width $W_{\text{bus}}$ bytes transfers $L_{\text{beats}} \cdot W_{\text{bus}}$ bytes across $L_{\text{beats}} + C_{\text{addr/turn}}$ bus cycles, amortizing address-phase latency over long bursts.

## 2. Frame Efficiency, Wire Rate, and Bus Utilization

Let $b_{\text{payload}}$ denote useful payload bits per transaction and $b_{\text{wire}}$ denote total physical bit-times consumed on the wire (including headers, addresses, ACK/CRC/EOF, stuff bits, and inter-frame gaps):

$$\eta_{\text{frame}} = \frac{b_{\text{payload}}}{b_{\text{wire}}}, \qquad R_{\text{wire}} = f_{\text{pkt}} \cdot b_{\text{wire}}, \qquad U_{\text{bus}} = \frac{R_{\text{wire}}}{R_{\text{bus}}},$$

where $f_{\text{pkt}}$ is the transaction rate ($\text{frames/s}$) and $R_{\text{bus}}$ is the raw nominal link bit rate ($\text{bit/s}$). On shared arbitration buses like CAN, deterministic bounded queuing delay degrades sharply once sustained utilization $U_{\text{bus}}$ climbs above roughly $70\text{–}80\%$, and saturation ($U_{\text{bus}} \ge 1$) drops low-priority frames indefinitely.

## 3. Polling vs. Interrupt-Driven I/O vs. DMA Burst Offload

Transferring data between peripherals and SRAM consumes CPU cycles in one of three modes:
1. **Programmed polling:** CPU spins reading a status register until ready; wastes nearly $100\%$ of polling window cycles.
2. **Per-byte / per-word interrupt-driven I/O:** Peripheral raises an IRQ every byte (or FIFO threshold), forcing context stacking, ISR execution, and unstacking of $C_{\text{ISR}}$ cycles per event:
   $$U_{\text{CPU,IRQ}} = \frac{R_{\text{bytes}} \cdot C_{\text{ISR}}}{f_{\text{clk}}}.$$
3. **Direct Memory Access (DMA) burst offload:** The CPU programs source/destination addresses, transfer length $N_{\text{bytes}}$, and trigger source once ($C_{\text{setup}}$ cycles), then the DMA controller acts as a bus master moving all $N_{\text{bytes}}$ autonomously and raising **one completion interrupt** ($C_{\text{done}}$ cycles) per block:
   $$U_{\text{CPU,DMA}} = \frac{(R_{\text{bytes}} / N_{\text{bytes}}) (C_{\text{setup}} + C_{\text{done}})}{f_{\text{clk}}}.$$

While DMA slashes CPU interrupt load by roughly $N_{\text{bytes}} \times$, it introduces **bus-master memory contention** (cycle stealing on the AHB/AXI interconnect) and **cache coherency hazards**: if DMA writes new sensor samples into SRAM while stale copies sit in a write-back CPU data cache, the CPU must invalidate that cache range after the DMA transfer completes (or place DMA descriptors/buffers in non-cacheable SRAM).

## 4. First-Principles Derivation

### A. Shared Bus Arbiter Utilization and Queuing Contention

Consider $M$ masters (CPU cores, DMA channels, or CAN nodes) contending for a single non-preemptive shared bus of raw transfer capacity $R_{\mathrm{bus}}$, where master $i$ generates transactions at mean rate $\lambda_i$ with deterministic service time $S_i = b_{\mathrm{wire},i} / R_{\mathrm{bus}}$ (or burst duration $T_{\mathrm{tx},i}$). Total bus utilization is the dimensionless load factor:

$$\rho = \sum_{i=1}^{M} \lambda_i S_i < 1.$$

Under Poisson arrivals and constant service time $S$ across homogeneous transactions (an `M/D/1` queue), Pollaczek–Khinchine balance yields mean queuing wait time $W_q$ before bus grant:

$$W_q = \frac{\rho\, S}{2(1 - \rho)}, \qquad W_{\mathrm{tot}} = S + W_q = S \left(1 + \frac{\rho}{2(1 - \rho)}\right).$$

Notice the hyperbolic singularity $(1 - \rho)^{-1}$: pushing utilization from $\rho = 0.50$ to $\rho = 0.90$ multiplies mean queuing delay by $9\times$! Under strict **fixed-priority non-preemptive bus arbitration** (such as CAN ID arbitration or static AHB priority), the worst-case blocking time experienced by a high-priority message $m$ from any lower-priority frame already occupying the bus is $B_m = \max_{k \in \mathrm{lp}(m)} S_k$, and its worst-case queuing delay satisfies the fixed-point recurrence $w_m = B_m + \sum_{j \in \mathrm{hp}(m)} \lceil (w_m + \tau_{\mathrm{bit}}) / T_j \rceil S_j$.

### B. DMA Burst Offload Speedup vs. Burst-Hogging Blocking Time

Comparing CPU I/O utilization under per-byte IRQ handling ($U_{\mathrm{CPU,IRQ}} = R_{\mathrm{bytes}} C_{\mathrm{ISR}} / f_{\mathrm{clk}}$) against $N_{\mathrm{bytes}}$-byte block DMA ($U_{\mathrm{CPU,DMA}} = (R_{\mathrm{bytes}} / N_{\mathrm{bytes}})(C_{\mathrm{setup}} + C_{\mathrm{done}}) / f_{\mathrm{clk}}$) gives the exact CPU-offload speedup factor:

$$S_{\mathrm{DMA}} = \frac{U_{\mathrm{CPU,IRQ}}}{U_{\mathrm{CPU,DMA}}} = N_{\mathrm{bytes}} \cdot \frac{C_{\mathrm{ISR}}}{C_{\mathrm{setup}} + C_{\mathrm{done}}}.$$

However, DMA is not free on a shared SRAM/AHB fabric. If a DMA engine transfers an atomic burst of $L_{\mathrm{burst}}$ beats at $T_{\mathrm{beat}}$ cycles/beat plus $T_{\mathrm{arb}}$ arbitration turnaround cycles while holding the bus master grant, a CPU load/store stalls for worst-case burst-hogging blocking time:

$$B_{\mathrm{DMA}} = L_{\mathrm{burst}} \cdot T_{\mathrm{beat}} + T_{\mathrm{arb}}.$$

Furthermore, if sustained DMA traffic consumes fraction $\rho_{\mathrm{DMA}} = \mathrm{BW}_{\mathrm{DMA}} / \mathrm{BW}_{\mathrm{bus}} < 1$ of shared memory-bus cycles, a memory-bound CPU routine that would take $T_{\mathrm{CPU},0}$ alone stretches by cycle stealing to:

$$T_{\mathrm{CPU,contended}} = \frac{T_{\mathrm{CPU},0}}{1 - \rho_{\mathrm{DMA}}}.$$

Thus excessively long DMA bursts ($L_{\mathrm{burst}} \gg 1$) maximize bus efficiency yet simultaneously inflate worst-case CPU interrupt/load latency $B_{\mathrm{DMA}}$—motivating bounded `INCR4`/`INCR8` burst limits or dedicated dual-port SRAM banks.

### C. Little's Law FIFO Depth Sizing

A hardware peripheral FIFO bridges asynchronous arrival bursts against periodic DMA/CPU service. By **Little's Law**, for any stable queuing buffer ($\lambda_{\mathrm{in}} < \mu_{\mathrm{out}}$), the long-run time-average queue occupancy $L_{\mathrm{avg}}$ equals the arrival rate $\lambda$ times mean residence time $W$:

$$L_{\mathrm{avg}} = \lambda \cdot W.$$

In deterministic real-time firmware, average occupancy is insufficient: sizing the FIFO to guarantee zero overrun under worst-case service latency $W_{\max}$ (covering interrupt masking, bus blocking $B_{\mathrm{DMA}}$, and arbitration delay) requires worst-case burst depth:

$$D_{\mathrm{FIFO,min}} = \left\lceil \lambda_{\mathrm{peak}} \cdot W_{\max} \right\rceil \quad \text{items (bytes or frames)}.$$

When DMA triggers at a programmable RX watermark $W_{\mathrm{trig}} \in [1, D_{\mathrm{FIFO}} - 1]$, the remaining headroom $D_{\mathrm{FIFO}} - W_{\mathrm{trig}}$ must strictly exceed $\lceil \lambda_{\mathrm{peak}} \cdot L_{\mathrm{DMA,resp}} \rceil$ so new bytes arriving while DMA arbitrates for the bus never overwrite unread entries.

### D. Quantitative Scaling & Regime Comparison

| Bus / Offload Mechanism | Exact Governing Metric | Latency / Throughput Scaling | Key Failure Threshold |
| --- | --- | --- | --- |
| I2C open-drain framing | $b_{\mathrm{wire}} = 9(N_{\mathrm{bytes}} + 1) + 2$ | Efficiency rises with $N_{\mathrm{bytes}}$ toward $8/9 = 88.9\%$ | Pull-up RC rise time & target clock stretch |
| Shared bus queuing (`M/D/1`) | $W_q = \rho S / (2(1 - \rho))$ | Diverges hyperbolically as $\rho \to 1^-$ | Queuing blowout above $\rho \approx 0.70\text{–}0.80$ |
| Block DMA offload | $S_{\mathrm{DMA}} = N_{\mathrm{bytes}} C_{\mathrm{ISR}}/(C_{\mathrm{setup}}+C_{\mathrm{done}})$ | Linear CPU relief in block size $N_{\mathrm{bytes}}$ | Burst-hogging $B_{\mathrm{DMA}} = L_{\mathrm{burst}} T_{\mathrm{beat}} + T_{\mathrm{arb}}$ |
| Peripheral RX FIFO sizing | $D_{\mathrm{FIFO,min}} = \lceil \lambda_{\mathrm{peak}} W_{\max} \rceil$ | Linear in peak ingress rate and $W_{\max}$ | Silent overrun if $D_{\mathrm{FIFO}} - W_{\mathrm{trig}} < \lambda_{\mathrm{peak}} L_{\mathrm{resp}}$ |

## 5. Worked Example: Synthetic I2C Sensor and AXI DMA Engine `BusNode-P6`

Consider `BusNode-P6` running a CPU at $f_{\text{clk}} = 80.0\text{ MHz}$ ($8.00 \times 10^{7}\text{ cycles/s}$). A sensor streams $4\text{-byte}$ payloads over a $400.0\text{ kbit/s}$ I2C bus at $f_{\text{pkt}} = 2000\text{ transactions/s}$ ($R_{\text{bytes}} = 8000\text{ B/s}$). Compare byte-by-byte IRQ handling ($C_{\text{ISR}} = 200\text{ cycles/byte}$) against block DMA over a $64\text{-byte}$ ring block ($16$ transactions per block, $C_{\text{setup}} + C_{\text{done}} = 320\text{ cycles/block}$).

1. **I2C framing overhead and bus utilization:** Each 4-byte I2C transaction requires $9(4 + 1) + 2 = 47\text{ bit-times}$ for $32\text{ payload bits}$.
   - Frame goodput efficiency: $\eta_{\text{frame}} = 32 / 47 = 0.6809$ ($68.1\%$).
   - Transaction duration: $47 / (4.00 \times 10^{5}\text{ bit/s}) = 1.175 \times 10^{-4}\text{ s} = 0.1175\text{ ms}$.
   - Bus utilization: $R_{\text{wire}} = 2000 \times 47 = 94.0\text{ kbit/s}$, so $U_{\text{bus}} = 94.0 / 400.0 = 23.5\%$.
2. **CPU cycle offload with DMA:**
   - Per-byte IRQ load: $(8000 \times 200) / (8.00 \times 10^{7}) = 0.0200$ ($2.00\%$ CPU).
   - Block DMA load ($64\text{ B}$ blocks = $125\text{ blocks/s}$): $(125 \times 320) / (8.00 \times 10^{7}) = 0.00050$ ($0.050\%$ CPU)—a **$40.0\times$ reduction** in CPU I/O overhead!

## 6. Model Breakdown & Microarchitectural Confounders

Idealized framing and `M/D/1` bus formulas break down when slow I2C slave devices hold `SCL` low via **clock stretching** (extending bit-times unpredictably), when electromagnetic bursts trigger CAN **error frames** and automatic retransmissions (spiking transient $\rho$ past $1.0$), or when AXI/AHB interconnects exhibit **head-of-line blocking** across shared slave bridges where a slow APB peripheral stalls high-priority SRAM fetches behind it. Additionally, Little's Law guarantees mean queue occupancy rather than tail quantiles, so bursty arrivals require explicit worst-case burst envelopes $D_{\mathrm{FIFO,min}}$ rather than average $L_{\mathrm{avg}}$. Physical PCB trace impedance, termination resistors, vendor DMA register setup code, and functional-safety certification claims (no ISO 26262, DO-178C, IEC 61508, or clinical claim) are excluded.
