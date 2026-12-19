**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Heat-integrated reactor networks and reactive distillation

## Learning objectives

- Formulate steady energy-reaction coupling for feed-effluent heat exchange (FEHE) and autothermal loops while identifying ignition/extinction multiplicity.
- Recompute dimensionless Damkohler-Peclet coupling, hot-spot runaway margins and recycle-purge steady-state accumulation ratios.
- Evaluate reactive-distillation window overlap and FEHE startup/bypass operability gaps with HOLD for missing kinetic, phase or thermal-runaway evidence.

## Feed-effluent heat exchange and thermal feedback

Exothermic catalytic and homogeneous reactors frequently preheat cold feed streams against hot reactor effluent in a feed-effluent heat exchanger (FEHE) to reduce external fired-heater or steam utility demand. While thermal coupling lowers steady-state utility consumption, it introduces positive energy feedback: a small rise in reactor inlet temperature $T_{in}$ increases reaction rate and conversion $X$, raising outlet temperature $T_{out}$, which in turn preheats incoming feed even further.

Consider a synthetic steady-state FEHE loop with equal feed and effluent heat capacity rates ($F C_p = 20$ kW/K), fresh feed temperature $T_0 = 300$ K, adiabatic reaction temperature rise $\Delta T_{ad} = 120$ K, fixed scenario conversion $X = 0.75$ and exchanger effectiveness $\varepsilon = 0.80$. Because $T_{out} = T_{in} + \Delta T_{ad} X$ and $T_{in} = T_0 + \varepsilon(T_{out} - T_0)$, substituting $T_{out}$ gives $(1 - \varepsilon)(T_{in} - T_0) = \varepsilon \Delta T_{ad} X$, or

$T_{in} = T_0 + \frac{\varepsilon}{1 - \varepsilon}\Delta T_{ad} X = 300 + \frac{0.80}{0.20}(120)(0.75) = 660\text{ K}$.

Notice the amplification factor $\frac{\varepsilon}{1 - \varepsilon} = 4.0$: omitting this recycle multiplier would miscalculate preheat by hundreds of kelvin. Because the same heat-generation and heat-removal balance can admit multiple steady states (an extinguished cold branch, an unstable intermediate saddle and an ignited hot branch), steady convergence of a flowsheet simulator never guarantees stable operation or safe startup without a bypass heater and dynamic stability audit.

## Thermal runaway margins and recycle-purge loops

In cooled exothermic reactors, parametric sensitivity and thermal runaway occur when heat generation grows exponentially with temperature while jacket or internal cooling grows only linearly. In a dimensionless Semenov balance, the characteristic thermal-runaway temperature scale is $\Delta T_{scale} = \frac{R_g T_c^2}{E_a}$, where $T_c$ is the coolant boundary temperature and $E_a / R_g$ is the activation temperature. For a synthetic model with $T_c = 350$ K and $E_a / R_g = 7000$ K,

$\Delta T_{scale} = \frac{350^2}{7000} = 17.5\text{ K}$.

Exceeding this temperature difference above coolant in the classical Semenov limit marks the onset of runaway tangency where cooling can no longer arrest temperature escalation. In tubular reactors, axial and radial dispersion (Peclet number) coupled with reaction rate (Damkohler number) create hot-spot sensitivity to feed-impurity surges, catalyst deactivation or coolant-flow loss.

At the flowsheet level, unconverted reactants are recycled to improve overall yield, but trace inert or byproduct species entering with fresh feed or formed via side reactions must have a controlled exit path. If fresh feed introduces inert species I at $F_I = 4.0$ kmol/h and the separator routes all inert into a recycle stream where a purge splitter removes fraction $f_p = 0.10$, steady-state conservation requires $f_p R_I = F_I$. Consequently, the steady inert flow entering the purge splitter is $R_I = 4.0 / 0.10 = 40.0$ kmol/h, and $36.0$ kmol/h returns to the reactor. Lowering purge fraction saves reactant in the purge gas but inflates loop inert inventory, volumetric flowrate, compressor duty and catalyst-poisoning exposure.

## Reactive distillation coupling

Reactive distillation combines chemical reaction and vapor–liquid phase separation inside a single staged column. For reversible reactions such as $A + B \rightleftharpoons C + D$, continuous removal of a volatile product overhead or heavy product in the bottoms shifts chemical equilibrium forward beyond single-pass batch ceilings and uses exothermic reaction heat directly for internal vaporization.

However, reactive distillation imposes a rigid operating-window constraint: the pressure and temperature envelope required for adequate reaction rate and catalyst stability must overlap the pressure and temperature envelope required for clean relative volatility between reactants and products. If a solid catalyst bed requires a narrow temperature band to avoid sintering or side reactions while phase separation demands a higher reboiler temperature, no feasible reactive-distillation window exists at that pressure. Furthermore, column internals must support both liquid holdup for reaction residence time and vapor–liquid mass transfer without flooding.

## Evidence boundaries and HOLD criteria

Because FEHE networks, exothermic cooled reactors and reactive-distillation columns couple reaction kinetics, phase equilibrium and energy transport nonlinearly, missing kinetic uncertainty bounds, unverified adiabatic calorimetry, absent trace-inert purge accounting or unexamined startup/bypass dynamics force **HOLD** at G1–G4. Arithmetic closure of a steady loop does not validate dynamic controllability, relief-header adequacy or thermal stability.

Common mistakes include ignoring the $1/(1-\varepsilon)$ thermal amplification in FEHE loops, forgetting that steady-state multiplicity cannot be detected by local linear checks alone, sizing purge flows without accounting for trace catalyst poisons, and proposing reactive distillation without demonstrating overlapping reaction and VLE temperature–pressure windows.

## Scope and sources

Link-only comparators for this module are [MIT OCW 10.37 Chemical and Biological Reaction Engineering Readings](https://ocw.mit.edu/courses/10-37-chemical-and-biological-reaction-engineering-spring-2007/pages/readings/) and [MIT OCW 10.491 Integrated Chemical Engineering II Projects](https://ocw.mit.edu/courses/10-491-integrated-chemical-engineering-ii-spring-2006/pages/projects/). No third-party prose, problem, kinetic parameter, catalyst recipe or operating target is imported. All species A, B, C, D and I and all synthetic calculations are non-operational teaching constructions; real reactor-network design requires qualified reaction, safety, control and mechanical review against current authoritative standards.
