# Reversible and Mechanism-Based Enzyme Inhibition Interaction Ratios

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Enzymatic Inhibition Pathways and Exposure Ratios

When a co-present inhibitor $I$ reduces catalytic clearance of a linear substrate $S$, steady-state exposure $\text{AUC} = F M_0 / CL$ increases inversely with remaining clearance. Predicting the steady-state **area-under-the-curve ratio** ($\text{AUCR} = \text{AUC}' / \text{AUC} = CL / CL'$) from first principles requires combining three mechanistic elements: the microscopic enzyme-inhibition mechanism (reversible competitive, noncompetitive, or irreversible time-dependent inactivation), enzyme turnover kinetics ($k_{\text{deg}}$), and the fraction of substrate cleared by the inhibited pathway ($f_m$) relative to unaffected parallel pathways ($1 - f_m$).

## 2. First-Principles Derivation: Inhibition Mechanisms, TDI Turnover, and $f_m$ Attenuation

### 2.1 Reversible Competitive, Noncompetitive, and Uncompetitive Inhibition in the Linear Limit

Consider a general mixed reversible inhibitor $I$ binding free enzyme $E$ with dissociation constant $K_{ic}$ (competitive component) and binding enzyme–substrate complex $ES$ with dissociation constant $K_{iu}$ (uncompetitive component). Under rapid-equilibrium or Briggs–Haldane steady state, total enzyme conservation $E_0 = [E] + [ES] + [EI] + [ESI]$ yields the classical mixed-inhibition rate law:

$$v = \frac{V_{\max}\,S}{K_m\!\left(1 + \frac{[I]_u}{K_{ic}}\right) + S\!\left(1 + \frac{[I]_u}{K_{iu}}\right)},$$

where $[I]_u$ denotes unbound inhibitor concentration at the enzyme site. Specializing the two constants recovers all three canonical reversible modes:
- **Pure competitive ($K_{iu} \to \infty$, $K_{ic} = K_i$):** Apparent $K_m$ rises by $(1 + [I]_u/K_i)$ while $V_{\max}$ stays fixed.
- **Pure noncompetitive ($K_{ic} = K_{iu} = K_i$):** Apparent $V_{\max}$ drops by $1/(1 + [I]_u/K_i)$ while $K_m$ stays fixed.
- **Pure uncompetitive ($K_{ic} \to \infty$, $K_{iu} = K_i$):** Both $V_{\max}$ and $K_m$ scale down identically by $1/(1 + [I]_u/K_i)$.

Now evaluate intrinsic clearance $CL_{\text{int}}' = v / S$ in the **linear unsaturating substrate regime** ($S \ll K_m$), where the denominator's $S(1 + [I]_u/K_{iu})$ term vanishes relative to $K_m(1 + [I]_u/K_{ic})$:

$$CL_{\text{int}}' = \lim_{S \ll K_m} \frac{v}{S} = \frac{V_{\max}}{K_m\left(1 + [I]_u / K_{ic}\right)} = \frac{CL_{\text{int}}}{1 + [I]_u / K_{ic}}.$$

