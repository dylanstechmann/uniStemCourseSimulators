# Separation concepts and recovery–purity–energy trade-offs

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional species $A$, $B$, and $S$ with no column rating, membrane specification, or plant operating claims.

## 1. Equilibrium-Stage versus Rate-Based Paradigms and Five Families

Separation units partition components across outlets by exploiting volatility, solubility, immiscible liquid partitioning, membrane permeance, or solid-surface uptake. **Equilibrium-stage models** treat each contact stage as reaching phase equilibrium (with optional stage efficiency), whereas **rate-based models** integrate interfacial fluxes driven by concentration or chemical-potential gradients across finite transfer area. Five families span these mechanisms: **distillation** (vapor–liquid volatility with reboiler/condenser duty), **absorption/stripping** (gas–liquid solubility), **liquid–liquid extraction** (immiscible raffinate $F$ and solvent $S$), **membranes** (pressure- or concentration-driven barrier permeation), and **adsorption** (reversible porous uptake combining isotherm capacity and breakthrough kinetics).

Separators never create mass, and **recovery** must never be confused with **purity**. If $100\text{ kg/h}$ of $A$ enters a fictional separator and $80\text{ kg/h}$ of $A$ reports to a product stream also containing $15\text{ kg/h}$ $B$ and $5\text{ kg/h}$ $S$, then $A$ recovery is $80/100 = 80\%$ and product $A$ purity is $80/(80 + 15 + 5) = 80\%$—a coincidence that disappears whenever co-recovered impurities shift total product flow.

## 2. First-Principles Derivation

### A. Single-Stage, Cross-Current, and Counter-Current Extraction Cascades

Consider dilute, immiscible liquid–liquid extraction of solute $A$ from feed raffinate flow $F$ (inlet concentration $C_0$) into pure fresh solvent of total flow $S_{\text{tot}}$ ($C_{S,0} = 0$) with constant equilibrium partition ratio $K = C_E / C_R$. Define the overall **solvent-to-feed ratio** $R_{\text{tot}} = S_{\text{tot}} / F$ and **extraction factor** $E = K R_{\text{tot}}$.

For a **single equilibrium stage** ($N = 1$), solute conservation $F C_0 = F C_1 + S_{\text{tot}} C_{E,1}$ with $C_{E,1} = K C_1$ yields:

$$\frac{C_1}{C_0} = \frac{1}{1 + K R_{\text{tot}}} = \frac{1}{1 + E}, \qquad f_{\text{ext},1} = 1 - \frac{C_1}{C_0} = \frac{E}{1 + E}.$$

Now split the **exact same total solvent** $S_{\text{tot}}$ equally across $N$ **cross-current stages** (each receiving fresh solvent flow $S_{\text{stage}} = S_{\text{tot}}/N$, so per-stage extraction factor is $E_s = E / N = K R_{\text{tot}} / N$). Each stage attenuates raffinate concentration by $(1 + E/N)^{-1}$, so cascading $N$ stages produces the exact **cross-current extraction law**:

$$\frac{C_N}{C_0} = \frac{1}{\left(1 + \frac{E}{N}\right)^N} = \frac{1}{\left(1 + \frac{K R_{\text{tot}}}{N}\right)^N}, \qquad f_{\text{ext,cross}} = 1 - \left(1 + \frac{K R_{\text{tot}}}{N}\right)^{-N}.$$

Taking $N \to \infty$ proves that infinitely fine cross-current solvent splitting is strictly capped at the differential limit $f_{\text{ext,cross}} \to 1 - e^{-E}$.

By contrast, routing the same solvent $S_{\text{tot}}$ **counter-currently** against the raffinate across $N$ equilibrium stages (using the telescoping stage difference balance derived formally in Module 11) yields the Kremser counter-current recovery:

$$f_{\text{ext,cc}} = \frac{E^{N + 1} - E}{E^{N + 1} - 1} \quad (E \ne 1), \qquad f_{\text{ext,cc}} = \frac{N}{N + 1} \quad (E = 1).$$

For every $N \ge 2$ and $E > 0$, counter-current recovery strictly exceeds equal-solvent cross-current recovery, which in turn strictly exceeds single-stage recovery:

$$f_{\text{ext,1}} < f_{\text{ext,cross}}(N) < f_{\text{ext,cc}}(N).$$

### B. Membrane Permeation: Selectivity Limit versus Pressure-Ratio Limit

