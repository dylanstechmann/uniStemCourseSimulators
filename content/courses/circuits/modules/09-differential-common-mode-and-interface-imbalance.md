# Differential signals, common mode and interface imbalance

## Learning objectives

1. Decompose two input voltages into differential and common-mode components.
2. Calculate a declared rejection ratio and selected interface-imbalance error.
3. Check input ranges and distinguish topology choice from a validated recording model.

## Two voltages contain two comparisons

Define the differential voltage $v_d$ and common-mode voltage $v_c$ of two terminal voltages $v_p$ and $v_m$ relative to a stated circuit return, together with their exact inverse reconstruction:

$$
\begin{aligned}
v_d &= v_p - v_m, & v_c &= \frac{v_p + v_m}{2}, \\
v_p &= v_c + \frac{v_d}{2}, & v_m &= v_c - \frac{v_d}{2}.
\end{aligned}
$$

Swapping the input labels reverses $v_d$ while leaving $v_c$ unchanged. A pair's difference $v_d$ does not describe how far either terminal sits from the amplifier's reference.

For synthetic inputs $v_p = 0.502\,\mathrm{V}$ and $v_m = 0.498\,\mathrm{V}$, the decomposition yields

$$
v_d = 0.502\,\mathrm{V} - 0.498\,\mathrm{V} = 4\,\mathrm{mV}, \qquad
v_c = \frac{0.502\,\mathrm{V} + 0.498\,\mathrm{V}}{2} = 0.500\,\mathrm{V}.
$$

A small differential signal can coexist with a much larger shared level. The preserved prototype suggests a differential front end for such a situation; the following calculation makes its required assumptions explicit rather than treating the topology name as a complete solution.

Stipulate a linear transfer model $V_{\mathrm{out}} = b + A_d v_d + A_c v_c$ with offset $b = 0.020\,\mathrm{V}$, differential gain $A_d = 100$ and common-mode gain $A_c = 0.010$. At the synthetic inputs above, the three additive terms evaluate to

$$
\begin{aligned}
V_{\mathrm{out}} &= b + A_d v_d + A_c v_c \\
&= 0.020\,\mathrm{V} + (100)(0.004\,\mathrm{V}) + (0.010)(0.500\,\mathrm{V}) \\
&= 0.020\,\mathrm{V} + 0.400\,\mathrm{V} + 0.005\,\mathrm{V} = 0.425\,\mathrm{V}.
\end{aligned}
$$

The offset ($0.020\,\mathrm{V}$), differential signal ($0.400\,\mathrm{V}$) and common-mode leakage ($0.005\,\mathrm{V} = 5\,\mathrm{mV}$) are separate terms. Subtracting a constant offset cannot remove a common-mode term that changes with input.

## Rejection ratios need compatible quantities

For nonzero $A_c$, the amplitude common-mode rejection ratio ($\mathrm{CMRR}$), its decibel representation, and the resulting input-referred equivalent differential error $v_{d,\mathrm{cm}}$ are

$$
\begin{aligned}
\mathrm{CMRR} &= \left|\frac{A_d}{A_c}\right| = \frac{100}{0.010} = 10000, \\
\mathrm{CMRR}_{\mathrm{dB}} &= 20\log_{10}\!\left|\frac{A_d}{A_c}\right| = 20\log_{10}(10000) = 80\,\mathrm{dB}, \\
v_{d,\mathrm{cm}} &= \frac{A_c v_c}{A_d} = \frac{v_c}{\mathrm{CMRR}} = \frac{0.500\,\mathrm{V}}{10000} = 50\,\mu\mathrm{V}.
\end{aligned}
$$

Rejection is finite, and its usefulness depends on the shared signal's magnitude $v_c$. An infinite ideal rejection ratio means $A_c = 0$ in a selected model. A real datasheet value can depend on frequency, source impedance, operating point and external resistor matching. A quoted DC ratio alone does not establish rejection of every interference component. The Texas Instruments specification reference linked in the preceding lesson separates common-mode range and rejection; they answer different questions.

## Resistor matching can create leakage

For an ideal four-resistor difference amplifier (with inverting ratio $k_1 = R_f/R_1$ and non-inverting divider ratio $k_2 = R_g/R_2$), nodal analysis sets $v_+ = v_- = \frac{k_2}{1 + k_2}\,v_p$, giving the linear terminal combination $V_{\mathrm{out}} = a v_p - b v_m$:

$$
\begin{aligned}
V_{\mathrm{out}} &= (1 + k_1)\,\frac{k_2}{1 + k_2}\,v_p - k_1 v_m = a v_p - b v_m, \\
a &= \frac{(1 + k_1)k_2}{1 + k_2}, \qquad b = k_1.
\end{aligned}
$$

Rewriting $a v_p - b v_m$ in terms of $v_d$ and $v_c$ separates the differential and common-mode coefficients cleanly:

$$
\begin{aligned}
V_{\mathrm{out}} &= a\!\left(v_c + \frac{v_d}{2}\right) - b\!\left(v_c - \frac{v_d}{2}\right) = \underbrace{\frac{a + b}{2}}_{A_d}\,v_d + \underbrace{(a - b)}_{A_c}\,v_c, \\
A_c &= a - b = \frac{(1 + k_1)k_2 - k_1(1 + k_2)}{1 + k_2} = \frac{k_2 - k_1}{1 + k_2}.
\end{aligned}
$$

Equal ratios ($k_1 = k_2$) cancel $A_c = a - b = 0$. Unequal ratios leave a residual even with an ideal active gain element.

For a separate constructed example with $k_1 = 10$ and $k_2 = 10.1$,

