# Peripheral Buses (SPI, I2C, CAN, AXI), Framing Overhead, and DMA Burst Offload

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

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

## 4. Worked Example: Synthetic I2C Sensor and AXI DMA Engine `BusNode-P6`

Consider `BusNode-P6` running a CPU at $f_{\text{clk}} = 80.0\text{ MHz}$ ($8.00 \times 10^{7}\text{ cycles/s}$). A sensor streams $4\text{-byte}$ payloads over a $400.0\text{ kbit/s}$ I2C bus at $f_{\text{pkt}} = 2000\text{ transactions/s}$ ($R_{\text{bytes}} = 8000\text{ B/s}$). Compare byte-by-byte IRQ handling ($C_{\text{ISR}} = 200\text{ cycles/byte}$) against block DMA over a $64\text{-byte}$ ring block ($16$ transactions per block, $C_{\text{setup}} + C_{\text{done}} = 320\text{ cycles/block}$).

1. **I2C framing overhead and bus utilization:** Each 4-byte I2C transaction requires $9(4 + 1) + 2 = 47\text{ bit-times}$ for $32\text{ payload bits}$.
   - Frame goodput efficiency: $\eta_{\text{frame}} = 32 / 47 = 0.6809$ ($68.1\%$).
   - Transaction duration: $47 / (4.00 \times 10^{5}\text{ bit/s}) = 1.175 \times 10^{-4}\text{ s} = 0.1175\text{ ms}$.
   - Bus utilization: $R_{\text{wire}} = 2000 \times 47 = 94.0\text{ kbit/s}$, so $U_{\text{bus}} = 94.0 / 400.0 = 23.5\%$.
2. **CPU cycle offload with DMA:**
   - Per-byte IRQ load: $(8000 \times 200) / (8.00 \times 10^{7}) = 0.0200$ ($2.00\%$ CPU).
   - Block DMA load ($64\text{ B}$ blocks = $125\text{ blocks/s}$): $(125 \times 320) / (8.00 \times 10^{7}) = 0.00050$ ($0.050\%$ CPU)—a **$40.0\times$ reduction** in CPU I/O overhead!

## 5. Model Assumptions and Non-Operational Boundaries

Protocol calculations assume ideal bus waveforms, no I2C clock stretching by slow targets, and zero CAN error-frame retransmissions. AXI contention assumes symmetric arbitration without burst starvation. Physical PCB trace impedance, termination resistors, and vendor DMA register setup code are omitted.
