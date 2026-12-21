# Fractional Factorial Designs (2^{k-p}): Defining Relations, Generators, Aliasing, and Resolution

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Screening Many Factors via Defining Relations and Generators

As the number of candidate design factors $k$ grows (for example, $k = 5$ requires $32$ runs; $k = 7$ requires $128$ runs), full $2^k$ factorials quickly outstrip prototype hardware budgets. Under the **sparsity-of-effects principle** and **effect hierarchy**, engineering systems are usually governed by a few active main effects and low-order (two-factor) interactions, while three-factor and higher-order interactions are negligible. A **$2^{k-p}$ fractional factorial** executes an orthogonal $1/2^p$ fraction of the full hypercube ($N = 2^{k-p}$ runs) by equating $p$ added factors to high-order interaction columns of the remaining $k - p$ base factors.

For a $2^{4-1}$ half-fraction ($8$ runs for $4$ factors), setting generator $D = ABC$ and multiplying both sides by $D$ (using $D^2 = I$, the all-plus identity column) produces the **defining relation**:

$$I = ABCD.$$

Every word in the defining contrast subgroup is obtained by multiplying generators modulo $X^2 = I$. Multiplying any effect $X$ by every word in the defining relation reveals its complete **alias chain**—the set of effects whose coded columns are mathematically identical in that fraction:

- $A \cdot I = A \cdot ABCD = BCD \implies [A] = A + BCD$.
- $AB \cdot I = AB \cdot ABCD = CD \implies [AB] = AB + CD$.

## 2. Design Resolution Classification (III, IV, and V)

**Design Resolution** equals the length (number of letters) of the shortest non-identity word in the complete defining relation and determines which physical effects remain cleanly estimable:

- **Resolution III ($R = \text{III}$, e.g., $2^{3-1}$ with $I = ABC$, or saturated $2^{7-4}$):** Main effects are clear of other main effects, *but* main effects **are aliased with two-factor interactions** ($A = BC$). Safe only for initial screening when 2FIs are negligible or planned for immediate foldover.
- **Resolution IV ($R = \text{IV}$, e.g., $2^{4-1}$ with $I = ABCD$):** No main effect is aliased with any other main effect or any two-factor interaction ($A = BCD$), *but* two-factor interactions are **aliased with one another** ($AB = CD$).
- **Resolution V ($R = \text{V}$, e.g., $2^{5-1}$ with $I = ABCDE$):** No main effect or 2FI is aliased with any other main effect or 2FI ($AB = CDE$). All main effects and all 2FIs are uniquely estimable whenever 3FIs and higher vanish.

For a quarter-fraction $2^{k-2}$ specified by two independent generators $G_1$ and $G_2$, the complete defining relation contains **$2^2 = 4$** words ($2^2 - 1 = 3$ non-identity words): $I = G_1 = G_2 = G_1 G_2$. Always inspect the generalized interaction $G_1 G_2$, because poorly paired generators can silently collapse resolution: $I = ABCD = ABEF \implies CDEF$ preserves Resolution IV, whereas $I = ABCD = ABCE \implies DE$ collapses Resolution to II (aliasing main effect $D$ directly with main effect $E$!).

## 3. De-Aliasing via Foldover and Confounded Blocking

When a fractional screening design flags a large aliased contrast, running a second follow-up **foldover block** reverses the signs of a chosen subset of factors to flip the sign of targeted defining words without repeating the full $2^k$:

- **Full foldover ($x_i \to -x_i$ for ALL factors):** Flips every **odd-length** defining word (e.g., changing Resolution III $I = +ABC$ to $I = -ABC$), cleanly separating all main effects from two-factor interactions and elevating the combined design to Resolution IV. However, full foldover leaves **even-length** words unchanged because $(-1)^4 ABCD = +ABCD$!
- **Selective (single-factor) foldover (e.g., $D \to -D$ alone):** Flips every defining word containing an **odd** number of negated letters—changing Resolution IV $I = +ABCD$ to $I = -ABCD$ so the combined blocks separate $AB$ from $CD$ cleanly!

Similarly, partitioning a full $2^k$ or fractional design into $2^b$ blocks by assigning $b$ **block generators** to the highest-order interactions (such as $B_1 = ABCD$ in a $2^4$) protects every main effect and 2FI from day-to-day or lot-to-lot nuisance drift.

## 4. First-Principles Derivation: Subgroup Algebra, Alias Matrix, and Foldover Parity

### 4.1 Group Structure of the Defining Contrast Subgroup and Alias Bias Matrix

Under element-wise multiplication of $\{-1, +1\}$ column vectors, every letter satisfies $X^2 = I$ and $XY = YX$, making the set of all $2^k$ factorial effects an Abelian group isomorphic to $\mathbb{Z}_2^k$. Imposing $p$ independent defining generators $G_1 = I, \dots, G_p = I$ generates a **defining contrast subgroup** $\mathcal{G}$ containing exactly $2^p$ words (including $I$, hence $2^p - 1$ non-identity defining words).