$$
\begin{aligned}
a &= \frac{(11)(10.1)}{11.1} = \frac{111.1}{11.1} \approx 10.009009, \qquad b = 10, \\
A_c &= a - b = \frac{0.1}{11.1} \approx 0.009009, \qquad
A_d = \frac{a + b}{2} \approx 10.004505.
\end{aligned}
$$

Even with an ideal op amp, that $1\%$ ratio mismatch limits $\mathrm{CMRR} = A_d/A_c \approx 1110.5$ ($\approx 60.9\,\mathrm{dB}$). This example is independent of the earlier $A_d = 100$ model. Its purpose is to show why external network mismatch can limit rejection rather than to assign a universal mismatch value to a real instrument.

Using tolerance percentages alone as a measured mismatch can also mislead. Correlated resistor tracking, absolute tolerance and temperature changes are different quantities. A worst-case bound requires a stated combination rule, while an uncertainty estimate requires a covariance model. Neither follows automatically from one nominal resistor value or the word precision.

## Bias currents interact with the interface

Consider another isolated contribution: both inputs draw equal bias current $I_b = 5\,\mathrm{nA} = 5 \times 10^{-9}\,\mathrm{A}$ into the amplifier, through unequal source resistances $R_p = 200\,\mathrm{k\Omega}$ and $R_m = 100\,\mathrm{k\Omega}$. Each terminal shifts downward by its own $I_b R$ drop, converting a common bias current into a differential error:

$$
\begin{aligned}
\Delta v_p &= -I_b R_p = -(5 \times 10^{-9}\,\mathrm{A})(200 \times 10^3\,\Omega) = -1.00\,\mathrm{mV}, \\
\Delta v_m &= -I_b R_m = -(5 \times 10^{-9}\,\mathrm{A})(100 \times 10^3\,\Omega) = -0.50\,\mathrm{mV}, \\
\Delta v_d &= \Delta v_p - \Delta v_m = -I_b(R_p - R_m) = -0.50\,\mathrm{mV}, \\
\Delta V_{\mathrm{out}} &= A_d\,\Delta v_d = (100)(-0.50\,\mathrm{mV}) = -50\,\mathrm{mV},
\end{aligned}
$$

at the declared $A_d = 100$ if the linear model remains valid.

Equal bias currents do not guarantee zero differential error when source resistances differ ($R_p \ne R_m$). Conversely, equal resistances do not guarantee cancellation if input bias currents differ ($I_{b+} \ne I_{b-}$, yielding $\Delta v_d = -(I_{b+} - I_{b-})R$). The interface can be reactive or time dependent, so these DC resistances are restricted equivalents. A slow change in interface voltage, input current or return path can create baseline behavior that is distinct from output clipping.

The model requires a DC return path for input bias currents. Assuming an indefinitely floating input stays at a fixed potential despite nonzero bias current is inconsistent with charge accumulation ($dv/dt = I_b/C$). A capacitor-only interface can charge over time. Adding a real return path changes loading and noise as well as baseline behavior, so a full design comparison needs all those effects, not one isolated correction.

## Input and output ranges are separate gates

Suppose both input terminals must remain within $-1.5\,\mathrm{V}$ to $+1.5\,\mathrm{V}$, while output must remain within $-1\,\mathrm{V}$ to $+1\,\mathrm{V}$:

$$
-1.5\,\mathrm{V} \le v_p,\,v_m \le +1.5\,\mathrm{V}, \qquad -1.0\,\mathrm{V} \le V_{\mathrm{out}} \le +1.0\,\mathrm{V}.
$$

The earlier pair $(v_p, v_m) = (0.502\,\mathrm{V}, 0.498\,\mathrm{V})$ and output $V_{\mathrm{out}} = 0.425\,\mathrm{V}$ satisfy both gates. By contrast, two inputs near $v_p = v_m = 2.0\,\mathrm{V}$ violate the input common-mode gate ($2.0\,\mathrm{V} > 1.5\,\mathrm{V}$) even though $v_d = 0$ and the algebraic transfer predicts a small output $0.020 + 0.010(2.0) = 0.040\,\mathrm{V} \in [-1, +1]\,\mathrm{V}$.

An internal stage of a multi-amplifier front end can also saturate before the final output reaches its visible limit. The simplified transfer does not specify internal node headroom. Choosing a differential or instrumentation topology is therefore a starting analytical choice, not proof that input common mode, bias returns, bandwidth and output swing are all suitable.

## Worked example

Recover $v_d = 4\,\mathrm{mV}$ and $v_c = 0.500\,\mathrm{V}$ from the two supplied terminals, calculate the three output terms ($0.020$, $0.400$, and $0.005\,\mathrm{V}$) and obtain $0.425\,\mathrm{V}$. Convert the amplitude rejection ratio ($10000$) to $80\,\mathrm{dB}$. For the separate bias-current model, calculate both source drops ($-1.00\,\mathrm{mV}$ and $-0.50\,\mathrm{mV}$) before subtracting them to find $\Delta v_d = -0.50\,\mathrm{mV}$ and $\Delta V_{\mathrm{out}} = -50\,\mathrm{mV}$. Finally check both terminal ranges ($\pm 1.5\,\mathrm{V}$) and output range ($\pm 1\,\mathrm{V}$) rather than only the differential amplitude.

## Common mistakes

Do not substitute common-mode magnitude for differential signal, use $10\log_{10}$ for an amplitude ratio or assume equal bias currents cancel through unequal impedances. Do not confuse rejection with allowed input range. A suitable topology label does not uniquely identify or validate a real electrode interface.

## Limits of this lesson

All inputs, gains, currents, resistances and ranges are synthetic. No patient connection, electrode preparation or hardware modification is prescribed. The scalar transfer and isolated error contributions are conditional models. Original instruction has substantial AI assistance. Qualified review and measured workload remain absent; the course stays partial, unreviewed and formative-only.
