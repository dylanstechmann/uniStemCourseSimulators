# Binary Adders, Carry-Lookahead Speedup, Multipliers, and Combinational Hazards

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Ripple-Carry Adders and Subtractor Flag Generation

A $1$-bit **full adder (FA)** sums inputs $A_i$, $B_i$, and incoming carry $C_i$ to form sum $S_i = A_i \oplus B_i \oplus C_i$ and carry-out $C_{i+1} = A_i B_i + C_i(A_i \oplus B_i)$. Chaining $N$ full adders yields an $N$-bit **ripple-carry adder (RCA)** whose worst-case delay scales linearly with bit width:

$$t_{\text{RCA}}(N) = t_{\text{setup,GP}} + (N - 1)\,t_{\text{carry}} + t_{\text{sum}} = O(N).$$

Subtracting $A - B$ reuses the exact same adder via two's-complement negation $A + \overline{B} + 1$ by XORing $B_i$ with control bit $\text{SUB}$ and feeding $C_0 = \text{SUB}$. Four standard ALU status flags follow combinatorially: Zero $Z = \overline{\bigvee_{i=0}^{N-1} S_i}$, Negative $N_{\text{flag}} = S_{N-1}$, Carry $C_{\text{flag}} = C_N$, and Signed Overflow $V = C_N \oplus C_{N-1}$.

## 2. Carry-Lookahead Adders (CLA) and Logarithmic Carry Trees

To break the linear $O(N)$ carry bottleneck, **carry-lookahead** logic decouples carry generation from carry propagation at every bit $i$:

$$G_i = A_i B_i \quad (\text{generate}), \qquad P_i = A_i \oplus B_i \quad (\text{propagate}), \qquad C_{i+1} = G_i + P_i C_i.$$

Expanding the recurrence unrolls every carry directly in two logic levels from $(G, P, C_0)$:
$$\begin{aligned}
C_1 &= G_0 + P_0 C_0, \\
C_2 &= G_1 + P_1 G_0 + P_1 P_0 C_0, \\
C_3 &= G_2 + P_2 G_1 + P_2 P_1 G_0 + P_2 P_1 P_0 C_0, \\
C_4 &= G_3 + P_3 G_2 + P_3 P_2 G_1 + P_3 P_2 P_1 G_0 + P_3 P_2 P_1 P_0 C_0.
\end{aligned}$$

Because fan-in limits restrict direct expansion beyond $4$ bits, hierarchical CLA groups $4$-bit blocks using group generate $G_{3:0}^* = G_3 + P_3 G_2 + P_3 P_2 G_1 + P_3 P_2 P_1 G_0$ and group propagate $P_{3:0}^* = P_3 P_2 P_1 P_0$. A $16$-bit or $64$-bit hierarchical CLA achieves $O(\log_4 N)$ delay, trading extra gate area for dramatic frequency speedup.

## 3. Array Multipliers and Combinational Hazards (Glitches)

An $N \times M$ unsigned array multiplier computes $N \cdot M$ partial-product bits $A_i B_j$ with AND gates and reduces them across $M - 1$ rows of adders into an $(N + M)$-bit product, having worst-case carry-save + final-adder delay $O(N + M)$. Signed two's-complement multiplication requires sign-extending partial products (Baugh-Wooley) or Booth recoding rather than raw unsigned AND rows.

Even when Boolean algebra guarantees a steady-state output remains constant during a single-input transition, unequal path delays can produce momentary spurious pulses called **hazards**:
- **Static-1 hazard:** Output should stay $1$ across $X: 0 \to 1$ (or $1 \to 0$) between two adjacent minterms covered by *separate* prime implicants (e.g., $AB + \overline{A}C$ when $B = C = 1$). Because the inverter on $\overline{A}$ delays the rising term or falling term, both product terms briefly drop to $0$, creating a $1 \to 0 \to 1$ glitch. Adding the redundant **consensus prime implicant** ($BC$) holds the output at $1$ across the transition and eliminates all single-variable static-1 hazards in two-level SOP circuits.
- **Static-0 hazard:** Symmetric dual in POS circuits when adjacent maxterms are not bridged by a consensus sum term.
- **Dynamic hazard:** Multiple $0 \to 1 \to 0 \to 1$ transitions caused by three or more reconvergent paths of unequal delay in multi-level circuits.

## 4. First-Principles Derivation

### A. Associative Prefix-Carry Operator and $O(\log N)$ CLA Delay Proof

