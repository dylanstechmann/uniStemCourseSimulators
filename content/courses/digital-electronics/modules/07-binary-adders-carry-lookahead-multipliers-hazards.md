# Binary Adders, Carry-Lookahead Speedup, Multipliers, and Combinational Hazards

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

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

## 4. Worked Example: 16-Bit RCA vs. Hierarchical CLA and Static-1 Glitch Elimination

Compare a synthetic $16$-bit ripple-carry adder against a two-level $4$-bit-block hierarchical CLA where $t_{\text{GP}} = 0.25\text{ ns}$, $t_{\text{carry,FA}} = 0.35\text{ ns}$, $t_{\text{sum,FA}} = 0.30\text{ ns}$, $4$-bit CLA block lookahead delay $t_{\text{CLA4}} = 0.45\text{ ns}$, and final sum XOR delay $t_{\text{XOR}} = 0.20\text{ ns}$:
1. **16-bit RCA critical path:** $t_{\text{RCA},16} = t_{\text{GP}} + 15\,t_{\text{carry,FA}} + t_{\text{sum,FA}}$ (or equivalently $15$ carry steps after bit $0$ generate plus final bit-$15$ sum) $= 0.25 + 15(0.35) + 0.30 = 5.80\text{ ns}$.
2. **16-bit hierarchical CLA critical path:** Bit $G_i, P_i$ ($0.25\text{ ns}$) $\to$ level-1 group $G^*, P^*$ ($0.45\text{ ns}$) $\to$ level-2 lookahead block carries $C_4, C_8, C_{12}$ ($0.45\text{ ns}$) $\to$ local block carries $C_{13..15}$ ($0.45\text{ ns}$) $\to$ final sum XOR ($0.20\text{ ns}$), totaling $0.25 + 3(0.45) + 0.20 = 1.80\text{ ns}$—a $3.22\times$ speedup.
3. **Hazard repair:** For $Y = A B + \overline{A} C$, holding $B = C = 1$ while $A$ transitions $1 \to 0$ with $t_{\text{NOT}} = 0.20\text{ ns}$ causes $AB$ to fall $0.20\text{ ns}$ before $\overline{A}C$ rises, producing a $0.20\text{ ns}$ low glitch. Adding the consensus term $+ B C$ bridges the adjacent $1$-cells on the K-map and keeps $Y = 1$ continuously.

## 5. Model Assumptions and Scope Boundaries

CLA delay models assume balanced fan-out buffers and neglect wire RC delay across wide 64-bit trees. Static hazard elimination protects against single-variable input transitions; simultaneous multi-input transitions can still glitch unless outputs are registered synchronously.
