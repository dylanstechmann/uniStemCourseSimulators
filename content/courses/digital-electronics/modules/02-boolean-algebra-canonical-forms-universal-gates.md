# Boolean Algebra, Canonical Forms, and Universal Gate Synthesis

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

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

## 4. Worked Example: Canonical Conversion, Consensus Reduction, and NAND Mapping

Analyze $F(A, B, C) = A B + \overline{A} C + B C$ with $A$ as most significant bit ($4A + 2B + C$):
1. **Algebraic reduction:** By the consensus theorem, $B C$ is redundant because whenever $B = C = 1$, either $A = 1$ ($AB=1$) or $A = 0$ ($\overline{A}C=1$). Thus $F_{\min} = A B + \overline{A} C$ (a 2-to-1 multiplexer with select $A$, reducing literal count from $6$ to $4$).
2. **Canonical minterms and maxterms:** Expanding $AB(C+\overline{C}) + \overline{A}(B+\overline{B})C$ activates rows $(A,B,C) \in \{(0,0,1), (0,1,1), (1,1,0), (1,1,1)\}$, so $F = \sum m(1, 3, 6, 7)$ and $F = \prod M(0, 2, 4, 5)$. Notice active minterms total $4$ out of $8$ rows.
3. **Two-level NAND–NAND implementation:** With available complemented input $\overline{A}$, implement $P_1 = \text{NAND}(A, B)$, $P_2 = \text{NAND}(\overline{A}, C)$, and $F = \text{NAND}(P_1, P_2) = \overline{\overline{AB}\cdot\overline{\overline{A}C}} = AB + \overline{A}C$, using exactly $3$ two-input NAND gates (or $4$ if an extra NAND inverter generates $\overline{A}$).

## 5. Model Assumptions and Scope Boundaries

Algebraic minimization targets static steady-state logic equivalence and ignores unequal path delays; as shown in Week 7, removing the consensus term $BC$ can introduce a static-1 hazard during $A$ transitions unless synchronized by a clock. All gate counts and logic functions here are synthetic pedagogical models.
