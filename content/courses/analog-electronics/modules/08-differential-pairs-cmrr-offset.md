# Differential Pairs, Half-Circuit Symmetry, CMRR, and Input Offset Voltage

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; differential symmetry and mismatch derivations use idealized synthetic device models.

## 1. Large-Signal Differential Steering and Small-Signal Half-Circuits

A differential pair couples two matched transistors ($Q_1, Q_2$ or $M_1, M_2$) at a common tail node fed by current source $I_{SS}$ with finite parallel tail resistance $R_{SS}$. For a BJT pair with negligible base current, collector currents split according to the hyperbolic tangent transfer law:

$$I_{C1} = \frac{I_{SS}}{1 + e^{-v_{id}/V_T}}, \qquad I_{C2} = \frac{I_{SS}}{1 + e^{+v_{id}/V_T}}, \qquad I_{C1} - I_{C2} = I_{SS}\tanh\!\left(\frac{v_{id}}{2V_T}\right),$$

which saturates completely for $|v_{id}| \gtrsim 4V_T \approx 100\text{ mV}$. In a MOSFET differential pair ($k_n = \mu_n C_{ox} W/L$), full current steering occurs at $|v_{id}| = \sqrt{2}\,V_{ov0}$ where $V_{ov0} = \sqrt{I_{SS}/k_n}$ is the balanced quiescent overdrive.

For small differential inputs ($v_1 = +v_{id}/2$, $v_2 = -v_{id}/2$), symmetry pins the tail node as a virtual AC ground ($v_{\text{tail}} = 0$). Each half-circuit behaves as a simple common-emitter/common-source stage, giving differential voltage gain:

$$A_{dm} = \frac{v_{od}}{v_{id}} = -g_m \left(R_D \parallel r_o\right) \quad (\text{differential output}), \qquad \frac{v_{o2}}{v_{id}} = +\frac{1}{2} g_m \left(R_D \parallel r_o\right) \quad (\text{single-ended}).$$

## 2. Common-Mode Gain, CMRR, and Active-Load Mirrors

When a common-mode input $v_{ic}$ drives both gates identically, the tail node floats and the two half-circuits parallel across $2 R_{SS}$ in each branch. With resistive drain loads $R_D$ (and $r_o \gg R_D$), the single-ended common-mode gain and common-mode rejection ratio (CMRR) are:

$$A_{cm} = \frac{v_{oc}}{v_{ic}} \approx -\frac{R_D}{1/g_m + 2 R_{SS}} \approx -\frac{R_D}{2 R_{SS}}, \qquad \text{CMRR} = \left|\frac{A_{dm,\text{se}}}{A_{cm}}\right| \approx g_m R_{SS} \quad (\text{single-ended, matched}).$$

A perfectly balanced differential output $v_{od} = v_{o1} - v_{o2}$ theoretically yields $A_{cm,\text{diff}} = 0$ until load mismatch $\Delta R_D / R_D$ or $g_m$ mismatch converts common-mode tail modulation into differential output error: $A_{cm\to dm} \approx -\frac{\Delta R_D}{2 R_{SS}}$ (or $\frac{g_m \Delta R_D}{1 + 2 g_m R_{SS}}$). Replacing passive resistors with a current-mirror active load achieves full single-ended differential gain $A_{dm} = g_m (r_{on} \parallel r_{op})$ while cancelling tail-current common-mode swing up to the mirror's finite output impedance mismatch.

## 3. Systematic and Random Input Offset Voltage ($V_{OS}$)

In a CMOS differential pair with matched drain currents, a threshold mismatch $\Delta V_{th}$, aspect mismatch $\Delta(W/L)/(W/L)$, and drain-load mismatch $\Delta R_D / R_D$ produce an input-referred DC offset voltage:

$$V_{OS} \approx \Delta V_{th} + \frac{V_{ov}}{2}\left(\frac{\Delta(W/L)}{W/L} + \frac{\Delta R_D}{R_D}\right).$$

In a BJT differential pair, load or emitter-area mismatch ($\Delta I_S / I_S$, $\Delta R_C / R_C$) yields $V_{OS} \approx V_T \left(\frac{\Delta R_C}{R_C} + \frac{\Delta I_S}{I_S}\right)$, illustrating why BJTs typically exhibit lower random input offset than MOSFETs at the same bias current ($V_T \approx 25.85\text{ mV}$ vs. $V_{ov}/2 \approx 100\text{–}150\text{ mV}$).

## 4. Worked Example: Synthetic CMOS Differential Pair Gain, CMRR, and Offset

Consider a synthetic NMOS differential pair ($I_{SS} = 0.800\text{ mA}$, $k_n = 4.00\text{ mA/V}^2$, $R_D = 5.00\text{ k}\Omega$, $R_{SS} = 100\text{ k}\Omega$, neglecting $r_o$):

1. **Overdrive and transconductance:** Each transistor carries $I_D = 0.400\text{ mA}$, giving $V_{ov} = \sqrt{2(0.400)/4.00} = 0.4472\text{ V}$ and $g_m = \frac{2(0.400\text{ mA})}{0.4472\text{ V}} = 1.7889\text{ mS}$.
2. **Differential and common-mode gain (single-ended):** $|A_{dm,\text{se}}| = \frac{1}{2}(1.7889\text{ mS})(5.00\text{ k}\Omega) = 4.472$, while $|A_{cm}| = \frac{5.00}{1/1.7889 + 200} = \frac{5.00}{200.56} = 0.02493$.
3. **CMRR:** $\text{CMRR} = \frac{4.472}{0.02493} = 179.4$ ($20\log_{10}(179.4) = 45.08\text{ dB}$).
4. **Input offset from $1.5\%$ load mismatch ($\Delta R_D/R_D = 0.015$) and $\Delta V_{th} = 2.0\text{ mV}$:** $|V_{OS}| \le 2.0 + \frac{447.2}{2}(0.015) = 2.0 + 3.354 = 5.354\text{ mV}$.

## 5. Model Assumptions and Scope Boundaries

Half-circuit decomposition requires linear small-signal excursions ($|v_{id}| \ll V_{ov}$ or $V_T$) and high tail compliance so $M_{SS}$ remains in saturation across the full common-mode input range (ICMR). High-frequency common-mode degradation due to tail-node parasitic capacitance $C_{SS}$ is treated within Week 9's frequency-response framework.
