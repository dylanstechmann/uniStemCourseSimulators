# Bipolar Junction Transistor Physics, Operating Regions, and Bias Stabilization

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; all device parameters represent idealized pedagogical NPN/PNP transistors.

## 1. Carrier Injection, Operating Regimes, and Early Effect

An NPN bipolar junction transistor (BJT) sandwiches a lightly doped, narrow $p$-type base (width $W_B$) between a heavily doped $n^+$ emitter and moderately doped $n$-type collector. Under forward-active bias ($V_{BE} > 0$, $V_{BC} \le 0$ so $V_{CE} \ge V_{CE,\text{sat}}$), electrons injected from emitter to base diffuse across $W_B$ and are swept into the collector depletion field:

$$I_C = I_S e^{V_{BE}/V_T}\left(1 + \frac{V_{CE}}{V_A}\right), \qquad I_B = \frac{I_C}{\beta_F\left(1 + V_{CE}/V_A\right)} \approx \frac{I_C}{\beta_F}, \qquad I_E = \frac{\beta_F + 1}{\beta_F} I_C,$$

where $\alpha_F = \beta_F / (\beta_F + 1)$ and Early voltage $V_A$ captures base-width modulation. Below $V_{BE} \approx 0.5\text{ V}$ the device is in cutoff ($I_C \approx 0$); when both junctions forward-bias ($V_{CE} \le V_{CE,\text{sat}} \approx 0.2\text{ V}$), the BJT enters saturation where $I_C < \beta_F I_B$ and incremental gain collapses.

## 2. Fixed-Base Sensitivity vs. Four-Resistor Emitter Degeneration

Simple fixed-base biasing ($I_B = (V_{CC} - V_{BE})/R_B$) makes $I_C = \beta_F I_B$ directly track unit-to-unit $\beta_F$ spread (often $2\times\text{–}3\times$) and $-2\text{ mV/K}$ $V_{BE}$ drift. Standard four-resistor voltage-divider biasing forms a Thevenin base drive $V_{BB} = V_{CC}\frac{R_2}{R_1 + R_2}$ with $R_B = R_1 \parallel R_2$ and emitter resistor $R_E$:

$$I_E = \frac{V_{BB} - V_{BE}}{R_E + R_B / (\beta_F + 1)}, \qquad I_C = \frac{\beta_F \left(V_{BB} - V_{BE}\right)}{R_B + (\beta_F + 1) R_E}.$$

Setting $R_E \gg R_B / (\beta_F + 1)$ and $V_{BB} - V_{BE} \gg |\Delta V_{BE}|$ locks the Q-point against $\beta_F$ and temperature shifts at the direct cost of collector swing headroom ($I_E R_E$). Every DC solve assumes forward-active bias first, then explicitly verifies $V_{CE} = V_{CC} - I_C R_C - I_E R_E > V_{CE,\text{sat}}$; if violated, one re-solves in saturation with $V_{CE} = V_{CE,\text{sat}}$ and checks $\beta_{\text{forced}} = I_C / I_B < \beta_F$.

## First-Principles Derivation

### A. Ebers–Moll Transport Equations and Forward-Active Early Law

Superposing forward emitter–base injection ($\alpha_F$) and reverse collector–base injection ($\alpha_R$) yields the coupled Ebers–Moll equations:

$$I_E = I_{ES}\left(e^{V_{BE}/V_T} - 1\right) - \alpha_R I_{CS}\left(e^{V_{BC}/V_T} - 1\right), \qquad I_C = \alpha_F I_{ES}\left(e^{V_{BE}/V_T} - 1\right) - I_{CS}\left(e^{V_{BC}/V_T} - 1\right).$$

Diffusion reciprocity enforces $\alpha_F I_{ES} = \alpha_R I_{CS} = I_S = q A D_n n_i^2 / (N_A W_B)$, rewriting Ebers–Moll into the compact transport form:

$$I_C = I_S\left(e^{V_{BE}/V_T} - e^{V_{BC}/V_T}\right) - \frac{I_S}{\beta_R}\left(e^{V_{BC}/V_T} - 1\right), \qquad I_B = \frac{I_S}{\beta_F}\left(e^{V_{BE}/V_T} - 1\right) + \frac{I_S}{\beta_R}\left(e^{V_{BC}/V_T} - 1\right).$$

