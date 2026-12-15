# Bioinstrumentation Isolation Barriers, Leakage Budgets, and Common-Mode Rejection

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Mains-Frequency Capacitive Isolation Leakage Budgets

Biopotential amplifiers and sensor front-ends connected to mains-powered data acquisition systems require galvanic isolation barriers (capacitive, inductive, or optical) between earth-referenced circuitry and the floating measurement side. Even with near-infinite DC resistance, parasitic stray capacitance $C_{\text{iso}}$ across transformers, optocouplers, and PCB planes passes AC leakage current when subjected to mains voltage $V_{\text{mains}}$ at frequency $f_{\text{mains}}$:

$$I_{\text{leak}} = 2\pi\,f_{\text{mains}}\,V_{\text{mains}}\,C_{\text{iso}}.$$

Because $I_{\text{leak}}$ grows linearly with $C_{\text{iso}}$, strict single-fault leakage budgets (typically $\le 10\ \mu\text{A}$ for floating instrumentation models) tightly cap allowable barrier capacitance below roughly $100\text{ pF}$ at $240\text{ V}/60\text{ Hz}$.

## 2. Bridge-Imbalance Degradation of Common-Mode Rejection

In differential biopotential sensing, large mains-frequency common-mode interference $V_{\text{cm}}$ appears equally on both electrodes relative to reference. An ideal instrumentation amplifier with intrinsic common-mode rejection ratio $\text{CMRR}_{\text{amp}} = 10^{\text{CMRR}_{\text{amp,dB}}/20}$ suppresses $V_{\text{cm}}$, yet unequal electrode-skin/electrolyte contact impedances ($Z_{e1} \neq Z_{e2}$, mismatch $\Delta Z_e = |Z_{e1} - Z_{e2}|$) form a potential divider with the amplifier's finite common-mode input impedance $Z_{\text{in,cm}}$. That divider converts common-mode voltage directly into a spurious differential error $v_{\text{diff,err}} \approx V_{\text{cm}} \frac{\Delta Z_e}{Z_{\text{in,cm}}}$. Combining both error terms in worst-case phase gives effective system CMRR:

$$\frac{1}{\text{CMRR}_{\text{eff}}} = \frac{1}{\text{CMRR}_{\text{amp}}} + \frac{\Delta Z_e}{Z_{\text{in,cm}}}, \qquad \text{CMRR}_{\text{eff,dB}} = -20\log_{10}\left(\frac{1}{\text{CMRR}_{\text{eff}}}\right).$$

Consequently, buying a $120\text{ dB}$ op-amp produces no improvement if $\Delta Z_e = 10\text{ k}\Omega$ and $Z_{\text{in,cm}} = 10\text{ M}\Omega$, because the input bridge alone caps $\text{CMRR}_{\text{eff}}$ at $20\log_{10}(10^7 / 10^4) = 60.0\text{ dB}$!

## 3. Driven-Right-Leg (DRL) Common-Mode Suppression

Active driven-right-leg (DRL) feedback senses the average common-mode electrode voltage and drives an inverted, current-limited feedback signal back into the reference node with loop gain $G_{\text{DRL}}$ at mains frequency, reducing common-mode voltage by:

$$V_{\text{cm,DRL}} = \frac{V_{\text{cm,open}}}{1 + G_{\text{DRL}}}.$$

## 4. Worked Example: Leakage Current and Effective CMRR Audit

Evaluate a synthetic isolated analog front-end with $C_{\text{iso}} = 85.0\text{ pF}$ ($V_{\text{mains}} = 240\text{ V}$, $f_{\text{mains}} = 60.0\text{ Hz}$), $\text{CMRR}_{\text{amp}} = 100\text{ dB}$ ($10^{-5}$), electrode mismatch $\Delta Z_e = 5.0\text{ k}\Omega$, and $Z_{\text{in,cm}} = 20.0\text{ M}\Omega$:

1. **Isolation leakage current:**
   $$I_{\text{leak}} = 2\pi(60.0)(240.0)(85.0 \times 10^{-12}) = 7.691 \times 10^{-6}\text{ A} = 7.691\ \mu\text{A}.$$
2. **Effective CMRR:**
   $$\frac{1}{\text{CMRR}_{\text{eff}}} = 10^{-5} + \frac{5.0 \times 10^3}{20.0 \times 10^6} = 1.0 \times 10^{-5} + 2.5 \times 10^{-4} = 2.60 \times 10^{-4},$$
   $$\text{CMRR}_{\text{eff,dB}} = -20\log_{10}(2.60 \times 10^{-4}) = 71.70\text{ dB}.$$
   Notice the input-impedance divider degrades rejection by $28.3\text{ dB}$ below the amplifier datasheet rating.

## 5. Model Assumptions and Scope Boundaries

The bridge divider formula assumes $Z_{\text{in,cm}} \gg \Delta Z_e$ and worst-case in-phase addition of op-amp and divider errors; phase shifts from stray cable capacitance further degrade $\text{CMRR}_{\text{eff}}$ at higher frequencies. These circuit calculations are strictly instructional benchtop models and do not constitute IEC 60601 electrical safety certification or clinical device approval.
