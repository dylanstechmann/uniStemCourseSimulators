# Non-Isothermal Reactor Multiplicity, Ignition–Extinction S-Curves, Barkelew Sensitivity & Runaway Bounds

## Learning aims

Coupling an exothermic chemical reaction's exponential Arrhenius rate acceleration with a reactor's linear convective and jacket heat-removal law breaks the uniqueness of steady-state operation. Inside a continuous stirred-tank reactor (CSTR), the sigmoidal heat-generation curve $G(T)$ can intersect the linear heat-removal line $R(T)$ at **three distinct steady states**—a cold extinguished branch, an unstable middle saddle, and a hot ignited branch—producing sharp **ignition–extinction hysteresis jumps**. Even inside a tubular packed-bed reactor without steady-state multiplicity, small drifts in inlet temperature, coolant fouling, or feed concentration can push the reactor across a sharp **parametric sensitivity** boundary into **thermal runaway**. This module derives the non-isothermal CSTR energy-balance line and van Heerden slope stability criterion, proves the exact **Semenov thermal runaway criticality threshold** ($\psi_{\mathrm{crit}} = e^{-1} = 0.3679$, $\Delta T_{\mathrm{crit}} = R_g T_a^2 / E_a$), connects Semenov analysis to **Barkelew's cooled-PFR parametric sensitivity criteria**, and demonstrates quantitatively how $50\%$ cooling-jacket fouling destroys steady-state stability—while maintaining strict boundaries separating educational bounding models from industrial pressure-relief engineering.

## Heat generation vs. heat removal and van Heerden stability

For a steady-state non-isothermal CSTR (volume $V$, molar feed rate $F_{A0}$, inlet temperature $T_0$, coolant temperature $T_a$, heat-transfer conductance $UA$, total feed heat capacity flow $\dot{C}_p = \sum F_{i0} C_{pi}$) running a benign exothermic first-order reaction ($-\Delta H_{\mathrm{rxn}} > 0$), steady-state molar and energy balances must hold simultaneously:

1. **Molar-balance conversion S-curve ($X_{\mathrm{MB}}(T)$):** With Arrhenius rate constant $k(T) = k_0 \exp(-E_a / (R_g T))$ and space time $\tau = V / v_0$:
   $$
   X_{\mathrm{MB}}(T) = \frac{k(T)\,\tau}{1 + k(T)\,\tau}.
   $$
   At low $T$, $k(T)\tau \ll 1$ so $X_{\mathrm{MB}} \approx 0$; across the activation band, $X_{\mathrm{MB}}(T)$ shoots upward exponentially; at high $T$, reactant depletion forces $X_{\mathrm{MB}} \to 1$, giving the characteristic **sigmoidal S-shape** of chemical heat generation $G(T) = (-\Delta H_{\mathrm{rxn}})\,F_{A0}\,X_{\mathrm{MB}}(T)$.

2. **Energy-balance straight line ($X_{\mathrm{EB}}(T)$):** Equating chemical heat release to sensible heating plus jacket cooling gives $(-\Delta H_{\mathrm{rxn}}) F_{A0} X = \dot{C}_p (T - T_0) + UA (T - T_a)$. Defining dimensionless cooling capacity $\kappa = UA / \dot{C}_p$, effective cooling reference temperature $T_c$, and adiabatic temperature rise $\Delta T_{\mathrm{ad}} = (-\Delta H_{\mathrm{rxn}}) F_{A0} / \dot{C}_p$:
   $$
   T_c = \frac{T_0 + \kappa\,T_a}{1 + \kappa}, \qquad R(T) = \dot{C}_p\,(1 + \kappa)\,(T - T_c), \qquad X_{\mathrm{EB}}(T) = \frac{(1 + \kappa)\,(T - T_c)}{\Delta T_{\mathrm{ad}}}.
   $$

Intersections where $G(T) = R(T)$ (equivalently $X_{\mathrm{MB}}(T) = X_{\mathrm{EB}}(T)$) define all steady states. To test whether a steady state $T_s$ is locally stable against a small temperature perturbation $\delta T$, evaluate the transient energy balance $C_{\mathrm{tot}} \frac{d(\delta T)}{dt} = [G'(T_s) - R'(T_s)]\,\delta T$. Local thermal stability requires **van Heerden's slope criterion**:

$$
\frac{dR}{dT} > \frac{dG}{dT} \quad \text{at } T = T_s.
$$

Whenever $R(T)$ crosses $G(T)$ three times:
- The **lower (cold) steady state** has $R' > G'$ (stable).
- The **middle steady state** has $R' < G'$ (inherently unstable: a tiny $+0.1\ \mathrm{K}$ nudge causes heat generation to outpace cooling until temperature jumps abruptly to the upper branch!).
- The **upper (hot) steady state** has $R' > G'$ (stable, though potentially too hot for catalyst life or vessel limits!).

