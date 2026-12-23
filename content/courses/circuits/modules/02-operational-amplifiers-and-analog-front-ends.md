# Operational amplifiers and analog front ends

An operational amplifier (op amp) can amplify, buffer or combine sensor signals. Analyze the feedback network first, then check whether the real device can meet its input, output, bandwidth and noise requirements. The ideal equations are a useful starting model, not a datasheet or proof that a physical stage operates as intended.

## Negative feedback and closed-loop gain

An ideal op amp in its linear operating region obeys the open-loop transfer relation $V_{\mathrm{out}} = A_0(v_+ - v_-)$ with infinite open-loop gain $A_0 \to \infty$ and zero input bias currents. Under stable negative feedback, requiring a bounded output $V_{\min} < V_{\mathrm{out}} < V_{\max}$ forces the two ideal-analysis rules:

$$
\begin{aligned}
i_+ &= i_- = 0, \\
v_+ - v_- &= \frac{V_{\mathrm{out}}}{A_0} \xrightarrow{A_0 \to \infty} 0 \implies v_+ \approx v_-.
\end{aligned}
$$

For an ideal op amp in a stable negative-feedback configuration, input current is approximately zero and the input terminals sit at nearly equal voltage while the output remains within its allowed range. These assumptions let the feedback network set the gain. If the output saturates or feedback is lost, the equal-input approximation no longer applies.

For an **inverting stage** with the non-inverting input tied to reference ($v_+ = 0$), input resistor $R_{\mathrm{in}}$ from $V_{\mathrm{in}}$ to $v_-$, and feedback resistor $R_f$ from $V_{\mathrm{out}}$ to $v_-$, KCL at the virtual ground ($v_- = 0$, $i_- = 0$) gives

$$
\begin{aligned}
\frac{V_{\mathrm{in}} - 0}{R_{\mathrm{in}}} + \frac{V_{\mathrm{out}} - 0}{R_f} &= 0, \\
A_v &= \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}} = -\frac{R_f}{R_{\mathrm{in}}}, \qquad R_{\mathrm{in,stage}} = R_{\mathrm{in}}.
\end{aligned}
$$

For a **non-inverting stage** with $V_{\mathrm{in}}$ applied at $v_+$, feedback resistor $R_f$ from $V_{\mathrm{out}}$ to $v_-$, and $R_g$ from $v_-$ to reference, the resistor network acts as an unloaded divider because $i_- = 0$, and setting $v_- = v_+ = V_{\mathrm{in}}$ yields

$$
\begin{aligned}
v_- &= V_{\mathrm{out}}\,\frac{R_g}{R_f + R_g} = V_{\mathrm{in}}, \\
A_v &= \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}} = 1 + \frac{R_f}{R_g}, \qquad R_{\mathrm{in,stage}} \to \infty.
\end{aligned}
$$

The minus sign in the inverting case represents a $180^\circ$ phase reversal. Resistors must be connected in the stated topology; swapping the input and feedback roles changes the circuit.

With $R_f = 90\,\mathrm{k\Omega}$ and $R_g = 10\,\mathrm{k\Omega}$ (or $R_{\mathrm{in}} = 10\,\mathrm{k\Omega}$ in a separate inverting stage), an input $V_{\mathrm{in}} = 0.10\,\mathrm{V}$ produces

$$
\begin{aligned}
\text{Non-inverting:} &\qquad A_v = 1 + \frac{90\,\mathrm{k\Omega}}{10\,\mathrm{k\Omega}} = 10, \qquad V_{\mathrm{out}} = (10)(0.10\,\mathrm{V}) = 1.0\,\mathrm{V}, \\
\text{Inverting:} &\qquad A_v = -\frac{90\,\mathrm{k\Omega}}{10\,\mathrm{k\Omega}} = -9, \qquad V_{\mathrm{out}} = (-9)(0.10\,\mathrm{V}) = -0.90\,\mathrm{V}.
\end{aligned}
$$

