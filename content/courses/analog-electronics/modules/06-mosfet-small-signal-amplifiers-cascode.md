# MOSFET Small-Signal Amplifiers (CS, CD, CG) and Cascode Gain Stages

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; linearized small-signal models apply strictly around verified saturation operating points.

## 1. Saturation Small-Signal Model and $g_m/I_D$ Trade-Off

Differentiating the saturation drain current $I_D = \frac{1}{2} k_n V_{ov}^2 (1 + \lambda V_{DS})$ yields the MOSFET small-signal transconductance $g_m$ and output resistance $r_o$:

$$g_m = \left.\frac{\partial I_D}{\partial V_{GS}}\right|_Q = k_n V_{ov} = \sqrt{2 k_n I_D} = \frac{2 I_D}{V_{ov}}, \qquad r_o = \left(\left.\frac{\partial I_D}{\partial V_{DS}}\right|_Q\right)^{-1} \approx \frac{1}{\lambda I_D}.$$

When the source moves relative to the bulk substrate, the threshold shift induces a second dependent current source $g_{mb} v_{bs}$ in parallel with $g_m v_{gs}$, where $g_{mb} = \chi g_m$ and $\chi = \frac{\gamma}{2\sqrt{2\phi_f + V_{SB}}} \approx 0.1\text{–}0.3$. The maximum open-circuit voltage gain of a single transistor—its intrinsic gain—is $A_0 = g_m r_o = \frac{2}{\lambda V_{ov}}$, showing why lowering $V_{ov}$ at fixed $I_D$ (widening $W/L$) raises intrinsic gain at the expense of larger gate area and parasitic capacitance.

## 2. Common-Source, Source-Follower, and Common-Gate Stages

- **Common-Source (CS) with resistive load $R_D$:** $R_{\text{in}} = R_G$, $R_{\text{out}} = R_D \parallel r_o$, and $A_v = -g_m (R_D \parallel r_o \parallel R_L)$. Adding unbypassed source degeneration $R_S$ divides the gain to $A_v \approx -\frac{g_m R_D'}{1 + g_m R_S}$ (for $r_o \to \infty$) while boosting output resistance to $R_{\text{out,d}} = r_o[1 + (g_m + g_{mb})R_S] + R_S$.
- **Common-Drain (Source Follower, CD):** With body tied to ground ($g_{mb} \neq 0$) and load $R_L'$ at the source, $A_v = \frac{g_m R_L''}{1 + (g_m + g_{mb})R_L''}$ where $R_L'' = R_L' \parallel r_o$, and $R_{\text{out}} = \frac{1}{g_m + g_{mb}} \parallel R_S \parallel r_o$. Note that body effect pulls the follower gain slightly below $g_m R_L'' / (1 + g_m R_L'')$.
- **Common-Gate (CG):** Driven into the source with gate AC-grounded and load $R_D$ at the drain, the low input resistance (with $r_o \to \infty$) is $R_{\text{in}} = \frac{1}{g_m + g_{mb}}$, and voltage gain is non-inverting: $A_v = (g_m + g_{mb}) (R_D \parallel R_L)$ when $r_o$ is large.

## 3. Telescopic Cascode Output Resistance and Gain Boost

Stacking a common-gate transistor $M_2$ atop a common-source input device $M_1$ places $r_{o1}$ as the source degeneration of $M_2$. Using the degenerated drain-output impedance formula with $R_S = r_{o1}$ gives the cascode output resistance:

$$R_{\text{out,cas}} = r_{o2} + r_{o1} + (g_{m2} + g_{mb2}) r_{o2} r_{o1} \approx (g_{m2} + g_{mb2}) r_{o2} r_{o1}.$$

Because the short-circuit transconductance of the cascode pair remains $G_m \approx g_{m1}$, pairing an NMOS cascode with a similarly high-impedance PMOS cascode active load multiplies single-stage open-circuit voltage gain from $\sim g_m r_o$ to $\sim (g_m r_o)^2$, at the cost of stacking an extra $V_{ov}$ of drain voltage headroom.

## 4. Worked Example: NMOS Cascode Output Resistance and Voltage Gain

Consider a synthetic NMOS cascode ($M_1$ driving $M_2$, body tied to source so $g_{mb2} = 0$) biased at $I_D = 0.500\text{ mA}$ with $g_{m1} = 2.50\text{ mS}$, $r_{o1} = 40.0\text{ k}\Omega$, $g_{m2} = 2.00\text{ mS}$, and $r_{o2} = 50.0\text{ k}\Omega$, feeding an ideal active load of resistance $R_{\text{load}} = 4.00\text{ M}\Omega$:

1. **Exact cascode output resistance:**
   $$R_{\text{out,cas}} = 50.0 + 40.0 + (2.00\text{ mS})(50.0\text{ k}\Omega)(40.0\text{ k}\Omega) = 90.0\text{ k}\Omega + 4000\text{ k}\Omega = 4.090\text{ M}\Omega.$$
2. **Short-circuit transconductance:** Neglecting the small division $r_{o1} \parallel (1/g_{m2})$ gives $G_m \approx g_{m1} = 2.50\text{ mS}$ (exact: $g_{m1}\frac{g_{m2}r_{o1}}{1 + g_{m2}r_{o1}} = 2.50 \times \frac{80}{81} = 2.469\text{ mS}$).
3. **Loaded voltage gain:** $R_{\text{tot}} = 4.090 \parallel 4.000 = 2.022\text{ M}\Omega$, yielding $|A_v| \approx 2.50\text{ mS} \times 2.022\text{ M}\Omega = 5056$ ($74.1\text{ dB}$).

## 5. Model Assumptions and Scope Boundaries

All expressions assume every transistor operates strictly in saturation ($V_{DS} \ge V_{ov}$), requiring bias voltages at the cascode gate to satisfy $V_{G2} \ge V_{ov1} + V_{ov2} + V_{th2}$. Capacitive high-frequency roll-off at the cascode source node and drain node is deferred to Week 9.
