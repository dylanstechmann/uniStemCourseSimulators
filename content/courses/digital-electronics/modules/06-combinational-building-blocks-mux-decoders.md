# Combinational Building Blocks: Multiplexers, Decoders, Encoders, and Shifters

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Multiplexers and Shannon-Decomposition Logic Synthesis

A $2^k$-to-$1$ multiplexer (mux) routes one of $2^k$ data inputs $D_0, \dots, D_{2^k-1}$ to a single output $Y$ selected by a $k$-bit address $S_{k-1..0}$:

$$Y = \sum_{i=0}^{2^k - 1} m_i(S)\,D_i.$$

Because this equation directly implements Shannon's expansion theorem, a $2^k$-to-$1$ mux can realize *any* Boolean function of $k$ variables using fixed constants $\{0, 1\}$ on its data inputs, or *any* Boolean function of $k + 1$ variables by connecting the $(k+1)$-th variable (say $X$), its complement $\overline{X}$, $0$, or $1$ to each data port $D_i$ (evaluating the cofactor $F|_{S=i}$). Large multiplexers scale cleanly as balanced binary trees of $2$-to-$1$ transmission-gate or CMOS-gate muxes, yielding logarithmic path depth $O(k) = O(\log_2 M)$ for $M = 2^k$ inputs.

## 2. Binary Decoders, Priority Encoders, and Tri-State vs. Mux Interconnect

An $n$-to-$2^n$ **binary decoder** with enable $E$ asserts exactly one output line $Y_i = E \cdot m_i(A_{n-1..0})$ (active-high) or $\overline{Y_i} = \overline{E \cdot m_i}$ (active-low). Because a decoder produces all $2^n$ minterms simultaneously, pairing an $n$-to-$2^n$ decoder with an external OR gate (or NAND gate for active-low outputs) realizes arbitrary $n$-variable multi-output Boolean functions cleanly without re-synthesizing separate product terms. Wide decoders factor hierarchically—for example, building a $4$-to-$16$ decoder from five $2$-to-$4$ decoders with enable inputs—keeping gate fan-in bounded.

An **encoder** performs the inverse compression ($2^n$ inputs to an $n$-bit index), but raw binary encoders fail if multiple inputs assert simultaneously. A **priority encoder** resolves contention deterministically by assigning strict precedence (typically highest index $D_{2^n-1}$ down to $D_0$) and outputting a separate `valid` flag $V = \bigvee_i D_i$ so an all-zero input vector is never confused with active index $0$. On shared internal buses, **tri-state buffers** permit multiple drivers to enter high-impedance (`Hi-Z`) states when disabled; however, overlapping enable pulses during switching create destructive crowbar contention ($V_{DD}$ shorted to $\text{GND}$), leading modern on-chip RTL designs to favor hazard-free multiplexer trees over internal tri-state buses.

## 3. Logarithmic Barrel Shifters and Fan-Out Loading

Arithmetic logic units require shifting or rotating an $N$-bit word by an arbitrary shift amount $S \in [0, N-1]$ in a single combinational cycle. A ripple shifter cascades $N-1$ shift-by-1 stages with $O(N)$ delay, whereas a **logarithmic barrel shifter** cascades $\log_2 N$ stages of $N$ parallel $2$-to-$1$ multiplexers controlled by bits $S_0, S_1, \dots, S_{\log_2 N - 1}$ shifting by $1, 2, 4, \dots, N/2$ positions respectively. Because every stage executes one $2$-to-$1$ mux delay regardless of shift amount, critical-path delay scales as $O(\log_2 N)$, though each select bit $S_j$ drives a high fan-out of $N$ muxes and requires buffered clock/control trees.

## 4. First-Principles Derivation

### A. Universal Shannon Cofactor Synthesis with $2^{n-1}:1$ Multiplexers

