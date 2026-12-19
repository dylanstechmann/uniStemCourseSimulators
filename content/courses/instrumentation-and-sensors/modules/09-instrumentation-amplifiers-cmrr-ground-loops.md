# Instrumentation Amplifiers, CMRR, Bias Return Paths, and Ground Loops

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Why Bridges Need Three-Op-Amp Instrumentation Amplifiers

A simple single-op-amp four-resistor difference amplifier suffers two fatal drawbacks when attached directly to a Wheatstone bridge or high-impedance sensor: its input impedance equals only $R_2$ (loading the bridge asymmetrically and shifting balance), and changing gain requires simultaneously re-matching two resistor pairs to maintain common-mode rejection.

The classic **three-op-amp instrumentation amplifier (INA)** decouples input buffering from difference subtraction. Stage 1 places two matched non-inverting op-amp buffers coupled through a single external gain resistor $R_G$, delivering gigaohm input impedance and single-resistor gain programming, while Stage 2 uses a precision laser-trimmed four-resistor difference amplifier to strip off the common-mode voltage $V_{\text{cm}} = (V_+ + V_-)/2$ and output:

$$V_{\text{out}} = V_{\text{ref}} + G\,V_{\text{diff}} + \frac{G}{\text{CMRR}_{\text{lin}}}\,V_{\text{cm}}, \qquad \text{CMRR}_{\text{lin}} = 10^{\text{CMRR}_{\text{dB}} / 20}.$$

## First-Principles Derivation

### Three-Op-Amp INA Differential Gain and Stage-1 Internal Headroom

Let the input terminals sit at $V_+ = V_{\text{cm}} + \frac{1}{2} V_{\text{diff}}$ and $V_- = V_{\text{cm}} - \frac{1}{2} V_{\text{diff}}$. Under negative feedback in Stage 1 (two ideal input op-amps with matched feedback resistors $R_1$ connected to either side of $R_G$), the inverting input nodes track $V_+$ and $V_-$ identically. Therefore the voltage across $R_G$ is exactly $V_+ - V_- = V_{\text{diff}}$, forcing current $I_G = V_{\text{diff}} / R_G$ through $R_G$ and through both feedback resistors $R_1$ (since zero current enters ideal op-amp inputs). Writing the two Stage-1 output node voltages directly:

$$V_{o1} = V_+ + I_G R_1 = V_{\text{cm}} + \frac{1}{2}\!\left(1 + \frac{2 R_1}{R_G}\right) V_{\text{diff}}, \qquad V_{o2} = V_- - I_G R_1 = V_{\text{cm}} - \frac{1}{2}\!\left(1 + \frac{2 R_1}{R_G}\right) V_{\text{diff}}.$$

Subtracting yields Stage-1 differential gain $G_1 = 1 + 2 R_1 / R_G$, while **Stage-1 common-mode gain is exactly unity** ($G_{1,\text{cm}} = 1$)! Crucially, $V_{o1}$ and $V_{o2}$ still carry the full common-mode pedestal $V_{\text{cm}}$ plus $\pm \frac{1}{2} G_1 V_{\text{diff}}$: even if the final output $V_{\text{out}}$ fits inside the power rails, large $V_{\text{cm}}$ combined with high $G_1$ clips an internal Stage-1 op-amp—the hexagonal operating boundary shown on manufacturer **diamond plots**.

Stage 2 is a four-resistor difference amplifier with input resistors $R_2, R_2'$ and feedback/reference resistors $R_3, R_3'$ (nominally $R_2' = R_2$ and $R_3' = R_3$). Applying linear superposition to Stage 2 gives:

$$V_{\text{out}} = V_{\text{ref}} + \frac{R_3}{R_2}\,(V_{o1} - V_{o2}) = V_{\text{ref}} + \left(1 + \frac{2 R_1}{R_G}\right)\!\left(\frac{R_3}{R_2}\right) V_{\text{diff}}, \qquad G = G_1 G_{\text{diff}} = \left(1 + \frac{2 R_1}{R_G}\right)\!\left(\frac{R_3}{R_2}\right).$$

Notice a vital architectural miracle: because Stage 1 passes $V_{\text{cm}}$ at gain $1$ while amplifying $V_{\text{diff}}$ by $G_1$, the overall INA common-mode rejection equals $G_1$ **multiplied** by Stage-2 rejection: $\text{CMRR}_{\text{INA}} = G_1 \cdot \text{CMRR}_{\text{diff}}$.

### Difference-Stage Resistor-Mismatch CMRR Bound

To derive how resistor tolerance limits Stage 2, evaluate Stage-2 output with arbitrary individual resistors $R_{2a}, R_{3a}$ (inverting leg driven by $V_{o2}$) and $R_{2b}, R_{3b}$ (non-inverting divider driven by $V_{o1}$ with $V_{\text{ref}} = 0$). By superposition:

$$V_{\text{out}} = \left(\frac{R_{3b}}{R_{2b} + R_{3b}}\right)\!\left(1 + \frac{R_{3a}}{R_{2a}}\right) V_{o1} - \left(\frac{R_{3a}}{R_{2a}}\right) V_{o2}.$$

