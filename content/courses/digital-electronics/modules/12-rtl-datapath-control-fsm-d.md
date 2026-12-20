# RTL Design: Datapath-Controller (FSMD) Partitioning and Serial Interface Timing

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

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

## 3. First-Principles Derivation

### A. Formal ASM / FSMD Datapath-Control Partitioning

Attempting to model a hardware algorithm operating on $m$ data registers of width $W$ bits as a monolithic flat FSM creates a state space of size $|S_{\text{flat}}| = |Q| \cdot 2^{m W}$ (e.g., $> 10^{19}$ states for two $32$-bit registers!), making explicit state enumeration impossible. An **Algorithmic State Machine with Datapath (FSMD)** factors the global transition system into a small control state $q_t \in Q$ ($|Q| \sim 4\text{–}32$) coupled to a structured data register vector $\mathbf{D}_t \in (\{0, 1\}^W)^m$ via narrow scalar status predicates $\mathbf{s}(\mathbf{D}_t) \in \{0, 1\}^p$ and control vectors $\mathbf{c}(q_t) \in \{0, 1\}^c$:

$$\begin{aligned}
q_{t+1} &= \delta\!\bigl(q_t,\; \mathbf{s}(\mathbf{D}_t),\; \mathbf{x}_{\text{ctrl},t}\bigr), \\
\mathbf{D}_{t+1} &= \Phi\!\bigl(\mathbf{D}_t,\; \mathbf{c}(q_t),\; \mathbf{x}_{\text{data},t}\bigr).
\end{aligned}$$

In this factored representation, the worst-case synchronous critical path separates cleanly into three auditable timing arcs: (1) internal control loop $t_{pcq} + t_{pd,\delta} + t_{su}$, (2) datapath-to-control status arc $t_{pcq} + t_{pd,\text{cmp}} + t_{pd,\delta} + t_{su}$, and (3) control-to-datapath enable/ALU arc $t_{pcq} + t_{pd,\text{ctrl}} + t_{pd,\text{mux}} + t_{pd,\text{ALU}} + t_{su}$. Registering the control outputs (Moore FSMD) eliminates $t_{pd,\text{ctrl}}$ from the ALU arc and isolates datapath timing closure cleanly.

### B. Critical-Path Pipelining Throughput-Latency Law and Retiming

Consider a feed-forward combinational datapath of total propagation delay $T_{\text{comb}}$ bounded by input/output registers with per-stage sequential overhead $t_{\text{reg}} = t_{c\text{-}q,\max} + t_{\text{su}} + t_{\text{jitter}} - t_{\text{skew}}$. Inserting $K - 1$ evenly balanced internal pipeline registers partitions the datapath into $K$ stages of combinational delay $T_{\text{comb}} / K$, setting minimum clock period $T_{\text{pipe}}(K)$, steady-state throughput $f_{\text{pipe}}(K)$ (at $1$ result per cycle), and end-to-end per-item latency $L_{\text{pipe}}(K)$:

$$T_{\text{pipe}}(K) = \frac{T_{\text{comb}}}{K} + t_{\text{reg}}, \qquad f_{\text{pipe}}(K) = \frac{1}{\frac{T_{\text{comb}}}{K} + t_{\text{reg}}}, \qquad L_{\text{pipe}}(K) = K\,T_{\text{pipe}}(K) = T_{\text{comb}} + K\,t_{\text{reg}}.$$

Divide pipelined throughput by unpipelined throughput $f_1 = 1 / (T_{\text{comb}} + t_{\text{reg}})$ to obtain the exact speedup law and its saturation asymptote:

$$\text{Speedup}(K) = \frac{f_{\text{pipe}}(K)}{f_1} = \frac{T_{\text{comb}} + t_{\text{reg}}}{\frac{T_{\text{comb}}}{K} + t_{\text{reg}}} = \frac{K\,(1 + \gamma)}{1 + K\,\gamma}, \qquad \gamma \equiv \frac{t_{\text{reg}}}{T_{\text{comb}}}.$$

As $K \to \infty$, throughput hits an absolute hard ceiling $f_{\text{pipe}}(\infty) = 1 / t_{\text{reg}}$ (speedup bounded by $1 + 1/\gamma$), while latency grows linearly as $+K t_{\text{reg}}$ and register power climbs linearly with $K$! Consequently, optimal pipeline depth occurs in the knee where $T_{\text{comb}}/K \approx (3\text{–}6)\,t_{\text{reg}}$. When combinational blocks cannot be sliced symmetrically, **Leiserson–Saxe retiming** assigns an integer lag $r(v) \in \mathbb{Z}$ to each combinational node $v$ (moving $r(v)$ registers from outgoing edges to incoming edges), transforming edge register counts via $w_r(u, v) = w(u, v) + r(v) - r(u) \ge 0$ to minimize the longest zero-register path while preserving exact cycle-accurate I/O latency.

