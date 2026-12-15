# Reversible and Mechanism-Based Enzyme Inhibition Interaction Ratios

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Reversible Inhibition and the Fraction-Metabolized ($f_m$) Ceiling

When an unbound inhibitor $[I]_u$ reversibly inhibits a metabolic enzyme ($K_i$) in a linear low-extraction system, intrinsic clearance of the inhibited pathway drops by factor $1 / (1 + [I]_u/K_i)$. If that pathway accounts for fraction $f_m \in [0, 1]$ of total substrate elimination while orthogonal pathways $(1 - f_m)$ remain unaffected, total clearance becomes:

$$CL' = CL\left(\frac{f_m}{1 + [I]_u / K_i} + (1 - f_m)\right) \implies \text{AUCR} = \frac{\text{AUC}'}{\text{AUC}} = \frac{1}{\frac{f_m}{1 + [I]_u / K_i} + (1 - f_m)}.$$

Notice two critical limits: when $f_m = 1$, $\text{AUCR}$ reduces to the classic linear ratio $1 + [I]_u/K_i$; when orthogonal clearance exists ($1 - f_m > 0$), even infinite inhibitor concentration cannot push $\text{AUCR}$ above the parallel-pathway ceiling $1 / (1 - f_m)$.

## 2. Time-Dependent Mechanism-Based Inactivation (TDI)

Irreversible (mechanism-based) inactivators convert active enzyme $E$ into permanently inactivated enzyme at a saturable pseudo-first-order rate $k_{\text{obs}}$:

$$k_{\text{obs}} = \frac{k_{\text{inact}}\,[I]_u}{K_I + [I]_u},$$

where $k_{\text{inact}}$ [$\text{min}^{-1}$] is maximal inactivation rate and $K_I$ is half-maximal inactivator concentration. Because active enzyme pool $E(t)$ is continuously replenished at zero-order synthesis rate $k_{\text{syn}} = k_{\text{deg}} E_0$ and degraded at basal turnover rate $k_{\text{deg}}$:

$$\frac{dE}{dt} = k_{\text{deg}} E_0 - (k_{\text{deg}} + k_{\text{obs}}) E \implies \frac{E_{\text{ss}}}{E_0} = \frac{k_{\text{deg}}}{k_{\text{deg}} + k_{\text{obs}}} = \frac{1}{1 + k_{\text{obs}} / k_{\text{deg}}}.$$

Substituting $1 + k_{\text{obs}}/k_{\text{deg}}$ in place of $1 + [I]_u/K_i$ gives the steady-state mechanism-based exposure ratio:

$$\text{AUCR}_{\text{TDI}} = \frac{1}{\frac{f_m}{1 + k_{\text{obs}}/k_{\text{deg}}} + (1 - f_m)}.$$

## 3. Worked Example: Reversible vs. TDI Interaction Ratios

Suppose a synthetic substrate clears $f_m = 0.75$ through pathway $E_1$ and $0.25$ through orthogonal pathway $E_2$. Against a reversible inhibitor at $[I]_u = 9.0\text{ }\mu\text{M}$ with $K_i = 3.0\text{ }\mu\text{M}$, the inhibited pathway slows four-fold ($1 + 9/3 = 4.0$), yielding:

$$\text{AUCR}_{\text{rev}} = \frac{1}{0.75/4.0 + 0.25} = \frac{1}{0.1875 + 0.25} = \frac{1}{0.4375} = 2.286.$$

Even if $[I]_u \to \infty$, $\text{AUCR}_{\text{rev}}$ cannot exceed $1/(1 - 0.75) = 4.0$. Now consider a TDI compound with $k_{\text{inact}} = 0.045\text{ min}^{-1}$, $K_I = 5.0\text{ }\mu\text{M}$ at $[I]_u = 2.5\text{ }\mu\text{M}$, and enzyme $k_{\text{deg}} = 0.0050\text{ min}^{-1}$:

$$k_{\text{obs}} = \frac{0.045(2.5)}{5.0 + 2.5} = 0.015\text{ min}^{-1}, \qquad \frac{E_{\text{ss}}}{E_0} = \frac{0.0050}{0.0050 + 0.015} = 0.25,$$

giving $\text{AUCR}_{\text{TDI}} = 1 / (0.75(0.25) + 0.25) = 2.286$.

## 4. Model Assumptions and Scope Boundaries

Static mechanistic $\text{AUCR}$ equations assume steady unbound $[I]_u$, constant $f_m$ without enzyme induction or saturable substrate transport, and negligible inhibitor depletion. These calculations represent idealized biochemical kinetics and do not constitute clinical interaction guidance or regulatory labeling.
