# Digital abstraction, Boolean algebra and combinational gate routes

An instrument front end eventually reduces its evidence to symbols: a converter code, a comparator decision, a threshold flag. This original reading adds the declared digital abstraction, Boolean algebra and two-level combinational routes to the existing sampling, sensor and amplifier material. All logic levels, gate delays and functions here are invented teaching parameters, not a component family, datasheet or hardware procedure.

## The abstraction is a declared map

The sampling lesson treats a converter code as one of $1024$ declared bins. The digital abstraction makes a coarser claim: a node carries one of two declared symbols, $0$ or $1$. Stipulate a nominal $0\text{--}5\,\mathrm{V}$ interface partitioned by four static voltage thresholds: a driver presenting $0$ must hold its output at or below $V_{OL} = 1.0\,\mathrm{V}$, a driver presenting $1$ must hold at least $V_{OH} = 4.0\,\mathrm{V}$, a receiver classifies anything at or below $V_{IL} = 2.0\,\mathrm{V}$ as $0$, and a receiver classifies anything at or above $V_{IH} = 3.0\,\mathrm{V}$ as $1$:

$$
\begin{aligned}
0\,\mathrm{V} &\le V_{OL} = 1.0\,\mathrm{V} < V_{IL} = 2.0\,\mathrm{V} < V_{IH} = 3.0\,\mathrm{V} < V_{OH} = 4.0\,\mathrm{V} \le 5.0\,\mathrm{V}, \\
\mathrm{NM}_L &= V_{IL} - V_{OL} = 2.0\,\mathrm{V} - 1.0\,\mathrm{V} = 1.0\,\mathrm{V}, \\
\mathrm{NM}_H &= V_{OH} - V_{IH} = 4.0\,\mathrm{V} - 3.0\,\mathrm{V} = 1.0\,\mathrm{V}.
\end{aligned}
$$

The open interval $(V_{IL}, V_{IH}) = (2.0\,\mathrm{V}, 3.0\,\mathrm{V})$ is a deliberately unhonored forbidden band: a compliant receiver need not interpret a node resting there, and a compliant driver must not leave it there in steady state. The differences $\mathrm{NM}_L$ and $\mathrm{NM}_H$ between the driver and receiver bounds are the static noise margins of this stipulated interface — here $1.0\,\mathrm{V}$ on each side — and they are bookkeeping for this exercise, not a measured family's guaranteed margins. The symbol a node "is" exists only relative to this declared convention, which is a specification choice and not a physical fact about the wire.

## Boolean algebra over the declared symbols

With two symbols $\{0, 1\}$, the elementary gates are fully described by small truth tables: $\mathrm{AND}$ ($A \cdot B$) outputs $1$ only when every input is $1$, $\mathrm{OR}$ ($A + B$) outputs $1$ when any input is $1$, and $\mathrm{NOT}$ ($\overline{A}$) complements its single input. The algebraic identities follow directly from exhaustive checking over $\{0, 1\}$: commutativity and associativity of $\mathrm{AND}$ and $\mathrm{OR}$, distributivity of $\mathrm{AND}$ over $\mathrm{OR}$, involution ($\overline{\overline{A}} = A$), and the complement laws $A \cdot \overline{A} = 0$ and $A + \overline{A} = 1$. Two identities deserve separate statement because they convert sums to products and products to sums:

$$
\overline{A + B} = \overline{A} \cdot \overline{B}, \qquad
\overline{A \cdot B} = \overline{A} + \overline{B}.
$$

These **De Morgan identities** state that complementing a sum yields a product of complements, and complementing a product yields a sum of complements. Because $\mathrm{NAND}(X, Y) = \overline{X \cdot Y}$ and $\mathrm{NOR}(X, Y) = \overline{X + Y}$ combine negation with a two-input connective, each gate alone is functionally complete:

$$
\begin{aligned}
\overline{X} &= \mathrm{NAND}(X, X), \\
\mathrm{AND}(X, Y) &= \mathrm{NAND}\bigl(\mathrm{NAND}(X, Y),\,\mathrm{NAND}(X, Y)\bigr), \\
\mathrm{OR}(X, Y) &= \overline{\overline{X} \cdot \overline{Y}} = \mathrm{NAND}(\overline{X}, \overline{Y}).
\end{aligned}
$$

A two-level sum-of-products (SOP) route is one $\mathrm{OR}$ of several $\mathrm{AND}$ terms, one minterm per activating input pattern.

## Worked truth table with declared indices

Audit the three-variable Boolean function $F(A, B, C) = A \cdot B + B \cdot \overline{C}$ under the declared binary row index $i = 4A + 2B + C \in \{0, 1, \dots, 7\}$, with $A$ the most significant bit. Factoring $F = B \cdot (A + \overline{C})$ shows that $B = 1$ is necessary and either $A = 1$ or $C = 0$ is sufficient, picking out exactly three canonical minterms:

$$
\begin{aligned}
F(A, B, C) &= A \cdot B + B \cdot \overline{C}
= \overline{A}B\overline{C} + AB\overline{C} + ABC = \sum m(2, 6, 7), \\
(A, B, C) &\in \bigl\{(0,1,0),\;(1,1,0),\;(1,1,1)\bigr\} \iff i \in \{2, 6, 7\}, \\
\text{Active count} &= 3, \qquad \sum_{i:\,F=1} i = 2 + 6 + 7 = 15, \\
F(1, 0, 1)\;\;(\text{index } i = 5) &= (1 \cdot 0) + (0 \cdot 0) = 0.
\end{aligned}
$$

Three of the eight rows are active, and the active indices sum to $2 + 6 + 7 = 15$. At index $5$, the row $(1, 0, 1)$, both product terms vanish, so $F = 0$. The index list is a labeling choice: reordering the variables relabels identical rows, so any index quotation must carry its bit-order convention explicitly.

