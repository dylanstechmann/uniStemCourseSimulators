# Power Quality, Harmonics, Grounding, and Fault-Loop Protection

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Nonlinear Loads, Spectral Distortion, and Protective Earthing

Modern facilities rely heavily on switched-mode power supplies, diode front-end rectifiers, and variable-frequency drives (VFDs) that draw sharp nonsinusoidal current pulses even from clean sinusoidal bus voltages. Quantifying how harmonic currents inflate conductor heating, depress true power factor, overload four-wire neutrals, and interact with shunt capacitors requires Fourier orthogonality. Alongside steady-state power quality, protective grounding bounds chassis touch voltages and guarantees sufficiently large earth-fault currents to clear insulation failures rapidly.

## 2. First-Principles Derivation

### 2.1 Fourier Harmonic Orthogonality, RMS Addition, and True Power Factor

Expand any periodic nonsinusoidal current of fundamental period $T = 2\pi/\omega$ into its Fourier series (assuming zero DC offset):

$$i(t) = \sum_{h=1}^{\infty} \sqrt{2}\, I_h \cos(h\omega t + \phi_h),$$

where $I_h$ is the RMS magnitude of the $h$-th harmonic. By trigonometric product-to-sum identities, distinct harmonic orders are strictly orthogonal over one fundamental cycle:

$$\frac{1}{T}\int_0^T 2 \cos(m\omega t + \phi_m)\cos(n\omega t + \phi_n)\,dt = \delta_{mn} = \begin{cases} 1 & m = n, \\ 0 & m \ne n. \end{cases}$$

Squaring $i(t)$ and integrating over $[0, T]$ eliminates every cross term ($m \ne n$), proving **Parseval's orthogonal RMS current addition** and **current Total Harmonic Distortion ($\text{THD}_I$)**:

$$I_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T i^2(t)\,dt} = \sqrt{I_1^2 + \sum_{h=2}^{\infty} I_h^2} = I_1\sqrt{1 + \text{THD}_I^2}, \qquad \text{THD}_I = \frac{\sqrt{\sum_{h=2}^{\infty} I_h^2}}{I_1}.$$

Now apply a pure sinusoidal terminal voltage $v(t) = \sqrt{2}\,V_1 \cos(\omega t)$ ($\text{THD}_V \approx 0$). Computing average active power $P = \frac{1}{T}\int_0^T v(t) i(t)\,dt$, orthogonality annihilates every $h \ge 2$ product identically, leaving only the fundamental term $P = V_1 I_1 \cos\theta_1$ (where $\theta_1 = -\phi_1$). However, total apparent power $|S| = V_1 I_{\text{rms}}$ grows with $I_{\text{rms}}$. Dividing $P$ by $|S|$ proves the exact **true power factor decomposition**:

$$\text{PF}_{\text{true}} = \frac{P}{V_1 I_{\text{rms}}} = \frac{V_1 I_1 \cos\theta_1}{V_1 I_1 \sqrt{1 + \text{THD}_I^2}} = \frac{\text{DPF}}{\sqrt{1 + \text{THD}_I^2}} = \text{DPF} \cdot \text{PF}_{\text{dist}},$$

where $\text{DPF} = \cos\theta_1$ is the fundamental displacement power factor and $\text{PF}_{\text{dist}} = (1 + \text{THD}_I^2)^{-1/2}$ is the distortion power factor. Notice the practical trap: shunt capacitors shift only fundamental angle $\theta_1$ ($\text{DPF} \to 1$) and cannot raise $\text{PF}_{\text{true}}$ above $\text{PF}_{\text{dist}}$.

### 2.2 Triplen Neutral Current Summation and Shunt-Capacitor Parallel Resonance

In a balanced three-phase four-wire wye system, the $h$-th harmonic current in phases $a, b, c$ carries phase shifts $0$, $-h \cdot 120^\circ$, and $-h \cdot 240^\circ$:

$$i_{a,h}(t) = \sqrt{2}\,I_h\cos(h\omega t + \phi_h), \quad i_{b,h}(t) = \sqrt{2}\,I_h\cos(h\omega t + \phi_h - 120^\circ h), \quad i_{c,h}(t) = \sqrt{2}\,I_h\cos(h\omega t + \phi_h - 240^\circ h).$$

