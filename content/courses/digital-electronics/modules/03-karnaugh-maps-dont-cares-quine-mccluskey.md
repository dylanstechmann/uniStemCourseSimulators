# Karnaugh-Map Minimization, Don't-Care Conditions, and Prime Implicants

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Gray-Ordered Karnaugh Maps and Implicant Geometry

Karnaugh maps (K-maps) rearrange the $2^n$ truth-table cells into a two-dimensional grid whose row and column coordinates follow Gray code ($00, 01, 11, 10$), ensuring every geometrically adjacent pair—including wraparound edges and corners—differs in exactly one variable. Combining $2^k$ adjacent $1$-cells into a valid rectangular group eliminates $k$ variables via $X Y + X \overline{Y} = X$, yielding a product term (**implicant**) of $n - k$ literals.

Precision requires distinguishing three classes of implicants for an SOP cover:
- **Implicant:** Any product term whose $1$-set lies entirely inside the on-set $F_{\text{ON}}$ (plus optional don't-cares $F_{\text{DC}}$).
- **Prime implicant (PI):** An implicant that cannot be expanded into a larger valid power-of-two group without covering a $0$-cell (removing any literal would make it cover an off-set row).
- **Essential prime implicant (EPI):** A prime implicant that covers at least one on-set minterm ($F_{\text{ON}}$) covered by *no other* prime implicant.

Every minimal two-level SOP expression is a union of prime implicants, and every essential prime implicant *must* appear in every irredundant cover (provided no redundant subset is swapped). When all remaining on-set minterms after selecting EPIs are covered equally by two non-essential PIs (a cyclic core such as a checkerboard ring), multiple distinct minimal covers exist with identical literal count.

## 2. Incompletely Specified Functions and Don't-Care Exploitation

Physical digital interfaces frequently prohibit certain input combinations—for instance, $4$-bit BCD codes $1010_2$ through $1111_2$ never occur on valid decimal buses, or mutually exclusive handshake grants cannot assert simultaneously. Such unreachable or ignored input rows form the **don't-care set** $F_{\text{DC}}$, denoted $d(\dots)$. During K-map grouping:
1. A don't-care cell *may* be included inside a prime implicant group if doing so enlarges the group to a larger power of two and reduces literal count.
2. A don't-care cell need *not* be covered, and it never creates essentiality by itself (only $1$-cells in $F_{\text{ON}}$ trigger EPI selection).

Choosing whether to assign each $d$-cell as $1$ or $0$ in a specific hardware implementation fixes the physical circuit's behavior on invalid inputs, so unused-state safety audits must still confirm no lockup occurs if noise injects an illegal input pattern.

## 3. Quine-McCluskey Tabular Reduction and Dual POS Minimization

Beyond four variables, visual K-maps lose clarity, and the systematic **Quine-McCluskey** algorithm replaces geometry with exact tabular matching:
1. Partition all on-set and don't-care minterms by popcount (number of $1$s in binary).
2. Iteratively merge pairs in adjacent popcount buckets that differ in exactly one bit position (recording `-` at the eliminated bit) until no further merges succeed; unmarked terms are the complete set of prime implicants.
3. Build a prime-implicant chart whose columns are *only* the on-set minterms ($F_{\text{ON}}$, excluding $F_{\text{DC}}$), extract all essential PIs (columns with a single `X`), and apply Petrick's method or branch-and-bound on remaining cyclic columns.

To obtain a minimal **POS** expression instead of SOP, minimize the off-set $\overline{F} = \sum m(F_{\text{OFF}}) + \sum d(F_{\text{DC}})$ as a minimal SOP, then apply De Morgan's law to invert every product into a sum factor. Comparing minimal SOP literal cost against minimal POS literal cost frequently reveals substantial gate savings on functions with few $0$-rows.

## 4. First-Principles Derivation

### A. Gray-Code Hypercube Embedding and Hamming-Distance-1 K-Map Adjacency

The $2^n$ truth-table assignments form the vertices of the $n$-dimensional Boolean hypercube $Q_n = \{0, 1\}^n$, where an edge connects two minterms $u, v \in Q_n$ if and only if their Hamming distance satisfies $d_H(u, v) = 1$. A two-dimensional Karnaugh map embeds $Q_n$ onto a discrete torus $\mathbb{Z}_{2^r} \times \mathbb{Z}_{2^c}$ ($r + c = n$) by indexing rows and columns with binary-reflected Gray code $G(j) = j \oplus \lfloor j / 2 \rfloor$. To prove unit-distance adjacency for every consecutive step $j \to j + 1$, let $t \ge 0$ be the index of the lowest $0$-bit of $j$, so $j$ ends in $0\underbrace{1\dots 1}_{t}$ and $j + 1$ ends in $1\underbrace{0\dots 0}_{t}$. Their bitwise XOR is $j \oplus (j + 1) = \underbrace{1\dots 1}_{t+1} = 2^{t+1} - 1$. Applying the linear Gray operator over $\text{GF}(2)$ gives:

$$G(j) \oplus G(j + 1) = \bigl(j \oplus (j + 1)\bigr) \oplus \left(\left\lfloor \frac{j}{2} \right\rfloor \oplus \left\lfloor \frac{j + 1}{2} \right\rfloor\right) = (2^{t+1} - 1) \oplus (2^t - 1) = 2^t,$$

which has Hamming weight exactly $1$! Moreover, at the wraparound edge $j = 2^m - 1$ back to $0$, $G(2^m - 1) = 10\dots 0_2$ and $G(0) = 00\dots 0_2$, which also satisfy $d_H = 1$. Consequently, any valid toroidal rectangle of $2^a$ rows by $2^b$ columns aligns with an $(a + b)$-dimensional subcube of $Q_n$ whose $2^{a+b}$ vertices share $n - (a + b)$ fixed literals and sweep all $2^{a+b}$ assignments of the remaining $k = a + b$ variables. Applying the uniting identity $XY + X\overline{Y} = X$ recursively $k$ times collapses the $2^k$ minterms into a single implicant of exactly $n - k$ literals:

$$\sum_{\mathbf{z} \in \{0, 1\}^k} P_{\text{fixed}} \cdot m_{\mathbf{z}} = P_{\text{fixed}} \cdot \underbrace{\sum_{\mathbf{z} \in \{0, 1\}^k} m_{\mathbf{z}}}_{=\,1} = P_{\text{fixed}} \qquad (|P_{\text{fixed}}| = n - k\text{ literals}).$$

### B. Quine-McCluskey Tabular Consensus and Petrick's Covering Algebra

In Quine-McCluskey reduction, represent each $k$-cube by a ternary string $c \in \{0, 1, \text{-}\}^n$ with exactly $k$ dashes. Two $k$-cubes $c_1, c_2$ merge into a $(k+1)$-cube if and only if their dash masks match identically and their non-dash bits differ in exactly one coordinate $i$. Because flipping a single bit changes the binary popcount $w(c) = |\{j : c_j = 1\}|$ by exactly $\pm 1$, **every mergeable pair must lie in adjacent popcount buckets $w$ and $w + 1$**—eliminating unnecessary comparisons while guaranteeing completeness (no valid cube merge is ever missed). At termination, a cube $c$ stays unmarked if and only if no $(k+1)$-cube inside $F_{\text{ON}} \cup F_{\text{DC}}$ contains $c$, proving that the unmarked cubes form the *exact* set $\mathcal{P}$ of all prime implicants.

Next, form the prime-implicant covering matrix over $F_{\text{ON}} = \{m_1, \dots, m_M\}$ (excluding $F_{\text{DC}}$). Assign a Boolean selection variable $p_i \in \{0, 1\}$ to each prime implicant $P_i \in \mathcal{P}$ ($p_i = 1$ means $P_i$ is included in the cover). Requiring every on-set minterm $m_j$ to be covered by at least one selected PI defines **Petrick's covering function** in POS form:

$$P_{\text{cover}}(p_1, \dots, p_{|\mathcal{P}|}) = \prod_{m_j \in F_{\text{ON}}} \left(\sum_{P_i \ni m_j} p_i\right) = 1.$$

Any column with a single variable $(p_i)$ forces $p_i = 1$ (an essential prime implicant), simplifying $P_{\text{cover}}$ by deleting all columns already covered by $P_i$. Expanding the remaining cyclic-core factors into SOP form using distributivity, idempotence ($p_i p_i = p_i$), and absorption ($p_i + p_i p_k = p_i$) enumerates every irredundant minimal cover. Selecting the product term $p_{i_1} \cdots p_{i_r}$ that minimizes total literal cost $\sum_{s=1}^r |P_{i_s}|$ (with term count $r$ as secondary tie-breaker) yields a provably global two-level minimum. For example, an $8$-minterm cyclic ring in $Q_4$ where every minterm belongs to exactly two $3$-literal PIs ($P_1, \dots, P_8$, zero EPIs) gives $P_{\text{cover}} = (p_1+p_8)(p_1+p_2)\cdots(p_7+p_8)$, whose minimal SOP terms are $p_1 p_3 p_5 p_7 + p_2 p_4 p_6 p_8$—two symmetric optimal covers of $4$ terms and $12$ literals each.

### C. Don't-Care Literal Reduction Bounds and Asymptotic Prime-Implicant Scaling

Suppose an on-set implicant initially covers $2^k$ cells ($n - k$ literals). Expanding it to a larger subcube of size $2^{k + \Delta k}$ requires recruiting at least $2^{k + \Delta k} - 2^k = 2^k(2^{\Delta k} - 1)$ additional cells from $(F_{\text{ON}} \cup F_{\text{DC}})$. If only $D = |F_{\text{DC}}|$ don't-care cells are available alongside an isolated $2^k$-cell on-set block, the maximum literal reduction $\Delta k$ from don't-care expansion is strictly bounded by:

$$2^k\,(2^{\Delta k} - 1) \le D \implies \Delta k \le \left\lfloor \log_2\!\left(1 + \frac{D}{2^k}\right) \right\rfloor.$$

In the worst case as variable count $n$ grows, how many prime implicants can an $n$-variable function possess? Consider symmetric slice functions activating middle layers of $Q_n$ (popcount $w \in \{\lfloor n/3 \rfloor, \dots, \lfloor 2n/3 \rfloor\}$). Counting subcubes of dimension $k \approx n/3$ gives the classic Chandra–Markowsky lower/upper scaling for maximum prime-implicant count:

$$|\mathcal{P}|_{\max}(n) = \Theta\!\left(\frac{3^n}{\sqrt{n}}\right)\text{ (exact upper bound } O\!\left(\frac{3^n}{\sqrt{n}}\right),\;\text{lower bound } \Omega\!\left(\frac{3^n}{n}\right)\text{)}.$$

Because the ternary cube space itself has size $3^n$, exact Quine-McCluskey plus Petrick covering explodes super-exponentially in memory and runtime beyond $n \approx 10\text{–}12$, explaining why production EDA synthesizers switch to iterative heuristic cover refinement (Espresso) or multi-level And-Inverter Graph (AIG) factoring.

## 5. Quantitative Scaling & Regime Comparison

| Minimization Method | Practical Variable Range | Optimality Guarantee | Complexity / Scaling | Cyclic-Core Handling | Primary Engineering Use |
| --- | --- | --- | --- | --- | --- |
| Visual Gray K-map | $n \le 4$ (max $5\text{–}6$ stacked) | Exact (by visual inspection) | $2^n$ grid cells | Visual tie-breaking across rings | Hand verification, small decoders, FSM next-state logic |
| Quine-McCluskey + Petrick | $n \le 10\text{–}12$ | Provably exact two-level minimum | Up to $\sim 3^n / \sqrt{n}$ PIs; NP-hard set cover | Exact POS-to-SOP expansion | Small exact PLAs, benchmark reference minimization |
| Dual Off-Set POS Reduction | $n \le 10$ (via K-map or QM) | Exact two-level POS minimum | Identical to SOP on $\overline{F}$ | Identical on $F_{\text{OFF}}$ chart | Functions with $|F_{\text{OFF}}| \ll |F_{\text{ON}}|$ (few $0$-rows) |
| Espresso Two-Level Heuristic | $n \approx 12\text{–}64$ | Near-optimal (typically within $1\text{–}3\%$) | Polynomial per `EXPAND`/`IRREDUNDANT`/`REDUCE` pass | Greedy heuristic + last-gasp perturbation | Programmable logic arrays (PLAs) and medium control tables |
| Multi-Level Factored / AIG | $n > 100$ (RTL blocks) | Heuristic area-delay Pareto trade-off | Near-linear in gate graph size | Not restricted to 2-level covers | Standard-cell ASIC and FPGA LUT synthesis |

## 6. Worked Example: 4-Variable K-Map with Don't-Cares

Minimize $F(A, B, C, D) = \sum m(1, 3, 5, 7, 12, 13) + d(9, 11, 15)$:
1. **Identify prime implicants:** Grouping $\{m_1, m_3, m_5, m_7\}$ with don't-cares $\{d_9, d_{11}, d_{15}\}$ plus $m_{13}$ forms an $8$-cell group across $A \in \{0,1\}, B \in \{0,1\}, C \in \{0,1\}$ where $D = 1$ everywhere. Every odd index in $\{1, 3, 5, 7, 9, 11, 13, 15\}$ has $D = 1$ and none belongs to $F_{\text{OFF}}$, so the single-literal prime implicant $P_1 = D$ covers $\{m_1, m_3, m_5, m_7, m_{13}\}$.
2. **Remaining on-set minterm:** Only $m_{12}$ ($1100_2$) remains uncovered. Its adjacent cells are $m_{13}$ ($1101_2$), $m_{14}$ ($0$), $m_8$ ($0$), and $m_4$ ($0$). Merging $\{m_{12}, m_{13}\}$ forms $P_2 = A B \overline{C}$ ($3$ literals).
3. **Essentiality and minimal SOP:** $m_1$ is covered only by $P_1 = D$, and $m_{12}$ is covered only by $P_2 = A B \overline{C}$, so both PIs are essential:
   $$F_{\min} = D + A B \overline{C} \quad (4\text{ literals}).$$
   Without using don't-cares $\{9, 11, 15\}$, covering $\{1, 3, 5, 7\}$ would give $\overline{A}D$ and $\{5, 7, 13\}$ or $\{12, 13\}$ would require $A B \overline{C} + B D$ ($7$ literals), demonstrating how don't-care expansion cuts hardware cost nearly in half.

## 7. Model Breakdown & Silicon/Board Confounders

1. **Don't-Care Pinning and Illegal-Input Lockup:** Although a don't-care cell is mathematically unconstrained during K-map minimization, the synthesized gate network still produces a definite `0` or `1` if power-on noise or a single-event upset injects that unreachable vector. If `1010_2` on a BCD bus accidentally asserts an actuator enable because $d_{10}$ was absorbed into an on-set cube, the board faults unless explicit input sanitization guards the boundary.
2. **Don't-Care Essentiality Fallacy:** Including $F_{\text{DC}}$ columns in a Quine-McCluskey prime-implicant chart falsely elevates non-essential cubes into "essential" terms, forcing redundant gates into the circuit solely to cover input rows that never occur.
3. **Multi-Output Sharing Suboptimality:** Minimizing each output $F_1, F_2, \dots, F_m$ independently via single-output K-maps often misses shared non-prime implicants that serve multiple outputs simultaneously (e.g., an $n$-to-$2^n$ shared decoder or PLA product-term bank), inflating total transistor area.
4. **Minimal Two-Level Covers Stripping Hazard Bridges:** Strict minimal SOP/POS selection discards overlapping consensus terms whenever they add literals, leaving adjacent K-map $1$-groups unbridged and susceptible to combinational static-1 glitches during input switching.

Quine-McCluskey finds exact two-level SOP/POS minima whose exponential worst-case growth ($3^n / \sqrt{n}$ prime implicants) makes heuristic tools necessary for wide datapaths ($n > 6$). Multi-level factored forms can achieve far lower transistor counts than any two-level form. All logic tables and synthesis examples are synthetic instructional models with no silicon sign-off, certification, or clinical claims.
