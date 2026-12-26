# Switched-Mode Volt-Second & Charge Balance, CCM/DCM Boundaries & Ripple Scaling

## Learning aims

Linear voltage regulators drop excess voltage across a series pass transistor operating continuously in its active region, wasting power $P_{\mathrm{diss}} = (V_{\mathrm{in}} - V_{\mathrm{out}}) I_{\mathrm{out}}$ directly as heat and capping efficiency below $V_{\mathrm{out}} / V_{\mathrm{in}}$. Stepping a $48.0\ \mathrm{V}$ robotic actuator bus down to $12.0\ \mathrm{V}$ linearly would throw away $75\%$ of the input power before the motor or logic rail ever sees a single watt. Switched-mode power converters shatter that thermal barrier by toggling semiconductor switches cleanly between low-resistance conduction and blocking states while shuttling energy through reactive inductors and capacitors that theoretically dissipate zero average power.

Whereas introductory electrical-power modules survey average conversion ratios from a black-box systems viewpoint, circuit-level power engineering starts inside the switching waveform itself: exact inductor volt-second balance, capacitor amp-second charge balance, peak-to-peak inductor current ripple $\Delta I_L$, output capacitor charge-integral versus ESR voltage ripple, the Continuous-to-Discontinuous Conduction Mode (CCM/DCM) transition boundary $I_{\mathrm{crit}}$, asynchronous DCM voltage jump, synchronous forced-CCM operation, and inductor DC-resistance gain collapse in high-ratio boost converters. Mastering these waveform-level conservation laws establishes the quantitative foundation for isolated topologies, resonant converters, magnetic core sizing, semiconductor loss accounting, and small-signal loop compensation throughout the rest of this course.

## Periodic steady state and reactive energy buffering

Consider a switched-mode DC–DC converter driven by a fixed switching period $T_s = 1 / f_{\mathrm{sw}}$ with active switch conduction interval $D T_s$ and complementary interval $D' T_s \equiv (1 - D) T_s$, where duty ratio $D \in (0, 1)$. Inside every practical power stage, an inductor $L$ opposes abrupt changes in current via $v_L(t) = L\,di_L / dt$, while a filter capacitor $C$ opposes abrupt changes in voltage via $i_C(t) = C\,dv_C / dt$. When the converter has settled into **periodic steady state**, every state variable returns to its exact starting value at the end of every cycle: $i_L(t + T_s) = i_L(t)$ and $v_C(t + T_s) = v_C(t)$.

Integrating both reactive constitutive equations over one complete period $T_s$ yields the two universal steady-state conservation laws of switched-mode power conversion:

$$
\langle v_L \rangle_{T_s} = \frac{1}{T_s} \int_0^{T_s} v_L(t)\,dt = \frac{L}{T_s}\bigl[i_L(T_s) - i_L(0)\bigr] = 0,
$$

$$
\langle i_C \rangle_{T_s} = \frac{1}{T_s} \int_0^{T_s} i_C(t)\,dt = \frac{C}{T_s}\bigl[v_C(T_s) - v_C(0)\bigr] = 0.
$$

The first identity is **inductor volt-second balance**: positive volt-seconds applied across the inductor during the switch-on interval must equal negative volt-seconds applied during the off-interval, otherwise average inductor current ramps cycle after cycle until the magnetic core saturates and the switch fails. The second identity is **capacitor amp-second (charge) balance**: net charge delivered to the output capacitor during one cycle must equal zero, otherwise output voltage drifts monotonically. Under the **small-ripple approximation**—where output voltage ripple $\Delta V_{\mathrm{out}} \ll V_{\mathrm{out}}$ so piecewise inductor voltages stay nearly constant over each sub-interval—these two integrals immediately produce exact closed-form conversion ratios, ripple amplitudes, and boundary conditions for every non-isolated topology.

## Derivation: CCM conversion ratios, ripple scaling, DCM voltage law, and boost DCR collapse

Apply volt-second balance and charge balance systematically across the three canonical two-switch converters (buck, boost, and inverting buck-boost):

### 1. CCM buck converter and capacitive versus ESR output ripple

