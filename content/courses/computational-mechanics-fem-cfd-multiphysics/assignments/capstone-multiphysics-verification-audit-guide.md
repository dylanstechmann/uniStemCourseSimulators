# Capstone Project Guide: Synthetic Coupled Fluid–Thermal–Structural Multiphysics Verification Audit

## Project purpose and non-operational scope boundaries

This optional, ungraded capstone project integrates every quantitative pillar across Modules 1 through 14—finite-volume mesh skewness, wall-resolved $k$–$\omega$ SST dimensionless wall spacing ($y^+$), and advective Courant–Friedrichs–Lewy ($\mathrm{CFL}$) stability; steady conjugate heat transfer (CHT) Biot number ($\mathrm{Bi}$), fluid–solid interface temperature ($T_{\mathrm{int}}$), and peak solid temperature ($T_{\max}$); thermo-elastic constrained membrane, thermal-gradient bending, and coolant-pressure structural stress ($\sigma_{\mathrm{vM}}$), yield safety factor ($\mathrm{SF}_y$), and Bathe–Hughes full-integration linear quadrilateral (Q4) shear-locking deflection recovery ($R_{\mathrm{FE}}$); ASME V&V 20 / Roache three-grid monotonicity ratio ($R_{\mathrm{conv}}$), observed order of accuracy ($p_{\mathrm{obs}}$), Richardson continuum extrapolation ($f_{\mathrm{ext}}$), and fine-grid Grid Convergence Index ($\mathrm{GCI}_{\mathrm{fine}}$); and sparse solver complexity ($N_{\mathrm{DOF}}^\gamma$), parallel strong-scaling walltime ($t_{\mathrm{wall}}$), Capital Recovery Factor ($\mathrm{CRF}$), open-source (FEniCSx / OpenFOAM / CalculiX / Gmsh) versus proprietary license bill-of-materials (BOM) amortization, and Levelized Cost Per Simulation ($\mathrm{LCPS}$) in arbitrary synthetic unitless currency ($\mathrm{CU}$)—into one unified **five-link coupled multiphysics verification audit**.

You will audit a suite of synthetic actively cooled high-heat-flux cold-plate channel workflows using consistent SI bookkeeping and explicit per-link pass/fail diagnostics. Every geometry, fluid property, alloy parameter, three-grid stress triplet, solver scaling exponent, threshold, and synthetic currency ($\mathrm{CU}$) budget is strictly `synthetic-original` educational material developed with substantial AI assistance for this personal hobby and learning open-source STEM project (`maturity: partial`, `review: unreviewed`, `mode: formative-only`). Passing these algebraic teaching screens NEVER confers a Professional Engineer (PE) structural or thermal design stamp, ASME Boiler and Pressure Vessel Code (BPVC) Section VIII or nuclear component qualification, FAA or EASA aerospace flight-hardware certification, pressure-containment burst clearance, safety-critical regulatory approval, university academic credit, or HR credentialing.

## Synthetic datasets and column definitions

Two `synthetic-original` CSV tables stored in `assignments/` govern the complete five-link audit:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal workflows (`R_MP_1` and `R_MP_2`) paired with complete intermediate SI outputs in `assignments/capstone-worked-example.md` so you can validate your Python script or spreadsheet before screening new evaluation designs.
- `assignments/capstone-candidates.csv` supplies four evaluation workflows (`P_MP_1` through `P_MP_4`) engineered to isolate distinct multiphysics verification traps—including an attractive low-cost linear Q4 shear-locking trap, a skewed coarse-mesh unconverged structural failure, and a clean-physics unpreconditioned proprietary solver budget blow-up—with **exactly one** candidate clearing all five teaching screens.

