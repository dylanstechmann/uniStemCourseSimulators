# Capstone Project Guide: Synthetic Catalytic Packed-Bed Reactor & Adsorption/Pervaporation Solvent-Recovery Audit

## Project purpose and non-operational scope boundaries

This optional, ungraded capstone project integrates every core discipline across Modules 1 through 14—porous pellet diffusion and Thiele effectiveness ($\phi, \eta$), external film Damköhler resistance ($\mathrm{Da}_{\mathrm{ext}}, \eta_{\mathrm{ov}}$), separable catalyst deactivation time-on-stream averaging ($\bar{a}_{\mathrm{run}}$), non-ideal Tanks-in-Series conversion ($N_{\mathrm{TIS}}$), Ergun packed-bed hydraulics ($\Delta P_{\mathrm{bed}}$), Semenov/Barkelew thermal parametric sensitivity ($\psi_{\mathrm{th}}$), fixed-bed adsorption breakthrough ($\mathrm{LUB}, t_b$), pervaporation solvent recovery ($R_{\mathrm{solv}}$), synthetic unitless currency ($\mathrm{CU}$) levelized production and recovery cost ($\mathrm{LPRC}$), GUM uncertainty propagation, and transport-disguised kinetics identifiability—into one coherent **five-link reactor–separator audit**. You will evaluate a suite of synthetic benign closed-loop catalytic packed-bed and solvent-recovery units producing $M_{\mathrm{prod,yr}} = 12{,}000\ \mathrm{kg/yr}$ of a generic benign chemical surrogate $B$ from $A$ in a benign aqueous–ethanol carrier solvent ($6000\ \mathrm{h/yr}$ annual runtime). Every candidate unit, kinetic parameter, synthetic currency ($\mathrm{CU}$) budget, and pass/fail teaching threshold is strictly **synthetic-original** educational material authored with substantial AI assistance for this personal hobby and learning open-source STEM project. Passing these algebraic teaching screens NEVER confers chemical synthesis authorization, hazardous-material clearance, industrial plant or pressure-vessel ASME approval, emergency relief sizing, Professional Engineer (PE) stamping, academic credit, or HR credentialing.

## Synthetic datasets and column definitions

Two `synthetic-original` CSV tables in `assignments/` drive the audit:

- `assignments/capstone-rehearsal.csv` contains two rehearsal designs (`R_CAT_1` and `R_CAT_2`) paired with full step-by-step intermediate values in `assignments/capstone-worked-example.md` so you can verify your spreadsheet or Python audit pipeline before screening new candidates.
- `assignments/capstone-candidates.csv` contains four evaluation candidates (`P_CAT_1` through `P_CAT_4`) engineered to exhibit distinct multi-link physical failure patterns, with **exactly one** candidate passing all five teaching screens.

Both CSVs share identical columns: `candidate_id`, `data_status` (always `synthetic-original`), `pellet_radius_m` ($R_p$), `intrinsic_kv_1_s` ($k_v$), `eff_diffusivity_m2_s` ($D_e$), `film_kc_m_s` ($k_c$), `deact_kd_1_h` ($k_d$), `run_time_h` ($t_{\mathrm{run}}$), `bed_length_m` ($L_{\mathrm{bed}}$), `superficial_vel_m_s` ($u_s$), `bed_voidage` ($\varepsilon$), `fluid_visc_Pa_s` ($\mu$), `fluid_density_kg_m3` ($\rho_f$), `tis_tanks_N` ($N_{\mathrm{TIS}}$), `bed_volume_m3` ($V_{\mathrm{bed}}$), `feed_conc_mol_m3` ($C_{A0}$), `rxn_enthalpy_J_mol` ($-\Delta H_{\mathrm{rxn}}$), `activation_ea_J_mol` ($E_a$), `coolant_temp_K` ($T_a$), `jacket_UA_W_K` ($UA$), `ads_density_kg_m3` ($\rho_{\mathrm{ads}}$), `ads_loading_mg_g` ($q_0$), `ads_length_m` ($L_{\mathrm{ads}}$), `ads_vel_m_h` ($u_{\mathrm{ads}}$), `imp_conc_mg_L` ($C_{\mathrm{imp},0}$), `ads_lub_m` ($\mathrm{LUB}$), `solvent_rec_pct` ($R_{\mathrm{solv}}$), `rxn_sec_kWh_kg` ($\mathrm{SEC}_{\mathrm{rxn}}$), `sep_sec_kWh_kg` ($\mathrm{SEC}_{\mathrm{sep}}$), `fixed_cost_CU_yr` ($C_{\mathrm{fixed,yr}}$), `cat_mass_kg` ($m_{\mathrm{cat}}$), `annual_prod_kg_yr` ($M_{\mathrm{prod,yr}}$), `solvent_ratio_kg_kg` ($s_{\mathrm{ratio}}$), and `notes`. Standardized synthetic constants across all rows: $R_g = 8.3145\ \mathrm{J/(mol\cdot K)}$, annual catalyst replacement charge $c_{\mathrm{cat}} = 40.0\ \mathrm{CU/kg}$, synthetic electricity tariff $p_{\mathrm{elec}} = 0.15\ \mathrm{CU/(kW\cdot h)}$, and fresh benign solvent makeup cost $c_{\mathrm{solv}} = 2.00\ \mathrm{CU/kg}$.

