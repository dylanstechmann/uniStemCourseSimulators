# Coupled Multi-Subsystem Biomedical Instrument Design Trade-Offs

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Multi-Domain Coupling in Biomedical Instruments

Real biomedical instruments rarely fail along a single isolated physics channel; instead, improving one subsystem metric frequently tightens constraints elsewhere. Consider a synthetic portable wireless biopotential and dielectric-telemetry instrument governed simultaneously by five algebraic design equations:

1. **Isolation leakage current ($V_{\text{mains}} = 240\text{ V}$, $f_{\text{mains}} = 60.0\text{ Hz}$):**
   $$I_{\text{leak}} = 2\pi\,f_{\text{mains}}\,V_{\text{mains}}\,C_{\text{iso}} \quad [\mu\text{A}].$$
2. **Input-referred AFE RMS noise ($T = 300\text{ K}$):**
   $$v_{n,\text{rms}} = \sqrt{\left(e_n^2 + 4\,k_B\,T\,R_s\right)\left(\frac{\pi}{2}f_{-3\text{dB}}\right)} \quad [\mu\text{V}_{\text{rms}}].$$
3. **Conceptual steady-state bioheat temperature rise ($\rho = 1050\text{ kg/m}^3$, $W_b = 3600\text{ W}/(\text{m}^3\cdot\text{K})$):**
   $$\Delta T_{\text{ss}} = \frac{\rho\,\text{SAR}}{W_b} \quad [\text{K}].$$
4. **Goodman cyclic housing/flexure fatigue safety factor ($\sigma_u = 600\text{ MPa}$):**
   $$n_f = \left(\frac{K_f\,\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_u}\right)^{-1}.$$
5. **Metrology Gage R&R capability:**
   $$\%GRR = 100 \cdot \frac{\sigma_{\text{GRR}}}{\sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}}.$$

## 2. Identifying Decoupled vs. Coupled Sensitivity Levers

Evaluating multi-constraint trade-offs requires separating **decoupled levers** from **coupled trade-offs**:
- Increasing $f_{-3\text{dB}}$ to capture faster signal transients directly increases $v_{n,\text{rms}}$ as $\sqrt{f_{-3\text{dB}}}$ while leaving $I_{\text{leak}}$, $\Delta T_{\text{ss}}$, $n_f$, and $\%GRR$ unchanged.
- Reducing $C_{\text{iso}}$ across the galvanic isolation barrier cuts $I_{\text{leak}}$ linearly without altering thermal SAR or mechanical fatigue, though overly thin transformer spacing can trade isolation capacitance against inductive coupling efficiency.
- Raising RF telemetry transmit duty cycle to push higher data rates elevates $\text{SAR}$ and $\Delta T_{\text{ss}}$ proportionally.

## 3. Worked Example: Five-Channel Portable Telemetry Concept Audit

Evaluate a synthetic concept with $C_{\text{iso}} = 72.0\text{ pF}$, $e_n = 12.0\text{ nV}/\sqrt{\text{Hz}}$, $R_s = 18.0\text{ k}\Omega$, $f_{-3\text{dB}} = 260\text{ Hz}$, $\text{SAR} = 3.20\text{ W/kg}$, $K_f = 1.35$, $\sigma_a = 68.0\text{ MPa}$, $\sigma_e = 220\text{ MPa}$, $\sigma_m = 85.0\text{ MPa}$, $\sigma_{\text{part}} = 1.35$, and $\sigma_{\text{GRR}} = 0.085$:

1. **Leakage and AFE noise:** $I_{\text{leak}} = 2\pi(60)(240)(72\times 10^{-12}) = 6.514\ \mu\text{A}$; with $4 k_B T R_s = 2.982 \times 10^{-16}\text{ V}^2/\text{Hz}$ and $B_n = 408.4\text{ Hz}$, $v_{n,\text{rms}} = 0.4251\ \mu\text{V}_{\text{rms}}$.
2. **Thermal, fatigue, and metrology:** $\Delta T_{\text{ss}} = 1050(3.20)/3600 = 0.9333\text{ K}$, $n_f = (1.35\times 68/220 + 85/600)^{-1} = 1.789$, and $\%GRR = 100(0.085)/\sqrt{1.35^2 + 0.085^2} = 6.284\%$.

## 4. Model Assumptions and Scope Boundaries

This coupled screening system uses steady-state, lumped, first-order linearizations and omits transient startup surges, $1/f$ noise corners, and corrosive fatigue effects. Passing algebraic screening bounds is a conceptual engineering gate only and never substitutes for regulatory compliance, clinical testing, or patient safety qualification.
