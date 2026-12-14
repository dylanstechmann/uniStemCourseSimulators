# Case Analysis: Sensor Model Identifiability and Orthogonal Diagnostic Probes

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Non-Uniqueness and Degeneracy in Sensor-DAQ Models

Matching a single scalar measurement at one operating point rarely uniquely identifies the underlying physical or circuit defect. Across transducers, analog conditioning stages, and dynamic filters, distinct physical mechanisms produce identical DC or steady-state offsets until perturbed orthogonally:

1. **Bridge self-heating vs. mechanical strain offset:** In a resistive bridge, a static output voltage $\Delta V_{\text{out}}$ could reflect genuine mechanical strain $\varepsilon$ or unbalanced thermal drift induced by excitation self-heating. True strain output scales linearly with excitation voltage ($V_{\text{sig}} \propto V_{\text{ex}}$), whereas self-heating power $P \propto V_{\text{ex}}^2$ drives an apparent bridge thermal drift $\Delta V_{\text{sh}} \propto V_{\text{ex}} \cdot \Delta T_{\text{sh}} \propto V_{\text{ex}}^3$! Stepping or pulsing $V_{\text{ex}}$ cleanly separates true mechanical strain from self-heating artifacts.
2. **External lead-resistance imbalance vs. internal INA CMRR:** A single common-mode output voltage $V_{\text{cm,err}} = G_{\text{INA}} V_{\text{cm}} / \text{CMRR}_{\text{eff}}$ lumps the amplifier's internal CMRR together with external lead resistance mismatch $\Delta R_s / R_{\text{cm}}$. Shorting the differential inputs directly at the INA pins (forcing $\Delta R_s = 0$) or inserting a known series resistor $\Delta R_{\text{test}}$ isolates IC mismatch from cable imbalance.
3. **Mechanical transducer resonance vs. analog filter roll-off:** Observing a $3\text{ dB}$ amplitude drop at one test frequency cannot distinguish an overdamped 2nd-order mechanical sensor ($\zeta > 1$) from an underdamped sensor followed by an uncalibrated 1st-order electrical low-pass filter. Measuring phase lag across frequency or exciting an electrical step directly into the front-end filter breaks this dynamic degeneracy.
4. **Thermistor/RTD thermal contact resistance vs. probe heat capacity:** A slow step response $\tau = R_{\text{th}} C_{\text{th}}$ cannot distinguish poor surface contact ($h$ reduced) from high probe thermal mass ($\rho c_p V$ increased) at a single flow velocity; varying fluid flow rate perturbs $h$ while leaving $C_{\text{th}}$ invariant.

## 2. Diagnostic Signatures in Synthetic Lab Traces

When auditing multi-channel records (such as `labs/sensor-channel-traces.csv`), apply structured checks before tuning model parameters:
- **Quadrature noise discrepancy (`IS04`):** When recorded RMS noise exceeds the thermal-plus-amplifier ENBW prediction by $>2\times$, check for $1/f$ corner dominance, power-supply ripple, or ground-loop pickup rather than artificially inflating $R_s$.
- **Unrecorded blank channels (`IS05`):** Leave missing cells explicitly unrecorded rather than imputing zero noise or zero voltage.
- **Correlated sweeps (`IS01`–`IS03`):** Treat rows sharing fixed transducer parameters across a gain sweep as deterministic sensitivity tests, never independent statistical replicates.

## 3. Worked Example: Separating Self-Heating and CMRR Degeneracies

Suppose a synthetic bridge exhibits an unexplained $+4.00\text{ mV}$ zero-load output at $V_{\text{ex}} = 6.00\text{ V}$. If a designer halves excitation to $V_{\text{ex}} = 3.00\text{ V}$:
- A true static bridge resistor mismatch or zero-load mechanical preload scales linearly by $1/2$ to $+2.00\text{ mV}$.
- Pure excitation self-heating drift scales cubically by $(1/2)^3 = 1/8$ to $+0.50\text{ mV}$.

Similarly, suppose two INA front-end candidates both yield $V_{\text{cm,err}} = 2.00\text{ mV}$ at $G = 100$, $V_{\text{cm}} = 2.00\text{ V}$, and balanced leads ($\Delta R_s = 0$):
- **Model M1:** $\text{CMRR}_{\text{INA}} = 100\text{ dB}$ ($10^5$), $R_{\text{cm}} = 20.0\text{ M}\Omega$.
- **Model M2:** $\text{CMRR}_{\text{INA}} = 100\text{ dB}$ ($10^5$), $R_{\text{cm}} = 200\text{ M}\Omega$.
When balanced ($\Delta R_s = 0$), both produce $100 \times 2.00 / 10^5 = 2.00\text{ mV}$ identically! Injecting an orthogonal imbalance $\Delta R_s = 2.00\text{ k}\Omega$ increases M1's inverse CMRR by $2000 / 2.0\times 10^7 = 1.0 \times 10^{-4}$ (raising $V_{\text{cm,err}}$ to $22.0\text{ mV}$), whereas M2 shifts only to $4.00\text{ mV}$, cleanly separating their input impedances.

## 4. Scope Exclusions and Honest Limits

This case analysis evaluates mathematical identifiability and diagnostic perturbation design on idealized synthetic sensor models. It establishes no clinical diagnostic threshold, patient safety guarantee, FDA/EMA medical-device regulatory clearance, or commercial product specification.
