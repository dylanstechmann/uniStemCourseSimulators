# Capstone Project Guide: Synthetic Modular Lab Cleanroom Envelope, Airflow, Filtration & Energy Integration Audit

## Project purpose and scope boundaries

This optional, ungraded capstone project integrates every core building-physics and cleanroom engineering discipline in the course—composite thermal envelopes with linear thermal bridges, well-mixed HEPA particle mass balance and ACH recovery dynamics, positive differential pressure cascades across door cracks, enthalpy heat recovery for outdoor make-up air, fan electrical power intensity, quadrature uncertainty budgets, and model identifiability—into one quantitative screening audit. You will evaluate a suite of synthetic modular research cleanroom candidates (`150 m³` room volume, `50 m²` floor area, `160 m²` exterior envelope area) operating under a standardized peak climate design load. All candidate rows, material properties, airflow rates, and pass/fail screening benchmarks are strictly **synthetic-original** educational constructs. Passing these algebraic teaching screens NEVER establishes Professional Engineer (PE) mechanical design authorization, ISO 14644 cleanroom certification, ASHRAE/energy-code compliance, GMP aseptic qualification, or Biosafety Level (BSL) commissioning approval.

## Synthetic datasets and column definitions

Two synthetic-original CSV tables in `assignments/` support the audit:

- `assignments/capstone-rehearsal.csv` contains two rehearsal candidates (`R_LAB_1` and `R_LAB_2`) paired with the step-by-step calculations in `assignments/capstone-worked-example.md` so you can verify your script or spreadsheet before auditing new candidates.
- `assignments/capstone-candidates.csv` contains four evaluation candidates (`P_LAB_1` through `P_LAB_4`) engineered to trigger distinct single- and multi-link physical failure modes, with exactly one candidate passing all five screens.

Both CSVs share identical columns: `candidate_id`, `data_status` (always `synthetic-original`), `u_wall_W_m2K`, `psi_bridge_W_mK`, `bridge_length_m`, `envelope_area_m2`, `delta_T_design_K`, `room_volume_m3`, `floor_area_m2`, `ach_1_h`, `hepa_efficiency`, `bypass_fraction`, `particle_gen_s`, `offset_flow_m3_s`, `crack_area_m2`, `oa_flow_m3_s`, `erv_enthalpy_eff`, `delta_h_oa_kJ_kg`, `system_dp_Pa`, `fan_total_eff`, and `notes`. Across all candidates, use reference standard air density $\rho = 1.20\ \mathrm{kg/m^3}$ and sharp-edged crack discharge coefficient $C_d = 0.61$.

## Derivation: the five coupled screening equations and dimensionless linkages

Each candidate must be evaluated independently across five physical links derived directly from Modules 1 through 14—never collapse distinct thermal, filtration, pressure, and energy failures into a single opaque weighted score!

### 1. Thermal envelope transmittance and transmission heat loss

Adding linear thermal bridge conductance $\Psi L_{\mathrm{bridge}}$ to clear-field opaque wall conductance $U_{\mathrm{wall}} A_{\mathrm{env}}$ defines the effective envelope U-value and design transmission heat-loss rate:

$$
U_{\mathrm{eff}} = U_{\mathrm{wall}} + \frac{\Psi\,L_{\mathrm{bridge}}}{A_{\mathrm{env}}}, \qquad \dot{Q}_{\mathrm{env}} = U_{\mathrm{eff}}\,A_{\mathrm{env}}\,\Delta T_{\mathrm{design}}.
$$

*Synthetic teaching screen:* $U_{\mathrm{eff}} \le 0.35\ \mathrm{W/(m^2\cdot K)}$ **and** $\dot{Q}_{\mathrm{env}} \le 2500\ \mathrm{W}$.

### 2. Cleanroom HEPA bypass efficiency, steady-state particle count, and recovery half-time

Converting air-change rate $\mathrm{ACH}$ ($\mathrm{h^{-1}}$) and room volume $V$ ($\mathrm{m^3}$) to SI volumetric supply flow $Q_{\mathrm{sup}} = \mathrm{ACH}\cdot V / 3600$ ($\mathrm{m^3/s}$), and combining intact HEPA media efficiency $\eta_{\mathrm{HEPA}}$ with parallel gasket bypass fraction $f_{\mathrm{bypass}}$, yields effective filtration efficiency:

$$
\eta_{\mathrm{eff}} = 1 - \left[(1 - f_{\mathrm{bypass}})(1 - \eta_{\mathrm{HEPA}}) + f_{\mathrm{bypass}}\right] = (1 - f_{\mathrm{bypass}})\,\eta_{\mathrm{HEPA}}.
$$

