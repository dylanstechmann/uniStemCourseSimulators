# Stoichiometric Matrices & Flux Balance Analysis (FBA)

## Learning aims

Genome-scale metabolic models (GEMs) assemble thousands of enzyme-catalyzed biochemical reactions into a constraint-based mathematical representation of cellular metabolism—without requiring thousands of unknown Michaelis-Menten kinetic rate constants ($k_{\mathrm{cat}}$, $K_m$). Instead, Flux Balance Analysis (FBA) leverages conservation of mass at metabolic steady state, thermodynamic irreversibility bounds, and nutrient uptake limits to cast optimal cellular flux prediction as a Linear Program (LP). In this module we construct stoichiometric matrices $S$, characterize the steady-state null space $\ker(S)$, formulate the FBA linear program, solve minimal aerobic/anaerobic metabolic trade-offs analytically, and analyze alternate optima via Flux Variability Analysis (FVA).

## The stoichiometric matrix and dynamic mass balance

Consider a metabolic network with $m$ internal metabolites with concentration vector $c(t) \in \mathbb{R}^m$ and $n$ reactions (including exchange reactions transporting nutrients into or out of the system boundary) carrying reaction flux vector $v(t) \in \mathbb{R}^n$, typically measured in millimoles per gram dry cell weight per hour ($\mathrm{mmol/(g\cdot h)}$). Define the **$m \times n$ stoichiometric matrix** $S$ whose entry $S_{ij}$ is the stoichiometric coefficient of metabolite $i$ in reaction $j$:
- $S_{ij} < 0$ if metabolite $i$ is consumed as a reactant in reaction $j$,
- $S_{ij} > 0$ if metabolite $i$ is produced as a product in reaction $j$,
- $S_{ij} = 0$ if metabolite $i$ does not participate in reaction $j$.

Conservation of mass for every internal metabolite yields the system of ordinary differential equations

$$\frac{dc}{dt} = S v.$$

Because metabolic turnover timescales (milliseconds to seconds) are orders of magnitude faster than cellular growth and gene-expression timescales (minutes to hours), metabolic networks rapidly relax to a **quasi-steady state** where net accumulation of internal metabolites vanishes:

$$S v = 0.$$

Every feasible steady-state flux distribution therefore lies in the **right null space** (kernel) of $S$: $v \in \ker(S)$. By the rank-nullity theorem, the dimension of the steady-state flux subspace is $d_{\mathrm{null}} = n - \mathrm{rank}(S)$, which counts the number of independent metabolic degrees of freedom (free fluxes) available to the cell. Left null-space vectors $u \in \mathbb{R}^m$ satisfying $u^\top S = 0$ correspond to **conserved moiety pools** (such as total $\mathrm{NAD}^+ + \mathrm{NADH}$ or total $\mathrm{ATP} + \mathrm{ADP} + \mathrm{AMP}$), because $\frac{d}{dt}(u^\top c) = u^\top S v = 0$ identically for every flux vector $v$.

## Derivation: Linear programming formulation and analytical core FBA network

Because typical metabolic networks are underdetermined ($n > m$), $S v = 0$ admits infinitely many steady-state flux vectors. FBA narrows the solution space by imposing thermodynamic directionality and enzyme/transport capacity bounds ($l_j \le v_j \le u_j$, with $l_j = 0$ for irreversible reactions) and maximizing a biological objective $c_{\mathrm{obj}}^\top v$ (such as a biomass synthesis pseudo-reaction $v_{\mathrm{bio}}$ or ATP production):

$$\begin{aligned}
\max_{v \in \mathbb{R}^n} \quad & c_{\mathrm{obj}}^\top v \\
\text{subject to} \quad & S v = 0, \\
                        & l \le v \le u.
\end{aligned}$$

Because both the objective and all constraints are linear, the feasible region is a convex polytope and every optimal solution is attained at a vertex (or face) of that polytope—solvable globally in milliseconds even for $n = 3{,}000$ reactions.

Let us analyze our course's canonical 3-metabolite, 5-flux core synthetic metabolic network (used again in the Module 14 Virtual Lab and Module 15 Capstone). Internal metabolites are intracellular sugar-phosphate $G$, pyruvate $P$, and energy currency $E$ (ATP equivalents), coupled to a fixed non-growth maintenance ATP demand $m_{\mathrm{ATPM}}$:
1. $v_{\mathrm{up}}$ (uptake, $0 \le v_{\mathrm{up}} \le u_{\max}$): $\varnothing \to G$
2. $v_{\mathrm{gly}}$ (glycolysis, $v_{\mathrm{gly}} \ge 0$): $G \to 2P + 2E$
3. $v_{\mathrm{resp}}$ (respiration, $0 \le v_{\mathrm{resp}} \le o_{\max}$): $P \to 10E$
4. $v_{\mathrm{ferm}}$ (fermentation overflow, $v_{\mathrm{ferm}} \ge 0$): $P \to \text{ext}$
5. $v_{\mathrm{bio}}$ (biomass growth, $v_{\mathrm{bio}} \ge 0$, objective): $P + 20E \to \text{biomass}$
plus fixed maintenance sink $m_{\mathrm{ATPM}}$ consuming $E \to \varnothing$.