### C. Resource-Sharing MUX Overhead and Exact UART Oversampling Drift Inequality

When folding $M$ identical operations onto a single shared functional unit of delay $t_{\text{op}}$ and area $A_{\text{op}}$, routing $M$ operand pairs into the shared unit requires two $M$-to-$1$ input multiplexers of area $A_{\text{mux}}(M) \approx (M - 1) A_{\text{mux2}}$ and logarithmic delay $t_{\text{mux}}(M) \approx \lceil \log_2 M \rceil\,t_{\text{mux2}}$, plus a control counter/FSM of area $A_{\text{ctrl}}$. Comparing spatial unrolling against $M$-fold sharing gives exact throughput and net area savings:

$$\Theta_{\text{shared}} = \frac{1}{M\bigl(t_{\text{op}} + t_{\text{mux}}(M) + t_{\text{reg}}\bigr)}, \qquad \Delta A_{\text{saved}} = (M - 1) A_{\text{op}} - 2 A_{\text{mux}}(M) - A_{\text{ctrl}}.$$

Resource sharing only pays off in area when $A_{\text{op}} \gg 2 A_{\text{mux2}}$ (true for wide multipliers or dividers, often false for narrow adders where the MUX tree costs as much area and delay as a second adder!).

For an asynchronous **UART** frame of $F = 1 + D + P + S$ bits received by an oversampling clock at $O_s \times f_{\text{baud}}$ (typically $O_s = 16$), the start-bit falling edge aligns only within one oversampling tick, creating an initial quantization uncertainty of $\pm \frac{1}{2 O_s}$ bit periods (i.e., $\pm 1/32 = \pm 0.03125\text{ bit}$ at $16\times$). Sampling the final stop bit at nominal center $N_s = F - 0.5$ bit periods after the start edge accumulates relative frequency error $\delta_{\text{tot}} = |\delta_{\text{TX}} - \delta_{\text{RX}}| \le \delta_{\text{TX}} + \delta_{\text{RX}}$, requiring total timing offset to stay strictly inside $\pm 0.5\text{ bit}$ (or tighter guard $\Delta_{\text{guard}}$ accounting for asymmetric line-driver slew):

$$N_s\,\delta_{\text{tot}} + \frac{1}{2 O_s} < 0.5 \implies \delta_{\text{tot},\max} = \frac{0.5 - \frac{1}{2 O_s}}{F - 0.5}.$$

For an $11$-bit frame ($N_s = 10.5$) at $O_s = 16$, the strict theoretical ceiling is $(0.5 - 0.03125)/10.5 = 4.46\%$ combined ($\pm 2.23\%$ per endpoint) before line-driver rise/fall asymmetry and clock jitter reduce the engineering budget further to $\approx 3.33\%$ combined.

## 4. Quantitative Scaling & Regime Comparison

| RTL / Interface Architecture | Throughput Scaling | End-to-End Latency | Area / Hardware Cost | Timing / Protocol Constraint | Ideal Application Regime |
| --- | --- | --- | --- | --- | --- |
| Unrolled spatial datapath | $1$ result/cycle (max) | $1$ cycle (long $T_{\text{comb}}$) | $M \cdot A_{\text{op}}$ (highest) | Long combinational setup path | Low-latency parallel DSP when area permits |
| $K$-stage balanced pipeline | $f_{\text{pipe}} = 1/(T_{\text{comb}}/K + t_{\text{reg}})$ | $T_{\text{comb}} + K t_{\text{reg}}$ | $A_{\text{comb}} + (K-1) A_{\text{reg}}$ | Saturates near $1/t_{\text{reg}}$; RAW hazards | High-throughput streaming ALUs / FIR filters |
| $M$-fold resource-shared FSMD | $1 / (M T_{\text{clk}})$ | $M T_{\text{clk}}$ (plus control) | $1\cdot A_{\text{op}} + 2 A_{\text{mux}}(M)$ | MUX tree adds $O(\log_2 M)$ delay | Area-constrained multipliers, FPGA DSP slices |
| Ready/valid skid-buffered link | Up to $1$ transfer/cycle | $+1$ cycle per skid stage | $2\times$ payload register width | Zero combinational `ready` path | Backpressured SoC pipelines, decoupled RTL |
| Synchronous SPI serial link | Up to $f_{\text{SCLK}}$ bit/s | $W / f_{\text{SCLK}}$ | Shift reg + shared `SCLK` | Half-cycle $T_{\text{SCLK}}/2$ skew/setup margin | Short-range PCB sensors, flash, ADC/DACs |
| Asynchronous UART serial link | $f_{\text{baud}} \cdot (D / F)$ net | $F / f_{\text{baud}}$ | Shift reg + $16\times$ oversampler | $\delta_{\text{tot}} < (0.5 - 1/(2O_s))/(F - 0.5)$ | Low-pin-count debug consoles, legacy serial |

