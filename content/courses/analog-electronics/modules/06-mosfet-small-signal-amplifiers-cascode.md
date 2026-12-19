# MOSFET Small-Signal Amplifiers (CS, CD, CG) and Cascode Gain Stages

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; linearized small-signal models apply strictly around verified saturation operating points.

## 1. Saturation Small-Signal Model and Intrinsic Gain

Differentiating the saturation drain current $I_D = \frac{1}{2} k_n V_{ov}^2 (1 + \lambda V_{DS})$ around $(I_{DQ}, V_{DSQ})$ defines the MOSFET small-signal transconductance $g_m$ and Early-analog output resistance $r_o$:

$$g_m = \left.\frac{\partial I_D}{\partial V_{GS}}\right|_Q = k_n V_{ov} = \sqrt{2 k_n I_D} = \frac{2 I_D}{V_{ov}}, \qquad r_o = \left(\left.\frac{\partial I_D}{\partial V_{DS}}\right|_Q\right)^{-1} \approx \frac{1}{\lambda I_D}.$$

Whenever the source moves relative to the bulk substrate ($v_{bs} \neq 0$), threshold modulation adds a parallel dependent current source $g_{mb} v_{bs}$, where $g_{mb} = \chi g_m$ and $\chi = \frac{\partial V_{th}}{\partial V_{SB}} = \frac{\gamma}{2\sqrt{2\phi_f + V_{SB}}} \approx 0.1\text{–}0.3$. The open-circuit voltage gain ceiling of a single saturated transistor—its **intrinsic gain**—is:

$$A_0 = g_m r_o = \frac{2}{\lambda V_{ov}} \propto \frac{L}{V_{ov}},$$

demonstrating why lowering overdrive $V_{ov}$ or lengthening $L$ raises single-transistor gain at the expense of gate capacitance and speed.

## 2. Common-Source, Source-Follower, and Common-Gate Stages

Permuting AC ground among source, drain, and gate yields three canonical CMOS stages:

- **Common-Source (CS):** Gate input, drain output across $R_D' = R_D \parallel R_L$: $R_{\text{in}} = R_G$, $R_{\text{out}} = R_D \parallel r_o$, and $A_v = -g_m(R_D' \parallel r_o)$. Unbypassed $R_S$ divides gain to $A_v \approx -\frac{g_m R_D'}{1 + (g_m + g_{mb})R_S}$ while boosting drain resistance.
- **Common-Drain (Source Follower, CD):** Gate input, source output across $R_L'' = R_S \parallel R_L \parallel r_o$: $A_v = \frac{g_m R_L''}{1 + (g_m + g_{mb})R_L''} < \frac{1}{1 + \chi}$ and $R_{\text{out}} = \frac{1}{g_m + g_{mb}} \parallel R_S \parallel r_o$.
- **Common-Gate (CG):** Source input, AC-grounded gate: low $R_{\text{in}} \approx \frac{1}{g_m + g_{mb}}$ ($R_D \ll r_o$) and non-inverting gain $A_v \approx (g_m + g_{mb})(R_D \parallel R_L)$ with Miller isolation.

## First-Principles Derivation

### A. Common-Source vs. Telescopic Cascode Small-Signal Output Resistance

In a simple common-source amplifier ($M_1$ alone with $v_{g1} = 0$), applying test voltage $v_x$ at the drain draws current $i_x = v_x / r_{o1}$, capping output resistance strictly at $R_{\text{out,CS}} = r_{o1}$ and open-circuit gain at $|A_{v0,\text{CS}}| = g_{m1} r_{o1}$.

Now stack a common-gate cascode transistor $M_2$ (with gate held at DC bias $V_{G2}$, so $v_{g2} = 0$, and bulk tied to ground so $g_{mb2} \neq 0$) directly above $M_1$'s drain. Keep $v_{g1} = 0$, so $M_1$'s dependent source $g_{m1} v_{gs1} = 0$ and $M_1$ reduces purely to its output resistance $r_{o1}$ degenerating $M_2$'s source node ($v_s$). Apply test voltage $v_x$ injecting test current $i_x$ into $M_2$'s drain:

1. **Global KCL at the cascode source node ($v_s$):** All current $i_x$ entering $M_2$'s drain must exit $M_2$'s source and pass through $r_{o1}$ to ground (since gate current is zero):
   $$v_s = i_x r_{o1}.$$
2. **Dependent current induced in $M_2$:** Because $v_{g2} = 0$ and bulk is AC ground ($v_{b2} = 0$), both gate–source and bulk–source voltages of $M_2$ equal $-v_s$:
   $$v_{gs2} = -v_s = -i_x r_{o1}, \qquad v_{bs2} = -v_s = -i_x r_{o1}.$$
   The combined controlled current flowing from drain to source is $i_{\text{dep}} = (g_{m2} + g_{mb2})(-i_x r_{o1})$.
3. **Current through $r_{o2}$ and KVL to $v_x$:** By KCL at $M_2$'s drain, the current forced downward through $r_{o2}$ is:
   $$i_{ro2} = i_x - i_{\text{dep}} = i_x\left[1 + \left(g_{m2} + g_{mb2}\right) r_{o1}\right].$$
   Summing the voltage drop across $r_{o2}$ and $v_s = i_x r_{o1}$ proves the exact cascode output resistance:
   $$v_x = v_s + i_{ro2} r_{o2} = i_x\left[r_{o1} + r_{o2} + \left(g_{m2} + g_{mb2}\right) r_{o2} r_{o1}\right],$$
   $$R_{\text{out,cascode}} = \frac{v_x}{i_x} = r_{o2} + r_{o1} + \left(g_{m2} + g_{mb2}\right) r_{o2} r_{o1} \approx \left(g_{m2} + g_{mb2}\right) r_{o2} r_{o1}.$$

When $M_2$'s body is tied to its own source ($g_{mb2} = 0$), this reduces to $R_{\text{out,cascode}} = r_{o2} + r_{o1} + g_{m2} r_{o2} r_{o1} \approx (g_{m2} r_{o2}) r_{o1}$. Notice that unlike the source-follower case where body effect hurts gain, here $g_{mb2}$ actually adds in parallel with $g_{m2}$, slightly *increasing* cascode output resistance!

### B. Exact Short-Circuit Transconductance $G_m$ and Intrinsic Gain Boosting $(g_m r_o)^2$

To derive the exact open-circuit voltage gain of the telescopic cascode via Norton's theorem ($A_{v0} = -G_m R_{\text{out,cascode}}$), short the output drain of $M_2$ to AC ground ($v_{\text{out}} = 0$) and apply input $v_{\text{in}}$ to $M_1$'s gate. Writing KCL at the cascode source node $v_s$ gives:

$$g_{m1} v_{\text{in}} + \frac{v_s}{r_{o1}} + \frac{v_s}{r_{o2}} + \left(g_{m2} + g_{mb2}\right) v_s = 0 \implies v_s = \frac{-g_{m1} v_{\text{in}}}{\frac{1}{r_{o1}} + \frac{1}{r_{o2}} + g_{m2} + g_{mb2}}.$$

The short-circuit output current leaving the drain of $M_2$ into AC ground is $i_{\text{out}} = -(g_{m2} + g_{mb2}) v_s - v_s / r_{o2}$. Dividing by $v_{\text{in}}$ yields exact $G_m$:

$$G_m = \left.\frac{i_{\text{out}}}{v_{\text{in}}}\right|_{v_{\text{out}} = 0} = g_{m1}\,\frac{r_{o1}\left[1 + \left(g_{m2} + g_{mb2}\right) r_{o2}\right]}{r_{o1} + r_{o2} + \left(g_{m2} + g_{mb2}\right) r_{o1} r_{o2}}.$$

Look at the exact cancellation when forming the open-circuit gain $A_{v0} = -G_m R_{\text{out,cascode}}$: the denominator of $G_m$ equals $R_{\text{out,cascode}}$ identically! Therefore:

$$A_{v0,\text{cascode}} = -g_{m1} r_{o1}\left[1 + \left(g_{m2} + g_{mb2}\right) r_{o2}\right] \approx -g_{m1} r_{o1} \cdot g_{m2} r_{o2} \sim -\left(g_m r_o\right)^2.$$

Stacking $M_2$ squares the achievable single-stage intrinsic gain from $A_0 = g_m r_o$ ($\sim 30\text{ dB}$) to $A_0^2 = (g_m r_o)^2$ ($\sim 60\text{–}75\text{ dB}$). Realizing that gain in hardware requires pairing the NMOS cascode with a matched PMOS cascode active load ($R_{\text{out},p} \sim g_{m4} r_{o4} r_{o3}$), because loading the drain with a low passive resistor $R_D \ll R_{\text{out,cascode}}$ would immediately clamp $|A_v| \approx g_{m1} R_D$.

### C. Voltage Headroom Constraint

To keep both $M_1$ and $M_2$ strictly in saturation, $M_1$'s drain must satisfy $V_{D1} \ge V_{ov1}$ and $M_2$'s drain must satisfy $V_{\text{out}} \ge V_{D1} + V_{ov2} \ge V_{ov1} + V_{ov2}$. In a complementary telescopic cascode with a two-transistor PMOS cascode load above, maximum undistorted peak-to-peak output swing compresses to:

$$V_{\text{swing,pp}} = V_{DD} - \left(V_{ov1} + V_{ov2} + |V_{ov3}| + |V_{ov4}|\right),$$

quantifying the sharp trade-off between $(g_m r_o)^2$ gain boosting and voltage headroom.

## Quantitative Scaling & Regime Comparison

| CMOS Stage | Midband Voltage Gain $A_v$ | Input Resistance $R_{\text{in}}$ | Output Resistance $R_{\text{out}}$ (device only) | Min. Output Headroom | Body-Effect Impact ($g_{mb}$) |
| --- | --- | --- | --- | --- | --- |
| Common-Source (CS) | $-g_m(R_D \parallel r_o)$ | $\infty$ (DC gate) | $r_o$ | $V_{ov1}$ | None if source grounded ($V_{SB} = 0$) |
| Source-Degenerated CS | $\approx \frac{-g_m R_D'}{1 + (g_m + g_{mb})R_S}$ | $\infty$ (DC gate) | $r_o[1 + (g_m + g_{mb})R_S] + R_S$ | $V_{ov1} + I_D R_S$ | Reduces gain slightly; boosts $R_{\text{out}}$ |
| Source Follower (CD) | $\frac{g_m R_L''}{1 + (g_m + g_{mb})R_L''} < 1$ | $\infty$ (DC gate) | $\frac{1}{g_m + g_{mb}} \parallel r_o$ | $V_{GS}$ level shift | Caps max gain below $\frac{1}{1 + \chi}$ |
| Common-Gate (CG) | $+(g_m + g_{mb})(R_D \parallel R_L)$ | $\approx \frac{1}{g_m + g_{mb}}$ | $r_o[1 + (g_m + g_{mb})R_{\text{sig}}] + R_{\text{sig}}$ | $V_{ov} + V_S$ | Lowers $R_{\text{in}}$; raises transconductance |
| Telescopic Cascode | $-G_m(R_{\text{out},n} \parallel R_{\text{out},p}) \sim -(g_m r_o)^2$ | $\infty$ (DC gate) | $r_{o1} + r_{o2} + (g_{m2} + g_{mb2}) r_{o1} r_{o2}$ | $V_{ov1} + V_{ov2}$ | Increases $R_{\text{out}}$ and $|A_{v0}|$ by $(1 + \chi)$ |

## 3. Worked Example: NMOS Cascode Output Resistance and Voltage Gain

Consider a synthetic NMOS cascode ($M_1$ driving $M_2$, body tied to source so $g_{mb2} = 0$) biased at $I_D = 0.500\text{ mA}$ with $g_{m1} = 2.50\text{ mS}$, $r_{o1} = 40.0\text{ k}\Omega$, $g_{m2} = 2.00\text{ mS}$, and $r_{o2} = 50.0\text{ k}\Omega$, feeding an ideal active load of resistance $R_{\text{load}} = 4.00\text{ M}\Omega$:

1. **Exact cascode output resistance:**
   $$R_{\text{out,cas}} = 50.0 + 40.0 + (2.00\text{ mS})(50.0\text{ k}\Omega)(40.0\text{ k}\Omega) = 90.0\text{ k}\Omega + 4000\text{ k}\Omega = 4.090\text{ M}\Omega.$$
2. **Short-circuit transconductance:** Neglecting the small division $r_{o1} \parallel (1/g_{m2})$ gives $G_m \approx g_{m1} = 2.50\text{ mS}$ (exact formula: $2.50 \times \frac{40(1 + 100)}{4090} = 2.469\text{ mS}$, within $1.2\%$).
3. **Loaded voltage gain:** $R_{\text{tot}} = 4.090 \parallel 4.000 = 2.022\text{ M}\Omega$, yielding $|A_v| \approx 2.50\text{ mS} \times 2.022\text{ M}\Omega = 5056$ ($74.1\text{ dB}$). Without $M_2$, a single CS transistor into the same $4.00\text{ M}\Omega$ load would stall at $|A_v| \approx g_{m1} r_{o1} = 100$ ($40.0\text{ dB}$)—illustrating the $34\text{ dB}$ cascode boost.

## Model Breakdown & Hardware Confounders

- **Abrupt gain collapse at the triode boundary:** If output swing pulls $V_{\text{out}}$ below $V_{ov1} + V_{ov2}$ or if $V_{G2}$ is biased too low ($V_{G2} < V_{ov1} + V_{ov2} + V_{th2}$), either $M_2$ or $M_1$ slips into triode. Its incremental resistance drops from $r_o$ to $R_{\text{on}} \ll r_o$, collapsing $R_{\text{out,cascode}}$ by factor $g_{m2} r_{o2}$ and creating severe asymmetric waveform clipping.
- **Threshold elevation on stacked $M_2$:** In a standard single-well $p$-substrate CMOS process, $M_2$'s bulk stays tied to ground ($V_{SB2} = V_{D1} > 0$), increasing $V_{th2}$ via body effect and requiring a higher bias voltage $V_{G2}$ to keep $M_1$ out of triode.
- **Cascode internal-node parasitic pole:** Although cascoding eliminates Miller multiplication on $M_1$'s $C_{gd1}$ (Week 9), parasitic drain/source capacitance $C_x$ at node $v_s$ creates a non-dominant pole near $f_{p,\text{cas}} = (g_{m2} + g_{mb2}) / (2\pi C_x)$ that eats into closed-loop feedback phase margin if $M_2$ is oversized.
- **Low-voltage supply scaling:** Below $V_{DD} \approx 1.2\text{–}1.8\text{ V}$, four stacked overdrives in a telescopic cascode leave minimal signal swing, forcing designers toward folded-cascode or two-stage topologies.

All device metrics above are synthetic long-channel teaching inputs; short-channel impact ionization, gain-boosted auxiliary loops, and foundry layout extraction lie outside this module.