Both CSV tables share identical column headers: `candidate_id`, `data_status` (always `synthetic-original`), `u_bulk_m_s` ($U$, bulk coolant velocity in $\mathrm{m/s}$), `rho_kg_m3` ($\rho$, liquid coolant density in $\mathrm{kg/m^3}$), `mu_Pa_s` ($\mu$, dynamic viscosity in $\mathrm{Pa\cdot s}$), `D_h_m` ($D_h$, channel hydraulic diameter in $\mathrm{m}$), `dx_mm` ($\Delta x$, streamwise FVM cell spacing in $\mathrm{mm}$), `dy_wall_um` ($\Delta y_1$, first near-wall cell-center height in $\mu\mathrm{m}$), `dt_ms` ($\Delta t$, transient time step in $\mathrm{ms}$), `c_f` ($C_f$, Fanning wall skin-friction coefficient), `skew_max` ($S_{\max}$, maximum mesh equiangle skewness), `q_flux_kW_m2` ($q''$, applied surface heat flux in $\mathrm{kW/m^2}$), `h_conv_W_m2K` ($h$, wall convective heat-transfer coefficient in $\mathrm{W/(m^2\cdot K)}$), `t_wall_mm` ($t_w$, solid channel roof thickness in $\mathrm{mm}$), `k_solid_W_mK` ($k_s$, solid thermal conductivity in $\mathrm{W/(m\cdot K)}$), `T_bulk_K` ($T_b$, coolant bulk temperature in $\mathrm{K}$), `T_ref_K` ($T_{\mathrm{ref}}$, stress-free reference temperature in $\mathrm{K}$), `E_MPa` ($E$, alloy Young's modulus in $\mathrm{MPa}$), `nu` ($\nu$, Poisson's ratio), `alpha_ppm_K` ($\alpha_{\mathrm{ppm}}$, linear thermal expansion coefficient in $10^{-6}\ \mathrm{K^{-1}}$), `p_cool_MPa` ($p_c$, internal coolant pressure in $\mathrm{MPa}$), `span_mm` ($L_s$, unsupported channel roof span in $\mathrm{mm}$), `sigma_y_MPa` ($\sigma_y$, alloy yield strength in $\mathrm{MPa}$), `elem_aspect` ($r_{\mathrm{AR}}$, solid FEA element aspect ratio $a/b$), `elem_order` ($p_{\mathrm{FE}}$: `1` for linear Q4 or `2` for quadratic Q8), `r_grid` ($r_g$, uniform three-grid refinement ratio), `f_fine_MPa`, `f_med_MPa`, `f_coarse_MPa` (peak von Mises stress functionals $f_1, f_2, f_3$ in $\mathrm{MPa}$ on fine, medium, and coarse grids), `F_s` ($F_s = 1.25$, Roache three-grid safety factor), `n_dofs_M` ($N_{\mathrm{DOF}}$, fine-mesh degrees of freedom in millions), `solver_exp` ($\gamma$, solver walltime complexity exponent), `t_ref_min` ($t_{\mathrm{ref}}$, reference 1-node solve time in minutes at $1.0\ \mathrm{M}$ DOFs), `n_nodes` ($N_{\mathrm{nodes}}$, parallel compute nodes), `par_eff` ($\eta_{\mathrm{par}}$, strong-scaling parallel efficiency), `n_cases_yr` ($N_{\mathrm{cases}}$, annual verification cases), `lic_ann_CU` ($C_{\mathrm{lic}}$, annual commercial license fee in synthetic $\mathrm{CU/yr}$), `hw_cap_CU` ($C_{\mathrm{hw}}$, cluster hardware capital BOM in $\mathrm{CU}$), `r_disc` ($r$, annual discount rate), `life_yr` ($N_{\mathrm{yr}}$, hardware amortization horizon in years), `node_hr_CU` ($c_{\mathrm{op}}$, power and operations cost in $\mathrm{CU/(node\cdot h)}$), and `notes`.

## Derivation: the five coupled multiphysics verification screening links

Audit every candidate independently across all five engineering links—never merge distinct numerical stability violations, coolant boiling risks, locking artifacts, discretization errors, and economic blow-ups into a single opaque composite score!

