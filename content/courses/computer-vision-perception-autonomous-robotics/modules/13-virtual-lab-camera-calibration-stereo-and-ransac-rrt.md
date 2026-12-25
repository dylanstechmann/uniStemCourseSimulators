# Virtual Lab: Synthetic Camera Calibration, Stereo Error & RANSAC/RRT Benchmark Reconciliation

## Learning aims

Theoretical perception and planning formulas rarely fail in sterile textbook homework—they fail on laboratory workbenches when a calibration checkerboard drops out of focus, a glossy microplate lid triggers specular stereo glare, a tilted stereo bar breaks scanline rectification, or partial robot-arm occlusion starves a hard-capped RANSAC solver right as a planner cuts too close to a sample rack. Disciplined robotics engineers never trust either raw uninspected sensor spreadsheets or blindly extrapolated models; instead, they reconcile experimental benchmark logs line by line against first-principles equations, isolate physical breakdown rows objectively, and preserve missing records without silent zero-filling or fabricated imputation.

This virtual laboratory integrates three foundational quantitative pillars of the course—single-camera calibration and radial distortion, stereo disparity triangulation and quadratic depth uncertainty, and coupled RANSAC pose estimation plus RRT* motion-planning benchmarks—using three original synthetic CSV datasets stored under `labs/`. Every CSV row is explicitly tagged `synthetic-original` and exists strictly as an unreviewed, formative-only teaching benchmark; these tables do not represent commercial cameras, accredited NIST metrology certificates, physical robot ISO-10218 safety testing, or clinical automation validation.

## Synthetic dataset architecture

Three standalone CSV tables in `labs/` anchor this virtual laboratory, each deliberately constructed with four clean in-regime verification rows, one missing-telemetry row that must remain un-imputed, and one physically explainable breakdown row:

1. **`labs/camera-calibration-reprojection-synthetic.csv`** (`K1` through `K6`):
   Columns are `run_id`, `data_status`, `focal_px`, `pixel_pitch_um`, `standoff_m`, `radial_k1`, `corner_r_norm`, `measured_gsd_mm_px`, `measured_shift_px`, `reproj_rmse_px`, and `notes`. Runs `K1`, `K2`, `K3`, and `K6` sweep focal length ($1200\text{ to }2000\ \mathrm{px}$), standoff ($0.60\text{ to }0.90\ \mathrm{m}$), distortion coefficient $k_1$, and normalized corner radius $r$ cleanly inside the well-focused first-order radial-distortion regime (all holding reprojection RMSE $\le 0.35\ \mathrm{px}$). Run `K4` intentionally leaves `measured_gsd_mm_px`, `measured_shift_px`, and `reproj_rmse_px` blank (dropped checkerboard frame) and must remain un-imputed in the dataset. Run `K5` suffers defocused rolling-shutter motion blur and unmodeled higher-order/tangential distortion: while nominal GSD matches $0.500\ \mathrm{mm/px}$, its measured corner shift jumps to $24.80\ \mathrm{px}$ ($+61.5\%$ above first-order $f |k_1| r^3 = 15.36\ \mathrm{px}$) and its reprojection RMSE explodes to $3.45\ \mathrm{px}$ (more than triple a $1.0\ \mathrm{px}$ calibration acceptance gate!).
2. **`labs/stereo-disparity-depth-error-synthetic.csv`** (`S1` through `S6`):
   Columns are `run_id`, `data_status`, `focal_px`, `baseline_m`, `standoff_m`, `disp_noise_px`, `measured_disp_px`, `measured_dz_mm`, `rect_row_err_px`, and `notes`. Runs `S1`, `S2`, `S3`, and `S6` verify exact inverse disparity ($d = f B / z$) and quadratic depth uncertainty ($\delta z = 1000 z^2 \delta d / (f B)$ in $\mathrm{mm}$) across standoff distances $0.50, 1.00, 1.50\ \mathrm{m}$ and baselines $0.100$ and $0.200\ \mathrm{m}$, with tight scanline rectification row error $\le 0.20\ \mathrm{px}$. Run `S4` leaves `measured_disp_px`, `measured_dz_mm`, and `rect_row_err_px` blank (specular glare dropout on a glossy microplate lid) and must never be zero-filled. Run `S5` simulates stereo-bar mechanical tilt and textureless mismatch at $z = 1.00\ \mathrm{m}$: vertical epipolar row error jumps to $2.35\ \mathrm{px}$ ($> 0.50\ \mathrm{px}$ gate), disparity drifts to $96.50\ \mathrm{px}$ ($-3.5\ \mathrm{px}$ bias), and depth error explodes $4.7\times$ to $9.40\ \mathrm{mm}$!