Consider any $n$-variable switching function $F(x_{n-1}, \dots, x_1, x_0)$. Partition the inputs into $n - 1$ select variables $\mathbf{s} = (x_{n-1}, \dots, x_1)$ and a single residual variable $x_0$. Applying Shannon's expansion recursively over the $n - 1$ select variables yields an orthogonal decomposition across all $2^{n-1}$ minterms $m_i(\mathbf{s})$:

$$F(x_{n-1}, \dots, x_1, x_0) = \sum_{i=0}^{2^{n-1}-1} m_i(\mathbf{s})\,F_i(x_0), \qquad F_i(x_0) \equiv F(\mathbf{b}_i, x_0).$$

Because $F_i(x_0)$ is a $1$-variable Boolean function of $x_0$, it can take only four possible values—namely the four $1$-variable switching functions:

$$F_i(x_0) \in \{0,\; 1,\; x_0,\; \overline{x_0}\},$$

corresponding to truth-table output pairs $(F(\mathbf{b}_i, 0),\, F(\mathbf{b}_i, 1)) = (0,0),\; (1,1),\; (0,1),\; (1,0)$ respectively. Comparing with the $2^{n-1}$-to-$1$ multiplexer equation $Y = \sum_{i=0}^{2^{n-1}-1} m_i(\mathbf{s})\,D_i$ proves that wiring $D_i = F_i(x_0)$ directly implements *every* $n$-variable Boolean function using exactly one $2^{n-1}:1$ multiplexer and at most one inverter for $\overline{x_0}$—cutting mux input width in half compared to a brute-force $2^n:1$ lookup mux. More generally, folding $r$ residual variables into small external logic blocks shrinks the multiplexer to $2^{n-r}:1$ while keeping total gate count governed by the number of distinct non-constant cofactors.

### B. Hierarchical $k$-Way Decoder-Tree and Mux-Tree Delay Scaling $O(\log_k N)$

Building a flat $n$-to-$N$ decoder ($N = 2^n$) directly with $N$ independent $n$-input AND gates requires series transistor stacks of height $n$ in static CMOS, whose Elmore delay degrades quadratically as $O(n^2) = O((\log_2 N)^2)$ while presenting massive fan-out $N/2$ on every address line. Instead, factor the $N$-output decoder (or equivalently an $N$-to-$1$ multiplexer) as a balanced $L$-level tree of radix-$k$ building blocks (each decoding $\log_2 k$ address bits into $k$ outputs with enable, where $k = 2^m$ and $N = k^L$):

$$L = \lceil \log_k N \rceil = \left\lceil \frac{\log_2 N}{\log_2 k} \right\rceil.$$

At tree depth $j \in \{0, 1, \dots, L - 1\}$ (with level $0$ at the root), exactly $k^j$ radix-$k$ sub-blocks operate in parallel. Summing the finite geometric series gives the exact total sub-block count $B(N, k)$ and critical-path propagation delay $t_{\text{tree}}(N, k)$:

$$B(N, k) = \sum_{j=0}^{L-1} k^j = \frac{k^L - 1}{k - 1} = \frac{N - 1}{k - 1}, \qquad t_{\text{tree}}(N, k) = t_{\text{buf}}(N) + L\,t_{\text{block}}(k) = O(\log_k N).$$

Check this closed form on standard examples: a $4$-to-$16$ decoder ($N = 16$) built from $2$-to-$4$ blocks ($k = 4$) requires $L = \log_4 16 = 2$ levels and $B(16, 4) = (16 - 1)/(4 - 1) = 5$ blocks; a $16$-to-$1$ mux built from $2$-to-$1$ muxes ($k = 2$) requires $L = 4$ levels and $B(16, 2) = 15$ muxes. Notice the exact hardware trade-off in $k$: larger $k$ shrinks level count $L = \log_k N$ yet grows internal block delay $t_{\text{block}}(k)$ and logical effort; minimizing $L \cdot t_{\text{block}}(k)$ typically peaks at $k = 4$ ($2$-to-$4$ pre-decoders or $4$-to-$1$ mux stages). For an $N$-bit barrel shifter, decomposing any shift $S = \sum_{j=0}^{\log_2 N - 1} S_j 2^j$ into binary powers requires exactly $\log_2 N$ stages of $N$ parallel $2:1$ muxes ($N \log_2 N$ muxes total) and delay $t_{\text{buf}} + (\log_2 N)\,t_{\text{mux2}} = O(\log_2 N)$.

