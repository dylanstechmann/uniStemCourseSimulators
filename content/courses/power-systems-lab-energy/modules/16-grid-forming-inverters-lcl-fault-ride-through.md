# Grid-Forming and Grid-Following Inverters, LCL Resonance Damping, and Fault-Ride-Through Screening

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.4.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims; fault-ride-through discussion is awareness and evidence-logic analysis only and makes no grid-code compliance or interconnection approval claim.

## 1. Two Inverter Control Paradigms in Modern Microgrids

Power-electronic resources must perform two fundamentally different grid roles. A **grid-following (GFL)** inverter measures an existing grid voltage and angle with a phase-locked loop (PLL) and injects controlled active and reactive current references, behaving like a current source that cannot establish a grid on its own. A **grid-forming (GFM)** inverter synthesizes an internal voltage vector and frequency autonomously, allowing black-start, islanded operation, and voltage support without an external angle reference. Both are physically built from the same semiconductor bridge and output filter, but their control loops, short-circuit behavior, and stability sensitivities differ sharply. This reading compares the control-loop roles, derives the LCL filter resonance and passive damping relations, and lays out bounded fault-ride-through screening evidence logic without asserting compliance with any interconnection standard.

## 2. First-Principles Derivation

### 2.1 Control-Loop Roles: GFL Versus GFM

A typical GFL controller cascades four functions: (i) a synchronous-reference-frame PLL that estimates the grid angle $\hat{\theta}$ from the measured point-of-common-coupling (PCC) voltage; (ii) an outer power or DC-link regulator that produces current commands $i_d^*, i_q^*$; (iii) inner PI current loops that regulate $i_d, i_q$ through the filter inductance using decoupling feedforward; and (iv) PWM modulation. Its angle is a measurement, not an intrinsic state, so its fault behavior is dominated by the current ceiling and PLL disturbance rejection.

A typical GFM controller replaces the PLL angle source with an outer voltage-angle loop, such as $P\text{--}f$ and $Q\text{--}V$ droop or a virtual synchronous machine (VSM) swing equation, which synthesizes an internal EMF magnitude and angle $E\angle\delta$ behind a virtual or filter reactance. An inner voltage loop and current loop then drive the bridge to track that internal voltage, optionally with virtual output impedance for current sharing. During a severe voltage dip, practical GFM units may enter current-limiting mode and temporarily behave more like a constrained current source, so the screening question is not merely "GFM or GFL" but which loop saturates first, for how long, and what voltage or angle evidence recovers afterward.

### 2.2 LCL Filter Resonance and Passive Damping Trade-Off

A three-phase inverter output filter with inverter-side inductance $L_1$, grid-side inductance $L_2$, and shunt filter capacitance $C_f$ forms a third-order $LCL$ network. The series combination of $L_1$ and $L_2$ feeding $C_f$ produces an undamped resonant angular frequency obtained by setting the capacitor admittance equal to the inverse inductive impedance of the parallel combination:

$$L_{\text{eq}} = \frac{L_1 L_2}{L_1 + L_2}, \qquad \omega_{\text{res}} = \sqrt{\frac{L_1 + L_2}{L_1 L_2 C_f}} = \frac{1}{\sqrt{L_{\text{eq}} C_f}}, \qquad f_{\text{res}} = \frac{\omega_{\text{res}}}{2\pi}.$$

The characteristic impedance of the resonant tank is $Z_0 = \sqrt{L_{\text{eq}}/C_f}$. Adding a passive resistor $R_d$ in series with $C_f$ damps the resonance; a common bounded design rule places the damping resistance at roughly one third of the characteristic impedance:

$$R_d \approx \frac{Z_0}{3} = \frac{1}{3\omega_{\text{res}} C_f}.$$

Passive damping is simple and robust, but every fundamental and harmonic current flowing through the capacitor branch dissipates power in $R_d$. Under the synthetic screening assumption that an RMS current $I_{\text{rms}}$ circulates through one damping resistor per phase, the three-phase damping loss is

$$P_d = 3 I_{\text{rms}}^2 R_d.$$

The design trade-off is explicit: larger $R_d$ lowers the resonant peak and improves passivity margins against grid-impedance variation and digital control delay, but increases continuous loss and reduces efficiency. Too small an $R_d$ leaves a high-$Q$ resonance that can be excited by switching harmonics, grid background distortion, or control-loop delay, while active damping schemes attempt to suppress the peak through virtual impedance or capacitor-current feedback but depend on accurate delay and parameter models.

### 2.3 Fault-Ride-Through Screening Evidence Logic

Fault-ride-through (FRT) screening asks whether a synthetic inverter model can ride through a bounded voltage disturbance while remaining within current and energy limits and while providing evidence sufficient to reason about recovery. The screening is an awareness and analysis exercise, not a compliance determination. Three arithmetic quantities structure the reasoning:

$$d = \frac{V_{\text{nom}} - V_{\text{PCC}}}{V_{\text{nom}}} \times 100\%, \qquad I_{\max} = k_{\text{ceil}}\,I_{\text{rated}}, \qquad I_{q,\max} = \sqrt{\max\!\left(0,\, I_{\max}^2 - I_p^2\right)}.$$