Testing congruence modulo $3$ classifies every harmonic order into an exact symmetrical-component sequence:
- **$h = 3k + 1$ ($1, 4, 7, 10, \dots$):** Shifts are $0, -120^\circ, -240^\circ$ (positive sequence); neutral sum $i_a + i_b + i_c = 0$.
- **$h = 3k + 2$ ($2, 5, 8, 11, \dots$):** Shifts are $0, -240^\circ, -120^\circ$ (negative sequence, creating backward-rotating magnetic fields in motors); neutral sum $= 0$.
- **$h = 3k$ ($3, 9, 15, \dots$, triplen harmonics):** Shifts are integer multiples of $360^\circ$, placing all three phases strictly in phase (zero sequence)! Thus KCL at the neutral node yields constructive summation:

$$i_{N,3k}(t) = i_{a,3k}(t) + i_{b,3k}(t) + i_{c,3k}(t) = 3 i_{a,3k}(t) \implies I_{N,3} = 3 I_3, \qquad I_{N,\text{rms}} = \sqrt{\sum_{k=1}^{\infty}(3 I_{3k})^2}.$$

When a shunt power-factor capacitor bank of three-phase rating $Q_C$ ($X_C = V_{\text{LL}}^2 / Q_C$ at fundamental $f_1$) is installed on a bus with inductive upstream short-circuit capacity $S_{\text{sc}}$ ($X_{\text{src}} = V_{\text{LL}}^2 / S_{\text{sc}}$), harmonic currents see $X_{\text{src}}(h) = h X_{\text{src}}$ in parallel with $X_C(h) = X_C / h$. Parallel resonance occurs when $h_r X_{\text{src}} = X_C / h_r$, proving the **parallel resonant harmonic order**:

$$h_r = \sqrt{\frac{X_C}{X_{\text{src}}}} = \sqrt{\frac{V_{\text{LL}}^2 / Q_C}{V_{\text{LL}}^2 / S_{\text{sc}}}} = \sqrt{\frac{S_{\text{sc}}}{Q_C}}.$$

If $h_r$ lands near a dominant rectifier harmonic ($5, 7, 11, 13$), bus impedance peaks sharply and amplifies harmonic voltage distortion and capacitor current overload.

### 2.3 Fault-Loop Touch Voltage Divider and Clearing Bound

During a bolted line-to-chassis insulation fault on a solidly grounded TN-style circuit with line-to-neutral source voltage $V_{\text{LN}}$, current circulates around the metallic **fault loop** comprising upstream source impedance $Z_{\text{src}}$, phase conductor impedance $Z_{\text{line}}$, and protective-earth return conductor impedance $Z_{\text{PE}}$ ($Z_s = Z_{\text{src}} + Z_{\text{line}} + Z_{\text{PE}}$). By Ohm's law and voltage division across the grounded return leg:

$$I_{\text{ef}} = \frac{V_{\text{LN}}}{|Z_s|}, \qquad V_{\text{touch}} = I_{\text{ef}} |Z_{\text{PE}}| = V_{\text{LN}}\frac{|Z_{\text{PE}}|}{|Z_{\text{src}} + Z_{\text{line}} + Z_{\text{PE}}|}.$$

Because an equal-cross-section PE conductor shares roughly half of total circuit impedance ($V_{\text{touch}} \sim 0.4\text{–}0.5\,V_{\text{LN}}$ during the fault), safety relies on keeping total loop impedance $Z_s \le Z_{s,\max} = V_{\text{LN}} / I_{\text{clear}}(t_{\max})$ so upstream overcurrent or residual-current protection disconnects the fault before physiological shock or thermal $I^2 t$ limits are exceeded.

## 3. Quantitative Scaling & Regime Comparison

