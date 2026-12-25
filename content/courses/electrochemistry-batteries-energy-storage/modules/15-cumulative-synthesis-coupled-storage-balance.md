# Cumulative Synthesis: Coupled Electro-Thermal-Degradation-Autonomy Storage Balance

## Learning aims

Up to Module 14, we examined electrochemistry, impedance, thermal transport, capacity fade, and microgrid autonomy largely as separate equations. In an operating stationary energy-storage bank, however, those mechanisms interlock tightly through positive and negative feedback loops: internal resistance growth raises peak voltage sag, lowers voltaic round-trip efficiency, amplifies Joule heat generation, elevates cabinet operating temperature, and exponentially accelerates Arrhenius SEI capacity fade—which in turn increases effective C-rate on the shrinking remaining capacity! This synthesis lesson chains all five course domains into a single coupled perturbation model, quantifies exact sensitivity exponents across aging and sizing perturbations, maps the CAPEX-versus-thermal-longevity Pareto frontier, and identifies which system conclusions survive synthesis versus which internal cell states remain hidden behind pack-level averages.

## Architecture of the coupled electro-thermal-aging loop

Consider a stationary battery bank serving a fixed facility peak AC load $P_{\mathrm{peak}}$ and daily autonomy demand $E_{\mathrm{req}}$. Linking Modules 3, 7, 8, 11, and 12 exposes a four-stage causal chain whenever pack internal resistance $R_{\mathrm{pack}}$ drifts upward due to SEI thickening, contact oxidation, or electrolyte dry-out:

1. **Electrical polarization stage:** At fixed peak AC power $P_{\mathrm{peak}}$, peak DC current $I_{\mathrm{peak}} = 1000 P_{\mathrm{peak}} / (\eta_{\mathrm{inv}} V_{\mathrm{bus}})$ remains constant (or rises slightly if bus voltage sags under constant-power inverter control!), so ohmic voltage sag $\delta V_{\mathrm{sag}} \propto R_{\mathrm{pack}}$ grows linearly with $R_{\mathrm{pack}}$, while voltaic efficiency $\eta_V = (E_{\mathrm{oc}} - I R_{\mathrm{pack}}) / (E_{\mathrm{oc}} + I R_{\mathrm{pack}})$ declines.
2. **Thermal generation stage:** Irreversible Joule heating $\dot{Q}_{\mathrm{ohm}} = I_{\mathrm{peak}}^2 R_{\mathrm{pack}}$ rises linearly with $R_{\mathrm{pack}}$, while reversible entropic heating $\dot{Q}_{\mathrm{rev}} = -I_{\mathrm{peak}} T (\partial E_{\mathrm{pack}}/\partial T)$ stays nearly fixed (growing slightly as $T$ rises), raising total steady-state temperature $T_{\mathrm{pack}} = T_{\mathrm{amb}} + (\dot{Q}_{\mathrm{ohm}} + \dot{Q}_{\mathrm{rev}})/G_{\mathrm{th}}$.
3. **Arrhenius degradation feedback stage:** Higher pack operating temperature $T_{\mathrm{pack}}$ accelerates the diffusion-limited SEI rate constant exponentially:
   $$
   \alpha_T = \exp\!\left[-\frac{E_a}{R}\left(\frac{1}{T_{\mathrm{pack,2}}} - \frac{1}{T_{\mathrm{pack,1}}}\right)\right].
   $$
   Because parabolic calendar life scales as $t_{\mathrm{EOL}} \propto \alpha_T^{-2}$, even a modest $+3\ \mathrm{K}$ steady temperature bump shortens parabolic calendar lifetime noticeably—and faster SEI thickening feeds back into still higher $R_{\mathrm{pack}}$!
4. **Autonomy and economic feedback stage:** Faster capacity fade lowers average lifetime retention $\overline{\mathrm{SOH}}$ and usable EOL energy $E_{\mathrm{usable}}$, simultaneously tightening autonomy margin $\Psi_E$ and driving up synthetic $\mathrm{LCOS}$ per delivered kilowatt-hour.

## Derivation: coupled perturbation sensitivities and sizing Pareto scaling

Let a nominal bank (`R_ESS_1`) have installed nameplate energy $E_0$ built from $N_{p,0}$ parallel strings of identical resistance $R_{\mathrm{string}}$ so $R_{\mathrm{pack}} = R_{\mathrm{string}} / N_p \propto E_{\mathrm{nameplate}}^{-1}$. Compare two fundamental perturbations—an **aging resistance shift** ($R_{\mathrm{pack}} = (1 + \epsilon_R) R_0$ at fixed $E_0$) and a **nameplate sizing shift** ($E_{\mathrm{nameplate}} = \gamma E_0$ via changing parallel string count $N_p = \gamma N_{p,0}$ at fixed bus voltage $V_{\mathrm{bus}}$ and fixed AC load $P_{\mathrm{peak}}$).

