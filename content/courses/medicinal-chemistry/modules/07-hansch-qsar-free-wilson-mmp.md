# Hansch Parabolic QSAR, Free–Wilson Additivity, Matched Molecular Pairs, and Activity Cliffs

**Course:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Hansch Linear and Parabolic QSAR Models

Corwin Hansch unified hydrophobic partitioning ($\pi$ or $\log P$), Hammett electronic effects ($\sigma$), and Taft steric parameters ($E_s$) into multivariate **Quantitative Structure–Activity Relationships (QSAR)**. In cellular or multi-barrier assays, potency initially climbs with lipophilicity as compounds partition into membranes or hydrophobic pockets, then falls at excessive $\log P$ as molecules trap in lipid bilayers or precipitate. This balance yields the **parabolic Hansch equation**:

$$\log_{10}\!\left(\frac{1}{C}\right) = -a(\log P)^2 + b\log P + \rho\,\sigma + c\,E_s + d \qquad (a > 0).$$

Differentiating with respect to $\log P$ at fixed electronic and steric terms gives the optimal lipophilicity maximizing potency:

$$\frac{\partial\log(1/C)}{\partial\log P} = -2a\log P_0 + b = 0 \implies \log P_0 = \frac{b}{2a}.$$

Valid Hansch regressions demand non-collinear descriptor matrices (checking variance inflation factors between $\log P$, $\text{MW}$, and molar refractivity), sufficient degrees of freedom ($N_{\text{compounds}} \ge 5\times N_{\text{descriptors}}$), and external leave-series-out validation rather than random split $R^2$ alone.

## 2. Free–Wilson Additivity and Matched Molecular Pairs (MMPs)

When substituents are varied systematically around a conserved core without continuous physical descriptors, the **Free–Wilson model** decomposes potency into a scaffold baseline $\mu_0$ plus binary indicator weights $I_{j,k} \in \{0, 1\}$ for each substituent $k$ at position $j$:

$$\text{p}K_i = \mu_0 + \sum_{j}\sum_{k} \alpha_{j,k}\,I_{j,k}.$$

If substituents at positions $R_1$ and $R_2$ engage independent pocket subsites, their individual **Matched Molecular Pair (MMP)** potency shifts $\Delta\text{p}K_i(R_1)$ and $\Delta\text{p}K_i(R_2)$ sum linearly: $\text{p}K_i(R_1, R_2) \approx \mu_0 + \Delta\text{p}K_i(R_1) + \Delta\text{p}K_i(R_2)$. Deviations from additivity signal **synergistic cooperative contacts**, **steric clashes**, **water-network displacement**, or **binding-mode flips**.

## 3. Activity Cliffs and Structure–Activity Landscape Index (SALI)

An **activity cliff** occurs when two structurally similar compounds ($T_c$ Tanimoto similarity near $1$) exhibit a large potency jump ($|\Delta\text{p}K_i| \ge 2$). Activity cliffs break smooth QSAR interpolation while revealing the exact molecular determinant of recognition. The **Structure–Activity Landscape Index (SALI)** ranks cliff steepness:

$$\text{SALI}_{1,2} = \frac{|\text{p}K_{i,1} - \text{p}K_{i,2}|}{1 - T_c} \qquad (T_c < 1).$$

## 4. Worked Example: Optimal $\log P_0$, Free–Wilson Check, and SALI

Suppose a synthetic series follows $\text{pIC}_{50} = -0.30(\log P)^2 + 1.68\log P + 0.45\sigma + 5.10$, while a separate Free–Wilson core ($\mu_0 = 6.20$) gives $\alpha(R_1=\text{OMe}) = +0.55$ and $\alpha(R_2=\text{F}) = +0.40$, and a methyl-to-ethyl MMP ($T_c = 0.90$) shifts $\text{p}K_i$ from $5.80$ to $8.50$:

1. **Hansch optimum:** $\log P_0 = \frac{1.68}{2 \times 0.30} = 2.80$.
2. **Free–Wilson prediction for $(\text{OMe}, \text{F})$:** $\text{p}K_{i,\text{pred}} = 6.20 + 0.55 + 0.40 = 7.15$. If observed $\text{p}K_i = 6.30$, non-additivity is $-0.85$ units, indicating subsite coupling or steric clash.
3. **SALI steepness:** $\text{SALI} = \frac{|8.50 - 5.80|}{1 - 0.90} = \frac{2.70}{0.10} = 27.0$.

## 5. Model Assumptions and Scope Boundaries

Hansch and Free–Wilson equations fail across scaffold hops that alter binding orientation, and Tanimoto similarity depends strongly on fingerprint radius and bit density. QSAR models predict trends within calibrated chemical series rather than extrapolating to novel chemotypes or human therapeutic outcomes.
