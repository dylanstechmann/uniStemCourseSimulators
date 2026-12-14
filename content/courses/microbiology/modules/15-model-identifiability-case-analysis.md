# Case Analysis: Model Discrimination and Parameter Identifiability in Microbial Systems

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Structural Degeneracies in Single-Point Microbial Observations

Fitting a mechanistic microbiology model to a single scalar measurement frequently leaves parameters non-identifiable—infinitely many distinct parameter pairs reproduce the exact same observation:
1. **Chemostat Monod degeneracy:** At a single dilution rate $D_1$, observing $S^*_1 = \frac{K_s D_1}{\mu_{\max} - D_1}$ constrains only a straight line $K_s = S^*_1(\mu_{\max} - D_1)/D_1$ in $(\mu_{\max}, K_s)$ space. Rearranging to $\frac{1}{\mu} = \frac{K_s}{\mu_{\max}}\frac{1}{S^*} + \frac{1}{\mu_{\max}}$ shows that varying $D$ across multiple points separates the slope $K_s/\mu_{\max}$ from the intercept $1/\mu_{\max}$.
2. **Pirt maintenance degeneracy:** A single batch yield $Y_{X/S}^{\text{obs}}$ cannot distinguish true biosynthetic efficiency $Y_{X/S}^{\text{true}}$ from maintenance expenditure $m_S$; measuring $1/Y_{X/S}^{\text{obs}} = 1/Y_{X/S}^{\text{true}} + m_S/\mu$ across multiple dilution rates $D = \mu$ isolates $m_S$ as the slope and $1/Y_{X/S}^{\text{true}}$ as the intercept.
3. **Thermal $D$-$Z$ degeneracy:** A single log-reduction measurement $L_{\text{red}} = t_{\text{hold}}/D_T$ at one temperature $T_1$ determines $D_{T_1}$ only; varying $T$ across multiple isothermal runs is required to identify $Z$.
4. **Hill repression degeneracy:** At one regulator concentration $[R]$, a scalar occupancy $f([R])$ cannot separate binding affinity $K_d$ from cooperativity $n$; titration across multiple orders of magnitude around $K_d$ is required.

## 2. Worked Example: Breaking Monod Parameter Degeneracy

Suppose two candidate Monod models describe a synthetic strain: Model C1 ($\mu_{\max} = 0.800\text{ h}^{-1}$, $K_s = 0.100\text{ g/L}$) and Model C2 ($\mu_{\max} = 1.000\text{ h}^{-1}$, $K_s = 0.150\text{ g/L}$):

1. **Degenerate point ($D_1 = 0.400\text{ h}^{-1}$):**
   $$S^*_{C1}(0.400) = \frac{0.100 \times 0.400}{0.800 - 0.400} = 0.100\text{ g/L}, \qquad S^*_{C2}(0.400) = \frac{0.150 \times 0.400}{1.000 - 0.400} = 0.100\text{ g/L}.$$
   Both parameterizations yield identical effluent substrate at $D_1 = 0.400\text{ h}^{-1}$.
2. **Orthogonal perturbation ($D_2 = 0.650\text{ h}^{-1}$):**
   $$S^*_{C1}(0.650) = \frac{0.100 \times 0.650}{0.800 - 0.650} = 0.4333\text{ g/L}, \qquad S^*_{C2}(0.650) = \frac{0.150 \times 0.650}{1.000 - 0.650} = 0.2786\text{ g/L},$$
   separating the two models by $\Delta S^* = 0.1548\text{ g/L}$ ($55.6\%$ relative divergence), cleanly breaking the degeneracy.

## 3. Model Assumptions and Scope Boundaries

Linearized Lineweaver-Burk ($1/D$ vs. $1/S^*$) plots amplify measurement noise at low $S^*$, so nonlinear regression across well-spaced dilution rates is preferred in practice. All identifiability discussions are mathematical analyses of synthetic models; they provide no clinical diagnostic validation, regulatory approval, patient dosing guidance, or wet-lab experimental protocol.
