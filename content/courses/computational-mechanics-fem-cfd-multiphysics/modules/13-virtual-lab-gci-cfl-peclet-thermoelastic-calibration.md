# Virtual Lab: Mesh Refinement GCI, CFL/Peclet Stability & Thermo-Elastic Stress Benchmark Calibration

## Learning aims

Textbook finite element and finite volume formulas assume smooth geometries, clean stability limits, locking-free quadratic elements, and uninterrupted telemetry logs. Real computational mechanics verification campaigns rarely look that tidy: MPI checkpoint timeouts leave missing fine-grid GCI cells, telemetry ring buffers overflow mid-transient, high-temperature strain-gauge adhesives debond on benchmark plates, sharp unfilleted re-entrant corners trigger divergent stress singularities that shatter Richardson extrapolation, explicit time steps creeping past $\mathrm{CFL} = 1.0$ explode into dispersive instability, and near-incompressible elastomers ($\nu = 0.495$) meshed with full-integration linear Q4 elements suffer massive volumetric locking! Feeding raw campaign tables blindly into automated regression scripts—zero-filling blank rows or fitting smooth convergence equations across broken physical regimes—destroys every verification metric.

This virtual laboratory reconciles three `synthetic-original` CSV datasets stored in `labs/`:
1. `labs/mesh-refinement-gci-synthetic.csv` (`MG1`–`MG6`): three-grid systematic mesh refinement convergence order ($p_{\mathrm{obs}}$) and Roache fine-grid Grid Convergence Index ($\mathrm{GCI}_{\mathrm{fine}}$).
2. `labs/cfl-peclet-stability-synthetic.csv` (`CP1`–`CP6`): transient 1D first-order upwind advection–diffusion stability ($\mathrm{CFL}$, $\mathrm{Fo}$, $\mathrm{Pe}$) and effective kinematic diffusivity ($\Gamma_{\mathrm{eff}}$).
3. `labs/thermo-elastic-benchmark-synthetic.csv` (`TE1`–`TE6`): constrained biaxial thermo-elastic plate stress calibration ($\sigma_{\mathrm{th}}$) contrasting quadratic Q8 elements against near-incompressible linear Q4 elements.

Every CSV row is explicitly tagged `synthetic-original` and belongs exclusively to this personal hobby and learning open-source STEM project.

## Data governance rules and physical regime gating

Before computing a single convergence order, residual, or stress calibration check across any verification CSV table, enforce three strict data-governance rules:

1. **Preserve missing records strictly blank (`NaN` / empty cell):** Rows `MG4` (MPI checkpoint I/O timeout), `CP4` (telemetry ring-buffer overflow), and `TE4` (high-temperature strain-gauge adhesive debond) deliberately leave their measured output blank. Never substitute `0.0` for a missing cell—zero-filling treats a dropped solver output as zero discretization error, zero diffusivity, or zero mechanical stress! Computing an equation value at `MG4`, `CP4`, or `TE4` inputs is permissible ONLY when explicitly labeled as an *unverified analytical interpolation*, never as recorded data.
2. **Apply explicit physical and numerical regime gates before auditing closure:** Separate regime-breakdown rows (`MG5`, `CP5`, `TE5`) cleanly from well-posed calibration runs (`*1`, `*2`, `*3`, `*6`). Never silently delete anomalous rows either—verify exact algebraic closure across the gated clean rows AND quantify the exact anomaly signature of every breakdown row to diagnose its root numerical defect!
3. **Distinguish deterministic solver sweeps from independent physical replicates:** The six rows within each CSV share a single solver codebase, discretization operator, and synthetic benchmark setup; tight zero-residual closure on clean rows confirms deterministic mathematical consistency (verification), NOT independent experimental validation across distinct laboratories.

## Derivation: reconciliation equations and diagnostic anomaly metrics

### 1. Three-grid Richardson / GCI closure (`labs/mesh-refinement-gci-synthetic.csv`)

For three systematically refined grids ($r_g = h_2/h_1 = h_3/h_2 > 1$) reporting peak stresses $(f_1, f_2, f_3)$ and Roache safety factor $F_s = 1.25$ (Module 12):

$$
\varepsilon_{32} = f_3 - f_2, \qquad \varepsilon_{21} = f_2 - f_1, \qquad R_{\mathrm{conv}} = \frac{\varepsilon_{21}}{\varepsilon_{32}},
$$

$$
p_{\mathrm{obs}} = \frac{\ln\!\left(\left|\varepsilon_{32} / \varepsilon_{21}\right|\right)}{\ln(r_g)}, \qquad \mathrm{GCI}_{\mathrm{fine}}\ (\%) = 100\,\frac{F_s\,|f_1 - f_2|}{|f_1|\left(r_g^{p_{\mathrm{obs}}} - 1\right)}.
$$