3. **`labs/ransac-rrt-benchmark-synthetic.csv`** (`B1` through `B6`):
   Columns are `run_id`, `data_status`, `inlier_ratio_w`, `subset_s`, `target_conf_p`, `ransac_iters_obs`, `passage_prob`, `rrt_nodes_n`, `clearance_mm`, `path_length_m`, and `notes`. Runs `B1`, `B2`, `B3`, and `B6` span clean-to-moderate clutter ($w = 0.40\text{ to }0.60$, $s = 4$ and P3P $s = 3$, $p = 0.99$), matching exact integer-rounded RANSAC iteration bounds and maintaining C-space obstacle clearance $\ge 10.0\ \mathrm{mm}$. Run `B4` leaves `ransac_iters_obs`, `clearance_mm`, and `path_length_m` blank (unlogged solver timeout). Run `B5` combines heavy visual occlusion ($w = 0.20, s = 4$) with a hard-capped RANSAC budget (`ransac_iters_obs = 500` versus $2876$ required—severe starvation!) and a severely under-sampled narrow passage (`passage_prob = 0.001`, only $400$ RRT nodes), violating obstacle clearance down to $3.2\ \mathrm{mm}$ and lengthening the detour to $1.42\ \mathrm{m}$.

## Derivation: three coupled benchmark reconciliation pipelines

### 1. Single-camera GSD and cubic radial-shift audit (Table 1)

For every complete in-regime calibration record in `labs/camera-calibration-reprojection-synthetic.csv`, compute theoretical ground sampling distance $\Delta s_{\mathrm{pred}}$ (in $\mathrm{mm/px}$) and dominant first-order radial pixel shift magnitude $|\Delta r_{\mathrm{pred}}|$ (in $\mathrm{px}$) from focal length $f$ ($\mathrm{px}$), standoff $Z$ ($\mathrm{m}$), radial coefficient $k_1$, and normalized corner radius $r$:

$$
\Delta s_{\mathrm{pred}} = \frac{1000\, Z}{f}, \qquad \left|\Delta r_{\mathrm{pred}}\right| = f\, \left|k_1\right|\, r^3.
$$

Evaluate both the fractional corner-shift residual $(|\Delta r_{\mathrm{meas}}| - |\Delta r_{\mathrm{pred}}|) / |\Delta r_{\mathrm{pred}}|$ and the reprojection acceptance gate $e_{\mathrm{rms}} \le 1.00\ \mathrm{px}$. Any capture breaching $e_{\mathrm{rms}} > 1.00\ \mathrm{px}$ or exceeding $\pm 15\%$ shift discrepancy signals focus blur, rolling-shutter skew, or higher-order lens distortion and must be excluded before regressing $k_1$ from corner shifts via

$$
\hat{k}_1 = -\frac{\left|\Delta r_{\mathrm{meas}}\right|}{f\, r^3} \quad (\text{barrel distortion}).
$$

### 2. Stereo disparity, quadratic depth error, and rectification gate (Table 2)

For each complete record in `labs/stereo-disparity-depth-error-synthetic.csv`, verify theoretical horizontal disparity $d_{\mathrm{pred}}$ ($\mathrm{px}$) and quadratic depth standard uncertainty $\delta z_{\mathrm{pred}}$ ($\mathrm{mm}$) from $f$ ($\mathrm{px}$), baseline $B$ ($\mathrm{m}$), standoff $z$ ($\mathrm{m}$), and disparity noise $\delta d$ ($\mathrm{px}$):

