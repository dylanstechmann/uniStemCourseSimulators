# Feedback, finite gain, bias and output range

## Learning objectives

1. Derive closed-loop response from a finite open-loop amplifier model.
2. Calculate selected bias-current and input-error contributions with consistent signs.
3. Check linear output and input-range assumptions before applying virtual-short reasoning.

## The virtual short is a conclusion

An ideal operational-amplifier approximation often uses nearly equal input voltages ($v_+ \approx v_-$) under negative feedback. That is a consequence of a sufficiently large open-loop gain $A$ and a valid linear operating state, not a physical wire connecting the two inputs. Positive feedback, output saturation or an invalid input range can defeat that approximation. Zero ideal input current and equal input voltage are separate model assumptions.

Construct a synthetic non-inverting amplifier. Its positive input receives $V_{\mathrm{in}}$; its negative input receives a fraction $\beta$ of the output through feedback resistor $R_f = 90\,\mathrm{k\Omega}$ from output and $R_g = 10\,\mathrm{k\Omega}$ to return. Neglecting input currents, the feedback factor and static finite-gain loop relation are

$$
\begin{aligned}
\beta &= \frac{R_g}{R_f + R_g} = \frac{10\,\mathrm{k\Omega}}{90\,\mathrm{k\Omega} + 10\,\mathrm{k\Omega}} = 0.10, \\
V_{\mathrm{out}} &= A\,(V_+ - V_-) = A\,(V_{\mathrm{in}} - \beta V_{\mathrm{out}}).
\end{aligned}
$$

Solving explicitly for $V_{\mathrm{out}}$ yields the exact finite-gain closed-loop transfer function, with $A = 1000$ and loop gain $A\beta = 100$:

$$
\begin{aligned}
(1 + A\beta)\,V_{\mathrm{out}} &= A\,V_{\mathrm{in}} \implies
A_{\mathrm{cl}} = \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}} = \frac{A}{1 + A\beta} = \frac{1}{\beta}\left(\frac{1}{1 + \frac{1}{A\beta}}\right), \\
A_{\mathrm{cl}} &= \frac{1000}{1 + 1000(0.10)} = \frac{1000}{101} \approx 9.900990, \qquad
A_{\mathrm{cl,ideal}} = \lim_{A \to \infty} A_{\mathrm{cl}} = \frac{1}{\beta} = 10.
\end{aligned}
$$

At $V_{\mathrm{in}} = 50\,\mathrm{mV}$, the finite-model output and residual differential input voltage $v_d = V_+ - V_-$ are

$$
\begin{aligned}
V_{\mathrm{out}} &= \frac{1000}{101}\,(50\,\mathrm{mV}) \approx 495.049505\,\mathrm{mV}, \\
v_d &= V_{\mathrm{in}} - \beta V_{\mathrm{out}} = \frac{V_{\mathrm{out}}}{A} \approx \frac{495.049505\,\mathrm{mV}}{1000} \approx 0.495050\,\mathrm{mV},
\end{aligned}
$$

small compared with $50\,\mathrm{mV}$ but strictly nonzero. These numbers define a teaching model rather than a particular amplifier's measured specifications.