### 1. CFD mesh quality, near-wall $y^+$ & temporal stability (`cfd_numerics`)

Compute channel Reynolds number $\mathrm{Re}$, wall shear stress $\tau_w$, friction velocity $u_\tau$, first-cell dimensionless wall distance $y^+$ (converting $\Delta y_1$ from $\mu\mathrm{m}$ to $\mathrm{m}$ by multiplying by $10^{-6}$), and advective $\mathrm{CFL}$ number (Modules 6, 8, and 10):

$$
\mathrm{Re} = \frac{\rho\,U\,D_h}{\mu}, \qquad \tau_w = \frac{1}{2}\,C_f\,\rho\,U^2, \qquad u_\tau = \sqrt{\frac{\tau_w}{\rho}} = U\sqrt{\frac{C_f}{2}},
$$

$$
y^+ = \frac{\rho\,u_\tau\,(\Delta y_1 \times 10^{-6})}{\mu}, \qquad \mathrm{CFL} = \frac{U\,(\Delta t \times 10^{-3})}{\Delta x \times 10^{-3}} = \frac{U\,\Delta t_{\mathrm{ms}}}{\Delta x_{\mathrm{mm}}}.
$$

*Synthetic teaching screen 1 (`cfd_numerics`):* $y^+ \le 1.00$ (wall-resolved viscous-sublayer integration for $k$–$\omega$ SST), $\mathrm{CFL} \le 0.80$ (bounded temporal accuracy and explicit/PISO stability), **and** $S_{\max} \le 0.80$ (unstructured cell skewness ceiling).

### 2. Conjugate heat transfer (CHT) & thermal margin (`cht_thermal`)

Converting applied surface heat flux $q''$ to $\mathrm{W/m^2}$ ($q'' \times 10^3$) and wall thickness $t_w$ to $\mathrm{m}$ ($t_w \times 10^{-3}$), evaluate wall Biot number $\mathrm{Bi}$, coolant–solid interface temperature $T_{\mathrm{int}}$, heated-face peak solid temperature $T_{\max}$, through-wall thermal gradient $\Delta T_{\mathrm{grad}}$, and mean temperature rise $\Delta T_{\mathrm{mean}}$ above stress-free reference $T_{\mathrm{ref}}$ (Module 11):

$$
\mathrm{Bi} = \frac{h\,(t_w \times 10^{-3})}{k_s}, \qquad T_{\mathrm{int}} = T_b + \frac{q'' \times 10^3}{h}, \qquad T_{\max} = T_{\mathrm{int}} + \frac{(q'' \times 10^3)(t_w \times 10^{-3})}{k_s},
$$

$$
\Delta T_{\mathrm{grad}} = T_{\max} - T_{\mathrm{int}}, \qquad \Delta T_{\mathrm{mean}} = \frac{T_{\max} + T_{\mathrm{int}}}{2} - T_{\mathrm{ref}}.
$$

*Synthetic teaching screen 2 (`cht_thermal`):* $T_{\mathrm{int}} \le 365.0\ \mathrm{K}$ (single-phase liquid subcooled boiling margin) **and** $T_{\max} \le 420.0\ \mathrm{K}$ (solid copper-alloy creep/softening teaching ceiling).

### 3. Thermo-elastic FEA stress & Q4 shear-locking audit (`thermo_structural`)

Converting linear thermal expansion $\alpha = \alpha_{\mathrm{ppm}} \times 10^{-6}\ \mathrm{K^{-1}}$, superpose partially restrained biaxial membrane thermal stress ($40\%$ in-plane restraint factor), clamped through-wall thermal-gradient bending stress, and clamped roof coolant-pressure bending stress across unsupported channel span $L_s$ (Modules 4 and 11):

