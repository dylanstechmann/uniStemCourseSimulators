# Operational Amplifiers: Virtual Short, Standard Topologies, and Finite-Gain Error

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Ideal Op-Amp Model and Negative Feedback

An **operational amplifier (op-amp)** is an active high-gain differential voltage-controlled voltage source whose linear operating region obeys $v_{\text{out}} = A_0(v_+ - v_-)$ (also written $A_{\text{ol}}(v_+ - v_-)$) whenever output voltage stays strictly within its power-supply saturation bounds $-V_{\text{sat}} \le v_{\text{out}} \le +V_{\text{sat}}$. A linear finite-parameter op-amp macro-model adds differential input resistance $r_d$ between $v_+$ and $v_-$ and open-loop output resistance $r_o$ in series with the controlled source $A_0(v_+ - v_-)$.

In the **ideal op-amp limit** ($A_0 \to \infty$, $r_d \to \infty$, $r_o \to 0$), two golden rules emerge *when and only when* negative feedback returns a fraction of $v_{\text{out}}$ to the inverting input $v_-$ and keeps the output unsaturated:
1. **Zero input current:** $i_+ = i_- = 0$ (enforced by $r_d \to \infty$).
2. **Virtual short:** $v_+ = v_-$ (enforced because finite $v_{\text{out}}$ divided by $A_0 \to \infty$ forces differential input error $v_d = v_+ - v_- = v_{\text{out}} / A_0 \to 0$).

Note that the op-amp's internal output stage draws or sinks current freely from its hidden DC power rails; therefore **never write KCL at the op-amp output pin** unless the unknown op-amp output current $i_{\text{out}}$ is explicitly included. Without negative feedback (open loop or net positive feedback), any infinitesimal differential offset drives $v_{\text{out}}$ straight into rail saturation $\pm V_{\text{sat}}$ and invalidates $v_+ = v_-$.

## 2. Canonical Single-Stage Ideal Topologies

Applying KCL at the inverting input ($i_- = 0$) with $v_- = v_+$ gives exact ideal closed-loop gains $G_\infty$:
- **Inverting amplifier** ($v_+ = 0$, input $v_{\text{in}}$ via $R_1$, feedback $R_f$):
  $$G_{\infty,\text{inv}} = \frac{v_{\text{out}}}{v_{\text{in}}} = -\frac{R_f}{R_1}, \qquad R_{\text{in,port}} = R_1.$$
- **Non-inverting amplifier** ($v_+ = v_{\text{in}}$, feedback divider $R_f, R_g$ from $v_{\text{out}}$ to ground):
  $$G_{\infty,\text{non}} = \frac{v_{\text{out}}}{v_{\text{in}}} = 1 + \frac{R_f}{R_g}, \qquad R_{\text{in,port}} \to \infty.$$
- **Unity-gain voltage follower** ($R_f = 0$, $R_g \to \infty$): $G_\infty = +1$, isolating high-impedance dividers from heavy loads.
- **Weighted summing amplifier** (inputs $v_1, \dots, v_K$ via $R_1, \dots, R_K$ into virtual ground $v_- = 0$):
  $$v_{\text{out}} = -R_f \sum_{k=1}^{K} \frac{v_k}{R_k}.$$
- **Difference amplifier** ($v_-$ connected via $R_1$ to $v_1$ and via $R_f$ to $v_{\text{out}}$; $v_+$ fed from $v_2$ via divider $R_3, R_4$ to ground): when matched ($R_f / R_1 = R_4 / R_3$), $v_{\text{out}} = \frac{R_f}{R_1}(v_2 - v_1)$.

## 3. First-Principles Derivation: Finite-$A_0$ Gain Error, Feedback Impedance Modification, and Difference-Amplifier CMRR Sensitivity

### 3.1 Exact Closed-Loop Gain Error Under Finite Open-Loop Gain $A_0$

Drop the ideal virtual-short assumption and retain finite $A_0 < \infty$ (with $r_d \to \infty$ and $r_o = 0$). First analyze the **non-inverting stage**: the feedback voltage divider fixes $v_- = \beta v_{\text{out}}$, where the feedback fraction is $\beta = \frac{R_g}{R_f + R_g} = \frac{1}{G_\infty}$. Substituting $v_+ = v_{\text{in}}$ and $v_- = \beta v_{\text{out}}$ into $v_{\text{out}} = A_0(v_+ - v_-)$ yields:

