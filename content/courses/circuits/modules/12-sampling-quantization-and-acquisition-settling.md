# Sampling, quantization and acquisition settling

## Learning objectives

1. Calculate a declared ideal ADC code, reconstruction and quantization error.
2. Check a sample-capacitor settling model against a specified error target.
3. Distinguish alias ambiguity, quantization assumptions and practical sampling margins.

## Declare the converter map

A bit count $N$ does not uniquely define every converter's transition conventions. Stipulate an ideal unipolar $N = 10$-bit ADC spanning $0 \le V < V_{\mathrm{FS}} = 2.0\,\mathrm{V}$ with $2^{10} = 1024$ equal bins. The bin width $\Delta$, floor-encoded integer code $k$, mid-bin reconstruction $\hat{V}$, and signed quantization error $e_q$ are

$$
\begin{aligned}
\Delta &= \frac{V_{\mathrm{FS}}}{2^N} = \frac{2.0\,\mathrm{V}}{1024} = 1.953125\,\mathrm{mV}, \\
k &= \left\lfloor \frac{V}{\Delta} \right\rfloor \in \{0, 1, \dots, 1023\}, \qquad
\hat{V} = \left(k + \frac{1}{2}\right)\Delta, \qquad
e_q = \hat{V} - V.
\end{aligned}
$$

The upper endpoint $V = 2.0\,\mathrm{V}$ lies outside the declared half-open range $[0, 2.0)\,\mathrm{V}$.

For $V = 0.503\,\mathrm{V}$, computing the exact bin index, mid-bin reconstruction, and signed error gives

$$
\begin{aligned}
k &= \left\lfloor \frac{503\,\mathrm{mV}}{1.953125\,\mathrm{mV}} \right\rfloor = \lfloor 257.536 \rfloor = 257, \\
\hat{V} &= (257 + 0.5)(1.953125\,\mathrm{mV}) = 502.9296875\,\mathrm{mV} \approx 0.502930\,\mathrm{V}, \\
e_q &= \hat{V} - V = 502.9296875\,\mathrm{mV} - 503.0\,\mathrm{mV} = -0.0703125\,\mathrm{mV} = -70.3125\,\mu\mathrm{V}.
\end{aligned}
$$

The sign convention matters: defining error as $V - \hat{V}$ would reverse the sign to $+70.3125\,\mu\mathrm{V}$. A different rounding or endpoint rule would need a separately declared map.

