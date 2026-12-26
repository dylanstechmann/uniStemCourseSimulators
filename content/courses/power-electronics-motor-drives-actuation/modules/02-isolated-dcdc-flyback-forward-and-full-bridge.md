# Isolated DC–DC Topologies: Flyback Coupled Inductors, Forward Reset & Full-Bridge Phase Shift

## Learning aims

Non-isolated buck, boost, and buck-boost stages hit two hard physical walls as power levels and conversion ratios grow. First, extreme voltage ratios—such as converting a $400\ \mathrm{V}$ DC link down to $12\ \mathrm{V}$ ($D = 0.03$)—force nanosecond switch pulses with brutal peak-to-average current ratios and severe switching losses. Second, breaking ground loops in multi-rail instrumentation or providing galvanic isolation between control electronics and high-voltage power buses requires magnetic coupling with no direct copper path between primary and secondary grounds.

Introducing a high-frequency magnetic transformer with primary-to-secondary turns ratio $n = N_p / N_s$ solves both problems simultaneously while unlocking three distinct topological families: the **flyback converter** (a transformer-isolated buck-boost whose magnetic core actually acts as a gapped energy-storing coupled inductor), the **forward converter** (a transformer-isolated buck requiring explicit per-cycle core flux reset), and the **phase-shifted full-bridge (PSFB)** converter (driving symmetric bipolar flux across all four quadrants of the core $B$–$H$ loop with natural Zero-Voltage Switching opportunities). This module derives exact volt-second transfer functions, off-state semiconductor voltage stresses, DCM flyback energy packets, forward tertiary-reset duty ceilings, and PSFB conversion ratios while distinguishing coupled-inductor energy storage from true transformer action.

## Coupled inductors versus true transformers in isolated power stages

A classic misconception in early circuit analysis treats every four-terminal wound core inside a power supply as an ideal instantaneous transformer. Physically, an isolated converter's magnetic component plays one of two fundamentally different roles determined solely by winding dot polarity and secondary rectifier conduction timing:

- **Coupled inductor (flyback topology):** Primary and secondary windings are wound with opposing dot polarities relative to the switch and secondary diode. When the primary MOSFET turns ON, primary current ramps upward inside magnetizing inductance $L_m$, while the induced secondary voltage reverse-biases the output diode—so **zero power flows to the load during the on-interval** and $100\%$ of the energy packet is stored temporarily inside a calibrated core air gap! When the primary MOSFET turns OFF, magnetizing flux collapses, reversing winding polarities so the secondary diode conducts and dumps stored energy into the output capacitor. Because the core must store full cycle energy $\frac{1}{2} L_m I_{\mathrm{pk}}^2$, a flyback magnetic component MUST be gapped like an inductor.
- **True power transformer (forward and full-bridge topologies):** Primary and secondary dots align so that when primary switches apply voltage $V_{\mathrm{in}}$, the forward secondary rectifier conducts immediately and transfers power straight through the core into a separate downstream output filter inductor $L_{\mathrm{out}}$. Ideally, primary and secondary ampere-turns cancel ($N_p i_p \approx N_s i_s$), keeping net core magnetizing current $i_m$ tiny and eliminating any need to store load energy inside the transformer core.

## Derivation: flyback, forward reset, and full-bridge phase-shift equations

### 1. Isolated flyback converter (CCM and DCM)

Represent the flyback coupled inductor as a primary magnetizing inductance $L_m$ in parallel with an ideal $n : 1$ ($n = N_p / N_s$) transformer. During primary MOSFET conduction ($0 < t < D T_s$), the secondary diode blocks and magnetizing inductance sees $v_{Lm} = +V_{\mathrm{in}}$. During MOSFET turn-off ($D T_s < t < T_s$) in CCM, secondary voltage $V_{\mathrm{out}}$ reflects back across the primary winding with opposite polarity, clamping $v_{Lm} = -n V_{\mathrm{out}}$. Enforcing magnetizing volt-second balance yields:

$$
V_{\mathrm{in}} D T_s - n V_{\mathrm{out}} (1 - D) T_s = 0 \implies \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}} = \frac{1}{n}\,\frac{D}{1 - D}, \qquad D = \frac{n V_{\mathrm{out}}}{V_{\mathrm{in}} + n V_{\mathrm{out}}}.
$$

Choosing turns ratio $n$ lets the designer place steady-state duty ratio comfortably near $D \approx 0.40\text{–}0.50$ regardless of the overall step-down ratio! During the off-interval, the reflected secondary voltage $n V_{\mathrm{out}}$ sits directly in series with $V_{\mathrm{in}}$ across the open primary MOSFET, setting its ideal flat-top off-state drain-to-source voltage stress:

$$
V_{DS,\mathrm{off}} = V_{\mathrm{in}} + n V_{\mathrm{out}}.
$$