$$v_{\text{out}} = A_0\left(v_{\text{in}} - \beta v_{\text{out}}\right) \implies (1 + A_0 \beta)\,v_{\text{out}} = A_0 v_{\text{in}}.$$

Dividing numerator and denominator by $A_0 \beta$ and recognizing $G_\infty = 1 / \beta$ proves the exact **finite-gain closed-loop formula**:

$$G_{\text{cl,non}} = \frac{A_0}{1 + A_0 \beta} = \frac{G_\infty}{1 + G_\infty / A_0}.$$

Now perform the exact KCL derivation for the **inverting stage** ($v_+ = 0 \implies v_- = -v_{\text{out}} / A_0$):

$$\frac{v_{\text{in}} - v_-}{R_1} + \frac{v_{\text{out}} - v_-}{R_f} = 0 \implies \frac{v_{\text{in}}}{R_1} + \frac{v_{\text{out}}}{R_f} = v_-\left(\frac{1}{R_1} + \frac{1}{R_f}\right) = -\frac{v_{\text{out}}}{A_0}\left(\frac{R_1 + R_f}{R_1 R_f}\right).$$

Multiplying by $R_f$ and collecting $v_{\text{out}}$ terms isolates the exact inverting closed-loop gain:

$$G_{\text{cl,inv}} = \frac{v_{\text{out}}}{v_{\text{in}}} = \frac{-R_f / R_1}{1 + \frac{1 + R_f / R_1}{A_0}} = \frac{G_{\infty,\text{inv}}}{1 + \frac{1}{A_0 \beta}}, \qquad \frac{1}{\beta} \equiv 1 + \frac{R_f}{R_1}.$$

Notice a crucial distinction: in both stages, the denominator is $1 + 1/(A_0 \beta)$, where $L_0 \equiv A_0 \beta$ is the dimensionless **loop gain** and $1/\beta = 1 + R_f/R_1$ is the **noise gain** (which equals $|G_{\infty,\text{inv}}| + 1$, *not* $|G_{\infty,\text{inv}}|$!). Expanding for large $L_0 \gg 1$ shows that fractional closed-loop gain error scales strictly inversely with loop gain:

$$\frac{G_{\text{cl}} - G_\infty}{G_\infty} = -\frac{1}{1 + A_0 \beta} \approx -\frac{1}{A_0 \beta}.$$

As $A_0 \to \infty$ at fixed $\beta > 0$, $G_{\text{cl}} \to G_\infty$ and $v_+ - v_- = v_{\text{out}}/A_0 \to 0$, rigorously proving the ideal virtual-short limit.

### 3.2 Input and Output Impedance Modification by Negative Feedback

Retain both finite differential input resistance $r_d$ and finite open-loop output resistance $r_o$ in the non-inverting stage (assume $R_f + R_g \gg r_o$ so feedback-network loading of $r_o$ is negligible):

1. **Closed-loop input resistance $R_{\text{in,cl}}$ (series-shunt feedback):** Apply a test voltage $v_t$ to the non-inverting terminal $v_+$. The input current entering $v_+$ is $i_t = (v_+ - v_-) / r_d = v_d / r_d$. Because $v_{\text{out}} = A_0 v_d$ and $v_- = \beta v_{\text{out}} = A_0 \beta v_d$, writing $v_t = v_d + v_- = (1 + A_0 \beta) v_d$ gives:
   $$R_{\text{in,cl}} = \frac{v_t}{i_t} = \frac{(1 + A_0 \beta)\,v_d}{v_d / r_d} = r_d\,(1 + A_0 \beta).$$
   Negative feedback multiplies differential input resistance by the **return difference** $(1 + A_0 \beta)$—boosting a $1\text{ M}\Omega$ input stage at $L_0 = 500$ to over $500\text{ M}\Omega$!
2. **Closed-loop output resistance $R_{\text{out,cl}}$:** Zero the independent input ($v_{\text{in}} = 0 \implies v_+ = 0$) and apply a test voltage $v_t$ directly to the output node, drawing test current $i_t$ *into* the output node (with $r_d \to \infty$ so $v_- = \beta v_t$). The internal dependent source becomes $A_0(0 - \beta v_t) = -A_0 \beta v_t$, so current entering $r_o$ is
   $$i_t = \frac{v_t - (-A_0 \beta v_t)}{r_o} = \frac{v_t\,(1 + A_0 \beta)}{r_o} \implies R_{\text{out,cl}} = \frac{v_t}{i_t} = \frac{r_o}{1 + A_0 \beta}.$$
   Negative feedback slashes output resistance by the exact same factor $(1 + A_0 \beta)$—turning a $150\ \Omega$ raw output stage at $L_0 = 500$ into a stiff $0.30\ \Omega$ voltage source!
