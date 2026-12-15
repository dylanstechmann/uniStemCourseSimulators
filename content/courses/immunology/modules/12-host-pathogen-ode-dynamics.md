# Quantitative Host-Pathogen ODE Dynamics: Clearance Thresholds and Within-Host $R_0$

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Coupled Target-Cell and Immune-Effector Differential Equations

Dynamic host-pathogen interactions couple resource limitation (depletion of susceptible target cells $T$) with active immune clearance by innate/adaptive effectors $E$. A canonical within-host ODE system tracks uninfected susceptible targets $T(t)$, productively infected cells $I(t)$, free pathogen load $V(t)$, and effective immune pressure $E(t)$:

$$\frac{dT}{dt} = -\beta T V, \qquad \frac{dI}{dt} = \beta T V - (\delta + k_E E) I, \qquad \frac{dV}{dt} = p I - c V,$$

where $\beta$ is infectivity rate, $\delta$ is baseline infected-cell death rate, $k_E$ is per-effector clearance rate, $p$ is pathogen production rate per infected cell, and $c$ is free-pathogen clearance rate (including antibody neutralization and mucociliary/splenic washout).

Before target depletion occurs ($T \approx T_0$) and during an initial window where effector density $E \approx E_0$ is fixed or slowly varying, linearizing around the pathogen-free equilibrium $(T_0, 0, 0)$ yields the **within-host basic reproduction number** $R_0$ (and effective reproduction number $R_{\text{eff}}$ at effector level $E$):

$$R_{\text{eff}}(E) = \frac{\beta T_0 p}{c (\delta + k_E E)}.$$

Each infected cell survives an average duration $1/(\delta + k_E E)$, sheds $p / (\delta + k_E E)$ virions, each of which survives duration $1/c$ and infects $\beta T_0$ target cells per unit time. Pathogen expansion requires $R_{\text{eff}} > 1$.

## 2. Critical Effector Threshold ($E_{\text{crit}}$) and Exponential Growth/Decay

Setting $R_{\text{eff}}(E_{\text{crit}}) = 1$ isolates the minimum immune effector density required to suppress exponential pathogen growth:

$$E_{\text{crit}} = \frac{1}{k_E} \left(\frac{\beta T_0 p}{c} - \delta\right).$$

Notice that if $\frac{\beta T_0 p}{c} \le \delta$, even $E = 0$ gives $R_0 \le 1$ (intrinsically abortive infection). Whenever $R_0 > 1$, maintaining $E > E_{\text{crit}}$ forces $R_{\text{eff}} < 1$. In a simplified single-population logistic or linear pathogen balance $\frac{dP}{dt} = (r - k_E E) P$, net exponential growth rate is $\lambda_{\text{net}} = r - k_E E$ with clearing threshold $E_{\text{crit}} = r / k_E$, directly analogous to the full target-cell threshold when $c \gg \delta$.

## 3. Quasi-Steady-State Pathogen Scaling and Antibody Neutralization

Because free virions often turn over much faster than infected cells ($c \gg \delta$), $dV/dt \approx 0$ yields the quasi-steady relation $V(t) \approx (p/c) I(t)$. Substituting into $dI/dt$ collapses early dynamics to:

$$\frac{dI}{dt} \approx \left[\frac{\beta T_0 p}{c} - (\delta + k_E E)\right] I = (\delta + k_E E)\left(R_{\text{eff}} - 1\right) I.$$

Neutralizing antibodies reduce infectivity $\beta \to \beta (1 - \theta_{\text{Ab}})$ or raise free clearance $c \to c + k_{\text{neut}}[\text{Ab}]$, demonstrating mathematically how humoral neutralization and cellular CTL killing multiply together in the denominator and numerator of $R_{\text{eff}}$.

## 4. Worked Example: Synthetic Host-Pathogen System `SynthHost-12`

Consider a synthetic within-host model `SynthHost-12` with combined infectivity-production ratio $\frac{\beta T_0 p}{c} = 2.80\text{ day}^{-1}$, baseline infected-cell death $\delta = 0.40\text{ day}^{-1}$, and effector killing rate $k_E = 0.040\text{ (cell}\cdot\text{day)}^{-1}$.

1. **Basal reproduction number ($E_0 = 0$):**
   $$R_0 = \frac{2.80}{0.40} = 7.00.$$
2. **Critical effector threshold:**
   $$E_{\text{crit}} = \frac{2.80 - 0.40}{0.040} = \frac{2.40}{0.040} = 60.0\text{ cells}.$$
3. **Effective reproduction number with $E = 80.0$ effectors:**
   $$R_{\text{eff}}(80) = \frac{2.80}{0.40 + 0.040 \times 80.0} = \frac{2.80}{0.40 + 3.20} = \frac{2.80}{3.60} = 0.7778 < 1,$$
   yielding safety margin $E / E_{\text{crit}} = 80.0 / 60.0 = 1.333$.
4. **Effect of 50% neutralizing-antibody reduction in $\beta$:** If neutralization halves $\beta T_0 p / c$ from $2.80$ to $1.40\text{ day}^{-1}$, the required cellular effector threshold drops sharply from $60.0$ cells down to $(1.40 - 0.40)/0.040 = 25.0$ cells.

## 5. Model Assumptions and Non-Operational Boundaries

Target-cell-limited ODEs omit spatial tissue heterogeneity, eclipse-phase delays between entry and budding, effector proliferation lag, and innate interferon protection of bystander cells. All parameters (`SynthHost-12`) are synthetic teaching values; this reading supplies no clinical viral-load prognostics, vaccine efficacy predictions, or human dosing calculations.