The [Texas Instruments specification guide](https://www.ti.com/lit/an/sloa011b/sloa011b.pdf) is a link-only reference for distinguishing input current, input range, output swing and finite gain. No manufacturer circuit drawing, table or example was imported. The following connection map and values are original, and the named document is not a component recommendation or validation.

```text
input voltage ---> positive input
output -- Rf -- negative input -- Rg -- return
```

Description: the positive input receives the supplied voltage. A divider from output through Rf to the negative input and then Rg to return supplies negative feedback. The amplifier output responds to positive minus negative input under the stated model. The text map shows connections rather than actual wiring, dimensions or device pin numbers.

## Finite feedback error

The fractional closed-loop gain error relative to the infinite-gain limit $1/\beta$ depends solely on the loop gain $A\beta$:

$$
\varepsilon_G = \frac{A_{\mathrm{cl}} - 1/\beta}{1/\beta} = \frac{A\beta}{1 + A\beta} - 1 = -\frac{1}{1 + A\beta} = -\frac{1}{101} \approx -0.009901 \;\;(-0.9901\%).
$$

The gain error relative to the ideal value is about $0.9901\%$ in this selected example. Increasing $A$ reduces $|\varepsilon_G|$ if $\beta$ and the linear model remain valid. Because $A(j\omega)$ can vary strongly with frequency, a large DC gain does not establish the same closed-loop error or stability over an arbitrary bandwidth. Dynamic poles and phase margin require an additional model.

Similarly, the negative input sits approximately at $V_+$ only while feedback can generate the necessary output. The equal-input shortcut must not be applied first and then used to prove an output already beyond the allowed range. Solve the requested operating point, check the assumptions and replace the linear model if the checks fail.

## Bias current sees source resistance

Now isolate a positive-input bias contribution. Stipulate a bias current $I_b = 10\,\mathrm{nA} = 10 \times 10^{-9}\,\mathrm{A}$ flowing into the positive input terminal from a source resistance $R_s = 200\,\mathrm{k\Omega} = 2 \times 10^5\,\Omega$, with other bias contributions temporarily excluded. The current drawn through $R_s$ lowers the positive-input node voltage, and closed-loop gain multiplies that signed input shift:

$$
\begin{aligned}
\Delta V_+ &= -I_b R_s = -(10 \times 10^{-9}\,\mathrm{A})(200 \times 10^3\,\Omega) = -2.0\,\mathrm{mV}, \\
\Delta V_{\mathrm{out,bias}} &= A_{\mathrm{cl}}\,\Delta V_+ = \frac{1000}{101}\,(-2.0\,\mathrm{mV}) \approx -19.80198\,\mathrm{mV}.
\end{aligned}
$$

That sign follows the declared current direction. A different device can have currents of different polarity or matching behavior, so “bias current adds a positive offset” is not a universal rule. In the full circuit, negative-input bias current $I_{b-}$ also flows through the feedback network's parallel Thévenin resistance $R_- = R_f \parallel R_g$, giving the combined input-referred shift

$$
\begin{aligned}
R_- &= R_f \parallel R_g = \frac{(90\,\mathrm{k\Omega})(10\,\mathrm{k\Omega})}{90\,\mathrm{k\Omega} + 10\,\mathrm{k\Omega}} = 9\,\mathrm{k\Omega}, \\
\Delta V_{\mathrm{in,bias}} &= -I_{b+} R_s + I_{b-} (R_f \parallel R_g).
\end{aligned}
$$

Input offset voltage $V_{\mathrm{os}}$ and bias-current-induced voltage are distinct contributions and should not be counted twice. If equal currents enter both inputs ($I_{b+} = I_{b-}$) and the effective resistances seen by those inputs are matched ($R_s = R_f \parallel R_g$), their effects can partly cancel in an appropriate model. Here $R_f \parallel R_g = 9\,\mathrm{k\Omega}$ sits far below the example's $200\,\mathrm{k\Omega}$ source resistance. Matching is a conditional analytical result, not permission to assume a high-impedance sensor already has that balance.

## Check ranges separately

Stipulate a phenomenological output limit from $-0.80\,\mathrm{V}$ to $+0.80\,\mathrm{V}$, while both input terminals must remain between $-0.20\,\mathrm{V}$ and $+0.20\,\mathrm{V}$ for the selected model. With no offsets or bias errors, the linear output and input gates require

$$
\begin{aligned}
|V_{\mathrm{out}}| &\le 0.80\,\mathrm{V} \implies |V_{\mathrm{in}}| \le \frac{0.80\,\mathrm{V}}{1000/101} = 0.0808\,\mathrm{V} = 80.8\,\mathrm{mV}, \\
|V_+| &= |V_{\mathrm{in}}| \le 80.8\,\mathrm{mV} < 200\,\mathrm{mV}, \qquad |V_-| = |\beta V_{\mathrm{out}}| \le 80.0\,\mathrm{mV} < 200\,\mathrm{mV}.
\end{aligned}
$$

Thus the maximum positive input compatible with the finite linear output bound is $0.0808\,\mathrm{V}$ ($80.8\,\mathrm{mV}$), and both input terminals also clear their $\pm 0.20\,\mathrm{V}$ range at that boundary.

At a larger positive input (for example, $V_{\mathrm{in}} = 0.10\,\mathrm{V}$, where the linear formula would demand $0.990\,\mathrm{V} > 0.80\,\mathrm{V}$), a hard-clamp teaching model reports $V_{\mathrm{out}} = +0.80\,\mathrm{V}$, breaking the linear feedback relation:

$$
V_{\mathrm{out,sat}} = +0.80\,\mathrm{V} \implies V_- = \beta V_{\mathrm{out,sat}} = 0.080\,\mathrm{V}, \qquad
A(V_{\mathrm{in}} - V_-) = 1000(0.10 - 0.080) = 20\,\mathrm{V} \ne 0.80\,\mathrm{V}.
$$

The original linear relation no longer describes the saturated state. Real recovery, output current limits, slew behavior and supply conditions require specifications not supplied by a static clamp. A clipping plateau therefore does not establish the amplifier's unclipped gain from plateau slope.

## Worked example

Use the divider to find $\beta = 0.10$, then solve the finite open-loop equation $V_{\mathrm{out}} = A(V_{\mathrm{in}} - \beta V_{\mathrm{out}})$ before substituting $V_{\mathrm{in}} = 50\,\mathrm{mV}$. Compare finite gain ($9.900990$) with ideal gain ($10$) and calculate the residual input difference ($0.495050\,\mathrm{mV}$). Isolate the declared positive-input bias drop ($-2\,\mathrm{mV}$ at input, $-19.80198\,\mathrm{mV}$ at output) with its direction, then keep it distinct from offset voltage and the other input's bias effect. Finally check output ($\pm 0.80\,\mathrm{V} \to 80.8\,\mathrm{mV}$ input limit) and both input ranges ($\pm 0.20\,\mathrm{V}$) before relying on linear feedback.

## Common mistakes

Do not call a virtual short a conductive connection, use equal-input reasoning in saturation or assume bias-current polarity without a convention. Do not ignore source resistance, confuse input offset with current-induced error or treat a DC open-loop gain as a complete dynamic amplifier specification.

## Limits of this lesson

All gains, resistances, currents and ranges are synthetic. The original connection map has a verbal description but no assistive-technology review. No actual amplifier, patient connection or hardware procedure is supplied. Original instruction has substantial AI assistance. Qualified review and workload measurement remain absent; the course stays partial, unreviewed and formative-only.
