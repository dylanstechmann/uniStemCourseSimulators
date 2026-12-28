# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes the expected five-link verification outcomes for `assignments/capstone-candidates.csv`. Every intermediate SI quantity is documented explicitly so learners can audit their own Python scripts or spreadsheets independently. This material belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all outputs are strictly unclassified, educational, unreviewed, and formative-only, conferring **no Professional Engineer (PE) structural design stamp, no ASME Boiler and Pressure Vessel Code (BPVC) Section VIII or nuclear qualification, no FAA/EASA aerospace flight-hardware certification, no safety-critical equipment authorization, no academic credit, and no HR credentialing**.

## Synthetic screening thresholds summary

Standardized constants and unit conventions across all candidates: coolant bulk density $\rho$ in $\mathrm{kg/m^3}$, dynamic viscosity $\mu$ in $\mathrm{Pa\cdot s}$, wall distance $\Delta y_1$ in $\mu\mathrm{m}$ (multiply by $10^{-6}$ for $\mathrm{m}$), streamwise cell width $\Delta x$ and wall thickness $t_w$ and span $L_s$ in $\mathrm{mm}$ (multiply by $10^{-3}$ for $\mathrm{m}$), time step $\Delta t$ in $\mathrm{ms}$, heat flux $q''$ in $\mathrm{kW/m^2}$ (multiply by $10^3$ for $\mathrm{W/m^2}$), linear thermal expansion coefficient $\alpha$ in $\mathrm{ppm/K}$ (multiply by $10^{-6}$ for $\mathrm{K^{-1}}$), elastic modulus $E$, pressure $p_c$, and stresses in $\mathrm{MPa}$, and Roache three-grid safety factor $F_s = 1.25$.

1. **CFD mesh quality, wall $y^+$ & temporal stability (`cfd_numerics`):** $y^+ \le 1.00$, $\mathrm{CFL} \le 0.80$, and $S_{\max} \le 0.80$.
2. **Conjugate heat transfer & thermal margin (`cht_thermal`):** $T_{\mathrm{int}} \le 365.0\ \mathrm{K}$ and $T_{\max} \le 420.0\ \mathrm{K}$.
3. **Thermo-elastic FEA stress & locking screen (`thermo_structural`):** $\mathrm{SF}_y = \sigma_y / \sigma_{\mathrm{vM}} \ge 1.50$ and pure-bending recovery $R_{\mathrm{FE}} \ge 90.0\%$.
4. **Verification & validation Richardson / GCI screen (`vv_gci`):** $0 < R_{\mathrm{conv}} < 1$, $p_{\mathrm{obs}} \ge 1.50$, and $\mathrm{GCI}_{\mathrm{fine}} \le 2.50\%$.
5. **Solver walltime & simulation BOM economics (`compute_econ`):** $t_{\mathrm{wall}} \le 8.00\ \mathrm{h}$ and $\mathrm{LCPS} \le 120.0\ \mathrm{CU/case}$.

## Rehearsal candidate R_MP_1 (all five screens pass)

