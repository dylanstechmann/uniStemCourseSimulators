# Coupled Multi-Constraint Circuit Trade-Offs: Finite Gain, Settling, Power Factor, and Dissipation

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Coupled System Design Beyond Isolated Subcircuits

Real electrical interfaces couple DC bias, active amplification, switching settling, and AC steady-state energy transfer simultaneously. Tuning a single component frequently improves one metric while degrading another:
- Lowering series resistance $R_{\text{eq}}$ cuts $RC$ settling time ($t_{1\%} = R_{\text{eq}} C \ln 100$) and reduces $I^2 R$ heating, yet simultaneously lowers the series $RLC$ damping ratio $\zeta = \frac{R_{\text{eq}}}{2}\sqrt{C/L}$, risking unacceptable ringing and overshoot!
- Increasing load resistance $R_L$ raises DC voltage transfer efficiency $\eta_{\text{dc}} = R_L / (R_{\text{th}} + R_L)$ and reduces source thermal dissipation $P_{\text{loss,dc}}$, yet shifts an amplifier or converter away from matched maximum power transfer.
- Adding shunt capacitance $C$ improves lagging AC power factor, yet lowers resonant frequency $\omega_0 = 1/\sqrt{LC}$ and lengthens DC step settling time $t_{1\%}$.

## 2. Quantifying Coupled Sensitivity Levers

Evaluating partial sensitivities separates tightly coupled parameters from decoupled ones:
1. **DC Regulation & Source Loss:** $V_L = V_{\text{th}} \frac{R_L}{R_{\text{th}} + R_L}$ and $P_{\text{loss,dc}} = \left(\frac{V_{\text{th}}}{R_{\text{th}} + R_L}\right)^2 R_{\text{th}}$ depend only on $(V_{\text{th}}, R_{\text{th}}, R_L)$ and are decoupled from $(L, C, \omega)$ in DC steady state.
2. **Transient Speed vs. Damping:** At fixed $(R_{\text{eq}}, C)$, decreasing inductance $L$ increases $\zeta = \frac{R_{\text{eq}}}{2}\sqrt{C/L}$ *without* altering $t_{1\%} = R_{\text{eq}} C \ln(100)$!
3. **AC Power Factor vs. Reactance Cancellation:** Adjusting $\omega_{\text{ac}} L$ toward $1/(\omega_{\text{ac}} C)$ drives net reactance $X = \omega_{\text{ac}} L - 1/(\omega_{\text{ac}} C) \to 0$ and $\text{pf} \to 1$, decoupling AC phase margin from DC resistive efficiency.

## 3. Worked Example: Coupled Five-Constraint Stage Audit

Consider a synthetic interface stage with $V_{\text{th}} = 18.0\text{ V}$, $R_{\text{th}} = 12.0\ \Omega$, $R_L = 48.0\ \Omega$, $R_{\text{eq}} = 50.0\ \Omega$, $C = 40.0\ \\mu\text{F}$, $L = 16.0\text{ mH}$, and AC drive $\omega = 1250\text{ rad/s}$.

1. **DC loaded voltage and source loss:**
   $$V_L = 18.0\,\frac{48.0}{12.0 + 48.0} = 14.40\text{ V}, \qquad P_{\text{loss,dc}} = \left(\frac{18.0}{60.0}\right)^2 (12.0) = 1.080\text{ W}.$$
2. **First-order $RC$ $1\%$ settling time and series-$RLC$ damping ratio:**
   $$t_{1\%} = 50.0 \times 40.0\times 10^{-3} \times \ln(100) = 9.210\text{ ms}, \qquad \zeta = \frac{50.0}{2}\sqrt{\frac{40.0\times 10^{-6}}{0.0160}} = 25.0 \times 0.0500 = 1.250.$$
3. **AC steady-state power factor at $\omega = 1250\text{ rad/s}$:**
   $$X = 1250(0.0160) - \frac{1}{1250(40.0\times 10^{-6})} = 20.0 - 20.0 = 0.00\ \Omega \implies \text{pf} = 1.000.$$
   Notice that if $L$ doubled to $32.0\text{ mH}$, $t_{1\%}$ would remain $9.210\text{ ms}$ while $\zeta$ would drop by $\sqrt{2}$ to $0.8839$ and $X$ would jump to $+20.0\ \Omega$ ($\text{pf} = 0.9285$).

## 4. Model Assumptions and Scope Boundaries

Decoupling DC Thévenin loading from AC $RLC$ dynamics assumes non-interacting stage isolation (e.g., an ideal buffer) and strictly linear, non-saturating components.
