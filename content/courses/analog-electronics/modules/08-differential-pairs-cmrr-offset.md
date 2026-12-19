# Differential Pairs, Half-Circuit Symmetry, CMRR, and Input Offset Voltage

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; differential symmetry and mismatch derivations use idealized synthetic device models.

## 1. Large-Signal Differential Steering and Common-Mode Rejection

A differential pair couples two nominally matched transistors ($Q_1, Q_2$ or $M_1, M_2$) at a shared tail node fed by current source $I_{SS}$ with finite parallel tail resistance $R_{SS}$. For a BJT pair with negligible base current, KVL around the emitter loop ($v_{id} = V_{BE1} - V_{BE2} = V_T \ln(I_{C1}/I_{C2})$) and tail KCL ($I_{C1} + I_{C2} = I_{SS}$) yield the hyperbolic-tangent steering law:

$$I_{C1} = \frac{I_{SS}}{1 + e^{-v_{id}/V_T}}, \qquad I_{C2} = \frac{I_{SS}}{1 + e^{+v_{id}/V_T}}, \qquad I_{C1} - I_{C2} = I_{SS}\tanh\!\left(\frac{v_{id}}{2 V_T}\right),$$

steering $96\%$ of $I_{SS}$ by $|v_{id}| = 4 V_T \approx 100\text{ mV}$. In a square-law MOSFET pair ($k_n = \mu_n C_{ox} W/L$), balanced quiescent overdrive is $V_{ov0} = \sqrt{I_{SS} / k_n}$ (at $I_{D1} = I_{D2} = I_{SS}/2$), and full current steering completes abruptly at $|v_{id}| = \sqrt{2}\,V_{ov0}$:

$$I_{D1} - I_{D2} = \frac{1}{2} k_n v_{id}\sqrt{\frac{4 I_{SS}}{k_n} - v_{id}^2} \qquad \left(|v_{id}| \le \sqrt{2}\,V_{ov0}\right).$$

Because $V_{ov0}$ can be sized to $200\text{–}400\text{ mV}$, MOSFET differential pairs offer wider linear input ranges than BJTs at the price of lower transconductance per milliampere.

## 2. Differential vs. Common-Mode Excitation and Input Offset Voltage

Any two input signals $(v_1, v_2)$ decompose uniquely into a differential component $v_{id} = v_1 - v_2$ and a common-mode component $v_{ic} = (v_1 + v_2)/2$ such that $v_1 = v_{ic} + v_{id}/2$ and $v_2 = v_{ic} - v_{id}/2$. Ideally, the pair amplifies only $v_{id}$ and rejects $v_{ic}$ completely. In practice, finite tail resistance $R_{SS}$ admits nonzero common-mode gain $A_{cm}$, while tiny random mismatches in threshold voltage $\Delta V_{th}$, aspect ratio $\Delta(W/L)$, or load resistance $\Delta R_D$ both convert common-mode swings into differential output error and create a nonzero DC input offset voltage $V_{OS}$.

## First-Principles Derivation

### A. Half-Circuit Bisection Theorem for Differential Gain $A_{dm}$

Consider a symmetric resistive-load MOSFET differential pair ($M_1 = M_2$ with transconductance $g_m$ and output resistance $r_o$, matched drain loads $R_{D1} = R_{D2} = R_D$, and tail resistance $R_{SS}$). Apply pure antisymmetric excitation $v_1 = +v_{id}/2$, $v_2 = -v_{id}/2$ (so $v_{ic} = 0$). Writing KCL at the shared tail node $v_t$ (neglecting body effect for clarity, or folding $g_{mb}$ into $g_m$ for the common-mode path):

$$\frac{v_t}{R_{SS}} = g_m\left(v_1 - v_t\right) + \frac{v_{o1} - v_t}{r_o} + g_m\left(v_2 - v_t\right) + \frac{v_{o2} - v_t}{r_o}.$$

Since the network is invariant under swapping sides $1 \leftrightarrow 2$ while reversing input sign flips all small-signal responses ($v_{o2} = -v_{o1}$ and $v_1 + v_2 = 0$), the input and drain terms cancel identically:

$$\left(\frac{1}{R_{SS}} + 2 g_m + \frac{2}{r_o}\right) v_t = 0 \implies v_t = 0.$$

The shared tail node is therefore an **exact virtual AC ground** for differential signals regardless of the finite value of $R_{SS}$! Splitting the circuit down its axis of symmetry isolates two identical common-source half-circuits with grounded sources:

$$v_{o1} = -g_m\left(R_D \parallel r_o\right)\frac{v_{id}}{2}, \qquad v_{o2} = +g_m\left(R_D \parallel r_o\right)\frac{v_{id}}{2}.$$

Taking the full differential output $v_{od} = v_{o1} - v_{o2}$ vs. single-ended output $v_{o2}$ gives:

$$A_{dm} = \frac{v_{od}}{v_{id}} = -g_m\left(R_D \parallel r_o\right) \quad\left(\left|A_{dm}\right| = g_m(R_D \parallel r_o)\right), \qquad A_{dm,\text{se}} = \frac{v_{o2}}{v_{id}} = +\frac{1}{2} g_m\left(R_D \parallel r_o\right).$$

### B. Common-Mode Half-Circuit, $A_{cm}$, and CMRR Derivation

Now apply pure symmetric excitation $v_1 = v_2 = v_{ic}$ ($v_{id} = 0$). Symmetry forces identical branch currents $i_{d1} = i_{d2}$, so splitting the tail resistor $R_{SS}$ into two parallel resistors of value $2 R_{SS}$ carries zero current across the bisecting wire. Each common-mode half-circuit is a source-degenerated common-source stage with source resistance $2 R_{SS}$! For $r_o \gg R_D$ (and neglecting $g_{mb}$), the drain current in each branch is $i_d = \frac{g_m v_{ic}}{1 + 2 g_m R_{SS}}$, yielding the single-ended common-mode gain:

$$A_{cm} = \frac{v_{oc}}{v_{ic}} = -\frac{g_m R_D}{1 + 2 g_m R_{SS}} = -\frac{R_D}{1/g_m + 2 R_{SS}} \approx -\frac{R_D}{2 R_{SS}} \qquad (2 g_m R_{SS} \gg 1).$$

Comparing differential gain to common-mode gain defines two standard CMRR conventions—both of which scale linearly with $g_m R_{SS}$:

- **Differential-to-common-mode ratio (using full $|A_{dm}| = g_m R_D$ vs. $|A_{cm}|$):**
  $$\text{CMRR} = \left|\frac{A_{dm}}{A_{cm}}\right| = 1 + 2 g_m R_{SS} \approx 2 g_m R_{SS}.$$
- **Single-ended output CMRR (using $|A_{dm,\text{se}}| = \frac{1}{2} g_m R_D$ vs. $|A_{cm}|$):**
  $$\text{CMRR}_{\text{se}} = \left|\frac{A_{dm,\text{se}}}{A_{cm}}\right| = \frac{1 + 2 g_m R_{SS}}{2} \approx g_m R_{SS}.$$

When taking a truly differential output $v_{od} = v_{o1} - v_{o2}$, perfectly matched loads yield $A_{cm \to dm} = 0$. In real hardware, however, a drain-load mismatch $R_{D1} = R_D + \Delta R_D/2$ and $R_{D2} = R_D - \Delta R_D/2$ converts the equal common-mode tail currents $i_d = \frac{g_m v_{ic}}{1 + 2 g_m R_{SS}}$ into a differential error $v_{od,\text{cm}} = -i_d (R_{D1} - R_{D2}) = -i_d \Delta R_D$:

$$A_{cm \to dm} = \frac{v_{od,\text{cm}}}{v_{ic}} = -\frac{g_m \Delta R_D}{1 + 2 g_m R_{SS}} \approx -\frac{\Delta R_D}{2 R_{SS}} \implies \text{CMRR}_{\text{diff}} = \left|\frac{A_{dm}}{A_{cm \to dm}}\right| = \frac{1 + 2 g_m R_{SS}}{\Delta R_D / R_D} \approx \frac{2 g_m R_{SS}}{\Delta R_D / R_D}.$$

