# Cumulative Synthesis: Coupled Magnetics, Efficiency, Control-Margin & Thermal Balance

## Learning aims

Throughout Modules 1 through 14, we built power-stage equations subsystem by subsystem—buck volt-second ripple, Steinmetz ferrite core loss, Dowell copper proximity, Si/SiC/GaN conduction and switching losses, Foster/Cauer thermal stacks, Type-II/III and CMC feedback loops, and PMSM FOC drives. Inside the integrated $48\ \mathrm{V}$, $240\ \mathrm{W}$ robotic actuator drive audited in Lesson 15 (`R_DRV_1`), however, these subsystems are locked together by shared switching frequency $f_{\mathrm{sw}}$, shared bus voltage, shared heatsink thermal resistance $R_{\theta JA}$, and positive electro-thermal feedback $R_{DS(\text{on})}(T_J)$. Turning a single design dial—doubling or halving $f_{\mathrm{sw}}$, raising enclosure ambient temperature $+25\ \mathrm{K}$, or trimming heatsink mass—sends opposing waves through ripple, core loss, semiconductor loss, junction temperature, efficiency, and control-loop bandwidth!

This cumulative synthesis module chains our five capstone links into one coupled magnetics–efficiency–control–thermal balance around baseline `R_DRV_1`, derives dimensionless logarithmic elasticities and electro-thermal stability bounds, computes exact coupled perturbation shifts across switching frequency and ambient temperature, and contrasts steady-state average compliance against localized transient failure modes (locked-rotor stalls, un-clamped braking surges, and inductive drain overshoots) that directly motivate Lesson 17's identifiability audit.

## Cross-domain physical couplings in an integrated actuator power drive

Start from our verified all-pass baseline rehearsal drive `R_DRV_1` (`assignments/capstone-rehearsal.csv`): $V_{\mathrm{in}} = 48.0\ \mathrm{V}$, $V_{\mathrm{out}} = 24.0\ \mathrm{V}$, $I_{\mathrm{out}} = 10.0\ \mathrm{A}$ ($P_{\mathrm{out}} = 240.0\ \mathrm{W}$, $D = 0.500$), $f_{\mathrm{sw},0} = 100.0\ \mathrm{kHz}$, $L = 48.0\ \mu\mathrm{H}$ ($N = 16$, $A_e = 150.0\ \mathrm{mm}^2$, $\Delta I_L = 2.50\ \mathrm{A}$ / $25.0\%$, $B_{\mathrm{pk}} = 225.0\ \mathrm{mT}$), $R_{DS(\text{on})} = 0.020\ \Omega$, $t_{\mathrm{sw}} = 60.0\ \mathrm{ns}$, $Q_g = 40.0\ \mathrm{nC}$, $V_{\mathrm{drv}} = 10.0\ \mathrm{V}$, $P_{\mathrm{core},0} = 1.20\ \mathrm{W}$, $P_{\mathrm{semi},0} = 3.530\ \mathrm{W}$ ($P_{\mathrm{cond}} = 2.010\ \mathrm{W}$, $P_{\mathrm{sw}} = 1.440\ \mathrm{W}$, $P_{\mathrm{gate}} = 0.080\ \mathrm{W}$), $\eta_0 = 98.07\%$, $T_A = 313.15\ \mathrm{K}$, $R_{\theta JA} = 8.00\ \mathrm{K/W}$, $T_{J,0} = 341.39\ \mathrm{K}$, $f_c = 10.0\ \mathrm{kHz}$ ($f_c / f_{\mathrm{sw}} = 0.100$, $\mathrm{PM} = 56.0^\circ$), $T_{\mathrm{em}} = 3.150\ \mathrm{N\cdot m}$, $C_{\mathrm{BOM}} = 53.00\ \mathrm{CU}$, and $\rho_P = 3.20\ \mathrm{W/cm^3}$.

Four tightly coupled feedback loops tie these five subsystems together:

1. **Switching-frequency Pareto loop ($f_{\mathrm{sw}} \to \Delta I_L,\, B_{\mathrm{pk}},\, P_{\mathrm{core}},\, P_{\mathrm{sw}},\, P_{\mathrm{gate}},\, f_{c,\max}$):** At fixed inductance $L$, raising $f_{\mathrm{sw}}$ slashes inductor ripple ($\Delta I_L \propto f_{\mathrm{sw}}^{-1}$), eases peak flux density $B_{\mathrm{pk}}$, lowers Steinmetz ferrite core loss (for $\beta > \alpha$, since $\hat{B} \propto \Delta I_L \propto f_{\mathrm{sw}}^{-1}$ gives $P_{\mathrm{core}} \propto f_{\mathrm{sw}}^{\alpha - \beta}$!), and raises maximum discrete control crossover ($f_{c,\max} = 0.125\,f_{\mathrm{sw}}$). Simultaneously, however, it drives hard-switching overlap loss $P_{\mathrm{sw}}$ and gate-drive loss $P_{\mathrm{gate}}$ **strictly upward linearly** with $f_{\mathrm{sw}}$, heating the MOSFET die and nudging $T_J$ toward $383.15\ \mathrm{K}$!
2. **Positive electro-thermal MOSFET feedback ($T_A \to T_J \to R_{DS(\text{on})}(T_J) \to P_{\mathrm{cond}} \to T_J$):** Because silicon and SiC MOSFET on-resistance rises with temperature ($R_{DS(\text{on})}(T_J) = R_{\mathrm{on},0}[1 + \alpha_R (T_J - T_0)]$), a $+25\ \mathrm{K}$ enclosure ambient rise increases junction temperature by **more than $+25\ \mathrm{K}$**: warmer silicon conducts with higher resistance, dissipating extra ohmic heat that amplifies the temperature excursion further!
3. **Thermal–efficiency–BOM triangle ($R_{DS(\text{on})},\, t_{\mathrm{sw}} \to P_{\mathrm{semi}} \to R_{\theta SA} \to C_{\mathrm{mech\_th}},\, V_{\mathrm{pcb}}$):** Choosing slower, higher-$R_{DS(\text{on})}$ MOSFETs (like `R_DRV_2` or `P_DRV_4`) forces lower $R_{\theta SA}$ (heavier, costlier heatsinks) to stay below $T_J = 383.15\ \mathrm{K}$, simultaneously hurting efficiency, BOM cost, and volumetric power density!
4. **Control-bandwidth vs. magnetics/EMI tension ($f_c \leftrightarrow f_{\mathrm{sw}} \leftrightarrow dv/dt$):** Demanding wider torque-loop bandwidth $f_c$ forces higher $f_{\mathrm{sw}}$, which requires faster MOSFET switching ($t_{\mathrm{sw}}$ smaller, $dv/dt$ and $di/dt$ steeper) to keep $P_{\mathrm{sw}}$ bounded—amplifying common-mode EMI displacement current $C_{\mathrm{cm}} dv/dt$ and switch-node loop overshoot $L_{\mathrm{loop}} di/dt$!

## Derivation: coupled elasticities, Steinmetz fixed-$L$ frequency scaling, and electro-thermal stability

Define the dimensionless logarithmic **elasticity** $E_y^x = (\partial y / \partial x)(x / y) = \partial \ln y / \partial \ln x$ (percent change in output $y$ per $+1\%$ change in input $x$). At fixed inductance $L$, bus voltage $V_{\mathrm{in}}$, and output $(V_{\mathrm{out}}, I_{\mathrm{out}})$, evaluate the exact switching-frequency elasticities across subsystems:

$$
E_{\Delta I_L}^{f_{\mathrm{sw}}} = -1, \qquad E_{P_{\mathrm{sw}}}^{f_{\mathrm{sw}}} = +1, \qquad E_{P_{\mathrm{gate}}}^{f_{\mathrm{sw}}} = +1, \qquad E_{f_{c,\max}}^{f_{\mathrm{sw}}} = +1.
$$

Now examine the subtle fixed-$L$ Steinmetz core-loss elasticity! Because AC flux swing scales linearly with inductor ripple ($\hat{B} = L \Delta I_L / (2 N A_e) \propto f_{\mathrm{sw}}^{-1}$), substituting $\hat{B} \propto f_{\mathrm{sw}}^{-1}$ into $P_{\mathrm{core}} \propto f_{\mathrm{sw}}^{\alpha} \hat{B}^{\beta}$ yields:

$$
P_{\mathrm{core}}(f_{\mathrm{sw}}) = P_{\mathrm{core},0}\left(\frac{f_{\mathrm{sw}}}{f_{\mathrm{sw},0}}\right)^{\alpha}\left(\frac{f_{\mathrm{sw},0}}{f_{\mathrm{sw}}}\right)^{\beta} = P_{\mathrm{core},0}\left(\frac{f_{\mathrm{sw}}}{f_{\mathrm{sw},0}}\right)^{\alpha - \beta} \implies E_{P_{\mathrm{core}}}^{f_{\mathrm{sw}}} = \alpha - \beta.
$$

