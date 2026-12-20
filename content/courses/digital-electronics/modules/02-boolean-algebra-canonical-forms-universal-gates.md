# Boolean Algebra, Canonical Forms, and Universal Gate Synthesis

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Boolean Axioms, Duality, and Algebraic Theorems

Switching algebra operates over the two-element set $\{0, 1\}$ with conjunction ($\cdot$, AND), disjunction ($+$, OR), and complementation ($\overline{X}$, NOT). Huntington's postulates establish commutativity, associativity, identity ($X + 0 = X$, $X \cdot 1 = X$), complement ($X + \overline{X} = 1$, $X \cdot \overline{X} = 0$), and mutual distributivity of both operators:

$$X \cdot (Y + Z) = X Y + X Z, \qquad X + (Y \cdot Z) = (X + Y)(X + Z).$$

Notice that OR distributes over AND in Boolean algebra, unlike ordinary real-number arithmetic. Every valid identity yields a dual identity by swapping $+ \leftrightarrow \cdot$ and $0 \leftrightarrow 1$. Three derived identities drive multi-level logic simplification:
- **Absorption:** $X + X Y = X$ and $X(X + Y) = X$.
- **Uniting / Adjacency:** $X Y + X \overline{Y} = X$.
- **Consensus theorem:** $X Y + \overline{X} Z + Y Z = X Y + \overline{X} Z$, because whenever $Y Z = 1$, either $X = 1$ (activating $X Y$) or $X = 0$ (activating $\overline{X} Z$).

De Morgan's laws invert nested expressions by complementing every literal and swapping AND/OR operators: $\overline{X + Y} = \overline{X}\cdot\overline{Y}$ and $\overline{X \cdot Y} = \overline{X} + \overline{Y}$.

## 2. Canonical Sum-of-Products and Product-of-Sums

Any $n$-variable Boolean function $F(X_{n-1}, \dots, X_0)$ has a unique canonical truth table of $2^n$ rows indexed $0$ through $2^n - 1$. A **minterm** $m_i$ is the unique product of all $n$ variables (complemented where the row bit is $0$, uncomplemented where it is $1$) that evaluates to $1$ solely on row $i$. Summing all active minterms yields the canonical **Sum-of-Products (SOP)** $\sum m(\dots)$. Conversely, a **maxterm** $M_i = \overline{m_i}$ is the sum of all $n$ variables that evaluates to $0$ solely on row $i$; multiplying all false maxterms yields the canonical **Product-of-Sums (POS)** $\prod M(\dots)$.

Because every row is either true or false, the complement $\overline{F}$ collects the remaining indices: if $F = \sum m(S)$, then $\overline{F} = \sum m(\{0,\dots,2^n-1\}\setminus S)$, and applying De Morgan's law converts $\overline{F}$ directly into $F = \prod M(\{0,\dots,2^n-1\}\setminus S)$. Shannon's expansion theorem generalizes row splitting around any variable $A$:

$$F(A, B, \dots) = A \cdot F(1, B, \dots) + \overline{A} \cdot F(0, B, \dots).$$

## 3. Universal Gates and Bubble-Pushing Synthesis

In static CMOS technology, inverting gates (NAND and NOR) require single-stage complementary networks, whereas non-inverting AND/OR gates require an extra inverter stage. Both two-input NAND and two-input NOR are functionally complete:
- **NAND completeness:** $\overline{X} = \text{NAND}(X, X)$, $\text{AND}(X, Y) = \overline{\text{NAND}(X, Y)}$, and $\text{OR}(X, Y) = \text{NAND}(\overline{X}, \overline{Y})$.
- **NOR completeness:** $\overline{X} = \text{NOR}(X, X)$, $\text{OR}(X, Y) = \overline{\text{NOR}(X, Y)}$, and $\text{AND}(X, Y) = \text{NOR}(\overline{X}, \overline{Y})$.

A two-level SOP expression $F = P_1 + P_2 + \dots + P_k$ maps directly to a two-level **NAND–NAND** network by inserting double-inversion bubbles between the first-level AND outputs and the second-level OR inputs: the AND gates become NANDs, and the bubbled-input OR gate is logically identical to a NAND gate by De Morgan's law. Symmetrically, a two-level POS expression maps directly to a two-level **NOR–NOR** network. Counting literal inputs plus gate count quantifies combinational area and fan-in cost prior to technology mapping.

