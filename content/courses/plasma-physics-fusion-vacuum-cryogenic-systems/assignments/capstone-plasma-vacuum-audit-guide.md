# Capstone Project Guide: Synthetic Compact Tokamak, UHV Torus & Superconducting Cryogenic Systems Audit

## Project purpose and non-operational scope boundaries

This optional, ungraded capstone project integrates every quantitative pillar across Modules 1 through 14—MHD equilibrium and plasma beta ($\beta_t, q_{95}$), ideal MHD kink, Troyon ballooning ($\beta_N$), and Greenwald density ($f_G$) stability boundaries, D–T fusion reactivity, fuel dilution ($Z_{\mathrm{eff}}$), bremsstrahlung radiation, alpha self-heating, energy gain ($Q_{\mathrm{fus}}$), and divertor radiative heat-flux exhaust ($q_{\mathrm{div}}$), free-molecular ultra-high-vacuum (UHV) series conductance ($S_{\mathrm{eff}}$), wall outgassing equilibrium base pressure ($P_{\mathrm{base}}$), and pump-down time constant ($\tau_{\mathrm{vac}}$), superconducting magnet temperature margin ($\Delta T_{\mathrm{marg}}$), adiabatic quench hot-spot energy density ($e_{\mathrm{quench}}$), cryostat multi-layer insulation (MLI) and cold-mass heat loads ($\dot{Q}_{\mathrm{cold}}$), and Carnot cryoplant wall-plug power ($P_{\mathrm{cryo}}$), together with plant thermal-to-electric conversion, blanket energy multiplication, recirculating power fraction ($f_{\mathrm{recirc}}$), and Synthetic Levelized Energy Cost ($\mathrm{SLEC}$) in arbitrary synthetic unitless currency ($\mathrm{CU}$)—into one coherent **five-link plasma–vacuum–cryogenic systems audit**.

You will screen a suite of synthetic compact toroidal magnetic-confinement, UHV vacuum-vessel, and superconducting magnet designs using exact SI bookkeeping and transparent per-link diagnostics. Every design parameter, physical constant, pass/fail teaching screen, and synthetic currency ($\mathrm{CU}$) budget is strictly **synthetic-original**, unclassified educational material authored with substantial AI assistance for this personal hobby and learning open-source STEM project (`maturity: partial`, `review: unreviewed`, `mode: formative-only`). Passing these algebraic teaching screens NEVER confers nuclear or fusion reactor licensing (NRC or international regulatory approval), tritium-handling or radiological-safety clearance, ASME BPVC pressure-vessel or vacuum-vessel mechanical design approval or stamping, high-voltage, RF-radiation, strong-magnetic-field, or cryogen-safety (liquid helium/nitrogen oxygen-deficiency hazard or quench-venting) operational authorization, Professional Engineer (PE) stamping, academic university credit, or HR credentialing.

## Synthetic datasets and column definitions

Two `synthetic-original` CSV tables in `assignments/` drive the entire five-link audit:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal configurations (`R_TOK_1` and `R_TOK_2`) accompanied by complete step-by-step intermediate values in `assignments/capstone-worked-example.md` so you can verify your spreadsheet or Python audit code before screening new evaluation designs.
- `assignments/capstone-candidates.csv` supplies four evaluation designs (`P_TOK_1` through `P_TOK_4`) constructed to expose distinct, physically realistic multi-link failure traps—including an alluring high-power MHD stability trap, a dirty unbaked-wall vacuum/divertor failure, and a $4.2\ \mathrm{K}$ low-temperature superconductor (LTS) quench and Carnot cryoplant penalty—with **exactly one** candidate passing all five teaching screens.