Writing the stoichiometric matrix $S$ over rows $(G, P, E)$ and columns $(v_{\mathrm{up}}, v_{\mathrm{gly}}, v_{\mathrm{resp}}, v_{\mathrm{ferm}}, v_{\mathrm{bio}})$:

$$S = \begin{pmatrix}
1 & -1 & 0 & 0 & 0 \\
0 & 2 & -1 & -1 & -1 \\
0 & 2 & 10 & 0 & -20
\end{pmatrix}, \qquad
S v = \begin{pmatrix} 0 \\ 0 \\ m_{\mathrm{ATPM}} \end{pmatrix}.$$

Solving the three mass-balance equations algebraically eliminates $v_{\mathrm{gly}}$ and $v_{\mathrm{ferm}}$:

$$\begin{aligned}
G\text{ balance:} \quad & v_{\mathrm{gly}} = v_{\mathrm{up}}, \\
E\text{ balance:} \quad & 2 v_{\mathrm{up}} + 10 v_{\mathrm{resp}} - 20 v_{\mathrm{bio}} = m_{\mathrm{ATPM}}
                         \implies v_{\mathrm{bio}} = \frac{2 v_{\mathrm{up}} + 10 v_{\mathrm{resp}} - m_{\mathrm{ATPM}}}{20}, \\
P\text{ balance:} \quad & v_{\mathrm{ferm}} = 2 v_{\mathrm{up}} - v_{\mathrm{resp}} - v_{\mathrm{bio}} \ge 0
                         \implies v_{\mathrm{bio}} + v_{\mathrm{resp}} \le 2 v_{\mathrm{up}}.
\end{aligned}$$

Maximizing $v_{\mathrm{bio}}$ subject to $v_{\mathrm{up}} \le u_{\max}$, $v_{\mathrm{resp}} \le o_{\max}$, $v_{\mathrm{ferm}} \ge 0$, and $v_{\mathrm{bio}} \ge 0$ immediately reveals two active constraint vertices:
- **Oxygen-limited overflow regime** (when $o_{\max}$ binds first and $v_{\mathrm{ferm}} > 0$): $v_{\mathrm{up}} = u_{\max}$, $v_{\mathrm{resp}} = o_{\max}$, giving

$$v_{\mathrm{bio}}^{(\mathrm{O}_2)} = \frac{2 u_{\max} + 10 o_{\max} - m_{\mathrm{ATPM}}}{20}.$$

- **Carbon-limited respiratory regime** (when pyruvate carbon binds first, forcing $v_{\mathrm{ferm}} = 0$ so $v_{\mathrm{resp}} = 2 u_{\max} - v_{\mathrm{bio}}$): substituting into the $E$ balance gives $20 v_{\mathrm{bio}} = 2 u_{\max} + 10(2 u_{\max} - v_{\mathrm{bio}}) - m_{\mathrm{ATPM}}$, hence $30 v_{\mathrm{bio}} = 22 u_{\max} - m_{\mathrm{ATPM}}$ and

$$v_{\mathrm{bio}}^{(\mathrm{C})} = \frac{22 u_{\max} - m_{\mathrm{ATPM}}}{30}.$$

Whenever the maximum achievable ATP production $2 u_{\max} + 10 \min(o_{\max}, 2 u_{\max})$ is strictly less than $m_{\mathrm{ATPM}}$, the LP is **infeasible**: the cell cannot even satisfy baseline maintenance energy demand! Whenever feasible, the exact LP optimum is $v_{\mathrm{bio}}^* = \min\!\big(v_{\mathrm{bio}}^{(\mathrm{O}_2)},\; v_{\mathrm{bio}}^{(\mathrm{C})}\big)$.

### Alternate optima and Flux Variability Analysis (FVA)

