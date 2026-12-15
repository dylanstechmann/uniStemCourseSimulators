# Instrumentation Amplifiers, CMRR, Bias Return Paths, and Ground Loops

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Three-Op-Amp Instrumentation Amplifier Topology and Diamond-Plot Headroom

Differential transducers such as Wheatstone bridges require high input impedance on both terminals, programmable gain without loading the bridge, and strong rejection of large common-mode voltages $V_{\text{cm}} = (V_+ + V_-)/2$. The classic **three-op-amp instrumentation amplifier (INA)** pairs two non-inverting input buffers coupled by a single gain resistor $R_G$ (Stage 1) with a precision four-resistor difference amplifier (Stage 2):

$$G = \left(1 + \frac{2 R_1}{R_G}\right)\frac{R_3}{R_2}, \qquad V_{\text{out}} = V_{\text{ref}} + G\,V_{\text{diff}} + \frac{G}{\text{CMRR}_{\text{lin}}}\,V_{\text{cm}},$$

where $\text{CMRR}_{\text{lin}} = 10^{\text{CMRR}_{\text{dB}}/20}$. Critically, Stage 1 passes $V_{\text{cm}}$ at unity gain while amplifying $V_{\text{diff}}$ by $G_1 = 1 + 2R_1/R_G$, producing intermediate node voltages $V_{\text{cm}} \pm \frac{1}{2} G_1 V_{\text{diff}}$. Even when $V_{\text{out}}$ lies comfortably inside the power rails, a large $V_{\text{cm}}$ combined with high $G_1$ can saturate one of the Stage 1 op-amps—the constraint mapped on manufacturer **diamond plots**.

## 2. Source Impedance Imbalance, Bias Return Paths, and Ground Loops

Even an ideal $\text{CMRR}_{\text{INA}} = 120\text{ dB}$ amplifier degrades sharply when external cable or transducer source resistances differ by $\Delta R_s = |R_{s+} - R_{s-}|$. Through voltage division against the amplifier's common-mode input impedance $R_{\text{cm}}$, $V_{\text{cm}}$ converts partially into a differential input error, bounding effective rejection:

$$\frac{1}{\text{CMRR}_{\text{eff}}} \approx \frac{1}{\text{CMRR}_{\text{INA,lin}}} + \frac{\Delta R_s}{R_{\text{cm}}}.$$

Thus a $1\text{ k}\Omega$ mismatch against $R_{\text{cm}} = 10\text{ M}\Omega$ caps $\text{CMRR}_{\text{eff}}$ at $10^4$ ($80\text{ dB}$), completely swamping a $110\text{ dB}$ IC.

Two additional wiring pitfalls dominate real front ends:
- **Missing DC input bias return path:** When an INA senses an AC-coupled capacitor network, transformer, or floating thermocouple, op-amp input bias currents $I_B$ have no DC path to ground and rapidly charge input nodes to a supply rail. Adding matched high-value bias-return resistors $R_{\text{bias}}$ to ground resolves rail lockup without creating large $\Delta R_s$ imbalance.
- **Ground loops and magnetic pickup:** Connecting cable shields or transducer grounds at two separate earth points forces circulating return currents $I_{\text{gnd}}$ across finite ground impedance ($V_{\text{gl}} = I_{\text{gnd}} R_{\text{gnd}}$) and forms a loop of area $A_{\text{loop}}$ that intercepts alternating magnetic flux ($V_{\text{ind}} = -\frac{d\Phi_B}{dt} = -2\pi f B A_{\text{loop}}$). Twisting signal wire pairs cancels adjacent half-twist flux loops, while single-point star grounding breaks conductive ground-loop currents.

## 3. Worked Example: Synthetic INA Gain, Imbalance CMRR, and Loop Pickup

Consider a 3-op-amp INA with $R_1 = 19.5\text{ k}\Omega$, $R_G = 1.00\text{ k}\Omega$, $R_3/R_2 = 1.00$, $\text{CMRR}_{\text{INA}} = 100\text{ dB}$ ($10^5$), and $R_{\text{cm}} = 50.0\text{ M}\Omega$, driven by a bridge with $\Delta R_s = 1.00\text{ k}\Omega$, $V_{\text{diff}} = 10.0\text{ mV}$, and $V_{\text{cm}} = 2.50\text{ V}$:
1. **Differential gain:** $G = 1 + 2(19.5)/1.00 = 40.0$.
2. **Effective CMRR:** $\frac{1}{\text{CMRR}_{\text{eff}}} = 10^{-5} + \frac{1000}{5.00\times 10^7} = 1.0 \times 10^{-5} + 2.0 \times 10^{-5} = 3.0 \times 10^{-5}$, so $\text{CMRR}_{\text{eff}} = 33{,}333$ ($90.46\text{ dB}$).
3. **Output error:** Common-mode error at output is $\frac{40.0 \times 2.50}{33{,}333} = 3.00\text{ mV}$ alongside ideal signal $0.400\text{ V}$. Separately, an untwisted loop of area $A_{\text{loop}} = 2.00 \times 10^{-3}\text{ m}^2$ in a $60\text{ Hz}$ stray magnetic field $B_{\text{rms}} = 5.00\ \mu\text{T}$ induces $V_{\text{ind,rms}} = 2\pi(60)(5.00\times 10^{-6})(2.00\times 10^{-3}) = 3.77\ \mu\text{V}$.

## 4. Model Assumptions and Scope Boundaries

Linearized CMRR addition assumes worst-case in-phase mismatch, frequency-independent $R_{\text{cm}}$ below the common-mode parasitic pole, and spatially uniform magnetic flux across the wire loop. Medical isolated patient-leakage safety standards (IEC 60601) and clinical ECG amplifier certification are excluded from this unit.