## Derivation: the five coupled catalysis–separation screening links

Audit every candidate across all five physical links independently—never hide distinct transport, hydraulic, thermal, breakthrough, and economic failures inside a single opaque weighted score!

### 1. Catalytic pellet intraparticle & external transport (`transport`)

From pellet radius $R_p$, intrinsic volumetric rate constant $k_v$, effective pore diffusivity $D_e$, and external film transfer coefficient $k_c$, compute spherical Thiele modulus $\phi$, exact spherical effectiveness factor $\eta$, observable Weisz–Prater modulus $C_{\mathrm{WP}}$, external film Damköhler number $\mathrm{Da}_{\mathrm{ext}}$ (using sphere volume-to-external-area length $R_p/3$), and **overall effectiveness factor** $\eta_{\mathrm{ov}}$ (Modules 3–5):

$$
\phi = R_p\sqrt{\frac{k_v}{D_e}}, \qquad \eta = \frac{3}{\phi^2}\left(\phi\coth\phi - 1\right), \qquad C_{\mathrm{WP}} = \eta\,\phi^2,
$$

$$
\mathrm{Da}_{\mathrm{ext}} = \frac{\eta\,k_v\,R_p}{3\,k_c}, \qquad \eta_{\mathrm{ov}} = \frac{\eta}{1 + \mathrm{Da}_{\mathrm{ext}}}.
$$

*Synthetic teaching screen 1 (`transport`):* $\eta_{\mathrm{ov}} \ge 0.55$ **and** $\mathrm{Da}_{\mathrm{ext}} \le 0.15$.

### 2. Non-ideal packed-bed conversion, deactivation & Ergun pressure drop (`reactor`)

Over active run duration $t_{\mathrm{run}}$ with first-order coking constant $k_d$ ($\mathrm{h^{-1}}$), the run-averaged activity factor is $\bar{a}_{\mathrm{run}}$ (Module 6). Multiplying by overall effectiveness $\eta_{\mathrm{ov}}$, solid volume fraction $(1 - \varepsilon)$, and superficial residence time $\tau_{\mathrm{bed}} = L_{\mathrm{bed}} / u_s$ gives effective cycle-average Damköhler number $\mathrm{Da}_{\mathrm{eff}}$, which enters the Tanks-in-Series ($N_{\mathrm{TIS}}$) conversion equation (Module 10) alongside full Ergun packed-bed pressure drop ($d_p = 2 R_p$, Module 7):

$$
\bar{a}_{\mathrm{run}} = \frac{1 - e^{-k_d t_{\mathrm{run}}}}{k_d\,t_{\mathrm{run}}}, \qquad \mathrm{Da}_{\mathrm{eff}} = \eta_{\mathrm{ov}}\,\bar{a}_{\mathrm{run}}\,k_v\,(1 - \varepsilon)\,\frac{L_{\mathrm{bed}}}{u_s}, \qquad X_{\mathrm{rxn}}\ (\%) = 100\left[1 - \left(1 + \frac{\mathrm{Da}_{\mathrm{eff}}}{N_{\mathrm{TIS}}}\right)^{-N_{\mathrm{TIS}}}\right],
$$

