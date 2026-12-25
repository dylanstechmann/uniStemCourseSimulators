# Capstone Project Guide: Synthetic Autonomous Lab-Deck Vision, Stereo & Motion-Planning Audit

## Project purpose

This optional, ungraded capstone project integrates single-camera reprojection geometry, stereo quadratic depth uncertainty, ArUco fiducial lever-arm registration, RANSAC robust pose-estimation compute latency, discrete Image-Based Visual Servoing (IBVS) stability margins, Configuration-Space (C-space) obstacle clearance, trapezoidal pick-and-place trajectory timing, and yield-adjusted open-hardware BOM economics into one transparent, end-to-end engineering design audit. The instructional scenario screens synthetic open-hardware stereo-guided microplate transfer cells conceived for a fictional university hobby and STEM teaching bench. No physical robot hardware, commercial automation supplier, ISO-10218 physical robot safety certification, live actuator authorization, clinical laboratory automation validation, academic credit, or HR credentialing is represented. Your deliverable is a verified five-link quantitative screening table paired with a clear engineering audit memo documenting per-link pass/fail flags, variance drivers, coupled perturbation sensitivities, calibration identifiability limits, and explicit non-operational boundaries.

## Data and provenance

Two original synthetic CSV files in `assignments/` support the capstone workflow:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal lab-cell designs (`R_CELL_1` and `R_CELL_2`) so you can validate every formula and unit conversion line by line against the independent worked calculations in `assignments/capstone-worked-example.md`.
- `assignments/capstone-candidates.csv` supplies four evaluation lab-cell candidates (`P_CELL_1` through `P_CELL_4`), engineered so that distinct failing candidates expose isolated perception, compute, control, clearance, and economic bottlenecks while exactly one evaluation candidate passes all five synthetic screens cleanly.

Both CSV tables share the exact $26$-column schema: `candidate_id`, `data_status`, `focal_px`, `baseline_m`, `standoff_m`, `reproj_rmse_px`, `disp_noise_px`, `tag_psi_mrad`, `deck_ext_mm`, `arm_rep_mm`, `inlier_ratio_w`, `ransac_ms_per_iter`, `ibvs_lambda_s`, `depth_ratio_rho`, `frame_Ts_s`, `corridor_gap_mm`, `robot_rad_mm`, `move_span_m`, `vmax_m_s`, `amax_m_s2`, `batch_N`, `fixed_cost_CU`, `var_cost_CU`, `yield_frac`, `buy_price_CU`, and `notes`. Every row is explicitly tagged `synthetic-original`.

## Derivation: the five coupled perception-to-grasp screening links

Evaluate every candidate cell independently across all five engineering links—never averaging or blending separate perception, control, clearance, and cost failures into one opaque composite score:

1. **Link 1 — Coupled 3D perception-to-grasp positioning error budget ($\varepsilon_{\mathrm{grasp}}$):**
   Four independent physical error terms combine in quadrature to predict 3D grasp uncertainty (in millimeters) at a target microplate well:
   - *Monocular lateral reprojection uncertainty:* mapping camera reprojection RMSE $e_{\mathrm{rms}}$ ($\mathrm{px}$) at standoff $Z$ ($\mathrm{m}$) and focal length $f$ ($\mathrm{px}$) onto the deck gives $\varepsilon_{\mathrm{lat}} = 1000\, Z\, e_{\mathrm{rms}} / f$ ($\mathrm{mm}$).
   - *Stereo quadratic depth uncertainty:* from baseline $B$ ($\mathrm{m}$) and sub-pixel disparity matching noise $\delta d$ ($\mathrm{px}$), $\delta z = 1000\, Z^2\, \delta d / (f B)$ ($\mathrm{mm}$).
   - *Fiducial angular lever-arm extrapolation error:* projecting ArUco yaw uncertainty $\sigma_\psi$ ($\mathrm{mrad}$) across deck offset $L_{\mathrm{ext}}$ ($\mathrm{mm}$) yields $\varepsilon_{\mathrm{reg}} = L_{\mathrm{ext}}\, \sigma_\psi \times 10^{-3}$ ($\mathrm{mm}$).
   - *Manipulator mechanical repeatability:* static arm positioning repeatability $\varepsilon_{\mathrm{arm}}$ ($\mathrm{mm}$).

   Summing variances in quadrature yields the total 3D grasp positioning error budget:
   $$
   \varepsilon_{\mathrm{grasp}} = \sqrt{\varepsilon_{\mathrm{lat}}^2 + \delta z^2 + \varepsilon_{\mathrm{reg}}^2 + \varepsilon_{\mathrm{arm}}^2}\ [\mathrm{mm}].
   $$
   *Synthetic screen:* $\varepsilon_{\mathrm{grasp}} \le 2.50\ \mathrm{mm}$ (instructional chamfer-clearance teaching gate for synthetic $9.0\ \mathrm{mm}$-pitch labware).