### 1. Coupled sensitivity to resistance aging ($\epsilon_R > 0$)

Let $f_{\mathrm{ohm}} = \dot{Q}_{\mathrm{ohm},0} / \dot{Q}_{\mathrm{tot},0}$ denote the baseline ohmic share of total peak heat generation (the remainder $1 - f_{\mathrm{ohm}}$ being reversible entropic heat). When resistance grows by fraction $\epsilon_R$ at constant peak current:

$$
\frac{\delta V_{\mathrm{sag}}}{\delta V_{\mathrm{sag},0}} = 1 + \epsilon_R, \qquad \frac{\Delta T_{\mathrm{ss}}}{\Delta T_{\mathrm{ss},0}} = 1 + f_{\mathrm{ohm}} \, \epsilon_R.
$$

Because $0 < f_{\mathrm{ohm}} < 1$ during exothermic discharge, steady-state temperature rise increases by a smaller percentage than voltage sag—unless high current makes $f_{\mathrm{ohm}} \to 1$. Linearizing the Arrhenius factor for a small temperature shift $\delta T = \Delta T_{\mathrm{ss}} - \Delta T_{\mathrm{ss},0}$ gives the coupled SEI acceleration:

$$
\frac{\delta k_{\mathrm{SEI}}}{k_{\mathrm{SEI},0}} \approx \frac{E_a}{R T_0^2}\,\delta T, \qquad \frac{t_{\mathrm{EOL}}}{t_{\mathrm{EOL},0}} = \alpha_T^{-2} \approx \exp\!\left(-\frac{2 E_a}{R T_0^2}\,\delta T\right).
$$

### 2. Nameplate-sizing Pareto trade-off ($\gamma = E_{\mathrm{nameplate}} / E_0$)

Now hold $V_{\mathrm{bus}}$, $P_{\mathrm{peak}}$, $I_{\mathrm{peak}}$, and cell chemistry fixed while scaling parallel string count by $\gamma$ ($N_p \to \gamma N_p$). Every key engineering metric transforms with a distinct scaling exponent in $\gamma$:

- Capital expenditure and autonomy margin scale linearly upward: $C_{\mathrm{capex}} \propto \gamma^{+1}$ and $\Psi_E \propto \gamma^{+1}$.
- Peak C-rate, pack resistance, ohmic voltage sag, and ohmic heat scale inversely: $C_{\mathrm{peak}} \propto \gamma^{-1}$, $R_{\mathrm{pack}} \propto \gamma^{-1}$, $\delta V_{\mathrm{sag}} \propto \gamma^{-1}$, and $\dot{Q}_{\mathrm{ohm}} \propto \gamma^{-1}$.
- Meanwhile, if pack thermal conductance also scales with surface area of added racks ($G_{\mathrm{th}} \propto \gamma^{+1}$), ohmic steady-state temperature rise plunges quadratically as $\gamma^{-2}$! Even at fixed enclosure cooling conductance $G_{\mathrm{th}}$, $\dot{Q}_{\mathrm{ohm}}$ still drops as $\gamma^{-1}$, creating a classic **CAPEX-versus-thermal-and-autonomy Pareto frontier**: paying $25\%$ more upfront ($\gamma = 1.25$) simultaneously buys $+25\%$ autonomy margin, $-20\%$ ohmic sag, $-20\%$ ohmic heating, lower C-rate stress, and longer calendar life!

## Fully worked example

Trace both perturbations quantitatively on baseline rehearsal bank `R_ESS_1` ($E_0 = 400.0\ \mathrm{kW\cdot h}$, $V_{\mathrm{bus}} = 400.0\ \mathrm{V}$, $P_{\mathrm{peak}} = 40.0\ \mathrm{kW}$, $\eta_{\mathrm{inv}} = 0.94$, $I_{\mathrm{peak}} = 106.383\ \mathrm{A}$, $R_0 = 0.120\ \Omega$, $\partial E_{\mathrm{pack}}/\partial T = -0.020\ \mathrm{V/K}$, $G_{\mathrm{th}} = 220.0\ \mathrm{W/K}$, $T_{\mathrm{amb}} = 298.15\ \mathrm{K}$, $E_a = 45.0\ \mathrm{kJ/mol}$).