$$
\Delta P_{\mathrm{bed}} = L_{\mathrm{bed}}\left[\frac{150\,\mu\,(1 - \varepsilon)^2\,u_s}{\varepsilon^3\,d_p^2} + \frac{1.75\,\rho_f\,(1 - \varepsilon)\,u_s^2}{\varepsilon^3\,d_p}\right].
$$

*Synthetic teaching screen 2 (`reactor`):* $X_{\mathrm{rxn}} \ge 80.0\%$ **and** $\Delta P_{\mathrm{bed}} \le 25{,}000\ \mathrm{Pa}$.

### 3. Thermal parametric sensitivity safety margin (`thermal`)

Evaluate fresh-catalyst peak volumetric heat release $\dot{Q}_{\mathrm{rxn},0}$ ($\mathrm{W}$) against jacket conductance $UA$ ($\mathrm{W/K}$) and the Semenov pre-runaway temperature scale $\Delta T_{\mathrm{crit}}$ (Module 9):

$$
\Delta T_{\mathrm{crit}} = \frac{R_g\,T_a^2}{E_a}, \qquad \dot{Q}_{\mathrm{rxn},0} = V_{\mathrm{bed}}\,(1 - \varepsilon)\,\eta_{\mathrm{ov}}\,k_v\,C_{A0}\,(-\Delta H_{\mathrm{rxn}}), \qquad \psi_{\mathrm{th}} = \frac{\dot{Q}_{\mathrm{rxn},0}}{UA\,\Delta T_{\mathrm{crit}}}.
$$

*Synthetic teaching screen 3 (`thermal`):* $\psi_{\mathrm{th}} \le 0.300$ (conservative screening margin below the $e^{-1} = 0.3679$ Semenov runaway ceiling).

### 4. Fixed-bed adsorption breakthrough & pervaporation solvent recovery (`separation`)

Polishing feed/recycle trace impurities through the fixed-bed adsorber of length $L_{\mathrm{ads}}$ and unused-bed length $\mathrm{LUB}$ sets stoichiometric time $t_{\mathrm{st}}$ and breakthrough run time $t_b$ (Module 11), paired with closed-loop pervaporation solvent recovery $R_{\mathrm{solv}}$ (Module 12):

$$
t_{\mathrm{st}} = \frac{\rho_{\mathrm{ads}}\,q_0\,L_{\mathrm{ads}}}{u_{\mathrm{ads}}\,C_{\mathrm{imp},0}}, \qquad t_b = t_{\mathrm{st}}\left(1 - \frac{\mathrm{LUB}}{L_{\mathrm{ads}}}\right).
$$

*Synthetic teaching screen 4 (`separation`):* $t_b \ge 48.0\ \mathrm{h}$ **and** $R_{\mathrm{solv}} \ge 92.0\%$.

### 5. Total specific energy & synthetic levelized production/recovery cost (`economics`)

Combining reaction/compression specific energy with separation/pervaporation vacuum energy gives $\mathrm{SEC}_{\mathrm{tot}}$, which joins annualized fixed capital, catalyst bed charge ($c_{\mathrm{cat}} = 40.0\ \mathrm{CU/kg}$), electricity ($p_{\mathrm{elec}} = 0.15\ \mathrm{CU/(kW\cdot h)}$), and unrecovered fresh solvent makeup ($c_{\mathrm{solv}} = 2.00\ \mathrm{CU/kg}$) into Levelized Production & Recovery Cost ($\mathrm{LPRC}$, Module 14):

$$
\mathrm{SEC}_{\mathrm{tot}} = \mathrm{SEC}_{\mathrm{rxn}} + \mathrm{SEC}_{\mathrm{sep}}, \qquad \mathrm{LPRC} = \frac{C_{\mathrm{fixed,yr}} + 40.0\,m_{\mathrm{cat}}}{M_{\mathrm{prod,yr}}} + 0.15\,\mathrm{SEC}_{\mathrm{tot}} + 2.00\,s_{\mathrm{ratio}}\left(1 - \frac{R_{\mathrm{solv}}}{100}\right).
$$