$$
d_{\mathrm{pred}} = \frac{f\, B}{z}, \qquad \delta z_{\mathrm{pred}}\,[\mathrm{mm}] = \frac{1000\, z^2\, \delta d}{f\, B}.
$$

Check the vertical epipolar rectification residual $|v_L - v_R| \le 0.50\ \mathrm{px}$ and depth-error amplification ratio $\delta z_{\mathrm{meas}} / \delta z_{\mathrm{pred}}$. Whenever rectification tilt pushes row error past $0.50\ \mathrm{px}$, 1D scanline block matching correlates shifted image rows—injecting systematic disparity bias and multi-fold depth uncertainty blow-up that invalidates quadratic noise fitting!

### 3. RANSAC iteration sufficiency and narrow-passage clearance audit (Table 3)

For each complete record in `labs/ransac-rrt-benchmark-synthetic.csv`, compute the minimum integer RANSAC trial count required for target confidence $p$ given inlier ratio $w$ and minimal subset size $s$, alongside the expected uniform narrow-passage hit count $\mathbb{E}[N_{\mathrm{pass}}]$:

$$
N_{\mathrm{RANSAC}} = \left\lceil \frac{\ln(1 - p)}{\ln\!\left(1 - w^s\right)} \right\rceil, \qquad \mathbb{E}\!\left[N_{\mathrm{pass}}\right] = \frac{1}{p_{\mathrm{pass}}}.
$$

Verify three quantitative gates: (a) observed RANSAC budget satisfies $N_{\mathrm{obs}} \ge N_{\mathrm{RANSAC}}$ (if $N_{\mathrm{obs}} < N_{\mathrm{RANSAC}}$, compute achieved success probability $P_{\mathrm{succ}} = 1 - (1 - w^s)^{N_{\mathrm{obs}}}$ to quantify pose-failure risk); (b) RRT* sample budget substantially exceeds $\mathbb{E}[N_{\mathrm{pass}}]$; and (c) achieved path obstacle clearance satisfies $c_{\mathrm{obs}} \ge 10.0\ \mathrm{mm}$.

## Fully worked example

Reconcile one clean baseline row, one un-imputed missing row, and one physical breakdown row from every virtual-lab CSV table:

1. **Table 1 — Baseline `K3`, missing `K4`, and blur breakdown `K5`:**
   - For `K3` ($f = 1200.0\ \mathrm{px}$, $Z = 0.90\ \mathrm{m}$, $k_1 = -0.120$, $r = 0.35$):
     $$
     \Delta s_{\mathrm{pred}} = \frac{1000(0.90)}{1200.0} = 0.750\ \mathrm{mm/px}, \qquad \left|\Delta r_{\mathrm{pred}}\right| = 1200.0(0.120)(0.35^3) = 144.0(0.042875) = 6.174\ \mathrm{px},
     $$
     matching measured `0.750 mm/px` and `6.17 px` cleanly alongside low `reproj_rmse_px = 0.31 px`.
   - For `K4` ($f = 1600.0\ \mathrm{px}$, $Z = 1.00\ \mathrm{m}$, $k_1 = -0.150$, $r = 0.45$): keep the three blank CSV cells strictly missing! A separately labeled model estimate forecasts $\Delta s_{\mathrm{pred}} = 0.625\ \mathrm{mm/px}$ and $|\Delta r_{\mathrm{pred}}| = 1600.0(0.150)(0.45^3) = 21.87\ \mathrm{px}$—never written back as observed data.
   - For `K5` ($f = 1600.0, Z = 0.80, k_1 = -0.150, r = 0.40$): the clean model predicts $|\Delta r_{\mathrm{pred}}| = 15.36\ \mathrm{px}$, whereas `K5` records $24.80\ \mathrm{px}$ ($+61.5\%$ excess) and `reproj_rmse_px = 3.45 px` ($> 1.00\ \mathrm{px}$)—flagging and excluding `K5` objectively.

