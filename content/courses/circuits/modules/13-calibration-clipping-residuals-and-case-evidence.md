# Calibration, clipping, residuals and case evidence

## Learning objectives

1. Recover gain and offset from supplied unsaturated calibration points.
2. Check asymmetric headroom and a separate exponential baseline model.
3. Use residuals and controlled inputs to distinguish conditional circuit explanations.

## A calibration has a domain

An affine calibration $V_{\mathrm{out}} = b + G v_d$ can describe a channel only where it remains strictly inside its linear range. With a stated output clamp $[V_{\min}, V_{\max}]$ and common-mode leakage $A_c v_c$, the full observation model is piecewise:

$$
V_{\mathrm{out}} = \mathrm{clip}\bigl(b + G v_d + A_c v_c,\; V_{\min},\; V_{\max}\bigr) =
\begin{cases}
V_{\min}, & b + G v_d + A_c v_c \le V_{\min}, \\
b + G v_d + A_c v_c, & V_{\min} < b + G v_d + A_c v_c < V_{\max}, \\
V_{\max}, & b + G v_d + A_c v_c \ge V_{\max}.
\end{cases}
$$

An endpoint plateau can be compatible with many larger input amplitudes, so the affine inverse $v_d = (V_{\mathrm{out}} - b)/G$ cannot be applied to every recorded value indiscriminately.

For a synthetic high-gain channel, stipulate $G = 100$, $b = 0.10\,\mathrm{V}$, $A_c = 0.010$, output limits $V_{\min} = -1\,\mathrm{V}$ to $V_{\max} = +1\,\mathrm{V}$ and valid common-mode range $-1.5\,\mathrm{V}$ to $+1.5\,\mathrm{V}$. With $v_c = 0$, independently known differential inputs $v_d \in \{-5, 0, +5\}\,\mathrm{mV}$ produce outputs $\{-0.40, +0.10, +0.60\}\,\mathrm{V}$. All three lie strictly inside $(-1, +1)\,\mathrm{V}$ and recover exact gain and offset:

$$
\begin{aligned}
G &= \frac{V_{\mathrm{out}}(+5\,\mathrm{mV}) - V_{\mathrm{out}}(-5\,\mathrm{mV})}{+0.005\,\mathrm{V} - (-0.005\,\mathrm{V})} = \frac{0.60\,\mathrm{V} - (-0.40\,\mathrm{V})}{0.010\,\mathrm{V}} = 100\,\mathrm{V/V}, \\
b &= V_{\mathrm{out}}(0\,\mathrm{mV}) = 0.10\,\mathrm{V}.
\end{aligned}
$$

Those parameters are declared constructions and public answer examples, not measurements of a particular front end. The common-mode coefficient $A_c$ is a separate supplied term rather than something proved absent by the zero-common-mode calibration. A known differential sweep alone cannot determine common-mode rejection or input-range validity under every operating condition.

## Headroom is not necessarily symmetric

For $v_c = 0$, setting $b + G v_d$ equal to the upper and lower rails defines the exact unsaturated differential input interval:

$$
\begin{aligned}
v_{d,\max} &= \frac{V_{\max} - b}{G} = \frac{+1.00\,\mathrm{V} - 0.10\,\mathrm{V}}{100} = +0.009\,\mathrm{V} = +9\,\mathrm{mV}, \\
v_{d,\min} &= \frac{V_{\min} - b}{G} = \frac{-1.00\,\mathrm{V} - 0.10\,\mathrm{V}}{100} = -0.011\,\mathrm{V} = -11\,\mathrm{mV}.
\end{aligned}
$$

The limits differ ($+9\,\mathrm{mV}$ vs. $-11\,\mathrm{mV}$) because of the nonzero offset $b = +0.10\,\mathrm{V}$ even though the output rails are symmetric ($\pm 1\,\mathrm{V}$). Using $\pm 10\,\mathrm{mV}$ as a symmetric input range would overlook positive-side early clipping and understate the negative-side available interval.

At $v_d = +15\,\mathrm{mV}$, the unclipped affine prediction is $0.10 + 100(0.015) = 1.60\,\mathrm{V}$ and the stipulated report clamps to $+1\,\mathrm{V}$. Applying the linear inverse to that clipped plateau yields