Applying a pure common-mode voltage $V_{o1} = V_{o2} = V_{\text{cm}}$ yields the Stage-2 common-mode gain $A_{\text{cm,2}}$:

$$A_{\text{cm,2}} = \frac{R_{3b}(R_{2a} + R_{3a}) - R_{3a}(R_{2b} + R_{3b})}{R_{2a}(R_{2b} + R_{3b})} = \frac{R_{3b} R_{2a} - R_{3a} R_{2b}}{R_{2a}(R_{2b} + R_{3b})}.$$

Now let each resistor deviate from nominal $R_2$ or $R_3$ (with nominal $G_{\text{diff}} = R_3 / R_2$) by worst-case fractional tolerance $\pm \delta_R$ ($\delta_R \equiv \Delta R / R \ll 1$): choose $R_{3b} = R_3(1 + \delta_R)$, $R_{2a} = R_2(1 + \delta_R)$, $R_{3a} = R_3(1 - \delta_R)$, and $R_{2b} = R_2(1 - \delta_R)$. Expanding to first order in $\delta_R$:

$$R_{3b} R_{2a} - R_{3a} R_{2b} = R_2 R_3\!\left[(1 + \delta_R)^2 - (1 - \delta_R)^2\right] = 4\,\delta_R\,R_2 R_3,$$

while the denominator stays $R_2(R_2 + R_3) = R_2^2(1 + G_{\text{diff}})$. Dividing yields $|A_{\text{cm,2}}| \approx \frac{4\,\delta_R\,G_{\text{diff}}}{1 + G_{\text{diff}}}$, and taking the ratio $\text{CMRR}_{\text{diff}} = G_{\text{diff}} / |A_{\text{cm,2}}|$ gives the classic worst-case **resistor-mismatch CMRR bound**:

$$\text{CMRR}_{\text{diff}} \approx \frac{1 + G_{\text{diff}}}{4\,(\Delta R / R)}, \qquad \text{CMRR}_{\text{INA}} = G_1\,\text{CMRR}_{\text{diff}} \approx G_1\,\frac{1 + G_{\text{diff}}}{4\,(\Delta R / R)}.$$

For discrete $1\%$ resistors ($\Delta R / R = 0.01$) at $G_{\text{diff}} = 1$, Stage 2 achieves merely $\text{CMRR}_{\text{diff}} = 2 / 0.04 = 50$ ($34\text{ dB}$)! Even $0.1\%$ discrete resistors cap Stage 2 at $54\text{ dB}$, explaining why monolithic INAs laser-trim on-chip resistors to $\sim 0.005\%$ ($80\text{ dB}$ at $G_1 = 1$, rising to $120\text{ dB}$ at $G_1 = 100$).

### Source-Impedance Imbalance and Ground-Loop Common-Mode Analysis

Even a $120\text{ dB}$ monolithic INA loses rejection when external lead or transducer resistances differ by $\Delta R_s = |R_{s+} - R_{s-}|$. Against the amplifier's common-mode input impedance $R_{\text{cm}}$ (or parasitic $C_{\text{cm}}$ at AC), voltage division converts $V_{\text{cm}}$ directly into an input differential error $\Delta V_{\text{diff}} \approx V_{\text{cm}}\,\frac{\Delta R_s}{R_{\text{cm}}}$, limiting effective CMRR by worst-case inverse addition:

$$\frac{1}{\text{CMRR}_{\text{eff}}} \approx \frac{1}{\text{CMRR}_{\text{INA,lin}}} + \frac{\Delta R_s}{R_{\text{cm}}}.$$

Two physical wiring defects further inject common-mode and differential noise:
1. **Conductive and magnetic ground loops:** Connecting cable shields or transducer returns to earth at two separated points lets power-line return current $I_{\text{gnd}}$ drop $V_{\text{gl}} = I_{\text{gnd}} R_{\text{gnd}}$ directly in series with the common-mode signal, while enclosing a closed loop of area $A_{\text{loop}}$ that intercepts alternating stray flux density $B$ via Faraday's law:
   $$V_{\text{ind,rms}} = 2\pi f\,B_{\text{rms}}\,A_{\text{loop}}.$$
   Single-point **star grounding** breaks conductive return loops, and **twisted-pair cabling** reverses magnetic loop polarity every half-twist so adjacent flux patches cancel.
2. **Missing DC bias-current return path:** AC-coupled sensors, floating thermocouples, or transformer secondaries block DC op-amp input bias currents $I_B$, charging input capacitances monotonically into a supply rail until matched return resistors $R_{\text{bias}}$ to ground provide a controlled DC path.

## Quantitative Scaling & Regime Comparison