Partitioning the full group of $2^k$ effects into cosets of $\mathcal{G}$ produces $2^{k-p}$ distinct alias chains (including $I$'s own chain), each containing exactly $2^p$ aliased effects. In regression form, suppose the analyst fits a reduced model $\mathbf{X}_1 \boldsymbol{\beta}_1$ while true omitted effects $\mathbf{X}_2 \boldsymbol{\beta}_2$ are active:

$$\mathbf{y} = \mathbf{X}_1 \boldsymbol{\beta}_1 + \mathbf{X}_2 \boldsymbol{\beta}_2 + \boldsymbol{\varepsilon}.$$

Taking the expectation of the ordinary least-squares estimator $\hat{\boldsymbol{\beta}}_1 = (\mathbf{X}_1^T \mathbf{X}_1)^{-1} \mathbf{X}_1^T \mathbf{y}$ produces the exact **alias bias identity**:

$$E[\hat{\boldsymbol{\beta}}_1] = \boldsymbol{\beta}_1 + \mathbf{A}_{\text{alias}}\,\boldsymbol{\beta}_2, \qquad \mathbf{A}_{\text{alias}} = (\mathbf{X}_1^T \mathbf{X}_1)^{-1}\mathbf{X}_1^T \mathbf{X}_2.$$

In regular $2^{k-p}$ fractions, every column of $\mathbf{X}_2$ is either strictly orthogonal to a column of $\mathbf{X}_1$ (entry $0$) or equal to $\pm 1$ times that column (entry $\pm 1$ from the defining relation sign). Thus aliasing is **complete** ($|\mathbf{A}_{\text{alias},ij}| \in \{0, 1\}$), making alias bias algebraically transparent—unlike non-regular or missing-run designs where partial aliasing spreads bias fractionally across many columns.

### 4.2 Word-Length Parity Theorem Under Foldover

Let $S \subseteq \{A, B, \dots\}$ be the subset of factors whose coded signs are reversed ($x_i \to -x_i$ for $i \in S$) in a second block of $2^{k-p}$ runs, and let $W$ be any defining word in $\mathcal{G}$ of length $L(W)$. Replacing each negated letter flips the sign of $W$ once per shared letter:

$$W_{\text{fold}} = (-1)^{|S \cap W|}\,W.$$

Two fundamental de-aliasing rules follow immediately:

1. **Full foldover ($S = \text{all } k \text{ factors}$):** Here $|S \cap W| = L(W)$, so $W_{\text{fold}} = (-1)^{L(W)} W$. Every **odd-length** word ($L = 3, 5, \dots$) reverses sign and cancels from the combined defining relation, while every **even-length** word ($L = 4, 6, \dots$) retains $+1$ and survives intact! Therefore, combining a Resolution III fraction ($I = +ABD = +ACE = +BCDE$) with its full foldover ($I = -ABD = -ACE = +BCDE$) leaves only the even word $I = +BCDE$, jumping from Resolution III to Resolution IV and clearing all five main effects from every 2FI.
2. **Single-factor foldover ($S = \{D\}$ on Resolution IV $I = +ABCD$):** Here $|S \cap ABCD| = 1$ (odd!), so $I_{\text{block 1}} = +ABCD$ flips to $I_{\text{block 2}} = -ABCD$. Suppose Block 1 and Block 2 have an unknown nuisance mean shift $\Delta_{\text{blk}}$ (day-to-day drift). Because the block indicator vector $x_{\text{blk}} = (-1\text{ in Block 1}, +1\text{ in Block 2})$ equals $-ABCD$ across the $16$ combined runs, the block shift is confounded **solely** with the 4-factor interaction $ABCD$ and stays strictly orthogonal to every main effect and every 2FI! In Block 1 we observe $[AB]_1 = E_{AB} + E_{CD}$, and in Block 2 we observe $[AB]_2 = E_{AB} - E_{CD}$; inverting the $2 \times 2$ orthogonal system isolates both interactions with zero block bias:
   $$\hat{E}_{AB} = \frac{[AB]_1 + [AB]_2}{2}, \qquad \hat{E}_{CD} = \frac{[AB]_1 - [AB]_2}{2}.$$

### 4.3 Confounded Blocking Geometry

Dividing a $2^k$ design into $2^b$ blocks assigns $b$ independent interaction columns as block generators $B_1, \dots, B_b$, creating $2^b - 1$ confounded contrasts (all generators plus their generalized products). For example, splitting a $2^4$ ($16$ runs) into $4$ blocks ($b = 2$) with $B_1 = ABC$ and $B_2 = BCD$ automatically confounds $B_1 B_2 = AD$—a two-factor interaction—proving why block generators must always be audited together with their generalized interactions before running multi-lot campaigns.

## 5. Quantitative Scaling and Regime Comparison

| Fractional Design | Runs $N$ | Fraction $1/2^p$ | Defining Generators | Non-Identity Words ($2^p - 1$) | Resolution | Clear Effects (assuming 3FIs+ $\approx 0$) |
| --- | ---: | --- | --- | ---: | --- | --- |
| $2^{3-1}_{\text{III}}$ | $4$ | $1/2$ | $C = AB$ | $1$ ($I = ABC$) | III | None clear of 2FIs ($A = BC$) |
| $2^{4-1}_{\text{IV}}$ | $8$ | $1/2$ | $D = ABC$ | $1$ ($I = ABCD$) | IV | All $4$ main effects; 2FIs paired ($AB = CD$) |
| $2^{5-2}_{\text{III}}$ | $8$ | $1/4$ | $D = AB,\; E = AC$ | $3$ ($ABD, ACE, BCDE$) | III | Main effects aliased with 2FIs ($A = BD + CE$) |
| $2^{5-1}_{\text{V}}$ | $16$ | $1/2$ | $E = ABCD$ | $1$ ($I = ABCDE$) | V | All $5$ main effects and all $10$ 2FIs clear |
| $2^{6-2}_{\text{IV}}$ | $16$ | $1/4$ | $E = ABC,\; F = BCD$ | $3$ ($ABCE, BCDF, ADEF$) | IV | All $6$ main effects; some 2FI pairs aliased |
| $2^{7-4}_{\text{III}}$ | $8$ | $1/16$ | $D=AB, E=AC, F=BC, G=ABC$ | $15$ (saturated) | III | Saturated screening; every main effect aliased with three 2FIs |
| $2^{7-3}_{\text{IV}}$ | $16$ | $1/8$ | $E=ABC, F=BCD, G=ACD$ | $7$ (all length $4$) | IV | All $7$ main effects clear; 2FIs grouped in triplets |

## 6. Worked Example: Synthetic $2^{5-2}$ Quarter-Fraction Alias Audit

Consider an 8-run $2^{5-2}$ screening design over base factors $A, B, C$ with generators $D = AB$ and $E = AC$:

1. **Complete defining relation ($2^2 - 1 = 3$ non-identity words):** Multiplying $G_1 = ABD$ and $G_2 = ACE$ gives generalized interaction $G_1 G_2 = (ABD)(ACE) = A^2 BCDE = BCDE$, so:
   $$I = ABD = ACE = BCDE.$$
2. **Design Resolution:** The shortest non-identity words ($ABD$ and $ACE$) have length $3$, classifying this as a **Resolution III** design.
3. **Alias chain for main effect $A$:** Multiplying $A$ by every word in $I = ABD = ACE = BCDE$ yields:
   $$[A] = A + BD + CE + ABCDE.$$
   Similarly, $[B] = B + AD + CDE + ABCE$ and $[D] = D + AB + ACDE + BCE$. Thus a large observed contrast $[A]$ cannot distinguish true main effect $A$ from $BD$ or $CE$ without follow-up de-aliasing.
4. **Full foldover upgrade:** Running a second 8-run block with all five signs reversed flips the odd-length words $ABD$ and $ACE$ to $-ABD$ and $-ACE$ while leaving the even word $+BCDE$ intact. In the combined 16-run design ($I = +BCDE$), $[A] = A + ABCDE$ becomes completely free of two-factor interactions, and the remaining 2FI pairs ($BC = DE$, $BD = CE$, $BE = CD$) can be separated if needed by flipping a single factor such as $E \to -E$.

## 7. Model Breakdown and Experimental Confounders

1. **Active Two-Factor Interactions in Resolution III Screening:** If a Resolution III design assumes $BD \approx 0$ when $BD$ is actually huge and opposite in sign to $A$, the two effects can cancel inside $[A] = A + BD$, causing the analyst to discard an essential main factor as "inactive"!
2. **Unchecked Generalized Interactions:** Picking seemingly harmless length-4 generators without forming every pairwise and triple product can accidentally generate a length-2 word (Resolution II), permanently aliasing two main effects together.
3. **Missing or Failed Runs Destroying Orthogonality:** Dropping even one run from an 8-run $2^{5-2}$ breaks $\mathbf{X}_1^T\mathbf{X}_1 = N\mathbf{I}$, inflating Variance Inflation Factors ($\text{VIF} > 1$) and smearing bias across multiple contrasts simultaneously.
4. **Unblocked Run-Order Drift:** Running Block 1 and a foldover Block 2 on different raw-material lots without including the block contrast in the ANOVA conflates lot shift with the defining contrast and can distort residual variance estimation.

## 8. Assumptions and Scope Boundaries

Fractional factorials rely strictly on effect sparsity and hierarchical ordering (negligible three-factor and higher interactions) unless verified by foldover augmentation. Blocking assumes block shifts are additive and do not interact strongly with active treatment factors. All screening architectures here are synthetic engineering experimental models and exclude clinical trial randomization, PE design certification, or regulatory submissions.