For our synthetic MnZn ferrite ($\alpha = 1.50$, $\beta = 2.50$), $\alpha - \beta = -1.00$! That produces a remarkable physical result: at fixed inductance $L$, **doubling $f_{\mathrm{sw}}$ cuts ferrite core loss in HALF while DOUBLING semiconductor switching and gate loss**! Setting $dP_{\mathrm{loss}} / df_{\mathrm{sw}} = 0$ (neglecting the tiny ripple term in $P_{\mathrm{cond}}$) pinpoints the efficiency-maximizing switching frequency directly where marginal switching+gate loss balances marginal core loss:

$$
\frac{d}{df_{\mathrm{sw}}}\left[\bigl(P_{\mathrm{sw},0} + P_{\mathrm{gate},0}\bigr)\frac{f_{\mathrm{sw}}}{f_0} + P_{\mathrm{core},0}\frac{f_0}{f_{\mathrm{sw}}}\right] = 0 \implies f_{\mathrm{sw,opt}} = f_0\sqrt{\frac{P_{\mathrm{core},0}}{P_{\mathrm{sw},0} + P_{\mathrm{gate},0}}}.
$$

Next, derive the closed-form **electro-thermal feedback stability condition** when $R_{DS(\text{on})}(T_J) = R_{\mathrm{on},0}[1 + \alpha_R (T_J - T_0)]$ feeds back into $T_J = T_A + R_{\theta JA}[P_{\mathrm{fix}} + I_{\mathrm{rms}}^2 R_{DS(\text{on})}(T_J)]$. Solving explicitly for equilibrium junction temperature $T_J$ gives:

$$
T_J - T_0 = \frac{(T_A - T_0) + R_{\theta JA}\bigl(P_{\mathrm{fix}} + I_{\mathrm{rms}}^2 R_{\mathrm{on},0}\bigr)}{1 - \alpha_R\,I_{\mathrm{rms}}^2\,R_{\mathrm{on},0}\,R_{\theta JA}}.
$$

Inspect that denominator: the dimensionless electro-thermal loop gain is $G_{\mathrm{th}} \equiv \alpha_R\,I_{\mathrm{rms}}^2\,R_{\mathrm{on},0}\,R_{\theta JA}$! As long as $G_{\mathrm{th}} \ll 1$, equilibrium is stable, yet every $+1\ \mathrm{K}$ ambient rise still amplifies junction temperature by $1 / (1 - G_{\mathrm{th}}) > 1\ \mathrm{K}$! If $G_{\mathrm{th}} \to 1$, the denominator collapses to zero and the MOSFET enters destructive **thermal runaway**!

## Fully worked example

Execute three coupled perturbations starting directly from verified baseline `R_DRV_1` ($P_{\mathrm{semi},0} = 3.530\ \mathrm{W}$, $P_{\mathrm{core},0} = 1.200\ \mathrm{W}$, $\eta_0 = 98.07\%$, $T_{J,0} = 341.39\ \mathrm{K}$, $R_{\theta JA} = 8.00\ \mathrm{K/W}$):

1. **Doubling switching frequency ($f_{\mathrm{sw}}: 100.0 \to 200.0\ \mathrm{kHz}$ at fixed $L = 48.0\ \mu\mathrm{H}$):**
   - Inductor ripple halves to $\Delta I_L = 1.250\ \mathrm{A}$ ($12.5\%$, improving Link 1 margin and lowering $B_{\mathrm{pk}}$ to $212.5\ \mathrm{mT}$).
   - Squared RMS current drops slightly to $I_{\mathrm{rms}}^2 = 100 + 1.25^2 / 12 = 100.130\ \mathrm{A}^2$, giving $P_{\mathrm{cond}} = 2.003\ \mathrm{W}$, while switching and gate losses double to $P_{\mathrm{sw}} = 2.880\ \mathrm{W}$ and $P_{\mathrm{gate}} = 0.160\ \mathrm{W}$:
     $$
     P_{\mathrm{semi}}(200\ \mathrm{kHz}) = 2.003 + 2.880 + 0.160 = 5.043\ \mathrm{W} \quad (+42.8\%),
     $$
     lifting MOSFET junction temperature $+12.1\ \mathrm{K}$ to $T_J = 313.15 + 8.00(5.0426) = 353.49\ \mathrm{K}$ (still passing $\le 383.15\ \mathrm{K}$).
   - Meanwhile, Steinmetz core loss ($\alpha = 1.50, \beta = 2.50$) halves to $P_{\mathrm{core}}(200\ \mathrm{kHz}) = 1.20 / 2 = 0.600\ \mathrm{W}$, giving total loss $5.643\ \mathrm{W}$ and coupled efficiency:
     $$
     \eta(200\ \mathrm{kHz}) = 100 \times \frac{240.0}{240.0 + 5.6426} = 97.70\% \quad (\text{down } 0.37\ \text{pp from } 98.07\%).
     $$

