# Cumulative Synthesis: Coupled Kinetics, Pellet Transport, Deactivation & Separation-Recovery Balance

## Learning aims

Treating catalytic microkinetics, pellet diffusion, packed-bed hydrodynamics, thermal stability, catalyst deactivation, and downstream solvent recovery as separate single-unit homework problems conceals the tight bidirectional feedback loops that govern real integrated reactor–separator trains. Raising reactor temperature to fight coking accelerates pore-diffusion disguise AND pushes the jacket toward thermal runaway simultaneously; crushing catalyst pellets to eliminate pore diffusion blows up Ergun pressure drop; and letting pervaporation solvent recovery slip by $15$ percentage points quadruples fresh solvent makeup costs while overloading upstream guard adsorbers! This cumulative synthesis module chains all five links from the Week 13 capstone around nominal rehearsal design `R_CAT_1`, computes exact coupled sensitivities under thermal-excursion and solvent-recovery upsets, derives closed-form economic and hydraulic elasticities, and delineates clearly what algebraic steady-state synthesis verifies versus what requires transient dynamic simulation and qualified professional engineering review.

## Coupled feedback architecture across the five links

Trace how perturbing one operating lever propagates nonlinearly across all five links of the reactor–separator chain:

1. **Temperature-ramp coupling ($T \uparrow \implies k_v \uparrow,\ k_d \uparrow$):**
   Suppose an operator raises reactor operating temperature $+25\ \mathrm{K}$ to boost activity or offset gradual fouling, doubling intrinsic rate constant $k_v$ ($1.20 \to 2.40\ \mathrm{s^{-1}}$) while tripling coking deactivation constant $k_d$ ($0.0020 \to 0.0060\ \mathrm{h^{-1}}$, because $E_d > E_a$). Four simultaneous consequences collide:
   - Thiele modulus climbs by $\sqrt{2}$ ($\phi \propto k_v^{1/2}$), pushing internal effectiveness $\eta$ downward so observed rate increases by *less* than $2\times$ (diffusion damping!).
   - External film $\mathrm{Da}_{\mathrm{ext}}$ increases because $\eta k_v$ rises faster than gas-film $k_c$, trimming overall effectiveness $\eta_{\mathrm{ov}}$ further.
   - Faster coking slashes run-average activity $\bar{a}_{\mathrm{run}} = (1 - e^{-k_d t_{\mathrm{run}}})/(k_d t_{\mathrm{run}})$, eroding most of the apparent cycle-averaged conversion gain!
   - Most dangerously, fresh-catalyst peak heat release $\dot{Q}_{\mathrm{rxn},0} \propto \eta_{\mathrm{ov}} k_v$ jumps sharply while jacket conductance $UA$ remains fixed—driving the Semenov thermal index $\psi_{\mathrm{th}}$ straight past both the $0.300$ teaching screen AND the $e^{-1} = 0.3679$ thermal runaway cliff!