Define the block generate–propagate pair $(G_{i:j}, P_{i:j})$ for contiguous bit slice $[i, j]$ ($i \ge j$), where $G_{i:j} = 1$ if the slice generates a carry out of bit $i$ regardless of $C_j$, and $P_{i:j} = 1$ if an incoming carry $C_j$ propagates across the entire slice to bit $i+1$: $C_{i+1} = G_{i:j} + P_{i:j} C_j$. Combining an upper contiguous slice $[i, k]$ with a lower slice $[k-1, j]$ defines the binary **prefix-carry operator** $\circ$:

$$(G_{i:k}, P_{i:k}) \circ (G_{k-1:j}, P_{k-1:j}) = \bigl(G_{i:k} + P_{i:k} G_{k-1:j},\; P_{i:k} P_{k-1:j}\bigr).$$

To prove **associativity** of $\circ$—which unlocks arbitrary parallel tree groupings—evaluate $((G_3, P_3) \circ (G_2, P_2)) \circ (G_1, P_1)$ versus $(G_3, P_3) \circ ((G_2, P_2) \circ (G_1, P_1))$:

$$\begin{aligned}
\bigl((G_3, P_3) \circ (G_2, P_2)\bigr) \circ (G_1, P_1) &= \bigl(G_3 + P_3 G_2,\; P_3 P_2\bigr) \circ (G_1, P_1) \\
&= \bigl(G_3 + P_3 G_2 + P_3 P_2 G_1,\; P_3 P_2 P_1\bigr), \\
(G_3, P_3) \circ \bigl((G_2, P_2) \circ (G_1, P_1)\bigr) &= (G_3, P_3) \circ \bigl(G_2 + P_2 G_1,\; P_2 P_1\bigr) \\
&= \bigl(G_3 + P_3(G_2 + P_2 G_1),\; P_3(P_2 P_1)\bigr) \\
&= \bigl(G_3 + P_3 G_2 + P_3 P_2 G_1,\; P_3 P_2 P_1\bigr).
\end{aligned}$$

Because $\circ$ is strictly associative, computing all carries $C_{i+1} = G_{i:0} + P_{i:0} C_0$ for $N$ bits no longer requires a serial chain of $N - 1$ steps! In a **radix-$r$ hierarchical CLA** ($N = r^L$, e.g., $r = 4$ for $4$-bit lookahead blocks), group $(G^*, P^*)$ signals propagate upward through $L - 1$ levels to the root lookahead block ($1$ level), and block carries fan back down through $L - 1$ levels to individual bit positions—totaling $2L - 1 = 2\log_r N - 1$ lookahead block delays on the critical path:

$$t_{\text{CLA}}(N) = t_{\text{GP}} + (2\log_r N - 1)\,t_{\text{CLAr}} + t_{\text{XOR}} = O(\log_r N).$$

By contrast, an $N$-bit RCA scales as $t_{\text{RCA}}(N) = t_{\text{GP}} + (N - 1)\,t_{\text{carry}} + t_{\text{sum}} = O(N)$, so speedup grows rapidly with word width: $t_{\text{RCA}}/t_{\text{CLA}} = O(N / \log N)$. In parallel-prefix adders (such as **Kogge–Stone**), eliminating the downward pass by replicating prefix nodes across all $N$ columns reduces carry depth further to $\lceil \log_2 N \rceil$ prefix levels at the cost of $O(N \log_2 N)$ prefix cells and wiring tracks.

### B. Array vs. Wallace/Dadda Tree Partial-Product Reduction Depth

Multiplying two $N$-bit unsigned integers forms an $N \times N$ bit matrix of $N^2$ partial products $p_{i,j} = A_i B_j$ of weight $2^{i+j}$. An **array multiplier** folds one row per level using carry-save adders (CSAs), reducing matrix height linearly as $h_{k+1} = h_k - 1$: reducing $N$ rows down to $2$ rows (sum and carry vectors) requires $N - 2$ CSA stages plus an $N$-bit final carry-propagate adder (CPA), yielding linear delay $O(N)$.

A **Wallace tree** (and its minimal-gate variant, the **Dadda tree**) groups rows into parallel triples of height $3$ and applies $3:2$ full-adder compressors in every column simultaneously. Each level transforms $3$ rows into $2$ rows (leaving $h_k \bmod 3$ untouched rows), governed by the recurrence:

$$h_{k+1} = 2\left\lfloor \frac{h_k}{3} \right\rfloor + (h_k \bmod 3) \approx \frac{2}{3}\,h_k.$$