## 5. Worked Example: Multi-Cycle FSMD Throughput and UART Oscillator Drift Budget

Evaluate an $8$-tap FIR accumulate FSMD and a UART serial interface:
1. **Resource sharing vs. unrolling:** Each tap requires one multiply-accumulate ($t_{\text{mul}} = 3.2\text{ ns}$, $t_{\text{add}} = 1.1\text{ ns}$, $t_{pcq} = 0.3\text{ ns}$, $t_{su} = 0.2\text{ ns}$). Pipelining multiplier and accumulator into a $2$-stage FSMD running $8$ taps takes $8 + 1 = 9$ cycles at $T_{\text{clk},\min} = 0.3 + 3.2 + 0.2 = 3.7\text{ ns}$ ($270.27\text{ MHz}$), completing an $8$-tap sample in $9 \times 3.7 = 33.3\text{ ns}$ ($30.03\text{ MSamples/s}$) using just *one* multiplier.
2. **UART frame efficiency and clock mismatch:** A $115{,}200\text{ baud}$ UART frame using $1$ start, $8$ data, $1$ even-parity, and $1$ stop bit ($F = 11$ total bits) carries $8$ payload bits per $11$ wire bits, giving framing efficiency $\eta = 8/11 = 72.73\%$ and net payload throughput $115{,}200 \times (8/11) = 83{,}782\text{ bit/s}$. To keep the $10.5$-bit sample center from drifting by more than $\pm 0.35\text{ bit}$ under combined TX + RX clock error, total relative clock mismatch must satisfy $(10.5)\,\delta_{\text{tot}} \le 0.35 \implies \delta_{\text{tot}} \le 3.33\%$ (or $\le 1.67\%$ per endpoint).

## 6. Model Breakdown & Silicon/Board Confounders

1. **Ready/Valid Combinational Dependency Deadlocks:** If a producer waits to assert `valid` until it sees `ready = 1` while the consumer waits to assert `ready` until it sees `valid = 1`, both modules deadlock permanently at `0/0`. Even one-way combinational `ready` propagation across $10$ chained pipeline stages creates a cross-chip critical path unless broken by $2$-entry elastic skid buffers.
2. **Data-Hazard Pipeline Bubbles Eroding $f_{\text{pipe}}$ Throughput:** The ideal throughput law $f_{\text{pipe}}(K) = 1 / (T_{\text{comb}}/K + t_{\text{reg}})$ assumes independent streaming inputs every cycle. In feedback accumulators ($y[n] = y[n-1] + x[n]$), pipelining the adder into $K$ stages introduces a $K$-cycle read-after-write (RAW) dependency loop that collapses effective throughput by $1/K$ unless interleaved across $K$ independent channels.
3. **MUX-Tree Overheads Defeating Fine-Grained Resource Sharing:** Folding four $16$-bit adders onto one shared adder requires two $4:1$ $16$-bit input muxes plus a $4$-register demux bank—frequently consuming more LUTs and longer critical-path delay than keeping parallel dedicated adders on modern FPGAs with hard carry chains.
4. **UART Line-Driver Asymmetric Slew and RC Filter Distortion:** Long cables or slow optocouplers with unequal rise and fall propagation delays ($t_{pLH} \ne t_{pHL}$) shift the start-bit falling edge relative to rising data bits, consuming up to $0.10\text{–}0.15\text{ bit}$ of the $\pm 0.5\text{ bit}$ sampling eye and slashing actual tolerable oscillator drift well below the ideal $4.46\%$ ceiling.

FSMD throughput counts assume zero external memory wait states; UART oscillator bounds assume zero line-driver asymmetric rise/fall skew. Full protocol verification (AXI4/USB/CAN arbitration) is studied in `embedded-systems` and `computer-architecture-embedded-systems`. Foundry RTL sign-off, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are outside this synthetic module.