## Worked De Morgan route with NAND gates only

Route $G(A, B, C) = \overline{A + B \cdot C}$ through two-input $\mathrm{NAND}$ gates only. Applying De Morgan's law to the outer sum and expressing the remaining $\mathrm{AND}$ through a doubled $\mathrm{NAND}$ yields a four-gate realization:

$$
\begin{aligned}
G &= \overline{A + B \cdot C} = \overline{A} \cdot \overline{B \cdot C} = \overline{A} \cdot \mathrm{NAND}(B, C), \\
\text{Gate 1:} &\qquad U_1 = \mathrm{NAND}(A, A) = \overline{A}, \\
\text{Gate 2:} &\qquad U_2 = \mathrm{NAND}(B, C) = \overline{B \cdot C}, \\
\text{Gate 3:} &\qquad X = \mathrm{NAND}(U_1, U_2) = \overline{\overline{A} \cdot \mathrm{NAND}(B, C)}, \\
\text{Gate 4:} &\qquad G = \mathrm{NAND}(X, X) = \overline{X} = \overline{A} \cdot \mathrm{NAND}(B, C).
\end{aligned}
$$

The stated construction uses four two-input $\mathrm{NAND}$ gates. Checking two rows directly against the original expression confirms equivalence:

$$
\begin{aligned}
(A, B, C) = (0, 1, 1): &\qquad A + B \cdot C = 0 + 1 = 1 \implies G = 0; \quad U_1 = 1,\; U_2 = 0,\; X = 1,\; G = 0, \\
(A, B, C) = (0, 0, 0): &\qquad A + B \cdot C = 0 + 0 = 0 \implies G = 1; \quad U_1 = 1,\; U_2 = 1,\; X = 0,\; G = 1.
\end{aligned}
$$

The route agrees on both rows (and across all eight combinations). Four is the gate count of this stated construction, not a proven minimum over all possible $\mathrm{NAND}$ networks.

## A propagation-delay ledger

Stipulate single-gate propagation delays: $t_{\mathrm{NOT}} = 1\,\mathrm{ns}$, $t_{\mathrm{AND}} = 2\,\mathrm{ns}$ (two-input), and $t_{\mathrm{OR}} = 3\,\mathrm{ns}$ (two-input). For the two-level combinational route $S = A \cdot B + \overline{A} \cdot C$, summing gate delays along each input-to-output path identifies the critical path and timing slack against a stipulated clock period $T = 10\,\mathrm{ns}$:

$$
\begin{aligned}
t_{\mathrm{direct}}\,(A, B \to \mathrm{AND} \to \mathrm{OR}) &= t_{\mathrm{AND}} + t_{\mathrm{OR}} = 2\,\mathrm{ns} + 3\,\mathrm{ns} = 5\,\mathrm{ns} \quad (2\text{ gates}), \\
t_{\mathrm{comp}}\,(A \to \mathrm{NOT} \to \mathrm{AND} \to \mathrm{OR}) &= t_{\mathrm{NOT}} + t_{\mathrm{AND}} + t_{\mathrm{OR}} = 1\,\mathrm{ns} + 2\,\mathrm{ns} + 3\,\mathrm{ns} = 6\,\mathrm{ns} \quad (3\text{ gates}), \\
t_{\mathrm{crit}} &= \max(5\,\mathrm{ns},\, 6\,\mathrm{ns}) = 6\,\mathrm{ns}, \qquad
\mathrm{slack} = T - t_{\mathrm{crit}} = 10\,\mathrm{ns} - 6\,\mathrm{ns} = 4\,\mathrm{ns}.
\end{aligned}
$$

The route's critical path is therefore $6\,\mathrm{ns}$ along three gates, leaving $4\,\mathrm{ns}$ of slack at a $10\,\mathrm{ns}$ clock period. Two cautions apply: unequal path lengths ($5\,\mathrm{ns}$ vs. $6\,\mathrm{ns}$) can produce transient output glitches that the static truth table hides, and these stipulated constants are teaching numbers rather than a standard-cell library — real delays vary with capacitive load, process and temperature.

## Instrument connection and boundaries

Comparator and converter flags from the earlier lessons are the stipulated digital inputs these combinational routes combine — for instance, translating a temperature flag $T$, lamp/interlock fault flag $L$, and manual override $M$ into a heater enable $E = T \cdot \overline{L} + M$:

$$
E(T, L, M) = T \cdot \overline{L} + M = \sum m(1, 3, 4, 5, 7) \qquad (5\text{ active rows out of } 8),
$$

with $E(1, 0, 1) = 1$ and $E(1, 1, 0) = 0$ under index $4T + 2L + M$. [MIT OCW 6.002 Circuits and Electronics, Spring 2007 calendar](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/calendar/) places the digital abstraction in lecture L4 with Boolean logic and combinational gates in recitations R4/R4a; it is a link-only scope comparator. All tables, routes and delays here are original and AI-assisted; no source table, figure, problem or dataset is imported. Gate-level CMOS construction, energy and power of logic, programmable implementation and laboratory validation remain outside this package, which stays partial, unreviewed and formative-only.

## Common mistakes

Do not read a logic level without its declared voltage map, quote minterm indices without their bit order, or call a four-gate route minimal without a stated exhaustive search. Do not treat stipulated delays as component datasheets, or infer glitch-free behavior from a functional truth table.

## Limits of this lesson

Every level, function and delay is synthetic. The noise-margin bookkeeping is arithmetic on stipulated bounds, not a measured interface characterization, and no hazard analysis beyond the qualitative caution is performed.
