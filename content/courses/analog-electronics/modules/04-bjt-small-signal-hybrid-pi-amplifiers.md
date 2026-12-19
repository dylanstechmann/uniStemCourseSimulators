# BJT Hybrid-Pi Small-Signal Modeling and Single-Stage Amplifiers

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; small-signal linearity holds strictly for incremental excursions around a verified forward-active Q-point.

## 1. Hybrid-Pi Parameters and Single-Stage Topologies

Linearizing forward-active BJT currents around $(I_{CQ}, V_{CEQ})$ yields the midband hybrid-$\pi$ model characterized by transconductance $g_m$, base–emitter resistance $r_\pi$, and Early output resistance $r_o$:

$$g_m = \left.\frac{\partial I_C}{\partial V_{BE}}\right|_Q = \frac{I_{CQ}}{V_T}, \qquad r_\pi = \frac{\beta_0}{g_m} = \frac{\beta_0 V_T}{I_{CQ}}, \qquad r_o = \frac{V_A + V_{CEQ}}{I_{CQ}} \approx \frac{V_A}{I_{CQ}}.$$

At room temperature ($V_T = 25.85\text{ mV}$, or $25.0\text{ mV}$ when stated), $1.00\text{ mA}$ yields $g_m \approx 38.7\text{–}40.0\text{ mS}$, with T-model emitter resistance $r_e = \alpha_0 / g_m = r_\pi / (\beta_0 + 1)$. Linearity requires $|v_{be}| \ll V_T$ (typically $\le 5\text{–}10\text{ mV}$). Permuting the AC-grounded terminal gives three canonical stages:

- **Common-Emitter (CE):** Bypassed $R_E$ delivers high inverting gain $A_v = -g_m(R_C \parallel r_o \parallel R_L)$, moderate $R_{\text{in}} = R_B \parallel r_\pi$, and high $R_{\text{out}} = R_C \parallel r_o$. Unbypassed $R_E$ applies local negative feedback to stabilize gain near $-R_C' / R_E$ and lift $R_{ib} \approx r_\pi + (\beta_0 + 1) R_E$.
- **Common-Collector (Emitter Follower, CC):** Non-inverting unity-class buffer ($A_v = \frac{R_E'}{r_e + R_E'}$, $R_E' = R_E \parallel r_o \parallel R_L$) featuring high $R_{ib} = r_\pi + (\beta_0 + 1) R_E'$ and low $R_{\text{out,e}} = \frac{R_{\text{sig}}' + r_\pi}{\beta_0 + 1} \approx r_e + \frac{R_{\text{sig}}'}{\beta_0 + 1}$.
- **Common-Base (CB):** Low input resistance $R_{ie} \approx r_e$, unity current gain $\alpha_0$, non-inverting gain $g_m(R_C \parallel r_o \parallel R_L)$, and high output resistance free of input Miller multiplication.

## First-Principles Derivation

### A. Hybrid-$\pi$ Linearization from the Forward-Active Equations

Expanding $I_C(V_{BE}, V_{CE}) = I_S e^{V_{BE}/V_T}(1 + V_{CE}/V_A)$ to first order around $(V_{BEQ}, V_{CEQ})$ yields:

$$i_c = \left.\frac{\partial I_C}{\partial V_{BE}}\right|_Q v_{be} + \left.\frac{\partial I_C}{\partial V_{CE}}\right|_Q v_{ce} = g_m v_{be} + \frac{v_{ce}}{r_o},$$

with $g_m = I_{CQ}/V_T$ and $1/r_o = I_{CQ}/(V_A + V_{CEQ}) \approx I_{CQ}/V_A$. Notably, single-BJT intrinsic gain $A_0 = g_m r_o \approx V_A / V_T$ ($\sim 2000\text{–}4000$) is independent of bias current $I_{CQ}$. Differentiating $I_B = (I_S/\beta_F) e^{V_{BE}/V_T}$ gives $g_\pi = I_{BQ}/V_T = g_m / \beta_0 \implies r_\pi = \beta_0 / g_m$.

### B. Exact Degenerated Common-Emitter Gain and Collector Output Resistance

Apply base voltage $v_b$ to an emitter-degenerated CE stage with unbypassed $R_E$, effective load $R_C$ ($= R_C \parallel R_L$), and full hybrid-$\pi$ parameters $(r_\pi, g_m v_\pi, r_o)$ where $v_\pi = v_b - v_e$. Writing KCL at collector ($v_o$) and emitter ($v_e$) gives:

$$\text{Collector:}\quad \frac{v_o}{R_C} + g_m(v_b - v_e) + \frac{v_o - v_e}{r_o} = 0,$$

$$\text{Emitter:}\quad \frac{v_e}{R_E} = \frac{v_b - v_e}{r_\pi} + g_m(v_b - v_e) + \frac{v_o - v_e}{r_o} = \frac{v_b - v_e}{r_\pi} - \frac{v_o}{R_C}.$$

Solving the emitter equation for $v_e = \frac{R_E}{r_\pi + R_E} v_b - \frac{r_\pi R_E}{R_C(r_\pi + R_E)} v_o$ and substituting into collector KCL yields the exact finite-$r_o$ degenerated CE voltage gain:

$$A_v = \frac{v_o}{v_b} = -\frac{R_C \left(g_m r_o r_\pi - R_E\right)}{R_C\left(r_\pi + R_E\right) + r_o\left[r_\pi + (\beta_0 + 1) R_E\right] + r_\pi R_E}.$$

In the practical regime $g_m r_o \gg R_E / r_\pi$ and $\beta_0 \gg 1$ ($\alpha_0 \approx 1$), dividing numerator and denominator by $r_\pi(R_C + r_o)$ yields the standard degenerated CE gain formula (and its $r_o \to \infty$ exact form):

$$A_v = \frac{-g_m\left(R_C \parallel r_o\right)}{1 + g_m R_E}\quad\left(r_o \gg R_E\right), \qquad \lim_{r_o \to \infty} A_v = -\frac{\beta_0 R_C}{r_\pi + (\beta_0 + 1) R_E} = -\frac{g_m R_C}{1 + g_m R_E / \alpha_0}.$$

Next, compute exact collector output resistance $R_{oc}$ with base connected through $R_{\text{sig}}' = R_{\text{sig}} \parallel R_B$ to AC ground and test voltage $v_x$ injecting current $i_x$ into the collector. Global KCL on the transistor forces total current $i_x$ through $R_E' \equiv R_E \parallel (r_\pi + R_{\text{sig}}')$, fixing $v_e = i_x R_E'$. Voltage division across $r_\pi$ and $R_{\text{sig}}'$ sets:

$$v_\pi = -v_e\,\frac{r_\pi}{r_\pi + R_{\text{sig}}'} = -i_x R_E'\,\frac{r_\pi}{r_\pi + R_{\text{sig}}'}, \qquad i_{ro} = i_x - g_m v_\pi = i_x\left(1 + \frac{\beta_0 R_E}{R_E + r_\pi + R_{\text{sig}}'}\right).$$

Summing $v_x = v_e + i_{ro} r_o$ proves exact degenerated collector output resistance:

$$R_{oc} = \frac{v_x}{i_x} = R_E' + r_o\left(1 + \frac{\beta_0 R_E}{R_E + r_\pi + R_{\text{sig}}'}\right) = R_E' + r_o\left(1 + g_m R_E'\,\frac{r_\pi}{r_\pi + R_{\text{sig}}'}\right).$$

At $R_{\text{sig}}' = 0$ (base grounded), $R_{oc} = (R_E \parallel r_\pi) + r_o[1 + g_m(R_E \parallel r_\pi)] \le (1 + \beta_0) r_o$; at $R_{\text{sig}}' \to \infty$ (open base, $v_\pi = 0$), the boost disappears and $R_{oc} \to R_E + r_o$.

### C. Input/Output Impedance Reflection Across CE, CB, and CC

Because $i_e = (\beta_0 + 1) i_b$ (for $r_o \to \infty$), impedances reflect across the base–emitter junction by factor $(\beta_0 + 1)$:
- **CC input:** $v_b = i_b r_\pi + (\beta_0 + 1) i_b R_E' \implies R_{ib} = r_\pi + (\beta_0 + 1) R_E'$.
- **CC output:** Injecting $i_x$ into the emitter pulls $i_b = -i_x/(\beta_0 + 1)$ through $R_{\text{sig}}' + r_\pi$, giving $R_{\text{out,e}} = \frac{R_{\text{sig}}' + r_\pi}{\beta_0 + 1} = r_e + \frac{R_{\text{sig}}'}{\beta_0 + 1}$.
- **CB input:** Driving the emitter with base grounded ($R_{\text{sig}}' = 0$) and collector load $R_C$ yields $R_{ie} = \frac{r_e(1 + R_C / r_o)}{1 + R_C / (\beta_0 r_o)} \approx r_e$ when $R_C \ll r_o$.

## Quantitative Scaling & Regime Comparison

| BJT Topology | Midband Voltage Gain $A_v$ | Device Input Resistance $R_{\text{in}}$ | Device Output Resistance $R_{\text{out}}$ | Inversion | Primary Role |
| --- | --- | --- | --- | --- | --- |
| Bypassed CE | $-g_m(R_C \parallel r_o \parallel R_L)$ | $r_\pi$ ($1\text{–}10\text{ k}\Omega$) | $r_o$ ($30\text{–}150\text{ k}\Omega$) | Inverting | High-gain voltage amplification |
| Degenerated CE | $\approx \frac{-g_m(R_C \parallel r_o)}{1 + g_m R_E} \approx -\frac{R_C'}{R_E}$ | $r_\pi + (\beta_0 + 1) R_E$ | $R_E' + r_o\left(1 + \frac{\beta_0 R_E}{R_E + r_\pi + R_{\text{sig}}'}\right)$ | Inverting | Stabilized gain & current-source boost |
| Common-Base (CB) | $+g_m(R_C \parallel r_o \parallel R_L)$ | $r_e = \alpha_0 / g_m$ ($10\text{–}50\text{ }\Omega$) | $(R_E \parallel r_\pi) + r_o[1 + g_m(R_E \parallel r_\pi)]$ | Non-inverting | Wideband current buffer / cascode top |
| Common-Collector (CC) | $\frac{R_E'}{r_e + R_E'} \lesssim 1$ | $r_\pi + (\beta_0 + 1) R_E'$ (highest) | $r_e + \frac{R_{\text{sig}}'}{\beta_0 + 1}$ (lowest) | Non-inverting | Impedance buffer / low-$R_L$ driver |

## 2. Worked Example: Degenerated CE Stage with Source and Load Coupling

Consider a synthetic degenerated CE amplifier at $I_{CQ} = 1.50\text{ mA}$ ($V_T = 25.0\text{ mV}$, $\beta_0 = 120$, $V_A = 100\text{ V}$ with $r_o \approx V_A / I_C$), $R_B = 20.0\text{ k}\Omega$, unbypassed $R_E = 200\text{ }\Omega$, $R_C = 4.00\text{ k}\Omega$, $R_L = 4.00\text{ k}\Omega$, and $R_{\text{sig}} = 1.00\text{ k}\Omega$:

1. **Hybrid-$\pi$ parameters:** $g_m = \frac{1.50\text{ mA}}{25.0\text{ mV}} = 60.0\text{ mS}$, $r_\pi = \frac{120}{0.060} = 2.00\text{ k}\Omega$, $r_o = \frac{100}{1.50 \times 10^{-3}} = 66.7\text{ k}\Omega$.
2. **Input resistance:** $R_{ib} \approx 2.00 + 121(0.200) = 26.20\text{ k}\Omega$, so $R_{\text{in}} = 20.0 \parallel 26.20 = 11.34\text{ k}\Omega$.
3. **Midband gain:** $R_C' = 4.00 \parallel 4.00 = 2.00\text{ k}\Omega$. The $r_o \to \infty$ degenerated formula gives $v_o/v_b = -\frac{120(2.00)}{26.20} = -9.160$ (exact finite-$r_o$ KCL gives $-9.138$, within $0.24\%$). Including input loading $\frac{11.34}{12.34} = 0.9190$, overall gain is $v_o/v_{\text{sig}} = -8.418$.
4. **Exact collector output resistance:** With $R_{\text{sig}}' = 1.00 \parallel 20.0 = 0.9524\text{ k}\Omega$, $R_E' = 0.200 \parallel 2.9524 = 0.1873\text{ k}\Omega$, yielding $R_{oc} = 0.1873 + 66.7\left(1 + \frac{120(0.200)}{3.1524}\right) = 574.6\text{ k}\Omega$.

## Model Breakdown & Hardware Confounders

- **Exponential harmonic distortion:** Exceeding $|v_\pi| \approx 10\text{ mV}$ generates strong even/odd harmonics; emitter degeneration widens linear base range to $|v_b| \lesssim (1 + g_m R_E) \times 10\text{ mV}$ at the cost of gain.
- **Base-spreading resistance ($r_x$):** Lateral base resistance ($20\text{–}200\text{ }\Omega$) sits in series with $r_\pi$, raising CC output resistance by $r_x/(\beta_0 + 1)$ and contributing thermal noise $4 k_B T r_x$.
- **Low-frequency bypass pole:** An emitter bypass capacitor $C_E$ sees tiny impedance $r_e + R_{\text{sig}}'/(\beta_0 + 1)$, demanding large capacitance to avoid low-frequency gain roll-off.
- **High-$R_C$ loading and high-frequency capacitances:** When $R_C \sim r_o$, finite $r_o$ shunts current back into the emitter, lowering $R_{ib}$; internal capacitances $(C_\pi, C_\mu)$ limiting high-frequency bandwidth are derived in Week 9.

All values above are synthetic midband teaching parameters; large-signal clipping, Volterra distortion analysis, and layout parasitics remain outside this module.