- **CFD numerics (`cfd_numerics`):** $\mathrm{Re} = 32{,}295$, $\tau_w = 17.25\ \mathrm{Pa}$, $u_\tau = 0.1315\ \mathrm{m/s}$, $y^+ = 0.5896$ ($\le 1.00$), $\mathrm{CFL} = 0.6000$ ($\le 0.80$), $S_{\max} = 0.45$ ($\le 0.80$) — **PASS**.
- **CHT thermal (`cht_thermal`):** $\mathrm{Bi} = 0.1667$, $T_{\mathrm{int}} = 353.00\ \mathrm{K}$ ($\le 365.0$), $T_{\max} = 361.00\ \mathrm{K}$ ($\le 420.0$), $\Delta T_{\mathrm{grad}} = 8.00\ \mathrm{K}$, $\Delta T_{\mathrm{mean}} = 62.00\ \mathrm{K}$ — **PASS**.
- **Thermo-structural (`thermo_structural`):** $\sigma_{\mathrm{th,m}} = 70.27\ \mathrm{MPa}$, $\sigma_{\mathrm{th,b}} = 11.33\ \mathrm{MPa}$, $\sigma_p = 21.60\ \mathrm{MPa}$, $\sigma_{\mathrm{vM}} = 103.20\ \mathrm{MPa}$, $\mathrm{SF}_y = 2.035$ ($\ge 1.50$), $R_{\mathrm{FE}} = 100.0\%$ (quadratic Q8, $\ge 90.0\%$) — **PASS**.
- **V&V Richardson / GCI (`vv_gci`):** $\varepsilon_{32} = -4.80\ \mathrm{MPa}$, $\varepsilon_{21} = -1.20\ \mathrm{MPa}$, $R_{\mathrm{conv}} = 0.2500$, $p_{\mathrm{obs}} = 2.000$ ($\ge 1.50$), $f_{\mathrm{ext}} = 103.20\ \mathrm{MPa}$, $\mathrm{GCI}_{\mathrm{fine}} = 0.4864\%$ ($\le 2.50\%$) — **PASS**.
- **Compute economics (`compute_econ`):** $t_{\mathrm{wall}} = 2.176\ \mathrm{h}$ ($\le 8.00$), $\mathrm{CRF}(0.06, 5) = 0.237396$, $C_{\mathrm{fix}} = 5697.51\ \mathrm{CU/yr}$, $C_{\mathrm{run}} = 17.41\ \mathrm{CU/case}$, $\mathrm{LCPS} = 64.89\ \mathrm{CU/case}$ ($\le 120.0$) — **PASS**.

## Rehearsal candidate R_MP_2 (fails cfd_numerics, cht_thermal, and compute_econ)

Key altered inputs relative to `R_MP_1`: $\Delta y_1 = 16.0\ \mu\mathrm{m}$, $\Delta t = 0.35\ \mathrm{ms}$, $S_{\max} = 0.65$, $q'' = 280.0\ \mathrm{kW/m^2}$, $h = 4000.0\ \mathrm{W/(m^2\cdot K)}$, $t_w = 5.0\ \mathrm{mm}$, $L_s = 20.0\ \mathrm{mm}$, $\sigma_y = 260.0\ \mathrm{MPa}$, $f_1 = 122.90$, $f_2 = 121.40$, $f_3 = 115.40\ \mathrm{MPa}$, $N_{\mathrm{DOF}} = 2.50\ \mathrm{M}$, $\gamma = 1.60$, $C_{\mathrm{lic}} = 18{,}000\ \mathrm{CU/yr}$.

- **CFD numerics (`cfd_numerics`):** $y^+ = 2.3585$ ($> 1.00$), $\mathrm{CFL} = 1.4000$ ($> 0.80$), $S_{\max} = 0.65$ — **FAIL**.
- **CHT thermal (`cht_thermal`):** $\mathrm{Bi} = 0.1667$, $T_{\mathrm{int}} = 375.00\ \mathrm{K}$ ($> 365.0$), $T_{\max} = 386.67\ \mathrm{K}$ — **FAIL**.
- **Thermo-structural (`thermo_structural`):** $\sigma_{\mathrm{th,m}} = 97.28\ \mathrm{MPa}$, $\sigma_{\mathrm{th,b}} = 16.53\ \mathrm{MPa}$, $\sigma_p = 9.60\ \mathrm{MPa}$, $\sigma_{\mathrm{vM}} = 123.41\ \mathrm{MPa}$, $\mathrm{SF}_y = 2.107$ ($\ge 1.50$), $R_{\mathrm{FE}} = 100.0\%$ — **PASS**.
- **V&V Richardson / GCI (`vv_gci`):** $R_{\mathrm{conv}} = 0.2500$, $p_{\mathrm{obs}} = 2.000$, $f_{\mathrm{ext}} = 123.40\ \mathrm{MPa}$, $\mathrm{GCI}_{\mathrm{fine}} = 0.5085\%$ — **PASS**.
- **Compute economics (`compute_econ`):** $t_{\mathrm{wall}} = 7.645\ \mathrm{h}$ ($\le 8.00$), $C_{\mathrm{fix}} = 23{,}697.51\ \mathrm{CU/yr}$, $C_{\mathrm{run}} = 61.16\ \mathrm{CU/case}$, $\mathrm{LCPS} = 258.64\ \mathrm{CU/case}$ ($> 120.0$) — **FAIL**.