If the inverting stage's supply or output range does not include $-0.90\,\mathrm{V}$ (for instance, on a single positive supply), the actual output clips and the linear gain calculation is invalid.

## Preserve a small differential signal

Many sensors encode a small wanted difference $v_d = V_+ - V_-$ on top of a larger shared common-mode voltage $v_c = (V_+ + V_-)/2$. An instrumentation amplifier is often appropriate because it offers high input impedance and specified common-mode rejection. Ideally its output follows

$$
V_{\mathrm{out}} = V_{\mathrm{ref}} + G\,(V_+ - V_-) = V_{\mathrm{ref}} + G\,v_d,
$$

where $V_{\mathrm{ref}}$ sets the output baseline and $G$ is the differential gain. (With finite common-mode rejection ratio $\mathrm{CMRR} = |A_d/A_c|$, a residual leakage term $(G/\mathrm{CMRR})\,v_c$ adds to this expression.) For a constructed $v_d = \pm 2\,\mathrm{mV}$ differential signal, gain $G = 100$ and reference $V_{\mathrm{ref}} = 1.65\,\mathrm{V}$, the two polarity extremes are

$$
\begin{aligned}
V_{\mathrm{out}}(+2\,\mathrm{mV}) &= 1.65\,\mathrm{V} + (100)(+0.002\,\mathrm{V}) = 1.85\,\mathrm{V}, \\
V_{\mathrm{out}}(-2\,\mathrm{mV}) &= 1.65\,\mathrm{V} + (100)(-0.002\,\mathrm{V}) = 1.45\,\mathrm{V}.
\end{aligned}
$$

Both values satisfy $0.2\,\mathrm{V} \le 1.45\,\mathrm{V} \le 1.85\,\mathrm{V} \le 3.1\,\mathrm{V}$ inside an assumed $0.2\text{--}3.1\,\mathrm{V}$ output window, but this arithmetic does not establish the amplifier's common-mode range, stability or output swing.

For a unipolar ADC, a reference or level shift $V_{\mathrm{ref}}$ may place a bipolar signal around midscale, but the reference must be stable and the full signal must remain inside both amplifier and converter limits. Increasing gain $G$ can improve use of the ADC range, but also amplifies input noise and offset ($G\,v_{\mathrm{os}}$) and reduces headroom. Instrumentation amplifiers cannot remove every electrode mismatch, reference error or interference source.

## Check the real operating limits

Before interpreting a gain equation, verify the active operating-envelope inequalities from the datasheet:

$$
\begin{aligned}
V_{\mathrm{cm,min}} &\le V_+, V_- \le V_{\mathrm{cm,max}} \qquad &&(\text{input common-mode range}), \\
V_{\mathrm{out,min}}(R_L) &\le V_{\mathrm{out}} \le V_{\mathrm{out,max}}(R_L) \qquad &&(\text{loaded output swing}), \\
\left|\frac{dV_{\mathrm{out}}}{dt}\right| &\le \mathrm{SR}, \qquad f_{\mathrm{sig}} \ll \frac{\mathrm{GBW}}{1 + R_f/R_g} \qquad &&(\text{slew-rate and bandwidth limits}).
\end{aligned}
$$

Check input common-mode range, output swing at the intended load, input offset and bias current, gain-bandwidth product ($\mathrm{GBW}$), noise, stability and recovery after overload. A stage can clip even when its nominal small-signal gain is correct. Cascaded stages can also amplify an offset until a later stage saturates. Power-supply bypassing and layout affect behavior that a resistor-only model omits.

State the signal range, reference, load and bandwidth at each stage. For human-connected equipment, electrical isolation and applicable safety requirements need qualified design review; this synthetic course example does not specify or validate a patient-connected circuit. The later feedback and differential-signal lessons develop finite gain, bias, common-mode range and interface imbalance in more detail.