| Load / Grounding Regime | Dominant Harmonics | Typical $\text{THD}_I$ | Neutral Current $I_N / I_1$ | Key Risk / Scaling Behavior |
| --- | --- | --- | --- | --- |
| Linear balanced 3-phase motor | None ($h = 1$ only) | $< 3\%$ | $\approx 0$ | $\text{PF}_{\text{true}} = \text{DPF}$; safe for shunt vars |
| 6-pulse 3-phase VFD rectifier | $h = 6k \pm 1$ ($5, 7, 11, 13$) | $30\text{–}80\%$ | $\approx 0$ (no triplens) | Parallel resonance if $h_r = \sqrt{S_{\text{sc}}/Q_C} \approx 5\text{ or }7$ |
| 12-pulse / active front-end drive | $h = 12k \pm 1$ or PWM | $5\text{–}12\%$ | $\approx 0$ | Phase-shifting transformer cancels 5th & 7th |
| Single-phase SMPS office / lab racks | Odd + strong triplen ($3, 9$) | $60\text{–}120\%$ | Up to $1.3\text{–}1.7\,I_1$ | Severe neutral overheating; $\Delta$ winding traps triplens |
| Solidly grounded TN metallic loop | $50/60\text{ Hz}$ fault current | — | $I_{\text{ef}} = V_{\text{LN}}/|Z_s|$ | High $I_{\text{ef}}$ drives fast breaker clear; $V_{\text{touch}} = I_{\text{ef}}|Z_{\text{PE}}|$ |
| High-resistance / TT earth return | Low $I_{\text{ef}}$ via soil $R_E$ | — | Limited by $R_E$ | Breaker won't trip; requires residual-current (RCD) sensing |

## 4. Worked Example: Harmonics and Fault-Loop Touch Bound (`SynthPQ-11`)

Consider synthetic $480\text{ V}$ line-to-line ($V_{\text{LN}} = 277.1\text{ V}$) four-wire branch `SynthPQ-11` serving nonlinear laboratory drives drawing $I_1 = 80.0\text{ A}$ at $\text{DPF} = 0.950$, with harmonic spectrum $I_3 = 16.0\text{ A}$, $I_5 = 18.0\text{ A}$, and $I_7 = 12.0\text{ A}$.

1. **Total harmonic distortion and true power factor:**
   $$\text{THD}_I = \frac{\sqrt{16^2 + 18^2 + 12^2}}{80.0} = \frac{26.907}{80.0} = 0.3363 \quad (33.63\%),$$
   $$I_{\text{rms}} = 80.0\sqrt{1 + 0.3363^2} = 84.40\text{ A}, \qquad \text{PF}_{\text{true}} = \frac{0.950}{\sqrt{1 + 0.3363^2}} = 0.9004.$$
2. **Neutral current from third harmonic:** $I_{N,3} = 3 \times 16.0 = 48.0\text{ A}$.
3. **Fault-loop check ($Z_s = 0.462\ \Omega$, $R_{\text{PE}} = 0.065\ \Omega$):**
   $$I_{\text{ef}} = \frac{277.1}{0.462} = 599.8\text{ A}, \qquad V_{\text{touch}} = 599.8 \times 0.065 = 38.99\text{ V}.$$
4. **Resonance check:** If upstream short-circuit strength is $S_{\text{sc}} = 12.0\text{ MVA}$ and a $250\text{ kvar}$ ($0.250\text{ Mvar}$) shunt capacitor bank is added, $h_r = \sqrt{12.0 / 0.250} = 6.93$—sitting squarely on the 7th harmonic ($I_7 = 12.0\text{ A}$) and risking severe resonance amplification without detuning reactors.

## 5. Model Breakdown & Engineering Confounders

- **Non-zero voltage distortion ($\text{THD}_V > 0$) and harmonic active power:** When harmonic currents flow through finite source impedance, harmonic voltages $V_h = I_h Z_{\text{src}}(h)$ develop and create small harmonic active power terms $\sum_{h\ge 2} V_h I_h\cos\theta_h$, making total apparent power exceed pure fundamental $V_1 I_{\text{rms}}$.
- **Interharmonics, subharmonics, and flicker:** Variable-speed drives and arc furnaces inject non-integer frequency components (interharmonics) that violate standard periodic Fourier bin spacing and cause visible lighting flicker even at low $\text{THD}$.
- **Skin and proximity effects at harmonic frequencies:** Conductor AC resistance rises roughly as $\sqrt{h}$ at high harmonic orders, causing harmonic losses to exceed simple $I_{\text{rms}}^2 R_{\text{dc}}$ estimates in cables and transformer windings.
- **Non-metallic fault arcs and soil stratification:** Real earth faults often include nonlinear arc voltage drop ($30\text{–}100\text{ V}$) and multi-layer soil resistivity that lower $I_{\text{ef}}$ below metallic-loop predictions and lengthen breaker clearing times.

All figures are synthetic teaching models with no NEC/NFPA 70E compliance, electrical licensing, arc-flash PPE specification, grounding certification, or live testing procedure.