This derivation reveals a vital pharmacokinetic equivalence: in the linear substrate limit ($S \ll K_m$), **both pure competitive and pure noncompetitive inhibition reduce single-pathway intrinsic clearance by the exact same factor $1/(1 + [I]_u/K_i)$**, giving single-pathway exposure fold-change $R_{\text{rev}} = 1 + [I]_u/K_i$. By contrast, pure uncompetitive inhibition ($K_{ic} \to \infty$) barely alters linear clearance ($CL_{\text{int}}' \approx CL_{\text{int}}$) until substrate concentrations become high enough to populate $ES$!

### 2.2 Mechanism-Based (Time-Dependent) Enzyme Inactivation (TDI)

Mechanism-based (suicide) inactivators bind reversibly to form $EI$ (half-maximal concentration $K_I$) and then undergo catalytic activation to covalently destroy the enzyme at maximal rate $k_{\text{inact}}$:

$$E + I \xleftrightarrow{\ K_I\ } EI \xrightarrow{\ k_{\text{inact}}\ } E_{\text{inact}}.$$

Because $[EI] / ([E] + [EI]) = [I]_u / (K_I + [I]_u)$ under rapid binding equilibrium, the active enzyme pool $E_{\text{act}} = [E] + [EI]$ loses catalytic capacity at the saturable pseudo-first-order inactivation rate:

$$k_{\text{obs}} = \frac{k_{\text{inact}}\,[I]_u}{K_I + [I]_u}.$$

Unlike reversible inhibition (which disappears immediately once $[I]_u$ clears), restoring lost enzyme after covalent inactivation requires *de novo* protein synthesis. Let basal active enzyme $E_0$ be maintained by zero-order synthesis $k_{\text{syn}}$ balanced against first-order basal degradation $k_{\text{deg}}$, so $k_{\text{syn}} = k_{\text{deg}} E_0$. During steady inactivator exposure $[I]_u$, active enzyme turnover obeys:

$$\frac{dE_{\text{act}}}{dt} = k_{\text{deg}} E_0 - \left(k_{\text{deg}} + k_{\text{obs}}\right) E_{\text{act}}.$$

Integrating from initial baseline $E_{\text{act}}(0) = E_0$ gives the exact exponential depletion trajectory and steady-state active enzyme fraction:

$$\frac{E_{\text{act}}(t)}{E_0} = \frac{k_{\text{deg}} + k_{\text{obs}}\,e^{-(k_{\text{deg}} + k_{\text{obs}})t}}{k_{\text{deg}} + k_{\text{obs}}}, \qquad \frac{E_{\text{ss}}}{E_0} = \frac{k_{\text{deg}}}{k_{\text{deg}} + k_{\text{obs}}} = \frac{1}{1 + k_{\text{obs}} / k_{\text{deg}}}.$$

Hence single-pathway clearance drops by the dimensionless **TDI inhibition factor**:

$$R_{\text{TDI}} = \frac{E_0}{E_{\text{ss}}} = 1 + \frac{k_{\text{obs}}}{k_{\text{deg}}} = 1 + \frac{k_{\text{inact}}\,[I]_u}{(K_I + [I]_u)\,k_{\text{deg}}}.$$

Two striking kinetic features separate TDI from reversible inhibition:
1. **Amplification by slow enzyme turnover:** When $k_{\text{inact}} \gg k_{\text{deg}}$, even sub-$K_I$ concentrations $[I]_u \ll K_I$ produce large $k_{\text{obs}}/k_{\text{deg}}$ ratios.
2. **Washout persistence:** Even after instantaneous removal of inactivator ($[I]_u \to 0 \implies k_{\text{obs}} = 0$), active enzyme recovers slowly along $E_{\text{act}}(t) = E_0 - (E_0 - E_{\text{start}})e^{-k_{\text{deg}} t}$ with recovery half-life $t_{1/2,\text{rec}} = \ln(2)/k_{\text{deg}}$ set purely by enzyme resynthesis. Note also that if the same pocket simultaneously experiences reversible occupation ($[EI]$ unavailable to substrate), free active enzyme scales further by $1/(1 + [I]_u/K_I)$, yielding combined single-pathway factor $(1 + [I]_u/K_I)(1 + k_{\text{obs}}/k_{\text{deg}})$.

### 2.3 Parallel-Pathway $f_m$ Attenuation and Asymptotic Ceiling

In a linear low-extraction system where the inhibited enzyme mediates fraction $f_m \in [0, 1]$ of total substrate clearance and orthogonal unaffected pathways mediate $(1 - f_m)$, total inhibited clearance is $CL' = CL\left(\frac{f_m}{R_{\text{path}}} + (1 - f_m)\right)$, where $R_{\text{path}}$ equals $1 + [I]_u/K_i$ (reversible) or $1 + k_{\text{obs}}/k_{\text{deg}}$ (TDI). Inverting $CL'/CL$ yields the exact **static mechanistic interaction ratio**:

$$\text{AUCR} = \frac{\text{AUC}'}{\text{AUC}} = \frac{1}{\frac{f_m}{R_{\text{path}}} + (1 - f_m)}.$$

Taking $R_{\text{path}} \to \infty$ (complete knockout of the targeted enzyme) proves the strict **parallel-pathway ceiling**:

$$\text{AUCR}_{\max} = \lim_{R_{\text{path}}\to\infty} \text{AUCR} = \frac{1}{1 - f_m}.$$

Differentiating $\text{AUCR}$ with respect to $f_m$ highlights the steep sensitivity cliff near $f_m \to 1$:

$$\frac{\partial\,\text{AUCR}}{\partial f_m} = \text{AUCR}^2\left(1 - \frac{1}{R_{\text{path}}}\right) > 0.$$

For $f_m = 0.50$, complete enzyme shutdown can at most double exposure ($\text{AUCR}_{\max} = 2.0$); for $f_m = 0.80$, the ceiling jumps to $5.0$; for $f_m = 0.95$, the ceiling explodes to $20.0$, explaining why single-pathway clearance dominance magnifies DDI vulnerability dramatically.

## 3. Quantitative Scaling & Regime Comparison

| Inhibition / Pathway Regime | Single-Pathway Factor $R_{\text{path}}$ | Parallel Ceiling $\text{AUCR}_{\max}$ | Washout Recovery Timescale | Diagnostic Experimental Signature |
| --- | --- | --- | --- | --- |
| Competitive / noncompetitive ($S \ll K_m$) | $1 + [I]_u / K_i$ | $1 / (1 - f_m)$ | Immediate upon $[I]_u$ washout | Zero pre-incubation shift; $\text{IC}_{50}$ independent of pre-incubation time |
| Pure uncompetitive ($S \ll K_m$) | $\approx 1$ (negligible at low $S$) | $\approx 1$ until $S \gtrsim K_m$ | Immediate upon $[I]_u$ washout | Potency increases as substrate concentration rises |
| Mechanism-based TDI | $1 + \frac{k_{\text{inact}}[I]_u}{(K_I + [I]_u)k_{\text{deg}}}$ | $1 / (1 - f_m)$ | Slow resynthesis $t_{1/2,\text{rec}} = \ln(2)/k_{\text{deg}}$ | Leftward $\text{IC}_{50}$ shift after cofactor-dependent pre-incubation; persists after dilution |
| Balanced parallel clearance ($f_m = 0.50$) | Arbitrary $R_{\text{path}} \ge 1$ | $2.0$ (hard cap) | Governed by inhibitor / $k_{\text{deg}}$ | Insensitive to extreme inhibitor potency beyond $R_{\text{path}} \gtrsim 10$ |
| Dominant single pathway ($f_m = 0.90$) | Arbitrary $R_{\text{path}} \ge 1$ | $10.0$ (steep sensitivity) | Governed by inhibitor / $k_{\text{deg}}$ | Small errors in $f_m$ (e.g., $0.90$ vs. $0.95$) double ceiling $\text{AUCR}_{\max}$ |

## 4. Worked Example: Reversible vs. TDI Interaction Ratios and Recovery Dynamics

Suppose a synthetic substrate clears fraction $f_m = 0.75$ through enzyme pathway $E_1$ and $1 - f_m = 0.25$ through unaffected orthogonal pathway $E_2$, imposing a strict parallel-pathway ceiling $\text{AUCR}_{\max} = 1/(1 - 0.75) = 4.00$.

1. **Reversible inhibition:** At unbound $[I]_u = 9.0\text{ }\mu\text{M}$ against $K_i = 3.0\text{ }\mu\text{M}$, single-pathway clearance falls four-fold ($R_{\text{rev}} = 1 + 9.0/3.0 = 4.0$), giving:
   $$\text{AUCR}_{\text{rev}} = \frac{1}{0.75/4.0 + 0.25} = \frac{1}{0.1875 + 0.25} = \frac{1}{0.4375} = 2.286.$$
2. **Mechanism-based TDI:** Now evaluate a TDI compound ($k_{\text{inact}} = 0.045\text{ min}^{-1}$, $K_I = 5.0\text{ }\mu\text{M}$) at $[I]_u = 2.5\text{ }\mu\text{M}$ against enzyme turnover $k_{\text{deg}} = 0.0050\text{ min}^{-1}$:
   $$k_{\text{obs}} = \frac{0.045(2.5)}{5.0 + 2.5} = 0.015\text{ min}^{-1}, \qquad \frac{E_{\text{ss}}}{E_0} = \frac{0.0050}{0.0050 + 0.015} = 0.25, \qquad R_{\text{TDI}} = 1 + \frac{0.015}{0.0050} = 4.0.$$
   Although $[I]_u / K_I = 0.50$ would produce only $R_{\text{rev}} = 1.50$ reversibly, slow enzyme turnover amplifies inactivation to $R_{\text{TDI}} = 4.0$, giving $\text{AUCR}_{\text{TDI}} = 1/(0.75/4.0 + 0.25) = 2.286$. After removing the inactivator, enzyme recovers with half-life $t_{1/2,\text{rec}} = \ln(2)/0.0050 = 138.6\text{ min}$ ($2.31\text{ h}$).

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Time-varying inhibitor concentrations $[I]_u(t)$:** Static $\text{AUCR}$ formulas plug in a constant representative $[I]_u$ (often peak $C_{\max,u}$), systematically overpredicting time-averaged exposure ratios relative to dynamic coupled ODE simulations.
- **Simultaneous enzyme induction:** Co-administered nuclear-receptor activators elevate synthesis rate $k_{\text{syn}} \to (1 + \frac{E_{\max}[I]_u}{\text{EC}_{50} + [I]_u}) k_{\text{syn}}$, opposing inhibition and potentially driving net $\text{AUCR} < 1$.
- **Inhibitor depletion and nonspecific microsomal binding ($f_{u,\text{inc}}$):** Failure to correct nominal total inhibitor concentrations for microsomal lipid binding biases apparent $K_i$ and $K_I$ upward.
- **Inhibitory metabolites and dual-site transporters:** Circulating active metabolites can contribute unmeasured $K_i$/TDI potency, while uptake-transporter inhibition alters intracellular $[I]_u$ relative to bulk unbound concentration.

All inhibition constants, turnover rates, and interaction ratios here represent idealized biochemical kinetic models and constitute neither clinical interaction guidance nor regulatory submission criteria.