## 4. First-Principles Derivation

### A. From Huntington Axioms to Absorption, Uniqueness of Complement, and De Morgan Duality

Every switching theorem follows strictly from Huntington's five postulates (closure, identity, commutativity, mutual distributivity, and complement) without appealing to truth tables. First prove **idempotence** ($X + X = X$) and **boundedness** ($X + 1 = 1$):

$$\begin{aligned}
X + X &= (X + X)\cdot 1 = (X + X)(X + \overline{X}) = X + X\overline{X} = X + 0 = X, \\
X + 1 &= (X + 1)\cdot 1 = (X + 1)(X + \overline{X}) = X + 1\cdot\overline{X} = X + \overline{X} = 1.
\end{aligned}$$

**Absorption** then follows in three steps: $X + XY = X\cdot 1 + XY = X(1 + Y) = X\cdot 1 = X$. Next prove **uniqueness of the complement**: if an element $Z$ satisfies both $A + Z = 1$ and $A \cdot Z = 0$, then

$$Z = Z\cdot 1 = Z(A + \overline{A}) = Z A + Z\overline{A} = 0 + Z\overline{A} = A\overline{A} + Z\overline{A} = (A + Z)\overline{A} = 1\cdot\overline{A} = \overline{A}.$$

This uniqueness lemma proves **De Morgan's law** $\overline{X + Y} = \overline{X}\cdot\overline{Y}$ directly by verifying that $Z = \overline{X}\cdot\overline{Y}$ satisfies both complement equations with $A = X + Y$:

$$\begin{aligned}
(X + Y) + \overline{X}\,\overline{Y} &= (X + Y + \overline{X})(X + Y + \overline{Y}) = (1 + Y)(X + 1) = 1\cdot 1 = 1, \\
(X + Y)\cdot(\overline{X}\,\overline{Y}) &= X\overline{X}\,\overline{Y} + Y\overline{X}\,\overline{Y} = 0 + 0 = 0.
\end{aligned}$$

Hence $Z = \overline{X}\,\overline{Y} = \overline{X + Y}$ uniquely, and invoking the **principle of duality** (swapping $+ \leftrightarrow \cdot$ and $0 \leftrightarrow 1$ across the symmetric Huntington axioms) yields $\overline{X\cdot Y} = \overline{X} + \overline{Y}$ immediately. The **consensus theorem** follows by expanding $YZ$ against $X + \overline{X} = 1$:

$$XY + \overline{X}Z + YZ = XY + \overline{X}Z + (X + \overline{X})YZ = XY(1 + Z) + \overline{X}Z(1 + Y) = XY + \overline{X}Z.$$

### B. Shannon Expansion Theorem and Canonical SOP/POS Uniqueness

For any $n$-variable switching function $f(x_1, x_2, \dots, x_n)$ over $\{0, 1\}^n$, define the positive and negative **cofactors** $f_{x_1 = 1} = f(1, x_2, \dots, x_n)$ and $f_{x_1 = 0} = f(0, x_2, \dots, x_n)$. **Shannon's expansion theorem** asserts both the SOP and dual POS decompositions:

$$f(x_1, \dots, x_n) = \overline{x_1}\,f_{x_1=0} + x_1\,f_{x_1=1} = (x_1 + f_{x_1=0})(\overline{x_1} + f_{x_1=1}).$$

*Proof:* Evaluate both cases of $x_1 \in \{0, 1\}$. When $x_1 = 0$, $\overline{x_1} = 1$, so the RHS reduces to $1\cdot f_{x_1=0} + 0\cdot f_{x_1=1} = f(0, x_2, \dots, x_n) = f$, and the dual RHS reduces to $(0 + f_{x_1=0})(1 + f_{x_1=1}) = f_{x_1=0}\cdot 1 = f$. When $x_1 = 1$, both sides reduce identically to $f_{x_1=1}$. Applying Shannon expansion inductively across all $n$ variables decomposes $f$ into a sum over all $2^n$ mutually orthogonal minterms $m_i$ (where $m_i \cdot m_j = 0$ for $i \ne j$ and $\sum_{i=0}^{2^n-1} m_i = 1$):

$$f(x_1, \dots, x_n) = \sum_{i=0}^{2^n - 1} f(\mathbf{b}_i)\,m_i(x_1, \dots, x_n) = \prod_{i=0}^{2^n - 1} \bigl(f(\mathbf{b}_i) + M_i(x_1, \dots, x_n)\bigr).$$

