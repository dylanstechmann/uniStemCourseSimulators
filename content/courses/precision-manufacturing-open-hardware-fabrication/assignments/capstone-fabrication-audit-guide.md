# Capstone Project Guide: Synthetic Precision Optical-Stage & Open-Hardware Fabrication Audit

## Project purpose

This optional, ungraded capstone project integrates CNC milling kinematics and cantilever tool deflection, monolithic compliant flexure mechanics, Abbe and thermal positioning error budgets, coordinate metrology and $C_{pk}$ process capability, and open-hardware make-versus-buy BOM amortization into one complete, auditable fabrication engineering review. The scenario evaluates synthetic monolithic 6061-T6 aluminum precision translation stages intended for a fictional university photonics teaching bench. No commercial machine tool, certified aerospace or medical component, shop-floor machine-safety authorization, production release approval, or structural engineering sign-off is represented. Your deliverable is a verified five-link quantitative screening table and a concise engineering audit memo documenting per-link pass/fail behavior, sensitivity margins, identifiability diagnostics, and explicit non-operational boundaries.

## Data and provenance

Two synthetic-original CSV tables under `assignments/` support the capstone:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal stage candidates (`R_STAGE_1` and `R_STAGE_2`) so you can verify your script or spreadsheet line by line against the separate worked solution in `assignments/capstone-worked-example.md`.
- `assignments/capstone-candidates.csv` supplies four evaluation stage candidates (`P_STAGE_1` through `P_STAGE_4`), each engineered to expose distinct physical, metrology, or economic failure modes while leaving one unique candidate passing all five screens.

Both CSV files share identical columns: `candidate_id`, `data_status`, `cutter_diam_mm`, `stickout_mm`, `flutes_z`, `cutting_speed_m_min`, `chip_load_mm_tooth`, `radial_width_mm`, `axial_depth_mm`, `specific_energy_MPa`, `spindle_eff`, `blade_length_mm`, `blade_width_mm`, `blade_thick_mm`, `alloy_E_GPa`, `alloy_sy_MPa`, `req_stroke_mm`, `abbe_offset_mm`, `pitch_err_urad`, `thermal_loop_mm`, `delta_cte_ppm_K`, `delta_T_K`, `cmm_u_um`, `bore_tol_um`, `bore_mean_shift_um`, `bore_sigma_um`, `batch_N`, `fixed_cost_CU`, `var_cost_CU`, `yield_frac`, `buy_price_CU`, and `notes`. Every row is explicitly labeled `synthetic-original`. Solid-carbide end-mill modulus is fixed at $E_{\mathrm{tool}} = 600.0\ \mathrm{GPa}$, effective flute-core diameter is $D_{\mathrm{eff}} = 0.80 D$, radial load ratio is $F_r = 0.50 F_t$, and every stage uses $n_b = 4$ symmetric parallel flexure blades.

## Derivation: the five coupled fabrication screening links

Audit every candidate independently across all five engineering links—never averaging or collapsing distinct physical failures into a single composite score:

1. **Link 1 — CNC milling gross spindle power and static cantilever deflection:**
   From cutter diameter $D$ ($\mathrm{mm}$), flute count $z$, surface speed $V_c$ ($\mathrm{m/min}$), chip load $f_z$ ($\mathrm{mm/tooth}$), radial width $w$ ($\mathrm{mm}$), axial depth $d$ ($\mathrm{mm}$), specific cutting energy $u_c$ ($\mathrm{MPa}$), and drivetrain efficiency $\eta_m$, derive spindle speed, table feed, material removal rate, net and gross power, peripheral force, and tip cantilever deflection:
   $$
   N = \frac{1000\, V_c}{\pi D}, \qquad v_f = N\, z\, f_z, \qquad \mathrm{MRR} = \frac{w\, d\, v_f}{1000}\ [\mathrm{cm^3/min}], \qquad P_c = \frac{u_c\, \mathrm{MRR}}{60}, \qquad P_m = \frac{P_c}{\eta_m}.
   $$
   Balancing cutting power $P_c = F_t (V_c / 60)$ yields $F_t = 60 P_c / V_c$ (in $\mathrm{N}$) and radial load $F_r = 0.50 F_t$. Modeling the protruding carbide flute core ($D_{\mathrm{eff}} = 0.80 D$, $I_{\mathrm{eff}} = \pi D_{\mathrm{eff}}^4 / 64$, $E_{\mathrm{tool}} = 600{,}000\ \mathrm{MPa}$) over stickout $L_o$ ($\mathrm{mm}$) gives static tool deflection in micrometers:
   $$
   \delta_{\mathrm{tool}}\,[\mu\mathrm{m}] = \frac{64\, F_r\, L_o^3}{3\pi\, E_{\mathrm{tool}}\, D_{\mathrm{eff}}^4} \times 1000.
   $$
   *Synthetic screen:* $P_m \le 1500.0\ \mathrm{W}$ and $\delta_{\mathrm{tool}} \le 15.0\ \mu\mathrm{m}$.

