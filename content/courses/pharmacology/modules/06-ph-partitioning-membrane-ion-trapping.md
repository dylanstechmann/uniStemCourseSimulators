# pH-Partitioning, Henderson-Hasselbalch Ionization, and Ion Trapping

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Ionization Equilibria and Transmembrane Partitioning

Most small-molecule pharmacological probes are weak monoprotic acids ($\text{HA} \rightleftharpoons \text{H}^+ + \text{A}^-$) or weak bases ($\text{BH}^+ \rightleftharpoons \text{H}^+ + \text{B}$). Applying the Henderson-Hasselbalch relation connects local environmental $\text{pH}$ and molecular $\text{p}K_a$ to the ratio of ionized to unionized species:

$$\text{Weak acid: } \frac{[\text{A}^-]}{[\text{HA}]} = 10^{\text{pH} - \text{p}K_a}, \qquad \text{Weak base: } \frac{[\text{BH}^+]}{[\text{B}]} = 10^{\text{p}K_a - \text{pH}}.$$

Therefore, the unionized fraction $f_{\text{un}}$ available to cross an ideal uncharged hydrophobic lipid bilayer equals:

$$f_{\text{un,acid}} = \frac{1}{1 + 10^{\text{pH} - \text{p}K_a}}, \qquad f_{\text{un,base}} = \frac{1}{1 + 10^{\text{p}K_a - \text{pH}}}.$$

Correspondingly, the effective octanol-water distribution coefficient at a specified $\text{pH}$, $\log D_{\text{pH}}$, scales downward from intrinsic neutral partition coefficient $\log P$ whenever the molecule is substantially ionized: $\log D_{\text{pH}} = \log P + \log_{10}(f_{\text{un}})$.

## 2. Two-Chamber Ion Trapping Across a $\Delta\text{pH}$ Gradient

Assume a lipid membrane separating synthetic Chamber 1 ($\text{pH}_1$) and Chamber 2 ($\text{pH}_2$) is strictly permeable only to the neutral species ($[\text{HA}]_1 = [\text{HA}]_2$ or $[\text{B}]_1 = [\text{B}]_2$ at passive steady state). Because total concentration sums neutral and ionized forms ($C_i = [\text{un}]_i + [\text{ion}]_i$), the equilibrium total concentration ratio across the barrier obeys the **pH-partitioning hypothesis**:

$$\text{Weak acid: } \frac{C_2}{C_1} = \frac{1 + 10^{\text{pH}_2 - \text{p}K_a}}{1 + 10^{\text{pH}_1 - \text{p}K_a}}, \qquad \text{Weak base: } \frac{C_2}{C_1} = \frac{1 + 10^{\text{p}K_a - \text{pH}_2}}{1 + 10^{\text{p}K_a - \text{pH}_1}}.$$

Consequently, **weak acids accumulate on the more alkaline (higher-pH) side**, whereas **weak bases accumulate on the more acidic (lower-pH) side**—a phenomenon termed transmembrane ion trapping.

## 3. Worked Example: Ion Trapping and $\log D$ Scaling

Suppose a synthetic weak base with $\text{p}K_a = 8.4$ and intrinsic $\log P = 3.00$ equilibrates between Chamber 1 ($\text{pH}_1 = 7.4$) and Chamber 2 ($\text{pH}_2 = 5.4$). In Chamber 1, $10^{8.4 - 7.4} = 10$, so $f_{\text{un},1} = 1/(1 + 10) = 0.09091$ and:

$$\log D_{7.4} = 3.00 + \log_{10}(1/11) = 3.00 - 1.0414 = 1.9586.$$

In Chamber 2, $10^{8.4 - 5.4} = 1000$, so the total equilibrium partitioning ratio is:

$$\frac{C_2}{C_1} = \frac{1 + 1000}{1 + 10} = \frac{1001}{11} = 91.0.$$

The acidic chamber concentrates the weak base $91$-fold relative to the neutral chamber purely through passive ionization trapping without active ATP-driven pumps.

## 4. Model Assumptions and Scope Boundaries

Pure pH-partitioning neglects carrier-mediated transporters, paracellular aqueous pores, and finite membrane permeability of lipophilic ions ($P_{\text{ion}} > 0$), which cap extreme concentration gradients when $\Delta\text{pH}$ is large. All chambers here are idealized physicochemical models with no clinical absorption or physiological dosing assertions.