$$
\sigma_{\mathrm{th,m}} = 0.40\,\frac{E\,\alpha\,\Delta T_{\mathrm{mean}}}{1 - \nu}, \qquad \sigma_{\mathrm{th,b}} = \frac{E\,\alpha\,\Delta T_{\mathrm{grad}}}{2(1 - \nu)}, \qquad \sigma_p = \frac{p_c}{2}\left(\frac{L_s}{t_w}\right)^2,
$$

$$
\sigma_{\mathrm{vM}} = \sigma_{\mathrm{th,m}} + \sigma_{\mathrm{th,b}} + \sigma_p, \qquad \mathrm{SF}_y = \frac{\sigma_y}{\sigma_{\mathrm{vM}}}.
$$

To guard against false structural confidence from parasitic shear locking, evaluate the exact Bathe–Hughes pure-bending deflection recovery ratio $R_{\mathrm{FE}}$ (%) for full-integration linear quadrilateral (`elem_order == 1`, Q4) versus quadratic serendipity (`elem_order == 2`, Q8) solid elements (Module 4):

$$
R_{\mathrm{FE}}\ (\%) = \begin{cases} 100\,\dfrac{1 - \nu^2}{1 + \dfrac{1 - \nu}{2}\,r_{\mathrm{AR}}^2}, & \text{if } p_{\mathrm{FE}} = 1\ \text{(linear Q4)}, \\[10pt] 100.0, & \text{if } p_{\mathrm{FE}} = 2\ \text{(quadratic Q8)}. \end{cases}
$$

*Synthetic teaching screen 3 (`thermo_structural`):* $\mathrm{SF}_y \ge 1.50$ (yield safety factor) **and** $R_{\mathrm{FE}} \ge 90.0\%$ (eliminating Q4 shear-locking under-prediction of deflection and stress).

### 4. Verification & validation: Richardson extrapolation & GCI (`vv_gci`)

From the three systematically refined grids ($r_g = h_2/h_1 = h_3/h_2$) reporting fine, medium, and coarse peak stresses $(f_1, f_2, f_3)$, compute convergence ratio $R_{\mathrm{conv}}$, observed order of accuracy $p_{\mathrm{obs}}$, Richardson extrapolated continuum limit $f_{\mathrm{ext}}$, and Roache fine-grid Grid Convergence Index $\mathrm{GCI}_{\mathrm{fine}}$ (%) (Module 12):

$$
\varepsilon_{32} = f_3 - f_2, \qquad \varepsilon_{21} = f_2 - f_1, \qquad R_{\mathrm{conv}} = \frac{\varepsilon_{21}}{\varepsilon_{32}}, \qquad p_{\mathrm{obs}} = \frac{\ln\!\left(\left|\varepsilon_{32} / \varepsilon_{21}\right|\right)}{\ln(r_g)},
$$

$$
f_{\mathrm{ext}} = f_1 + \frac{f_1 - f_2}{r_g^{p_{\mathrm{obs}}} - 1}, \qquad \mathrm{GCI}_{\mathrm{fine}}\ (\%) = 100\,\frac{F_s\,|f_1 - f_2|}{|f_1|\left(r_g^{p_{\mathrm{obs}}} - 1\right)}.
$$

*Synthetic teaching screen 4 (`vv_gci`):* $0 < R_{\mathrm{conv}} < 1$ (strict monotonic convergence), $p_{\mathrm{obs}} \ge 1.50$ (verified near-second-order asymptotic discretization), **and** $\mathrm{GCI}_{\mathrm{fine}} \le 2.50\%$ (bounded discretization uncertainty).

### 5. Solver walltime & open-source vs. proprietary simulation BOM economics (`compute_econ`)