2. **Table 2 — Baseline `S3` & `S6`, missing `S4`, and tilt breakdown `S5`:**
   - For `S3` ($f = 1000, B = 0.100, z = 1.50, \delta d = 0.20$): $d_{\mathrm{pred}} = 100.0 / 1.50 = 66.67\ \mathrm{px}$ and $\delta z_{\mathrm{pred}} = 1000(2.25)(0.20) / 100.0 = 4.50\ \mathrm{mm}$ (exact match; $9\times$ `S1`'s $0.50\ \mathrm{mm}$!). For `S6` ($B = 0.200, z = 1.00$): doubling baseline doubles $d$ to $200.0\ \mathrm{px}$ and cuts $\delta z$ exactly in half to $1.00\ \mathrm{mm}$.
   - For `S4` ($z = 1.20\ \mathrm{m}$): keep CSV blanks un-imputed; separate model prediction gives $d_{\mathrm{pred}} = 83.33\ \mathrm{px}$ and $\delta z_{\mathrm{pred}} = 1000(1.44)(0.20)/100.0 = 2.88\ \mathrm{mm}$.
   - For `S5` ($z = 1.00\ \mathrm{m}$): nominal model predicts $d = 100.0\ \mathrm{px}$ and $\delta z = 2.00\ \mathrm{mm}$, whereas `S5` exhibits $9.40\ \mathrm{mm}$ ($4.70\times$ excess!) and vertical row error $2.35\ \mathrm{px} > 0.50\ \mathrm{px}$—diagnosing stereo rectification tilt.

3. **Table 3 — Baseline `B2` & `B6`, missing `B4`, and starvation breakdown `B5`:**
   - For `B2` ($w = 0.50, s = 4, p = 0.99$): $N_{\mathrm{RANSAC}} = \lceil \ln(0.01)/\ln(1 - 0.0625) \rceil = 72$ (exact match to `ransac_iters_obs = 72`). Switching to P3P minimal subset $s = 3$ in `B6` drops $N_{\mathrm{RANSAC}} = \lceil \ln(0.01)/\ln(1 - 0.125) \rceil = \lceil 34.49 \rceil = 35$—cutting compute more than in half!
   - For `B4` ($w = 0.45, s = 4, p = 0.99$): preserve blanks in CSV; separate model calculation predicts $N_{\mathrm{RANSAC}} = \lceil 109.99 \rceil = 110$ iterations.
   - For `B5` ($w = 0.20, s = 4, p = 0.99$): $w^4 = 0.0016$, requiring $N_{\mathrm{RANSAC}} = \lceil \ln(0.01)/\ln(0.9984) \rceil = \lceil 2875.93 \rceil = 2876$ trials! Capping `B5` at $500$ trials collapses actual pose-estimation success probability down to $1 - (0.9984)^{500} = 55.1\%$, while sampling only $400$ RRT nodes against $\mathbb{E}[N_{\mathrm{pass}}] = 1 / 0.001 = 1000$ leaves the narrow passage under-explored and violates clearance ($3.2\ \mathrm{mm} < 10.0\ \mathrm{mm}$)!

## Preserving missing values, regimes, and non-operational boundaries

Every virtual-lab reconciliation report must obey three ironclad audit rules: (1) preserve blank telemetry cells (`K4`, `S4`, `B4`) untouched as missing rather than filling zeros or interpolated estimates back into raw data logs; (2) screen out flagged regime violations (`K5` blur/unmodeled distortion, `S5` vertical rectification tilt, `B5` RANSAC starvation and clearance failure) before regressing baseline optical or planning constants; and (3) note explicitly what scalar benchmark tables leave unverified—for instance, agreeing with $\delta z_{\mathrm{pred}}$ at fixed baseline $B$ cannot separate an overestimate of $\delta d$ from a proportional overestimate of $f B$, because only the ratio $\delta d / (f B)$ enters $\delta z$! All three tables are strictly `synthetic-original` teaching models and confer no physical robot ISO-10218 safety certification, live actuator authorization, or clinical laboratory validation.