3. **Inverting summing-node impedance:** For the inverting amplifier ($v_+ = 0$, $r_d \to \infty$), applying a test voltage $v_t$ at node $v_-$ produces $v_{\text{out}} = -A_0 v_t$ (assuming $r_o \ll R_f$), so current entering $R_f$ is $i_f = \frac{v_t - (-A_0 v_t)}{R_f} = \frac{1 + A_0}{R_f}\,v_t$. Thus the virtual-ground node presents tiny impedance $R_{\text{sum}} = \frac{R_f}{1 + A_0}$, and total port input resistance is $R_{\text{in,port}} = R_1 + \frac{R_f}{1 + A_0} \to R_1$.

### 3.3 Difference-Amplifier Resistor-Mismatch CMRR Sensitivity

Even with an *ideal* op-amp ($A_0 \to \infty$), resistor tolerance errors degrade a difference amplifier's ability to reject common-mode interference. Applying superposition to the ideal difference stage gives:

$$v_{\text{out}} = \left(1 + \frac{R_f}{R_1}\right)\left(\frac{R_4}{R_3 + R_4}\right)v_2 - \frac{R_f}{R_1}\,v_1.$$

Decompose the two inputs into common-mode and differential components: $v_1 = v_{\text{cm}} - \frac{1}{2} v_d$ and $v_2 = v_{\text{cm}} + \frac{1}{2} v_d$. Collecting coefficients of $v_{\text{cm}}$ yields the exact **common-mode gain**:

$$A_{\text{cm}} = \left(1 + \frac{R_f}{R_1}\right)\frac{R_4}{R_3 + R_4} - \frac{R_f}{R_1} = \frac{R_1 R_4 - R_3 R_f}{R_1(R_3 + R_4)}.$$

Notice $A_{\text{cm}} = 0$ if and only if $R_4 / R_3 = R_f / R_1 \equiv K$. Now introduce a small fractional bridge-ratio mismatch $\varepsilon$ such that $R_4 / R_3 = K(1 + \varepsilon)$ with $|\varepsilon| \ll 1$. Substituting $R_4 = K(1 + \varepsilon) R_3$ into $A_{\text{cm}}$ and noting differential gain $A_d \approx K$ yields:

$$A_{\text{cm}} = \frac{K\,\varepsilon}{1 + K(1 + \varepsilon)} \approx \frac{K\,\varepsilon}{1 + K} \implies \text{CMRR}_{\text{res}} = \left|\frac{A_d}{A_{\text{cm}}}\right| \approx \frac{1 + K}{|\varepsilon|}.$$

Consequently, for a unity-gain difference stage ($K = 1$) built from $1\%$ discrete resistors (worst-case ratio mismatch $|\varepsilon| \approx 0.04$), circuit CMRR collapses to $(1 + 1) / 0.04 = 50$ ($34\text{ dB}$) regardless of how large the op-amp's internal CMRR is!

## 4. Quantitative Scaling and Regime Comparison

| Op-Amp Operating Regime | Loop Gain $L_0 = A_0 \beta$ | Fractional Gain Error $|(G_{\text{cl}}-G_\infty)/G_\infty|$ | Impedance Scaling Factor | Dominant Behavior & Design Rule |
| --- | --- | --- | --- | --- |
| Ideal virtual-short limit | $L_0 \to \infty$ | $0\%$ | $R_{\text{in}} \to \infty$, $R_{\text{out}} \to 0$ | Exact resistor-ratio gain; valid when $L_0 \ge 10^3$ |
| Precision feedback regime | $L_0 = 500\text{–}5000$ | $0.02\%\text{–}0.20\%$ | $501\times\text{–}5001\times$ | Gain accuracy dominated by external resistor tolerances |
| Moderate loop gain | $L_0 = 50\text{–}100$ | $0.99\%\text{–}1.96\%$ | $51\times\text{–}101\times$ | Noticeable DC gain droop; account for $1/(1 + 1/L_0)$ |
| Low loop gain (high $G_\infty$ or high $f$) | $L_0 = 10$ | $9.09\%$ | $11\times$ | Virtual short degrades severely ($v_d = 0.1\,v_-$) |
| Unity-gain buffer ($\beta = 1$) | $L_0 = A_0$ (maximal) | $1 / (1 + A_0)$ | Maximal $R_{\text{in}}$, minimal $R_{\text{out}}$ | Highest accuracy & bandwidth; isolates dividers |
| Rail-saturated / positive feedback | Feedback broken | Nonlinear clipping at $\pm V_{\text{sat}}$ | Output pinned to supply rail | Virtual short invalid; acts as comparator / latch |