Both CSV tables share identical column headers: `candidate_id`, `data_status` (always `synthetic-original`), `major_radius_m` ($R_0$), `minor_radius_m` ($a$), `elongation_kappa` ($\kappa$), `toroidal_field_T` ($B_0$), `plasma_current_MA` ($I_p$), `density_1e20_m3` ($n_{20}$, electron density in units of $10^{20}\ \mathrm{m^{-3}}$), `temp_keV` ($T = T_e = T_i$ in $\mathrm{keV}$), `tau_e_s` ($\tau_E$), `zeff` ($Z_{\mathrm{eff}}$), `sigma_v_1e_22_m3_s` ($\langle\sigma v\rangle$ in units of $10^{-22}\ \mathrm{m^3/s}$), `divertor_area_m2` ($A_{\mathrm{div}}$), `div_rad_frac` ($f_{\mathrm{rad,div}}$), `wall_area_m2` ($A_{\mathrm{wall}}$), `outgassing_uPa_m_s` ($q_{\mathrm{out}}$ in $\mu\mathrm{Pa\cdot m^3/(s\cdot m^2)}$, i.e., multiply by $10^{-6}$ for $\mathrm{Pa\cdot m/s}$), `pump_speed_m3_s` ($S_p$), `duct_cond_m3_s` ($C_{\mathrm{duct}}$), `vac_volume_m3` ($V_{\mathrm{vac}}$), `op_temp_K` ($T_{\mathrm{op}}$), `tcs_temp_K` ($T_{\mathrm{cs}}$), `j_wp_A_mm2` ($J_{\mathrm{wp}}$), `rho_cu_nOhm_m` ($\rho_{\mathrm{Cu}}$ in $\mathrm{n\Omega\cdot m}$, multiply by $10^{-9}$ for $\Omega\cdot\mathrm{m}$), `t_dump_s` ($t_{\mathrm{dump}}$), `mli_area_m2` ($A_{\mathrm{MLI}}$), `mli_flux_W_m2` ($q_{\mathrm{MLI}}$), `cold_cond_W` ($\dot{Q}_{\mathrm{cond}}$), `eta_cryo` ($\eta_{\mathrm{cryo}}$), `eta_th` ($\eta_{\mathrm{th}}$), `blanket_mult` ($M_{\mathrm{blk}}$), `eta_aux` ($\eta_{\mathrm{aux}}$), `p_bop_MW` ($P_{\mathrm{BOP}}$), `ann_cost_MCU_yr` ($C_{\mathrm{ann}}$ in million synthetic Currency Units per year), `cap_factor` ($f_{\mathrm{cap}}$), and `notes`. Standardized physical constants across every link: $e = 1.60217663 \times 10^{-19}\ \mathrm{C}$, $\mu_0 = 4\pi \times 10^{-7}\ \mathrm{H/m}$, D–T fusion energy $E_{\mathrm{DT}} = 17.6\ \mathrm{MeV}$, synthetic carbon-like low-$Z$ impurity charge $Z_{\mathrm{imp}} = 6$, and ambient cryoplant heat-rejection temperature $T_{\mathrm{amb}} = 300.0\ \mathrm{K}$.

## Derivation: the five coupled plasma–vacuum–cryogenic screening links

Audit every design across all five physical subsystems independently—never collapse distinct MHD stability violations, vacuum leaks, magnet quench margins, and economic penalties into an opaque weighted average!

### 1. MHD equilibrium, beta & density stability (`mhd_stability`)

For an elongated toroidal plasma of major radius $R_0$, minor radius $a$, elongation $\kappa$, on-axis toroidal field $B_0$ ($\mathrm{T}$), and plasma current $I_p$ ($\mathrm{MA}$), evaluate the shaped edge safety factor $q_{95}$, elliptical torus volume $V_p$, kinetic pressure $p$ (for quasineutral isothermal 50/50 D–T at $n_e = n_{20} \times 10^{20}\ \mathrm{m^{-3}}$ and $T_e = T_i = T$), toroidal beta $\beta_t$, Troyon normalized beta $\beta_N$, and Greenwald density fraction $f_G$ (Modules 5–6):