### C. Tri-State Bus Contention Short-Circuit Power Derivation

Suppose two tri-state drivers share a single wire of a $W$-bit bus powered at $V_{DD}$. During bus ownership turnaround (Driver A releasing `EN_A` $1 \to 0$ while Driver B asserts `EN_B` $0 \to 1$), interconnect skew or asymmetric rising/falling enable delays frequently create an overlap interval $t_{\text{ov}} > 0$ where both drivers are active simultaneously while driving opposite logic states (Driver A pulling up through PMOS on-resistance $R_{p,\text{on}}$ while Driver B pulls down through NMOS on-resistance $R_{n,\text{on}}$). During this overlap window, a direct low-impedance DC crowbar path shorts $V_{DD}$ to ground:

$$I_{\text{cont}} = \frac{V_{DD}}{R_{p,\text{on}} + R_{n,\text{on}}}, \qquad P_{\text{peak,line}} = V_{DD}\,I_{\text{cont}} = \frac{V_{DD}^2}{R_{p,\text{on}} + R_{n,\text{on}}}.$$

Integrating instantaneous crowbar power over $t_{\text{ov}}$ yields the contention energy wasted per turnaround per conflicting wire, $E_{\text{cont,line}} = P_{\text{peak,line}}\,t_{\text{ov}}$. Across a $W$-bit bus experiencing worst-case opposing-polarity turnarounds at frequency $f_{\text{sw}}$, average contention power scales linearly with bus width, switching rate, and overlap skew:

$$P_{\text{cont}} = W\,f_{\text{sw}}\,\frac{V_{DD}^2}{R_{p,\text{on}} + R_{n,\text{on}}}\,t_{\text{ov}}.$$

Even a seemingly brief $0.60\text{ ns}$ overlap at $50\text{ MHz}$ on a $16$-bit $1.80\text{ V}$ bus with $R_{p,\text{on}} + R_{n,\text{on}} = 200\,\Omega$ burns $7.78\text{ mW}$ purely as heat while injecting $144\text{ mA}$ peak current spikes onto the power rails—explaining why synchronous on-chip fabrics replace internal tri-state buses with multiplexer trees (and why off-chip bidirectional buses insert explicit dead-turnaround clock cycles).

## 5. Quantitative Scaling & Regime Comparison

| Combinational Block ($N$-bit / $N$-way) | Critical-Path Depth | Gate / Mux Area Scaling | Select / Control Fan-Out | Contention / Glitch Risk | Typical Architecture Role |
| --- | --- | --- | --- | --- | --- |
| Flat $n$-to-$N$ binary decoder ($N=2^n$) | $1$ wide gate ($O(n^2)$ CMOS RC) | $N$ gates of fan-in $n$ | $N/2$ per address bit | Decode skew spikes on outputs | Small $n \le 3$ local control decode |
| Hierarchical $k$-way decoder tree | $O(\log_k N)$ levels | $(N-1)/(k-1)$ blocks | Bounded ($\le k$ per stage) | Reduced via balanced enable tree | SRAM row/column decoders, memory maps |
| $N$-to-$1$ balanced $2:1$ mux tree | $\log_2 N$ mux stages | $N - 1$ two-to-one muxes | $2^{L-1-j}$ at level $j$ | Zero DC crowbar contention | On-chip bus interconnect, ALU result select |
| Ripple shift-by-1 chain ($N$-bit) | $N - 1$ stages ($O(N)$) | $O(N)$ serial muxes | Low ($1$ per bit) | Low | Slow area-minimal serial shift |
| Logarithmic barrel shifter ($N$-bit) | $\log_2 N$ stages ($O(\log_2 N)$) | $N \log_2 N$ two-to-one muxes | $N$ loads per select bit $S_j$ | High broadcast capacitance on $S_j$ | Single-cycle CPU/DSP ALU shifter |
| Shared tri-state bus ($M$ drivers, $W$ bits) | $1$ driver + heavy bus RC | $M \cdot W$ tri-state buffers | $W$ per enable signal | Severe crowbar if $t_{\text{ov}} > 0$ | Off-chip I/O pads with turnaround cycles |

