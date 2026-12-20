# Indirect-Response Turnover PD ($k_{\text{in}}/k_{\text{out}}$) and Receptor Desensitization

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Physiological Turnover Dynamics Beyond Direct-Effect Hill Curves

Direct-effect pharmacodynamic models ($E(t) = f(C(t))$) force peak response to coincide instantaneously with peak concentration, collapsing concentration–effect trajectories onto a single curve with zero time lag. In real biological signaling networks, however, concentrations frequently act indirectly by modulating the production rate ($k_{\text{in}}$) or dissipation rate ($k_{\text{out}}$) of an endogenous biomarker or mediator $R(t)$, or by driving adaptive receptor desensitization over sustained exposure. Both mechanisms open closed **hysteresis loops** in the $(C(t), R(t))$ phase plane—yet with opposite circulation directions and distinct relaxation timescales.

## 2. First-Principles Derivation: Indirect-Response Turnover, Hysteresis Directionality, and Two-State Adaptation

### 2.1 The Jusko–Dayneka Indirect-Response Turnover ODE and Step-Input Solutions

Let endogenous response variable $R(t)$ be synthesized at basal zero-order rate $k_{\text{in}}$ and eliminated at basal first-order rate constant $k_{\text{out}}$. Prior to perturbation ($C = 0$), baseline steady state satisfies $dR/dt = k_{\text{in}} - k_{\text{out}} R_0 = 0$, fixing $R_0 = k_{\text{in}} / k_{\text{out}}$. Dayneka, Garg, and Jusko (1993) unified all four indirect-response (IDR) pharmacodynamic mechanisms into a single differential equation:

$$\frac{dR}{dt} = k_{\text{in}}\,H_1(C) - k_{\text{out}}\,H_2(C)\,R,$$

where each model activates one Hill modulation function while keeping the other equal to unity:
- **Model I (inhibition of $k_{\text{in}}$):** $H_1(C) = 1 - \frac{I_{\max} C}{\text{IC}_{50} + C}$, $H_2 = 1$ ($0 < I_{\max} \le 1$).
- **Model II (inhibition of $k_{\text{out}}$):** $H_1 = 1$, $H_2(C) = 1 - \frac{I_{\max} C}{\text{IC}_{50} + C}$ ($0 < I_{\max} < 1$ for finite steady state).
- **Model III (stimulation of $k_{\text{in}}$):** $H_1(C) = 1 + \frac{S_{\max} C}{\text{SC}_{50} + C}$, $H_2 = 1$ ($S_{\max} > 0$).
- **Model IV (stimulation of $k_{\text{out}}$):** $H_1 = 1$, $H_2(C) = 1 + \frac{S_{\max} C}{\text{SC}_{50} + C}$ ($S_{\max} > 0$).

To expose the exact kinetic asymmetry across Models I–IV, solve the ODE analytically for a **constant concentration step** $C(t) = C$ switched on at $t = 0$ from baseline $R(0) = R_0$. Because $H_1(C)$ and $H_2(C)$ are constant for $t > 0$, the ODE is linear with constant effective relaxation rate $k_{\text{eff}} = k_{\text{out}} H_2(C)$ and new steady state $R_{\text{ss}} = \frac{k_{\text{in}} H_1(C)}{k_{\text{out}} H_2(C)} = R_0\,\frac{H_1(C)}{H_2(C)}$. Multiplying by integrating factor $e^{k_{\text{eff}} t}$ and integrating from $R(0) = R_0$ yields:

$$R(t) = R_{\text{ss}} + \left(R_0 - R_{\text{ss}}\right)e^{-k_{\text{out}} H_2(C)\,t}.$$

Inspecting the exponent $k_{\text{eff}} = k_{\text{out}} H_2(C)$ reveals a powerful structural diagnostic separating models that move $R$ in the *same* direction:
1. **Models I & III ($H_2 = 1$):** $R_{\text{ss}} = R_0 H_1(C)$ and $k_{\text{eff}} = k_{\text{out}}$ strictly independent of $C$. Raising concentration changes response amplitude without changing the equilibration half-time $t_{1/2,\text{eff}} = \ln(2)/k_{\text{out}}$.
2. **Model II ($H_2 < 1$, elevates $R$):** $R_{\text{ss}} = R_0 / H_2(C) > R_0$, while $k_{\text{eff}} = k_{\text{out}} H_2(C) < k_{\text{out}}$ **slows down** approach to steady state as $C$ rises! Thus Models II and III both raise $R$, but Model II delays peak onset dramatically at high $C$ whereas Model III preserves constant turnover rate $k_{\text{out}}$.
3. **Model IV ($H_2 > 1$, depresses $R$):** $R_{\text{ss}} = R_0 / H_2(C) < R_0$, while $k_{\text{eff}} = k_{\text{out}} H_2(C) > k_{\text{out}}$ **accelerates** approach to the new steady state as $C$ rises! Thus Models I and IV both lower $R$, but Model IV reaches its trough strictly faster at higher $C$ while Model I relaxes at fixed $k_{\text{out}}$.

