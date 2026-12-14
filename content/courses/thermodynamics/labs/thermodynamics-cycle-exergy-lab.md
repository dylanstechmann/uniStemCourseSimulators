# Virtual Lab: Multi-Device First-Law, Second-Law, and Exergy Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every stream enthalpy, entropy, heat rate, and shaft work value in [cycle-exergy-traces.csv](/api/v1/courses/thermodynamics/resources/labs/cycle-exergy-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`) arranged as correlated scenario rows (`record_relation = correlated-within-scenario-not-independent-replicate`). Nothing here is an experimental measurement, plant test log, or turbine acceptance test.

## 1. Investigation Question and Learning Objectives

Steady-flow thermal systems couple turbines, compressors, heat exchangers, and throttling devices. When component measurements are logged in a synthetic flowsheet table `TC01` through `TC06`, how do we verify First-Law energy closure, test Second-Law admissibility ($\dot{S}_{\text{gen}} \ge 0$), compute Gouy–Stodola exergy destruction and Second-Law efficiency, and handle unrecorded outlet states without fabricating missing numbers?

By completing this virtual lab, you will:
1. Verify steady-flow First-Law energy balance closure and compute isentropic efficiencies ($\eta_T, \eta_C$) across complete device traces.
2. Calculate entropy generation rate ($\dot{S}_{\text{gen}}$), Gouy–Stodola exergy destruction ($\dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}}$), and Second-Law efficiency ($\eta_{II}$), flagging Second-Law violations.
3. Preserve unrecorded outlet fields as missing unknowns rather than substituting zero when reconciling multi-device tables.

## 2. Dataset and Data Dictionary

Download [cycle-exergy-traces.csv](/api/v1/courses/thermodynamics/resources/labs/cycle-exergy-traces.csv) and work on a preserved copy. Confirm there are **6** unique rows (`TC01` through `TC06`) and **15** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `device_type` | string | Synthetic record ID and component class (`adiabatic-turbine`, `adiabatic-compressor`, `non-adiabatic-turbine`, `throttling-valve`) |
| `data_status`, `record_relation` | string | Must remain `synthetic-original` and `correlated-within-scenario-not-independent-replicate` |
| `t0_k` | $\text{K}$ | Stipulated dead-state environment temperature ($298.0\text{ K}$) |
| `m_dot_kg_s` | $\text{kg/s}$ | Steady stream mass flow rate $\dot{m}$ |
| `h_in_kj_kg`, `h_out_kj_kg`, `h_out_is_kj_kg` | $\text{kJ/kg}$ | Inlet, actual outlet, and isentropic outlet specific enthalpies; blank in `TC05` means unrecorded |
| `s_in_kj_kg_k`, `s_out_kj_kg_k` | $\text{kJ/(kg}\cdot\text{K)}$ | Inlet and actual outlet specific entropies; blank in `TC05` means unrecorded |
| `q_in_kw`, `t_bound_k` | $\text{kW}$, $\text{K}$ | Net heat rate into control volume ($\dot{Q}_{\text{CV}} < 0$ for casing loss) and boundary temperature $T_b$ |
| `w_shaft_kw` | $\text{kW}$ | Shaft power delivered by CV ($> 0$ for turbine output, $< 0$ for compressor input) |
| `evidence_status` | string | `complete`, `entropy-balance-mismatch`, or `outlet-state-unrecorded` |

## 3. Governing Equations

Neglecting kinetic and potential energy changes across each single-stream steady-flow control volume:

1. **First-Law energy balance:**
   $$\dot{W}_{\text{CV}} = \dot{m}(h_{\text{in}} - h_{\text{out}}) + \dot{Q}_{\text{CV}} \quad [\text{kW}].$$
2. **Isentropic efficiency (for adiabatic turbines and compressors):**
   $$\eta_T = \frac{h_{\text{in}} - h_{\text{out}}}{h_{\text{in}} - h_{\text{out},s}}, \qquad \eta_C = \frac{h_{\text{out},s} - h_{\text{in}}}{h_{\text{out}} - h_{\text{in}}}.$$