In large networks with parallel pathways or futile cycles, distinct flux vectors can achieve the *exact same* optimal objective value $Z^* = c_{\mathrm{obj}}^\top v^*$. **Flux Variability Analysis (FVA)** diagnoses this non-uniqueness by fixing $c_{\mathrm{obj}}^\top v = Z^*$ (or $\ge 0.99 Z^*$) and solving two LPs per reaction $j$ to find $\min v_j$ and $\max v_j$. Reactions with $\min v_j = \max v_j$ are tightly constrained; reactions with wide intervals $[\min v_j, \max v_j]$ are unidentifiable from growth-rate optimality alone!

## Fully worked example

Evaluate our core synthetic FBA network with non-growth maintenance $m_{\mathrm{ATPM}} = 4.0\ \mathrm{mmol/(g\cdot h)}$ across three physiological regimes:

1. **Aerobic overflow ($u_{\max} = 10.0$, $o_{\max} = 12.0\ \mathrm{mmol/(g\cdot h)}$):**

$$\begin{aligned}
v_{\mathrm{bio}}^{(\mathrm{O}_2)} &= \frac{2(10) + 10(12) - 4}{20} = \frac{136}{20} = 6.80\ \mathrm{mmol/(g\cdot h)}, \\
v_{\mathrm{bio}}^{(\mathrm{C})} &= \frac{22(10) - 4}{30} = \frac{216}{30} = 7.20\ \mathrm{mmol/(g\cdot h)}.
\end{aligned}$$

The tighter bound is oxygen-limited: $v_{\mathrm{bio}}^* = 6.80\ \mathrm{mmol/(g\cdot h)}$, $v_{\mathrm{resp}}^* = 12.0$, and excess pyruvate spills into fermentation overflow $v_{\mathrm{ferm}}^* = 2(10) - 12.0 - 6.80 = 1.20\ \mathrm{mmol/(g\cdot h)}$. The shadow price (dual variable) of oxygen is $\partial v_{\mathrm{bio}}^* / \partial o_{\max} = 10 / 20 = 0.50$.

2. **Carbon-limited respiration ($u_{\max} = 5.0$, $o_{\max} = 12.0\ \mathrm{mmol/(g\cdot h)}$):**

$$\begin{aligned}
v_{\mathrm{bio}}^{(\mathrm{O}_2)} &= \frac{2(5) + 10(12) - 4}{20} = 6.30, \\
v_{\mathrm{bio}}^{(\mathrm{C})} &= \frac{22(5) - 4}{30} = \frac{106}{30} = 3.533\ \mathrm{mmol/(g\cdot h)}.
\end{aligned}$$

Carbon is limiting: $v_{\mathrm{bio}}^* = 3.533\ \mathrm{mmol/(g\cdot h)}$, $v_{\mathrm{ferm}}^* = 0$, and $v_{\mathrm{resp}}^* = 10.0 - 3.533 = 6.467 < 12.0\ \mathrm{mmol/(g\cdot h)}$. Here the shadow price of oxygen is $0$ (excess respiratory capacity), while the shadow price of substrate uptake is $22 / 30 = 0.733$.

3. **Anaerobic fermentation ($u_{\max} = 10.0$, $o_{\max} = 0.0\ \mathrm{mmol/(g\cdot h)}$):**

$$v_{\mathrm{bio}}^* = \frac{2(10) + 0 - 4}{20} = \frac{16}{20} = 0.80\ \mathrm{mmol/(g\cdot h)}, \qquad v_{\mathrm{ferm}}^* = 20 - 0.80 = 19.20\ \mathrm{mmol/(g\cdot h)}.$$

Blocking respiration drops optimal biomass yield by $88.2\%$ (from $6.80$ to $0.80$) while multiplying fermentation overflow $16$-fold!

## Regimes, model breakdown and non-clinical scope

FBA predicts nutrient-limited microbial growth rates and essential-gene knockouts with surprising accuracy for exponentially growing unicellular organisms under evolutionary selection for rapid growth. It breaks down when:
- **Cells do not maximize biomass growth**, such as post-mitotic mammalian neurons, stationary-phase cultures, or perturbed mutants that fail to re-optimize instantly (motivating Minimization of Metabolic Adjustment, MOMA).
- **Kinetic bottlenecks, enzyme crowding, or allosteric feedback** constrain fluxes far below stoichiometric bounds, or metabolite concentrations vary dynamically during transient shifts.
- **Thermodynamically infeasible internal loops** carry arbitrary cycling flux unless loopless FBA or Gibbs free-energy ($\Delta G < 0$) constraints are enforced.

All reaction stoichiometries, flux bounds, and maintenance constants in this module are synthetic-original teaching constructs. They are strictly formative and non-clinical and must not be used for clinical metabolic-disorder diagnosis, biomanufacturing safety qualification, or metabolic drug-target approval.