In an ideal lossless CCM buck stage, the switch connects the left node of inductor $L$ to $V_{\mathrm{in}}$ for duration $D T_s$ (so $v_L = V_{\mathrm{in}} - V_{\mathrm{out}}$) and the freewheeling diode or low-side synchronous MOSFET clamps it to ground for duration $(1 - D) T_s$ (so $v_L = -V_{\mathrm{out}}$). Enforcing volt-second balance gives:

$$
(V_{\mathrm{in}} - V_{\mathrm{out}}) D T_s - V_{\mathrm{out}} (1 - D) T_s = 0 \implies D = \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}}.
$$

Because $v_L = -V_{\mathrm{out}}$ during $(1 - D) T_s$, the peak-to-peak triangular inductor ripple current $\Delta I_L$ scales inversely with both $L$ and $f_{\mathrm{sw}}$:

$$
\Delta I_L = \frac{(V_{\mathrm{in}} - V_{\mathrm{out}})\,D}{L f_{\mathrm{sw}}} = \frac{V_{\mathrm{out}}(1 - D)}{L f_{\mathrm{sw}}}.
$$

At fixed $V_{\mathrm{in}}$ and $V_{\mathrm{out}}$, doubling switching frequency $f_{\mathrm{sw}}$ cuts $\Delta I_L$ strictly in half. Notice also that for a buck converter, the inductor feeds the output node continuously, so capacitor charge balance forces average inductor current $\langle i_L \rangle = I_{\mathrm{out}}$, and the capacitor absorbs purely the zero-mean AC triangular ripple component $i_C(t) = i_L(t) - I_{\mathrm{out}}$. Over the positive half-cycle of $i_C(t)$ (duration $T_s / 2$, peak amplitude $\Delta I_L / 2$), the total charge packet $\Delta Q_C$ entering the capacitor is the area of one triangle:

$$
\Delta Q_C = \frac{1}{2}\left(\frac{T_s}{2}\right)\left(\frac{\Delta I_L}{2}\right) = \frac{\Delta I_L}{8 f_{\mathrm{sw}}} \implies \Delta V_C = \frac{\Delta Q_C}{C} = \frac{\Delta I_L}{8 f_{\mathrm{sw}} C} = \frac{V_{\mathrm{out}}(1 - D)}{8 L C f_{\mathrm{sw}}^2}.
$$

Pure capacitive buck ripple therefore falls **quadratically** with switching frequency ($1 / f_{\mathrm{sw}}^2$). Real electrolytic or polymer capacitors, however, carry non-negligible equivalent series resistance $R_{\mathrm{esr}}$ in series with $C$, contributing an in-phase ohmic ripple $\Delta V_{\mathrm{esr}} = \Delta I_L R_{\mathrm{esr}}$ that falls only as $1 / f_{\mathrm{sw}}$ and often dominates $\Delta V_C$ unless low-ESR multilayer ceramic capacitors (MLCCs) are paralleled.

### 2. CCM boost, inverting buck-boost, and boost DCR gain collapse

In an ideal CCM boost converter, $v_L = V_{\mathrm{in}}$ during $D T_s$ and $v_L = V_{\mathrm{in}} - V_{\mathrm{out}}$ during $(1 - D) T_s$, yielding:

$$
V_{\mathrm{in}} D + (V_{\mathrm{in}} - V_{\mathrm{out}})(1 - D) = 0 \implies \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}} = \frac{1}{1 - D}, \qquad D = 1 - \frac{V_{\mathrm{in}}}{V_{\mathrm{out}}}.
$$

In an ideal CCM inverting buck-boost converter, $v_L = V_{\mathrm{in}}$ during $D T_s$ and $v_L = V_{\mathrm{out}} = -|V_{\mathrm{out}}|$ during $(1 - D) T_s$, giving:

$$
V_{\mathrm{in}} D - |V_{\mathrm{out}}|(1 - D) = 0 \implies \frac{|V_{\mathrm{out}}|}{V_{\mathrm{in}}} = \frac{D}{1 - D}.
$$