Baseline outputs (from Module 15): $\Psi_E = 1.0653$, $\delta V_{\mathrm{sag},0} = 3.19\%$, $\dot{Q}_{\mathrm{ohm},0} = 1358.08\ \mathrm{W}$, $\dot{Q}_{\mathrm{rev}} = 634.36\ \mathrm{W}$ ($f_{\mathrm{ohm}} = 1358.08 / 1992.44 = 0.6816$), $\dot{Q}_{\mathrm{tot},0} = 1992.44\ \mathrm{W}$, $\Delta T_{\mathrm{ss},0} = 9.06\ \mathrm{K}$, so baseline continuous peak temperature is $T_1 = 298.15 + 9.06 = 307.21\ \mathrm{K}$.

1. **Perturbation A — $+50\%$ resistance aging ($R_{\mathrm{pack}} = 0.180\ \Omega$, $\epsilon_R = +0.50$):**
   - Voltage sag rises exactly $+50.0\%$: $\delta V_{\mathrm{sag}} = 100(106.383 \times 0.180)/400.0 = 4.79\%$ (still passes $\le 8.0\%$).
   - Ohmic heating rises $+50.0\%$ to $\dot{Q}_{\mathrm{ohm}} = (106.383)^2(0.180) = 2037.12\ \mathrm{W}$; adding fixed entropic heat $634.36\ \mathrm{W}$ gives $\dot{Q}_{\mathrm{tot}} = 2671.48\ \mathrm{W}$ ($+34.08\%$, matching $f_{\mathrm{ohm}} \epsilon_R = 0.6816 \times 0.50 = 34.08\%$!).
   - Steady-state temperature rise increases to
     $$
     \Delta T_{\mathrm{ss}} = \frac{2671.48}{220.0} = 12.14\ \mathrm{K} \implies T_2 = 298.15 + 12.14 = 310.29\ \mathrm{K} \ (\delta T = +3.09\ \mathrm{K}).
     $$
   - Coupled Arrhenius SEI rate acceleration from $307.21\ \mathrm{K}$ to $310.29\ \mathrm{K}$:
     $$
     \alpha_T = \exp\!\left[-\frac{45{,}000}{8.31446}\left(\frac{1}{310.29} - \frac{1}{307.21}\right)\right] = \exp(0.1749) = 1.191 \ (+19.1\%\ \text{faster SEI rate}).
     $$
     Because parabolic calendar life scales as $\alpha_T^{-2}$, that seemingly gentle $+3.09\ \mathrm{K}$ heating shift shortens calendar time to $80\%$ SOH by a factor of $(1.191)^2 = 1.419\times$ ($-29.5\%$ life)!

2. **Perturbation B — $+25\%$ parallel-string oversizing ($\gamma = 1.25$, $E_{\mathrm{nameplate}} = 500.0\ \mathrm{kW\cdot h}$, fixed $G_{\mathrm{th}} = 220.0\ \mathrm{W/K}$):**
   - Adding $25\%$ parallel strings drops pack resistance by $20\%$ to $R_{\mathrm{pack}} = 0.120 / 1.25 = 0.0960\ \Omega$.
   - Autonomy margin rises $+25\%$ to $\Psi_E = 1.3317$; C-rate drops $20\%$ to $0.0851\ \mathrm{h}^{-1}$; ohmic voltage sag drops $20\%$ to $2.55\%$.
   - Ohmic heat drops $20\%$ to $(106.383)^2(0.0960) = 1086.46\ \mathrm{W}$, total heat falls to $1720.82\ \mathrm{W}$, and steady-state rise drops from $9.06\ \mathrm{K}$ to $\Delta T_{\mathrm{ss}} = 7.82\ \mathrm{K}$ (lowering $T_{\mathrm{pack}}$ by $1.23\ \mathrm{K}$ and slowing Arrhenius SEI aging by $7.4\%$!).

## What survives synthesis versus hidden internal states

Coupled synthesis reliably predicts pack-average directional trends—how resistance aging drives simultaneous sag, efficiency, thermal, and Arrhenius-fade erosion, and how modest parallel oversizing buys disproportionate multi-link headroom. Crucially, however, lumped pack-level synthesis **cannot** observe three dangerous internal states: (1) single-cell SOC or capacity stragglers hidden behind series-string averages (Module 11), (2) localized core hot spots inside low-transverse-conductivity prismatic cells when $Bi > 0.1$, and (3) whether observed resistance growth came from benign contact oxidation ($R_s$) versus sluggish interfacial charge transfer ($R_{\mathrm{ct}}$) or incipient anode plating! Resolving that final ambiguity requires the formal model-identifiability analysis developed in Module 17. All coupled sensitivity calculations in this lesson are original synthetic educational models and do not constitute UL/NFPA safety engineering or operational grid-storage approval.