### 2.2 Hysteresis Loop Directionality Proof

Consider a transient concentration pulse $C(t)$ that rises from $0$ to a peak $C_{\max}$ at $t_p$ and decays back to $0$ as $t \to \infty$, while an observed pharmacological effect magnitude $E(t)$ (e.g., $E = R - R_0$ for stimulatory Models II/III, or inhibition magnitude $E = R_0 - R$ for Models I/IV) starts and ends at $0$. In the $(C, E)$ plane, the closed trajectory encloses a signed geometric area given by Green's theorem:

$$\mathcal{A}_{\text{loop}} = \oint E\,dC = \int_0^\infty E(t)\,\frac{dC}{dt}\,dt = -\int_0^\infty C(t)\,\frac{dE}{dt}\,dt,$$

where the last equality follows from integration by parts using $C(0)E(0) = C(\infty)E(\infty) = 0$.
- **Indirect-response turnover lag (counter-clockwise hysteresis in $E$ vs. $C$):** At $t = t_p$ when $C(t)$ peaks ($dC/dt = 0$), $E(t)$ has not yet caught up to its quasi-steady target, so $dE/dt > 0$ persists *after* $t_p$ and $E$ peaks later at $t_{E,\max} > t_p$. Consequently, at every concentration $C \in (0, C_{\max})$, the descending-limb effect exceeds the ascending-limb effect ($E_{\text{desc}}(C) > E_{\text{asc}}(C)$), yielding $\oint E\,dC < 0$—a **counter-clockwise hysteresis loop**. (Note carefully: if one plots raw depressed biomarker $R(t) = R_0 - E(t)$ rather than inhibition magnitude $E(t)$ for Models I/IV, flipping the vertical axis reverses the visual circulation to clockwise even though peak *effect* still lags peak $C$!)
- **Acute tolerance / receptor desensitization (clockwise hysteresis in $E$ vs. $C$):** When sustained agonist exposure progressively inactivates receptors, signaling efficiency is higher on the rising limb (when receptors are fresh) than on the falling limb (when receptors are desensitized). Thus $E_{\text{desc}}(C) < E_{\text{asc}}(C)$ at matched concentrations, giving $\oint E\,dC > 0$—a **clockwise hysteresis loop** with peak effect occurring at or *before* peak concentration.

### 2.3 Two-State Receptor Desensitization and Tolerance Adaptation ODE

Model acute receptor tolerance as reversible interconversion between an active signaling state $R_A$ and a refractory desensitized state $R_D$ conserving total receptors $R_T = R_A + R_D$. Agonist occupancy $\theta(C) = C/(K_d + C)$ drives desensitization at first-order rate $k_{\text{des}}\,\theta$, while basal resensitization restores active receptors at rate $k_{\text{res}}$:

$$\frac{dR_A}{dt} = -k_{\text{des}}\,\theta\,R_A + k_{\text{res}}\left(R_T - R_A\right).$$

Dividing through by $R_T$ to define active receptor fraction $f_A(t) = R_A(t)/R_T$ yields the linear adaptation ODE:

$$\frac{df_A}{dt} = k_{\text{res}} - \left(k_{\text{res}} + k_{\text{des}}\,\theta\right) f_A.$$

For constant agonist occupancy $\theta$ applied at $t = 0$ to a fully sensitized pool ($f_A(0) = 1$), integrating directly gives:

$$f_A(t) = f_{A,\text{ss}} + \left(1 - f_{A,\text{ss}}\right)e^{-(k_{\text{res}} + k_{\text{des}}\theta)t}, \qquad f_{A,\text{ss}} = \frac{k_{\text{res}}}{k_{\text{res}} + k_{\text{des}}\,\theta}, \qquad k_{\text{eff,des}} = k_{\text{res}} + k_{\text{des}}\,\theta.$$

Upon agonist washout ($\theta \to 0$), receptors recover along $f_A(t) = 1 - (1 - f_{A,\text{start}})e^{-k_{\text{res}} t}$ at the slower basal rate $k_{\text{res}}$. Comparing the two timescales gives the exact ratio $k_{\text{eff,des}} / k_{\text{res}} = 1 + (k_{\text{des}}/k_{\text{res}})\theta = 1 / f_{A,\text{ss}}$: the deeper the steady-state desensitization ($f_{A,\text{ss}} \ll 1$), the *faster* tolerance develops relative to washout recovery!

## 3. Quantitative Scaling & Regime Comparison