Combine fine-mesh solver complexity ($N_{\mathrm{DOF}}^\gamma$, contrasting near-linear AMG preconditioning $\gamma \approx 1.15$ against unpreconditioned iterative or sparse direct solvers $\gamma \approx 1.60$–$1.70$) with parallel strong-scaling efficiency $\eta_{\mathrm{par}}$, Capital Recovery Factor $\mathrm{CRF}(r, N_{\mathrm{yr}})$, annual hardware amortization plus software licensing $C_{\mathrm{fix}}$, per-run cluster energy/operations cost $C_{\mathrm{run}}$, and Levelized Cost Per Simulation $\mathrm{LCPS}$ in synthetic $\mathrm{CU/case}$ (Modules 5 and 14):

$$
t_{\mathrm{wall}}\ (\mathrm{h}) = \frac{t_{\mathrm{ref}}\,\left(N_{\mathrm{DOF}}\right)^{\gamma}}{60.0\,N_{\mathrm{nodes}}\,\eta_{\mathrm{par}}}, \qquad \mathrm{CRF}(r, N_{\mathrm{yr}}) = \frac{r(1 + r)^{N_{\mathrm{yr}}}}{(1 + r)^{N_{\mathrm{yr}}} - 1},
$$

$$
C_{\mathrm{fix}} = C_{\mathrm{hw}}\,\mathrm{CRF}(r, N_{\mathrm{yr}}) + C_{\mathrm{lic}}, \qquad C_{\mathrm{run}} = N_{\mathrm{nodes}}\,t_{\mathrm{wall}}\,c_{\mathrm{op}}, \qquad \mathrm{LCPS} = \frac{C_{\mathrm{fix}}}{N_{\mathrm{cases}}} + C_{\mathrm{run}}.
$$

*Synthetic teaching screen 5 (`compute_econ`):* $t_{\mathrm{wall}} \le 8.00\ \mathrm{h}$ (overnight turnaround ceiling) **and** $\mathrm{LCPS} \le 120.0\ \mathrm{CU/case}$ (synthetic verification cost ceiling).

## Fully worked example

Execute the complete five-link audit on rehearsal design **R_MP_1** from `assignments/capstone-rehearsal.csv` ($U = 2.40\ \mathrm{m/s}$, $\rho = 998.0\ \mathrm{kg/m^3}$, $\mu = 8.90 \times 10^{-4}\ \mathrm{Pa\cdot s}$, $D_h = 0.012\ \mathrm{m}$, $\Delta x = 0.60\ \mathrm{mm}$, $\Delta y_1 = 4.0\ \mu\mathrm{m}$, $\Delta t = 0.15\ \mathrm{ms}$, $C_f = 0.0060$, $S_{\max} = 0.45$, $q'' = 240.0\ \mathrm{kW/m^2}$, $h = 5000.0\ \mathrm{W/(m^2\cdot K)}$, $t_w = 4.0\ \mathrm{mm}$, $k_s = 120.0\ \mathrm{W/(m\cdot K)}$, $T_b = 305.0\ \mathrm{K}$, $T_{\mathrm{ref}} = 295.0\ \mathrm{K}$, $E = 110{,}000\ \mathrm{MPa}$, $\nu = 0.34$, $\alpha_{\mathrm{ppm}} = 17.0$, $p_c = 1.20\ \mathrm{MPa}$, $L_s = 24.0\ \mathrm{mm}$, $\sigma_y = 210.0\ \mathrm{MPa}$, $r_{\mathrm{AR}} = 2.0$, $p_{\mathrm{FE}} = 2$, $r_g = 2.0$, $f_1 = 102.80$, $f_2 = 101.60$, $f_3 = 96.80\ \mathrm{MPa}$, $F_s = 1.25$, $N_{\mathrm{DOF}} = 1.20\ \mathrm{M}$, $\gamma = 1.15$, $t_{\mathrm{ref}} = 180.0\ \mathrm{min}$, $N_{\mathrm{nodes}} = 2.0$, $\eta_{\mathrm{par}} = 0.85$, $N_{\mathrm{cases}} = 120.0$, $C_{\mathrm{lic}} = 0.0$, $C_{\mathrm{hw}} = 24{,}000\ \mathrm{CU}$, $r = 0.060$, $N_{\mathrm{yr}} = 5.0$, $c_{\mathrm{op}} = 4.0\ \mathrm{CU/(node\cdot h)}$).