Iterating until $h_L = 2$ (two final rows ready for a logarithmic CLA/prefix CPA) satisfies $N \cdot (2/3)^L \approx 2$, solving to logarithmic reduction depth:

$$L_{\text{Wallace}}(N) \approx \left\lceil \log_{3/2}\!\left(\frac{N}{2}\right) \right\rceil = \left\lceil \frac{\ln(N/2)}{\ln(1.5)} \right\rceil \approx 1.71\,\ln\!\left(\frac{N}{2}\right).$$

For a $64 \times 64$ multiplier, Wallace compression collapses $64$ partial-product rows to $2$ in just $L = 10$ CSA levels instead of $62$ array rows (and pairing with radix-$4$ Booth recoding halves initial height from $64$ to $32$, shrinking compression further to $8$ levels).

### C. Static-1 / Static-0 Glitch Condition and Consensus Elimination Proof

Let $F(\mathbf{x})$ be realized as a two-level SOP $F = \sum_{r=1}^m P_r$. Consider a single-variable transition $x_j: 1 \to 0$ at $t = 0$ with all other inputs held fixed at $\mathbf{x}_{-j}$ such that both adjacent minterms $(1, \mathbf{x}_{-j})$ and $(0, \mathbf{x}_{-j})$ lie in $F_{\text{ON}}$ (so steady-state $F$ must remain $1$). Suppose no single implicant $P_r$ covers *both* minterms; then at least one product term $P_1 = x_j A$ deasserts after delay $t_1$ ($P_1(t) = 1 - u(t - t_1)$) while another term $P_2 = \overline{x_j} B$ asserts after delay $t_2$ ($P_2(t) = u(t - t_2)$, where typically $t_2 > t_1$ due to the input inverter generating $\overline{x_j}$), and all other terms remain $0$:

$$F_{\text{SOP}}(t) = P_1(t) + P_2(t) = \bigl(1 - u(t - t_1)\bigr) + u(t - t_2) = \begin{cases} 1, & t < t_1 \text{ or } t \ge t_2, \\ 0, & t_1 \le t < t_2. \end{cases}$$

Whenever $t_2 > t_1$, a **static-1 glitch** of pulse width $\Delta t_{\text{glitch}} = t_2 - t_1$ occurs! Now add the **consensus implicant** $P_{\text{cons}} = A B$ (which algebraically satisfies $x_j A + \overline{x_j} B + AB = x_j A + \overline{x_j} B$). Because $A(\mathbf{x}_{-j}) = 1$ and $B(\mathbf{x}_{-j}) = 1$ are completely independent of the switching variable $x_j$, $P_{\text{cons}}(t) \equiv 1$ across all $t \in (-\infty, +\infty)$, guaranteeing:

$$F_{\text{hazard-free}}(t) = P_1(t) + P_2(t) + P_{\text{cons}}(t) = P_1(t) + P_2(t) + 1 \equiv 1 \qquad \forall\, t_1, t_2 > 0.$$

By Boolean duality, a two-level POS network is free of all single-variable **static-0 hazards** if and only if every pair of adjacent $0$-cells (maxterms) on the K-map is bridged by a common sum implicant (consensus maxterm bridge).

## 5. Quantitative Scaling & Regime Comparison

| Arithmetic / Hazard Architecture ($N$-bit) | Critical-Path Delay Scaling | Gate / Area Complexity | Wiring & Fan-Out Profile | Glitch / Power Impact | Best Design Regime |
| --- | --- | --- | --- | --- | --- |
| Ripple-Carry Adder (RCA) | $O(N)$ ($N-1$ carry stages) | $O(N)$ ($1$ FA/bit) | Local neighbor wires only | Linear carry-ripple glitches | Low-power narrow adders ($N \le 8$) or off-critical paths |
| Carry-Skip / Carry-Select | $O(\sqrt{N})$ (with optimal blocks) | $O(N)$ ($\approx 1.5\text{–}2\times$ RCA) | Moderate block-mux wiring | Medium | Mid-width balanced area-delay adders ($16\text{–}32$ bit) |
| Radix-4 Hierarchical CLA | $O(\log_4 N)$ ($2\log_4 N - 1$ levels) | $O(N)$ ($\approx 1.4\text{–}1.8\times$ RCA) | Bounded 4-input fan-in | Lower glitch depth than RCA | $16$- to $64$-bit general-purpose ALUs |
| Kogge–Stone Parallel Prefix | $\lceil \log_2 N \rceil$ prefix levels | $O(N \log_2 N)$ prefix cells | Heavy global wiring congestion | High dynamic capacitance | Ultra-high-frequency $64$-bit CPU integer pipelines |
| $N \times N$ Array Multiplier | $O(N)$ CSA + CPA | $O(N^2)$ regular grid | Highly regular systolic layout | Severe cascading glitch power | Low-speed compact hardware |
| Wallace / Dadda + CLA Multiplier | $O(\log_{3/2} N) + O(\log N)$ | $O(N^2)$ irregular tree | Complex cross-row routing | Moderate (fewer logic levels) | High-throughput DSP and FPU multipliers |

