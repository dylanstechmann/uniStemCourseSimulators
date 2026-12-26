# Cumulative Synthesis: Coupled Estimation Noise, MPC Bandwidth, Latency Margin & Contact Compliance Balance

## Learning aims

Across Lessons 1 through 14, we formulated state-space Gramians, LQR Riccati margins, Kalman noise trade-offs, receding-horizon MPC QPs, operational-space inertia, compliant impedance passivity, Coulomb friction cones, and sampled-data delay budgets subsystem by subsystem. Inside our integrated QDD compliant manipulator audited in Lesson 15 (`R_MAN_1`), however, those five links are tightly interlocked through shared control crossover $\omega_c$, shared real-time loop latency $\tau_{\mathrm{comp}}$, shared measurement noise PSD $r_v$, and shared steady contact force $F_{\mathrm{ss}}$ multiplying lever arm $L_{\mathrm{arm}}$! Pulling a single tuning lever—extending MPC prediction horizon $N$, tolerating noisier encoder wiring, or pushing against a $5\times$ stiffer workpiece—sends cascading waves across phase margins, observer bandwidth, contact damping, and joint torque saturation.

This cumulative synthesis module links all five capstone equations into one coupled manipulator trade-off surface around baseline `R_MAN_1`, derives exact dimensionless logarithmic elasticities for delay erosion and Kalman noise scaling, evaluates three multi-subsystem perturbations quantitatively, distinguishes steady-state compliance from transient impact/saturation hazards, and builds the exact diagnostic bridge into Lesson 17's parameter-identifiability crisis.

## Cross-domain physical couplings around baseline R_MAN_1

Begin from our verified all-pass baseline rehearsal manipulator `R_MAN_1` (`assignments/capstone-rehearsal.csv`): $\omega_c = 25.0\ \mathrm{rad/s}$, $\mathrm{PM}_0 = 60.0^\circ$, $T_s = 4.00\ \mathrm{ms}$, $\tau_{\mathrm{comp}} = 3.00\ \mathrm{ms}$, $t_{\mathrm{qp}} = 2.00\ \mathrm{ms}$ ($\tau_{\mathrm{eff}} = 5.00\ \mathrm{ms}$, $\mathrm{PM}_{\mathrm{eff}} = 52.84^\circ$, $u_{\mathrm{QP}} = 50.0\%$); $a_e = 5.00\ \mathrm{s^{-1}}$, $q_w = 30.00\ \mathrm{mm^2/s}$, $r_v = 0.0500\ \mathrm{mm^2\cdot s}$ ($L_\infty = 20.00\ \mathrm{s^{-1}}$, $\sigma_x = 1.000\ \mathrm{mm}$); $M_x = 2.00\ \mathrm{kg}$, $K_v = 800.0\ \mathrm{N/m}$, $B_v = 64.0\ \mathrm{N\cdot s/m}$, $K_e = 2400.0\ \mathrm{N/m}$, $x_d = 25.0\ \mathrm{mm}$ ($K_{\mathrm{eq}} = 600.0\ \mathrm{N/m}$, $F_{\mathrm{ss}} = 15.00\ \mathrm{N}$, $\zeta_{\mathrm{imp}} = 0.800$); $F_n = 20.0\ \mathrm{N}$, $F_t = 6.00\ \mathrm{N}$, $\mu_s = 0.600$, $L_{\mathrm{arm}} = 0.300\ \mathrm{m}$, $\tau_{\mathrm{ext}} = 2.50\ \mathrm{N\cdot m}$, $\tau_{\max} = 10.0\ \mathrm{N\cdot m}$ ($\mathrm{SF}_{\mathrm{slip}} = 2.00$, $\tau_{\mathrm{req}} = 7.00\ \mathrm{N\cdot m}$, $u_\tau = 70.00\%$); $C_{\mathrm{BOM}} = 820.0\ \mathrm{CU}$, $\rho_\tau = 5.00\ \mathrm{N\cdot m/kg}$.

Four coupled engineering loops lock these subsystems together:

1. **MPC foresight vs. latency stability loop ($N \to t_{\mathrm{qp}}, \tau_{\mathrm{comp}} \to \mathrm{PM}_{\mathrm{eff}}, u_{\mathrm{QP}}$):** Extending prediction horizon $N$ deepens constraint foresight (preventing myopic failure like Lab 2 row `H6`), yet increases banded QP solve time $t_{\mathrm{qp}}$ and compute delay $\tau_{\mathrm{comp}}$ linearly—simultaneously eroding closed-loop phase margin $\mathrm{PM}_{\mathrm{eff}}$ and pushing real-time CPU utilization $u_{\mathrm{QP}}$ past $70\%$.
2. **Sensor-noise estimation-to-control cascade ($r_v \to \sigma_x, L_\infty \to \text{LQG margin}$):** Raising measurement noise PSD $r_v$ degrades Kalman position RMSE $\sigma_x$ mildly, yet slashes Kalman filter bandwidth $L_\infty$ twice as rapidly—injecting observer phase lag that erodes LQG closed-loop robustness (Lesson 5) well before raw RMSE breaches $1.50\ \mathrm{mm}$!
3. **Contact-stiffness to actuator-saturation cascade ($K_e, K_v \to F_{\mathrm{ss}}, \zeta_{\mathrm{contact}} \to \tau_{\mathrm{req}}, u_\tau$):** Pressing into a stiffer workpiece $K_e$ increases series stiffness $K_{\mathrm{eq}}$ and steady contact force $F_{\mathrm{ss}}$, simultaneously lowering in-contact damping ratio $\zeta_{\mathrm{contact}}$ and pushing Link 4 shoulder torque utilization $u_\tau = 100(\tau_{\mathrm{ext}} + L_{\mathrm{arm}} F_{\mathrm{ss}}) / \tau_{\max}$ straight past its $80\%$ continuous headroom!
4. **Virtual stiffness Pareto tension ($K_v \leftrightarrow \text{tracking accuracy vs. contact passivity}$):** Lowering virtual stiffness $K_v$ cushions contact impacts, preserves torque headroom, and stays well inside Colgate's sampled-data passivity limit ($K_v < 2 b_{\mathrm{phys}} / T_s$), yet sacrifices free-space disturbance rejection stiffness against unmodeled cable drag or payload sag.

## Derivation: logarithmic elasticities and cross-link sensitivity gains

Define dimensionless logarithmic **elasticity** $E_y^x \equiv (\partial y / \partial x)(x / y) = \partial \ln y / \partial \ln x$. Evaluate exact elasticities across Links 1–4:

### 1. Delay phase-margin erosion elasticity

Because $\Delta\phi_{\mathrm{delay}} = \omega_c\,(T_s / 2 + \tau_{\mathrm{comp}}) = \omega_c\,\tau_{\mathrm{eff}}$, phase loss carries exact **unit elasticity** with respect to both crossover bandwidth and total effective delay:

$$
E_{\Delta\phi}^{\omega_c} = +1, \qquad E_{\Delta\phi}^{\tau_{\mathrm{eff}}} = +1.
$$

Doubling either bandwidth $\omega_c$ or effective loop delay $\tau_{\mathrm{eff}}$ doubles phase-margin loss identically!

### 2. Kalman noise elasticities ($a_e = 0$ random-walk limit)

In the pure random-walk limit ($a_e = 0$, Lab 1), steady-state Kalman RMSE $\sigma_x = (q_w r_v)^{1/4}$ and Kalman gain bandwidth $L_\infty = (q_w / r_v)^{1/2}$ yield asymmetric power-law elasticities:

$$
E_{\sigma_x}^{q_w} = +\frac{1}{4}, \qquad E_{\sigma_x}^{r_v} = +\frac{1}{4}, \qquad E_{L_\infty}^{q_w} = +\frac{1}{2}, \qquad E_{L_\infty}^{r_v} = -\frac{1}{2}.
$$

Look at the factor-of-two magnitude gap between $+1/4$ and $-1/2$: quadrupling sensor noise $r_v$ increases RMSE $\sigma_x$ by only $+41\%$ ($4^{1/4} = 1.414$), yet slashes observer bandwidth $L_\infty$ by **$-50\%$** ($4^{-1/2} = 0.500$)! With nonzero damping $a_e > 0$ (as in `R_MAN_1`), the $-a_e$ shift drops $L_\infty$ even more steeply!

### 3. Contact-to-torque cross-link sensitivity

Differentiating series stiffness $K_{\mathrm{eq}} = K_v K_e / (K_v + K_e)$ with respect to environment stiffness $K_e$ gives:

$$
E_{K_{\mathrm{eq}}}^{K_e} = \frac{K_v}{K_v + K_e}, \qquad \frac{\partial u_\tau}{\partial F_{\mathrm{ss}}} = \frac{100\,L_{\mathrm{arm}}}{\tau_{\max}}.
$$

On `R_MAN_1`, every $+1.00\ \mathrm{N}$ rise in contact force adds $+3.00$ percentage points directly to shoulder torque utilization!

## Fully worked example

Execute three coupled perturbations starting from verified all-pass baseline `R_MAN_1`:

1. **MPC latency surge ($\tau_{\mathrm{comp}}: 3.00 \to 13.0\ \mathrm{ms}$ at fixed $\omega_c = 25.0\ \mathrm{rad/s}$, $T_s = 4.00\ \mathrm{ms}$):**
   Total effective delay triples from $5.00\ \mathrm{ms}$ to $\tau_{\mathrm{eff}} = 2.00 + 13.0 = 15.0\ \mathrm{ms}$ ($0.0150\ \mathrm{s}$), tripling phase erosion to $\Delta\phi = 25.0(0.0150)(180 / \pi) = 21.49^\circ$:
   $$
   \mathrm{PM}_{\mathrm{eff}}(13.0\ \mathrm{ms}) = 60.0 - 21.49 = 38.51^\circ \quad (\text{fails } \ge 40.0^\circ\text{!}).
   $$
   (Under a moderate latency rise to $\tau_{\mathrm{comp}} = 7.00\ \mathrm{ms}$, $\tau_{\mathrm{eff}} = 9.00\ \mathrm{ms}$ yields $\Delta\phi = 12.89^\circ$ and $\mathrm{PM}_{\mathrm{eff}} = 47.11^\circ$, still clearing $40.0^\circ$.)

2. **Fourfold encoder noise degradation ($r_v: 0.0500 \to 0.2000\ \mathrm{mm^2\cdot s}$ at $a_e = 5.00\ \mathrm{s^{-1}}$, $q_w = 30.00\ \mathrm{mm^2/s}$):**
   $$
   L_\infty = -5.00 + \sqrt{25.0 + \frac{30.00}{0.2000}} = -5.00 + \sqrt{175.0} = -5.00 + 13.229 = 8.229\ \mathrm{s^{-1}} \quad (\text{fails } \ge 10.0\ \mathrm{s^{-1}}!),
   $$
   while RMSE rises moderately from $1.000\ \mathrm{mm}$ to $\sigma_x = \sqrt{0.2000 \times 8.229} = 1.283\ \mathrm{mm}$ (still passing $\le 1.50\ \mathrm{mm}$!). Dual-sided Link 2 screening catches the sluggish observer before RMSE alarms!

3. **Fivefold stiffer workpiece cascade ($K_e: 2400.0 \to 12{,}000.0\ \mathrm{N/m}$ at $K_v = 800.0\ \mathrm{N/m}$, $x_d = 25.0\ \mathrm{mm}$):**
   Series stiffness rises from $600.0$ to $K_{\mathrm{eq}} = (800 \times 12000) / 12800 = 750.0\ \mathrm{N/m}$, pushing steady contact force from $15.00$ to $F_{\mathrm{ss}} = 18.75\ \mathrm{N}$ (still clearing Link 3's $25.0\ \mathrm{N}$ ceiling!). Propagating $F_{\mathrm{ss}} = 18.75\ \mathrm{N}$ into Link 4, however, adds $+1.125\ \mathrm{N\cdot m}$ of lever torque:
   $$
   \tau_{\mathrm{req}} = 2.50 + (0.300)(18.75) = 8.125\ \mathrm{N\cdot m} \implies u_\tau = 100\,\frac{8.125}{10.0} = 81.25\% \quad (\text{fails } \le 80.0\%!),
   $$
   while simultaneously dropping in-contact damping ratio from $0.400$ down to $\zeta_{\mathrm{contact}} = 64.0 / (2\sqrt{2 \times 12800}) = 0.200$!

## Regimes, transient failure modes, and bridge to identifiability

Clearing steady-state coupled screens on `R_MAN_1` never guarantees safe transient behavior on real hardware! Three localized dynamics evade static screening:
- **Rigid impact impulse spikes:** Approaching a stiff table at nonzero velocity $v_0$ injects kinetic impact impulse proportional to $\sqrt{M_x K_e}\,v_0$ before digital feedback responds.
- **Transient saturation and integrator windup:** Sudden disturbance impulses can transiently pin a joint at $100\%$ torque even when steady utilization sits at $70\%$.
- **Structural link/gearbox flexibility:** Unmodeled $15\text{–}40\ \mathrm{Hz}$ joint compliance can interact with high crossover $\omega_c$ and trigger limit cycles.
- **Unidentified baseline resistance split:** Notice how predicting whether doubling penetration depth $x_d$ will breach torque or force ceilings hinged completely on knowing how much of baseline steady push resistance came from **elastic contact stiffness $K_{\mathrm{eq}}$** versus **constant Coulomb guide/contact friction $F_c$**! If those two mechanisms are confounded in a single baseline test, redesigning penetration or stiffness can backfire—launching directly into Lesson 17's identifiability audit!

All compliant-manipulation models, datasets, QDD BOM figures, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