Real windings, however, never couple $100\%$ of their magnetic flux; a small fraction remains as primary **leakage inductance** $L_{\mathrm{lk}}$ (typically $1\%\text{–}3\%$ of $L_m$). When the MOSFET opens at peak current $I_{\mathrm{pk}}$, the uncoupled leakage energy $\frac{1}{2} L_{\mathrm{lk}} I_{\mathrm{pk}}^2$ cannot transfer to the secondary winding and resonates sharply with switch-node capacitance $C_{\mathrm{oss}}$, driving a destructive drain voltage spike well above $V_{\mathrm{in}} + n V_{\mathrm{out}}$ unless clamped by an RCD snubber or TVS network (derived quantitatively in Lesson 5).

In **Discontinuous Conduction Mode (DCM)**—widely favored in low-to-medium-power flybacks because secondary diode current drops naturally to zero before the next primary turn-on, eliminating diode reverse-recovery loss and pulling the RHP zero to higher frequency—the core empties completely every cycle. Each switching period stores energy packet $E_{\mathrm{cyc}} = \frac{1}{2} L_m I_{\mathrm{pk}}^2$ and delivers it completely to the output, fixing ideal average transferred power directly from $L_m$, $I_{\mathrm{pk}}$, and $f_{\mathrm{sw}}$:

$$
P_{\mathrm{DCM}} = E_{\mathrm{cyc}}\,f_{\mathrm{sw}} = \frac{1}{2}\,L_m\,I_{\mathrm{pk}}^2\,f_{\mathrm{sw}}.
$$

### 2. Single-switch forward converter and tertiary core-reset ceiling

In a single-switch forward converter, turning the primary switch ON applies $+V_{\mathrm{in}}$ across primary winding $N_p$ for $D T_s$, transferring $V_{\mathrm{in}} / n$ across the secondary forward diode into a buck-like $L_{\mathrm{out}}$–$C_{\mathrm{out}}$ filter. Because the primary switch applies strictly positive voltage pulses, magnetizing current $i_m$ ramps up from zero to $V_{\mathrm{in}} D T_s / L_m$ during every ON-interval. Without a negative volt-second reset mechanism during OFF-time, core flux walks upward every single cycle until the ferrite saturates catastrophically.

Adding a **tertiary demagnetizing winding** with $N_r$ turns (wound with opposite dot polarity and a reset diode returning magnetizing energy to the input rail $V_{\mathrm{in}}$) clamps the tertiary winding to $V_{\mathrm{in}}$ during demagnetization time $D_r T_s$, reflecting reverse voltage $-V_{\mathrm{in}} (N_p / N_r)$ across the primary winding! Enforcing zero net flux change per cycle ($V_{\mathrm{in}} D = V_{\mathrm{in}} (N_p / N_r) D_r$) requires:

$$
D_r = \frac{N_r}{N_p}\,D, \qquad D + D_r \le 1 \implies D_{\max} = \frac{1}{1 + N_r / N_p}.
$$

Simultaneously, during the reset interval, the primary switch must block both $V_{\mathrm{in}}$ and the reflected reset voltage:

$$
V_{DS,\mathrm{max}} = V_{\mathrm{in}}\left(1 + \frac{N_p}{N_r}\right).
$$

Observe the rigid design trade-off: choosing $N_r = N_p$ limits $D_{\max} = 50\%$ with $2 V_{\mathrm{in}}$ switch stress; reducing $N_r / N_p$ to $0.60$ expands $D_{\max}$ up to $62.5\%$ yet raises primary switch voltage stress to $2.67 V_{\mathrm{in}}$! Two-switch forward stages avoid tertiary windings by clamping primary voltage directly to $V_{\mathrm{in}}$ with two recovery diodes (capping $D_{\max} = 50\%$ with $1 V_{\mathrm{in}}$ switch stress), while active-clamp forward converters reset the core smoothly with a small resonant clamp capacitor and auxiliary MOSFET.

### 3. Phase-shifted full-bridge (PSFB) converter

Above roughly $300\text{–}500\ \mathrm{W}$, single-ended unipolar topologies waste half the magnetic core's usable flux swing (operating only in Quadrant I from $0$ to $+B_{\max}$). A **full-bridge** converter deploys four MOSFETs arranged in two half-bridge legs (leading leg and lagging leg) that apply symmetric $+V_{\mathrm{in}}$, $0$, and $-V_{\mathrm{in}}$ pulses across primary winding $N_p$, sweeping core flux symmetrically from $-B_{\max}$ to $+B_{\max}$ (doubling usable flux excursion $\Delta B = 2 B_{\max}$ and halving core area at fixed frequency!).

Rather than varying pulse width by shutting off all switches simultaneously, a **phase-shifted full-bridge (PSFB)** drives both half-bridge legs at nearly $50\%$ duty cycle and shifts their relative phase angle $\phi$ ($0 \le \phi \le \pi$) to create an effective power-transfer overlap duty $D_{\mathrm{eff}} \in (0, 1)$ per half-cycle (two power pulses per switching period, doubling output-filter ripple frequency to $2 f_{\mathrm{sw}}$!). Neglecting duty-cycle loss from primary leakage current reversal, full-wave secondary rectification feeds the buck output filter with ideal steady-state output voltage:

$$
V_{\mathrm{out}} = D_{\mathrm{eff}}\,\frac{V_{\mathrm{in}}}{n}, \qquad n = \frac{N_p}{N_s}.
$$

Even better, during the zero-voltage freewheeling intervals between phase-shifted transitions, circulating primary current stored in transformer leakage inductance $L_{\mathrm{lk}}$ (plus reflected output inductor current on the leading leg) naturally charges and discharges the bridge MOSFET output capacitances $C_{\mathrm{oss}}$, enabling soft **Zero-Voltage Switching (ZVS)** without extra resonant components across medium-to-heavy loads!

## Fully worked example

Reconcile five isolated topology calculations spanning flyback, forward, and PSFB stages:

1. **CCM flyback duty ratio ($V_{\mathrm{in}} = 48.0\ \mathrm{V}$, $V_{\mathrm{out}} = 12.0\ \mathrm{V}$, $n = 4.00$):**
   $$
   D = \frac{n V_{\mathrm{out}}}{V_{\mathrm{in}} + n V_{\mathrm{out}}} = \frac{4.00(12.0)}{48.0 + 4.00(12.0)} = \frac{48.0}{96.0} = 0.500 = 50.0\%.
   $$
   If instead $V_{\mathrm{out}} = 16.0\ \mathrm{V}$ and $n = 2.00$, reflected voltage drops to $32.0\ \mathrm{V}$, reducing duty ratio to $D = 32.0 / (48.0 + 32.0) = 40.0\%$.

2. **Flyback primary MOSFET flat-top off-state voltage ($V_{\mathrm{in}} = 48.0\ \mathrm{V}$, $V_{\mathrm{out}} = 15.0\ \mathrm{V}$, $n = 3.00$):**
   $$
   V_{DS,\mathrm{off}} = 48.0 + (3.00)(15.0) = 93.0\ \mathrm{V}.
   $$
   Accounting for leakage-clamp headroom (say $1.5\times$ reflected voltage) and transient derating typically pushes selection to a $150\ \mathrm{V}$ or $200\ \mathrm{V}$ MOSFET even on a $48\ \mathrm{V}$ bus!

3. **DCM flyback average power transfer ($L_m = 60.0\ \mu\mathrm{H}$, $I_{\mathrm{pk}} = 4.00\ \mathrm{A}$, $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$):**
   $$
   P_{\mathrm{DCM}} = \frac{1}{2}(60.0 \times 10^{-6})(4.00)^2(100{,}000) = 0.5(6.00 \times 10^{-5})(16.0)(1.00 \times 10^5) = 48.0\ \mathrm{W}.
   $$

4. **Forward converter tertiary-reset maximum duty ratio ($N_r / N_p = 0.600$):**
   $$
   D_{\max} = \frac{1}{1 + 0.600} = 0.625 = 62.5\%, \qquad V_{DS,\max} = V_{\mathrm{in}}\left(1 + \frac{1}{0.600}\right) = 2.667\,V_{\mathrm{in}}.
   $$

5. **Phase-shifted full-bridge output voltage ($V_{\mathrm{in}} = 400.0\ \mathrm{V}$, $n = 10.0$, $D_{\mathrm{eff}} = 0.700$):**
   $$
   V_{\mathrm{out}} = 0.700 \times \frac{400.0}{10.0} = 28.0\ \mathrm{V}.
   $$

## Regimes and model breakdown

Four practical failure modes separate textbook isolated formulas from real hardware:
- **PSFB duty-cycle loss and lagging-leg ZVS loss:** During primary current reversal from $-I_{\mathrm{out}} / n$ to $+I_{\mathrm{out}} / n$, transformer leakage inductance $L_{\mathrm{lk}}$ consumes finite interval $\Delta D = 2 L_{\mathrm{lk}} I_{\mathrm{out}} f_{\mathrm{sw}} / (n V_{\mathrm{in}})$ during which secondary rectifiers freewheel with zero output voltage. Furthermore, at light load, lagging-leg energy $\frac{1}{2} L_{\mathrm{lk}} I_p^2$ falls below $\frac{1}{2} (2 C_{\mathrm{oss}}) V_{\mathrm{in}}^2$ and ZVS is lost.
- **Full-bridge DC flux-walking imbalance:** Slight gate-driver propagation-delay asymmetry between $+V_{\mathrm{in}}$ and $-V_{\mathrm{in}}$ half-cycles injects tiny net DC volt-seconds into an ungapped full-bridge transformer, walking the core slowly into saturation unless peak current-mode control or a series DC-blocking capacitor is included.
- **CCM flyback RHP zero:** Because energy transfers to the secondary strictly during the switch off-interval, a CCM flyback inherits the non-minimum-phase right-half-plane zero of a buck-boost stage (Lesson 9), limiting loop bandwidth severely compared with buck-derived forward or PSFB stages.
- **Reinforced isolation creepage/clearance:** Physical isolation across mains voltages demands strict bobbin margin tape, triple-insulated wire, and certified creepage/clearance spacing governed by safety standards completely outside algebraic circuit equations.

All isolated converter models and worked calculations here are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie/utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
