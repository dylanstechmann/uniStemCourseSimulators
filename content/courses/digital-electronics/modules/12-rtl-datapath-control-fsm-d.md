# RTL Design: Datapath-Controller (FSMD) Partitioning and Serial Interface Timing

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Separating Datapath and Control (FSMD Architecture)

Register-Transfer Level (RTL) hardware separates computation from sequencing by partitioning a module into a **Datapath** and a **Control FSM** (together forming a Finite-State Machine with Datapath, **FSMD**):
- **Datapath:** Houses width-$W$ registers, multiplexers, comparators, adders/shifters, and memory interfaces. Registers update only on rising `CLK` edges under explicit enable signals (`load_acc`, `shift_en`, `sel_mux`) driven by the controller.
- **Control FSM:** Observes scalar status flags (`zero`, `done_cnt`, `rx_valid`, `busy`) from the datapath and asserts control enables state-by-state without performing wide arithmetic inside state transitions.

Clean FSMD partitioning enables explicit **area-throughput scheduling**: an unrolled spatial datapath completes an $N$-step reduction in $1$ cycle using $N$ arithmetic units, whereas a resource-shared multi-cycle datapath reuses $1$ adder/multiplier across $N$ clock cycles controlled by a loop counter, cutting combinational hardware $N$-fold at $N\times$ latency.

## 2. Ready/Valid Handshaking and Serial Peripheral Framing (SPI / UART)

Module-to-module interfaces avoid timing assumptions via **ready/valid** (`valid`/`ready`) flow control: a source drives `data` and asserts `valid`, holding both constant until the cycle where `valid && ready` both sample `1` on the rising clock edge—transferring exactly one item per handshake cycle without combinational dependency loops (never make `valid` combinationally depend on `ready`!).

Off-chip serial links convert parallel words into timed bitstreams:
- **Synchronous serial (SPI-style):** Shares an explicit `SCLK` line; data launches on one edge (e.g., falling `SCLK`) and samples on the opposite edge (rising `SCLK`), providing half a `SCLK` period ($T_{\text{SCLK}}/2$) of setup and hold margin against PCB trace skew.
- **Asynchronous serial (UART-style):** Transmits `1` start bit (`0`), $D$ data bits, optional parity, and $S$ stop bits (`1`) at baud rate $f_{\text{baud}}$ without a shared clock. A receiver oversampling at $16 \times f_{\text{baud}}$ detects the start-bit falling edge and samples bit centers at ticks $8, 24, 40, \dots$. Over $F = 1 + D + P + S$ frame bits, cumulative transmitter/receiver clock-frequency mismatch $\delta = |\Delta f / f|$ must keep the final stop-bit sampling offset well inside half a bit period ($< 0.5\text{ bit}$, typically $\le 0.35\text{ bit}$), bounding tolerable relative oscillator drift to $\delta_{\max} \approx \frac{0.5}{F}$.

## 3. Worked Example: Multi-Cycle FSMD Throughput and UART Oscillator Drift Budget

Evaluate an $8$-tap FIR accumulate FSMD and a UART serial interface:
1. **Resource sharing vs. unrolling:** Each tap requires one multiply-accumulate ($t_{\text{mul}} = 3.2\text{ ns}$, $t_{\text{add}} = 1.1\text{ ns}$, $t_{pcq} = 0.3\text{ ns}$, $t_{su} = 0.2\text{ ns}$). Pipelining multiplier and accumulator into a $2$-stage FSMD running $8$ taps takes $8 + 1 = 9$ cycles at $T_{\text{clk},\min} = 0.3 + 3.2 + 0.2 = 3.7\text{ ns}$ ($270.27\text{ MHz}$), completing an $8$-tap sample in $9 \times 3.7 = 33.3\text{ ns}$ ($30.03\text{ MSamples/s}$) using just *one* multiplier.
2. **UART frame efficiency and clock mismatch:** A $115{,}200\text{ baud}$ UART frame using $1$ start, $8$ data, $1$ even-parity, and $1$ stop bit ($F = 11$ total bits) carries $8$ payload bits per $11$ wire bits, giving framing efficiency $\eta = 8/11 = 72.73\%$ and net payload throughput $115{,}200 \times (8/11) = 83{,}782\text{ bit/s}$. To keep the $10.5$-bit sample center from drifting by more than $\pm 0.35\text{ bit}$ under combined TX + RX clock error, total relative clock mismatch must satisfy $(10.5)\,\delta_{\text{tot}} \le 0.35 \implies \delta_{\text{tot}} \le 3.33\%$ (or $\le 1.67\%$ per endpoint).

## 4. Model Assumptions and Scope Boundaries

FSMD throughput counts assume zero external memory wait states; UART oscillator bounds assume zero line-driver asymmetric rise/fall skew. Full protocol verification (AXI4/USB/CAN arbitration) is studied in `embedded-systems` and `computer-architecture-embedded-systems`.