Raising $T_0$ slowly slides the $R(T)$ line rightward until it becomes tangent to the lower knee of $G(T)$ at **ignition temperature** $T_{\mathrm{ign}}$, triggering an irreversible upward jump; subsequently cooling $T_0$ back down does *not* immediately extinguish the reactor until $R(T)$ crosses the upper knee at **extinction temperature** $T_{\mathrm{ext}} < T_{\mathrm{ign}}$, tracing a wide thermal hysteresis loop!

## Derivation: Semenov thermal runaway criticality and Barkelew PFR sensitivity

### 1. Frank-Kamenetskii exponential approximation and Semenov runaway bound

Consider a well-mixed batch or semi-batch vessel (or zero-depletion early-conversion slice of a CSTR/PFR) at temperature $T$ cooled by ambient jacket temperature $T_a$ with heat-transfer conductance $UA$. Neglecting reactant depletion (conservative worst-case early-time upper bound!), heat generation and removal are

$$
\dot{Q}_{\mathrm{gen}}(T) = V\,(-\Delta H_{\mathrm{rxn}})\,C_{A0}\,k(T_a)\,\exp\!\left[\frac{E_a}{R_g}\left(\frac{1}{T_a} - \frac{1}{T}\right)\right], \qquad \dot{Q}_{\mathrm{rem}}(T) = UA\,(T - T_a).
$$

For small pre-runaway temperature rises $\Delta T = T - T_a \ll T_a$, applying the Frank-Kamenetskii linearization $\frac{1}{T_a} - \frac{1}{T} = \frac{\Delta T}{T_a(T_a + \Delta T)} \approx \frac{\Delta T}{T_a^2}$ introduces the **characteristic pre-runaway temperature scale** $\Delta T_{\mathrm{crit}}$ and dimensionless temperature rise $\theta$:

$$
\Delta T_{\mathrm{crit}} = \frac{R_g\,T_a^2}{E_a}, \qquad \theta = \frac{T - T_a}{\Delta T_{\mathrm{crit}}} = \frac{E_a\,(T - T_a)}{R_g\,T_a^2}.
$$

Substituting into $\dot{Q}_{\mathrm{gen}} = \dot{Q}_{\mathrm{rem}}$ collapses the entire thermal balance into a single one-parameter equation governed by the dimensionless **Semenov number** $\psi$:

$$
\psi\,e^{\theta} = \theta, \qquad \psi = \frac{V\,(-\Delta H_{\mathrm{rxn}})\,k(T_a)\,C_{A0}\,E_a}{UA\,R_g\,T_a^2} = \frac{\dot{Q}_{\mathrm{gen}}(T_a)}{UA\,\Delta T_{\mathrm{crit}}}.
$$

Find the exact tangency point where the straight line $y = \theta$ barely touches the exponential curve $y = \psi e^\theta$ (loss of any stable low-temperature steady state!): both values AND slopes must match:

$$
\psi_{\mathrm{crit}}\,e^{\theta_{\mathrm{crit}}} = \theta_{\mathrm{crit}}, \qquad \frac{d}{d\theta}\!\left(\psi_{\mathrm{crit}} e^\theta\right) = \psi_{\mathrm{crit}} e^{\theta_{\mathrm{crit}}} = 1.
$$

Therefore $\theta_{\mathrm{crit}} = 1$ identically—meaning the maximum safe pre-runaway temperature rise above coolant is strictly $\Delta T = 1 \times \Delta T_{\mathrm{crit}} = R_g T_a^2 / E_a$!—and the **Semenov critical runaway bound** is:

$$
\psi_{\mathrm{crit}} = e^{-1} \approx 0.3679.
$$

- For $\psi < 0.3679$, a stable low-temperature steady state exists with $T - T_a < \Delta T_{\mathrm{crit}}$.
- For $\psi > 0.3679$, **no low-temperature steady state exists at all**: $\dot{Q}_{\mathrm{gen}}(T) > \dot{Q}_{\mathrm{rem}}(T)$ everywhere, driving an exponential **thermal runaway** until reactant exhausts or phase change/decomposition intervenes!

### 2. Barkelew parametric sensitivity in cooled tubular reactors

Inside a cooled tubular PBR ($T = T(z)$, $X = X(z)$), even when the differential equations have a unique spatial solution, Barkelew (1959) mapped **parametric sensitivity**—regions where a $1$–$2\ \mathrm{K}$ rise in wall coolant temperature $T_a$ causes the axial hot-spot temperature to jump by $50$–$100\ \mathrm{K}$! Barkelew expressed this boundary using two dimensionless groups: the reaction-exotherm sensitivity number $S_B = \frac{E_a \Delta T_{\mathrm{ad}}}{R_g T_a^2}$ (ratio of adiabatic rise to Semenov scale $\Delta T_{\mathrm{crit}}$) and the cooling-to-reaction ratio $N_B / S_B$ (comparing jacket cooling timescale against initial reaction rate timescale, directly proportional to $1/\psi$!). Maintaining $N_B / S_B$ well above Barkelew's empirical stability curve (equivalently keeping local $\psi \le 0.30$ with ample safety margin below $e^{-1}$, as used in our Week 13 synthetic capstone screen!) prevents runaway sensitivity.

