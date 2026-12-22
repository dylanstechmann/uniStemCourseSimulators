**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Heat-integrated reactor networks and reactive distillation

## Learning objectives

- Derive steady-state energy-reaction coupling for feed-effluent heat exchanger (FEHE) autothermal loops and analyze van Heerden ignition/extinction multiplicity and stability slopes.
- Derive and recompute Semenov thermal-runaway temperature scales, recycle-purge inert accumulation ratios and overall fresh-feed conversion ($X_{\text{ov}}$) trade-offs under explicit model limits.
- Evaluate reactive-distillation pressure-temperature window overlap and FEHE startup/bypass operability gaps with fail-closed **HOLD** decisions for missing kinetic, calorimetry or phase evidence.

## 1. Feed-effluent heat exchange (FEHE) and autothermal positive feedback

Exothermic catalytic and homogeneous reactors routinely recover effluent thermal energy to preheat cold incoming feed through a feed-effluent heat exchanger (FEHE), minimizing external furnace or steam utility consumption. Although thermal coupling enhances steady-state energy efficiency, it closes a **positive feedback loop**: an upward disturbance in reactor inlet temperature $T_{\text{in}}$ accelerates Arrhenius reaction rate and conversion $X$, lifting outlet temperature $T_{\text{out}}$, which in turn elevates $T_{\text{in}}$ further on the next thermal pass.

Derive the steady-state FEHE operating balance for a synthetic adiabatic reactor with matched feed and effluent heat-capacity flow rates ($F C_p = \text{const}$), fresh feed temperature $T_0$, adiabatic temperature rise at complete conversion $\Delta T_{\text{ad}} = (-\Delta H_r) C_{A,\text{in}} / (\rho C_p)$, scenario conversion $X$ and exchanger effectiveness $\varepsilon \in [0, 1)$. The reactor energy balance and exchanger effectiveness definition read:

$$T_{\text{out}} = T_{\text{in}} + \Delta T_{\text{ad}}\, X, \qquad T_{\text{in}} = T_0 + \varepsilon\,(T_{\text{out}} - T_0).$$

Eliminating $T_{\text{out}}$ gives $T_{\text{in}} - T_0 = \varepsilon\,(T_{\text{in}} - T_0 + \Delta T_{\text{ad}} X)$, which collects into $(1 - \varepsilon)(T_{\text{in}} - T_0) = \varepsilon\,\Delta T_{\text{ad}} X$ and solves cleanly to:

$$T_{\text{in}} = T_0 + \frac{\varepsilon}{1 - \varepsilon}\,\Delta T_{\text{ad}}\, X, \qquad T_{\text{out}} = T_0 + \frac{1}{1 - \varepsilon}\,\Delta T_{\text{ad}}\, X.$$

For the synthetic baseline ($T_0 = 300\text{ K}$, $\Delta T_{\text{ad}} = 120\text{ K}$, $X = 0.75$, $\varepsilon = 0.80$), the loop amplification factor is $\varepsilon / (1 - \varepsilon) = 0.80/0.20 = 4.0$, giving $T_{\text{in}} = 300 + 4.0(120)(0.75) = 660\text{ K}$ and $T_{\text{out}} = 750\text{ K}$. Omitting the $1/(1 - \varepsilon)$ feedback denominator underestimates preheat by hundreds of kelvin!

More fundamentally, because conversion $X(T_{\text{in}})$ follows a sigmoidal Arrhenius heat-generation curve $\dot{Q}_{\text{gen}}(T_{\text{in}}) = F C_p \Delta T_{\text{ad}} X(T_{\text{in}})$ while net heat removal from the loop is linear in $(T_{\text{in}} - T_0)$,

$$\dot{Q}_{\text{rem}}(T_{\text{in}}) = F C_p\,\frac{1 - \varepsilon}{\varepsilon}\,(T_{\text{in}} - T_0),$$

the two curves can intersect at **three steady states** (van Heerden multiplicity): a cold extinguished state, an unstable intermediate saddle state, and a hot ignited state. Local static stability requires the heat-removal slope to exceed the heat-generation slope at equilibrium:

$$\left.\frac{d\dot{Q}_{\text{rem}}}{dT}\right|_{T_s} > \left.\frac{d\dot{Q}_{\text{gen}}}{dT}\right|_{T_s}.$$

As $\varepsilon \to 1$, the removal slope $(1 - \varepsilon)/\varepsilon$ flattens toward zero, widening hysteresis and amplifying sensitivity to feed-temperature drops (extinction blowout) or catalyst-activity surges (thermal runaway). Consequently, steady flowsheet convergence never proves dynamic stability or startup feasibility without an external startup heater, bypass trim loop and transient bifurcation audit.

## 2. Thermal runaway margins and recycle-purge network balances

### 2.1 Semenov thermal-runaway scale and tubular hot-spot coupling

