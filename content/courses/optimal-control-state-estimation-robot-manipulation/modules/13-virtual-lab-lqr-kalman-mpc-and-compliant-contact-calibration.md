# Virtual Lab: Synthetic LQR/Kalman Riccati, MPC Horizon & Compliant Contact-Force Calibration

## Learning aims

Textbook Riccati equations, banded QP scaling laws, and series-spring contact formulas look deceptively tidy until you inherit real—or realistically structured—robotic testbed logs plagued by dropped CAN/RTOS telemetry frames, unmodeled encoder bias offsets, myopic short-horizon MPC failures, and rigid-wall sampled-data contact chatter. Pushing every row of a characterization CSV blindly into an unweighted linear fit extracts corrupted process-noise covariance $q_w$, distorted QP timing coefficients, and wildly biased surface stiffness $K_{\mathrm{eq}}$ that destabilize downstream controllers.

This virtual laboratory builds disciplined robotics metrology across three `synthetic-original` CSV tables stored in `labs/`:
1. `labs/lqr-kalman-riccati-synthetic.csv` — steady-state random-walk Kalman filter variance $P_\infty$ and gain bandwidth $L_\infty$ sweep across sensor noise $r_v$, probing process-noise calibration $q_w$ and unmodeled sensor-bias breakdown;
2. `labs/mpc-horizon-qp-synthetic.csv` — banded sparse QP MPC solve time $t_{\mathrm{qp}}$ and closed-loop tracking cost $J_{\mathrm{cl}}$ sweep across horizon $N$, probing linear $O(N)$ scaling and short-horizon terminal-cost breakdown;
3. `labs/impedance-contact-force-synthetic.csv` — compliant manipulator steady normal force $F_{\mathrm{ss}}$ and tangential slip limit $F_{t,\max}$ sweep across penetration $x_d$, probing series stiffness $K_{\mathrm{eq}}$ and rigid-wall Colgate passivity breakdown.

Each dataset intentionally contains **one missing telemetry observation** (`K4`, `H4`, `C4`) and **one out-of-regime physical breakdown point** (`K6`, `H6`, `C6`). Your objective is to apply physical regime gates *before* parameter fitting, preserve missing raw cells strictly un-imputed with separately labeled forecasts, and quantify breakdown residuals cleanly.

## Virtual-lab data hygiene and synthetic provenance

Every row across all three CSV tables carries `data_status = synthetic-original`. No external bench logs, commercial F/T sensor captures, or third-party robot telemetry were imported. Two non-negotiable metrology integrity rules govern every calculation in this module:

- **Rule 1 — Preserve blank observations strictly un-imputed:** Dropped packets (`K4` at $r_v = 0.2500\ \mathrm{mm^2\cdot s}$, `H4` at $N = 20$, and `C4` at $x_d = 20.0\ \mathrm{mm}$) represent real logging dropouts. Never zero-fill empty cells, never overwrite measured columns with fitted predictions, and never drop the row silently! Leave raw measured cells blank and report forecasts in a separately labeled `model_predicted` column.
- **Rule 2 — Quarantine physical regime breakdowns before regression:** Linearizing a calibration law works strictly inside its regime of validity. Inspect operating metadata (`bias_mm`, `terminal_P`, and `K_e_N_m`) to gate out biased row `K6`, myopic no-$P_f$ row `H6`, and rigid-anvil chatter row `C6` before extracting model parameters.

## Derivation: linearized calibration maps and breakdown diagnostics

### Lab 1 — Kalman steady-state CARE calibration & bias-variance MSE breakdown (`labs/lqr-kalman-riccati-synthetic.csv`)

For a pure random-walk position process $\dot{x} = w$ ($a_e = 0$, process noise PSD $q_w$) observed with zero-mean white noise $r_v$, Lesson 4's scalar estimator CARE ($q_w - P_\infty^2 / r_v = 0$) linearizes cleanly in $\sqrt{r_v}$:

$$
P_\infty(r_v) = \sqrt{q_w}\,\sqrt{r_v}, \qquad L_\infty(r_v) = \frac{P_\infty}{r_v} = \sqrt{\frac{q_w}{r_v}}.
$$