*Synthetic teaching screen 5 (`economics`):* $\mathrm{SEC}_{\mathrm{tot}} \le 2.00\ \mathrm{kW\cdot h/kg}$ **and** $\mathrm{LPRC} \le 4.50\ \mathrm{CU/kg}$.

## Fully worked example

Walk through rehearsal design **R_CAT_1** from `assignments/capstone-rehearsal.csv` ($R_p = 0.0020\ \mathrm{m}$, $k_v = 1.20\ \mathrm{s^{-1}}$, $D_e = 1.00 \times 10^{-6}\ \mathrm{m^2/s}$, $k_c = 0.025\ \mathrm{m/s}$, $k_d = 0.0020\ \mathrm{h^{-1}}$, $t_{\mathrm{run}} = 200\ \mathrm{h}$, $L_{\mathrm{bed}} = 2.00\ \mathrm{m}$, $u_s = 0.30\ \mathrm{m/s}$, $\varepsilon = 0.40$, $\mu = 2.50 \times 10^{-5}\ \mathrm{Pa\cdot s}$, $\rho_f = 1.20\ \mathrm{kg/m^3}$, $N_{\mathrm{TIS}} = 8.0$, $V_{\mathrm{bed}} = 0.40\ \mathrm{m^3}$, $C_{A0} = 5.0\ \mathrm{mol/m^3}$, $-\Delta H_{\mathrm{rxn}} = 45{,}000\ \mathrm{J/mol}$, $E_a = 80{,}000\ \mathrm{J/mol}$, $T_a = 480\ \mathrm{K}$, $UA = 9000\ \mathrm{W/K}$, $\rho_{\mathrm{ads}} = 500\ \mathrm{kg/m^3}$, $q_0 = 80\ \mathrm{mg/g}$, $L_{\mathrm{ads}} = 1.20\ \mathrm{m}$, $u_{\mathrm{ads}} = 8.0\ \mathrm{m/h}$, $C_{\mathrm{imp},0} = 80\ \mathrm{mg/L}$, $\mathrm{LUB} = 0.20\ \mathrm{m}$, $R_{\mathrm{solv}} = 95.0\%$, $\mathrm{SEC}_{\mathrm{rxn}} = 0.55$, $\mathrm{SEC}_{\mathrm{sep}} = 0.75\ \mathrm{kW\cdot h/kg}$, $C_{\mathrm{fixed,yr}} = 24{,}000\ \mathrm{CU/yr}$, $m_{\mathrm{cat}} = 100\ \mathrm{kg}$, $M_{\mathrm{prod,yr}} = 12{,}000\ \mathrm{kg/yr}$, $s_{\mathrm{ratio}} = 5.0$).

1. **Transport link:** $\phi = 0.0020\sqrt{1.20 / 10^{-6}} = 2.191$, exact $\eta = 0.7790$, $C_{\mathrm{WP}} = 3.739$, external $\mathrm{Da}_{\mathrm{ext}} = (0.7790 \times 1.20 \times 0.0020)/(3 \times 0.025) = 0.0249 \le 0.15$, yielding
   $$
   \eta_{\mathrm{ov}} = \frac{0.7790}{1 + 0.0249} = 0.7600 \ge 0.55 \quad (\textbf{PASS}).
   $$
2. **Reactor link:** $\bar{a}_{\mathrm{run}} = (1 - e^{-0.40})/0.40 = 0.8242$, $\tau_{\mathrm{bed}} = 2.00 / 0.30 = 6.667\ \mathrm{s}$, $\mathrm{Da}_{\mathrm{eff}} = 0.7600(0.8242)(1.20)(0.60)(6.667) = 3.007$:
   $$
   X_{\mathrm{rxn}} = 100\left[1 - \left(1 + \frac{3.007}{8.0}\right)^{-8}\right] = 92.21\% \ge 80.0\%, \qquad \Delta P_{\mathrm{bed}} = 1677.0\ \mathrm{Pa} \le 25{,}000\ \mathrm{Pa} \quad (\textbf{PASS}).
   $$