Notice how clean that algebra is: expanding $1 - [(1 - f_{\mathrm{bypass}}) - (1 - f_{\mathrm{bypass}})\eta_{\mathrm{HEPA}} + f_{\mathrm{bypass}}] = (1 - f_{\mathrm{bypass}})\eta_{\mathrm{HEPA}}$! Substituting $Q_{\mathrm{sup}}$ and $\eta_{\mathrm{eff}}$ into the well-mixed particle balance (Module 9, negligible deposition) gives steady-state airborne concentration $C_{\mathrm{ss}}$ ($\mathrm{particles/m^3}$) and recovery half-time $t_{1/2}$ (in minutes):

$$
C_{\mathrm{ss}} = \frac{G}{Q_{\mathrm{sup}}\,\eta_{\mathrm{eff}}}, \qquad t_{1/2} = \frac{60\,\ln 2}{\mathrm{ACH}\,\eta_{\mathrm{eff}}}.
$$

*Synthetic teaching screen:* $C_{\mathrm{ss}} \le 3520\ \mathrm{particles/m^3}$ **and** $t_{1/2} \le 2.50\ \mathrm{min}$.

### 3. Positive differential pressure cascade stability

Balancing the net supply-minus-exhaust airflow offset $\Delta Q_{\mathrm{offset}}$ ($\mathrm{m^3/s}$) across closed door-undercut and perimeter crack area $A_{\mathrm{crack}}$ ($\mathrm{m^2}$) via the orifice equation (Module 10) gives steady room gauge pressure relative to the adjacent corridor:

$$
\Delta P_{\mathrm{room}} = \frac{1}{2}\rho\left(\frac{\Delta Q_{\mathrm{offset}}}{C_d\,A_{\mathrm{crack}}}\right)^2.
$$

*Synthetic teaching screen:* $12.0\ \mathrm{Pa} \le \Delta P_{\mathrm{room}} \le 30.0\ \mathrm{Pa}$. Report explicitly whether a failure is **under-pressurized** ($< 12.0\ \mathrm{Pa}$, infiltration contamination risk) or **over-pressurized** ($> 30.0\ \mathrm{Pa}$, excessive door-opening force and wasted make-up air).

### 4. Make-up air enthalpy conditioning power with ERV heat recovery

Passing outdoor make-up airflow $Q_{\mathrm{OA}}$ ($\mathrm{m^3/s}$) across an energy recovery ventilator of total enthalpy effectiveness $\varepsilon_h$ under design outdoor-to-room enthalpy difference $\Delta h_{\mathrm{OA}}$ ($\mathrm{kJ/kg}$) leaves residual coil conditioning power (in $\mathrm{kW}$):

$$
\dot{Q}_{\mathrm{MUA}} = \rho\,Q_{\mathrm{OA}}\,(1 - \varepsilon_h)\,\Delta h_{\mathrm{OA}}.
$$

*Synthetic teaching screen:* $\dot{Q}_{\mathrm{MUA}} \le 8.00\ \mathrm{kW}$.

### 5. Fan electrical power intensity (FPI)

Pushing total cleanroom supply flow $Q_{\mathrm{sup}}$ against full system static pressure drop $\Delta P_{\mathrm{sys}}$ ($\mathrm{Pa}$) at wire-to-air fan total efficiency $\eta_{\mathrm{fan}}$ consumes electrical power $P_{\mathrm{fan}}$, normalized by cleanroom floor area $A_{\mathrm{floor}}$ ($\mathrm{m^2}$):

$$
P_{\mathrm{fan}} = \frac{Q_{\mathrm{sup}}\,\Delta P_{\mathrm{sys}}}{\eta_{\mathrm{fan}}}, \qquad \mathrm{FPI} = \frac{P_{\mathrm{fan}}}{A_{\mathrm{floor}}}.
$$

*Synthetic teaching screen:* $\mathrm{FPI} \le 35.0\ \mathrm{W/m^2}$.

## Fully worked example

Walk through rehearsal candidate **R_LAB_1** from `assignments/capstone-rehearsal.csv` ($U_{\mathrm{wall}} = 0.22\ \mathrm{W/(m^2\cdot K)}$, $\Psi = 0.08\ \mathrm{W/(m\cdot K)}$, $L_{\mathrm{bridge}} = 40.0\ \mathrm{m}$, $A_{\mathrm{env}} = 160.0\ \mathrm{m^2}$, $\Delta T = 25.0\ \mathrm{K}$, $V = 150.0\ \mathrm{m^3}$, $A_{\mathrm{floor}} = 50.0\ \mathrm{m^2}$, $\mathrm{ACH} = 24.0\ \mathrm{h^{-1}}$, $\eta_{\mathrm{HEPA}} = 0.99995$, $f_{\mathrm{bypass}} = 0.0002$, $G = 2000\ \mathrm{s^{-1}}$, $\Delta Q_{\mathrm{offset}} = 0.080\ \mathrm{m^3/s}$, $A_{\mathrm{crack}} = 0.025\ \mathrm{m^2}$, $Q_{\mathrm{OA}} = 0.25\ \mathrm{m^3/s}$, $\varepsilon_h = 0.70$, $\Delta h_{\mathrm{OA}} = 45.0\ \mathrm{kJ/kg}$, $\Delta P_{\mathrm{sys}} = 750.0\ \mathrm{Pa}$, $\eta_{\mathrm{fan}} = 0.60$).