$$
\hat{v}_{d,\mathrm{naive}} = \frac{1.00\,\mathrm{V} - 0.10\,\mathrm{V}}{100} = +9\,\mathrm{mV} \ne +15\,\mathrm{mV}.
$$

This is lost information, not a calibration precision error that can be corrected by adding more displayed digits.

For a separate low-gain condition $G_{\mathrm{low}} = 20$ with the same offset $b = 0.10\,\mathrm{V}$ and clamp $\pm 1\,\mathrm{V}$, the $\pm 15\,\mathrm{mV}$ sweep remains completely unsaturated:

$$
V_{\mathrm{out,low}}(\pm 15\,\mathrm{mV}) = 0.10\,\mathrm{V} + 20(\pm 0.015\,\mathrm{V}) \in [-0.20\,\mathrm{V},\; +0.40\,\mathrm{V}] \subset (-1\,\mathrm{V},\, +1\,\mathrm{V}).
$$

That comparison can constrain the source input under the declared stable-source model. It also shows why an informative controlled gain change can distinguish range saturation from a changed generator, without claiming every actual movement artifact has that cause.

## Residuals expose a wrong fit domain

Suppose an ordinary least-squares straight-line fit pools all five points of the high-gain channel's full sweep, $v_d = (-15, -5, 0, +5, +15)\,\mathrm{mV}$ with observed outputs $V = (-1.0, -0.40, +0.10, +0.60, +1.0)\,\mathrm{V}$. Because the mean input is $\bar{v}_d = 0$, the five-point OLS slope and intercept are

$$
\begin{aligned}
\hat{G}_{\mathrm{all}} &= \frac{\sum_{k=1}^{5} v_{d,k} V_k}{\sum_{k=1}^{5} v_{d,k}^2} = \frac{(-0.015)(-1) + (-0.005)(-0.4) + 0 + (0.005)(0.6) + (0.015)(1)}{2(0.015)^2 + 2(0.005)^2} = \frac{0.035}{0.0005} = 70\,\mathrm{V/V}, \\
\hat{b}_{\mathrm{all}} &= \frac{1}{5}\sum_{k=1}^{5} V_k = \frac{-1.0 - 0.4 + 0.1 + 0.6 + 1.0}{5} = \frac{0.30}{5} = 0.06\,\mathrm{V},
\end{aligned}
$$

rather than the unsaturated slope $100$ and intercept $0.10\,\mathrm{V}$. More points have not improved the model because the clipped endpoints violate its linear domain and leave large structured residuals $r_k = V_k - (\hat{b}_{\mathrm{all}} + \hat{G}_{\mathrm{all}} v_{d,k})$.

Inspect residuals, declared rails and independent input values instead of reporting only one fit statistic. A straight-line fit can compromise between interior and clipped data while hiding the physical reason for deviations. Conversely, a residual pattern can also come from nonlinear source response, reference error or drift. It suggests a model check rather than uniquely identifying saturation without the accompanying evidence.

## A separate baseline construction

The lab stipulates another condition with zero differential and common-mode inputs ($v_d = 0$, $v_c = 0$) and a time-varying exponential offset $b(t)$ settling toward $b_\infty = 0.10\,\mathrm{V}$ with initial excess $\Delta b_0 = 0.30\,\mathrm{V}$ and time constant $\tau_b = 0.50\,\mathrm{s}$:

$$
\begin{aligned}
b(t) &= b_\infty + \Delta b_0\,e^{-t/\tau_b} = 0.10 + 0.30\,e^{-t/0.50}\;\mathrm{V}, \\
b(0.50\,\mathrm{s}) &= 0.10 + 0.30\,e^{-1} \approx 0.210364\,\mathrm{V}.
\end{aligned}
$$

The excess above the final $0.10\,\mathrm{V}$ baseline is a fraction $e^{-1}$ of its initial excess at $t = \tau_b$. Subtracting $b_\infty$ before taking logarithms is essential to recover the true time constant:

$$
\frac{b(t) - b_\infty}{b(0) - b_\infty} = e^{-t/\tau_b} \implies \tau_b = -\frac{t}{\ln\!\left(\dfrac{b(t) - b_\infty}{b(0) - b_\infty}\right)}.
$$