1. **CFD numerics (`cfd_numerics`):**
   - $\mathrm{Re} = 998.0(2.40)(0.012)/(8.90 \times 10^{-4}) = 32{,}295$, $u_\tau = 2.40\sqrt{0.0030} = 0.13145\ \mathrm{m/s}$.
   - $y^+ = 998.0(0.13145)(4.0 \times 10^{-6})/(8.90 \times 10^{-4}) = 0.5896 \le 1.00$, $\mathrm{CFL} = 2.40(0.15)/0.60 = 0.6000 \le 0.80$, $S_{\max} = 0.45 \le 0.80$ — **PASS**.
2. **CHT thermal (`cht_thermal`):**
   - $\mathrm{Bi} = 5000(0.004)/120 = 0.1667$, $T_{\mathrm{int}} = 305.0 + 240{,}000/5000 = 353.00\ \mathrm{K} \le 365.0$, $T_{\max} = 353.00 + 240{,}000(0.004)/120 = 361.00\ \mathrm{K} \le 420.0$, $\Delta T_{\mathrm{grad}} = 8.00\ \mathrm{K}$, $\Delta T_{\mathrm{mean}} = 62.00\ \mathrm{K}$ — **PASS**.
3. **Thermo-structural (`thermo_structural`):**
   - $\sigma_{\mathrm{th,m}} = 0.40(110{,}000)(17.0 \times 10^{-6})(62.00)/0.66 = 70.27\ \mathrm{MPa}$, $\sigma_{\mathrm{th,b}} = 110{,}000(17.0 \times 10^{-6})(8.00)/(2 \times 0.66) = 11.33\ \mathrm{MPa}$, $\sigma_p = 0.5(1.20)(24.0/4.0)^2 = 21.60\ \mathrm{MPa}$:

$$
\sigma_{\mathrm{vM}} = 70.27 + 11.33 + 21.60 = 103.20\ \mathrm{MPa}, \qquad \mathrm{SF}_y = \frac{210.0}{103.20} = 2.035 \ge 1.50, \qquad R_{\mathrm{FE}} = 100.0\% \ge 90.0\%\ (\textbf{PASS}).
$$

4. **V&V Richardson / GCI (`vv_gci`):**
   - $\varepsilon_{32} = 96.80 - 101.60 = -4.80\ \mathrm{MPa}$, $\varepsilon_{21} = 101.60 - 102.80 = -1.20\ \mathrm{MPa}$, $R_{\mathrm{conv}} = 0.2500 \in (0, 1)$, $p_{\mathrm{obs}} = \ln(4.0)/\ln(2.0) = 2.000 \ge 1.50$.
   - $f_{\mathrm{ext}} = 102.80 + 1.20 / (2^2 - 1) = 103.20\ \mathrm{MPa}$, and

$$
\mathrm{GCI}_{\mathrm{fine}} = 100\,\frac{1.25 \times 1.20}{102.80 \times 3.0} = 0.4864\% \le 2.50\%\ (\textbf{PASS}).
$$

5. **Compute economics (`compute_econ`):**
   - $t_{\mathrm{wall}} = 180.0(1.20^{1.15}) / (60.0 \times 2.0 \times 0.85) = 2.176\ \mathrm{h} \le 8.00$, $\mathrm{CRF}(0.060, 5) = 0.237396$, $C_{\mathrm{fix}} = 5697.51\ \mathrm{CU/yr}$, $C_{\mathrm{run}} = 2.0(2.176)(4.0) = 17.41\ \mathrm{CU/case}$:

$$
\mathrm{LCPS} = \frac{5697.51}{120.0} + 17.41 = 47.48 + 17.41 = 64.89\ \mathrm{CU/case} \le 120.0\ (\textbf{PASS}).
$$