In a cooled batch or well-mixed exothermic reactor exchanging heat with coolant at temperature $T_c$ across area $A$ with overall coefficient $U$, the energy balance pits exponential Arrhenius heat generation against linear Newtonian cooling:

$$\rho C_p V \frac{dT}{dt} = (-\Delta H_r)\, V\, k_0\, e^{-E_a / (R_g T)}\, C_A^n - U A\,(T - T_c).$$

Apply the **Frank-Kamenetskii exponential approximation** near coolant temperature $T_c$ by expanding $1/T = [T_c(1 + (T - T_c)/T_c)]^{-1} \approx (1/T_c)[1 - (T - T_c)/T_c]$ inside the exponent:

$$-\frac{E_a}{R_g T} \approx -\frac{E_a}{R_g T_c} + \frac{E_a}{R_g T_c^2}(T - T_c) \equiv -\frac{E_a}{R_g T_c} + \theta, \qquad \theta = \frac{T - T_c}{\Delta T_{\text{scale}}},$$

which naturally defines the characteristic **Semenov thermal-runaway temperature scale**:

$$\Delta T_{\text{scale}} = \frac{R_g T_c^2}{E_a}.$$

In dimensionless form, steady-state tangency between $\psi\, e^{\theta}$ (where $\psi$ is the dimensionless Semenov number) and $\theta$ occurs strictly when $\psi e^{\theta_c} = \theta_c$ and $\frac{d}{d\theta}(\psi e^{\theta_c}) = 1$, forcing $\theta_c = 1$ and critical runaway threshold $\psi_{\text{crit}} = e^{-1} \approx 0.3679$. Thus, in the classical Semenov limit without reactant depletion, a steady temperature excess exceeding a single $\Delta T_{\text{scale}}$ above coolant marks the loss of thermal stability! For the synthetic parameters $T_c = 350\text{ K}$ and $E_a / R_g = 7000\text{ K}$, $\Delta T_{\text{scale}} = 350^2 / 7000 = 17.5\text{ K}$. In tubular fixed-bed reactors, axial and radial dispersion (Peclet numbers $\mathrm{Pe}_a, \mathrm{Pe}_r$) couple with Damköhler heat generation to generate sharp axial hot spots susceptible to parametric sensitivity from trace feed spikes or coolant-pump trips.

### 2.2 Recycle-purge inert accumulation and overall conversion trade-off

Recycling unconverted generic reactant $\mathrm{A}$ from a downstream separator improves raw-material utilization, yet any non-reacting inert species $\mathrm{I}$ entering with fresh feed at molar rate $F_I$ accumulates unless a purge splitter withdraws fraction $f_p \in (0, 1]$ of the recycle loop. Steady-state inert conservation across the overall process requires purge outflow to equal fresh-feed inflow ($f_p R_I = F_I$), establishing loop inert traffic entering the splitter ($R_I$) and returning to the reactor ($R_{I,\text{ret}}$):

$$R_I = \frac{F_I}{f_p}, \qquad R_{I,\text{ret}} = (1 - f_p)\, R_I = \frac{1 - f_p}{f_p}\, F_I.$$

For $F_I = 4.0\text{ kmol/h}$ and $f_p = 0.10$, inert traffic entering the splitter climbs tenfold to $R_I = 40.0\text{ kmol/h}$, returning $36.0\text{ kmol/h}$ into the reactor.

Now couple the purge splitter directly to reactant $\mathrm{A}$ entering fresh feed at rate $F_{A,0}$ for an irreversible reaction $\mathrm{A} \to \mathrm{B}$ with single-pass conversion $X_{\text{sp}} \in (0, 1)$, assuming ideal separation of product $\mathrm{B}$ and purge withdrawal of fraction $f_p$ from unconverted $\mathrm{A}$. Writing the steady-state molar balance for $\mathrm{A}$ at the reactor-inlet mixing node:

$$F_{A,\text{in}} = F_{A,0} + (1 - f_p)(1 - X_{\text{sp}})\, F_{A,\text{in}} \implies F_{A,\text{in}} = \frac{F_{A,0}}{1 - (1 - f_p)(1 - X_{\text{sp}})}.$$

Because total molar reaction rate is $X_{\text{sp}} F_{A,\text{in}}$, the **overall fresh-feed conversion** $X_{\text{ov}} = X_{\text{sp}} F_{A,\text{in}} / F_{A,0}$ simplifies cleanly to:

$$X_{\text{ov}} = \frac{X_{\text{sp}}}{1 - (1 - f_p)(1 - X_{\text{sp}})} = \frac{X_{\text{sp}}}{X_{\text{sp}} + f_p(1 - X_{\text{sp}})}.$$