2. **Link 2 — Monolithic parallel-blade flexure stiffness and yield safety factor:**
   For $n_b = 4$ guided-end blades of free length $L_f$, width $b_f$, thickness $t_f$ ($\mathrm{mm}$), alloy modulus $E_f$ ($E_f \times 1000$ in $\mathrm{MPa}$), yield strength $\sigma_y$ ($\mathrm{MPa}$), and required translation stroke $\Delta x_{\mathrm{req}}$ ($\mathrm{mm}$), guided double-cantilever beam bending gives
   $$
   k_x = 4\,\frac{(1000 E_f)\, b_f\, t_f^3}{L_f^3}\ [\mathrm{N/mm}], \qquad \sigma_{\mathrm{max}} = \frac{3\,(1000 E_f)\, t_f\, \Delta x_{\mathrm{req}}}{L_f^2}\ [\mathrm{MPa}], \qquad \mathrm{SF}_{\mathrm{flex}} = \frac{\sigma_y}{\sigma_{\mathrm{max}}}.
   $$
   *Synthetic screen:* $\mathrm{SF}_{\mathrm{flex}} \ge 2.00$ (synthetic static teaching margin; note that real cyclic fatigue requires lower stress limits and fillet stress-concentration factors $K_t$).

3. **Link 3 — Combined Abbe, thermal, machining, and CMM positioning error budget:**
   Combining first-order Abbe error $\varepsilon_{\mathrm{Abbe}} = L_{\mathrm{Abbe}}\,\theta \times 10^{-3}$ ($\mu\mathrm{m}$), differential thermal structural loop expansion $\Delta L_{\mathrm{th}} = \Delta\alpha\, L_{\mathrm{th}}\,\Delta T \times 10^{-3}$ ($\mu\mathrm{m}$), static machining form error $\delta_{\mathrm{tool}}$ ($\mu\mathrm{m}$), and CMM measurement standard uncertainty $u_{\mathrm{CMM}}$ ($\mu\mathrm{m}$) in independent quadrature yields
   $$
   \varepsilon_{\mathrm{RSS}} = \sqrt{\varepsilon_{\mathrm{Abbe}}^2 + \Delta L_{\mathrm{th}}^2 + \delta_{\mathrm{tool}}^2 + u_{\mathrm{CMM}}^2}.
   $$
   *Synthetic screen:* $\varepsilon_{\mathrm{RSS}} \le 25.0\ \mu\mathrm{m}$.

4. **Link 4 — Dowel-bore SPC process capability index ($C_{pk}$):**
   For a critical locating-pin bore with symmetric bilateral tolerance $\pm T_{\mathrm{bore}}$ ($\mu\mathrm{m}$), systematic tool-wear mean offset $|\Delta\mu|$ ($\mu\mathrm{m}$), and within-subgroup standard deviation $\sigma_p$ ($\mu\mathrm{m}$),
   $$
   C_{pk} = \frac{T_{\mathrm{bore}} - |\Delta\mu|}{3\,\sigma_p}.
   $$
   *Synthetic screen:* $C_{pk} \ge 1.33$.

5. **Link 5 — Open-hardware yield-adjusted unit cost reduction factor ($F_{\mathrm{cost}}$):**
   Amortizing fixed NRE plus fixture cost $C_{\mathrm{fix}}$ across batch size $N_{\mathrm{batch}}$ and scaling variable BOM-plus-shop cost $c_{\mathrm{var}}$ by first-pass yield $Y$ against commercial benchmark price $P_{\mathrm{buy}}$ (all in synthetic unitless $\mathrm{CU}$):
   $$
   c_{\mathrm{unit}} = \frac{C_{\mathrm{fix}}}{N_{\mathrm{batch}}} + \frac{c_{\mathrm{var}}}{Y}, \qquad F_{\mathrm{cost}} = \frac{P_{\mathrm{buy}}}{c_{\mathrm{unit}}}.
   $$
   *Synthetic screen:* $F_{\mathrm{cost}} \ge 3.00\ \text{fold}$.

All five thresholds are instructional benchmarks crafted to illuminate coupled engineering trade-offs; they are not industrial production acceptance standards, machine-safety clearances, or structural design codes.

## Fully worked example

Walk through rehearsal candidate `R_STAGE_1` from `assignments/capstone-rehearsal.csv` to validate every unit conversion before evaluating `R_STAGE_2` and `P_STAGE_1`–`P_STAGE_4`:

- **Link 1 (Machining):** $D = 10.0\ \mathrm{mm}$, $L_o = 25.0\ \mathrm{mm}$, $z = 3$, $V_c = 220.0\ \mathrm{m/min}$, $f_z = 0.050\ \mathrm{mm/tooth}$, $w = 4.0\ \mathrm{mm}$, $d = 3.0\ \mathrm{mm}$, $u_c = 720.0\ \mathrm{MPa}$, $\eta_m = 0.80$:
  $$
  N = \frac{1000(220.0)}{\pi(10.0)} = 7002.8\ \mathrm{min}^{-1}, \qquad v_f = 1050.4\ \mathrm{mm/min}, \qquad \mathrm{MRR} = 12.605\ \mathrm{cm^3/min},
  $$
  $$
  P_c = 151.26\ \mathrm{W}, \qquad P_m = 189.08\ \mathrm{W} \le 1500\ \mathrm{W}, \qquad F_t = 41.25\ \mathrm{N}, \qquad F_r = 20.63\ \mathrm{N}, \qquad \delta_{\mathrm{tool}} = 0.89\ \mu\mathrm{m} \le 15.0\ \mu\mathrm{m}.
  $$
