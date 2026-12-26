# Soft-Switching Resonant Converters: LLC First-Harmonic Approximation, ZVS/ZCS Margins & Tank Q

## Learning aims

Hard-switched PWM converters face a harsh scaling wall as switching frequencies climb past $100\text{–}300\ \mathrm{kHz}$ to shrink bulky transformers and capacitors: every hard-switched turn-on and turn-off forces high bus voltage and high load current to overlap simultaneously inside the semiconductor channel, dissipating switching loss $P_{\mathrm{sw}} \propto V_{\mathrm{bus}} I_{\mathrm{sw}} t_{\mathrm{sw}} f_{\mathrm{sw}}$ plus capacitive discharge energy $\frac{1}{2} C_{\mathrm{oss}} V_{\mathrm{bus}}^2 f_{\mathrm{sw}}$ and diode reverse-recovery loss $Q_{rr} V_{\mathrm{bus}} f_{\mathrm{sw}}$. Even worse, abrupt voltage and current edges excite parasitic transformer leakage and layout inductances into megahertz EMI ringing.

**Soft-switching resonant converters**—exemplified by the half-bridge and full-bridge **LLC series-parallel resonant converter**—break this frequency ceiling by replacing rectangular hard-switched currents with smooth near-sinusoidal resonant tank waveforms. By shaping tank impedance so that primary current lags the switched bridge voltage (the **inductive region**), the converter naturally achieves **Zero-Voltage Switching (ZVS)** across the entire load range from zero load to full load while allowing secondary rectifiers to achieve **Zero-Current Switching (ZCS)** turn-off at and below series resonance. This lesson develops the **First-Harmonic Approximation (FHA)** AC equivalent model of the LLC converter, derives its two characteristic resonant frequencies ($f_r$ and $f_m$), equivalent AC load resistance $R_{\mathrm{ac}}$, loaded quality factor $Q$, inductance ratio $L_n$, exact ZVS dead-time magnetizing-current threshold, and the destructive **capacitive-region** reverse-recovery hazard.

## Anatomy of an LLC resonant power stage

A standard half-bridge LLC resonant stage consists of three cascaded functional blocks:
1. **Square-wave inverter bridge:** Two complementary MOSFETs ($Q_1, Q_2$) switching at fixed $50\%$ duty cycle (minus short dead time $t_d$) and variable switching frequency $f_{\mathrm{sw}}$, generating a unipolar square wave swinging between $0$ and $V_{\mathrm{bus}}$ (with AC fundamental amplitude $V_{1,\mathrm{rms}} = \frac{\sqrt{2}}{\pi} V_{\mathrm{bus}}$). Rather than modulating pulse width $D$, the feedback controller regulates output voltage by modulating **switching frequency $f_{\mathrm{sw}}$**!
2. **Three-element LLC resonant tank:** Series resonant capacitor $C_r$, series resonant inductor $L_r$ (often integrated directly into controlled transformer leakage inductance), and transformer magnetizing inductance $L_m$ connected in parallel with the ideal $n : 1$ ($n = N_p / N_s$) primary winding. Notice how adding finite $L_m$ in parallel with the load transforms a simple series-resonant LC tank (which loses regulation at no load) into a two-pole resonant network capable of regulating down to zero load while maintaining ZVS!
3. **Full-wave secondary rectifier and capacitive filter:** Either a center-tapped diode/synchronous pair or a four-diode bridge feeding output capacitor $C_{\mathrm{out}}$ directly (no bulky secondary output inductor is needed!).

## Derivation: First-Harmonic Approximation (FHA), voltage gain, and ZVS dead-time criterion

Because the resonant tank acts as a strong bandpass filter around switching frequency $f_{\mathrm{sw}}$, the **First-Harmonic Approximation (FHA)** retains only the fundamental Fourier sine wave at $\omega_s = 2\pi f_{\mathrm{sw}}$ and replaces the nonlinear rectifier-plus-DC-load with a linear sinusoidal equivalent resistance $R_{\mathrm{ac}}$ referred to the transformer primary.

### 1. Equivalent primary AC resistance $R_{\mathrm{ac}}$

Under continuous sinusoidal secondary current $i_s(t) = \hat{I}_s \sin(\omega_s t)$, average rectified DC load current is $I_{\mathrm{out}} = \frac{2}{\pi} \hat{I}_s$, so fundamental secondary RMS current is $I_{s,1,\mathrm{rms}} = \frac{\hat{I}_s}{\sqrt{2}} = \frac{\pi}{2\sqrt{2}} I_{\mathrm{out}}$. Simultaneously, the rectifier clamps secondary winding voltage to a $\pm V_{\mathrm{out}}$ square wave in phase with $i_s(t)$, whose fundamental RMS voltage is $V_{s,1,\mathrm{rms}} = \frac{2\sqrt{2}}{\pi} V_{\mathrm{out}}$. Dividing fundamental voltage by fundamental current and reflecting across turns ratio $n = N_p / N_s$ ($Z_p = n^2 Z_s$) produces the classic FHA equivalent primary AC resistance:

$$
R_{\mathrm{ac}} = n^2\,\frac{V_{s,1,\mathrm{rms}}}{I_{s,1,\mathrm{rms}}} = n^2\,\frac{(2\sqrt{2}/\pi)\,V_{\mathrm{out}}}{(\pi / (2\sqrt{2}))\,I_{\mathrm{out}}} = \frac{8}{\pi^2}\,n^2\,R_{\mathrm{load}},
$$

where $R_{\mathrm{load}} = V_{\mathrm{out}} / I_{\mathrm{out}}$ is the effective DC load resistance and $8 / \pi^2 \approx 0.81057$.

### 2. Characteristic resonant frequencies, $Q$, $L_n$, and FHA voltage gain

The LLC tank possesses two natural resonant frequencies—the upper **series resonant frequency** $f_r$ (when heavy load shorts out $L_m$ effectively) and the lower **no-load magnetizing resonant frequency** $f_m$ (when $R_{\mathrm{ac}} \to \infty$ places $L_r$ and $L_m$ directly in series with $C_r$):

$$
f_r = \frac{1}{2\pi\sqrt{L_r C_r}}, \qquad f_m = \frac{1}{2\pi\sqrt{(L_r + L_m) C_r}} = \frac{f_r}{\sqrt{1 + L_n}}, \qquad L_n \equiv \frac{L_m}{L_r}.
$$

Define the characteristic tank impedance $Z_r$, the dimensionless **loaded quality factor** $Q$, and the normalized switching frequency $F_x$:

$$
Z_r = \sqrt{\frac{L_r}{C_r}}, \qquad Q = \frac{Z_r}{R_{\mathrm{ac}}} = \frac{\sqrt{L_r / C_r}}{R_{\mathrm{ac}}}, \qquad F_x = \frac{f_{\mathrm{sw}}}{f_r}.
$$

Solving the linear AC voltage divider formed by series branch $j\omega_s L_r + 1 / (j\omega_s C_r)$ feeding parallel branch $j\omega_s L_m \parallel R_{\mathrm{ac}}$ yields the normalized LLC voltage conversion gain $M(F_x, Q, L_n) = 2 n V_{\mathrm{out}} / V_{\mathrm{bus}}$ (for a half-bridge; $n V_{\mathrm{out}} / V_{\mathrm{bus}}$ for a full-bridge):

$$
M(F_x, Q, L_n) = \frac{1}{\sqrt{\left(1 + \dfrac{1}{L_n} - \dfrac{1}{L_n F_x^2}\right)^2 + Q^2\left(F_x - \dfrac{1}{F_x}\right)^2}}.
$$

Inspect $M$ at exact series resonance $F_x = 1$ ($f_{\mathrm{sw}} = f_r$): BOTH parenthetical terms collapse identically to $1$ and $0$, yielding **$M(1, Q, L_n) = 1.000$ completely independent of load $Q$**! Above $f_r$ ($F_x > 1$), the tank steps voltage *down* ($M < 1$) strictly inside the inductive ZVS region. Between $f_m$ and $f_r$, the tank provides *boost* gain ($M > 1$) to ride through input bus brown-outs—provided $f_{\mathrm{sw}}$ remains strictly to the right (inductive side) of the load-dependent peak-gain frequency! Reducing $L_n = L_m / L_r$ raises available peak gain below $f_r$, yet forces higher triangular magnetizing current $I_{m,\mathrm{pk}} = n V_{\mathrm{out}} / (4 L_m f_r)$ to circulate continuously inside the primary MOSFETs and transformer winding even at light load.

### 3. Primary ZVS dead-time criterion and secondary ZCS

To achieve true primary **Zero-Voltage Switching**, the inductive tank current flowing at the instant the conducting MOSFET turns off must remain large enough—and maintain its lagging sign throughout dead time $t_d$—to completely swing the half-bridge switch node across the full bus voltage $V_{\mathrm{bus}}$ before the complementary MOSFET gate receives its turn-on pulse. At exact resonance $f_r$ (or light load), the output-reflected current passes through zero right at turn-off, leaving the **peak magnetizing current** $I_{m,\mathrm{pk}}$ alone to charge one MOSFET's $C_{\mathrm{oss}}$ while discharging the complementary MOSFET's $C_{\mathrm{oss}}$ (effective total half-bridge capacitance $C_{\mathrm{hb}} = 2 C_{\mathrm{oss}} + C_{\mathrm{stray}}$). Treating $I_{m,\mathrm{pk}}$ as approximately constant over brief dead time $t_d$ yields the required ZVS magnetizing-current threshold:

$$
I_{m,\mathrm{pk}}\,t_d \ge C_{\mathrm{hb}}\,V_{\mathrm{bus}} \implies I_{m,\mathrm{pk}} \ge \frac{2 C_{\mathrm{oss}}\,V_{\mathrm{bus}}}{t_d}.
$$

