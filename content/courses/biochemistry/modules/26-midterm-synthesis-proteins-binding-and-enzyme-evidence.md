# Midterm synthesis: one enzyme preparation from charge to rate (weeks 1–7)

The first seven weeks looked at a protein from several directions: which of its groups carry charge at a given $\mathrm{pH}$, whether it is folded, what it binds and how much, how pure a preparation of it is, and how fast it catalyzes a reaction and how an inhibitor changes that rate. Week 2 also followed amino-acid nitrogen into urea and amino-acid carbon into central metabolism. Each lesson had its own calculation. This reading connects them into one chain of reasoning about a single enzyme preparation, so that the output of one calculation becomes the input of the next, and it prepares for the open midterm review practice. That practice is ungraded and is not a midterm exam. All proteins, compounds and values here are synthetic.

## Learning objectives

By the end of this reading, you should be able to:

1. Carry a folded-protein or active-enzyme amount from a stability or purification calculation into a binding or rate calculation.
2. Recognize when a bound amount is no longer small compared with a total, and switch to the exact mass-balance solution.
3. Match an alternative explanation for a kinetic result to the control measurement that would test it.
4. Classify a statement as a direct observation, an inference under a stated model, or a claim beyond the data.

## The chain the first half built

| Weeks | Question about the protein | Quantity | Relation used in the course | A trap to avoid |
| --- | --- | --- | --- | --- |
| 1–2 | Which groups carry charge at this $\mathrm{pH}$? | Net charge | Acid: $-n/(1 + 10^{\mathrm{p}K_a - \mathrm{pH}})$; base: $+n/(1 + 10^{\mathrm{pH} - \mathrm{p}K_a})$ | Reading the sign of the charge as a statement about stability or affinity |
| 2 | Where do amino-acid nitrogen and carbon go? | Urea, phosphate equivalents, carbon skeleton | Two nitrogen atoms per urea; $3\;\mathrm{ATP}$ molecules $= 4$ high-energy phosphate equivalents per urea | Merging the nitrogen ledger with the carbon ledger |
| 3 | What fraction is folded? | $f_{\mathrm{folded}}$ | $K_u = \exp(-\Delta G_{\mathrm{unfold}}/RT)$; $f_{\mathrm{folded}} = 1/(1 + K_u)$; $\Delta G_{\mathrm{unfold}} = \Delta G_{\mathrm{H_2O}} - m[\mathrm{D}]$ | Treating "more than 99% folded" as "no difference between variants" |
| 4 | How much ligand is bound? | $\theta$ or $[\mathrm{RL}]$ | $\theta = [\mathrm{L}]/(K_d + [\mathrm{L}])$ with free ligand; the quadratic when depletion matters | Using total ligand as free ligand when the bound amount is not small |
| 4 | How pure is the preparation? | Specific activity, recovery, fold enrichment | $\text{Specific activity} = \mathrm{U/mg}$; $\text{fold} = \mathrm{SA}_{\mathrm{final}}/\mathrm{SA}_{\mathrm{crude}}$ | Equating enrichment with homogeneity |
| 5–7 | How fast, and how does an inhibitor act? | $v_0, V_{\max}, K_m, k_{\mathrm{cat}}, K_I$ | $v_0 = V_{\max}[\mathrm{S}]/(K_m + [\mathrm{S}])$; $V_{\max} = k_{\mathrm{cat}}[\mathrm{E}_{\mathrm{active}}]$; $\alpha = 1 + [\mathrm{I}]/K_I$ | Fitting reciprocal plots without asking how they weight the noise |

Read down the last column before the review. Most errors in the first half come from one of these six substitutions, not from arithmetic.

## Three habits that recur

### 1. Every fraction comes from one equilibrium ratio

Ionization, folding and binding each reduce to a single two-state fraction of the form $1/(1 + r)$:

$$
\begin{aligned}
f(\mathrm{BH}^+) &= \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_a}} & &\bigl(r = 10^{\mathrm{pH} - \mathrm{p}K_a},\; r = 1 \text{ at } \mathrm{pH} = \mathrm{p}K_a\bigr), \\
f_{\mathrm{folded}} &= \frac{1}{1 + K_u} = \frac{1}{1 + e^{-\Delta G_{\mathrm{unfold}}/(RT)}} & &\bigl(r = K_u,\; r = 1 \text{ at } \Delta G_{\mathrm{unfold}} = 0\bigr), \\
\theta &= \frac{[\mathrm{L}]}{K_d + [\mathrm{L}]} = \frac{1}{1 + K_d / [\mathrm{L}]} & &\bigl(r = K_d/[\mathrm{L}],\; r = 1 \text{ at } [\mathrm{L}] = K_d\bigr).
\end{aligned}
$$

Writing them in one form makes limits easy to check. When the ratio $r = 1$ the fraction is exactly one half: $\mathrm{pH} = \mathrm{p}K_a$, $\Delta G_{\mathrm{unfold}} = 0$ at the denaturation midpoint $C_m$, or $[\mathrm{L}]_{\mathrm{free}} = K_d$. The ratio changes tenfold for one $\mathrm{pH}$ unit, for a tenfold change in free ligand, or for $5.71\;\mathrm{kJ/mol}$ of unfolding free energy at $25\;^\circ\mathrm{C}$ ($R T \ln 10 = 2.479 \times 2.303 = 5.71\;\mathrm{kJ/mol}$).

### 2. Totals are not free concentrations when binding is tight

The hyperbola uses free ligand. When the receptor or enzyme concentration is comparable to $K_d$ or larger, binding removes a meaningful share of the ligand and the exact mass-balance quadratic is needed:

$$
[\mathrm{RL}] = \frac{(R_T + L_T + K_d) - \sqrt{(R_T + L_T + K_d)^2 - 4 R_T L_T}}{2}.
$$

**Example.** With $R_T = L_T = 30\;\mathrm{nM}$ and $K_d = 3\;\mathrm{nM}$, the sum is $R_T + L_T + K_d = 63\;\mathrm{nM}$:

$$
\begin{aligned}
[\mathrm{RL}] &= \frac{63 - \sqrt{63^2 - 4(30)(30)}}{2} = \frac{63 - \sqrt{3969 - 3600}}{2} = \frac{63 - 19.21}{2} = 21.9\;\mathrm{nM}, \\
[\mathrm{L}]_{\mathrm{free}} &= 30 - 21.9 = 8.1\;\mathrm{nM}, \qquad K_{d,\mathrm{check}} = \frac{(30 - 21.9)(8.1)}{21.9} \approx 3.0\;\mathrm{nM}, \\
[\mathrm{RL}]_{\mathrm{shortcut}} &= 30 \times \frac{30}{3 + 30} = 27.3\;\mathrm{nM} \qquad (\theta = 0.909,\;\approx 25\%\text{ overestimate}).
\end{aligned}
$$

The same algebra applies to a tight-binding inhibitor: the familiar $\alpha = 1 + [\mathrm{I}]/K_I$ assumes that free inhibitor is close to total inhibitor. A useful check: the bound share of the ligand is about $R_T/(K_d + [\mathrm{L}])$, so depletion is small when $R_T \ll K_d$ or $R_T \ll L_T$.

### 3. Only the active amount does the work

$V_{\max} = k_{\mathrm{cat}} \times [\mathrm{E}_{\mathrm{active}}]$, not $k_{\mathrm{cat}} \times \text{total protein}$. Unfolded or inactivated molecules and contaminating proteins add milligrams but no rate. Folding gives the active total $R_F = f_{\mathrm{folded}} \times R_T$; purification compares a pool's specific activity with the theoretical maximum of pure active enzyme; kinetics converts a fitted $V_{\max}$ into $k_{\mathrm{cat}}$ only after the active-site concentration is known.

