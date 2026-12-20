# Bioinstrumentation Isolation Barriers, Leakage Budgets, and Common-Mode Rejection

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Galvanic Isolation Barriers and Bioelectric Signal Challenges

Biopotential and electrochemical front-ends measure microvolt-to-millivolt physiological or bench-phantom potentials ($10\ \mu\text{V}\text{–}5\text{ mV}$) in the presence of mains-frequency ($50/60\text{ Hz}$) electric and magnetic fields that induce hundreds of millivolts to volts of **common-mode voltage** $V_{\text{cm}}$ relative to earth ground. Simultaneously, connecting any mains-powered acquisition instrument to a floating sensor interface requires a **galvanic isolation barrier** (inductive transformer, digital capacitive isolator, or optocoupler) separating the earth-referenced chassis from the floating analog front-end (AFE) to restrict AC leakage current under normal and single-fault voltage conditions.

Designing a robust floating front-end therefore couples three circuit physics budgets simultaneously: (1) keeping barrier parasitic capacitance $C_{\text{iso}}$ tiny enough to meet microampere AC leakage bounds, (2) preventing finite electrode-impedance mismatch $\Delta Z_e$ from destroying differential common-mode rejection through the potential-divider effect, and (3) applying active **driven-right-leg (DRL)** feedback to suppress $V_{\text{cm}}$ directly at the source without losing loop stability.

## 2. First-Principles Derivation: Capacitive Leakage, Potential-Divider CMRR, and DRL Loop Attenuation

### 2.1 AC Isolation Barrier Displacement-Current Path

Model the electrical isolation barrier between mains-referenced primary circuitry and the floating secondary front-end as a parallel combination of bulk DC insulation resistance $R_{\text{iso}}$ ($\sim 10^{10}\text{–}10^{12}\ \Omega$) and lumped parasitic stray capacitance $C_{\text{iso}}$ (comprising transformer inter-winding capacitance, isolator chip die capacitance, and PCB plane overlap capacitance $C = \varepsilon_0 \varepsilon_r A_{\text{ov}} / d$). Under a sinusoidal mains excitation phasor $\tilde{V}_{\text{mains}}$ at angular frequency $\omega = 2\pi f_{\text{mains}}$, barrier admittance is $Y_{\text{iso}} = R_{\text{iso}}^{-1} + j\omega C_{\text{iso}}$, yielding RMS leakage current magnitude:

$$I_{\text{leak}} = V_{\text{mains}}\sqrt{\left(\frac{1}{R_{\text{iso}}}\right)^2 + \left(\omega C_{\text{iso}}\right)^2}.$$

At $f_{\text{mains}} = 60\text{ Hz}$ ($\omega = 377.0\text{ rad/s}$) with typical $C_{\text{iso}} = 80\text{ pF}$, capacitive susceptance is $\omega C_{\text{iso}} = 3.02 \times 10^{-8}\text{ S}$ ($|X_C| = 33.2\text{ M}\Omega$), which is $300\text{–}30000\times$ larger than dry insulation conductance $1/R_{\text{iso}} \le 10^{-10}\text{ S}$. Neglecting the negligible Ohmic term gives the governing capacitive AC leakage relation:

$$I_{\text{leak}} = \omega\,C_{\text{iso}}\,V_{\text{mains}} = 2\pi\,f_{\text{mains}}\,C_{\text{iso}}\,V_{\text{mains}}.$$

Notice how severely this constrains hardware layout: to hold $I_{\text{leak}} \le 10.0\ \mu\text{A}$ under a synthetic $240\text{ V}_{\text{rms}}$, $60\text{ Hz}$ fault excitation, total barrier capacitance across power DC-DC converters, data isolators, and PCB keep-out planes must satisfy $C_{\text{iso}} \le \frac{10.0 \times 10^{-6}}{2\pi(60)(240)} = 110.5\text{ pF}$. Adding a large copper shield plane bridging primary and secondary grounds immediately violates the budget.

### 2.2 Potential-Divider Common-Mode-to-Differential Conversion ($\text{CMRR}_{\text{eff}}$)