Contrast rehearsal workflow **R_MP_2** (full table in `assignments/capstone-worked-example.md`): coarsening near-wall height to $\Delta y_1 = 16.0\ \mu\mathrm{m}$ and time step to $0.35\ \mathrm{ms}$ violates $y^+ = 2.359$ and $\mathrm{CFL} = 1.400$ (`cfd_numerics` fail), raising heat flux to $280\ \mathrm{kW/m^2}$ at $h = 4000\ \mathrm{W/(m^2\cdot K)}$ pushes $T_{\mathrm{int}} = 375.0\ \mathrm{K}$ above the boiling margin (`cht_thermal` fail), and licensing an unpreconditioned commercial solver ($C_{\mathrm{lic}} = 18{,}000\ \mathrm{CU/yr}$, $\gamma = 1.60$) inflates $\mathrm{LCPS} = 258.64\ \mathrm{CU/case}$ (`compute_econ` fail) even while `thermo_structural` ($\mathrm{SF}_y = 2.107$) and `vv_gci` ($\mathrm{GCI} = 0.5085\%$) pass!

## Self-assessment milestones (Case Studio M1–M5)

- **M1 (Audit pipeline):** Implement all five coupled multiphysics links with exact SI unit conversions ($\Delta y_1$ in $\mu\mathrm{m}$, $\Delta x, t_w, L_s$ in $\mathrm{mm}$, $\Delta t$ in $\mathrm{ms}$, $q''$ in $\mathrm{kW/m^2}$, $\alpha$ in $\mathrm{ppm/K}$), verify $\sigma_{\mathrm{vM}}$, $R_{\mathrm{FE}}$, $p_{\mathrm{obs}}$, $\mathrm{GCI}_{\mathrm{fine}}$, and $\mathrm{LCPS}$, and record `synthetic-original` provenance.
- **M2 (Rehearsal verification):** Reproduce every intermediate SI output for `R_MP_1` and `R_MP_2` against `assignments/capstone-worked-example.md` and explain why `R_MP_2` passes `thermo_structural` and `vv_gci` while failing `cfd_numerics`, `cht_thermal`, and `compute_econ`.
- **M3 (Evaluation candidates & uncertainty):** Screen `P_MP_1` through `P_MP_4`, confirm `P_MP_2` as the unique all-pass design, propagate independent GUM quadrature uncertainties into thermo-elastic stress $\sigma_{\mathrm{th}} \propto E\alpha\Delta T/(1-\nu)$, and diagnose `P_MP_1`'s Q4 shear-locking trap, `P_MP_3`'s triple mesh/stress/GCI breakdown, and `P_MP_4`'s solver-license walltime failure.
- **M4 (Coupled upset sensitivity & locking identifiability):** Perturb `R_MP_1` under a channel fouling upset ($q'' = 280\ \mathrm{kW/m^2}$, $h = 2400\ \mathrm{W/(m^2\cdot K)}$) and a 3D $2\times$ uniform mesh refinement ($N_{\mathrm{DOF}}: 1.20 \to 9.60\ \mathrm{M}$), compute the exact cooling restoration threshold $h_{\min}$, and prove via Jacobian rank why a single-mesh Q4 deflection shortfall leaves physical stiffness shift and shear locking non-identifiable without orthogonal $p$- and $h$-refinement probes.
- **M5 (Non-PE & non-safety-certification scope memo):** Document at least two physical idealizations in the 1D/algebraic five-link verification model (such as uniform 1D heat transfer omitting 3D hot-spot corner concentrations, linear elastic superposition omitting cyclic ratcheting/creep, or isotropic smooth GCI omitting re-entrant stress singularities), propose a concrete analytical bounding check for each, and explicitly disclaim Professional Engineer (PE) stamping, ASME BPVC pressure-vessel/nuclear qualification, FAA/EASA flight certification, academic credit, and HR credentialing.