Maximizing differential CMRR therefore demands BOTH high tail resistance $R_{SS}$ (typically a cascode current source) AND tight load matching $\Delta R_D / R_D$.

### C. Input-Referred Offset Voltage $V_{OS}$ from $\Delta V_{th}$, $\Delta(W/L)$, and $\Delta R_D$

Define the input offset voltage $V_{OS} = V_{G1} - V_{G2}$ required to force zero differential output ($V_{O1} = V_{O2} \implies I_{D1} R_{D1} = I_{D2} R_{D2}$). Writing $R_{D1,2} = R_D \pm \Delta R_D / 2$, $k_{1,2} = k \pm \Delta k / 2$ (where $\Delta k / k = \Delta(W/L)/(W/L)$), $V_{th1,2} = V_{th} \pm \Delta V_{th}/2$, and $I_{D1,2} = I_D \pm \Delta I_D / 2$, zero output requires $\frac{\Delta I_D}{I_D} = -\frac{\Delta R_D}{R_D}$ to first order. Inverting the saturation law $V_{GS} = V_{th} + \sqrt{2 I_D / k}$ and expanding differentials around the nominal point $(I_D, k, V_{ov})$ gives:

$$dV_{GS} = dV_{th} + \frac{V_{ov}}{2}\left(\frac{dI_D}{I_D} - \frac{dk}{k}\right).$$

Taking the difference $V_{OS} = V_{GS1} - V_{GS2}$ and substituting $\Delta I_D / I_D = -\Delta R_D / R_D$ proves the systematic/worst-case MOSFET input offset formula:

$$V_{OS} = \Delta V_{th} - \frac{V_{ov}}{2}\left(\frac{\Delta R_D}{R_D} + \frac{\Delta(W/L)}{W/L}\right), \qquad \left|V_{OS,\max}\right| = \left|\Delta V_{th}\right| + \frac{V_{ov}}{2}\left(\left|\frac{\Delta R_D}{R_D}\right| + \left|\frac{\Delta(W/L)}{W/L}\right|\right).$$

For independent zero-mean Gaussian mismatches, variances add in quadrature: $\sigma_{V_{OS}}^2 = \sigma_{V_{th}}^2 + \left(\frac{V_{ov}}{2}\right)^2\left[\left(\frac{\sigma_{R_D}}{R_D}\right)^2 + \left(\frac{\sigma_{W/L}}{W/L}\right)^2\right]$. In a BJT differential pair, $V_{BE} = V_T \ln(I_C / I_S)$ replaces $V_{ov}/2$ with $V_T$:

$$V_{OS,\text{BJT}} \approx V_T\left(\frac{\Delta R_C}{R_C} + \frac{\Delta I_S}{I_S}\right),$$

explaining why BJT input stages achieve lower random offset ($V_T \approx 25.85\text{ mV}$) than strong-inversion MOSFET pairs ($V_{ov}/2 \approx 100\text{–}200\text{ mV}$).

## Quantitative Scaling & Regime Comparison

| Differential Topology | Linear Input Range | Differential Gain $|A_{dm}|$ | Common-Mode / Mismatch CMRR | Dominant Offset Term $V_{OS}$ |
| --- | --- | --- | --- | --- |
| Resistive-load BJT pair | $|v_{id}| \lesssim 2 V_T$ ($\sim 50\text{ mV}$) | $g_m (R_C \parallel r_o)$ | $\frac{1 + 2 g_m R_{EE}}{\Delta R_C / R_C}$ (diff.) | $V_T(\Delta R_C/R_C + \Delta I_S/I_S)$ (lowest) |
| Resistive-load MOS pair | $|v_{id}| \lesssim \sqrt{2}\,V_{ov0}$ | $g_m (R_D \parallel r_o)$ | $\frac{1 + 2 g_m R_{SS}}{\Delta R_D / R_D}$ (diff.); $g_m R_{SS}$ (SE) | $\Delta V_{th} + \frac{V_{ov}}{2}(\Delta R_D/R_D + \Delta(W/L)/(W/L))$ |
| Active-mirror-load MOS pair | $|v_{id}| \lesssim \sqrt{2}\,V_{ov0}$ | $g_{m1}(r_{on} \parallel r_{op})$ (single-ended) | $\approx 2 g_{m1} R_{SS} \cdot g_{m3} r_{o3}$ (ideally) | Adds mirror $\Delta V_{th,p}$ scaled by $g_{m3}/g_{m1}$ |
| Source-degenerated MOS pair | Expanded by $(1 + g_m R_S)$ | $\frac{g_m R_D}{1 + g_m R_S}$ (reduced) | High if $R_S$ resistors match closely | Adds $\Delta R_S / R_S$ mismatch error |

