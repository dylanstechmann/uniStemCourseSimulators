# Virtual Lab: Synthetic DC Thevenin, RC Transient, and AC Phasor Power Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every Thévenin source, resistor, capacitor, inductor, time constant, phase angle, and AC real power entry in [circuits-lab-traces.csv](/api/v1/courses/circuits-1/resources/labs/circuits-lab-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents physical laboratory instrumentation measurements, UL/IEC hardware qualification, or mains safety certification.

## 1. Investigation Question and Learning Objectives

Multi-regime circuit characterization combines DC Thévenin load tests ($V_L$), first-order $RC$ step time constants ($\tau_{RC}$), and sinusoidal AC steady-state impedance and real power ($\theta, P$). When synthetic records `CK01` through `CK06` are generated across two correlated parameter sweeps (`r-sweep` and `c-sweep`), how do we reconcile first-principles models against recorded channels while preserving unrecorded blank entries and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute DC Thévenin loaded terminal voltages $V_L = V_{\text{th}} R_L / (R_{\text{th}} + R_L)$ across synthetic bench traces.
2. Verify consistency between nominal $RC$ time constants $\tau_{\text{pred}} = R_s C$ and recorded time constants, isolating anomalous dynamic mismatch records.
3. Reconcile AC phase angles $\theta$ and real power $P = V_{\text{rms}}^2 R_s / |Z|^2$ while preserving blank unrecorded channels and non-independent correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [circuits-lab-traces.csv](/api/v1/courses/circuits-1/resources/labs/circuits-lab-traces.csv) and work on a preserved copy. Confirm **6** rows (`CK01` through `CK06`) and **17** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_network` | string | Synthetic trace and network identifiers (`Synthetic-Net-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `r-sweep` (`CK01..CK03`) and `c-sweep` (`CK04..CK06`) are correlated sweeps, not independent replicates |
| `v_oc_v`, `r_th_ohm`, `r_load_ohm` | V, $\Omega$, $\Omega$ | Open-circuit Thévenin voltage $V_{\text{th}}$, resistance $R_{\text{th}}$, and DC load $R_L$ |
| `measured_v_load_v` | V | Recorded DC loaded terminal voltage $V_L$ |
| `c_uf`, `l_mh`, `r_series_ohm` | $\\mu$F, mH, $\Omega$ | Capacitance $C$, inductance $L$, and series damping resistance $R_s$ |
| `measured_rc_tau_ms` | ms | Recorded $RC$ time constant; `CK04` exhibits a deliberate mismatch relative to $R_s C$ |
| `omega_rad_s`, `v_rms_v`, `pf_angle_rad` | rad/s, V, rad | Angular drive frequency $\omega$, RMS AC terminal voltage $V_{\text{rms}}$, and impedance phase $\theta$ |
| `measured_real_power_w` | W | Average AC power $P$; blank in `CK05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `rc-tau-mismatch`, or `power-channel-unrecorded` |

## 3. Governing Equations

1. **DC loaded terminal voltage:**
   $$V_{L,\text{pred}} = V_{\text{th}}\,\frac{R_L}{R_{\text{th}} + R_L} \quad [\text{V}].$$
2. **First-order $RC$ time constant (with $R_s$ in $\Omega$, $C$ in $\\mu\text{F}$):**
   $$\tau_{\text{pred}} = R_s\,(C \times 10^{-6}) \times 10^3 = R_s\,C_{\\mu\text{F}} \times 10^{-3} \quad [\text{ms}].$$
3. **Series $RLC$ AC impedance, phase angle, and real power (with $L$ in mH, $C$ in $\\mu\text{F}$):**
   $$X = \omega (L_{\text{mH}} \times 10^{-3}) - \frac{1}{\omega (C_{\\mu\text{F}} \times 10^{-6})}, \qquad \theta = \arctan\!\left(\frac{X}{R_s}\right), \qquad P_{\text{pred}} = \frac{V_{\text{rms}}^2\,R_s}{R_s^2 + X^2} \quad [\text{W}].$$

## 4. Worked Reconciliation of Record `CK01`

For `CK01` (`Synthetic-Net-A1`, part of `r-sweep`):
- **DC Thévenin load:** $V_{L,\text{pred}} = 12.0\,\frac{80.0}{40.0 + 80.0} = 8.000\text{ V}$, matching `measured_v_load_v = 8.000`.
- **$RC$ time constant:** $\tau_{\text{pred}} = 40.0 \times 25.0 \times 10^{-3} = 1.000\text{ ms}$, matching `measured_rc_tau_ms = 1.000`.
- **AC steady state:** At $\omega = 1000\text{ rad/s}$, $\omega L = 70.0\ \Omega$ and $1/(\omega C) = 40.0\ \Omega$, so $X = +30.0\ \Omega$. Thus $|Z| = \sqrt{40.0^2 + 30.0^2} = 50.0\ \Omega$, $\theta = \arctan(30.0 / 40.0) = 0.64350\text{ rad}$, and
  $$P_{\text{pred}} = \frac{10.0^2 \times 40.0}{40.0^2 + 30.0^2} = \frac{4000}{2500} = 1.600\text{ W}.$$

## 5. Analysis Sequence and Self-Check

1. Recompute $V_{L,\text{pred}}$, $\tau_{\text{pred}}$, $\theta_{\text{pred}}$, and $P_{\text{pred}}$ for all six records (`CK01`–`CK06`). Explain why `CK04` fails transient consistency: its DC voltage ($10.00\text{ V}$) and AC power ($3.541\text{ W}$) match nominal parameters, yet `measured_rc_tau_ms = 0.620 ms` is $2.58\times$ slower than $\tau_{\text{pred}} = 0.240\text{ ms}$ (e.g., an unmodeled stray capacitance or elevated series path resistance during the DC step).
2. Recompute $P_{\text{pred}}$ where recorded (`CK01`–`CK04`, `CK06`), and leave `CK05` explicitly flagged as unrecorded rather than substituting $0\text{ W}$ (which would falsely imply zero dissipation or an open circuit!).
3. Note that `CK01`–`CK03` (`r-sweep`) hold $(V_{\text{th}}, R_{\text{th}}, C, L, \omega, V_{\text{rms}})$ constant while varying resistors, so they are correlated sweep points rather than independent statistical trials.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic DC Thevenin, RC transient, and AC phasor power`).

## 6. Limits and Provenance

All records are synthetic mathematical outputs without oscilloscope quantization noise, contact resistance, or thermal drift. This virtual lab provides no hardware test procedure or safety certification. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
