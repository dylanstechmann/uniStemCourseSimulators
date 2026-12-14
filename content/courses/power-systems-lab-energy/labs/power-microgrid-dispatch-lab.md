# Virtual Lab: Three-Phase Feeder, Inverter Efficiency, and Outage-Reserve Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every site, feeder impedance, inverter input/output power, battery bank rating, and critical load in [microgrid-dispatch-traces.csv](/api/v1/courses/power-systems-lab-energy/resources/labs/microgrid-dispatch-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is a field meter log, utility interconnection study, or energized commissioning procedure.

## 1. Experimental Question and Learning Objectives

Facility microgrid telemetry combines AC feeder power/voltage measurements, DC-to-AC power-conversion logs, and battery outage-reserve accounting. Across six synthetic facility records (`MG01` through `MG06`), how do we audit feeder voltage drop and ohmic loss, detect inverter or feeder efficiency mismatches, preserve unrecorded reactive telemetry without imputing zero, and reconcile $N-1$ islanded critical-load autonomy?

By completing this virtual lab, you will:
1. Compute linearized three-phase percent feeder voltage drop $\Delta V_{\text{pct}}$ and ohmic loss $P_{\text{loss}}$ across low- and medium-voltage synthetic sites.
2. Calculate inverter conversion efficiency $\eta_{\text{inv}}$ from DC-bus input power and AC output power, flagging loss/drop mismatches (`MG04`).
3. Preserve missing reactive telemetry (`MG05`) as explicitly unrecorded rather than substituting zero, and reconcile usable storage autonomy hours $t_{\text{aut}}$.

## 2. Dataset and Data Dictionary

Download [microgrid-dispatch-traces.csv](/api/v1/courses/power-systems-lab-energy/resources/labs/microgrid-dispatch-traces.csv) and work on a preserved copy. Confirm there are **6** unique rows (`MG01` through `MG06`) and **15** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_site` | string | Synthetic record and facility IDs (`SynthSite-A1..F6`) |
| `data_status` | string | Must remain `synthetic-original` |
| `v_ll_kv` | $\text{kV}$ | Nominal three-phase line-to-line RMS voltage $V_{\text{LL}}$ |
| `p_load_kw`, `q_load_kvar` | $\text{kW}$, $\text{kvar}$ | Active and reactive feeder load; blank `q_load_kvar` in `MG05` means unrecorded |
| `r_feeder_ohm`, `x_feeder_ohm` | $\Omega$ | Per-phase series feeder resistance $R$ and reactance $X$ |
| `p_dc_kw`, `p_ac_inv_kw` | $\text{kW}$ | Inverter DC input power and AC output power |
| `batt_nom_kwh`, `dod_max`, `eta_dis` | $\text{kWh}$, ratio, ratio | Nameplate storage energy, maximum DoD fraction, and discharge efficiency |
| `p_crit_kw` | $\text{kW}$ | Tier-1 critical islanded load during outage |
| `evidence_status` | string | `complete`, `feeder-loss-mismatch`, or `reactive-channel-unrecorded` |

## 3. Governing Equations and Unit Conversions

1. **Linearized three-phase feeder voltage drop:** Convert $\text{kW}$ to $\text{MW}$ and $\text{kvar}$ to $\text{Mvar}$ by dividing by $1000$ so $\text{MW}\cdot\Omega / \text{kV}^2$ is dimensionless:
   $$\Delta V_{\text{pct}} = \frac{(P_{\text{load}}/1000)\,R + (Q_{\text{load}}/1000)\,X}{V_{\text{LL}}^2} \times 100\%.$$
2. **Three-phase feeder ohmic loss (kW):**
   $$P_{\text{loss}} = \frac{(P_{\text{load}}/1000)^2 + (Q_{\text{load}}/1000)^2}{V_{\text{LL}}^2} R \times 1000 \quad [\text{kW}].$$
3. **Inverter conversion efficiency:**
   $$\eta_{\text{inv}} = \frac{P_{\text{ac,inv}}}{P_{\text{dc}}} \times 100\%.$$
4. **Islanded critical-load outage autonomy:**
   $$E_{\text{usable}} = E_{\text{nom}} \cdot \text{DoD}_{\max} \cdot \eta_{\text{dis}} \cdot \left(\frac{\eta_{\text{inv}}}{100}\right) \quad [\text{kWh}], \qquad t_{\text{aut}} = \frac{E_{\text{usable}}}{P_{\text{crit}}} \quad [\text{h}].$$

## 4. Worked Reconciliation of Record `MG01`

For `MG01` (`SynthSite-A1`, $V_{\text{LL}} = 0.480\text{ kV}$, $P = 120.0\text{ kW}$, $Q = 60.0\text{ kvar}$, $R = 0.040\ \Omega$, $X = 0.060\ \Omega$):
- **Voltage drop:** $\Delta V_{\text{pct}} = \frac{0.120(0.040) + 0.060(0.060)}{0.480^2} \times 100\% = \frac{0.00840}{0.2304} \times 100\% = 3.646\%$.
- **Feeder ohmic loss:** $P_{\text{loss}} = \frac{0.120^2 + 0.060^2}{0.2304} \times 0.040 \times 1000 = 3.125\text{ kW}$.
- **Inverter efficiency:** $\eta_{\text{inv}} = (120.0 / 125.0) \times 100\% = 96.00\%$.
- **Outage autonomy:** $E_{\text{usable}} = 800.0 \times 0.80 \times 0.95 \times 0.96 = 583.68\text{ kWh}$, giving $t_{\text{aut}} = 583.68 / 25.0 = 23.35\text{ h}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $\Delta V_{\text{pct}}$ and $P_{\text{loss}}$ for every complete record (`MG01`–`MG04`, `MG06`). Leave `MG05` voltage drop and loss explicitly uncomputed because `q_load_kvar` is blank (`reactive-channel-unrecorded`); substituting $Q = 0$ biases $\Delta V_{\text{pct}}$ low!
2. Compute $\eta_{\text{inv}}$ and $t_{\text{aut}}$ across all six rows. Identify why `MG04` is flagged (`feeder-loss-mismatch`: $\eta_{\text{inv}} = 170/200 = 85.00\%$ and $\Delta V_{\text{pct}} = 8.073\%$, signaling excessive conversion loss and feeder sag).
3. Complete the public formative checks in **Practice gradebook** (`Virtual lab: three-phase feeder, inverter efficiency, and outage-reserve reconciliation`).

## 6. Limits and Provenance

All traces are deterministic synthetic models with zero harmonic distortion, constant efficiency multipliers, and independent scenario rows (correlated rows across sites are not statistical replicates). This lab provides no electrical licensing qualification, utility interconnection filing, or live metering instruction. Original text and dataset: CC BY 4.0, AI-assisted synthetic authoring.