$$
q_{95} = \frac{5\,a^2\,B_0}{R_0\,I_p}\left(\frac{1 + \kappa^2}{2}\right), \qquad V_p = 2\pi^2\,R_0\,a^2\,\kappa,
$$

$$
p = 2\,n_e\,(10^3\,e\,T_{\mathrm{keV}}), \qquad \beta_t\ (\%) = 100\,\frac{2\mu_0\,p}{B_0^2}, \qquad \beta_N = \beta_t\ (\%)\,\frac{a\,B_0}{I_p}, \qquad f_G = \frac{n_{20}}{I_p / (\pi a^2)}.
$$

*Synthetic teaching screen 1 (`mhd_stability`):* $q_{95} \ge 3.00$ (kink/disruption avoidance), $\beta_N \le 2.80$ (no-wall Troyon ballooning ceiling), **and** $f_G \le 0.85$ (Greenwald radiative density margin).

### 2. Fusion power balance, impurity dilution & divertor exhaust (`fusion_divertor`)

A single representative low-$Z$ wall impurity surrogate of charge $Z_{\mathrm{imp}} = 6$ at effective ionic charge $Z_{\mathrm{eff}}$ dilutes the D–T fuel fraction to $f_{\mathrm{DT}} = (6 - Z_{\mathrm{eff}})/5$ via quasineutrality ($n_{\mathrm{DT}} + 6 n_z = n_e$, $n_{\mathrm{DT}} + 36 n_z = Z_{\mathrm{eff}} n_e$). Because D–T fusion reaction rate scales quadratically with fuel density, impurity dilution imposes a harsh $(f_{\mathrm{DT}})^2$ penalty while simultaneously raising bremsstrahlung radiation linearly with $Z_{\mathrm{eff}}$ (Modules 8–9):

$$
W_{\mathrm{th}}\ (\mathrm{MJ}) = \frac{3}{2}\,p\,V_p \times 10^{-6}, \qquad P_{\mathrm{fus}}\ (\mathrm{MW}) = \frac{1}{4}\,(f_{\mathrm{DT}}\,n_e)^2\,\langle\sigma v\rangle\,E_{\mathrm{DT}}\,V_p \times 10^{-6}, \qquad P_\alpha = 0.20\,P_{\mathrm{fus}},
$$

$$
P_{\mathrm{Br}}\ (\mathrm{MW}) = 5.35 \times 10^{-37}\,Z_{\mathrm{eff}}\,n_e^2\,\sqrt{T_{\mathrm{keV}}}\,V_p \times 10^{-6}, \qquad P_{\mathrm{trans}} = \frac{W_{\mathrm{th}}}{\tau_E},
$$

$$
P_{\mathrm{aux,req}} = P_{\mathrm{trans}} + P_{\mathrm{Br}} - P_\alpha, \qquad Q_{\mathrm{fus}} = \frac{P_{\mathrm{fus}}}{P_{\mathrm{aux,req}}}, \qquad q_{\mathrm{div}}\ (\mathrm{MW/m^2}) = \frac{(1 - f_{\mathrm{rad,div}})\,P_{\mathrm{trans}}}{A_{\mathrm{div}}}.
$$

*Synthetic teaching screen 2 (`fusion_divertor`):* $Q_{\mathrm{fus}} \ge 10.0$ (burning-plasma gain target) **and** $q_{\mathrm{div}} \le 10.0\ \mathrm{MW/m^2}$ (steady actively cooled plasma-facing material teaching ceiling).

### 3. Ultra-high-vacuum conductance & torus base pressure (`vacuum`)

Connecting torus pumping ducts of molecular conductance $C_{\mathrm{duct}}$ ($\mathrm{m^3/s}$) to nominal vacuum pumps of speed $S_p$ ($\mathrm{m^3/s}$) determines effective pumping speed $S_{\mathrm{eff}}$, equilibrium outgassing base pressure $P_{\mathrm{base}}$ (in $\mu\mathrm{Pa}$), and exponential pump-down time constant $\tau_{\mathrm{vac}}$ across vessel volume $V_{\mathrm{vac}}$ (Modules 10–11):