**Regime gate:** Strictly valid ONLY for monotonic convergence ($0 < R_{\mathrm{conv}} < 1$, $p_{\mathrm{obs}} > 0$). When an unfilleted re-entrant corner creates a $r^{-\lambda}$ linear-elastic stress singularity, refining $h$ drives fine-mesh stress monotonically *upward* faster than coarse differences ($|\varepsilon_{21}| > |\varepsilon_{32}| \implies R_{\mathrm{conv}} > 1$ and $p_{\mathrm{obs}} < 0$!), rendering smooth Richardson extrapolation and naive assumed-second-order GCI physically meaningless!

### 2. Upwind effective diffusivity and explicit stability closure (`labs/cfl-peclet-stability-synthetic.csv`)

Converting $\Delta x$ from $\mathrm{mm}$ to $\mathrm{m}$ ($\times 10^{-3}$) and $\Delta t$ from $\mathrm{ms}$ to $\mathrm{s}$ ($\times 10^{-3}$), evaluate advective Courant number, diffusive Fourier number, cell Peclet number, and 1D first-order upwind modified-equation effective diffusivity (Modules 7 and 8):

$$
\mathrm{CFL} = \frac{u\,\Delta t}{\Delta x}, \qquad \mathrm{Fo} = \frac{\alpha\,\Delta t}{\Delta x^2}, \qquad \mathrm{Pe} = \frac{u\,\Delta x}{\alpha}, \qquad \Gamma_{\mathrm{eff,pred}} = \alpha + \frac{1}{2}\,u\,\Delta x.
$$

**Regime gate:** Explicit 1D upwind advection plus central diffusion requires $\mathrm{CFL} \le 1.0$ AND $\mathrm{CFL} + 2\mathrm{Fo} \le 1.0$! Violating $\mathrm{CFL} > 1.0$ triggers unstable high-frequency mode amplification ($|G(\theta)| > 1$), producing a violent fractional excess in apparent measured spreading $\delta_\Gamma$:

$$
\delta_\Gamma\ (\%) = 100\,\frac{\Gamma_{\mathrm{eff,meas}} - \Gamma_{\mathrm{eff,pred}}}{\Gamma_{\mathrm{eff,pred}}}.
$$

### 3. Constrained biaxial thermo-elastic stress closure (`labs/thermo-elastic-benchmark-synthetic.csv`)

For a fully in-plane constrained flat plate of Young's modulus $E$ ($\mathrm{MPa}$), Poisson's ratio $\nu$, linear thermal expansion coefficient $\alpha = \alpha_{\mathrm{ppm}} \times 10^{-6}\ \mathrm{K^{-1}}$, and uniform temperature rise $\Delta T$ ($\mathrm{K}$) discretized with locking-free quadratic Q8 elements (`elem_order = 2`), analytical compressive stress magnitude obeys (Module 11):

$$
\sigma_{\mathrm{th,pred}}\ (\mathrm{MPa}) = \frac{E\,\left(\alpha_{\mathrm{ppm}} \times 10^{-6}\right)\,\Delta T}{1 - \nu}.
$$

**Regime gate:** Standard displacement-only linear Q4 elements (`elem_order = 1`) fail catastrophically as $\nu \to 0.5$ ($\lambda / G = 2\nu/(1 - 2\nu) \gg 1$, Module 4), injecting severe **volumetric locking** hydrostatic stress inflation $\delta_\sigma = 100\,(\sigma_{\mathrm{meas}} - \sigma_{\mathrm{th,pred}})/\sigma_{\mathrm{th,pred}}$!

## Fully worked example

Reconcile all eighteen rows across the three `synthetic-original` virtual-lab CSV datasets.

1. **Mesh-refinement GCI audit (`labs/mesh-refinement-gci-synthetic.csv`):**
   - **Clean monotonic runs `MG1`, `MG2`, `MG3`, `MG6`:** Every clean triplet yields exact $p_{\mathrm{obs}} = 2.000$ and matches CSV `measured_gci_pct` to four decimal places:
     - `MG1` ($r_g = 2.00$, $102.80, 101.60, 96.80\ \mathrm{MPa}$): $\mathrm{GCI}_{\mathrm{fine}} = 0.4864\%$.
     - `MG2` ($r_g = 2.00$, $89.87, 88.97, 85.37\ \mathrm{MPa}$): $\mathrm{GCI}_{\mathrm{fine}} = 100(1.25 \times 0.90)/(89.87 \times 3.0) = 0.4173\%$.
     - `MG3` ($r_g = 1.50$, $148.50, 146.70, 142.65\ \mathrm{MPa}$): $r_g^2 - 1 = 1.25$, $\mathrm{GCI}_{\mathrm{fine}} = 100(1.25 \times 1.80)/(148.50 \times 1.25) = 1.2121\%$.
     - `MG6` ($r_g = 2.00$, $164.00, 161.50, 151.50\ \mathrm{MPa}$):