3. **Entropy generation rate and Gouy–Stodola exergy destruction:**
   $$\dot{S}_{\text{gen}} = \dot{m}(s_{\text{out}} - s_{\text{in}}) - \frac{\dot{Q}_{\text{CV}}}{T_b} \quad [\text{kW/K}], \qquad \dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}} \quad [\text{kW}].$$
4. **Stream exergy change and Second-Law efficiency:**
   $$\Delta \dot{\Psi}_{\text{drop}} = \dot{m}\left[(h_{\text{in}} - h_{\text{out}}) - T_0(s_{\text{in}} - s_{\text{out}})\right],$$
   so for work-producing turbines $\eta_{II,T} = \dot{W}_{\text{shaft}} / \Delta \dot{\Psi}_{\text{drop}}$, and for compressors $\eta_{II,C} = (-\Delta \dot{\Psi}_{\text{drop}}) / (-\dot{W}_{\text{shaft}})$.

## 4. Worked Reconciliation of Record `TC01`

For `TC01` (`adiabatic-turbine`, $\dot{m} = 2.50\text{ kg/s}$, $T_0 = 298.0\text{ K}$, $\dot{Q}_{\text{CV}} = 0$):
- **First Law:** $\dot{m}(h_{\text{in}} - h_{\text{out}}) = 2.50(3250.0 - 2770.0) = 1200.0\text{ kW} = \dot{W}_{\text{shaft}}$ (exact closure).
- **Isentropic efficiency:** $\eta_T = \frac{3250.0 - 2770.0}{3250.0 - 2650.0} = \frac{480.0}{600.0} = 0.8000$.
- **Entropy generation and exergy destruction:** $\dot{S}_{\text{gen}} = 2.50(7.040 - 6.800) = 0.6000\text{ kW/K} > 0$, giving $\dot{X}_{\text{dest}} = 298.0 \times 0.6000 = 178.80\text{ kW}$.
- **Second-Law efficiency:** $\Delta \dot{\Psi}_{\text{drop}} = 2.50[(3250.0 - 2770.0) - 298.0(6.800 - 7.040)] = 2.50(480.0 + 71.52) = 1378.80\text{ kW}$, so $\eta_{II,T} = 1200.0 / 1378.80 = 0.8703$.

## 5. Analysis Sequence and Self-Check

1. Reconcile `TC01`, `TC02`, `TC03`, and `TC06` completely for $\dot{S}_{\text{gen}}$, $\dot{X}_{\text{dest}}$, and $\eta_{II}$. Notice that `TC06` (`throttling-valve`) has $\dot{W}_{\text{shaft}} = 0$ and $\dot{Q}_{\text{CV}} = 0$ (100% energy conservation), yet destroys $107.28\text{ kW}$ of exergy ($\eta_{II} = 0$).
2. Inspect `TC04`: although First-Law energy closes ($2.00(3050 - 2600) = 900.0\text{ kW}$), $s_{\text{out}} = 6.640 < s_{\text{in}} = 6.720$ with $\dot{Q}_{\text{CV}} = 0$ yields $\dot{S}_{\text{gen}} = -0.160\text{ kW/K} < 0$. Flag this record as physically inadmissible (`entropy-balance-mismatch`), indicating unrecorded cooling or sensor error.
3. Inspect `TC05`: because `h_out_kj_kg` and `s_out_kj_kg_k` are blank, leave outlet entropy generation and exergy destruction explicitly uncomputed (`outlet-state-unrecorded`)—never treat blank CSV cells as zero! (Note that the First Law alone constrains implied $h_{\text{out}} = 2820.0\text{ kJ/kg}$, yet $s_{\text{out}}$ remains unidentifiable without a second independent property.)
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: multi-device First-Law, Second-Law, and exergy reconciliation`).

## 6. Limits and Provenance

All rows are synthetic mathematical exercises with zero measurement noise or transient storage, correlated across scenarios rather than representing independent statistical replicates. This lab supplies no plant instrumentation procedure, ASME test code, or equipment diagnostic workflow. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