2. **Pellet-size Pareto cliff ($R_p \downarrow \implies \eta_{\mathrm{ov}} \uparrow,\ \Delta P_{\mathrm{bed}} \uparrow\uparrow,\ \psi_{\mathrm{th}} \uparrow$):**
   As exposed by candidate `P_CAT_3` ($R_p = 0.50\ \mathrm{mm}$ vs. `R_CAT_1`'s $2.00\ \mathrm{mm}$), shrinking pellets $4\times$ eliminates pore-diffusion drag ($\eta_{\mathrm{ov}}$ surges from $0.760$ to $0.964$), yet viscous Ergun pressure drop scales as $R_p^{-2}$ ($16\times$ viscous escalation!), AND unlocking previously diffusion-starved core sites boosts initial volumetric heat release $\dot{Q}_{\mathrm{rxn},0}$, turning a thermally gentle pellet into a runaway risk unless cooling conductance $UA$ is upgraded in tandem!

3. **Solvent-recovery leverage cliff ($R_{\mathrm{solv}} \downarrow \implies M_{\mathrm{makeup}} \uparrow\uparrow,\ \mathrm{LPRC} \uparrow$):**
   Because unrecovered solvent loss per kilogram of product is $m_{\mathrm{loss}} = s_{\mathrm{ratio}}\,(1 - R_{\mathrm{solv}}/100)$, its logarithmic sensitivity elasticity to recovery percentage $R_{\mathrm{solv}}$ diverges hyperbolically near $100\%$:

$$
s_{\mathrm{loss},R} = \frac{\partial \ln m_{\mathrm{loss}}}{\partial \ln R_{\mathrm{solv}}} = -\frac{R_{\mathrm{solv}}}{100 - R_{\mathrm{solv}}}.
$$

At $R_{\mathrm{solv}} = 95.0\%$, $s_{\mathrm{loss},R} = -95 / 5 = -19.0$! A mere $1\%$ relative drop in recovery ($95.0\% \to 94.05\%$) raises fresh solvent makeup by $+19.0\%$, and a slip from $95.0\%$ to $80.0\%$ **quadruples ($4.0\times$)** fresh solvent consumption!

## Derivation: exact upset cliff equations and cooling restoration bound

Starting from nominal `R_CAT_1` ($R_p = 0.0020\ \mathrm{m}$, $k_v = 1.20\ \mathrm{s^{-1}}$, $D_e = 1.00 \times 10^{-6}\ \mathrm{m^2/s}$, $k_c = 0.025\ \mathrm{m/s}$, $k_d = 0.0020\ \mathrm{h^{-1}}$, $t_{\mathrm{run}} = 200\ \mathrm{h}$, $UA = 9000\ \mathrm{W/K}$, $R_{\mathrm{solv}} = 95.0\%$, $\mathrm{LPRC} = 3.028\ \mathrm{CU/kg}$), derive the exact threshold conditions for both coupled upsets:

### 1. Minimum cooling conductance $UA_{\min}$ to restore thermal safety under hot upset

During an active thermal excursion raising intrinsic activity to $k_v'$, updated Thiele modulus $\phi' = R_p \sqrt{k_v'/D_e}$ determines updated $\eta' = \eta(\phi')$, $\mathrm{Da}_{\mathrm{ext}}' = \eta' k_v' R_p / (3 k_c)$, and $\eta_{\mathrm{ov}}' = \eta' / (1 + \mathrm{Da}_{\mathrm{ext}}')$. Peak heat release becomes $\dot{Q}_{\mathrm{rxn},0}' = V_{\mathrm{bed}}(1-\varepsilon)\eta_{\mathrm{ov}}' k_v' C_{A0}(-\Delta H_{\mathrm{rxn}})$. Enforcing the teaching thermal ceiling $\psi_{\mathrm{th}}' \le \psi_{\max} = 0.300$ requires minimum jacket conductance:

$$
UA_{\min} = \frac{\dot{Q}_{\mathrm{rxn},0}'}{\psi_{\max}\,\Delta T_{\mathrm{crit}}} = UA_0\,\frac{\psi_{\mathrm{th}}'}{\psi_{\max}}, \qquad \Delta T_{\mathrm{crit}} = \frac{R_g\,T_a^2}{E_a}.
$$

### 2. Recovery-cliff threshold $R_{\mathrm{solv,crit}}$ for $\mathrm{LPRC} = 4.50\ \mathrm{CU/kg}$

Holding fixed cost ($2.333\ \mathrm{CU/kg}$) and electrical energy ($0.195\ \mathrm{CU/kg}$) at `R_CAT_1` baseline values ($C_{\mathrm{base}} = 2.5283\ \mathrm{CU/kg}$), total unit cost is $\mathrm{LPRC} = C_{\mathrm{base}} + 2.00\,s_{\mathrm{ratio}}(1 - R_{\mathrm{solv}}/100)$. Solving $\mathrm{LPRC} = 4.50$ gives the exact economic recovery floor:

$$
1 - \frac{R_{\mathrm{solv,crit}}}{100} = \frac{4.50 - C_{\mathrm{base}}}{2.00\,s_{\mathrm{ratio}}} \implies R_{\mathrm{solv,crit}} = 100\left(1 - \frac{4.50 - 2.5283}{10.0}\right) = 80.28\%.
$$

Thus even before hitting the $80.28\%$ economic cliff, the $92.0\%$ separation screen trips first—acting as an early economic warning barrier!

## Fully worked example

Quantify both coupled operational upsets directly on nominal rehearsal unit **R_CAT_1** ($\phi_0 = 2.191$, $\eta_{\mathrm{ov},0} = 0.7600$, $X_0 = 92.21\%$, $\psi_{\mathrm{th},0} = 0.2285$, $\mathrm{LPRC}_0 = 3.028\ \mathrm{CU/kg}$).

1. **Hot thermal/coking upset ($k_v: 1.20 \to 2.40\ \mathrm{s^{-1}}$, $k_d: 0.0020 \to 0.0060\ \mathrm{h^{-1}}$):**
   - Updated transport link:
     $$
     \phi' = 0.0020\sqrt{\frac{2.40}{1.00 \times 10^{-6}}} = 3.0984, \qquad \eta' = \frac{3}{(3.0984)^2}\left(3.0984\coth(3.0984) - 1\right) = 0.6597.
     $$
     External film Damköhler rises to $\mathrm{Da}_{\mathrm{ext}}' = (0.6597 \times 2.40 \times 0.0020)/(3 \times 0.025) = 0.04222$, yielding overall effectiveness:
     $$
     \eta_{\mathrm{ov}}' = \frac{0.6597}{1 + 0.04222} = 0.6330\ (-16.7\%\text{ effectiveness drop!}).
     $$
   - Updated reactor conversion: run-average activity plunges from $0.8242$ to $\bar{a}_{\mathrm{run}}' = (1 - e^{-1.20})/1.20 = 0.5823$, yielding $\mathrm{Da}_{\mathrm{eff}}' = 0.6330(0.5823)(2.40)(0.60)(6.667) = 3.539$ and $X_{\mathrm{rxn}}' = 94.66\%$ (only $+2.45\ \mathrm{pp}$ higher conversion despite doubling $k_v$!).
   - Updated thermal safety link ($\Delta T_{\mathrm{crit}} = 23.946\ \mathrm{K}$ unchanged):
     $$
     \dot{Q}_{\mathrm{rxn},0}' = 0.40(0.60)(0.6330)(2.40)(5.0)(45{,}000) = 82{,}033\ \mathrm{W},
     $$
     $$
     \psi_{\mathrm{th}}' = \frac{82{,}033}{9000 \times 23.946} = 0.3806 > 0.300\ \left(\text{AND above }e^{-1} = 0.3679!\right).
     $$
   - Minimum jacket conductance required to restore $\psi_{\mathrm{th}}' \le 0.300$:
     $$
     UA_{\min} = \frac{82{,}033}{0.300 \times 23.946} = 11{,}419\ \mathrm{W/K}\ (+26.9\%\text{ cooling upgrade required!}).
     $$

2. **Solvent-recovery collapse upset ($R_{\mathrm{solv}}: 95.0\% \to 80.0\%$):**
   - Fresh solvent makeup quadruples from $5.0(0.05) = 0.25\ \mathrm{kg/kg}$ to $5.0(0.20) = 1.00\ \mathrm{kg/kg}$, adding $+1.500\ \mathrm{CU/kg}$ directly to $\mathrm{LPRC}$:
     $$
     \mathrm{LPRC}_{80} = 2.3333 + 0.1950 + 2.00(5.0)(0.20) = 4.528\ \mathrm{CU/kg} > 4.50\ \mathrm{CU/kg}\ (\textbf{FAIL!}).
     $$
   - Both `separation` ($80.0\% < 92.0\%$) and `economics` ($4.528 > 4.50$) flip to FAIL simultaneously!

3. **Adsorber guard-bed failure and downstream poisoning coupling:**
   Notice an additional secondary coupling that links Link 4 directly back into Link 2. If the upstream polishing adsorber runs past its $t_b = 62.50\ \mathrm{h}$ breakthrough limit (for example, in undersized candidate `P_CAT_4` where $t_b = 28.12\ \mathrm{h}$), trace benign spectator impurities leak into the catalytic reactor, elevating effective catalyst decay constant $k_d$ from $0.0020\ \mathrm{h^{-1}}$ toward $0.0060\ \mathrm{h^{-1}}$. Across a $200\ \mathrm{h}$ run, that poisoning acceleration cuts run-average activity $\bar{a}_{\mathrm{run}}$ from $0.8242$ to $0.5823$ ($-29.3\%$), dragging effective Damköhler number $\mathrm{Da}_{\mathrm{eff}}$ down from $3.007$ to $2.124$ and depressing non-ideal packed-bed conversion from $92.21\%$ to $85.01\%$! In closed-loop solvent recycle, a degraded guard bed therefore simultaneously reduces reactor productivity and increases downstream separation workload because unconverted reactant $A$ must be separated from product $B$ and solvent in larger recycle streams. Balancing all five links requires mapping the multi-objective Pareto frontier among conversion $X_{\mathrm{rxn}}$, Ergun compression duty $\Delta P_{\mathrm{bed}}$, thermal runaway margin $0.3679 - \psi_{\mathrm{th}}$, adsorber bed utilization $f_{\mathrm{util}}$, and levelized unit cost $\mathrm{LPRC}$ rather than optimizing any single unit in isolation.

## Regimes, assumptions, and non-operational scope boundaries

This steady-state algebraic synthesis verifies conservation closure, first-order parametric sensitivities, and static screen-flip cliffs across the five coupled links—nothing more. It does **not** verify transient startup/shutdown thermal waves, 2D radial tube-bundle hot spots ($\mathrm{Bi}_w \gg 1$), catalyst coking fronts moving axially down the bed, multicomponent adsorption roll-up spikes, or dynamic pervaporation membrane swelling. Every coupled scenario in this personal hobby and learning open-source STEM module is a `synthetic-original` AI-assisted educational exercise (`unreviewed`, `formative-only`) conferring **no industrial plant operating approval, pressure-vessel code stamp, hazardous chemical procedure, emergency relief sizing, PE stamp, academic credit, or HR credentialing**.