## 5. Worked Example: Finite-Gain Error in an Inverting Amplifier

An inverting stage uses $R_1 = 2.00\text{ k}\Omega$, $R_f = 38.0\text{ k}\Omega$, and finite open-loop gain $A_0 = 2000$ (with $r_d \to \infty$, $r_o = 0$, rails $\pm 15\text{ V}$) driven by $v_{\text{in}} = 0.500\text{ V}$.

1. **Ideal closed-loop gain and output:**
   $$G_{\infty,\text{inv}} = -\frac{38.0}{2.00} = -19.00, \qquad v_{\text{out,ideal}} = (-19.00)(0.500) = -9.500\text{ V}.$$
2. **Noise gain and loop gain:** Although signal gain magnitude is $19.00$, the feedback fraction is $\beta = R_1 / (R_1 + R_f) = 2.00 / 40.0 = 0.0500$, giving noise gain $1/\beta = 20.00$ and loop gain $L_0 = A_0 \beta = 2000 / 20.00 = 100.0$.
3. **Actual finite-gain output and differential error:**
   $$G_{\text{cl}} = \frac{-19.00}{1 + 20.00 / 2000} = \frac{-19.00}{1.010} = -18.812, \qquad v_{\text{out}} = (-18.812)(0.500) = -9.406\text{ V}.$$
   The fractional gain error is $(18.812 - 19.00) / 19.00 = -0.990\%$, and the non-zero virtual-ground error voltage is $v_- = -v_{\text{out}} / A_0 = +4.703\text{ mV}$. Because $|v_{\text{out}}| = 9.406\text{ V} < 15.0\text{ V}$, the stage stays safely inside its linear unsaturated region.

## 6. Model Breakdown, Bench Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Bench Confounders

1. **Frequency-dependent open-loop gain (GBWP):** Real internally compensated op-amps roll off above a dominant pole as $|A_{\text{ol}}(f)| \approx \text{GBWP} / f$. Consequently, loop gain shrinks with frequency as $L(f) = \beta\,\text{GBWP} / f$, cutting closed-loop $-3\text{ dB}$ bandwidth to $f_{\text{cl}} = \beta\,\text{GBWP}$—high closed-loop gain directly sacrifices bandwidth.
2. **Slew-rate limiting ($\text{SR}$):** Even inside small-signal bandwidth, internal tail-current limits cap maximum output slope $|dv_{\text{out}}/dt| \le \text{SR}$. A sinusoid $V_p \sin(2\pi f t)$ distorts into a triangular wave whenever $2\pi f V_p > \text{SR}$.
3. **Input offset voltage $V_{\text{os}}$ and bias currents $I_B$:** Internal transistor mismatch creates an equivalent DC offset $V_{\text{os}}$ (typically $0.1\text{–}5\text{ mV}$) that multiplies by the full **noise gain** $1/\beta = 1 + R_f/R_1$ at the output, while bias currents $I_{B+}, I_{B-}$ produce asymmetric DC voltage drops across $R_1 \parallel R_f$ unless balanced by a compensating resistor at $v_+$.
4. **Rail saturation and phase-margin instability:** Driving heavy capacitive loads across $r_o$ introduces an extra feedback pole that erodes phase margin and induces ringing or oscillation, while exceeding $\pm V_{\text{sat}}$ breaks negative feedback completely.

### 6.2 Scope Boundaries

This static linear op-amp analysis excludes dynamic Bode frequency compensation, noise spectral density budgeting, integrated-circuit transistor layout, UL/IEC isolation amplifiers, and clinical bioinstrumentation (such as patient-connected ECG front ends).
