# Coupled Vector Design Trade-Offs: Packaging, MOI/VCN Window, Capsid Purity, and Off-Target Constraints

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Simultaneous Multi-Constraint Feasibility in Synthetic Vector Systems

Improving one metric of a gene-delivery system routinely degrades another. Expanding a tissue-selective promoter to increase transcriptional specificity lengthens the cassette $L_{\text{cassette}}$ and pushes packaging fill $f_{\text{pack}} = L_{\text{cassette}} / L_{\max}$ past the capsid limit, triggering genome truncation. Raising nominal multiplicity of infection ($\text{MOI}$) lifts the transduced cell fraction $F_{\text{trans}} = 1 - e^{-\lambda_{\text{eff}}}$, but simultaneously drives conditional copy number $\text{VCN}_{\text{pos}} = \lambda_{\text{eff}}/(1 - e^{-\lambda_{\text{eff}}})$ above multi-copy limits and amplifies innate CpG load. Likewise, relaxing polishing stringency boosts overall capsid recovery yield $Y_{\text{tot}}$ while leaving empty-capsid burden $(1 - f_{\text{full}})$ elevated.

Feasible synthetic vector configurations must satisfy a coupled system of inequalities simultaneously:
1. **Packaging integrity:** $f_{\text{pack}} = L_{\text{cassette}} / L_{\max} \le 1.000$.
2. **Transduction coverage vs. copy-number window:** $F_{\text{trans}} = 1 - e^{-\lambda_{\text{eff}}} \ge F_{\min}$ AND $\text{VCN}_{\text{pos}} = \lambda_{\text{eff}}/(1 - e^{-\lambda_{\text{eff}}}) \le C_{\max}$, with $\lambda_{\text{eff}} = \text{MOI}\cdot\eta_{\text{trans}}$.
3. **Full-capsid purity:** $f_{\text{full}} \ge f_{\text{full,min}}$ via UV $A_{260}/A_{280}$ deconvolution.
4. **Off-target sequencing power and rate bound:** $P_{\text{det},0.1\%} = 1 - (1 - 0.001)^{N_{\text{reads}}} \ge 0.950$ and $\hat{p}_{\text{OT}} = n_{\text{alt}}/N_{\text{reads}} \le p_{\max}$.

## 2. Sensitivity Levers: Decoupled vs. Tightly Coupled Perturbations

When a candidate violates one or more constraints, identifying whether the sensitivity lever is **decoupled** or **tightly coupled** prevents counterproductive adjustments:
- **Tightly coupled levers:** Changing $\text{MOI}$ shifts both $F_{\text{trans}}$ and $\text{VCN}_{\text{pos}}$ in the same direction. If $F_{\text{min}} = 0.600$ requires $\lambda_{\text{eff}} \ge 0.9163$ and $C_{\max} = 2.00$ caps $\lambda_{\text{eff}} \le 1.5936$, then any $\lambda_{\text{eff}}$ outside $[0.9163, 1.5936]$ violates one of the two bounds regardless of downstream purification!
- **Decoupled levers:** Swapping a long $550\text{ bp}$ WPRE for a compact $247\text{ bp}$ WPRE3 fixes an $f_{\text{pack}} > 1$ violation without altering $\lambda_{\text{eff}}$, $f_{\text{full}}$, or NGS power. Increasing anion-exchange empty-capsid rejection raises $f_{\text{full}}$ without altering cassette length or sequencing depth. Increasing sequencing depth $N_{\text{reads}}$ resolves a $P_{\text{det},0.1\%} < 0.950$ power deficit independently of vector transduction or capsid purity.

## 3. Worked Example: Multi-Constraint Audit and Sensitivity Perturbation

Consider a synthetic candidate with $L_{\text{cassette}} = 4935\text{ bp}$ ($L_{\max} = 4700\text{ bp}$), $\text{MOI} = 150$ at $\eta_{\text{trans}} = 0.0090$, UV ratio $R_{\text{obs}} = 1.180$ ($R_E = 0.600$, $R_F = 1.350$, $\alpha = 1.250$), and $N_{\text{reads}} = 2500$ reads with $n_{\text{alt}} = 2$.

1. **Packaging and transduction window:**
   $$f_{\text{pack}} = \frac{4935}{4700} = 1.050\quad (\text{FAILS } \le 1.000),$$
   $$\lambda_{\text{eff}} = 150 \times 0.0090 = 1.350, \qquad F_{\text{trans}} = 1 - e^{-1.350} = 0.7408\quad (\text{PASSES } \ge 0.600),$$
   $$\text{VCN}_{\text{pos}} = \frac{1.350}{0.7408} = 1.8225\quad (\text{PASSES } \le 2.00).$$
2. **Capsid purity and NGS power:**
   $$f_{\text{full}} = \frac{1.180 - 0.600}{0.580 + 1.250(0.170)} = \frac{0.580}{0.7925} = 0.7319\quad (\text{PASSES } \ge 0.700),$$
   $$P_{\text{det},0.1\%} = 1 - 0.999^{2500} = 0.9180\quad (\text{FAILS } \ge 0.950), \qquad \hat{p}_{\text{OT}} = \frac{2}{2500} = 8.00 \times 10^{-4}\quad (\text{PASSES } \le 0.0020).$$
3. **Decoupled remediation:** Replacing a $490\text{ bp}$ poly(A) with a $120\text{ bp}$ synthetic poly(A) cuts $L_{\text{cassette}}$ to $4565\text{ bp}$ ($f_{\text{pack}} = 0.9713$), and raising independent NGS depth from $2500$ to $4000$ lifts $P_{\text{det},0.1\%}$ to $1 - 0.999^{4000} = 0.9817$, bringing all checks into feasibility without perturbing $\lambda_{\text{eff}}$ or $f_{\text{full}}$.

## 4. Model Assumptions and Scope Boundaries

This algebraic trade-off framework assumes independent Poisson transduction and Beer–Lambert additivity without modeling host-cell DNA impurities, chromatin-position silencing, or multi-step downstream cost-of-goods coupling. All constraints are synthetic engineering exercises; clinical trial inclusion criteria, FDA/EMA regulatory approval thresholds, and human vector dosing are strictly excluded.