## 3. Worked Example: Synthetic CMOS Differential Pair Gain, CMRR, and Offset

Consider a synthetic NMOS differential pair ($I_{SS} = 0.800\text{ mA}$, $k_n = 4.00\text{ mA/V}^2$, $R_D = 5.00\text{ k}\Omega$, $R_{SS} = 100\text{ k}\Omega$, neglecting $r_o$):

1. **Overdrive and transconductance:** Each device carries $I_D = 0.400\text{ mA}$, giving $V_{ov} = \sqrt{2(0.400)/4.00} = 0.4472\text{ V}$ and $g_m = \frac{2(0.400\text{ mA})}{0.4472\text{ V}} = 1.7889\text{ mS}$.
2. **Differential and common-mode gain (single-ended):** $|A_{dm,\text{se}}| = \frac{1}{2}(1.7889\text{ mS})(5.00\text{ k}\Omega) = 4.472$ (full differential $|A_{dm}| = 8.944$), while $|A_{cm}| = \frac{5.00}{1/1.7889 + 200} = \frac{5.00}{200.56} = 0.02493$.
3. **CMRR:** Single-ended $\text{CMRR}_{\text{se}} = \frac{4.472}{0.02493} = 179.4$ ($45.08\text{ dB}$). With full differential output under $1.5\%$ load mismatch ($\Delta R_D / R_D = 0.015$), $\text{CMRR}_{\text{diff}} = \frac{1 + 2(1.7889)(100)}{0.015} = 23919$ ($87.57\text{ dB}$).
4. **Worst-case input offset ($\Delta R_D/R_D = 0.015$, $\Delta V_{th} = 2.0\text{ mV}$):** $|V_{OS}| \le 2.0 + \frac{447.2}{2}(0.015) = 2.0 + 3.354 = 5.354\text{ mV}$.

## Model Breakdown & Hardware Confounders

- **High-frequency CMRR roll-off via tail capacitance $C_{SS}$:** Parasitic drain-bulk capacitance $C_{SS}$ in parallel with $R_{SS}$ turns tail impedance into $Z_{SS}(s) = R_{SS} / (1 + s R_{SS} C_{SS})$. Above the zero frequency $f_{z,\text{cm}} = 1 / (2\pi R_{SS} C_{SS})$, $A_{cm}(s)$ rises at $+20\text{ dB/dec}$, degrading CMRR rapidly at high frequencies even when DC $R_{SS}$ is huge.
- **Input common-mode range (ICMR) collapse:** Lowering $v_{ic}$ below $V_{GS} + V_{ov,\text{tail}}$ drives the tail current source $M_{SS}$ into triode, collapsing $R_{SS}$ and CMRR; raising $v_{ic}$ too close to $V_{DD}$ pushes $M_1, M_2$ into triode.
- **Body effect on tail excursions:** Under common-mode swing, $v_t$ moves relative to ground, activating $g_{mb}$ in $M_1, M_2$ and subtly modifying $A_{cm}$.
- **Layout gradients and thermal asymmetry:** Linear oxide thickness or thermal gradients across a die create systematic $\Delta V_{th}$ unless devices use interdigitated common-centroid layouts.

All pair metrics above are synthetic teaching parameters; rail-to-rail complementary input architectures, chopper stabilization, and foundry statistical layout verification remain outside this module.