Consider two differential sensing electrodes connected to the non-inverting ($+$) and inverting ($-$) inputs of an instrumentation amplifier through unequal electrode-electrolyte contact impedances $Z_{e1}$ and $Z_{e2}$ (with impedance mismatch $\Delta Z_e = |Z_{e1} - Z_{e2}|$). Let each input pin present a finite common-mode input impedance $Z_{\text{in,cm}}$ to the floating amplifier reference (typically $10\text{ M}\Omega\text{–}1\text{ G}\Omega$ in parallel with $5\text{–}20\text{ pF}$ of input/cable capacitance), while differential input impedance $Z_{\text{in,diff}} \gg Z_{\text{in,cm}}$ or symmetrically loads both inputs.

When a pure common-mode interference voltage $V_{\text{cm}}$ appears at both electrodes with zero true biological signal ($V_{s1} = V_{s2} = 0$), exact voltage division at each input terminal gives:

$$V_+ = V_{\text{cm}}\,\frac{Z_{\text{in,cm}}}{Z_{\text{in,cm}} + Z_{e1}}, \qquad V_- = V_{\text{cm}}\,\frac{Z_{\text{in,cm}}}{Z_{\text{in,cm}} + Z_{e2}}.$$

Subtracting the two nodal voltages reveals the spurious differential input voltage $v_{\text{diff,div}} = V_+ - V_-$ created purely by impedance imbalance:

$$v_{\text{diff,div}} = V_{\text{cm}}\,Z_{\text{in,cm}}\left(\frac{1}{Z_{\text{in,cm}} + Z_{e1}} - \frac{1}{Z_{\text{in,cm}} + Z_{e2}}\right) = V_{\text{cm}}\,\frac{Z_{\text{in,cm}}\,(Z_{e2} - Z_{e1})}{(Z_{\text{in,cm}} + Z_{e1})(Z_{\text{in,cm}} + Z_{e2})}.$$

In the practical instrumentation regime $Z_{\text{in,cm}} \gg Z_{e1}, Z_{e2}$, expanding $(1 + Z_{ek}/Z_{\text{in,cm}})^{-1} = 1 - Z_{ek}/Z_{\text{in,cm}} + \mathcal{O}((Z_{ek}/Z_{\text{in,cm}})^2)$ yields the celebrated **potential-divider conversion error**:

$$\left|v_{\text{diff,div}}\right| \approx V_{\text{cm}}\,\frac{\Delta Z_e}{Z_{\text{in,cm}}}, \qquad \text{CMRR}_{\text{div}} = \frac{Z_{\text{in,cm}}}{\Delta Z_e}.$$

Simultaneously, the instrumentation amplifier itself passes a residual internal common-mode error $v_{\text{diff,amp}} = V_{\text{cm}} / \text{CMRR}_{\text{amp}}$, where $\text{CMRR}_{\text{amp}} = 10^{\text{CMRR}_{\text{amp,dB}}/20}$. Because the relative phase between the external divider mismatch and the internal amplifier resistor-bridge mismatch is unknown and varies across units, conservative worst-case design adds both error fractions in phase to obtain the **effective system CMRR**:

$$\frac{1}{\text{CMRR}_{\text{eff}}} = \frac{1}{\text{CMRR}_{\text{amp}}} + \frac{\Delta Z_e}{Z_{\text{in,cm}}}, \qquad \text{CMRR}_{\text{eff,dB}} = -20\log_{10}\!\left(\frac{1}{\text{CMRR}_{\text{eff}}}\right).$$

Equivalently, total input-referred differential interference is $v_{\text{diff,err}} = V_{\text{cm}} / \text{CMRR}_{\text{eff}}$. This derivation exposes a classic instrumentation trap: once $\Delta Z_e / Z_{\text{in,cm}} \gg 1/\text{CMRR}_{\text{amp}}$, upgrading from a $100\text{ dB}$ to a $130\text{ dB}$ instrumentation amplifier yields virtually zero improvement—the system is *divider-limited*, solvable only by raising $Z_{\text{in,cm}}$ (via bootstrapped active cable shields or JFET-input stages), lowering $\Delta Z_e$, or shrinking $V_{\text{cm}}$ upstream.

### 2.3 Driven-Right-Leg (DRL) Active Common-Mode Feedback Derivation

In a three-electrode front-end, stray capacitive coupling $C_{\text{mains}}$ from overhead power lines injects a displacement current $i_d \approx j\omega C_{\text{mains}} V_{\text{mains}}$ into the sensed body/phantom node. Without active feedback, $i_d$ returns to the floating reference through the third reference electrode impedance $Z_{\text{RL}}$, raising open-loop common-mode voltage to $V_{\text{cm,open}} = i_d Z_{\text{RL}}$ (often $0.5\text{–}2.0\text{ V}_{\text{rms}}$).