In forward-active operation ($V_{BE} \gg V_T$, $V_{BC} \le 0$), reverse terms vanish leaving $I_C = I_S e^{V_{BE}/V_T}$. Raising $V_{CE}$ widens the collector–base depletion edge, shrinking neutral base width linearly as $W_B(V_{CE}) = W_{B0}(1 - V_{CE}/V_A)$. Since $I_S \propto 1/W_B$, expanding $(1 - V_{CE}/V_A)^{-1} \approx 1 + V_{CE}/V_A$ proves the forward-active Early equation:

$$I_C = I_S e^{V_{BE}/V_T}\left(1 + \frac{V_{CE}}{V_A}\right).$$

In saturation ($V_{BC} > 0$) with forced ratio $\beta_{\text{forced}} = I_C / I_B < \beta_F$, eliminating the exponentials gives $V_{CE,\text{sat}} = V_T \ln\!\left(\frac{1/\alpha_R + \beta_{\text{forced}}(1 - \alpha_R)/\alpha_R}{1 - \beta_{\text{forced}}(1 - \alpha_F)/\alpha_F}\right)$, which stays near $50\text{–}200\text{ mV}$ deep in saturation and diverges as $\beta_{\text{forced}} \to \beta_F$.

### B. Voltage-Divider Bias Stability Factor $S_\beta$

Differentiating the exact forward-active four-resistor equation $I_C(\beta_F) = \frac{\beta_F (V_{BB} - V_{BE})}{R_B + (\beta_F + 1) R_E}$ with respect to $\beta_F$ via the quotient rule yields the exact **bias stability factor**:

$$S_\beta \equiv \frac{\partial I_C}{\partial \beta_F} = \frac{\left(V_{BB} - V_{BE}\right)\left[R_B + (\beta_F + 1) R_E\right] - \beta_F\left(V_{BB} - V_{BE}\right) R_E}{\left[R_B + (\beta_F + 1) R_E\right]^2} = \frac{\left(V_{BB} - V_{BE}\right)\left(R_B + R_E\right)}{\left[R_B + (\beta_F + 1) R_E\right]^2}.$$

Converting to dimensionless fractional sensitivity exposes the exact stabilization ratio:

$$\frac{\partial I_C / I_C}{\partial \beta_F / \beta_F} = \frac{\beta_F}{I_C} S_\beta = \frac{R_B + R_E}{R_B + (\beta_F + 1) R_E} = \frac{1}{1 + \dfrac{\beta_F R_E}{R_B + R_E}}.$$

With $R_E = 0$ (fixed-base bias), fractional sensitivity is $1.00$; with $R_B \le 0.1\,\beta_F R_E$, fractional sensitivity drops below $0.10$. Similarly, differentiating with respect to $V_{BE}$ gives $S_{V_{BE}} = \frac{\partial I_C}{\partial V_{BE}} = -\frac{\beta_F}{R_B + (\beta_F + 1) R_E} \approx -\frac{1}{R_E}$.

### C. Emitter-Degeneration Negative DC Feedback Proof

Perturb the quiescent point by $\Delta \beta_F$ and $\Delta V_{BE}$. Writing incremental base–emitter KVL with $\Delta I_E = \Delta I_C + \Delta I_B$ gives:

$$\Delta I_B = \frac{-\Delta V_{BE} - R_E(\Delta I_C + \Delta I_B)}{R_B} \implies \Delta I_B = -\frac{\Delta V_{BE} + R_E \Delta I_C}{R_B + R_E}.$$

Substituting into the linearized collector increment $\Delta I_C = \beta_F \Delta I_B + I_B \Delta \beta_F$ produces:

$$\Delta I_C = I_B \Delta \beta_F - \frac{\beta_F}{R_B + R_E}\Delta V_{BE} - \left(\frac{\beta_F R_E}{R_B + R_E}\right)\Delta I_C.$$

Defining the positive **DC negative-feedback loop gain** $T_{DC} = \frac{\beta_F R_E}{R_B + R_E}$ solves explicitly for $\Delta I_C$:

$$\Delta I_C = \frac{1}{1 + T_{DC}}\left(I_B \Delta \beta_F - \frac{\beta_F}{R_B + R_E}\Delta V_{BE}\right).$$

The opposing term $-T_{DC}\Delta I_C$ proves that emitter degeneration applies DC series–series negative feedback, suppressing both $\beta_F$ spread and thermal $V_{BE}$ drift by the exact factor $1 + T_{DC} = \frac{R_B + (\beta_F + 1)R_E}{R_B + R_E}$.

## Quantitative Scaling & Regime Comparison