**Example.** For a fictional enzyme with $k_{\mathrm{cat}} = 50\;\mathrm{s}^{-1}$ and molar mass $M = 40\;\mathrm{kDa} = 40{,}000\;\mathrm{g/mol}$ per active site, the theoretical specific activity of pure active enzyme and active-mass fraction of a $45\;\mathrm{U/mg}$ pool are

$$
\begin{aligned}
n_{\mathrm{sites}} &= \frac{1 \times 10^{-3}\;\mathrm{g}}{40{,}000\;\mathrm{g/mol}} = 25\;\mathrm{nmol\ active\ sites/mg}, \\
\mathrm{SA}_{\mathrm{pure}} &= (25 \times 10^{-3}\;\mu\mathrm{mol})(50\;\mathrm{s}^{-1})(60\;\mathrm{s/min}) = 75\;\mu\mathrm{mol\cdot min^{-1}\cdot mg^{-1}} = 75\;\mathrm{U/mg}, \\
f_{\mathrm{active}} &\le \frac{45\;\mathrm{U/mg}}{75\;\mathrm{U/mg}} = 0.60 \;(60\%\text{ active enzyme by mass}).
\end{aligned}
$$

Conversely, dividing a measured $V_{\max}$ by total rather than active enzyme underestimates $k_{\mathrm{cat}}$ by the inactive fraction.

## Matching alternatives to controls

One observation can have several explanations, and each explanation predicts a different result in a specific control. Suppose a compound lowers apparent $V_{\max}$ while $K_m$ stays within error.

| Explanation | What it predicts | A control that separates it |
| --- | --- | --- |
| Reversible binding that lowers catalytic turnover | Activity returns after the compound is removed | Dilution or dialysis, then a repeat rate |
| Partial unfolding of the enzyme | Fewer folded or active molecules with the compound present | Folded-fraction or active-site measurement with and without the compound |
| Irreversible inactivation | No recovery after removal; loss grows with preincubation time | Removal test plus a preincubation time course |
| Interference with the product signal | The signal changes even without enzyme | A product standard with and without the compound, in a no-enzyme reaction |

The same habit applies to purification. A rising specific activity is evidence of enrichment for the measured activity. It does not show homogeneity, because a contaminant could co-purify or the assay could change. An orthogonal separation, one that uses a property the earlier steps did not use, and a composition check such as a gel, add evidence of a different kind.

Statements about any of these results fall into three levels. Take a purification in which specific activity rises from $3$ to $150\;\mathrm{U/mg}$ across three steps. "Specific activity rose $50$-fold" restates the data, so it is a **direct observation**. "The target was enriched about $50$-fold" is an **inference under a model**: it assumes the assay measures only the target and that no activator or inhibitor was removed. "The preparation is pure" or "the enzyme behaves the same way in cells" is a **claim beyond the data**, because nothing measured addresses it.

## Worked integration: from a stability value to an inhibition constant

A fictional enzyme $\mathrm{E}$ is assayed at $25\;^\circ\mathrm{C}$ ($R T = 2.479\;\mathrm{kJ/mol}$) in a buffer that contains $1.5\;\mathrm{M}$ urea. It has $\Delta G_{\mathrm{H_2O}} = 20\;\mathrm{kJ/mol}$, $m = 10\;\mathrm{kJ\cdot mol^{-1}\cdot M^{-1}}$, $k_{\mathrm{cat}} = 30\;\mathrm{s}^{-1}$, and $K_m = 6.0\;\mu\mathrm{M}$. The total enzyme concentration is $[\mathrm{E}]_T = 20\;\mathrm{nM}$, and only folded enzyme is active.