2. **Halving switching frequency ($f_{\mathrm{sw}}: 100.0 \to 50.0\ \mathrm{kHz}$ at fixed $L = 48.0\ \mu\mathrm{H}$):**
   - Ripple doubles to $\Delta I_L = 5.00\ \mathrm{A}$ (**$50.0\% > 35.0\%$ — fails Link 1!**), $I_{\mathrm{rms}}^2 = 102.083\ \mathrm{A}^2 \implies P_{\mathrm{cond}} = 2.042\ \mathrm{W}$, $P_{\mathrm{sw}} = 0.720\ \mathrm{W}$, and $P_{\mathrm{gate}} = 0.040\ \mathrm{W}$:
     $$
     P_{\mathrm{semi}}(50\ \mathrm{kHz}) = 2.042 + 0.720 + 0.040 = 2.802\ \mathrm{W} \quad (\text{cooler } T_J = 335.56\ \mathrm{K}),
     $$
     yet core loss doubles to $2.40\ \mathrm{W}$, $B_{\mathrm{pk}}$ climbs to $250\ \mathrm{mT}$, ripple violates $35\%$, and maximum control crossover halves to $6.25\ \mathrm{kHz}$—failing integrated compliance despite cooler silicon!

3. **Hot-enclosure electro-thermal perturbation ($T_A: 313.15 \to 338.15\ \mathrm{K}$, $+25.0\ \mathrm{K}$, with $+20\%$ hot $R_{DS(\text{on})}: 0.020 \to 0.024\ \Omega$):**
   Conduction loss climbs from $2.010\ \mathrm{W}$ to $P_{\mathrm{cond,hot}} = 100.521(0.024) = 2.4125\ \mathrm{W}$, raising $P_{\mathrm{semi,hot}} = 2.4125 + 1.440 + 0.080 = 3.9325\ \mathrm{W}$ and pushing steady-state junction temperature up by **$+28.22\ \mathrm{K}$** ($+3.22\ \mathrm{K}$ extra electro-thermal compounding beyond the $+25\ \mathrm{K}$ ambient rise!):
   $$
   T_{J,\mathrm{hot}} = 338.15 + (8.00)(3.9325) = 369.61\ \mathrm{K}\ (96.5\ ^\circ\mathrm{C}).
   $$

## Regimes, transient failure modes, and bridge to identifiability

Passing a steady-state coupled synthesis balance around nominal `R_DRV_1` does **not** guarantee survival on hardware! Three localized or transient hazards routinely evade steady-state averages:
- **Locked-rotor robotic stall pulses:** A $100\ \mathrm{ms}$ mechanical jam at $2.5\times$ rated $I_q$ spikes conduction loss $6.25\times$ and requires transient $Z_\theta(t_p)$ verification (Lesson 8) and hardware overcurrent desaturation trip limits.
- **Un-clamped regenerative braking surges:** Even when steady power flows cleanly from bus to motor, rapid inertial deceleration can launch the $48\ \mathrm{V}$ bus past $60\ \mathrm{V}$ in milliseconds unless a braking chopper clamps $V_{\mathrm{bus}}$ (Lesson 12).
- **Inductive switch-node overshoot ($L_{\mathrm{loop}}\,di/dt$):** High-speed commutation across unmodeled PCB power-loop inductance drives transient avalanche spikes invisible to averaged loss tables.
- **Unidentified baseline loss split:** Notice how our $100 \to 200\ \mathrm{kHz}$ coupled prediction hinged critically on knowing how much of total baseline AC loss was switching loss ($1.52\ \mathrm{W}$) versus core loss ($1.20\ \mathrm{W}$)! If those two components were misattributed in the baseline measurement, even the **sign** of $dP_{\mathrm{loss}} / df_{\mathrm{sw}}$ reverses—the exact parameter-identifiability crisis investigated in Lesson 17!

All coupled synthesis calculations and perturbations here are `synthetic-original` teaching exercises from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, providing NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