## 6. Worked Example: 16-Bit RCA vs. Hierarchical CLA and Static-1 Glitch Elimination

Compare a synthetic $16$-bit ripple-carry adder against a two-level $4$-bit-block hierarchical CLA where $t_{\text{GP}} = 0.25\text{ ns}$, $t_{\text{carry,FA}} = 0.35\text{ ns}$, $t_{\text{sum,FA}} = 0.30\text{ ns}$, $4$-bit CLA block lookahead delay $t_{\text{CLA4}} = 0.45\text{ ns}$, and final sum XOR delay $t_{\text{XOR}} = 0.20\text{ ns}$:
1. **16-bit RCA critical path:** $t_{\text{RCA},16} = t_{\text{GP}} + 15\,t_{\text{carry,FA}} + t_{\text{sum,FA}} = 0.25 + 15(0.35) + 0.30 = 5.80\text{ ns}$.
2. **16-bit hierarchical CLA critical path:** Bit $G_i, P_i$ ($0.25\text{ ns}$) $\to$ level-1 group $G^*, P^*$ ($0.45\text{ ns}$) $\to$ level-2 lookahead block carries $C_4, C_8, C_{12}$ ($0.45\text{ ns}$) $\to$ local block carries $C_{13..15}$ ($0.45\text{ ns}$) $\to$ final sum XOR ($0.20\text{ ns}$), totaling $0.25 + 3(0.45) + 0.20 = 1.80\text{ ns}$—a $3.22\times$ speedup.
3. **Hazard repair:** For $Y = A B + \overline{A} C$, holding $B = C = 1$ while $A$ transitions $1 \to 0$ with $t_{\text{NOT}} = 0.20\text{ ns}$ causes $AB$ to fall $0.20\text{ ns}$ before $\overline{A}C$ rises, producing a $0.20\text{ ns}$ low glitch. Adding the consensus term $+ B C$ bridges the adjacent $1$-cells on the K-map and keeps $Y = 1$ continuously.

## 7. Model Breakdown & Silicon/Board Confounders

1. **Wire Congestion and Buffer Penalty in Wide Parallel-Prefix Trees:** While Kogge–Stone minimizes logic stages to $\log_2 N$, its long lateral wires spanning $N/2$ bit pitches suffer severe metal RC delay in scaled CMOS, often allowing sparser Brent–Kung or Han–Carlson hybrid trees (with one extra logic level but half the wiring tracks) to beat Kogge–Stone in real post-layout timing and energy.
2. **Logic Synthesis Tools Stripping Redundant Consensus Terms:** Standard RTL synthesizers aggressively simplify $AB + \overline{A}C + BC \to AB + \overline{A}C$ during Boolean optimization. When an output feeds an asynchronous clock-enable, reset, or chip-select pin, designers must either register the output synchronously or apply explicit `DONT_TOUCH` / `KEEP` attributes to retain the consensus bridge.
3. **Function Hazards Under Simultaneous Multi-Input Switching:** Consensus terms eliminate *logic hazards* caused by single-variable changes, yet if two inputs change simultaneously across a diagonal path on the K-map passing through a $0$-cell (a *function hazard*), no purely combinational circuit can guarantee glitch freedom under arbitrary input skew.
4. **Glitch-Amplified Switching Power in Deep Arithmetic Cones:** In unpipelined array multipliers and ripple adders, unequal arrival times trigger repeated spurious $0 \to 1 \to 0$ toggles down the tree before bits settle—frequently accounting for $20\text{–}40\%$ of total dynamic power unless intermediate pipeline registers or path-delay balancing equalize arrival times.

CLA delay models assume balanced fan-out buffers and neglect wire RC delay across wide 64-bit trees. Static hazard elimination protects against single-variable input transitions; simultaneous multi-input transitions can still glitch unless outputs are registered synchronously. Foundry PDK sign-off, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are outside course scope.