$$
\begin{aligned}
\text{1. Folding:} &\quad \Delta G_{\mathrm{unfold}} = 20 - 10(1.5) = 5.0\;\mathrm{kJ/mol}, \qquad K_u = \exp\!\left(-\frac{5.0}{2.479}\right) = 0.133, \\
&\quad f_{\mathrm{folded}} = \frac{1}{1 + 0.133} = \frac{1}{1.133} = 0.883, \qquad [\mathrm{E}_{\mathrm{active}}] = 0.883 \times 20\;\mathrm{nM} = 17.65\;\mathrm{nM} \approx 17.7\;\mathrm{nM}. \\
\text{2. } V_{\max}\text{:} &\quad V_{\max} = (30\;\mathrm{s}^{-1})(17.65\;\mathrm{nM}) = 530\;\mathrm{nM/s} = 31.8\;\mu\mathrm{M/min} \quad (\text{vs. } 36.0\;\mu\mathrm{M/min}\text{ if all } 20\;\mathrm{nM}\text{ active}). \\
\text{3. Inhibition:} &\quad [\mathrm{I}] = 4.0\;\mu\mathrm{M},\; K_{m,\mathrm{app}} = 14.0\;\mu\mathrm{M} \implies \alpha = \frac{14.0}{6.0} = 2.33, \qquad K_I = \frac{4.0}{2.33 - 1} = 3.0\;\mu\mathrm{M}. \\
\text{4. Initial rate:} &\quad v_0([\mathrm{S}] = 6.0\;\mu\mathrm{M},\;\text{uninhibited}) = \frac{31.8 \times 6.0}{6.0 + 6.0} = 15.9\;\mu\mathrm{M/min}, \\
&\quad v_0([\mathrm{S}] = 6.0\;\mu\mathrm{M},\;\text{inhibited}) = \frac{31.8 \times 6.0}{14.0 + 6.0} = 9.54\;\mu\mathrm{M/min}.
\end{aligned}
$$

1. **Folding.** Only $88.3\%$ of enzyme is folded ($17.7\;\mathrm{nM}$ active).
2. **$V_{\max}$ bias.** Dividing the measured $31.8\;\mu\mathrm{M/min}$ by total $[\mathrm{E}]_T = 20\;\mathrm{nM}$ gives an apparent $k_{\mathrm{cat}}$ of $26.5\;\mathrm{s}^{-1}$, about $12\%$ too low.
3. **Inhibition.** The simple $\alpha$ expression is safe here because $20\;\mathrm{nM}$ enzyme cannot appreciably deplete $4.0\;\mu\mathrm{M}$ inhibitor ($[\mathrm{E}]_T \ll [\mathrm{I}]_T$).
4. **Rate check.** Competitive inhibition lowers the rate at $[\mathrm{S}] = 6.0\;\mu\mathrm{M}$ from $15.9$ to $9.54\;\mu\mathrm{M/min}$.
5. **What this does not show.** The calculation assumes two-state folding, an inactive unfolded state, a competitive mechanism and initial-rate conditions. It says nothing about where the inhibitor binds in the structure, or what it would do in a cell.

Each step uses one lesson's relation, but each also needs the previous step's output. The urea in the buffer changes the $V_{\max}$ that the kinetics lesson would fit.

## A midterm-review scratch pad

Before answering any cumulative item, write five short lines:

1. The quantity asked for and its units.
2. Whether each concentration is free or total, and whether each enzyme amount is active or total.
3. The relation that applies and the assumption it needs: two-state folding, a single $1:1$ site, initial rates, or a stated inhibition mode.
4. A quick check: a half-point, a limit or an order of magnitude.
5. The level of the conclusion: observation, inference under a model, or beyond the data.

## Using the midterm review practice

Open **Practice gradebook** and select **Week 7 midterm review practice (ungraded; not a midterm exam)**. It combines eight new cross-week items with ten items reused from the weekly lessons, so that every week from 1 to 7 appears at least once. The points are formative and do not form a grade. The answer specifications are public in this repository. A separate, inactive midterm review candidate has an unreviewed private key and is not served to learners.

## Limits of this reading

All proteins, compounds and numbers are synthetic. The relations assume two-state folding, independent ionizable groups with fixed $\mathrm{p}K_a$ values, single $1:1$ binding sites and initial-rate kinetics; real proteins can violate any of these. The $\mathrm{ATP}$ and phosphate conventions are bookkeeping choices stated in the earlier lessons. This reading gives no laboratory protocol, and it has not been reviewed by a qualified instructor.