Consider a steady binary gas or vapor membrane separating feed at pressure $P_f$ (mole fraction $x_A$) from permeate at pressure $P_p < P_f$ (mole fraction $y_A$). Under constant species permeances $\mathcal{P}_A, \mathcal{P}_B$ with ideal selectivity $\alpha_{AB}^* = \mathcal{P}_A / \mathcal{P}_B > 1$ and feed-to-permeate pressure ratio $\pi_r = P_f / P_p > 1$, the molar fluxes obey $J_A = \mathcal{P}_A (P_f x_A - P_p y_A)$ and $J_B = \mathcal{P}_B (P_f(1 - x_A) - P_p(1 - y_A))$. At local cross-flow permeate composition $y_A / (1 - y_A) = J_A / J_B$:

$$\frac{y_A}{1 - y_A} = \alpha_{AB}^*\,\frac{\pi_r x_A - y_A}{\pi_r(1 - x_A) - (1 - y_A)}.$$

Two asymptotic bounds govern enrichment cleanly:
- **Selectivity-limited regime ($\pi_r \gg \alpha_{AB}^*$):** $y_A/(1 - y_A) \approx \alpha_{AB}^*\,x_A/(1 - x_A)$ (enrichment tracks membrane selectivity).
- **Pressure-ratio-limited regime ($\alpha_{AB}^* \gg \pi_r$):** positive flux $J_A > 0$ requires $P_p y_A < P_f x_A$, imposing the hard ceiling

$$y_A \le \min(1,\,\pi_r\,x_A).$$

Thus, even an infinitely selective membrane ($\alpha_{AB}^* \to \infty$) cannot enrich a dilute feed beyond $\pi_r x_A$ without raising feed compression or lowering permeate pressure. Furthermore, increasing **stage cut** $\theta = F_p / F_f$ raises $A$ recovery while depleting retentate $x_A$ and pulling permeate purity $y_A$ downward—an intrinsic recovery–purity trade-off.

### C. Thermodynamic Minimum Work of Separation (Second-Law Energy Floor)

Any isothermal, isobaric separation of an ideal multicomponent feed ($\dot{n}_F$, mole fractions $z_i$) into two product streams ($\dot{n}_D, x_{i,D}$ and $\dot{n}_B, x_{i,B}$) lowers total mixture entropy relative to the mixed feed. Because reversible isothermal work equals the Gibbs energy increase $\Delta \dot{G} = -T\,\Delta\dot{S}_{\text{mix}}$, the absolute **minimum separation work** is:

$$\dot{W}_{\min} = R_g T\left(\dot{n}_D\sum_{i=1}^{C} x_{i,D}\ln x_{i,D} + \dot{n}_B\sum_{i=1}^{C} x_{i,B}\ln x_{i,B} - \dot{n}_F\sum_{i=1}^{C} z_i\ln z_i\right) > 0.$$

For a complete split into pure components ($x_{i,D}, x_{i,B} \in \{0, 1\}$, so $x\ln x = 0$), this simplifies to the fundamental entropy-of-mixing floor:

$$\dot{W}_{\min,\text{pure}} = -R_g T\,\dot{n}_F\sum_{i=1}^{C} z_i\ln z_i.$$

When the feed is very dilute ($z_A \ll 1$), the minimum work **per mole of recovered solute $A$** diverges logarithmically as $w_{\min,A} = \dot{W}_{\min,\text{pure}} / (\dot{n}_F z_A) \approx R_g T\left(1 - \ln z_A\right)$, explaining from first principles why ultra-dilute recovery demands disproportionately higher energy per kilogram of product.

## 3. Quantitative Scaling and Regime Comparison