Evaluating this identity at any binary vector $\mathbf{b}_k$ collapses every $m_i$ with $i \ne k$ to $0$ and sets $m_k(\mathbf{b}_k) = 1$, proving that the coefficient vector $(f(\mathbf{b}_0), \dots, f(\mathbf{b}_{2^n-1})) \in \{0, 1\}^{2^n}$ is **unique**. Consequently, there exist exactly $2^{2^n}$ distinct $n$-variable Boolean functions (e.g., $2^{16} = 65{,}536$ functions of $4$ variables). A function is **self-dual** if $f(\overline{x}_1, \dots, \overline{x}_n) = \overline{f(x_1, \dots, x_n)}$, which pairs every minterm $m_i$ with its bitwise complement $m_{2^n - 1 - i}$; specifying the first $2^{n-1}$ truth-table rows uniquely fixes the remaining $2^{n-1}$ rows, yielding exactly $2^{2^{n-1}}$ distinct self-dual $n$-variable functions.

### C. Functional Completeness Proof for NAND/NOR vs. Incomplete Sets

A gate basis $\mathcal{B}$ is **functionally complete** if finite acyclic compositions from $\mathcal{B}$ realize all $2^{2^n}$ Boolean functions for every $n \ge 1$. Because Shannon's theorem proves every Boolean function is a finite composition of $\{\text{NOT}, \text{AND}, \text{OR}\}$, showing that $\mathcal{B}$ constructs those three primitives establishes completeness:
1. **$\{\text{NAND}\}$ completeness:** Define $x \uparrow y = \overline{xy}$. Then $\overline{x} = x \uparrow x$, $x \cdot y = (x \uparrow y) \uparrow (x \uparrow y)$, and $x + y = (x \uparrow x) \uparrow (y \uparrow y)$ by De Morgan's law. Therefore $\{\text{NAND}\}$ realizes every canonical SOP and every Boolean function.
2. **$\{\text{NOR}\}$ completeness:** By Huntington duality, $x \downarrow y = \overline{x + y}$ constructs $\overline{x} = x \downarrow x$, $x + y = (x \downarrow y) \downarrow (x \downarrow y)$, and $x \cdot y = (x \downarrow x) \downarrow (y \downarrow y)$, realizing every canonical POS.
3. **Why incomplete sets fail (Post's closure intuition):** By Post's Functional Completeness Theorem, a set fails completeness if all its gates stay trapped inside one of five closed clones—$T_0$ (preserves $0$), $T_1$ (preserves $1$), $M$ (monotone), $S$ (self-dual), or $L$ (affine/linear over $\text{GF}(2)$). Thus $\{\text{AND}, \text{OR}, 0, 1\}$ can never synthesize $\text{NOT}$ because every composition remains monotone ($x \le y \implies f(x) \le f(y)$), while $\{\text{XOR}, 1\}$ can never synthesize $\text{AND}$ because every composition remains affine ($c_0 \oplus \bigoplus_i c_i x_i$). By contrast, a single $2$-input $\text{NAND}$ breaks all five clones simultaneously: $0 \uparrow 0 = 1 \notin T_0$, $1 \uparrow 1 = 0 \notin T_1$, $0 \uparrow 1 = 1 > 0 = 1 \uparrow 1 \notin M$, $\overline{0 \uparrow 0} = 0 \ne 1 = 1 \uparrow 1 \notin S$, and $xy$ has degree $2 \notin L$.

## 5. Quantitative Scaling & Regime Comparison

| Synthesis Form / Gate Basis | Logic Depth (Levels) | Worst-Case Term / Gate Scaling ($n$ vars) | CMOS Transistor Structure | Parity / XOR Efficiency | Primary Hardware Limitation |
| --- | --- | --- | --- | --- | --- |
| Canonical SOP ($\sum m$) | $2$ (plus input inverters) | Up to $2^n$ minterms of $n$ literals | Unbalanced high-fan-in gates | Exponential ($2^{n-1}$ minterms) | Impractical fan-in beyond $n = 4$ |
| Canonical POS ($\prod M$) | $2$ (plus input inverters) | Up to $2^n$ maxterms of $n$ literals | Dual to SOP; compact when $|F_{\text{OFF}}| \ll |F_{\text{ON}}|$ | Exponential ($2^{n-1}$ maxterms) | Wide NOR stages suffer $k\beta$ PMOS slowdown |
| Two-level NAND–NAND | $2$ (inverting CMOS) | Same product count as minimized SOP | Single-stage inverting CMOS gates | Poor without factoring | Fan-in $> 4$ requires tree decomposition |
| Two-level NOR–NOR | $2$ (inverting CMOS) | Same sum count as minimized POS | Dual single-stage CMOS gates | Poor without factoring | Series PMOS stacks penalize rising delay |
| Multi-level factored logic | $O(\log n)$ to $O(n)$ | Polynomial for arithmetic/parity | Bounded fan-in ($2\text{–}4$ inputs/gate) | Linear $O(n)$ gates, $O(\log n)$ depth | Introduces reconvergent paths and dynamic hazards |
| Shannon MUX / BDD network | Up to $n$ (or $\log_2$ tree) | $O(2^n)$ worst-case; compact for symmetric functions | Transmission-gate or CMOS 2:1 muxes | Linear $O(n)$ muxes | Variable ordering strongly governs BDD size |

## 6. Worked Example: Canonical Conversion, Consensus Reduction, and NAND Mapping

Analyze $F(A, B, C) = A B + \overline{A} C + B C$ with $A$ as most significant bit ($4A + 2B + C$):
1. **Algebraic reduction:** By the consensus theorem, $B C$ is redundant because whenever $B = C = 1$, either $A = 1$ ($AB=1$) or $A = 0$ ($\overline{A}C=1$). Thus $F_{\min} = A B + \overline{A} C$ (a 2-to-1 multiplexer with select $A$, reducing literal count from $6$ to $4$).
2. **Canonical minterms and maxterms:** Expanding $AB(C+\overline{C}) + \overline{A}(B+\overline{B})C$ activates rows $(A,B,C) \in \{(0,0,1), (0,1,1), (1,1,0), (1,1,1)\}$, so $F = \sum m(1, 3, 6, 7)$ and $F = \prod M(0, 2, 4, 5)$. Notice active minterms total $4$ out of $8$ rows.
3. **Two-level NAND–NAND implementation:** With available complemented input $\overline{A}$, implement $P_1 = \text{NAND}(A, B)$, $P_2 = \text{NAND}(\overline{A}, C)$, and $F = \text{NAND}(P_1, P_2) = \overline{\overline{AB}\cdot\overline{\overline{A}C}} = AB + \overline{A}C$, using exactly $3$ two-input NAND gates (or $4$ if an extra NAND inverter generates $\overline{A}$).

## 7. Model Breakdown & Silicon/Board Confounders

1. **Fan-In Series-Stack Ceiling in Static CMOS:** Two-level canonical SOP or NAND–NAND forms treat a $16$-input NAND as a single gate, yet stacking $16$ series NMOS transistors multiplies Elmore resistance roughly quadratically ($O(k^2)$), forcing physical synthesis tools to factor wide gates into multi-level trees of $2$- to $4$-input cells.
2. **Parity and Adder Exponential Explosion in Two-Level Logic:** An $n$-bit parity function $x_1 \oplus x_2 \oplus \dots \oplus x_n$ has $2^{n-1}$ isolated minterms with zero adjacent merges—requiring exponential two-level SOP area—whereas a multi-level tree of $n - 1$ two-input XOR gates requires linear area and $\lceil \log_2 n \rceil$ depth.
3. **Static Equivalence vs. Dynamic Glitch Creation:** Dropping the consensus term $BC$ from $AB + \overline{A}C + BC$ is an exact Boolean identity in steady state, yet creates a momentary $1 \to 0 \to 1$ static-1 glitch when $B = C = 1$ and $A$ falls faster than $\overline{A}$ rises (analyzed quantitatively in Week 7).
4. **Dual-Rail Inversion Accounting and Buffering Skew:** Assuming complemented literals ($\overline{A}, \overline{B}$) arrive simultaneously with true literals hides inverter propagation delay and capacitance loading; in synchronous datapaths, imbalanced true/complement skew creates spurious switching power on downstream cones.

Algebraic minimization targets static steady-state logic equivalence and ignores unequal path delays. All gate counts, switching identities, and logic functions here are synthetic pedagogical models; foundry PDK technology mapping, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are outside course scope.
