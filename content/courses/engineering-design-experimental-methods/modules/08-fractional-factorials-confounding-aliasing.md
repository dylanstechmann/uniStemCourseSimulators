# Fractional Factorial Designs (2^{k-p}): Defining Relations, Generators, Aliasing, and Resolution

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Screening Many Factors via Defining Relations and Generators

As the number of candidate factors $k$ grows (for example, $k = 5$ requires $32$ runs; $k = 7$ requires $128$ runs), full $2^k$ factorials quickly exceed prototype budgets. Under the **sparsity-of-effects principle**, engineering systems are typically dominated by main effects and low-order (two-factor) interactions, while three-factor and higher interactions are negligible. A $2^{k-p}$ **fractional factorial** selects an orthogonal $1/2^p$ fraction of the full hypercube by setting $p$ factors equal to high-order interaction columns of the remaining $k - p$ base factors.

For a $2^{4-1}$ half-fraction ($8$ runs for $4$ factors), assigning generator $D = ABC$ multiplies both sides by $D$ (using $D^2 = I$, the all-plus identity column) to yield the **defining relation**:

$$I = ABCD.$$

Every word in the defining contrast subgroup is obtained by multiplying generators modulo $X^2 = I$. Multiplying any effect $X$ by the defining relation reveals its **alias chain**—all effects whose contrast columns are mathematically indistinguishable in that fraction:
- $A \cdot I = A \cdot ABCD = BCD \implies [A] = A + BCD$.
- $AB \cdot I = AB \cdot ABCD = CD \implies [AB] = AB + CD$.

## 2. Design Resolution Classification (III, IV, and V)

**Design Resolution** equals the length of the shortest word in the defining relation (excluding $I$) and dictates which effects remain unconfounded:
- **Resolution III ($R = \text{III}$, e.g., $2^{3-1}$ with $I = ABC$, or $2^{7-4}$ Saturated):** Main effects are not confounded with other main effects, *but* main effects **are confounded with two-factor interactions** ($A = BC$). Safe only for initial screening when two-factor interactions are negligible.
- **Resolution IV ($R = \text{IV}$, e.g., $2^{4-1}$ with $I = ABCD$):** No main effect is aliased with any other main effect or any two-factor interaction ($A = BCD$), *but* two-factor interactions are **aliased with each other** ($AB = CD$).
- **Resolution V ($R = \text{V}$, e.g., $2^{5-1}$ with $I = ABCDE$):** No main effect or two-factor interaction is aliased with any other main effect or two-factor interaction ($AB = CDE$). All main effects and 2FIs are estimable assuming 3FIs+ vanish.

For a quarter-fraction $2^{k-2}$ defined by two independent generators $G_1, G_2$, the complete defining relation contains **four** words: $I = G_1 = G_2 = G_1 G_2$. Designers must always inspect the generalized interaction $G_1 G_2$ because two length-4 generators can accidentally produce a length-2 or length-3 word (e.g., $I = ABCD = ABEF \implies CDEF$ has length 4, whereas $I = ABC = BDE \implies ACDE$ preserves Resolution III; $I = ABCD = ABCE \implies DE$ collapses Resolution to II!).

## 3. De-Aliasing via Foldover and Confounded Blocking

If a Resolution III or IV fraction flags an ambiguous alias pair (such as $AB + CD$), running a **full foldover** reverses the signs of all factors ($x_i \to -x_i$), changing $I = +ABCD$ to $I = -ABCD$ (or reversing one factor $A \to -A$ to separate $A$ and its aliases). Combining the original and foldover blocks cancels odd-order words or breaks targeted 2FI chains without repeating the full $2^k$. Similarly, blocking a full $2^k$ design into $2^b$ blocks by confounding the highest-order interaction ($B_1 = ABCD$) protects every main effect and two-factor interaction from nuisance day-to-day drift.

## 4. Worked Example: Synthetic $2^{5-2}$ Quarter-Fraction Alias Audit

Consider an 8-run $2^{5-2}$ screening design over base factors $A, B, C$ with generators $D = AB$ and $E = AC$:

1. **Complete defining relation:** $I = ABD = ACE = (ABD)(ACE) = BCDE$.
2. **Design Resolution:** The shortest non-identity words ($ABD$ and $ACE$) have length $3$, so this is a **Resolution III** design.
3. **Alias chain for main effect $A$:** Multiplying $A$ by every word in $I = ABD = ACE = BCDE$ yields:
   $$[A] = A + BD + CE + ABCDE.$$
   Similarly, $[B] = B + AD + CDE + ABCE$, proving that a large observed contrast $[A]$ cannot distinguish true main effect $A$ from $BD$ or $CE$ without a foldover run.

## 5. Assumptions and Scope Boundaries

Fractional factorials rely strictly on effect sparsity and hierarchical ordering (higher-order interactions negligible). Ignoring a real two-factor interaction in a Resolution III design biases main-effect estimates silently. All scenarios here are synthetic engineering screening designs and exclude clinical protocol randomization or regulatory submissions.