Omitting $b_\infty$ (computing $-t/\ln(b(t)/b(0))$) biases the inferred decay time constant substantially. This exponential is a synthetic observation-model component, not a claim about one actual electrode polarization law. Its $0.50\,\mathrm{s}$ parameter is distinct from the preceding filter examples. A smooth baseline decay could arise from interface, bias-return, filter-state or other mechanisms. Independent equivalent-network or dummy-input information would be needed to connect a fitted parameter to a physical cause.

The construction assumes the baseline condition is separate from the steady calibration sweep, so their offsets should not be pooled as though taken under one unchanged state. A real drift during calibration can bias slope and intercept if timing correlates with input. Record which parameters were held fixed and which were deliberately varied when interpreting a comparison.

## Common-mode checks add a constraint

At $v_d = 0$ and common modes $v_c = -1\,\mathrm{V}$ and $v_c = +1\,\mathrm{V}$, the same settled high-gain model produces $V_{\mathrm{out}} = 0.09\,\mathrm{V}$ and $0.11\,\mathrm{V}$. Differencing cancels the constant baseline $b$ and isolates the common-mode leakage slope and nominal $\mathrm{CMRR}$:

$$
\begin{aligned}
A_c &= \frac{V_{\mathrm{out}}(+1\,\mathrm{V}) - V_{\mathrm{out}}(-1\,\mathrm{V})}{+1\,\mathrm{V} - (-1\,\mathrm{V})} = \frac{0.11\,\mathrm{V} - 0.09\,\mathrm{V}}{2\,\mathrm{V}} = 0.010\,\mathrm{V/V}, \\
\mathrm{CMRR}_{\mathrm{dB}} &= 20\log_{10}\!\left|\frac{G}{A_c}\right| = 20\log_{10}\!\left(\frac{100}{0.010}\right) = 80\,\mathrm{dB}.
\end{aligned}
$$

A constant baseline cancels in the difference, but the validity of the input common-mode range ($\pm 1.5\,\mathrm{V}$) remains an independent assumption. A high nominal rejection ratio does not prevent saturation if the actual input range or an internal stage is exceeded. Nor does one common-mode test establish rejection at all frequencies. The new data deliberately isolate selected terms; they do not validate the entire front end. Parameter recovery is conditional on the declared linear and clamp model.

## Evidence for the preserved case

The preserved case asks why a biopotential channel clips during movement and drifts at rest. Keep the two observations distinct. Controlled differential/common-mode inputs, range checks and a separately declared baseline condition can support competing electrical explanations without involving a subject. This course provides mathematical synthetic controls, not a physical test protocol or an electrode-procedure change.

An adequate discussion distinguishes known reference inputs from fitted outputs, checks gain and output range, considers bias return and input common mode, and asks about filter state and recovery. The checklist remains self-assessment; automatically scored choices cannot evaluate a full written diagnosis. Actual interface and biological behavior still require qualified review and independent evidence.

## Worked example

Fit the three unsaturated points $(-5, 0, +5)\,\mathrm{mV}$ to recover $G = 100$ and $b = 0.10\,\mathrm{V}$. Compute $+9\,\mathrm{mV}$ and $-11\,\mathrm{mV}$ headroom before interpreting the $\pm 15\,\mathrm{mV}$ reports. Compare the five-point compromised fit ($G = 70$, $b = 0.06\,\mathrm{V}$) with interior calibration. For the independent drifting condition, subtract the $0.10\,\mathrm{V}$ final baseline and infer the exponential time scale ($\tau_b = 0.50\,\mathrm{s}$) from excess ratios. Use common-mode points ($\pm 1\,\mathrm{V} \mapsto 0.09, 0.11\,\mathrm{V}$) to recover the separate leakage coefficient ($0.010\,\mathrm{V/V}$, $80\,\mathrm{dB}$).

## Common mistakes

Do not fit clipping plateaus as linear gain, apply an affine inverse outside its domain or assume headroom is symmetric despite offset. Do not pool drifting and settled states, call a fitted exponential a unique electrode mechanism or treat one nominal rejection ratio as a complete range and bandwidth check.

## Limits of this lesson

All points, gains, clamps, ranges and baseline parameters are synthetic. No apparatus operation, subject connection or electrode protocol is supplied. Original instruction has substantial AI assistance. Accessibility, qualified subject-matter review and measured workload remain absent; the package stays partial, unreviewed and formative-only.
