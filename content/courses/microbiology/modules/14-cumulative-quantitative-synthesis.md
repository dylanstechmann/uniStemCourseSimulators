# Cumulative Quantitative Synthesis: Multi-Scale Physical Limits in Microbial Systems

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. End-to-End Conservation and Scaling Audit

Quantitative microbiology links molecular energetics, cellular geometry, population kinetics, viral statistics, and ecological transport through shared conservation laws:
- **Thermodynamic ceiling:** Electron transfer $\Delta G'^\circ = -n F \Delta E'^\circ$ bounds ATP generation, which in turn constrains true biosynthetic yield $Y_{X/S}^{\text{true}}$ and nitrogenase ATP expenditure ($16\text{ ATP}/\text{N}_2$).
- **Mass and rate coupling:** At chemostat steady state, hydraulic dilution $D$ dictates $\mu(S^*) = D$, fixing effluent substrate $S^* = K_s D / (\mu_{\max} - D)$, biomass $X^* = Y_{X/S}(S_{\text{in}} - S^*)$, and volumetric productivity $P_X = D X^*$.
- **Inactivation and stochastic limits:** Thermal $Z$-value scaling compresses $D_T$ exponentially with temperature, while Poisson MOI $P(k \ge 1) = 1 - e^{-m}$ bounds stochastic viral infection fractions.
- **Transport vs. reaction:** Diffusive scaling $A/V$ governs single-cell nutrient uptake just as biofilm Thiele balance $L_{\text{crit}} = \sqrt{2 D_e S_0 / (q_{\max} X_f)}$ bounds aerobic penetration into dense aggregates.

## 2. Limiting Asymptotic Checks

Every coupled model can be sanity-checked against four exact physical asymptotes:
1. **Low-dilution limit ($D \to 0$):** $S^* \to 0$ in a maintenance-free Monod chemostat, whereas Pirt maintenance ($m_S > 0$) drives observed yield $Y_{X/S}^{\text{obs}} \to 0$.
2. **Washout approach ($D \to D_c$):** $S^* \to S_{\text{in}}$ and $X^* \to 0$, collapsing volumetric productivity $P_X \to 0$.
3. **High-MOI saturation ($m \gg 1$):** Uninfected fraction $e^{-m} \to 0$ while multiply infected fraction $1 - e^{-m}(1 + m) \to 1$.
4. **Reference-temperature thermal limit ($T \to T_{\text{ref}}$):** $10^{(T_{\text{ref}} - T)/Z} \to 1$, recovering $D_T = D_{\text{ref}}$.

## 3. Worked Example: Integrated Multi-Domain Audit

Evaluate a synthetic bioprocess unit with $\Delta E'^\circ = +0.760\text{ V}$ ($n = 2$), chemostat parameters ($\mu_{\max} = 0.800\text{ h}^{-1}, K_s = 0.120\text{ g/L}, S_{\text{in}} = 10.0\text{ g/L}, Y_{X/S} = 0.450\text{ g/g}, D = 0.400\text{ h}^{-1}$), thermal inactivation ($D_{121.1} = 1.60\text{ min}, Z = 10.0\,^\circ\text{C}, T = 131.1\,^\circ\text{C}, t_{\text{hold}} = 2.40\text{ min}$), and phage contamination ($\text{MOI} = 0.040$):

1. **Thermodynamic drive:** $\Delta G'^\circ = -2(96.485)(0.760) = -146.66\text{ kJ/mol}$.
2. **Chemostat steady state:** $S^* = \frac{0.120 \times 0.400}{0.400} = 0.120\text{ g/L}$, $X^* = 0.450(9.880) = 4.446\text{ g/L}$, $P_X = 1.778\text{ g/(L}\cdot\text{h)}$.
3. **Thermal reduction and phage infection:** $D_{131.1} = 1.60 \times 10^{-1} = 0.160\text{ min}$, $L_{\text{red}} = 2.40/0.160 = 15.0$ decades; $P_{\text{inf}} = 1 - e^{-0.040} = 0.03921$.

## 4. Model Assumptions and Scope Boundaries

Chaining simplified steady-state equations neglects transient lag/shift dynamics, stochastic copy-number noise, and metabolic cross-talk. All calculations are synthetic pedagogical exercises with no clinical treatment, regulatory submission, or wet-lab pathogen-culturing utility.