3. **Thermal link:** $\Delta T_{\mathrm{crit}} = 8.3145(480)^2 / 80{,}000 = 23.95\ \mathrm{K}$, $\dot{Q}_{\mathrm{rxn},0} = 0.40(0.60)(0.7600)(1.20)(5.0)(45{,}000) = 49{,}250\ \mathrm{W}$:
   $$
   \psi_{\mathrm{th}} = \frac{49{,}250}{9000 \times 23.946} = 0.2285 \le 0.300 \quad (\textbf{PASS}).
   $$
4. **Separation link:** $t_{\mathrm{st}} = (500 \times 80 \times 1.20)/(8.0 \times 80) = 75.00\ \mathrm{h}$, $t_b = 75.00(1 - 0.20/1.20) = 62.50\ \mathrm{h} \ge 48.0\ \mathrm{h}$, and $R_{\mathrm{solv}} = 95.0\% \ge 92.0\%$ (**PASS**).
5. **Economics link:** $\mathrm{SEC}_{\mathrm{tot}} = 0.55 + 0.75 = 1.300\ \mathrm{kW\cdot h/kg} \le 2.00$, and
   $$
   \mathrm{LPRC} = \frac{24{,}000 + 4000}{12{,}000} + 0.15(1.300) + 2.00(5.0)(0.050) = 2.333 + 0.195 + 0.500 = 3.028\ \mathrm{CU/kg} \le 4.50 \quad (\textbf{PASS}).
   $$

Contrast rehearsal candidate **R_CAT_2** (detailed in `assignments/capstone-worked-example.md`): oversized $5.0\ \mathrm{mm}$ pellets drop $\eta_{\mathrm{ov}}$ to $0.4109$ (`transport` fail), fast coking + dispersion crash conversion to $58.51\%$ (`reactor` fail), and high energy/fixed charges push $\mathrm{SEC}_{\mathrm{tot}} = 2.300$ and $\mathrm{LPRC} = 4.878\ \mathrm{CU/kg}$ (`economics` fail), even though `thermal` ($\psi_{\mathrm{th}} = 0.1236$) and `separation` ($t_b = 62.50\ \mathrm{h}$, $R_{\mathrm{solv}} = 93.0\%$) pass!

## Self-assessment milestones (Case Studio M1–M5)

- **M1 (Audit pipeline):** Implement all five coupled screening links with exact SI unit bookkeeping, verify $\eta(\phi)$, $\bar{a}_{\mathrm{run}}$, Ergun $\Delta P_{\mathrm{bed}}$, $\psi_{\mathrm{th}}$, $t_b$, and $\mathrm{LPRC}$, and document `synthetic-original` provenance.
- **M2 (Rehearsal verification):** Reproduce every metric for `R_CAT_1` and `R_CAT_2` against `assignments/capstone-worked-example.md` and explain `R_CAT_2`'s three-link failure pattern explicitly.
- **M3 (Evaluation candidates & uncertainty):** Screen `P_CAT_1` through `P_CAT_4`, confirm `P_CAT_2` as the unique all-pass design, propagate GUM uncertainties into $\phi$ and viscous Ergun $\Delta P$, and diagnose each failing candidate's physical bottleneck.
- **M4 (Coupled upset sensitivity & identifiability):** Perturb `R_CAT_1` under a $+25\ \mathrm{K}$ hot excursion ($k_v: 1.20 \to 2.40\ \mathrm{s^{-1}}$, $k_d: 0.0020 \to 0.0060\ \mathrm{h^{-1}}$) and a solvent-recovery drop ($R_{\mathrm{solv}}: 95\% \to 80\%$) to expose screen-flip cliffs, and prove why single-pellet-size kinetic readings leave intrinsic activity and pore diffusion structurally degenerate.
- **M5 (Non-operational safety & scope memo):** Document at least two physical idealizations in the five-link algebraic model (such as 1D isothermal Ergun without radial hot-spot Biot resistance or single-component constant-LUB adsorption without multicomponent roll-up), propose a non-operational bounding check for each, and explicitly disclaim hazardous chemical synthesis instructions, industrial plant or pressure-vessel ASME approval, relief-valve sizing, PE stamping, academic credit, and HR credentialing.