Regressing $P_\infty$ on $\sqrt{r_v}$ across clean zero-bias rows passes straight through the origin with slope $\sqrt{q_w}$, recovering $q_w$ immediately! Whenever an unmodeled constant sensor bias $b \neq 0$ contaminates measurements, the exact bias–variance decomposition inflates empirical mean squared error above the Riccati variance:

$$
\mathrm{MSE}_{\mathrm{emp}} = P_\infty + b^2,
$$

simultaneously breaking zero-mean innovation whiteness!

### Lab 2 — Banded QP $O(N)$ runtime scaling & terminal-$P_f$ gate (`labs/mpc-horizon-qp-synthetic.csv`)

A sparse banded Riccati interior-point QP solver executes fixed per-tick setup overhead $t_0$ plus linear stagewise factorization work $c_N$ per horizon step:

$$
t_{\mathrm{qp}}(N) = t_0 + c_N\,N.
$$

With terminal DARE cost $P_f$ enabled (`terminal_P = yes`), closed-loop receding-horizon cost $J_{\mathrm{cl}}$ converges rapidly to the infinite-horizon LQR floor $J^*$. Stripping $P_f$ at myopic short horizon (`N = 2`, `terminal_P = no`) breaks recursive feasibility near torque bounds (Lesson 8) and sends $J_{\mathrm{cl}}$ soaring!

### Lab 3 — Compliant series stiffness & rigid-wall chatter gate (`labs/impedance-contact-force-synthetic.csv`)

Inside the passive linear contact regime on fixture stiffness $K_e$ with virtual stiffness $K_v$ and static friction $\mu_s$:

$$
F_{\mathrm{ss}}(x_d) = K_{\mathrm{eq}}\,x_d = \left(\frac{K_v\,K_e}{K_v + K_e}\right) x_d, \qquad F_{t,\max}(x_d) = \mu_s\,F_{\mathrm{ss}}(x_d).
$$

Switching to a rigid steel anvil ($K_e = 50{,}000\ \mathrm{N/m}$) violates Colgate's discrete-time passivity bound, exciting contact chatter that spikes peak impact force well above static $K_{\mathrm{eq}} x_d$ while micro-bouncing collapses tangential traction below $\mu_s F_{\mathrm{ss}}$.

## Fully worked example

Reconcile all three synthetic CSV files row by row and verify every parameter, blank forecast, and breakdown residual:

1. **Table 1 (`labs/lqr-kalman-riccati-synthetic.csv`, $q_w = 16.00\ \mathrm{mm^2/s}$):**
   - Clean zero-bias rows: `K1` ($r_v = 0.0400,\; P_\infty = 0.800\ \mathrm{mm^2},\; L_\infty = 20.00\ \mathrm{s^{-1}}$), `K2` ($0.0900,\; 1.200,\; 13.333$), `K3` ($0.1600,\; 1.600,\; 10.000$), and `K5` ($0.6400,\; 3.200,\; 5.000$). Every clean row satisfies $P_\infty / \sqrt{r_v} = 4.000\ \mathrm{mm\cdot s^{-1/2}}$, recovering exact $q_w = 4.000^2 = 16.00\ \mathrm{mm^2/s}$.
   - Blank row `K4` ($r_v = 0.2500\ \mathrm{mm^2\cdot s}$): measured cells remain blank; labeled CARE forecast is:
     $$
     P_{\infty,\mathrm{pred}}(\mathrm{K4}) = \sqrt{(16.00)(0.2500)} = 2.000\ \mathrm{mm^2}, \qquad L_{\infty,\mathrm{pred}}(\mathrm{K4}) = \frac{2.000}{0.2500} = 8.000\ \mathrm{s^{-1}}.
     $$
     (At $r_v = 0.3600\ \mathrm{mm^2\cdot s}$, the same model predicts $P_\infty = 2.400\ \mathrm{mm^2}$.)
   - Breakdown row `K6` ($r_v = 0.1600$, unmodeled bias $b = 2.50\ \mathrm{mm}$): zero-bias CARE predicts $1.600\ \mathrm{mm^2}$, while empirical MSE climbs to:
     $$
     \mathrm{MSE}_{\mathrm{emp}}(\mathrm{K6}) = 1.600 + (2.50)^2 = 1.600 + 6.250 = 7.850\ \mathrm{mm^2},
     $$
     proving why `K6` must be quarantined prior to fitting $q_w$!