## 6. Worked Example: 4-to-1 Mux Function Synthesis and 32-Bit Barrel Shifter

Implement $F(A, B, C) = \sum m(1, 2, 5, 6, 7)$ using a $4$-to-$1$ multiplexer with select lines $(S_1, S_0) = (A, B)$ and residual variable $C$:
1. **Compute cofactors on $(A, B)$:**
   - $(A, B) = (0, 0)$ covers minterms $0$ ($0$) and $1$ ($1$): $D_0 = C$.
   - $(A, B) = (0, 1)$ covers minterms $2$ ($1$) and $3$ ($0$): $D_1 = \overline{C}$.
   - $(A, B) = (1, 0)$ covers minterms $4$ ($0$) and $5$ ($1$): $D_2 = C$.
   - $(A, B) = (1, 1)$ covers minterms $6$ ($1$) and $7$ ($1$): $D_3 = 1$.
   Thus wiring $(D_0, D_1, D_2, D_3) = (C, \overline{C}, C, 1)$ implements all five minterms in one $4$-to-$1$ mux plus one inverter.
2. **32-bit logarithmic barrel shifter:** Shifting a $32$-bit word requires $\log_2(32) = 5$ stages (shifts of $1, 2, 4, 8, 16$ bits) and $5 \times 32 = 160$ two-to-one multiplexers. If each $2$-to-$1$ mux has propagation delay $0.18\text{ ns}$ and select buffers add $0.25\text{ ns}$, worst-case combinational shift delay is $0.25 + 5(0.18) = 1.15\text{ ns}$.

## 7. Model Breakdown & Silicon/Board Confounders

1. **High Fan-Out Select-Line RC Loading in Barrel Shifters:** Pure stage-count delay formulas treat each $2:1$ mux stage delay as constant, yet in a $64$-bit barrel shifter each shift-control bit $S_j$ spans the entire datapath height across $64$ muxes plus long cross-bit diagonal metal wires (shifts of $16$ and $32$ bits), making routing wire RC comparable to active gate delay.
2. **Pass-Transistor / Transmission-Gate Chain Quadratic Delay:** Implementing a deep mux tree purely with unbuffered CMOS transmission gates cascades their on-resistances in series into an RC ladder whose Elmore delay grows quadratically as $O(L^2)$ rather than linearly $O(L)$, requiring restoring inverting buffers every $2\text{–}3$ pass stages.
3. **Floating Hi-Z Nodes Driving Static CMOS Receivers:** If all drivers on a tri-state bus disable simultaneously without a bus-keeper latch or pull-up/pull-down resistor, leakage drifts the undriven wire voltage into the forbidden band $[V_{IL}, V_{IH}]$ of downstream CMOS receivers, turning on both pull-up and pull-down transistors continuously and causing severe static crowbar current.
4. **Priority-Encoder Output Glitches During Simultaneous Request Transitions:** When a higher-priority request line deasserts while a lower-priority line remains active, internal ripple-priority chains produce momentary intermediate binary index codes on the encoder outputs that must be masked by synchronous registering before driving downstream address decoders.

Multiplexer and decoder delay sums assume uniform wire loads; physical layout routing of high fan-out select signals adds RC wire delay not captured by pure gate counts. Hardware bus transceiver standards (LVDS/PCIe), foundry PDK sign-off, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are excluded.
