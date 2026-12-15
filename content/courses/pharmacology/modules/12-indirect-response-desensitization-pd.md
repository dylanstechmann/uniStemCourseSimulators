# Indirect-Response Turnover PD ($k_{\text{in}}/k_{\text{out}}$) and Receptor Desensitization

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Physiological Turnover and the Four Indirect-Response Models

Direct-effect Hill models assume instantaneous equilibrium between concentration $C(t)$ and response $R(t)$. In many biological systems, however, concentration alters the production ($k_{\text{in}}$) or loss ($k_{\text{out}}$) rate of an endogenous response variable $R(t)$ whose baseline is $R_0 = k_{\text{in}} / k_{\text{out}}$. Dayneka, Garg, and Jusko classified four canonical indirect-response ODEs:

$$\frac{dR}{dt} = k_{\text{in}}\,H_1(C) - k_{\text{out}}\,H_2(C)\,R,$$

where:
- **Model I (inhibition of $k_{\text{in}}$):** $H_1(C) = 1 - \frac{I_{\max} C}{\text{IC}_{50} + C}$, $H_2 = 1$, giving $R_{\text{ss}} = R_0\left(1 - \frac{I_{\max} C}{\text{IC}_{50} + C}\right)$.
- **Model II (inhibition of $k_{\text{out}}$):** $H_1 = 1$, $H_2(C) = 1 - \frac{I_{\max} C}{\text{IC}_{50} + C}$, raising $R_{\text{ss}} = \frac{R_0}{1 - I_{\max} C/(\text{IC}_{50}+C)}$.
- **Model III (stimulation of $k_{\text{in}}$):** $H_1(C) = 1 + \frac{S_{\max} C}{\text{SC}_{50} + C}$, $H_2 = 1$, raising $R_{\text{ss}} = R_0\left(1 + \frac{S_{\max} C}{\text{SC}_{50} + C}\right)$.
- **Model IV (stimulation of $k_{\text{out}}$):** $H_1 = 1$, $H_2(C) = 1 + \frac{S_{\max} C}{\text{SC}_{50} + C}$, lowering $R_{\text{ss}} = \frac{R_0}{1 + S_{\max} C/(\text{SC}_{50}+C)}$.

Because $R(t)$ responds on the timescale $1/k_{\text{out}}$, peak response lags behind peak concentration $C(t)$, producing a **counter-clockwise hysteresis loop** when plotting $R(t)$ versus $C(t)$ over a transient pulse.

## 2. Two-State Receptor Desensitization Kinetics

Conversely, sustained agonist occupancy $\theta$ often drives **clockwise hysteresis** via receptor desensitization (transition from active state $R_A$ to refractory state $R_D$ at rate $k_{\text{des}} \theta$, with resensitization $k_{\text{res}}$):

$$\frac{dR_A}{dt} = -k_{\text{des}}\,\theta\,R_A + k_{\text{res}}(R_T - R_A) \implies f_{A,\text{ss}} = \frac{R_{A,\text{ss}}}{R_T} = \frac{k_{\text{res}}}{k_{\text{res}} + k_{\text{des}}\,\theta}.$$

At constant agonist occupancy, active receptor pool decays exponentially with effective rate $k_{\text{eff}} = k_{\text{res}} + k_{\text{des}}\theta$ toward $f_{A,\text{ss}}$.

## 3. Worked Example: Turnover Perturbation and Desensitization Balance

Consider a synthetic turnover variable with $k_{\text{in}} = 18.0\text{ units/h}$ and $k_{\text{out}} = 0.45\text{ h}^{-1}$, establishing baseline $R_0 = 18.0/0.45 = 40.0$ units. Under Model I ($I_{\max} = 0.75, \text{IC}_{50} = 15.0\text{ nM}$) at constant $C = 30.0\text{ nM}$:

$$R_{\text{ss,I}} = 40.0\left(1 - 0.75\,\frac{30.0}{15.0 + 30.0}\right) = 40.0(1 - 0.50) = 20.0\text{ units}.$$

Under Model IV ($S_{\max} = 2.0, \text{SC}_{50} = 15.0\text{ nM}$) at $C = 30.0\text{ nM}$, $H_2 = 1 + 2.0(2/3) = 7/3$, giving $R_{\text{ss,IV}} = 40.0/(7/3) = 17.14$ units. Separately, a receptor with $k_{\text{des}} = 0.16\text{ min}^{-1}$ and $k_{\text{res}} = 0.040\text{ min}^{-1}$ held at $\theta = 0.75$ equilibrates to $f_{A,\text{ss}} = 0.040 / (0.040 + 0.16(0.75)) = 0.25$.

## 4. Model Assumptions and Scope Boundaries

Turnover ODEs assume constant basal $k_{\text{in}}, k_{\text{out}}$ without homeostatic rebound feedback or precursor depletion; two-state desensitization neglects irreversible receptor degradation. All models remain abstract dynamical benchmarks with no clinical regimen implications.