A **driven-right-leg (DRL) circuit** taps the average common-mode potential $V_{\text{cm}} = \frac{1}{2}(V_+ + V_-)$ from the instrumentation amplifier's gain-network midpoint and drives an inverting operational amplifier (feedback impedance $R_f$, input sum resistors $R_a$ each, yielding inverting gain $-G_{\text{DRL}} = -2 R_f / R_a$) connected through a current-limiting protection resistor $R_o$ to the reference electrode $Z_{\text{RL}}$. Writing Kirchhoff's current law at the sensed body node with auxiliary output $V_{\text{out,DRL}} = -G_{\text{DRL}} V_{\text{cm}}$:

$$i_d = \frac{V_{\text{cm}} - V_{\text{out,DRL}}}{Z_{\text{RL}} + R_o} = \frac{V_{\text{cm}}(1 + G_{\text{DRL}})}{Z_{\text{RL}} + R_o} \implies V_{\text{cm,DRL}} = \frac{i_d\,(Z_{\text{RL}} + R_o)}{1 + G_{\text{DRL}}}.$$

When $R_o$ is absorbed into the effective open-loop return impedance ($V_{\text{cm,open}} = i_d Z_{\text{RL,tot}}$), closed-loop common-mode voltage shrinks by the loop return-difference factor:

$$V_{\text{cm,DRL}} = \frac{V_{\text{cm,open}}}{1 + G_{\text{DRL}}}, \qquad Z_{\text{RL,eff}} = \frac{Z_{\text{RL,tot}}}{1 + G_{\text{DRL}}}.$$

Thus a loop gain $G_{\text{DRL}} = 99$ cuts $V_{\text{cm}}$ by $100\times$ ($40\text{ dB}$), lowering residual differential interference $v_{\text{diff,err}} = V_{\text{cm,DRL}} / \text{CMRR}_{\text{eff}}$ by two orders of magnitude *even when* $\Delta Z_e / Z_{\text{in,cm}}$ caps $\text{CMRR}_{\text{eff}}$ at $70\text{ dB}$. To prevent high-frequency oscillation caused by the pole formed by $R_o + Z_{\text{RL}}$ and body-to-ground stray capacitance $C_b$, a compensating capacitor $C_f$ is placed across $R_f$ so the DRL integrator rolls off before phase margin erodes.

## 3. Quantitative Scaling & Regime Comparison Table

| Circuit Coupling Regime | Governing Ratio / Group | Scaling Law | Validity Criterion | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| Capacitive barrier leakage | $\omega C_{\text{iso}} R_{\text{iso}} \gg 1$ | $I_{\text{leak}} = 2\pi f_{\text{mains}} V_{\text{mains}} C_{\text{iso}}$ | Purely capacitive linear barrier | Parasitic PCB plane overlap or transformer coupling exceeds leakage ceiling |
| Amplifier-limited CMRR | $\frac{\Delta Z_e}{Z_{\text{in,cm}}} \ll \text{CMRR}_{\text{amp}}^{-1}$ | $\text{CMRR}_{\text{eff}} \approx \text{CMRR}_{\text{amp}}$ | Matched low-impedance electrodes; $Z_{\text{in,cm}} \to \infty$ | Internal gain-resistor mismatch or high-frequency roll-off limits rejection |
| Bridge-divider-limited CMRR | $\frac{\Delta Z_e}{Z_{\text{in,cm}}} \gg \text{CMRR}_{\text{amp}}^{-1}$ | $\text{CMRR}_{\text{eff}} \approx \frac{Z_{\text{in,cm}}}{\Delta Z_e}$ | $Z_{\text{in,cm}} \gg Z_{e1}, Z_{e2}$ | Upgrading op-amp CMRR gives zero benefit while $\Delta Z_e$ dominates |
| Active DRL suppression | Loop gain $G_{\text{DRL}} = 2 R_f / R_a$ | $V_{\text{cm,DRL}} = \frac{V_{\text{cm,open}}}{1 + G_{\text{DRL}}}$ | Phase margin $> 45^\circ$; unsaturated op-amp | Excess gain without $C_f$ compensation causes rail-to-rail oscillation |
| High-frequency cable shunting | Cable capacitance $C_{\text{cab}}$ | $Z_{\text{in,cm}}(f) = \left(R_{\text{in}}^{-1} + j 2\pi f C_{\text{cab}}\right)^{-1}$ | Unshielded or un-bootstrapped lead wires | $100\text{ pF}$ cable lowers $|Z_{\text{in,cm}}|$ to $26.5\text{ M}\Omega$ at $60\text{ Hz}$ |