Unlike the ideal formula $1 / (1 - D) \to \infty$ as $D \to 1$, every physical boost inductor carries nonzero DC winding resistance $R_L$. Including voltage drop $I_L R_L$ inside volt-second balance while applying capacitor charge balance $(1 - D) I_L = I_{\mathrm{out}} = V_{\mathrm{out}} / R_{\mathrm{load}}$ yields the exact parasitic conversion ratio:

$$
V_{\mathrm{in}} - I_L R_L - (1 - D) V_{\mathrm{out}} = 0 \implies \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}} = \frac{1}{1 - D}\cdot\frac{1}{1 + \dfrac{R_L}{(1 - D)^2 R_{\mathrm{load}}}}.
$$

Because average inductor current climbs as $I_{\mathrm{out}} / (1 - D)$, winding conduction loss $I_L^2 R_L$ surges as $1 / (1 - D)^2$. Even a tiny $R_L / R_{\mathrm{load}} = 0.02$ ratio caps real boost gain near $3.5\times$ around $D \approx 0.86$ and drives $V_{\mathrm{out}}$ back down toward zero as $D \to 1$, explaining why step-up ratios above $4\text{–}5\times$ demand transformer-isolated topologies (Lesson 2).

### 3. CCM/DCM boundary and asynchronous buck DCM voltage law

In an **asynchronous** (diode-rectified) buck converter, the freewheeling diode blocks reverse inductor current ($i_L(t) \ge 0$). The valley of the triangular current waveform sits at $I_{\min} = I_{\mathrm{out}} - \Delta I_L / 2$. Whenever load current drops below the critical boundary current:

$$
I_{\mathrm{crit}} = \frac{\Delta I_L}{2} = \frac{V_{\mathrm{out}}(1 - D)}{2 L f_{\mathrm{sw}}},
$$

inductor current reaches zero after a shortened off-conduction fraction $D_2 < 1 - D$ and stays flat at zero for dead interval $D_3 = 1 - D - D_2 > 0$—entering **Discontinuous Conduction Mode (DCM)**. During $D_3 T_s$, inductor voltage is identically zero, so volt-second balance now spans only $D$ and $D_2$:

$$
(V_{\mathrm{in}} - V_{\mathrm{out}}) D = V_{\mathrm{out}} D_2 \implies D_2 = D\,\frac{V_{\mathrm{in}} - V_{\mathrm{out}}}{V_{\mathrm{out}}}.
$$

Integrating the triangular pulse of peak current $I_{\mathrm{pk}} = (V_{\mathrm{in}} - V_{\mathrm{out}}) D / (L f_{\mathrm{sw}})$ over total conduction window $(D + D_2) T_s = D (V_{\mathrm{in}} / V_{\mathrm{out}}) T_s$ and equating to $I_{\mathrm{load}}$ yields a closed-form DCM output voltage expression at fixed $D$ and $I_{\mathrm{load}}$:

$$
I_{\mathrm{load}} = \frac{1}{2} I_{\mathrm{pk}}(D + D_2) = \frac{D^2 V_{\mathrm{in}}(V_{\mathrm{in}} - V_{\mathrm{out}})}{2 L f_{\mathrm{sw}} V_{\mathrm{out}}} \implies V_{\mathrm{out}} = \frac{V_{\mathrm{in}}}{1 + \dfrac{2 L f_{\mathrm{sw}} I_{\mathrm{load}}}{D^2 V_{\mathrm{in}}}}.
$$

Inspect that result carefully: as $I_{\mathrm{load}} \to 0$ at fixed duty $D$, $V_{\mathrm{out}}$ climbs all the way up toward $V_{\mathrm{in}}$! In contrast, a **synchronous** buck stage replacing the diode with a continuously driven low-side MOSFET permits negative inductor current during light load (forced CCM), preserving $V_{\mathrm{out}} = D V_{\mathrm{in}}$ cleanly down to zero load at the expense of circulating ripple losses.

## Fully worked example

Evaluate five coupled non-isolated converter design checks matching our Module 1 practice bank and Lesson 13 virtual lab:

1. **Nominal CCM buck inductor ripple and frequency scaling ($V_{\mathrm{in}} = 48.0\ \mathrm{V} \to V_{\mathrm{out}} = 12.0\ \mathrm{V}$, $L = 45.0\ \mu\mathrm{H}$):**
   Duty ratio is $D = 12.0 / 48.0 = 0.250$. At $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$:
   $$
   \Delta I_L = \frac{12.0(1 - 0.250)}{(45.0 \times 10^{-6})(100{,}000)} = \frac{9.00}{4.50} = 2.000\ \mathrm{A}.
   $$
   Sweeping frequency across $50.0$, $100.0$, and $200.0\ \mathrm{kHz}$ traces exact inverse scaling: $\Delta I_L = 4.000\ \mathrm{A}$, $2.000\ \mathrm{A}$, and $1.000\ \mathrm{A}$. (For a $36.0\ \mathrm{V} \to 12.0\ \mathrm{V}$ buck with $L = 32.0\ \mu\mathrm{H}$ at $100.0\ \mathrm{kHz}$, $D = 1/3$ gives $\Delta I_L = 12.0(2/3) / 3.20 = 2.500\ \mathrm{A}$.)

2. **Lossless ceramic output capacitor voltage ripple:**
   With $\Delta I_L = 2.000\ \mathrm{A}$, $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$, and $C = 50.0\ \mu\mathrm{F}$:
   $$
   \Delta V_C = \frac{2.000}{8(100{,}000)(50.0 \times 10^{-6})} = \frac{2.000}{40.0} = 0.0500\ \mathrm{V} = 50.0\ \mathrm{mV}.
   $$

3. **CCM boost step-up duty ratio ($12.0\ \mathrm{V} \to 48.0\ \mathrm{V}$):**
   $$
   D = 1 - \frac{12.0}{48.0} = 0.750 = 75.0\%.
   $$
   Notice that average inductor current is $I_L = I_{\mathrm{out}} / (1 - D) = 4 I_{\mathrm{out}}$, so even a $10\ \mathrm{A}$ output draws $40\ \mathrm{A}$ continuously through the input inductor!

4. **Asynchronous CCM/DCM boundary current ($48.0\ \mathrm{V} \to 18.0\ \mathrm{V}$, $f_{\mathrm{sw}} = 125.0\ \mathrm{kHz}$, $L = 36.0\ \mu\mathrm{H}$):**
   Duty is $D = 18.0 / 48.0 = 0.375$, giving $\Delta I_L = 18.0(0.625) / (36.0 \times 10^{-6} \times 125{,}000) = 11.25 / 4.50 = 2.500\ \mathrm{A}$ and critical boundary current:
   $$
   I_{\mathrm{crit}} = \frac{\Delta I_L}{2} = 1.250\ \mathrm{A}.
   $$

5. **Inverting CCM buck-boost magnitude ($V_{\mathrm{in}} = 24.0\ \mathrm{V}$, $D = 0.600$):**
   $$
   |V_{\mathrm{out}}| = 24.0\left(\frac{0.600}{1 - 0.600}\right) = 36.0\ \mathrm{V}.
   $$

## Regimes and model breakdown

Four practical boundaries constrain the ideal small-ripple equations derived above:
- **Large-ripple breakdown:** When capacitor value $C$ is small or $R_{\mathrm{esr}}$ is large, output voltage varies significantly within one cycle, invalidating the piecewise-constant inductor voltage assumption and distorting the triangular current waveform.
- **Discontinuous mode dynamics:** Crossing from CCM into DCM makes DC conversion gain load-dependent and dramatically alters the small-signal transfer function (collapsing the second-order LC pole into a first-order plant, analyzed in Lesson 9).
- **Semiconductor drops and dead-time shifts:** Finite MOSFET $R_{DS(\text{on})}$, diode forward drop $V_f$, and dead-time intervals shift real duty ratios upward from ideal $V_{\mathrm{out}} / V_{\mathrm{in}}$ and introduce light-load efficiency penalties unless pulse-skipping or diode emulation is enabled.
- **Non-isolated safety ceiling:** Non-isolated buck/boost stages share a direct galvanic ground path between input and output and are unsuitable whenever high step-down ratios or mains galvanic isolation are required.

All converter equations, parameters, and worked numbers in this course are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