$$
S_{\mathrm{eff}} = \frac{S_p\,C_{\mathrm{duct}}}{S_p + C_{\mathrm{duct}}}, \qquad P_{\mathrm{base}}\ (\mu\mathrm{Pa}) = \frac{q_{\mathrm{out},\mu\mathrm{Pa\cdot m/s}}\,A_{\mathrm{wall}}}{S_{\mathrm{eff}}}, \qquad \tau_{\mathrm{vac}} = \frac{V_{\mathrm{vac}}}{S_{\mathrm{eff}}}.
$$

*Synthetic teaching screen 3 (`vacuum`):* $P_{\mathrm{base}} \le 10.0\ \mu\mathrm{Pa}$ ($1.00 \times 10^{-5}\ \mathrm{Pa}$ pre-shot conditioning target) **and** $\tau_{\mathrm{vac}} \le 30.0\ \mathrm{s}$.

### 4. Superconducting magnet quench margin & cryogenic power (`magnet_cryo`)

Verify superconductor operating temperature margin $\Delta T_{\mathrm{marg}}$, adiabatic hot-spot Joule heating energy density $e_{\mathrm{quench}}$ deposited in the stabilizer during quench detection and dump time $t_{\mathrm{dump}}$ (with $J_{\mathrm{wp}}$ in $\mathrm{A/mm^2}$ and $\rho_{\mathrm{Cu}}$ in $\mathrm{n\Omega\cdot m}$), total cold-mass thermal load $\dot{Q}_{\mathrm{cold}}$, and Carnot cryoplant wall-plug electrical power $P_{\mathrm{cryo}}$ rejecting heat to $T_{\mathrm{amb}} = 300.0\ \mathrm{K}$ (Module 12):

$$
\Delta T_{\mathrm{marg}} = T_{\mathrm{cs}} - T_{\mathrm{op}}, \qquad e_{\mathrm{quench}}\ (\mathrm{J/cm^3}) = 10^{-3}\,\rho_{\mathrm{Cu,n\Omega\cdot m}}\,J_{\mathrm{wp}}^2\,t_{\mathrm{dump}},
$$

$$
\dot{Q}_{\mathrm{cold}} = q_{\mathrm{MLI}}\,A_{\mathrm{MLI}} + \dot{Q}_{\mathrm{cond}}, \qquad P_{\mathrm{cryo}}\ (\mathrm{MW}) = \frac{\dot{Q}_{\mathrm{cold}}}{\eta_{\mathrm{cryo}}}\left(\frac{300.0 - T_{\mathrm{op}}}{T_{\mathrm{op}}}\right) \times 10^{-6}.
$$

*Synthetic teaching screen 4 (`magnet_cryo`):* $\Delta T_{\mathrm{marg}} \ge 5.0\ \mathrm{K}$, $e_{\mathrm{quench}} \le 250.0\ \mathrm{J/cm^3}$, **and** $P_{\mathrm{cryo}} \le 12.0\ \mathrm{MW}$.

### 5. Plant recirculating power fraction & synthetic energy cost (`plant_econ`)

Multiply the $80\%$ fusion neutron power by blanket energy multiplication $M_{\mathrm{blk}}$, add the $20\%$ alpha power and auxiliary heating power to obtain gross thermal power $P_{\mathrm{th}}$ and gross electric output $P_{\mathrm{gross}}$, subtract recirculating auxiliary heating, cryogenic, and balance-of-plant loads to obtain net electric power $P_{\mathrm{net}}$ and recirculating fraction $f_{\mathrm{recirc}}$, and compute Synthetic Levelized Energy Cost ($\mathrm{SLEC}$) in $\mathrm{CU/(MW\cdot h)}$ (Module 14):

$$
P_{\mathrm{th}} = M_{\mathrm{blk}}\,(0.80\,P_{\mathrm{fus}}) + 0.20\,P_{\mathrm{fus}} + P_{\mathrm{aux,req}}, \qquad P_{\mathrm{gross}} = \eta_{\mathrm{th}}\,P_{\mathrm{th}},
$$