Meanwhile, at $f_{\mathrm{sw}} \le f_r$, secondary sinusoidal current reaches zero naturally before the half-cycle ends, so secondary diodes experience clean **Zero-Current Switching (ZCS)** turn-off with virtually zero reverse-recovery loss!

## Fully worked example

Design and audit a synthetic $400.0\ \mathrm{V}$ half-bridge LLC resonant stage across five quantitative design checks:

1. **Series resonant frequency $f_r$ ($L_r = 25.0\ \mu\mathrm{H}$, $C_r = 100.0\ \mathrm{nF}$):**
   $$
   f_r = \frac{1}{2\pi\sqrt{(25.0 \times 10^{-6})(100.0 \times 10^{-9})}} = \frac{1}{2\pi(1.5811 \times 10^{-6})} = 100.66\ \mathrm{kHz}.
   $$
   (Shrinking the tank to $L_r = 16.0\ \mu\mathrm{H}$, $C_r = 64.0\ \mathrm{nF}$ lifts series resonance to $f_r = 157.28\ \mathrm{kHz}$.)

2. **FHA primary-referred AC resistance $R_{\mathrm{ac}}$ ($n = 5.00$, $R_{\mathrm{load}} = 2.00\ \Omega$):**
   $$
   R_{\mathrm{ac}} = \frac{8}{\pi^2}(5.00)^2(2.00) = 0.81057 \times 50.0 = 40.53\ \Omega.
   $$

3. **Characteristic tank impedance $Z_r$ and loaded quality factor $Q$ ($L_r = 36.0\ \mu\mathrm{H}$, $C_r = 100.0\ \mathrm{nF}$, $R_{\mathrm{ac}} = 40.0\ \Omega$):**
   $$
   Z_r = \sqrt{\frac{36.0 \times 10^{-6}}{100.0 \times 10^{-9}}} = \sqrt{360.0} = 18.974\ \Omega, \qquad Q = \frac{18.974}{40.0} = 0.4743.
   $$
   Keeping full-load $Q \approx 0.35\text{–}0.55$ guarantees comfortable boost gain margin during line hold-up without forcing wide frequency swings.

4. **ZVS dead-time magnetizing current threshold ($V_{\mathrm{bus}} = 400.0\ \mathrm{V}$, $C_{\mathrm{hb}} = 1.20\ \mathrm{nF}$, $t_d = 0.200\ \mu\mathrm{s}$):**
   $$
   I_{m,\mathrm{pk}} \ge \frac{(1.20 \times 10^{-9})(400.0)}{0.200 \times 10^{-6}} = 2.40\ \mathrm{A}.
   $$
   If $I_{m,\mathrm{pk}}$ falls below $2.40\ \mathrm{A}$ (for example, if $L_m$ is made too large), the bridge node finishes dead time only partially discharged, causing incomplete ZVS and hard capacitive discharge heating!

5. **Lower magnetizing resonant frequency $f_m$ ($f_r = 120.0\ \mathrm{kHz}$, $L_n = 5.00$):**
   $$
   f_m = \frac{120.0}{\sqrt{1 + 5.00}} = \frac{120.0}{2.4495} = 48.99\ \mathrm{kHz}.
   $$

## Regimes and model breakdown

Three operational hazards constrain real LLC designs beyond the idealized FHA curves:
- **Capacitive-region catastrophic failure:** If an overload or start-up transient pulls switching frequency $f_{\mathrm{sw}}$ left of the loaded peak-gain frequency into the **capacitive region**, tank current leads bridge voltage and crosses zero *before* the conducting MOSFET turns off. The outgoing MOSFET's body diode therefore carries reverse current right at the instant the opposite MOSFET closes across $400\ \mathrm{V}$, unleashing massive silicon $Q_{rr}$ reverse-recovery shoot-through currents that frequently destroy half-bridge silicon MOSFETs in microseconds! Controllers enforce strict minimum-frequency clamps and soft-start frequency sweeps downward from $f_{\mathrm{start}} \gg f_r$.
- **FHA inaccuracy away from $f_r$:** When $f_{\mathrm{sw}} < f_r$, secondary current turns discontinuous during part of each half-cycle and strong third/fifth harmonics appear; FHA commonly underpredicts true peak boost gain by $10\%\text{–}20\%$, requiring time-domain mode equations or SPICE verification for worst-case brown-out sizing.
- **No-load burst mode and nonlinear $C_{\mathrm{oss}}(V_{DS})$:** Real superjunction MOSFET output capacitance spikes sharply at low $V_{DS}$, so ZVS verification must use time-equivalent charge capacitance $C_{o(tr)}$ rather than small-signal high-voltage $C_{\mathrm{oss}}$, and ultra-light-load regulation requires burst-mode skipping because parasitic transformer winding capacitance bends high-frequency gain upward.

All resonant tank derivations and worked figures in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, providing NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