2. **Link 2 — Continuous 99% P4P RANSAC pose-estimation compute latency ($t_{\mathrm{RANSAC}}$):**
   For a $4$-point minimal solver ($s = 4$, planar homography or P4P) operating under clutter inlier fraction $w \in (0, 1)$ at confidence $p = 0.99$ and per-iteration hypothesis verification time $\tau_{\mathrm{iter}}$ ($\mathrm{ms}$), evaluate the continuous theoretical iteration budget and latency:
   $$
   N_{\mathrm{req}} = \frac{\ln(1 - 0.99)}{\ln\!\left(1 - w^4\right)}, \qquad t_{\mathrm{RANSAC}} = N_{\mathrm{req}}\, \tau_{\mathrm{iter}}\ [\mathrm{ms}].
   $$
   Using the continuous value of $N_{\mathrm{req}}$ keeps sensitivity derivatives smooth across all spreadsheet and script implementations.
   *Synthetic screen:* $t_{\mathrm{RANSAC}} \le 20.0\ \mathrm{ms}$ (fits cleanly inside half of a $40\ \mathrm{ms}$ frame period at $25\ \mathrm{Hz}$).

3. **Link 3 — Discrete IBVS closed-loop stability margin under depth bias ($\eta_{\mathrm{IBVS}}$):**
   Under zero-order-hold digital framing at period $T_s$ ($\mathrm{s}$), proportional visual-servoing gain $\lambda$ ($\mathrm{s}^{-1}$), and worst-case depth-overestimation ratio $\rho_Z = \hat{Z} / Z$, the effective discrete error-contraction step is
   $$
   \eta_{\mathrm{IBVS}} = \lambda\, \rho_Z\, T_s.
   $$
   Recall from Lesson 7 that $0 < \eta_{\mathrm{IBVS}} \le 1.00$ ensures smooth monotonic overdamped convergence without frame-to-frame sign reversal, whereas $1.00 < \eta_{\mathrm{IBVS}} < 2.00$ induces oscillatory overshoot near delicate labware and $\eta_{\mathrm{IBVS}} \ge 2.00$ diverges unstably.
   *Synthetic screen:* $\eta_{\mathrm{IBVS}} \le 1.00$.

4. **Link 4 — C-space corridor clearance margin and trapezoidal motion time ($c_{\mathrm{margin}}$, $T_{\mathrm{move}}$):**
   From open physical edge-to-edge corridor gap $W_{\mathrm{gap}}$ ($\mathrm{mm}$) and gripper-wrist bounding radius $r_{\mathrm{rob}}$ ($\mathrm{mm}$), compute the one-sided C-space clearance margin along the corridor centerline. Simultaneously check the trapezoidal cruise feasibility condition $\Delta s \ge v_{\max}^2 / a_{\max}$ and compute rest-to-rest transfer time across span $\Delta s$ ($\mathrm{m}$) under speed $v_{\max}$ ($\mathrm{m/s}$) and acceleration $a_{\max}$ ($\mathrm{m/s^2}$):
   $$
   c_{\mathrm{margin}} = \frac{W_{\mathrm{gap}}}{2} - r_{\mathrm{rob}}\ [\mathrm{mm}], \qquad T_{\mathrm{move}} = \frac{\Delta s}{v_{\max}} + \frac{v_{\max}}{a_{\max}}\ [\mathrm{s}].
   $$
   *Synthetic screen:* $c_{\mathrm{margin}} \ge 10.0\ \mathrm{mm}$ AND $T_{\mathrm{move}} \le 2.20\ \mathrm{s}$.

