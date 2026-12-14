# Continuous- and Discrete-Time Filters: Magnitude Scaling, Phase, and Group Delay

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or regulatory-certification claims.

## 1. Butterworth Magnitude Response and Stopband Attenuation

Practical filters approximate ideal brick-wall frequency selectivity using realizable rational transfer functions. A normalized $N$-th order continuous-time **Butterworth low-pass filter** with $-3\text{ dB}$ cutoff frequency $f_c$ ($\omega_c = 2\pi f_c$) is maximally flat at DC, placing $N$ left-half-plane poles uniformly on a semicircle of radius $\omega_c$:

$$|H_{\text{BW}}(j 2\pi f)|^2 = \frac{1}{1 + (f / f_c)^{2N}}, \qquad A_{\text{dB}}(f) = -20\log_{10}|H_{\text{BW}}(j 2\pi f)| = 10\log_{10}\!\left(1 + \left(\frac{f}{f_c}\right)^{2N}\right).$$

In the deep stopband ($f \gg f_c$), attenuation grows asymptotically at $20N\text{ dB/decade}$ (or $6.02 N\text{ dB/octave}$). Whereas Chebyshev Type-I filters trade equiripple passband variation for steeper initial transition roll-off at equal order $N$, Butterworth filters prioritize monotonic magnitude smoothness and gentler phase curvature near DC.

## 2. Phase Response, Group Delay, and Linear-Phase FIR Filters

To preserve waveform pulse shapes without dispersing frequency components unevenly in time, a filter must provide nearly constant **group delay** $\tau_g(\omega)$ across its passband, defined as the negative derivative of unwrapped phase $\phi(\omega) = \angle H(j\omega)$:

$$\tau_g(\omega) = -\frac{d\phi(\omega)}{d\omega} \; [\text{s in CT, samples in DT}].$$

For a first-order CT low-pass filter $H(s) = \frac{\omega_c}{s + \omega_c}$, $\phi(\omega) = -\arctan(\omega/\omega_c)$, yielding frequency-dependent group delay $\tau_g(\omega) = \frac{\omega_c}{\omega_c^2 + \omega^2}$. More generally, an $N$-th order Butterworth filter exhibits low-frequency group delay:

$$\tau_{\text{BW}}(0) = \frac{1}{2\pi f_c \sin(\pi / (2N))} \; [\text{s}],$$

with peaking near $f_c$ that grows more pronounced as $N$ increases.

In discrete time, a causal **all-pass filter** $H_{\text{ap}}(z) = \frac{z^{-1} - a}{1 - a z^{-1}}$ ($|a| < 1$) maintains unit magnitude $|H_{\text{ap}}(e^{j\omega})| = 1$ at all frequencies while introducing purely dispersive group delay $\tau_{\text{ap}}(0) = \frac{1 + a}{1 - a}$ samples at $\omega = 0$. By contrast, a causal $M$-tap **symmetric FIR filter** ($h[n] = h[M - 1 - n]$) factors into a real amplitude function times $e^{-j\omega (M-1)/2}$, achieving **exact constant group delay** $\tau_g = \frac{M - 1}{2}$ samples (or $\frac{M - 1}{2 f_s}$ seconds) at every frequency—a property impossible for any nontrivial causal IIR filter because IIR poles cannot mirror themselves across the unit circle without instability.

## 3. Worked Example: Butterworth Attenuation, FIR Delay, and All-Pass Dispersion

1. **Butterworth Stopband Rejection:** A $5$-th order Butterworth filter with $f_c = 200\text{ Hz}$ evaluated at $f = 600\text{ Hz}$ ($f/f_c = 3$) provides
   $$A_{\text{dB}} = 10\log_{10}(1 + 3^{10}) = 10\log_{10}(59{,}050) \approx 47.712\text{ dB}.$$
2. **Symmetric FIR Delay:** A $31$-tap Type-I symmetric FIR filter running at $f_s = 1.5\text{ kHz}$ introduces constant group delay $(31 - 1)/2 = 15$ samples, equal to $15 / 1500 = 10.0\text{ ms}$.
3. **CT First-Order and DT All-Pass Delay:** For $H(s) = \frac{500}{s + 500}$ at $\omega = 500\text{ rad/s}$, $\tau_g = \frac{500}{500^2 + 500^2} = 1.0\text{ ms}$. For $H_{\text{ap}}(z) = \frac{z^{-1} - 0.6}{1 - 0.6 z^{-1}}$ at $\omega = 0$, $\tau_g(0) = \frac{1 + 0.6}{1 - 0.6} = 4.0$ samples.

## 4. Model Assumptions and Scope Boundaries

Group delay accurately characterizes envelope propagation only for narrowband modulated packets over intervals where $\phi(\omega)$ is locally linear; severe passband phase curvature distorts broadband impulses regardless of $\tau_g(0)$. Component parasitic capacitance, op-amp slew rate, and fixed-point FIR coefficient quantization are omitted.