| Separation Mechanism / Configuration | Controlling Dimensionless Group | Analytic Recovery / Enrichment Limit | Energy / Resource Trade-Off | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Single-stage extraction | $E = K R_{\text{tot}}$ | $f_{\text{ext},1} = \frac{E}{1 + E}$ | Low capital; poor extraction unless $E \gg 1$ | Extrapolating dilute constant $K$ to concentrated feeds |
| $N$-stage cross-current extraction | $E_s = \frac{K R_{\text{tot}}}{N}$, $N$ | $f_{\text{ext,cross}} = 1 - \left(1 + \frac{E}{N}\right)^{-N} < 1 - e^{-E}$ | Better use of solvent; produces diluted combined extract | Applying single-stage $E/(1+E)$ instead of multi-stage product |
| $N$-stage counter-current cascade | $E = K R_{\text{tot}}$, $N$ | $f_{\text{ext,cc}} = \frac{E^{N+1} - E}{E^{N+1} - 1}$ | Highest recovery & concentrated extract; needs $E > 1$ for $f \to 1$ | Ignoring $E < 1$ asymptotic ceiling $f_{\max} = E$ |
| Gas/vapor membrane | $\alpha_{AB}^* = \mathcal{P}_A/\mathcal{P}_B$, $\pi_r = P_f/P_p$, $\theta$ | $y_A \le \min(1, \pi_r x_A)$ | High $\theta$ boosts recovery but lowers permeate purity | Expecting high $\alpha_{AB}^*$ to overcome low pressure ratio $\pi_r$ |
| Ideal thermodynamic bound | Feed dilution $z_A$, $T$ | $w_{\min,A} \approx R_g T(1 - \ln z_A)$ | Energy per mole recovered grows as $z_A \to 0$ | Confusing reversible $\dot{W}_{\min}$ with real thermal reboiler duty |

## 4. Worked Examples

### Example A: Single-Stage versus Equal-Solvent Cross-Current Extraction

Consider a synthetic dilute feed carrying generic solute $A$ contacted with total solvent-to-feed ratio $R_{\text{tot}} = 2.0$ at declared partition constant $K = 3.0$ (so total extraction factor $E = K R_{\text{tot}} = 6.0$):
- **Single stage ($N = 1$):**
  $$f_{\text{ext},1} = \frac{6.0}{1 + 6.0} = \frac{6}{7} \approx 85.7142857\%,$$
  leaving $1/7 \approx 14.2857\%$ in the raffinate.
- **Three equal-solvent cross-current stages ($N = 3$, per-stage $E_s = 6.0/3 = 2.0$):**
  $$f_{\text{ext,cross}} = \left[1 - \frac{1}{(1 + 2.0)^3}\right] \times 100 = \left(1 - \frac{1}{27}\right) \times 100 = \frac{26}{27} \times 100 \approx 96.2963\%.$$

Without adding a single drop of extra solvent, dividing the same $R_{\text{tot}} = 2.0$ across three fresh cross-current stages cuts unrecovered $A$ loss nearly fourfold—from $14.29\%$ down to $3.70\%$. (For comparison, a three-stage counter-current cascade at $E = 6.0$ would reach $(6^4 - 6)/(6^4 - 1) = 99.54\%$.)

### Example B: Combined Reactor–Separator Yield Compatibility

If a synthetic reactor forms $42\text{ kg/h}$ of $B$ and a downstream separator declares recovery fraction $0.90$, recovered $B$ is $42 \times 0.90 = 37.8\text{ kg/h}$. Multiplying reactor yield by separator recovery is valid only when both share compatible species and total-flow bases and when recovery is actually known—an unknown recovery must stay blank rather than copied from another scenario.

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Ideal separation models fail under five physical confounders:
1. **Partial solvent miscibility and concentrated nonlinearity:** Real liquid–liquid tie lines curve and solvent enters the raffinate when solute mass fraction rises, invalidating constant-$F$, constant-$S$, constant-$K$ algebra.
2. **Concentration polarization and fouling in membranes:** Boundary-layer accumulation of rejected species reduces effective driving force and lowers apparent selectivity below intrinsic $\alpha_{AB}^*$.
3. **Mass-transfer and hydrodynamic stage inefficiency:** Weeping, entrainment, channeling, and finite residence time drop Murphree stage efficiency well below $100\%$.
4. **Second-law Carnot penalty on thermally driven separations:** Distillation consumes thermal energy $\dot{Q}_{\text{reb}}$ at $T_{\text{reb}}$ and rejects heat at $T_{\text{cond}}$, so actual thermal duty exceeds $\dot{W}_{\min}$ by both the Carnot factor $(1 - T_{\text{cond}}/T_{\text{reb}})^{-1}$ and column irreversibilities.
5. **Adsorption cyclic history and competitive co-adsorption:** Single-component equilibrium isotherms omit mass-transfer zone broadening, competitive displacement, and thermal regeneration swings.

This original reading is part of an explicitly partial university-level survey. It is unreviewed and formative-only. Every process, stream, property and observation is synthetic and fictional; generic labels A, B and S do not identify real chemicals. Worked precision supports reproducible arithmetic, not measurement accuracy. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied. Qualified scientific, engineering, safety and instructional review remains unresolved.