- **Link 2 (Flexure):** $L_f = 40.0\ \mathrm{mm}$, $b_f = 12.0\ \mathrm{mm}$, $t_f = 1.0\ \mathrm{mm}$, $E_f = 69.0\ \mathrm{GPa}$, $\sigma_y = 276.0\ \mathrm{MPa}$, $\Delta x_{\mathrm{req}} = 0.80\ \mathrm{mm}$ gives $k_x = 51.75\ \mathrm{N/mm}$, $\sigma_{\mathrm{max}} = 103.50\ \mathrm{MPa}$, and $\mathrm{SF}_{\mathrm{flex}} = 276.0 / 103.50 = 2.667 \ge 2.00$.
- **Link 3 (Error Budget):** $\varepsilon_{\mathrm{Abbe}} = 60.0(80.0) \times 10^{-3} = 4.80\ \mu\mathrm{m}$, $\Delta L_{\mathrm{th}} = 11.5(120.0)(4.0) \times 10^{-3} = 5.52\ \mu\mathrm{m}$, $\delta_{\mathrm{tool}} = 0.89\ \mu\mathrm{m}$, $u_{\mathrm{CMM}} = 2.50\ \mu\mathrm{m}$, yielding $\varepsilon_{\mathrm{RSS}} = \sqrt{4.80^2 + 5.52^2 + 0.89^2 + 2.50^2} = 7.78\ \mu\mathrm{m} \le 25.0\ \mu\mathrm{m}$.
- **Link 4 (Capability):** $T_{\mathrm{bore}} = 25.0\ \mu\mathrm{m}$, $|\Delta\mu| = 3.0\ \mu\mathrm{m}$, $\sigma_p = 4.5\ \mu\mathrm{m}$ yields $C_{pk} = (25.0 - 3.0)/(3 \times 4.5) = 1.630 \ge 1.33$.
- **Link 5 (Cost):** $N_{\mathrm{batch}} = 12$, $C_{\mathrm{fix}} = 1200.0\ \mathrm{CU}$, $c_{\mathrm{var}} = 180.0\ \mathrm{CU}$, $Y = 0.90$, $P_{\mathrm{buy}} = 1200.0\ \mathrm{CU}$ gives $c_{\mathrm{unit}} = 100.0 + 200.0 = 300.00\ \mathrm{CU}$ and $F_{\mathrm{cost}} = 1200.0 / 300.0 = 4.00\ \text{fold} \ge 3.00$.

Every single link passes cleanly for `R_STAGE_1`, whereas rehearsal candidate `R_STAGE_2` passes Links 1 and 5 while failing Links 2 ($\mathrm{SF}_{\mathrm{flex}} = 1.071$), 3 ($\varepsilon_{\mathrm{RSS}} = 31.71\ \mu\mathrm{m}$), and 4 ($C_{pk} = 0.867$)—illustrating why passing machining and cost never excuses mechanical, thermal, or statistical capability failures.

## Self-assessment milestones (Case Studio M1–M5)

- **M1 (Pipeline construction):** Implement all five links in a reproducible script or spreadsheet, check SI and micrometer conversions, and verify synthetic-original provenance tagging.
- **M2 (Rehearsal reconciliation):** Reproduce `R_STAGE_1` and `R_STAGE_2` against `assignments/capstone-worked-example.md` and report exact per-link pass/fail patterns.
- **M3 (Candidate screening & error budgets):** Compute all five links for `P_STAGE_1` through `P_STAGE_4`, identify `P_STAGE_2` as the unique all-pass candidate, and diagnose each failing candidate's dominant bottleneck.
- **M4 (Sensitivity & identifiability audit):** Perturb tool stickout $L_o$ ($+20\%$), blade thickness $t_f$ ($+10\%$), and bore mean shift $\Delta\mu$ across candidates; verify what single setup edit rescues `P_STAGE_1`; and explain why a single warm-state positioning reading leaves linear scale error, Abbe pitch, and thermal drift degenerate.
- **M5 (Scope & non-operational disclaimer):** Document at least two physical idealizations (for example, omitted fillet stress concentration $K_t$, omitted regenerative chatter dynamics, lumped uniform temperature rise, or stationary bore variance), provide an analytical bounding check for each, and explicitly disclaim CNC machine-safety authorization, production release approval, calibrated CMM certification, and structural sign-off.

## Out of scope

Passing these five synthetic screens does not grant CNC machine-safety authorization, shop-floor G-code verification, fatigue endurance qualification, ISO/IEC 17025 metrology certification, production release approval, or stamped structural engineering sign-off. Use the capstone strictly as a formative discipline for coupled dimensional bookkeeping, sensitivity reasoning, and transparent reporting of model limits.