## Evaluation candidate summary (`assignments/capstone-candidates.csv`)

| Candidate | $y^+$ | $\mathrm{CFL}$ | $T_{\mathrm{int}}$ (K) | $T_{\max}$ (K) | $\sigma_{\mathrm{vM}}$ (MPa) | $\mathrm{SF}_y$ | $R_{\mathrm{FE}}$ (%) | $p_{\mathrm{obs}}$ | $\mathrm{GCI}_{\mathrm{fine}}$ (%) | $t_{\mathrm{wall}}$ (h) | $\mathrm{LCPS}$ (CU/case) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_MP_1 | 0.590 | 0.600 | 353.00 | 361.00 | 103.20 | 2.035 | 9.56 | 2.000 | 0.4864 | 1.365 | 46.53 | thermo_structural |
| P_MP_2 | 0.559 | 0.607 | 345.00 | 351.00 | 90.17 | 2.551 | 100.00 | 2.000 | 0.4173 | 1.969 | 53.06 | none |
| P_MP_3 | 2.064 | 0.600 | 353.00 | 358.00 | 163.46 | 1.285 | 100.00 | 0.848 | 9.6451 | 2.176 | 64.89 | cfd_numerics, thermo_structural, vv_gci |
| P_MP_4 | 0.590 | 0.600 | 353.00 | 361.00 | 103.20 | 2.035 | 100.00 | 2.000 | 0.4864 | 13.631 | 434.51 | compute_econ |

## Engineering interpretation and scope boundary

Candidate `P_MP_2` is the sole all-pass workflow, pairing wall-resolved $k$–$\omega$ SST cooling ($y^+ = 0.559$, $\mathrm{CFL} = 0.607$, $S_{\max} = 0.38$) with higher-conductivity copper-alloy walls ($T_{\mathrm{int}} = 345.0\ \mathrm{K}$, $T_{\max} = 351.0\ \mathrm{K}$), locking-free quadratic Q8 thermo-elastic FEA ($\sigma_{\mathrm{vM}} = 90.17\ \mathrm{MPa}$, $\mathrm{SF}_y = 2.551$, $R_{\mathrm{FE}} = 100.0\%$), verified second-order GCI convergence ($p_{\mathrm{obs}} = 2.000$, $\mathrm{GCI}_{\mathrm{fine}} = 0.4173\%$), and an AMG-preconditioned open-source FEniCSx/OpenFOAM cluster ($t_{\mathrm{wall}} = 1.969\ \mathrm{h}$, $\mathrm{LCPS} = 53.06\ \mathrm{CU/case}$). By contrast, `P_MP_1` exposes the classic fast-and-cheap linear Q4 shear-locking trap: its $5:1$ aspect-ratio full-integration linear elements slash walltime to $1.365\ \mathrm{h}$ and cost to $46.53\ \mathrm{CU/case}$, yet collapse pure-bending recovery to $R_{\mathrm{FE}} = 9.56\% < 90.0\%$, concealing true bending deformation and stress! Candidate `P_MP_3` combines a skewed near-wall CFD mesh ($S_{\max} = 0.91$, $y^+ = 2.064$), an over-stressed $2.5\ \mathrm{mm}$ channel roof ($\sigma_{\mathrm{vM}} = 163.46\ \mathrm{MPa}$, $\mathrm{SF}_y = 1.285 < 1.50$), and a poorly converged grid sequence ($p_{\mathrm{obs}} = 0.848$, $\mathrm{GCI}_{\mathrm{fine}} = 9.645\%$), while `P_MP_4` demonstrates how clean verified physics still fails engineering delivery when coupled to an unpreconditioned proprietary solver ($\gamma = 1.65$, $C_{\mathrm{lic}} = 24{,}000\ \mathrm{CU/yr}$, $t_{\mathrm{wall}} = 13.631\ \mathrm{h}$, $\mathrm{LCPS} = 434.51\ \mathrm{CU/case}$). Passing these synthetic teaching screens confers no PE structural stamp, ASME BPVC or nuclear qualification, FAA/EASA flight certification, academic credit, or HR credentialing.
