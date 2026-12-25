# Virtual Lab: Synthetic CNC Cutting-Power, Taylor Tool-Wear & CMM/SPC Metrology Reconciliation

## Learning aims

Real manufacturing engineers rarely trust a textbook equation until it has been reconciled against shop-floor sensor telemetry—and equally rarely trust raw shop-floor spreadsheets until missing sensor readings, chatter spikes, built-up edge regimes, and systematic tool-wear drifts have been separated from baseline linear behavior. This virtual laboratory integrates three foundational experimental pillars of the course—CNC milling spindle power and end-mill deflection, turning Taylor tool-life and ideal surface roughness, and CMM/SPC bore control charts—into one reproducible audit. All three tables under `labs/` are original synthetic datasets explicitly tagged `synthetic-original`; they do not represent measurements from any commercial machine tool, tooling vendor catalog, or accredited metrology lab. Your objective is to verify governing equations against complete in-regime observations, flag breakdown rows objectively, preserve missing cells without silent imputation, and document parameter degeneracies that scalar shop telemetry cannot resolve.

## Synthetic dataset architecture

Three standalone CSV tables in `labs/` anchor this virtual laboratory:

1. `labs/cnc-milling-power-deflection-synthetic.csv` contains six 6061-T6 aluminum peripheral milling records (`C1` through `C6`). Columns are `run_id`, `data_status`, `cutter_diam_mm`, `stickout_mm`, `flutes_z`, `cutting_speed_m_min`, `chip_load_mm_tooth`, `radial_width_mm`, `axial_depth_mm`, `specific_energy_MPa`, `spindle_eff`, `measured_power_W`, `wall_taper_um`, and `notes`. Runs `C1`, `C2`, `C3`, and `C6` lie cleanly inside the rigid, chatter-free cutting regime where specific cutting energy $u_c = 720.0\ \mathrm{MPa}$ and mechanical drivetrain efficiency $\eta_m = 0.80$ hold accurately. Run `C4` intentionally leaves `measured_power_W` and `wall_taper_um` blank (offline power monitor and skipped CMM trace) and must remain un-imputed. Run `C5` combines a small $D = 8.0\ \mathrm{mm}$ cutter with extreme stickout ($L_o = 55.0\ \mathrm{mm}$) and deep axial engagement ($d = 10.0\ \mathrm{mm}$), pushing the cut far past Tlusty's regenerative chatter limit so measured spindle power jumps $+46\%$ above nominal and dynamic wall taper explodes to $215\ \mu\mathrm{m}$.
2. `labs/taylor-tool-life-roughness-synthetic.csv` contains six synthetic alloy-steel turning records (`T1` through `T6`) using an uncoated carbide insert with nose radius $r = 0.80\ \mathrm{mm}$. Runs `T1`, `T2`, `T3`, and `T5` sweep cutting speed from $120$ to $200\ \mathrm{m/min}$ and feed from $0.12$ to $0.24\ \mathrm{mm/rev}$ cleanly inside the steady flank-wear regime ($V T^{0.25} = 300$). Run `T4` intentionally leaves `tool_life_min` and `measured_Ra_um` blank (unlogged optical flank-wear endpoint and profilometer trace). Run `T6` drops cutting speed down to $V = 25.0\ \mathrm{m/min}$, triggering severe **built-up edge (BUE)** adhesion that slashes tool life to $18.5\ \mathrm{min}$ (violating Taylor's extrapolation by three orders of magnitude) and tears surface roughness to $3.60\ \mu\mathrm{m}$ ($3.6\times$ above kinematic $f^2/(32 r)$).
3. `labs/cmm-spc-bore-metrology-synthetic.csv` contains six rational subgroups (`S1` through `S6`, each $n = 5$ bores) targeting a precision dowel bore of $20.000 \pm 0.025\ \mathrm{mm}$ ($\mathrm{LSL} = 19.975\ \mathrm{mm}$, $\mathrm{USL} = 20.025\ \mathrm{mm}$). Subgroups `S1`, `S2`, `S3`, and `S5` establish the in-control baseline centered on nominal with mean range $\bar{R} = 0.0140\ \mathrm{mm}$. Subgroup `S4` leaves `xbar_mm` and `range_R_mm` blank (skipped CMM probe cycle) and must remain un-imputed. Subgroup `S6` exhibits progressive tool-wear mean drift ($\bar{X} = 20.0160\ \mathrm{mm} > \mathrm{UCL}_{\bar{X}}$) while keeping within-subgroup range $R = 0.0140\ \mathrm{mm}$ completely stable.

## Derivation: three coupled verification pipelines

### 1. Rigid milling spindle power and static cantilever deflection check

For each complete row in Table 1, compute spindle rotational speed $N$, table feed $v_f$, volumetric removal rate $\mathrm{MRR}$, net cutting power $P_c$, gross spindle power $P_m$, tangential force $F_t$, radial load $F_r = 0.50 F_t$, and cantilever carbide deflection ($E_{\mathrm{tool}} = 600\ \mathrm{GPa}$, effective core diameter $D_{\mathrm{eff}} = 0.80 D$):

$$
N = \frac{1000\, V_c}{\pi D}, \qquad v_f = N\, z\, f_z, \qquad \mathrm{MRR} = \frac{w\, d\, v_f}{1000}\ [\mathrm{cm^3/min}], \qquad P_m = \frac{u_c\, \mathrm{MRR}}{60\,\eta_m}\ [\mathrm{W}],
$$

$$
F_t = \frac{60\, P_c}{V_c}, \qquad \delta_{\mathrm{tool}}\,[\mu\mathrm{m}] = \frac{64\,(0.50 F_t)\, L_o^3}{3\pi\,(600{,}000)\,(0.80 D)^4} \times 1000.
$$

Evaluate the fractional power residual $(P_{m,\mathrm{meas}} - P_{m,\mathrm{pred}}) / P_{m,\mathrm{pred}}$ and static deflection ratio $\delta_{\mathrm{meas}} / \delta_{\mathrm{tool}}$. Any run exhibiting $> 20\%$ excess power accompanied by $> 2\times$ dynamic wall-taper amplification indicates chatter or severe chip recutting and must be excluded from specific-energy regression.

### 2. Taylor log-log regression and kinematic surface-roughness check

Across complete in-regime speed-life pairs $(V_i, T_i)$ in Table 2 (excluding low-speed BUE runs where $V < 50\ \mathrm{m/min}$ and blank rows), linearize $V T^n = C$ in log-log coordinates to extract the empirical wear exponent $n$ and Taylor constant $C$:

$$
n = -\frac{\ln(V_b / V_a)}{\ln(T_b / T_a)}, \qquad C = V_a\, T_a^n.
$$

Simultaneously check measured arithmetic surface roughness against the ideal nose-radius kinematic floor (with $f$ and $r$ in $\mathrm{mm}$, multiplied by $1000$ for $\mu\mathrm{m}$):

$$
R_{a,\mathrm{ideal}}\,[\mu\mathrm{m}] = \frac{f^2}{32\, r} \times 1000.
$$

Whenever $R_{a,\mathrm{meas}} \gg R_{a,\mathrm{ideal}}$ at low speed, inspect for built-up edge tearing rather than adjusting the geometric $32$ denominator.

### 3. Shewhart $\bar{X}/R$ control limits and $C_p / C_{pk}$ capability separation

Using only complete in-control baseline subgroups in Table 3 (`S1`, `S2`, `S3`, `S5`; $n = 5$, NIST constants $A_2 = 0.577$, $D_4 = 2.114$, $d_2 = 2.326$), compute grand mean $\bar{\bar{X}}$, average range $\bar{R}$, control limits, within-subgroup standard deviation $\hat{\sigma}_w$, and capability indices:

$$
\mathrm{UCL}_{\bar{X}} = \bar{\bar{X}} + A_2 \bar{R}, \qquad \mathrm{LCL}_{\bar{X}} = \bar{\bar{X}} - A_2 \bar{R}, \qquad \mathrm{UCL}_R = D_4 \bar{R}, \qquad \hat{\sigma}_w = \frac{\bar{R}}{d_2},
$$

$$
C_p = \frac{\mathrm{USL} - \mathrm{LSL}}{6\,\hat{\sigma}_w}, \qquad C_{pk} = \min\left(\frac{\mathrm{USL} - \bar{X}}{3\,\hat{\sigma}_w},\ \frac{\bar{X} - \mathrm{LSL}}{3\,\hat{\sigma}_w}\right).
$$

## Fully worked example

Reconcile one complete baseline row, one missing row, and one breakdown/drift row from each table:

1. **Table 1 — Baseline `C2`, missing `C4`, and chatter breakdown `C5`:**
   - For `C2` ($D = 10.0\ \mathrm{mm}$, $L_o = 25.0\ \mathrm{mm}$, $z = 3$, $V_c = 220\ \mathrm{m/min}$, $f_z = 0.060\ \mathrm{mm/tooth}$, $w = 5.0\ \mathrm{mm}$, $d = 4.0\ \mathrm{mm}$, $u_c = 720\ \mathrm{MPa}$, $\eta_m = 0.80$): $N = 7002.8\ \mathrm{min}^{-1}$, $v_f = 1260.5\ \mathrm{mm/min}$, $\mathrm{MRR} = 25.21\ \mathrm{cm^3/min}$, predicting $P_c = 302.5\ \mathrm{W}$, $P_m = 378.2\ \mathrm{W}$ (exact match to `measured_power_W`), $F_t = 82.51\ \mathrm{N}$, and $\delta_{\mathrm{tool}} = 1.78\ \mu\mathrm{m}$ (exact match to `wall_taper_um`).
   - For `C5` ($D = 8.0\ \mathrm{mm}$, $L_o = 55.0\ \mathrm{mm}$, $d = 10.0\ \mathrm{mm}$): rigid-cut formulas predict $P_m = 644.6\ \mathrm{W}$ and static deflection $96.46\ \mu\mathrm{m}$, whereas the synthetic record shows $941.1\ \mathrm{W}$ ($+46.0\%$ power excess!) and $215.0\ \mu\mathrm{m}$ wall taper ($2.23\times$ static prediction), proving dynamic regenerative chatter.
   - For `C4`, `measured_power_W` and `wall_taper_um` remain blank in the data record; a separately labeled model estimate gives $P_{m,\mathrm{pred}} = 260.0\ \mathrm{W}$ and $\delta_{\mathrm{pred}} = 2.12\ \mu\mathrm{m}$, never written back as observed measurements.

2. **Table 2 — Taylor fit (`T1`, `T2`, `T3`, `T5`), missing `T4`, and BUE breakdown `T6`:**
   - Pairing `T1` ($V = 120$, $T = 39.06$) and `T5` ($V = 200$, $T = 5.06$):
     $$
     n = -\frac{\ln(200 / 120)}{\ln(5.0625 / 39.0625)} = -\frac{0.51083}{-2.04330} = 0.2500, \qquad C = 150.0 \times 16.00^{0.25} = 300.0.
     $$
   - Ideal kinematic roughness matches `T1`–`T5` identically (`T3` at $f = 0.20\ \mathrm{mm/rev}$, $r = 0.80\ \mathrm{mm}$: $R_a = 0.20^2 / (32 \times 0.80) \times 1000 = 1.563\ \mu\mathrm{m}$).
   - For `T4` ($V = 160\ \mathrm{m/min}$, $f = 0.16\ \mathrm{mm/rev}$), leave CSV blanks un-imputed; separate model predictions are $T_{\mathrm{pred}} = (300/160)^4 = 12.36\ \mathrm{min}$ and $R_{a,\mathrm{pred}} = 1.000\ \mu\mathrm{m}$.
   - For `T6` ($V = 25.0\ \mathrm{m/min}$), naive Taylor extrapolation predicts an absurd $20{,}736\ \mathrm{min}$ ($345\ \mathrm{h}$!), whereas BUE crashes real life to $18.50\ \mathrm{min}$ and inflates $R_a$ to $3.600\ \mu\mathrm{m}$ ($3.6\times$ kinematic ideal).

3. **Table 3 — SPC baseline (`S1`, `S2`, `S3`, `S5`), missing `S4`, and wear drift `S6`:**
   - Baseline mean $\bar{\bar{X}} = 20.0000\ \mathrm{mm}$ and $\bar{R} = 0.0140\ \mathrm{mm}$ give $\mathrm{UCL}_{\bar{X}} = 20.0081\ \mathrm{mm}$, $\mathrm{LCL}_{\bar{X}} = 19.9919\ \mathrm{mm}$, $\mathrm{UCL}_R = 0.0296\ \mathrm{mm}$, $\hat{\sigma}_w = 6.02\ \mu\mathrm{m}$, and $C_p = C_{pk} = 1.385$.
   - Subgroup `S4` stays blank (never replaced with $20.000\ \mathrm{mm}$ or zero).
   - Subgroup `S6` ($\bar{X} = 20.0160\ \mathrm{mm}$, $R = 0.0140\ \mathrm{mm}$) breaches $\mathrm{UCL}_{\bar{X}}$ cleanly while $R$ stays in control, collapsing $C_{pk}$ to $0.498$ while $C_p$ stays $1.385$—pointing squarely to tool-wear offset drift rather than spindle-bearing degradation.

## Preserving missing values, regimes, and non-operational boundaries

Every virtual-lab reconciliation report must preserve three strict boundaries: never fill blank cells (`C4`, `T4`, `S4`) with zeros or averages; exclude physically flagged regime breakdowns (`C5` chatter, `T6` BUE, `S6` special-cause drift) from baseline parameter fits; and state explicitly what scalar shop logs leave unverified (for instance, matching $P_m$ cannot separate an overestimate of $u_c$ from a proportional overestimate of $\eta_m$, because only the ratio $u_c / \eta_m$ appears in $P_m$). All virtual-lab datasets are `synthetic-original` teaching models and do not constitute CNC machine-safety authorization, accredited metrology reports, or production release approval.
