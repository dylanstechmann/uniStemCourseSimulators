# Doubling-Time Kinetics, Split-Ratio Seeding Balances, and Cumulative PDL Ledgers

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no line-specific protocol or institutional passaging authorization.

## 1. Exponential Proliferation and Lag-Phase Correction

During balanced exponential growth without substrate depletion or contact inhibition, total viable cell count $N(t)$ grows proportionally to present biomass at constant specific growth rate $\mu$:

$$\frac{dN}{dt} = \mu\,N(t) \implies N(t) = N_0\,e^{\mu(t - t_{\text{lag}})} \quad (t \ge t_{\text{lag}}),$$

where $t_{\text{lag}}$ accounts for post-harvest attachment and metabolic recovery before exponential division resumes. Solving for $\mu$ and the population doubling time $t_d = \ln(2)/\mu$ yields

$$\mu = \frac{\ln(N_f / N_0)}{t - t_{\text{lag}}}, \qquad t_d = \frac{t - t_{\text{lag}}}{\log_2(N_f / N_0)}.$$

Ignoring a non-zero lag duration inflates the apparent doubling time ($t_{\text{total}}/\Delta\text{PDL} > t_d$) and obscures whether slowed net output stems from prolonged attachment delay or intrinsically slower cell-cycle progression.

## 2. Population Doubling Level vs. Passage Number

Subculture passage number $P$ increments by $1$ at every split regardless of harvest yield, making $P$ an operational counter rather than a cellular-age metric. By contrast, cumulative Population Doubling Level ($\text{PDL}$) tracks net doublings accumulated from viable cell counts:

$$\Delta\text{PDL} = \log_2\!\left(\frac{N_f}{N_0}\right) = \frac{\ln(N_f / N_0)}{\ln 2}, \qquad \text{PDL}_{k+1} = \text{PDL}_k + \Delta\text{PDL}.$$

A culture harvested at $1:4$ yield ($\Delta\text{PDL} = 2$) versus $1:16$ yield ($\Delta\text{PDL} = 4$) experiences the same $+1$ passage increment yet twice as many net cell divisions, underscoring why genomic-drift and replicative-senescence comparisons rely on $\text{PDL}$ rather than $P$ alone.

## 3. Split-Ratio Conservation and Seeding Volume Planning

When harvested cells are resuspended in volume $V_{\text{susp}}$ at viable concentration $C_{\text{harvest}} = N_f / V_{\text{susp}}$ and a fraction $V_{\text{seed}}$ is transferred into new vessels, the volumetric split ratio $S$ equals

$$S = \frac{V_{\text{susp}}}{V_{\text{seed}}} = \frac{N_f}{N_{0,\text{next}}}.$$

In quantitative culture planning, seeding is anchored to target surface density $\rho_{\text{seed}}$ ($\text{cells/cm}^2$) across $m$ destination wells of area $A_{\text{well}}$ each rather than arbitrary split fractions:

$$V_{\text{seed,tot}} = \frac{\rho_{\text{seed}}\,A_{\text{well}}\,m}{C_{\text{harvest}}}.$$

Note that true growth balances count only viable attached cells; if plating efficiency $\eta_{\text{attach}} < 1$, effective initial exponential biomass is $\eta_{\text{attach}} N_0$, which shifts apparent $\Delta\text{PDL}$ downward if dead or unattached cells are mistakenly included in $N_0$.

## 4. Worked Example: Lag-Corrected Kinetics and Well Seeding

Suppose a synthetic culture seeded at $N_0 = 2.00 \times 10^5$ viable cells reaches $N_f = 1.60 \times 10^6$ cells at $t = 78.0\text{ h}$ following a $t_{\text{lag}} = 12.0\text{ h}$ attachment phase:
1. **Net doublings:** $\Delta\text{PDL} = \log_2(1.60 \times 10^6 / 2.00 \times 10^5) = \log_2(8) = 3.00$.
2. **Lag-corrected doubling time and growth rate:** $t_d = (78.0 - 12.0)/3.00 = 22.0\text{ h}$, and $\mu = \ln(2)/22.0 = 0.03151\text{ h}^{-1}$. (Omitting the lag correction would falsely report $78.0/3.00 = 26.0\text{ h}$.)
3. **Seeding volume:** To seed $m = 6$ wells ($A_{\text{well}} = 9.60\text{ cm}^2$) at $\rho_{\text{seed}} = 2.50 \times 10^4\text{ cells/cm}^2$ from $C_{\text{harvest}} = 1.20 \times 10^6\text{ cells/mL}$, total cells needed equal $1.44 \times 10^6$, giving $V_{\text{seed,tot}} = 1.20\text{ mL}$.

## 5. Model Assumptions and Scope Boundaries

Exponential growth breaks down once nutrient depletion, lactate accumulation, or contact inhibition limits proliferation, or when single-cell dissociation induces significant apoptosis. Split-ratio conservation assumes uniform mixing prior to aliquoting. All examples are synthetic conceptual exercises.