For $X_{\text{sp}} = 0.40$ and $f_p = 0.10$, $X_{\text{ov}} = 0.40 / [0.40 + 0.10(0.60)] = 0.40 / 0.46 = 0.869565$ (purging $13.04\%$ of fresh $\mathrm{A}$ alongside inerts!). Notice the inescapable flowsheet trade-off: shrinking $f_p$ lifts $X_{\text{ov}}$ toward unity, but explodes inert accumulation $R_I = F_I / f_p$, inflating reactor volume, recycle compressor work and trace catalyst-poison concentrations.

## 3. Reactive distillation window coupling

Reactive distillation integrates reversible chemistry ($\mathrm{A} + \mathrm{B} \rightleftharpoons \mathrm{C} + \mathrm{D}$) and staged vapor-liquid separation inside one column. Continuous removal of volatile $\mathrm{C}$ overhead or heavy $\mathrm{D}$ at the bottom shifts Le Chatelier equilibrium beyond single-pass batch ceilings while channeling exothermic heat of reaction directly into internal boilup. However, reactive distillation succeeds only when the pressure-temperature window needed for acceptable catalytic kinetics and selectivity overlaps the pressure-temperature window needed for adequate relative volatility ($\alpha_{ij}$). If catalyst stability restricts temperatures below a sintering ceiling while vapor-liquid equilibrium requires higher boiling temperatures at the chosen pressure, no feasible column operating envelope exists. Furthermore, reactive trays or catalytic packings must reconcile large liquid holdup (for reaction Damköhler number) against open vapor flow area (to prevent flooding).

## 4. Quantitative comparison: coupled reactor-network regimes and failure modes

| Network Architecture | Key Governing Equation | Baseline Synthetic Metric | Primary Dynamic / Scale-Up Hazard | Mandatory G1–G4 Gate Evidence |
| --- | --- | --- | --- | --- |
| Autothermal FEHE loop | $T_{\text{in}} = T_0 + \frac{\varepsilon}{1-\varepsilon}\Delta T_{\text{ad}} X$ | $T_{\text{in}} = 660\text{ K}$ ($\frac{\varepsilon}{1-\varepsilon} = 4.0$) | Ignition/extinction hysteresis; cold blowout; bypass sluggishness | Bifurcation map, bypass trim & startup transient study |
| Cooled exothermic vessel | $\Delta T_{\text{scale}} = R_g T_c^2 / E_a$; $\psi_{\text{crit}} = e^{-1}$ | $\Delta T_{\text{scale}} = 17.5\text{ K}$ ($T_c = 350\text{ K}$) | Parametric sensitivity & runaway upon cooling loss or fouling | Adiabatic calorimetry, heat-removal margin & safety basis |
| Recycle-purge loop | $R_I = F_I / f_p$; $X_{\text{ov}} = \frac{X_{\text{sp}}}{X_{\text{sp}} + f_p(1 - X_{\text{sp}})}$ | $R_I = 40\text{ kmol/h}$; $X_{\text{ov}} = 0.8696$ | Snowballing recycle surges; trace catalyst-poison buildup | Full trace-species mass balance & dynamic inventory control |
| Reactive distillation | Simultaneous MESH + kinetic Damköhler coupling | Overlapping $(P, T)$ window check | Non-overlapping kinetic/VLE windows; catalyst flooding or hot spots | Verified kinetic + nonideal VLE overlap & holdup hydraulics |

## 5. Engineering failure modes and fail-closed HOLD criteria

Four recurrent failure modes compromise heat-integrated reactor scale-up: (1) ignoring the $1/(1 - \varepsilon)$ FEHE thermal feedback gain or mistaking a converged steady simulator point for a stable operating branch; (2) treating the isothermal Semenov scale without accounting for reactant depletion, wall heat-transfer fouling or radial gradients in packed tubes; (3) sizing purge splits solely on bulk reactant loss while neglecting trace inert accumulation and catalyst poisons; and (4) proposing reactive distillation without proving simultaneous kinetic-VLE window overlap and hydraulic liquid holdup. Missing kinetic uncertainty bounds, absent adiabatic calorimetry, unverified startup/bypass control authority or unresolved trace-poison purge balances lock G1–G4 on **HOLD**.

## Scope and sources

Link-only comparators for this module are [MIT OCW 10.37 Chemical and Biological Reaction Engineering Readings](https://ocw.mit.edu/courses/10-37-chemical-and-biological-reaction-engineering-spring-2007/pages/readings/) and [MIT OCW 10.491 Integrated Chemical Engineering II Projects](https://ocw.mit.edu/courses/10-491-integrated-chemical-engineering-ii-spring-2006/pages/projects/). No third-party prose, problem, kinetic parameter, catalyst recipe or operating target is imported. All species $\mathrm{A}$, $\mathrm{B}$, $\mathrm{C}$, $\mathrm{D}$ and $\mathrm{I}$ and all synthetic calculations are non-operational teaching constructions; real reactor-network design requires qualified reaction, safety, control and mechanical review against current authoritative standards.