5. **Link 5 — Open-hardware yield-adjusted BOM cost-reduction factor ($F_{\mathrm{cost}}$):**
   Amortizing fixed engineering and calibration-jig cost $C_{\mathrm{fix}}$ across batch size $N_{\mathrm{batch}}$ and scaling variable hardware/assembly cost $c_{\mathrm{var}}$ by build yield $Y$ against commercial reference price $P_{\mathrm{buy}}$ (all in synthetic unitless $\mathrm{CU}$):
   $$
   c_{\mathrm{unit}} = \frac{C_{\mathrm{fix}}}{N_{\mathrm{batch}}} + \frac{c_{\mathrm{var}}}{Y}, \qquad F_{\mathrm{cost}} = \frac{P_{\mathrm{buy}}}{c_{\mathrm{unit}}}.
   $$
   *Synthetic screen:* $F_{\mathrm{cost}} \ge 3.00\ \text{fold}$.

All five limits are instructional benchmarks designed to illuminate coupled engineering sensitivities; they are not industrial safety standards, procurement specifications, or clinical release criteria.

## Fully worked example

Walk completely through rehearsal candidate `R_CELL_1` from `assignments/capstone-rehearsal.csv` to verify every conversion before auditing `R_CELL_2` and `P_CELL_1`–`P_CELL_4`:

- **Link 1 (3D Grasp Error Budget):** Inputs $f = 1200.0\ \mathrm{px}$, $B = 0.120\ \mathrm{m}$, $Z = 0.80\ \mathrm{m}$, $e_{\mathrm{rms}} = 0.30\ \mathrm{px}$, $\delta d = 0.20\ \mathrm{px}$, $\sigma_\psi = 1.50\ \mathrm{mrad}$, $L_{\mathrm{ext}} = 200.0\ \mathrm{mm}$, $\varepsilon_{\mathrm{arm}} = 0.25\ \mathrm{mm}$:
  $$
  \varepsilon_{\mathrm{lat}} = \frac{1000(0.80)(0.30)}{1200.0} = 0.200\ \mathrm{mm}, \qquad \delta z = \frac{1000(0.80^2)(0.20)}{1200.0(0.120)} = 0.889\ \mathrm{mm},
  $$
  $$
  \varepsilon_{\mathrm{reg}} = 200.0(1.50) \times 10^{-3} = 0.300\ \mathrm{mm}, \qquad \varepsilon_{\mathrm{grasp}} = \sqrt{0.200^2 + 0.889^2 + 0.300^2 + 0.250^2} = 0.991\ \mathrm{mm} \le 2.50\ \mathrm{mm}.
  $$
  Notice that even in this clean design, stereo depth error $\delta z$ already contributes $0.889^2 / 0.991^2 = 80.4\%$ of total grasp variance!
- **Link 2 (RANSAC Compute Latency):** With $w = 0.50$ ($w^4 = 0.0625$) and $\tau_{\mathrm{iter}} = 0.12\ \mathrm{ms}$:
  $$
  N_{\mathrm{req}} = \frac{\ln(0.01)}{\ln(1 - 0.0625)} = 71.36, \qquad t_{\mathrm{RANSAC}} = 71.36 \times 0.12 = 8.56\ \mathrm{ms} \le 20.0\ \mathrm{ms}.
  $$
- **Link 3 (IBVS Stability Margin):** With $\lambda = 8.0\ \mathrm{s}^{-1}$, $\rho_Z = 1.25$, and $T_s = 0.040\ \mathrm{s}$:
  $$
  \eta_{\mathrm{IBVS}} = 8.0 \times 1.25 \times 0.040 = 0.400 \le 1.00.
  $$
- **Link 4 (C-Space Clearance & Motion Time):** Verify $\Delta s = 0.48\ \mathrm{m} \ge 0.40^2 / 0.80 = 0.20\ \mathrm{m}$:
  $$
  c_{\mathrm{margin}} = \frac{130.0}{2} - 45.0 = 20.0\ \mathrm{mm} \ge 10.0\ \mathrm{mm}, \qquad T_{\mathrm{move}} = \frac{0.48}{0.40} + \frac{0.40}{0.80} = 1.70\ \mathrm{s} \le 2.20\ \mathrm{s}.
  $$