2. **Table 2 (`labs/mpc-horizon-qp-synthetic.csv`, $T_s = 5.00\ \mathrm{ms}$):**
   - Clean terminal-$P_f$ rows: `H1` ($N = 5,\; 1.000\ \mathrm{ms},\; J = 12.04$), `H2` ($10,\; 1.600,\; 12.01$), `H3` ($15,\; 2.200,\; 12.00$), and `H5` ($25,\; 3.400,\; 12.00$). Exact linear fit gives $c_N = (3.400 - 1.000) / (25 - 5) = 0.120\ \mathrm{ms/step}$ and $t_0 = 1.000 - 5(0.120) = 0.400\ \mathrm{ms}$.
   - Blank row `H4` ($N = 20$): measured cells stay blank; labeled prediction is:
     $$
     t_{\mathrm{qp,pred}}(20) = 0.400 + 0.120(20) = 2.800\ \mathrm{ms}, \qquad J_{\mathrm{cl,pred}} = 12.00.
     $$
   - Breakdown row `H6` ($N = 2$, `terminal_P = no`): runtime sits on the $O(N)$ line ($0.640\ \mathrm{ms}$), yet removing $P_f$ blows closed-loop cost up to $J_{\mathrm{cl}} = 48.60$ ($> 4\times$ the LQR floor!).

3. **Table 3 (`labs/impedance-contact-force-synthetic.csv`, $K_v = 800.0\ \mathrm{N/m}$, $K_e = 2400.0\ \mathrm{N/m}$, $\mu_s = 0.500$):**
   - Clean compliant rows: `C1` ($5.0\ \mathrm{mm},\; 3.000\ \mathrm{N},\; 1.500\ \mathrm{N}$), `C2` ($10.0,\; 6.000,\; 3.000$), `C3` ($15.0,\; 9.000,\; 4.500$), and `C5` ($30.0,\; 18.000,\; 9.000$), recovering exact $K_{\mathrm{eq}} = 600.0\ \mathrm{N/m}$ and $\mu_s = 0.500$.
   - Blank row `C4` ($x_d = 20.0\ \mathrm{mm}$): raw cells stay blank; labeled predictions are:
     $$
     F_{\mathrm{ss,pred}}(\mathrm{C4}) = 600.0(0.0200) = 12.00\ \mathrm{N}, \qquad F_{t,\max,\mathrm{pred}} = 0.500(12.00) = 6.00\ \mathrm{N}.
     $$
   - Breakdown row `C6` ($K_e = 50{,}000\ \mathrm{N/m}$, $x_d = 20.0\ \mathrm{mm}$): static series theory predicts $(800 \times 50000 / 50800)(0.020) = 15.75\ \mathrm{N}$, whereas sampled-data chatter spikes measured peak impact force to $34.80\ \mathrm{N}$ ($+19.05\ \mathrm{N}$ excess!) and drops usable shear to $4.20\ \mathrm{N}$.

## Regimes and model breakdown

Three diagnostic caveats persist beyond clean row gating:
- **Online bias estimation:** When persistent sensor bias appears (like `K6`), augmenting the Kalman state with $b_{k+1} = b_k + w_b$ tracks slow zero-drift online whenever $(A_{\mathrm{aug}}, C_{\mathrm{aug}})$ stays observable.
- **Worst-case vs. mean QP timing:** Real-time control deadlines depend on maximum active-set iteration counts rather than average `t_qp_ms` values logged under mild disturbances.
- **Non-operational virtual-lab scope:** All CSV datasets are `synthetic-original` teaching fixtures and confer zero hardware safety or regulatory qualification.

All compliant-manipulation models, datasets, QDD BOM figures, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