| Regime / Bias Topology | Junction States or Condition | Current Law / Fractional $\beta_F$ Sensitivity | Headroom & Stability Trade-Off |
| --- | --- | --- | --- |
| Cutoff | $V_{BE} < 0.5\text{ V}$, $V_{BC} < 0$ | $I_C \approx 0$ (leakage only) | Collector near $V_{CC}$; no linear gain |
| Forward-active | $V_{BE} \approx 0.7\text{ V}$, $V_{CE} > V_{CE,\text{sat}}$ | $I_C = I_S e^{V_{BE}/V_T}(1 + V_{CE}/V_A)$ | Linear amplification regime |
| Saturation | $V_{BE} > 0$, $V_{BC} > 0$ ($V_{CE} \lesssim 0.2\text{ V}$) | $I_C < \beta_F I_B$; $V_{CE,\text{sat}}$ logarithmic | Output clips; small-signal $g_m$ collapses |
| Fixed-base bias ($R_E = 0$) | Single $R_B$ from $V_{CC}$ | Sensitivity $= 1.00$ ($T_{DC} = 0$) | Maximum swing; severe $\beta_F$ / thermal drift |
| Collector-feedback bias | $R_F$ collector to base | $T_{DC} \approx \beta_F R_C / (R_F + R_C)$ | Moderate stability; lowers AC gain unless split |
| Four-resistor divider + $R_E$ | $(R_1, R_2, R_C, R_E)$ | Sensitivity $= \frac{R_B + R_E}{R_B + (\beta_F + 1)R_E}$ | Strong stability ($R_B \ll \beta_F R_E$); costs $I_E R_E$ |

## 3. Worked Example: Four-Resistor Bias Stabilization Check

Consider a synthetic NPN BJT biased from $V_{CC} = 12.0\text{ V}$ with $R_1 = 36.0\text{ k}\Omega$, $R_2 = 12.0\text{ k}\Omega$, $R_C = 2.40\text{ k}\Omega$, $R_E = 1.00\text{ k}\Omega$, $V_{BE} = 0.700\text{ V}$, and nominal $\beta_F = 100$:

1. **Thevenin base network:** $V_{BB} = 12.0 \times \frac{12.0}{48.0} = 3.000\text{ V}$ and $R_B = 36.0 \parallel 12.0 = 9.00\text{ k}\Omega$.
2. **Active-mode currents:** $I_E = \frac{3.000 - 0.700}{1.00 + 9.00 / 101} = 2.1118\text{ mA}$, so $I_C = \frac{100}{101}(2.1118) = 2.0909\text{ mA}$.
3. **Collector–emitter headroom:** $V_{CE} = 12.0 - 2.0909(2.40) - 2.1118(1.00) = 4.870\text{ V} > 0.2\text{ V}$ (active confirmed).
4. **Stability factor and $\beta_F$ doubling:** Here $T_{DC} = \frac{100(1.00)}{10.0} = 10.0$, giving fractional sensitivity $1/11 = 0.0909$ and $S_\beta = \frac{2.300(10.0)}{110.0^2}\text{ mA} = 1.901\text{ }\mu\text{A}$ per unit $\beta_F$. Doubling $\beta_F$ to $200$ shifts $I_C$ only to $2.1904\text{ mA}$ ($+4.76\%$).

## Model Breakdown & Hardware Confounders

- **Self-heating thermal runaway:** Die dissipation $P_D = I_C V_{CE}$ lowers $V_{BE}$ by $-2\text{ mV/K}$, pulling $I_C$ higher; when $V_{CE} > V_{CC}/2$ ($dP_D/dI_C > 0$) and $R_E$ is omitted, positive electro-thermal feedback can destroy the device.
- **Current-dependent $\beta_F(I_C)$ roll-off:** Space-charge recombination reduces $\beta_F$ at microamperes, while Webster high-level injection and Kirk base push-out degrade $\beta_F$ at high current densities.
- **Reverse leakage $I_{CBO}$ amplification:** Collector–base leakage doubles every $\sim 10\text{ K}$ and multiplies into $I_C$ by $(1 + \beta_F)/(1 + T_{DC})$; low $R_B / R_E$ suppresses this drift too.
- **Base-spreading resistance ($r_b$) and Early Q-point shift:** Internal lateral base resistance adds to $R_B$, and finite $V_A$ pulls active $I_C$ slightly above constant-$V_{BE}$ estimates at high $V_{CE}$.

All parameters above represent idealized synthetic NPN/PNP models; power-switching SOA limits, external thermistor bias circuits, and foundry Gummel–Poon decks are outside this course.