- **Link 5 (Open-Hardware Cost Reduction):** With $N_{\mathrm{batch}} = 10$, $C_{\mathrm{fix}} = 1500.0\ \mathrm{CU}$, $c_{\mathrm{var}} = 450.0\ \mathrm{CU}$, $Y = 0.90$, $P_{\mathrm{buy}} = 2600.0\ \mathrm{CU}$:
  $$
  c_{\mathrm{unit}} = \frac{1500.0}{10} + \frac{450.0}{0.90} = 150.0 + 500.0 = 650.00\ \mathrm{CU}, \qquad F_{\mathrm{cost}} = \frac{2600.0}{650.00} = 4.00\ \text{fold} \ge 3.00\ \text{fold}.
  $$

Rehearsal candidate `R_CELL_1` passes all five links cleanly. By contrast, rehearsal candidate `R_CELL_2` keeps identical motion clearance and BOM economics (passing Links 4 and 5) while failing Links 1 ($\varepsilon_{\mathrm{grasp}} = 4.581\ \mathrm{mm}$), 2 ($t_{\mathrm{RANSAC}} = 36.55\ \mathrm{ms}$), and 3 ($\eta_{\mathrm{IBVS}} = 1.320$)—confirming that passing hardware cost and clearance screens never rescues degraded stereo geometry, cluttered RANSAC starvation, or over-gained IBVS loops. Among evaluation candidates `P_CELL_1`–`P_CELL_4`, `P_CELL_2` uniquely passes all five links, while `P_CELL_1` fails solely on Link 1 ($\varepsilon_{\mathrm{grasp}} = 3.599\ \mathrm{mm}$ due to $Z = 1.60\ \mathrm{m}$ standoff—rescuable in Lesson 16!).

## Self-assessment milestones (Case Studio M1–M5)

- **M1 (Pipeline construction):** Implement all five links in a reproducible script or spreadsheet, check millimeter/second conversions, verify trapezoidal cruise feasibility, and record `synthetic-original` provenance.
- **M2 (Rehearsal reconciliation):** Reproduce `R_CELL_1` and `R_CELL_2` against `assignments/capstone-worked-example.md` and report exact per-link pass/fail tables without hiding failures in averages.
- **M3 (Candidate evaluation & variance budgeting):** Evaluate `P_CELL_1` through `P_CELL_4`, confirm `P_CELL_2` as the unique all-pass candidate, compute variance shares inside $\varepsilon_{\mathrm{grasp}}$, and diagnose each failing candidate's dominant engineering bottleneck.
- **M4 (Sensitivity & identifiability audit):** Perturb standoff $Z$ ($+25\%$), inlier ratio $w$ ($0.50 \to 0.25$), and depth bias $\rho_Z$; verify how lowering gantry height $Z = 1.60 \to 0.80\ \mathrm{m}$ rescues `P_CELL_1` cleanly; and explain why a single planar calibration ring leaves $(\delta f, \delta Z, k_1)$ rank-deficient.
- **M5 (Scope & non-operational disclaimer):** Document at least two physical or statistical idealizations (for example, static 2D circular corridor inflation ignoring 3D link swept volumes, Gaussian independent error summation ignoring occlusion outliers, or synthetic $\mathrm{CU}$ pricing omitting maintenance labor), provide an analytical bounding check for each, and explicitly disclaim physical robot ISO-10218 safety certification, live actuator authorization, clinical laboratory automation claims, academic credit, and HR credentialing.

## Out of scope

Passing these five synthetic screens does not grant physical robot ISO-10218 or ISO/TS 15066 safety certification, collaborative force-limiting clearance, live actuator authorization, clinical liquid-handling validation, academic credit, or HR credentialing. Treat this capstone strictly as a formative hobby and learning discipline for coupled quantitative bookkeeping, sensitivity reasoning, and transparent reporting of model boundaries.