## Fully worked example

Audit steady-state CSTR thermal balance and Semenov runaway margins for a synthetic benign mildly exothermic catalytic test reactor ($V = 0.500\ \mathrm{m^3}$, $(-\Delta H_{\mathrm{rxn}}) = 60.0\ \mathrm{kJ/mol}$, $E_a = 80.0\ \mathrm{kJ/mol}$, $C_{A0} = 2.00\ \mathrm{mol/m^3}$).

1. **CSTR effective cooling reference temperature and energy-balance line:**
   With feed temperature $T_0 = 320.0\ \mathrm{K}$, jacket coolant temperature $T_a = 300.0\ \mathrm{K}$, dimensionless cooling ratio $\kappa = UA/\dot{C}_p = 3.00$, and adiabatic rise $\Delta T_{\mathrm{ad}} = 300.0\ \mathrm{K}$:
   - Effective cooling reference temperature:
     $$
     T_c = \frac{320.0 + 3.00 \times 300.0}{1 + 3.00} = \frac{1220.0}{4.00} = 305.0\ \mathrm{K}.
     $$
     (Reducing cooling ratio to $\kappa = 1.00$ raises $T_c$ halfway between feed and coolant to $310.0\ \mathrm{K}$ and halves the cooling-line slope!)
   - Energy-balance conversion at steady reactor temperature $T = 365.0\ \mathrm{K}$:
     $$
     X_{\mathrm{EB}}(365.0\ \mathrm{K}) = \frac{(1 + 3.00)(365.0 - 305.0)}{300.0} = \frac{4.00 \times 60.0}{300.0} = 0.8000\ (80.0\%).
     $$

2. **Semenov critical pre-runaway temperature rise at $T_a = 400.0\ \mathrm{K}$:**
   $$
   \Delta T_{\mathrm{crit}} = \frac{R_g\,T_a^2}{E_a} = \frac{8.3145 \times (400.0)^2}{80{,}000} = \frac{1{,}330{,}320}{80{,}000} = 16.63\ \mathrm{K}.
   $$
   Any steady operating temperature rise exceeding $16.6\ \mathrm{K}$ above the $400\ \mathrm{K}$ jacket signals proximity to the runaway tangency cliff!

3. **Baseline Semenov number $\psi$ vs. $50\%$ jacket fouling runaway breach:**
   At $T_a = 400.0\ \mathrm{K}$, baseline rate constant $k(T_a) = 0.00200\ \mathrm{s^{-1}}$ generates initial thermal power
   $$
   \dot{Q}_{\mathrm{gen}}(T_a) = 0.500 \times 60{,}000 \times 0.00200 \times 2.00 = 120.0\ \mathrm{W}.
   $$
   - With clean jacket conductance $UA = 30.0\ \mathrm{W/K}$:
     $$
     \psi_{\mathrm{clean}} = \frac{120.0}{30.0 \times 16.629} = 0.2405 < 0.3679 \quad (\text{sub-critical stable steady state}).
     $$
   - If mineral scaling or polymer fouling halves jacket conductance to $UA_{\mathrm{foul}} = 15.0\ \mathrm{W/K}$, $\psi$ doubles immediately:
     $$
     \psi_{\mathrm{foul}} = \frac{120.0}{15.0 \times 16.629} = 0.4811 > 0.3679 = e^{-1} \quad (\textbf{RUNAWAY BREACH!}).
     $$
   Notice the nonlinear hazard: a seemingly gradual loss of heat-transfer fouling produces *no gradual drift* past $\psi = 0.3679$—instead, the low-temperature steady state disappears completely in a saddle-node bifurcation!

## Regimes, assumptions, and non-operational scope boundaries

Semenov theory assumes spatially uniform reactor temperature (zero internal Biot resistance) and neglects reactant consumption (which provides modest finite-conversion stabilization in low-$\Delta T_{\mathrm{ad}}$ reactors, captured by Thomas–Bowes and Morbidelli–Varma criteria). Real multi-reaction systems can also trigger **secondary decomposition reactions** at elevated hot-spot temperatures that release far more heat than the primary desired reaction—requiring adiabatic accelerating-rate calorimetry (ARC), DIERS two-phase emergency relief sizing, and formal Layers of Protection Analysis (LOPA/HAZOP) performed by qualified process-safety engineers. **Explicit safety disclaimer:** All thermal-stability equations in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational bounding models (`unreviewed`, `formative-only`) conferring **no industrial reactor design certification, relief-valve or rupture-disk sizing, pressure-vessel ASME approval, hazardous chemical procedure, PE stamp, academic credit, or HR credentialing**.