Here $d$ is the percentage PCC voltage dip depth, $I_{\text{rated}} = S_{\text{rated}}/(\sqrt{3}V_{\text{LL,rated}})$, $k_{\text{ceil}}$ is the synthetic overcurrent ceiling in per unit (typically near $1.1\text{–}1.5\text{ pu}$ for semiconductor-limited bridges), and $I_{q,\max}$ is the remaining reactive-current headroom after an active-current demand $I_p$. Valid FRT evidence logic requires a coherent record: pre-fault active and reactive power, voltage dip depth and duration, measured current ceiling and saturation interval, positive/negative/zero-sequence voltage components, reactive-versus-active current priority, whether a GFM unit entered current-limit mode, protection coordination status, and post-fault recovery trajectory. A conclusion of "rides through" is unsupported if the record omits the current ceiling, the voltage measurement point, or the duration of saturation, even when a single terminal voltage trace looks acceptable.

## 3. Quantitative Scaling & Regime Comparison

| Inverter / Filter Regime | Control Role | Angle Reference | Fault Current Behavior | Key Screening Evidence |
| --- | --- | --- | --- | --- |
| Grid-following (PLL, current control) | Current source tracking grid | Measured PCC angle | Clamped near $k_{\text{ceil}}I_{\text{rated}}$ | PLL angle error, current ceiling, dip depth and duration |
| Grid-forming droop / VSM | Autonomous voltage source | Internal droop or swing state | Voltage-source until current limit engages | Current-limit entry/exit, internal angle, PCC voltage recovery |
| Undamped $LCL$ resonance | Filter plant | Not applicable | Resonance peak amplifies harmonics | Ringing frequency near $f_{\text{res}}$, low damping margin |
| Passively damped $LCL$ | Filter plant with $R_d$ | Not applicable | Resonance reduced, extra loss | Damping loss $P_d$, resonant peak, thermal margin |
| Current-limited GFM during deep dip | Hybrid voltage/current source | Internal angle plus limiter | Saturated current, reduced voltage support | Saturation interval and mode transition record |

## 4. Worked Example: LCL Damping and FRT Current Budget (`SynthInv-17`)

Consider a synthetic three-phase inverter `SynthInv-17` with $L_1 = 2.0\text{ mH}$, $L_2 = 1.0\text{ mH}$, and $C_f = 12.0\ \mu\text{F}$, rated $S_{\text{rated}} = 250\text{ kVA}$ at $V_{\text{LL,rated}} = 480.0\text{ V}$, and a synthetic current ceiling $k_{\text{ceil}} = 1.20\text{ pu}$.

1. **LCL resonance and characteristic impedance:**
   $$L_{\text{eq}} = \frac{(2.0\times10^{-3})(1.0\times10^{-3})}{2.0\times10^{-3} + 1.0\times10^{-3}} = 0.6667\text{ mH},$$
   $$\omega_{\text{res}} = \sqrt{\frac{3.0\times10^{-3}}{(2.0\times10^{-3})(1.0\times10^{-3})(12.0\times10^{-6})}} = 11180\text{ rad/s}, \qquad f_{\text{res}} = \frac{11180}{2\pi} = 1779\text{ Hz}.$$
   The characteristic impedance is $Z_0 = \sqrt{0.6667\times10^{-3}/(12.0\times10^{-6})} = 7.454\ \Omega$, giving passive damping resistor
   $$R_d = \frac{Z_0}{3} = \frac{7.454}{3} = 2.485\ \Omega.$$
2. **Damping loss trade-off:** With synthetic RMS current $I_{\text{rms}} = 40.0\text{ A}$ in each damping resistor,
   $$P_d = 3(40.0)^2(2.485) = 11.93\text{ kW},$$
   a material efficiency penalty that must be traded against resonance suppression.
3. **FRT current ceiling and reactive headroom:** The rated line current is
   $$I_{\text{rated}} = \frac{250000}{\sqrt{3}\times480.0} = 300.7\text{ A}, \qquad I_{\max} = 1.20\times300.7 = 360.8\text{ A}.$$
   If the synthetic fault-period active-current demand is $I_p = 120.0\text{ A}$, the reactive-current headroom is
   $$I_{q,\max} = \sqrt{360.8^2 - 120.0^2} = 340.3\text{ A}.$$
   A screening record reporting only the 340.3 A reactive capability without the PCC dip depth, duration, saturation interval, and GFM/GFL mode is incomplete evidence for a ride-through conclusion.

## 5. Model Breakdown & Engineering Confounders

- **Component tolerances and grid impedance:** Filter inductances and capacitors vary with temperature, current, and manufacturing tolerance, and the effective grid-side inductance changes with network configuration. A nominal $f_{\text{res}}$ can shift close to a switching sideband or low-order harmonic under real conditions.
- **Digital control delay and sampling:** PWM computation and sample-and-hold delays add phase lag that erodes stability margins near $f_{\text{res}}$, so a passive $R_d$ chosen only from the undamped tank may still be insufficient without accounting for delay.
- **Non-passive loads and negative-sequence coupling:** Constant-power loads and unbalanced faults introduce negative-sequence dynamics and coupled sequence behavior that simple positive-sequence $LCL$ and FRT screens do not represent.
- **GFM current-limit mode transitions:** When a current limiter engages, a GFM inverter temporarily loses ideal voltage-source behavior and may exhibit angle drift, wind-up, or slow voltage recovery; the screening evidence must capture the transition rather than treating the unit as continuously ideal.
- **Synthetic evidence versus compliance testing:** Laboratory ride-through certification involves calibrated power amplifiers, grid simulators, protection coordination tests, and standard-specific envelopes. Synthetic screens in this course cannot establish grid-code compliance, interconnection approval, or protection settings.

All filter parameters, power ratings, current ceilings, and screening bounds are synthetic teaching values; this reading provides awareness and analysis only with no grid-code compliance claim, interconnection approval, equipment tuning recipe, or energized testing procedure.