## 4. Worked Example: Isolation Leakage, Bridge-Degraded CMRR, and DRL Attenuation Audit

Evaluate a synthetic isolated bioinstrumentation front-end with $C_{\text{iso}} = 85.0\text{ pF}$ facing $V_{\text{mains}} = 240\text{ V}_{\text{rms}}$ at $f_{\text{mains}} = 60.0\text{ Hz}$, intrinsic amplifier $\text{CMRR}_{\text{amp}} = 100\text{ dB}$ ($1/\text{CMRR}_{\text{amp}} = 1.00 \times 10^{-5}$), electrode mismatch $\Delta Z_e = 5.0\text{ k}\Omega$, and common-mode input impedance $Z_{\text{in,cm}} = 20.0\text{ M}\Omega$:

1. **Mains capacitive leakage current:**
   $$I_{\text{leak}} = 2\pi(60.0)(240.0)(85.0 \times 10^{-12}) = 7.691 \times 10^{-6}\text{ A} = 7.691\ \mu\text{A},$$
   clearing a synthetic $10.0\ \mu\text{A}$ benchtop barrier ceiling with $23.1\%$ capacitance margin.
2. **Effective CMRR with electrode mismatch:**
   $$\frac{1}{\text{CMRR}_{\text{eff}}} = 1.00 \times 10^{-5} + \frac{5.0 \times 10^3}{20.0 \times 10^6} = 1.00 \times 10^{-5} + 2.50 \times 10^{-4} = 2.60 \times 10^{-4},$$
   $$\text{CMRR}_{\text{eff,dB}} = -20\log_{10}(2.60 \times 10^{-4}) = 71.70\text{ dB}.$$
   The input divider contributes $96.2\%$ of total error and degrades rejection by $28.30\text{ dB}$ below the amplifier datasheet rating.
3. **DRL suppression of residual differential interference:** Against open-loop interference $V_{\text{cm,open}} = 1.00\text{ V}_{\text{rms}}$, an unassisted front-end suffers $v_{\text{diff,err}} = 1.00 \times 2.60 \times 10^{-4} = 260\ \mu\text{V}_{\text{rms}}$—swamping a $100\ \mu\text{V}$ micro-signal! Adding a DRL loop with $G_{\text{DRL}} = 99$ reduces $V_{\text{cm,DRL}} = 1.00 / 100 = 10.0\text{ mV}_{\text{rms}}$ and cuts residual interference to $v_{\text{diff,err}} = 10.0\text{ mV} \times 2.60 \times 10^{-4} = 2.60\ \mu\text{V}_{\text{rms}}$.

## 5. Model Breakdown & Engineering Confounders

1. **Cable shield capacitance asymmetry:** Unbootstrapped coax cables add $50\text{–}150\text{ pF/m}$ directly in parallel with $Z_{\text{in,cm}}$; unequal cable lengths or flexing create reactive mismatch $\Delta C_{\text{cab}}$ that degrades $\text{CMRR}_{\text{eff}}$ at $-20\text{ dB/decade}$ with frequency even when DC electrode resistances are identical.
2. **Magnetic-field loop pickup (Faraday induction):** Neither infinite $\text{CMRR}_{\text{eff}}$ nor ideal DRL eliminates normal-mode interference induced directly across the loop area $A_{\text{loop}}$ between electrode leads ($v_{\text{ind}} = \omega B A_{\text{loop}}$); only twisted-pair routing shrinks $A_{\text{loop}}$.
3. **DRL saturation under electrode dry-out or lead-off:** If the reference electrode detaches ($Z_{\text{RL}} \to \infty$), the DRL op-amp rails immediately and injects DC offset or clips common-mode suppression across all channels.
4. **High-voltage dielectric breakdown and humidity creepage:** Surface condensation across PCB isolation slots creates a conductive resistive path $R_{\text{surf}}$ parallel to $C_{\text{iso}}$, elevating leakage above the purely capacitive estimate.

All circuit models and isolation budgets in this module are strictly synthetic instructional benchtop analyses and do not constitute IEC 60601 electrical-safety certification, clinical device clearance, or human patient connection guidance.
