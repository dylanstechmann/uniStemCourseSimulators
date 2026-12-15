# Virtual Lab: Synthetic Timing Closure, Metastability, and CDC Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every timing delay, skew value, hold slack, and MTBF record in [digital-timing-cdc-traces.csv](/api/v1/courses/digital-electronics/resources/labs/digital-timing-cdc-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents measured silicon characterization, vendor FPGA timing sign-off, or safety certification.

## 1. Investigation Question and Learning Objectives

Digital hardware verification combines synchronous setup slack ($\Delta t_{su}$), hold slack ($\Delta t_h$), and asynchronous clock-domain crossing (CDC) two-flop synchronizer mean time between failures ($\text{MTBF}$). When synthetic traces `DE01` through `DE06` are logged across two correlated parameter sweeps (`setup-sweep` and `cdc-sweep`), how do we reconcile predicted timing and metastability equations against recorded telemetry while preserving unrecorded channels and correlated sweep structure?

By completing this virtual lab, you will:
1. Recompute synchronous setup and hold slacks across launch-to-capture clock skew from flip-flop and combinational delays.
2. Audit consistency between predicted hold slack and recorded trace values, identifying fast-path hold anomalies (`DE04`).
3. Recompute two-flop CDC synchronizer MTBF in years while preserving blank unrecorded telemetry (`DE05`) and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [digital-timing-cdc-traces.csv](/api/v1/courses/digital-electronics/resources/labs/digital-timing-cdc-traces.csv) and inspect its **6** rows (`DE01` through `DE06`) and **21** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_node` | string | Synthetic trace and interface identifiers (`SynthNode-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `setup-sweep` (`DE01..DE03`) and `cdc-sweep` (`DE04..DE06`) are correlated parameter sweeps, not independent samples |
| `t_pcq_ns`, `t_ccq_ns` | $\text{ns}$ | Flip-flop propagation and contamination clock-to-Q delays |
| `t_pd_logic_ns`, `t_cd_logic_ns` | $\text{ns}$ | Combinational critical-path and minimum contamination delays |
| `t_su_ns`, `t_h_ns`, `t_skew_ns`, `t_clk_ns` | $\text{ns}$ | Destination setup time, hold time, signed positive skew (capture minus launch clock arrival), and clock period |
| `measured_setup_slack_ns`, `measured_hold_slack_ns` | $\text{ns}$ | Recorded setup slack and hold slack; `DE04` flags an anomalous hold mismatch |
| `cdc_f_clk_mhz`, `cdc_f_data_mhz` | $\text{MHz}$ | Synchronizer destination clock rate $f_c$ and asynchronous data transition rate $f_d$ |
| `cdc_tau_ns`, `cdc_t_res_ns`, `cdc_t0_ns` | $\text{ns}$ | Metastability resolution time constant $\tau$, available resolution interval $t_r$, and aperture constant $T_0$ |
| `measured_mtbf_yr` | $\text{yr}$ | Recorded two-flop MTBF in years; blank in `DE05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `hold-slack-mismatch`, or `cdc-mtbf-unrecorded` |

## 3. Governing Equations

With positive clock skew $t_{\text{skew}} = t_{\text{capture}} - t_{\text{launch}} > 0$ (capture clock arrives later than launch clock):

1. **Setup slack:**
   $$\Delta t_{su,\text{pred}} = T_{\text{clk}} + t_{\text{skew}} - \left(t_{pcq} + t_{pd,\text{logic}} + t_{su}\right) \quad [\text{ns}].$$
2. **Hold slack:**
   $$\Delta t_{h,\text{pred}} = t_{ccq} + t_{cd,\text{logic}} - \left(t_h + t_{\text{skew}}\right) \quad [\text{ns}].$$
3. **Two-flop CDC synchronizer MTBF (with $1\text{ yr} = 3.1536 \times 10^7\text{ s}$):**
   $$\text{MTBF}_{\text{pred}} = \frac{\exp(t_r / \tau)}{T_0\,f_c\,f_d\,(3.1536 \times 10^7)} \quad [\text{yr}],$$
   where $T_0$ is converted to seconds ($10^{-9}\text{ s/ns}$) and $f_c, f_d$ to $\text{Hz}$ ($10^6\text{ Hz/MHz}$).

## 4. Worked Reconciliation of Record `DE01`

For `DE01` (`SynthNode-A1`, part of `setup-sweep`):
- **Setup slack:** $\Delta t_{su,\text{pred}} = 8.00 + 0.10 - (0.40 + 6.20 + 0.30) = 8.10 - 6.90 = 1.200\text{ ns}$, matching `measured_setup_slack_ns = 1.2000`.
- **Hold slack:** $\Delta t_{h,\text{pred}} = 0.25 + 0.60 - (0.25 + 0.10) = 0.85 - 0.35 = 0.500\text{ ns}$, matching `measured_hold_slack_ns = 0.5000`.
- **Two-flop CDC MTBF:** With $t_r / \tau = 7.80 / 0.20 = 39.0$, $\exp(39.0) = 8.6593 \times 10^{16}$, and denominator $(0.10 \times 10^{-9})(125 \times 10^6)(10.0 \times 10^6)(3.1536 \times 10^7) = 3.9420 \times 10^{12}$, we obtain $\text{MTBF}_{\text{pred}} = 2.1967 \times 10^4\text{ yr}$, matching `measured_mtbf_yr = 2.1967e4`.

## 5. Analysis Sequence and Self-Check

1. Recompute $\Delta t_{su,\text{pred}}$ and $\Delta t_{h,\text{pred}}$ for all six traces (`DE01`–`DE06`). Note that `DE03` exhibits a genuine setup violation ($\Delta t_{su} = -0.600\text{ ns} < 0$) that matches its recorded telemetry, whereas `DE04` predicts $\Delta t_{h,\text{pred}} = +0.320\text{ ns}$ yet records $-0.350\text{ ns}$ (`hold-slack-mismatch`), indicating an unmodeled fast-path clock buffer race or local capture-clock delay.
2. Recompute $\text{MTBF}_{\text{pred}}$ across `DE01`–`DE06`, confirming the catastrophic drop to $5.895\text{ yr}$ at `DE06` ($t_r = 6.20\text{ ns}$), and keep `DE05` flagged as unrecorded rather than substituting $0\text{ yr}$.
3. Note that `DE01`–`DE03` (`setup-sweep`) share identical flop delays and CDC parameters, so they cannot be treated as independent observations of metastability constants.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic timing closure, metastability, and CDC reconciliation`).

## 6. Limits and Provenance

All timing and CDC parameters are invented synthetic outputs without silicon process variation, crosstalk noise, or operational sign-off claims. This lab provides no hardware certification, clinical monitoring qualification, or vendor synthesis recipe. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