| Front-End Degradation Mechanism | Governing Formula | Dominant Scaling Variable | Typical Impact Magnitude | Primary Hardware Mitigation |
| --- | --- | --- | --- | --- |
| Stage-2 resistor mismatch | $\text{CMRR}_{\text{diff}} \approx \frac{1 + G_{\text{diff}}}{4(\Delta R / R)}$ | Relative resistor tolerance $\delta_R$ | $34\text{ dB}$ ($1\%$) vs. $80\text{ dB}$ ($0.005\%$) | Laser-trimmed monolithic INA; put gain in $G_1$ |
| Source resistance imbalance | $\text{CMRR}_{\text{ext}} = R_{\text{cm}} / \Delta R_s$ | $\Delta R_s$ and AC $Z_{\text{cm}}(\omega)$ | $1\text{ k}\Omega / 10\text{ M}\Omega \to 80\text{ dB}$ ceiling | Balance source leads; use high-$R_{\text{cm}}$ CMOS/JFET INA |
| Stage-1 diamond-plot clip | $V_{o1,2} = V_{\text{cm}} \pm \frac{1}{2} G_1 V_{\text{diff}}$ | High $V_{\text{cm}}$ and high $G_1$ | Internal saturation despite legal $V_{\text{out}}$ | Center $V_{\text{cm}}$ at midsupply; verify diamond plot |
| Magnetic ground-loop pickup | $V_{\text{ind}} = 2\pi f B A_{\text{loop}}$ | Loop area $A_{\text{loop}}$ and frequency $f$ | $\mu\text{V}\text{–}\text{mV}$ at $50/60\text{ Hz}$ | Twisted pair + single-point star shield ground |
| Floating-input rail lockup | $dV_{\text{cm}}/dt = I_B / C_{\text{in}}$ | Input bias current $I_B$ | Output rails within ms–seconds | Matched $R_{\text{bias}}$ return resistors to reference |

## 3. Worked Example: Synthetic INA Gain, Imbalance CMRR, and Loop Pickup

Consider a 3-op-amp INA with $R_1 = 19.5\text{ k}\Omega$, $R_G = 1.00\text{ k}\Omega$, $R_3 / R_2 = 1.00$, $\text{CMRR}_{\text{INA}} = 100\text{ dB}$ ($10^5$), and $R_{\text{cm}} = 50.0\text{ M}\Omega$, driven by a bridge with $\Delta R_s = 1.00\text{ k}\Omega$, $V_{\text{diff}} = 10.0\text{ mV}$, and $V_{\text{cm}} = 2.50\text{ V}$:

1. **Differential gain:** $G = 1 + 2(19.5)/1.00 = 40.0$, giving ideal output signal $40.0 \times 0.0100 = 0.400\text{ V}$.
2. **Effective CMRR under lead imbalance:** $\frac{1}{\text{CMRR}_{\text{eff}}} = 10^{-5} + \frac{1000}{5.00 \times 10^7} = 3.0 \times 10^{-5}$, collapsing $\text{CMRR}_{\text{eff}}$ to $33{,}333$ ($90.46\text{ dB}$) and injecting output error $\frac{40.0 \times 2.50}{33{,}333} = 3.00\text{ mV}$.
3. **Stage-2 resistor tolerance check:** To meet $100\text{ dB}$ at $G_1 = 40.0$ ($G_{\text{diff}} = 1$), Stage 2 needs $\text{CMRR}_{\text{diff}} \ge 10^5 / 40.0 = 2500$, requiring worst-case resistor matching $\Delta R / R \le \frac{1 + 1}{4 \times 2500} = 2.0 \times 10^{-4}$ ($0.02\%$).
4. **Magnetic loop pickup:** An untwisted $2.00 \times 10^{-3}\text{ m}^2$ loop in $B_{\text{rms}} = 5.00\ \mu\text{T}$ at $60\text{ Hz}$ induces $V_{\text{ind,rms}} = 2\pi(60)(5.00 \times 10^{-6})(2.00 \times 10^{-3}) = 3.77\ \mu\text{V}$.

## Model Breakdown & Hardware Confounders

Idealized DC CMRR equations degrade rapidly in physical layouts:

- **AC CMRR roll-off from mismatched input RC filters:** Even a $5\%$ mismatch between two $10\text{ nF}$ common-mode RFI filter capacitors paired with $1\text{ k}\Omega$ series resistors converts $60\text{ Hz}$ or RF common-mode voltage into differential error far below the IC's DC CMRR limit; placing a single larger differential capacitor $C_{\text{diff}} \ge 10 C_{\text{cm}}$ across the inputs mitigates this imbalance.
- **RFI rectification offset:** High-frequency radio interference entering unprotected INA inputs is rectified by nonlinear input-stage bipolar junctions into a slow DC offset drift that downstream filtering cannot remove.
- **Reference-pin source impedance:** Driving $V_{\text{ref}}$ from a high-impedance resistor divider instead of a low-impedance op-amp buffer directly upsets the $R_3 / R_2$ ratio in Stage 2, destroying monolithic laser-trimmed CMRR.
- **Driven-shield instability:** Bootstrapping long cable shields to $V_{\text{cm}}$ cancels cable capacitance imbalance, yet excessive capacitive loading on the shield buffer op-amp can induce high-frequency oscillation.

All circuit specs above are synthetic instructional models; medical patient-leakage safety standards (IEC 60601) and clinical ECG amplifier certification lie outside course scope.
