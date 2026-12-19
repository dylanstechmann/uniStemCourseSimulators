# BJT Hybrid-Pi Small-Signal Modeling and Single-Stage Amplifiers

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; small-signal linearity holds strictly for incremental excursions around a verified active Q-point.

## 1. Hybrid-Pi Parameters from the DC Operating Point

Linearizing the forward-active BJT collector and base currents around $(I_{CQ}, V_{CEQ})$ yields the low-frequency hybrid-$\pi$ small-signal equivalent circuit consisting of transconductance $g_m$, base–emitter input resistance $r_\pi$, and Early output resistance $r_o$:

$$g_m = \left.\frac{\partial I_C}{\partial V_{BE}}\right|_Q = \frac{I_{CQ}}{V_T}, \qquad r_\pi = \frac{\beta_0}{g_m} = \frac{\beta_0 V_T}{I_{CQ}}, \qquad r_o = \frac{V_A + V_{CEQ}}{I_{CQ}} \approx \frac{V_A}{I_{CQ}}.$$

At room temperature ($V_T = 25.85\text{ mV}$ or standard textbook $25.0\text{ mV}$ when explicitly stated), $1.00\text{ mA}$ of collector bias produces $g_m \approx 38.7\text{–}40.0\text{ mS}$, giving BJTs substantially higher transconductance per milliampere than MOSFETs. Equivalently, looking into the emitter in the T-model gives emitter resistance $r_e = \alpha_0 / g_m = V_T / I_{EQ}$. Small-signal linearity requires $|v_{be}| \ll V_T$ (typically $|v_{be}| \le 5\text{–}10\text{ mV}$ to limit harmonic distortion).

## 2. Common-Emitter (CE), Degenerated CE, and Emitter-Follower (CC) Topologies

The three fundamental single-transistor BJT amplifier configurations trade voltage gain, input impedance, and output impedance:

- **Bypassed Common-Emitter (CE):** With $R_E$ shorted at signal frequencies by a bypass capacitor, $R_{\text{in}} = R_B \parallel r_\pi$, $R_{\text{out}} = R_C \parallel r_o$, and $A_v = -g_m (R_C \parallel r_o \parallel R_L)$. Gain is large and inverting, but sensitive to $I_C$ and $\beta_0$.
- **Emitter-Degenerated CE ($R_E$ unbypassed):** Local series–series feedback raises input resistance to $R_{ib} \approx r_\pi + (\beta_0 + 1) R_E$ (assuming $r_o \gg R_C + R_E$) and stabilizes voltage gain against $g_m$ drift:
  $$A_v \approx -\frac{\beta_0 R_C'}{r_\pi + (\beta_0 + 1)R_E} = -\frac{g_m R_C'}{1 + g_m R_E / \alpha_0} \approx -\frac{R_C'}{R_E} \quad (g_m R_E \gg 1),$$
  where $R_C' = R_C \parallel R_L$.
- **Common-Collector (Emitter Follower, CC):** Taking the output at the emitter with $R_E' = R_E \parallel r_o \parallel R_L$ yields non-inverting near-unity gain $A_v = \frac{R_E'}{r_e + R_E'}$, high base input resistance $R_{ib} = r_\pi + (\beta_0 + 1)R_E'$, and low output resistance seen looking back into the emitter:
  $$R_{\text{out,e}} = \frac{R_{\text{sig}}' + r_\pi}{\beta_0 + 1} = \frac{r_e}{\alpha_0} \text{ (if } R_{\text{sig}}' = 0\text{)} \approx r_e + \frac{R_{\text{sig}}'}{\beta_0 + 1},$$
  where $R_{\text{sig}}' = R_{\text{sig}} \parallel R_B$.
- **Common-Base (CB):** Driven at the emitter with base grounded, CB offers low input resistance $R_{ie} \approx r_e$, unity current gain $\alpha_0 \approx 1$, and high voltage gain $g_m (R_C \parallel r_o \parallel R_L)$ with no Miller feedback capacitance.

## 3. Worked Example: Degenerated CE Stage with Source and Load Coupling

Consider a synthetic degenerated CE amplifier biased at $I_{CQ} = 1.50\text{ mA}$ ($V_T = 25.0\text{ mV}$, $\beta_0 = 120$, $V_A = 100\text{ V}$ neglecting $V_{CEQ}$ in $r_o \approx V_A/I_C$) with bias resistor $R_B = 20.0\text{ k}\Omega$, unbypassed emitter resistor $R_E = 200\text{ }\Omega$, collector resistor $R_C = 4.00\text{ k}\Omega$, load $R_L = 4.00\text{ k}\Omega$, and signal source $R_{\text{sig}} = 1.00\text{ k}\Omega$:

1. **Hybrid-$\pi$ parameters:** $g_m = \frac{1.50\text{ mA}}{25.0\text{ mV}} = 60.0\text{ mS}$, $r_\pi = \frac{120}{0.060} = 2.00\text{ k}\Omega$, $r_o = \frac{100}{1.50\times 10^{-3}} = 66.7\text{ k}\Omega$.
2. **Input resistance:** $R_{ib} \approx 2.00\text{ k}\Omega + 121(0.200\text{ k}\Omega) = 26.20\text{ k}\Omega$, so total stage $R_{\text{in}} = 20.0 \parallel 26.20 = 11.34\text{ k}\Omega$.
3. **Effective load & gain:** $R_C' = 4.00 \parallel 4.00 = 2.00\text{ k}\Omega$ (including $r_o$ via $r_o \gg R_C$ gives $1.942\text{ k}\Omega$ if approximated without degeneration boost; using exact $R_C' = 2.00\text{ k}\Omega$ in the standard $r_o \to \infty$ degenerated formula gives $v_o / v_b = -\frac{120 \times 2.00\text{ k}\Omega}{26.20\text{ k}\Omega} = -9.160$). Including input divider $\frac{11.34}{11.34 + 1.00} = 0.9190$, overall gain $v_o / v_{\text{sig}} = -8.418$.

## 4. Model Assumptions and Scope Boundaries

All expressions above assume midband operation where coupling/bypass capacitors act as AC shorts and internal junction capacitances ($C_\pi, C_\mu$) remain open circuits. For exact finite-$r_o$ emitter-degenerated output resistance, $R_{oc} = r_o[1 + g_m (R_E \parallel (r_\pi + R_{\text{sig}}'))]$. Large-signal clipping and slew distortion are excluded from small-signal hybrid-$\pi$ analysis.