$$
p_{\mathrm{obs}}(\mathrm{MG6}) = \frac{\ln(|{-10.00}/{-2.50}|)}{\ln(2.00)} = 2.000, \qquad \mathrm{GCI}_{\mathrm{fine}}(\mathrm{MG6}) = 100\,\frac{1.25 \times 2.50}{164.00 \times (2^2 - 1)} = 0.6352\%.
$$

   - **Missing row `MG4`:** Blank `measured_gci_pct` (MPI checkpoint I/O timeout)—kept strictly blank! (Unverified analytical interpolation would be $0.5537\%$.)
   - **Breakdown row `MG5` ($f_3 = 180.0$, $f_2 = 192.0$, $f_1 = 216.0\ \mathrm{MPa}$):** Here $\varepsilon_{32} = -12.0$ and $\varepsilon_{21} = -24.0$, giving $R_{\mathrm{conv}} = (-24.0)/(-12.0) = 2.000 > 1$ and $p_{\mathrm{obs}} = \ln(0.5)/\ln(2.0) = -1.000$! Stress is *diverging* at a sharp unfilleted re-entrant corner—any script blindly plugging $p = 2$ to report `4.6300%` GCI is completely invalid!

2. **CFL / Peclet stability audit (`labs/cfl-peclet-stability-synthetic.csv`):**
   - **Clean stable runs `CP1`, `CP2`, `CP3`, `CP6`:** All satisfy $\mathrm{CFL} + 2\mathrm{Fo} \le 1.0$ and match $\Gamma_{\mathrm{eff}} = \alpha + \frac{1}{2}u\Delta x$ identically (`CP1`: $0.000600$, `CP2`: $0.000900$, `CP3`: $0.002000$, `CP6`: $0.00150 + 0.5(0.60)(0.005) = 0.003000\ \mathrm{m^2/s}$).
   - **Missing row `CP4`:** Blank due to telemetry ring-buffer overflow—kept strictly blank! (Unverified interpolation would be $0.001050\ \mathrm{m^2/s}$.)
   - **Breakdown row `CP5` ($u = 0.90\ \mathrm{m/s}$, $\Delta x = 2.00\ \mathrm{mm}$, $\Delta t = 3.00\ \mathrm{ms}$, $\alpha = 0.00050\ \mathrm{m^2/s}$):** Here $\mathrm{CFL} = 0.90(3.00)/2.00 = 1.350 > 1.0$ and $\mathrm{CFL} + 2\mathrm{Fo} = 2.100 > 1.0$! Stable modified-equation theory predicts $\Gamma_{\mathrm{eff,pred}} = 0.00050 + 0.5(0.90)(0.002) = 0.001400\ \mathrm{m^2/s}$, yet unstable blow-up spikes CSV `measured_gamma_eff_m2_s` to $0.003640\ \mathrm{m^2/s}$:

$$
\delta_\Gamma(\mathrm{CP5}) = 100\,\frac{0.003640 - 0.001400}{0.001400} = +160.0\%\text{ instability excess!}
$$

3. **Thermo-elastic benchmark audit (`labs/thermo-elastic-benchmark-synthetic.csv`):**
   - **Clean quadratic Q8 runs `TE1`, `TE2`, `TE3`, `TE6`:** Exact closure matches CSV `measured_stress_MPa` to $0.001\ \mathrm{MPa}$: `TE1` ($92.000$), `TE2` ($141.667$), `TE3` ($154.286$), and `TE6` ($E = 115{,}000\ \mathrm{MPa}$, $\nu = 0.320$, $\alpha = 16.0\ \mathrm{ppm/K}$, $\Delta T = 60.0\ \mathrm{K}$):

$$
\sigma_{\mathrm{th}}(\mathrm{TE6}) = \frac{(115{,}000)(16.0 \times 10^{-6})(60.0)}{1 - 0.320} = \frac{110.40}{0.680} = 162.353\ \mathrm{MPa}.
$$

   - **Missing row `TE4`:** Blank due to strain-gauge adhesive debond—kept strictly blank! (Unverified interpolation would be $142.220\ \mathrm{MPa}$.)
   - **Breakdown row `TE5` ($E = 2500.0\ \mathrm{MPa}$, $\nu = 0.495$, $\alpha = 60.0\ \mathrm{ppm/K}$, $\Delta T = 40.0\ \mathrm{K}$, linear Q4 `elem_order = 1`):** Analytical stress is $2500(60 \times 10^{-6})(40)/0.505 = 11.881\ \mathrm{MPa}$, yet volumetric-locked linear Q4 reports $29.703\ \mathrm{MPa}$—a **$+150.0\%$ spurious hydrostatic locking inflation** cured immediately by switching to mixed $u$–$p$ or B-bar/SRI elements!

## Regimes, assumptions, and non-operational scope boundaries

Production V&V campaigns frequently encounter overlapping anomalies—such as a sharp fillet singularity masked by coarse iterative tolerances, or mild CFL excursions smoothed temporarily by aggressive first-order upwind damping—requiring simultaneous residual logging, local error indicators, and $h/p$ sensitivity checks (Module 17). All three synthetic CSV tables and reconciliation procedures in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational tools (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no metrology accreditation, no Professional Engineer (PE) design stamp, no ASME BPVC/V&V regulatory certification, no FAA/EASA flight approval, no university academic credit, and no HR credentialing**.