$$
P_{\mathrm{recirc}} = \frac{P_{\mathrm{aux,req}}}{\eta_{\mathrm{aux}}} + P_{\mathrm{cryo}} + P_{\mathrm{BOP}}, \qquad P_{\mathrm{net}} = P_{\mathrm{gross}} - P_{\mathrm{recirc}}, \qquad f_{\mathrm{recirc}}\ (\%) = 100\,\frac{P_{\mathrm{recirc}}}{P_{\mathrm{gross}}},
$$

$$
\mathrm{SLEC} = \frac{C_{\mathrm{ann}} \times 10^6}{P_{\mathrm{net}} \times 8760\,f_{\mathrm{cap}}} \quad \left(\mathrm{CU/(MW\cdot h)}\right).
$$

*Synthetic teaching screen 5 (`plant_econ`):* $f_{\mathrm{recirc}} \le 30.0\%$, $P_{\mathrm{net}} \ge 150.0\ \mathrm{MW}$, **and** $\mathrm{SLEC} \le 90.0\ \mathrm{CU/(MW\cdot h)}$.

## Fully worked example

Execute the complete five-link audit on rehearsal design **R_TOK_1** from `assignments/capstone-rehearsal.csv` ($R_0 = 3.30\ \mathrm{m}$, $a = 1.10\ \mathrm{m}$, $\kappa = 1.80$, $B_0 = 9.00\ \mathrm{T}$, $I_p = 10.0\ \mathrm{MA}$, $n_{20} = 1.80$, $T = 14.0\ \mathrm{keV}$, $\tau_E = 1.18\ \mathrm{s}$, $Z_{\mathrm{eff}} = 1.50$, $\langle\sigma v\rangle = 2.40 \times 10^{-22}\ \mathrm{m^3/s}$, $A_{\mathrm{div}} = 12.0\ \mathrm{m^2}$, $f_{\mathrm{rad,div}} = 0.60$, $A_{\mathrm{wall}} = 260\ \mathrm{m^2}$, $q_{\mathrm{out}} = 0.20\ \mu\mathrm{Pa\cdot m/s}$, $S_p = 16.0\ \mathrm{m^3/s}$, $C_{\mathrm{duct}} = 12.0\ \mathrm{m^3/s}$, $V_{\mathrm{vac}} = 140\ \mathrm{m^3}$, $T_{\mathrm{op}} = 20.0\ \mathrm{K}$, $T_{\mathrm{cs}} = 30.0\ \mathrm{K}$, $J_{\mathrm{wp}} = 110\ \mathrm{A/mm^2}$, $\rho_{\mathrm{Cu}} = 1.00\ \mathrm{n\Omega\cdot m}$, $t_{\mathrm{dump}} = 12.0\ \mathrm{s}$, $A_{\mathrm{MLI}} = 500\ \mathrm{m^2}$, $q_{\mathrm{MLI}} = 2.0\ \mathrm{W/m^2}$, $\dot{Q}_{\mathrm{cond}} = 55{,}000\ \mathrm{W}$, $\eta_{\mathrm{cryo}} = 0.25$, $\eta_{\mathrm{th}} = 0.40$, $M_{\mathrm{blk}} = 1.15$, $\eta_{\mathrm{aux}} = 0.50$, $P_{\mathrm{BOP}} = 15.0\ \mathrm{MW}$, $C_{\mathrm{ann}} = 110.0\ \mathrm{MCU/yr}$, $f_{\mathrm{cap}} = 0.80$).