The [Analog Devices ADC chapter](https://wiki.analog.com/university/courses/electronics/text/chapter-20) is a link-only reference for sampling, finite codes and nonideal converter distinctions. No source transfer drawing, table or example was imported. The present bin convention and numerical parameters are original constructions rather than a particular device's specification.

## What the half-bin bound establishes

For every interior input $V \in [0, V_{\mathrm{FS}})$ under this exact mid-bin reconstruction, the deterministic quantization error magnitude is strictly bounded by half a bin:

$$
|e_q| = |\hat{V} - V| \le \frac{\Delta}{2} = \frac{1.953125\,\mathrm{mV}}{2} = 0.9765625\,\mathrm{mV}.
$$

That bound describes the selected quantizer alone, not total measurement accuracy. Reference error, gain, offset, differential nonlinearity, noise and acquisition effects can contribute additional errors. A 10-bit label alone does not remove them.

The widely quoted RMS quantization-noise formula derives from assuming $e_q$ is uniformly distributed on $[-\Delta/2, +\Delta/2]$ and uncorrelated across samples:

$$
\sigma_q^2 = \frac{1}{\Delta}\int_{-\Delta/2}^{+\Delta/2} e^2\,de = \left.\frac{e^3}{3\Delta}\right|_{-\Delta/2}^{+\Delta/2} = \frac{\Delta^2}{12}, \qquad
\sigma_q = \frac{\Delta}{\sqrt{12}}.
$$

That variance model $\Delta^2/12$ is strictly conditional. A constant DC input (such as $V = 0.503\,\mathrm{V}$ repeated $10$ times) produces the identical code $257$ and identical error $-70.3125\,\mu\mathrm{V}$ on every sample. A coherent periodic input can create structured harmonic error. Neither becomes independent white quantization noise merely because the converter is ideal.

More bits reduce nominal bin width $\Delta$ at the same span, but they do not automatically improve reference stability, linearity or settling. Similarly, averaging repeated identical codes cannot reconstruct every lost sub-bin input. Additional information or a justified dither/measurement model would be needed, and the present lesson supplies no physical dither implementation.

## The acquisition interval has dynamics

Consider a separate synthetic input acquisition model: a source resistance $R = 100\,\mathrm{k\Omega} = 10^5\,\Omega$ charges a sample capacitor $C = 10\,\mathrm{pF} = 10 \times 10^{-12}\,\mathrm{F}$ through the stated effective resistance, giving time constant $\tau = R C = 1.0\,\mu\mathrm{s}$. Ignore additional switch resistance, charge injection and source dynamics for this limited calculation. Following a full-span $V_{\mathrm{FS}} = 2.0\,\mathrm{V}$ step from zero, the sample-capacitor voltage obeys $\tau\,dv_C/dt + v_C = V_{\mathrm{FS}}$, so the remaining settling error decays exponentially:

$$
\begin{aligned}
\varepsilon(t) &= V_{\mathrm{FS}} - v_C(t) = V_{\mathrm{FS}}\,e^{-t/\tau}, \\
\varepsilon(t) &\le \frac{\Delta}{2} = \frac{V_{\mathrm{FS}}}{2^{N+1}} \implies e^{-t/\tau} \le \frac{1}{2^{N+1}} \implies t \ge \tau\,(N + 1)\ln 2.
\end{aligned}
$$

For $N = 10$ bits ($2^{11} = 2048$) and $\tau = 1.0\,\mu\mathrm{s}$, the required minimum acquisition time is

$$
\begin{aligned}
e^{-t/\tau} &\le \frac{1}{2048}, \\
t &\ge \tau\ln(2048) = (1.0\,\mu\mathrm{s})(11\ln 2) \approx 7.624619\,\mu\mathrm{s}.
\end{aligned}
$$

A short conversion period is not automatically an adequate acquisition period; the time available to charge $C$ can be a separate part of a converter cycle. The chosen target is a mathematical error budget, not a real device guarantee.

The target also depends on the prior capacitor state. A small channel-to-channel step $|\Delta V_0| < V_{\mathrm{FS}}$ settles to the same absolute bound $\Delta/2$ faster than a full-span step, requiring only $t \ge \tau\ln(2|\Delta V_0|/\Delta)$. Multiplexed inputs, source impedance changes or a nonlinear driving stage can invalidate the one-resistance/one-capacitance approximation. State the initial difference and the allowed error before quoting a required time.

## Sampling creates equivalence classes

Uniform sampling at $f_s = 1000\,\mathrm{samples/s}$ maps distinct continuous-time sinusoids separated by integer multiples of $f_s$ onto identical discrete sequences. Comparing $f_1 = 1300\,\mathrm{Hz}$ with $f_0 = 300\,\mathrm{Hz}$ ($f_1 = f_0 + f_s$) at every integer sample $n$ gives

$$
\begin{aligned}
\cos\!\left(2\pi\,\frac{1300}{1000}\,n\right) &= \cos\!\left(2\pi\left(1 + \frac{300}{1000}\right)n\right) \\
&= \cos\!\left(2\pi n + 2\pi\,\frac{300}{1000}\,n\right) = \cos\!\left(2\pi\,\frac{300}{1000}\,n\right).
\end{aligned}
$$

Because their phase increments differ by $2\pi$ per sample, the $1300\,\mathrm{Hz}$ input folds directly onto $300\,\mathrm{Hz}$ in the nominal baseband $[0, f_s/2]$. Observing a $300\,\mathrm{Hz}$ component in the samples alone therefore does not uniquely identify the analog source frequency.

Sine phases and folds across a negative frequency require consistent phase signs ($\sin(2\pi(f_s - f_0)n/f_s) = -\sin(2\pi f_0 n/f_s)$), but the ambiguity remains. A digital filter after sampling cannot uniquely undo aliasing because the competing analog inputs already have the exact same sample sequence. The analog input model and pre-sampling attenuation or other known constraints must supply distinguishing information.

## The Nyquist boundary is not a margin

At exactly half the sampling rate ($f = f_s/2$), sampling a general sinusoid $x(t) = A\sin(\pi f_s t + \phi)$ at $t_n = n/f_s$ collapses to

$$
x[n] = A\sin(\pi n + \phi) = (-1)^n A\sin\phi \implies
\begin{cases}
x[n] = 0 & (\phi = 0), \\
x[n] = (-1)^n A & (\phi = \pi/2).
\end{cases}
$$

At $\phi = 0$, $\sin(\pi n) = 0$ at every sample, erasing the signal completely; at $\phi = \pi/2$, it alternates $\pm A$. Arbitrary amplitude and phase are therefore not robustly recovered from this boundary case. For a general signal band extending to a nonzero highest frequency, strict separation above twice that frequency ($f_s > 2 f_{\max}$) and a realizable analog filter transition band matter in practical reasoning.

The preserved prototype's $150\,\mathrm{Hz}/300\,\mathrm{Hz}$ question records the nominal two-times threshold. It is retained as a compact formative algebra check, not a practical alias-free design guarantee for every endpoint phase. The new counterexample and documented limitation make that boundary issue explicit. A stated sample rate also does not establish an ideal brick-wall analog filter or acquisition settling.

## Worked example

Use $1024$ equal bins over $2.0\,\mathrm{V}$ to obtain $\Delta = 1.953125\,\mathrm{mV}$, take $\lfloor 0.503/\Delta \rfloor = 257$ and reconstruct its bin center $\hat{V} \approx 0.502930\,\mathrm{V}$. Keep the error sign explicit ($e_q = -70.3125\,\mu\mathrm{V}$). For the independent sample capacitor ($\tau = 1.0\,\mu\mathrm{s}$), divide the half-bin target by the full-span step ($1/2048$) and solve the exponential inequality for $t \ge 7.624619\,\mu\mathrm{s}$. Finally compare discrete phase increments for $1300$ and $300\,\mathrm{Hz}$ and test the exactly half-rate sine $\sin(\pi n) = 0$.

## Common mistakes

Do not infer a code convention from bit count alone, call the half-bin quantization bound total accuracy or assume repeated errors are white noise. Do not confuse conversion rate with acquisition time, treat the exact Nyquist boundary as a robust margin or expect a digital filter to recover aliased analog information uniquely.

## Limits of this lesson

All converter maps, source parameters and signals are synthetic. Ideal bins, one-pole acquisition and exact samples are restricted models, not a real data-acquisition specification. No device operation or subject measurement is supplied. Original instruction has substantial AI assistance. Qualified review and measured workload remain absent; the package stays partial, unreviewed and formative-only.
