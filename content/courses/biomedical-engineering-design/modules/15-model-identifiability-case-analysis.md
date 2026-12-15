# Case Analysis: Model Discrimination and Parameter Identifiability in Biomedical Design Models

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Non-Uniqueness and Degeneracy in Lumped Design Models

Matching a single benchtop measurement rarely identifies internal subsystem parameters uniquely. Across bioinstrumentation, metrology, and biotransport, distinct parameter pairs produce identical scalar outputs at one operating point:

1. **Amplifier $\text{CMRR}_{\text{amp}}$ vs. Common-Mode Input Impedance $Z_{\text{in,cm}}$:** At one fixed electrode mismatch $\Delta Z_e$, a high-$\text{CMRR}_{\text{amp}}$ amplifier with modest $Z_{\text{in,cm}}$ can yield the exact same $\text{CMRR}_{\text{eff}}$ as a lower-$\text{CMRR}_{\text{amp}}$ amplifier with higher $Z_{\text{in,cm}}$. Shorting the inputs ($\Delta Z_e = 0$) isolates $\text{CMRR}_{\text{amp}}$, whereas sweeping known external series resistors $\Delta Z_e$ extracts slope $1/Z_{\text{in,cm}}$.
2. **Capacitive Leakage $C_{\text{iso}}$ vs. Resistive Leakage $R_{\text{iso}}$:** A single RMS leakage current measurement at $60\text{ Hz}$ cannot separate capacitive displacement current $2\pi f V C_{\text{iso}}$ from Ohmic leakage $V / R_{\text{iso}}$. Varying test frequency $f$ (or applying a DC hi-pot check vs. AC frequency sweep) separates frequency-proportional $C_{\text{iso}}$ from frequency-independent $R_{\text{iso}}$.
3. **Repeatability $\sigma_{\text{repeat}}$ vs. Reproducibility $\sigma_{\text{reprod}}$:** Observing total $\%GRR = 14\%$ from pooled variance alone leaves unclear whether the gage hardware is noisy or operators use inconsistent fixturing. Crossed multi-operator ANOVA separates within-operator $\sigma_{\text{repeat}}$ from between-operator $\sigma_{\text{reprod}}$.
4. **Krogh Oxygen Uptake $Q_0$ vs. Diffusivity $D$:** Measuring a single concentration drop $\Delta C_{\text{drop}}$ constrains only the ratio $Q_0 / D$. Perturbing tissue annulus radius $R_t$ or measuring wall flux $J(R_c)$ (which depends on $Q_0$ alone, independent of $D$) breaks the degeneracy.

## 2. Worked Example: Breaking Bioinstrumentation CMRR Degeneracy

Consider two candidate front-end models evaluated at $\Delta Z_e = 2.0\text{ k}\Omega$:
- **Model M1:** $\text{CMRR}_{\text{amp}} = 95.0\text{ dB}$ ($1/\text{CMRR}_{\text{amp}} = 1.778 \times 10^{-5}$), $Z_{\text{in,cm}} = 21.69\text{ M}\Omega$.
- **Model M2:** $\text{CMRR}_{\text{amp}} = 110.0\text{ dB}$ ($1/\text{CMRR}_{\text{amp}} = 3.162 \times 10^{-6}$), $Z_{\text{in,cm}} = 18.72\text{ M}\Omega$.

1. **Degenerate baseline ($\Delta Z_e = 2.0\text{ k}\Omega$):**
   - Model M1: $1/\text{CMRR}_{\text{eff}} = 1.778 \times 10^{-5} + 9.222 \times 10^{-5} = 1.100 \times 10^{-4} \implies \text{CMRR}_{\text{eff}} = 79.17\text{ dB}$.
   - Model M2: $1/\text{CMRR}_{\text{eff}} = 3.162 \times 10^{-6} + 1.068 \times 10^{-4} = 1.100 \times 10^{-4} \implies \text{CMRR}_{\text{eff}} = 79.17\text{ dB}$.
   At $\Delta Z_e = 2.0\text{ k}\Omega$, M1 and M2 are indistinguishable!
2. **Orthogonal perturbation ($\Delta Z_e = 10.0\text{ k}\Omega$):**
   - Model M1: $1/\text{CMRR}_{\text{eff}} = 1.778 \times 10^{-5} + 4.611 \times 10^{-4} = 4.789 \times 10^{-4} \implies 66.40\text{ dB}$.
   - Model M2: $1/\text{CMRR}_{\text{eff}} = 3.162 \times 10^{-6} + 5.342 \times 10^{-4} = 5.374 \times 10^{-4} \implies 65.39\text{ dB}$.
   The $1.00\text{ dB}$ separation (or $15\text{ dB}$ separation at $\Delta Z_e = 0$) cleanly discriminates M1 from M2.

## 3. Scope Exclusions and Honest Limits

This case analysis addresses mathematical identifiability and experimental design perturbations across idealized synthetic engineering equations. It excludes clinical trial validation, regulatory approval pathways (FDA 510(k)/PMA or EMA), commercial device release, and human patient dosing.