1. **MHD equilibrium & stability (`mhd_stability`):**
   - $q_{95} = \frac{5(1.10^2)(9.00)}{3.30 \times 10.0}\left(\frac{1 + 3.24}{2}\right) = 1.650 \times 2.120 = 3.498 \ge 3.00$.
   - $V_p = 2\pi^2(3.30)(1.10^2)(1.80) = 141.87\ \mathrm{m^3}$, $p = 2(1.80 \times 10^{20})(14{,}000 \times 1.60218 \times 10^{-19}) = 0.8075\ \mathrm{MPa}$.
   - $\beta_t = 100 \times \frac{2\mu_0(0.8075 \times 10^6)}{81.0} = 2.506\%$, $\beta_N = 2.5055 \times \frac{1.10 \times 9.00}{10.0} = 2.480 \le 2.80$, $n_G = 10.0/(\pi \times 1.21) = 2.631$, $f_G = 1.80/2.631 = 0.684 \le 0.85$ — **PASS**.
2. **Fusion power balance & divertor (`fusion_divertor`):**
   - $W_{\mathrm{th}} = 1.5(0.8075)(141.87) = 171.84\ \mathrm{MJ}$, $P_{\mathrm{trans}} = 171.84 / 1.18 = 145.63\ \mathrm{MW}$.
   - $f_{\mathrm{DT}} = (6.0 - 1.50)/5.0 = 0.900$, giving $P_{\mathrm{fus}} = 629.95\ \mathrm{MW}$, $P_\alpha = 125.99\ \mathrm{MW}$, and $P_{\mathrm{Br}} = 13.80\ \mathrm{MW}$.
   - $P_{\mathrm{aux,req}} = 145.63 + 13.80 - 125.99 = 33.44\ \mathrm{MW}$, yielding $Q_{\mathrm{fus}} = 629.95 / 33.44 = 18.84 \ge 10.0$ and $q_{\mathrm{div}} = (0.40 \times 145.63)/12.0 = 4.854\ \mathrm{MW/m^2} \le 10.0$ — **PASS**:

$$
Q_{\mathrm{fus}} = \frac{629.95}{33.44} = 18.84 \ge 10.0, \qquad q_{\mathrm{div}} = \frac{0.40 \times 145.63}{12.0} = 4.854\ \mathrm{MW/m^2} \le 10.0.
$$

3. **UHV conductance & base pressure (`vacuum`):**
   - $S_{\mathrm{eff}} = (16.0 \times 12.0)/(16.0 + 12.0) = 6.857\ \mathrm{m^3/s}$, $P_{\mathrm{base}} = (0.20 \times 260.0)/6.857 = 7.583\ \mu\mathrm{Pa} \le 10.0$, $\tau_{\mathrm{vac}} = 140.0/6.857 = 20.42\ \mathrm{s} \le 30.0$ — **PASS**.
4. **Superconducting magnets & cryogenics (`magnet_cryo`):**
   - $\Delta T_{\mathrm{marg}} = 30.0 - 20.0 = 10.0\ \mathrm{K} \ge 5.0$, $e_{\mathrm{quench}} = 10^{-3}(1.00)(110^2)(12.0) = 145.2\ \mathrm{J/cm^3} \le 250.0$.
   - $\dot{Q}_{\mathrm{cold}} = 2.0(500) + 55{,}000 = 56{,}000\ \mathrm{W}$, giving $P_{\mathrm{cryo}} = \frac{56{,}000}{0.25}(280/20) \times 10^{-6} = 3.136\ \mathrm{MW} \le 12.0$ — **PASS**.
5. **Plant power balance & economics (`plant_econ`):**
   - $P_{\mathrm{th}} = 1.15(0.80 \times 629.95) + 125.99 + 33.44 = 738.99\ \mathrm{MW}$, $P_{\mathrm{gross}} = 0.40(738.99) = 295.59\ \mathrm{MW}$.
   - $P_{\mathrm{recirc}} = 33.44/0.50 + 3.136 + 15.0 = 85.02\ \mathrm{MW}$, yielding $P_{\mathrm{net}} = 210.57\ \mathrm{MW} \ge 150.0$, $f_{\mathrm{recirc}} = 28.76\% \le 30.0\%$, and $\mathrm{SLEC} = 74.54\ \mathrm{CU/(MW\cdot h)} \le 90.0$ — **PASS**:

$$
\mathrm{SLEC} = \frac{110.0 \times 10^6}{210.57 \times 8760 \times 0.80} = 74.54\ \mathrm{CU/(MW\cdot h)} \le 90.0.
$$

Contrast rehearsal design **R_TOK_2** (full table in `assignments/capstone-worked-example.md`): lowering $B_0$ to $6.50\ \mathrm{T}$ while pushing $I_p = 10.5\ \mathrm{MA}$, $Z_{\mathrm{eff}} = 1.90$, and $\tau_E = 0.95\ \mathrm{s}$ passes `vacuum` and `magnet_cryo`, yet collapses $q_{95} = 2.41$ and pushes $\beta_N = 3.27$ (`mhd_stability` fail), drops $Q_{\mathrm{fus}} = 5.58$ and spikes $q_{\mathrm{div}} = 10.85\ \mathrm{MW/m^2}$ (`fusion_divertor` fail), and drives $f_{\mathrm{recirc}} = 75.7\%$ and $\mathrm{SLEC} = 313.1\ \mathrm{CU/(MW\cdot h)}$ (`plant_econ` fail)!

## Self-assessment milestones (Case Studio M1–M5)

- **M1 (Audit pipeline):** Implement all five coupled screening links with exact SI unit conversions (especially $n_{20} \to \mathrm{m^{-3}}$, $T_{\mathrm{keV}} \to \mathrm{J}$, $q_{\mathrm{out}}$ in $\mu\mathrm{Pa\cdot m/s}$, and $\rho_{\mathrm{Cu}}$ in $\mathrm{n\Omega\cdot m}$), verify $f_{\mathrm{DT}}$, $P_{\mathrm{fus}}$, $P_{\mathrm{Br}}$, $S_{\mathrm{eff}}$, $P_{\mathrm{cryo}}$, and $\mathrm{SLEC}$, and record `synthetic-original` provenance.
- **M2 (Rehearsal verification):** Reproduce every metric for `R_TOK_1` and `R_TOK_2` against `assignments/capstone-worked-example.md` and explain why `R_TOK_2` passes vacuum and magnet/cryo screens while failing MHD stability, fusion/divertor, and economics.
- **M3 (Evaluation candidates & uncertainty):** Screen `P_TOK_1` through `P_TOK_4`, confirm `P_TOK_2` as the unique all-pass design, propagate independent GUM quadrature uncertainties into $\beta_t \propto n_e T / B_0^2$, and diagnose each failing candidate's physical root cause (especially `P_TOK_1`'s seductive high-power MHD stability trap).
- **M4 (Coupled upset sensitivity & diagnostic identifiability):** Perturb `R_TOK_1` under an impurity influx ($Z_{\mathrm{eff}}: 1.50 \to 2.20$) and a cryogenic shift to $4.2\ \mathrm{K}$ with MLI degradation ($q_{\mathrm{MLI}} = 20.0\ \mathrm{W/m^2}$), quantify $B_0^4$ fusion power leverage, and prove why a single scalar $P_{\mathrm{aux}}$ jump leaves confinement loss ($\tau_E$) and impurity dilution ($Z_{\mathrm{eff}}$) non-identifiable without orthogonal neutron and bremsstrahlung diagnostics.
- **M5 (Non-operational safety & scope memo):** Document at least two physical idealizations in the 0D five-link algebraic audit (such as volume-averaged 0D profiles omitting peaked core reactivity/radiation, steady algebraic power balance omitting vertical-displacement disruptions and ELM transients, or uniform MLI flux omitting 3D cryostat thermal shorts), propose an analytical bounding check for each, and explicitly disclaim nuclear/NRC reactor licensing, tritium handling, ASME pressure/vacuum-vessel stamping, high-voltage/cryogen-ODH operational authorization, PE stamping, academic credit, and HR credentialing.
