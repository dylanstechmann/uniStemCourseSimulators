# Combinational Building Blocks: Multiplexers, Decoders, Encoders, and Shifters

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Multiplexers and Shannon-Decomposition Logic Synthesis

A $2^k$-to-$1$ multiplexer (mux) routes one of $2^k$ data inputs $D_0, \dots, D_{2^k-1}$ to a single output $Y$ selected by a $k$-bit address $S_{k-1..0}$:

$$Y = \sum_{i=0}^{2^k - 1} m_i(S)\,D_i.$$

Because this equation directly implements Shannon's expansion theorem, a $2^k$-to-$1$ mux can realize *any* Boolean function of $k$ variables using fixed constants $\{0, 1\}$ on its data inputs, or *any* Boolean function of $k + 1$ variables by connecting the $(k+1)$-th variable (say $X$), its complement $\overline{X}$, $0$, or $1$ to each data port $D_i$ (evaluating the cofactor $F|_{S=i}$). Large multiplexers scale cleanly as balanced binary trees of $2$-to-$1$ transmission-gate or CMOS-gate muxes, yielding logarithmic path depth $O(k) = O(\log_2 M)$ for $M = 2^k$ inputs.

## 2. Binary Decoders, Priority Encoders, and Tri-State vs. Mux Interconnect

An $n$-to-$2^n$ **binary decoder** with enable $E$ asserts exactly one output line $Y_i = E \cdot m_i(A_{n-1..0})$ (active-high) or $\overline{Y_i} = \overline{E \cdot m_i}$ (active-low). Because a decoder produces all $2^n$ minterms simultaneously, pairing an $n$-to-$2^n$ decoder with an external OR gate (or NAND gate for active-low outputs) realizes arbitrary $n$-variable multi-output Boolean functions cleanly without re-synthesizing separate product terms. Wide decoders factor hierarchically—for example, building a $4$-to-$16$ decoder from five $2$-to-$4$ decoders with enable inputs—keeping gate fan-in bounded.

An **encoder** performs the inverse compression ($2^n$ inputs to an $n$-bit index), but raw binary encoders fail if multiple inputs assert simultaneously. A **priority encoder** resolves contention deterministically by assigning strict precedence (typically highest index $D_{2^n-1}$ down to $D_0$) and outputting a separate `valid` flag $V = \bigvee_i D_i$ so an all-zero input vector is never confused with active index $0$. On shared internal buses, **tri-state buffers** permit multiple drivers to enter high-impedance (`Hi-Z`) states when disabled; however, overlapping enable pulses during switching create destructive crowbar contention ($V_{DD}$ shorted to $\text{GND}$), leading modern on-chip RTL designs to favor hazard-free multiplexer trees over internal tri-state buses.

## 3. Logarithmic Barrel Shifters and Fan-Out Loading

Arithmetic logic units require shifting or rotating an $N$-bit word by an arbitrary shift amount $S \in [0, N-1]$ in a single combinational cycle. A ripple shifter cascades $N-1$ shift-by-1 stages with $O(N)$ delay, whereas a **logarithmic barrel shifter** cascades $\log_2 N$ stages of $N$ parallel $2$-to-$1$ multiplexers controlled by bits $S_0, S_1, \dots, S_{\log_2 N - 1}$ shifting by $1, 2, 4, \dots, N/2$ positions respectively. Because every stage executes one $2$-to-$1$ mux delay regardless of shift amount, critical-path delay scales as $O(\log_2 N)$, though each select bit $S_j$ drives a high fan-out of $N$ muxes and requires buffered clock/control trees.

## 4. Worked Example: 4-to-1 Mux Function Synthesis and 32-Bit Barrel Shifter

Implement $F(A, B, C) = \sum m(1, 2, 5, 6, 7)$ using a $4$-to-$1$ multiplexer with select lines $(S_1, S_0) = (A, B)$ and residual variable $C$:
1. **Compute cofactors on $(A, B)$:**
   - $(A, B) = (0, 0)$ covers minterms $0$ ($0$) and $1$ ($1$): $D_0 = C$.
   - $(A, B) = (0, 1)$ covers minterms $2$ ($1$) and $3$ ($0$): $D_1 = \overline{C}$.
   - $(A, B) = (1, 0)$ covers minterms $4$ ($0$) and $5$ ($1$): $D_2 = C$.
   - $(A, B) = (1, 1)$ covers minterms $6$ ($1$) and $7$ ($1$): $D_3 = 1$.
   Thus wiring $(D_0, D_1, D_2, D_3) = (C, \overline{C}, C, 1)$ implements all five minterms in one $4$-to-$1$ mux plus one inverter.
2. **32-bit logarithmic barrel shifter:** Shifting a $32$-bit word requires $\log_2(32) = 5$ stages (shifts of $1, 2, 4, 8, 16$ bits) and $5 \times 32 = 160$ two-to-one multiplexers. If each $2$-to-$1$ mux has propagation delay $0.18\text{ ns}$ and select buffers add $0.25\text{ ns}$, worst-case combinational shift delay is $0.25 + 5(0.18) = 1.15\text{ ns}$.

## 5. Model Assumptions and Scope Boundaries

Multiplexer and decoder delay sums assume uniform wire loads; physical layout routing of high fan-out select signals ($N$-bit broadcast) adds RC wire delay not captured by pure gate counts. Hardware bus transceiver standards (LVDS/PCIe) are excluded.