1. **Envelope link:** $U_{\mathrm{eff}} = 0.22 + 0.08(40.0)/160.0 = 0.22 + 0.02 = 0.2400\ \mathrm{W/(m^2\cdot K)} \le 0.35$ and $\dot{Q}_{\mathrm{env}} = 0.2400 \times 160.0 \times 25.0 = 960.0\ \mathrm{W} \le 2500\ \mathrm{W}$ (**PASS**).
2. **Cleanliness link:** $Q_{\mathrm{sup}} = 24.0 \times 150.0 / 3600 = 1.0000\ \mathrm{m^3/s}$, $\eta_{\mathrm{eff}} = (1 - 0.0002)(0.99995) = 0.999750$. Therefore
   $$
   C_{\mathrm{ss}} = \frac{2000}{1.0000 \times 0.999750} = 2000.5\ \mathrm{particles/m^3} \le 3520, \qquad t_{1/2} = \frac{60\,\ln 2}{24.0 \times 0.999750} = 1.733\ \mathrm{min} \le 2.50
   $$
   (**PASS**).
3. **Pressure cascade link:**
   $$
   \Delta P_{\mathrm{room}} = 0.5(1.20)\left(\frac{0.080}{0.61 \times 0.025}\right)^2 = 0.60 \times (5.2459)^2 = 16.51\ \mathrm{Pa} \in [12.0,\,30.0]
   $$
   (**PASS**).
4. **Make-up air link:** $\dot{Q}_{\mathrm{MUA}} = 1.20 \times 0.25 \times (1 - 0.70) \times 45.0 = 4.050\ \mathrm{kW} \le 8.00\ \mathrm{kW}$ (**PASS**).
5. **Fan power intensity link:** $P_{\mathrm{fan}} = 1.0000 \times 750.0 / 0.60 = 1250.0\ \mathrm{W}$, giving $\mathrm{FPI} = 1250.0 / 50.0 = 25.00\ \mathrm{W/m^2} \le 35.0\ \mathrm{W/m^2}$ (**PASS**).

Contrast **R_LAB_2** (detailed in `assignments/capstone-worked-example.md`): it passes envelope ($U_{\mathrm{eff}} = 0.2750$, $\dot{Q}_{\mathrm{env}} = 1100\ \mathrm{W}$) and pressure ($\Delta P = 18.64\ \mathrm{Pa}$), yet fails cleanliness ($C_{\mathrm{ss}} = 4504.8$, $t_{1/2} = 2.788\ \mathrm{min}$), make-up air ($\dot{Q}_{\mathrm{MUA}} = 18.900\ \mathrm{kW}$ with zero ERV!), and fan power intensity ($\mathrm{FPI} = 37.50\ \mathrm{W/m^2}$ due to $1500\ \mathrm{Pa}$ duct/filter static pressure at $\eta_{\mathrm{fan}} = 0.50$).

## Self-assessment milestones (Case Studio M1–M5)

- **M1 (Audit pipeline):** Implement all five equations with exact SI bookkeeping, verify $\eta_{\mathrm{eff}} = (1 - f_{\mathrm{bypass}})\eta_{\mathrm{HEPA}}$, and document all idealizing assumptions and `synthetic-original` provenance.
- **M2 (Rehearsal verification):** Reproduce `R_LAB_1` and `R_LAB_2` against `assignments/capstone-worked-example.md` and articulate per-link pass/fail causes cleanly.
- **M3 (Candidate evaluation & uncertainty):** Screen `P_LAB_1` through `P_LAB_4`, identify `P_LAB_2` as the unique all-pass candidate, propagate realistic measurement uncertainties ($u_r(Q_{\mathrm{sup}}) = 4\%$, $u_r(\Delta Q) = 5\%$, $u_r(A_{\mathrm{crack}}) = 8\%$) into $\mathrm{FPI}$ and $\Delta P_{\mathrm{room}}$, and diagnose each failing candidate's bottleneck.
- **M4 (Coupled sensitivity & identifiability):** Perturb $\mathrm{ACH}$ ($\pm 20\%$), HEPA filter loading $\Delta P_{\mathrm{sys}}$ ($+30\%$), and crack area $A_{\mathrm{crack}}$ ($+25\%$) to identify screen-flip thresholds, and explain why a single steady $C_{\mathrm{ss}}$ or single $50\ \mathrm{Pa}$ blower-door measurement leaves underlying parameters non-identifiable.
- **M5 (Scope & professional boundary memo):** State at least two model idealizations (such as uniform well-mixed airflow $K_{\mathrm{mix}} = 1$, steady constant $\Delta T$, zero ERV core fan penalty, or zero cross-contamination checks for hazardous exhausts), propose an analytical check for each, and explicitly disclaim PE mechanical stamping, ISO 14644 cleanroom certification, and BSL commissioning authority.