| PD Mechanism | Governing Rate Modulator | Steady-State Target | Step-Input Relaxation Rate $k_{\text{eff}}$ | Hysteresis Loop ($E$ vs. $C$) | Concentration Scaling of Equilibration Speed |
| --- | --- | --- | --- | --- | --- |
| Direct Hill–$E_{\max}$ | None (instantaneous) | $E_0 + E_{\max} C^n/(\text{EC}_{50}^n + C^n)$ | $\infty$ (zero lag) | Collapsed curve (zero area) | Instantaneous at all $C$ |
| IDR Model I (inhibit $k_{\text{in}}$) | $H_1(C) < 1, H_2 = 1$ | $R_0 H_1(C) < R_0$ | $k_{\text{out}}$ (constant) | Counter-clockwise in $|\Delta R|$ | Independent of $C$; fixed $t_{1/2} = \ln(2)/k_{\text{out}}$ |
| IDR Model II (inhibit $k_{\text{out}}$) | $H_1 = 1, H_2(C) < 1$ | $R_0 / H_2(C) > R_0$ | $k_{\text{out}} H_2(C) < k_{\text{out}}$ | Counter-clockwise in $\Delta R$ | Slows progressively as $C$ rises |
| IDR Model III (stimulate $k_{\text{in}}$) | $H_1(C) > 1, H_2 = 1$ | $R_0 H_1(C) > R_0$ | $k_{\text{out}}$ (constant) | Counter-clockwise in $\Delta R$ | Independent of $C$; fixed $t_{1/2} = \ln(2)/k_{\text{out}}$ |
| IDR Model IV (stimulate $k_{\text{out}}$) | $H_1 = 1, H_2(C) > 1$ | $R_0 / H_2(C) < R_0$ | $k_{\text{out}} H_2(C) > k_{\text{out}}$ | Counter-clockwise in $|\Delta R|$ | Accelerates progressively as $C$ rises |
| Two-state desensitization | $k_{\text{des}}\,\theta(C)$ | $f_{A,\text{ss}} = \frac{k_{\text{res}}}{k_{\text{res}} + k_{\text{des}}\theta}$ | $k_{\text{res}} + k_{\text{des}}\theta$ | Clockwise in $E$ vs. $C$ | Onset accelerates with $\theta$; washout fixed at $k_{\text{res}}$ |

## 4. Worked Example: Turnover Asymmetry and Desensitization Relaxation

Consider a synthetic endogenous variable with $k_{\text{in}} = 18.0\text{ units/h}$ and $k_{\text{out}} = 0.45\text{ h}^{-1}$, giving baseline $R_0 = 18.0 / 0.45 = 40.0$ units and basal turnover half-time $t_{1/2,0} = \ln(2)/0.45 = 1.540\text{ h}$.

1. **Model I vs. Model IV step response at constant $C = 30.0\text{ nM}$:**
   - Under **Model I** ($I_{\max} = 0.75, \text{IC}_{50} = 15.0\text{ nM}$), $H_1 = 1 - 0.75(30/45) = 0.50$, yielding $R_{\text{ss,I}} = 40.0(0.50) = 20.0$ units with unchanged relaxation half-time $t_{1/2,\text{eff}} = 1.540\text{ h}$.
   - Under **Model IV** ($S_{\max} = 2.0, \text{SC}_{50} = 15.0\text{ nM}$), $H_2 = 1 + 2.0(30/45) = 7/3 = 2.333$, yielding $R_{\text{ss,IV}} = 40.0/(7/3) = 17.14$ units and accelerated effective rate $k_{\text{eff}} = 0.45(7/3) = 1.05\text{ h}^{-1}$ ($t_{1/2,\text{eff}} = \ln(2)/1.05 = 0.660\text{ h}$, more than twice as fast as Model I!).
2. **Two-state receptor desensitization:** Separately, a receptor with $k_{\text{des}} = 0.16\text{ min}^{-1}$ and $k_{\text{res}} = 0.040\text{ min}^{-1}$ held at constant occupancy $\theta = 0.75$ equilibrates to $f_{A,\text{ss}} = 0.040 / (0.040 + 0.16 \times 0.75) = 0.040 / 0.160 = 0.25$, relaxing four-fold faster during exposure ($k_{\text{eff,des}} = 0.160\text{ min}^{-1}, t_{1/2} = 4.33\text{ min}$) than during agonist washout ($k_{\text{res}} = 0.040\text{ min}^{-1}, t_{1/2} = 17.33\text{ min}$).

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Counter-clockwise hysteresis mimicry (effect-compartment $k_{e0}$ vs. IDR):** Both biophase distribution delay ($k_{e0}$) and physiological turnover ($k_{\text{out}}$) generate counter-clockwise loops; distinguishing them requires testing multiple input mass levels—peak effect time $t_{E,\max}$ is invariant to input mass in a linear $k_{e0}$ link model, whereas $t_{E,\max}$ shifts progressively later with higher input mass in IDR Models I–III!
- **Precursor pool depletion and homeostatic rebound:** When stimulation exhausts an upstream precursor pool (or triggers negative feedback on $k_{\text{in}}$), response overshoots past baseline $R_0$ after washout, requiring two-compartment precursor–mediator ODEs.
- **Irreversible receptor down-regulation:** Chronic agonist exposure can route internalized receptors to lysosomal degradation rather than recycling, violating constant total pool $R_T = R_A + R_D$.
- **Circadian non-stationarity of $k_{\text{in}}(t)$:** Time-varying basal synthesis creates apparent hysteresis loops even in placebo/vehicle traces unless baseline periodicity is co-modeled.

All turnover and adaptation ODEs represent abstract dynamical benchmarks with no clinical regimen or therapeutic protocol claims.
