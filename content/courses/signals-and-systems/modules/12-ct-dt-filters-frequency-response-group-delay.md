# Continuous- and Discrete-Time Filters: Magnitude Scaling, Phase, and Group Delay

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or regulatory-certification claims.

## 1. Butterworth Magnitude Response and Filter Selectivity

Realizable analog and digital filters approximate ideal brick-wall selectivity using rational transfer functions. An $N$-th order continuous-time **Butterworth low-pass filter** with $-3\text{ dB}$ cutoff $f_c$ ($\omega_c = 2\pi f_c$) is maximally flat at DC, distributing $N$ open left-half-plane poles uniformly along the semicircle $|s| = \omega_c$:

$$|H_{\text{BW}}(j 2\pi f)|^2 = \frac{1}{1 + (f / f_c)^{2N}}, \qquad A_{\text{dB}}(f) = -20\log_{10}|H_{\text{BW}}(j 2\pi f)| = 10\log_{10}\!\left(1 + \left(\frac{f}{f_c}\right)^{2N}\right).$$

In the deep stopband ($f \gg f_c$), attenuation climbs at $20N\text{ dB/decade}$ ($6.02 N\text{ dB/octave}$). Whereas Chebyshev Type-I filters trade equiripple passband variation for steeper initial roll-off at equal order $N$, Butterworth filters prioritize monotonic magnitude smoothness and gentler passband phase curvature.

## 2. Phase Response, Group Delay, and All-Pass vs. FIR Filters

Preserving pulse envelope shapes requires nearly constant **group delay** $\tau_g(\omega)$ across the passband, defined as the negative derivative of unwrapped phase $\phi(\omega) = \angle H(j\omega)$ (or $\angle H(e^{j\omega})$ in DT):

$$\tau_g(\omega) = -\frac{d\phi(\omega)}{d\omega} \qquad [\text{seconds in CT, samples in DT}].$$

For a first-order CT LPF $H(s) = \frac{\omega_c}{s + \omega_c}$, $\phi(\omega) = -\arctan(\omega / \omega_c)$ yields $\tau_g(\omega) = \frac{\omega_c}{\omega_c^2 + \omega^2}$. For a causal discrete-time **all-pass filter** $H_{\text{ap}}(z) = \frac{z^{-1} - a}{1 - a z^{-1}}$ ($|a| < 1$), $|H_{\text{ap}}(e^{j\omega})| = 1$ everywhere while dispersive DC group delay equals $\tau_{\text{ap}}(0) = \frac{1 + a}{1 - a}$ samples. By contrast, a causal $M$-tap symmetric FIR filter achieves exact constant group delay $\tau_g = (M - 1)/2$ samples at every frequency—impossible for any nontrivial causal IIR filter because mirroring IIR poles reciprocally across $|z| = 1$ creates unstable exterior poles.

## 3. First-Principles Derivation

### A. Butterworth Maximally-Flat Pole Circle and Minimum Order $N$ Formula

Seek an all-pole causal real low-pass filter $H(s)$ whose squared magnitude takes the even rational form $|H(j\omega)|^2 = \frac{1}{1 + P(\omega^2)}$, where $P(\omega^2) = \sum_{k=1}^{N} c_k \omega^{2k}$ is a degree-$N$ polynomial in $\omega^2$ with $P(0) = 0$ (unit DC gain). Requiring $|H(j\omega)|^2$ to be **maximally flat at $\omega = 0$** forces its first $2N - 1$ derivatives with respect to $\omega$ to vanish at $\omega = 0$, which eliminates $c_1 = c_2 = \dots = c_{N-1} = 0$, leaving only $P(\omega^2) = c_N \omega^{2N}$. Normalizing the half-power ($-3.01\text{ dB}$) point $|H(j\omega_c)|^2 = \frac{1}{2}$ fixes $c_N = \omega_c^{-2N}$, proving:

$$|H_{\text{BW}}(j\omega)|^2 = \frac{1}{1 + (\omega / \omega_c)^{2N}}.$$

Analytically continuing $|H(j\omega)|^2 = H(j\omega) H(-j\omega)$ via $\omega = s / j$ ($\omega^2 = -s^2$) produces the $2N$-pole equation:

$$H(s) H(-s) = \frac{1}{1 + (-s^2 / \omega_c^2)^N} \implies \left(\frac{s}{\omega_c}\right)^{2N} = (-1)^{N + 1} = e^{j\pi(2k + N - 1)}.$$

Extracting the $2N$-th roots locates $2N$ simple poles uniformly spaced by angle $\pi / N$ on the circle $|s| = \omega_c$ (never touching the $j\omega$-axis). Assigning strictly the $N$ open-LHP poles ($\mathrm{Re}(p_k) < 0$) to causal stable $H(s)$ yields:

$$p_k = \omega_c\,\exp\!\left(j\frac{\pi}{2}\left(1 + \frac{2k - 1}{N}\right)\right), \qquad k = 1, 2, \dots, N.$$

To size minimum order $N$ given maximum passband attenuation $A_p\text{ dB}$ at $\omega_p$ and minimum stopband attenuation $A_s\text{ dB}$ at $\omega_s > \omega_p$, require:

$$10\log_{10}\!\left(1 + (\omega_p/\omega_c)^{2N}\right) \le A_p \implies \left(\frac{\omega_p}{\omega_c}\right)^{2N} \le 10^{A_p/10} - 1, \qquad \left(\frac{\omega_s}{\omega_c}\right)^{2N} \ge 10^{A_s/10} - 1.$$

Dividing the stopband inequality by the passband inequality eliminates $\omega_c$ cleanly:

$$\left(\frac{\omega_s}{\omega_p}\right)^{2N} \ge \frac{10^{A_s/10} - 1}{10^{A_p/10} - 1} \implies N \ge N_{\min} = \frac{\ln\!\left(\dfrac{10^{A_s/10} - 1}{10^{A_p/10} - 1}\right)}{2 \ln(\omega_s / \omega_p)}.$$

The required integer filter order is $N = \lceil N_{\min} \rceil$.

### B. Linear-Phase Type I–IV Symmetric and Antisymmetric FIR Proof

Consider a causal $M$-tap real FIR filter $H(e^{j\omega}) = \sum_{n=0}^{M-1} h[n]\,e^{-j\omega n}$ obeying either even symmetry ($h[n] = +h[M - 1 - n]$, Types I/II) or odd antisymmetry ($h[n] = -h[M - 1 - n]$, Types III/IV). Factor out the half-length linear phase $e^{-j\omega \alpha}$ where $\alpha = \frac{M - 1}{2}$, and pair symmetric indices $n$ and $M - 1 - n$:

- **Even symmetry ($h[n] = +h[M - 1 - n]$):**
  $$H(e^{j\omega}) = e^{-j\omega\alpha} \sum_{n=0}^{\lfloor (M-2)/2 \rfloor} 2 h[n]\cos\!\left(\omega(\alpha - n)\right) + e^{-j\omega\alpha}\!\left(h[\alpha]\text{ if }M\text{ odd}\right) = A(\omega)\,e^{-j\omega\alpha}.$$
- **Odd antisymmetry ($h[n] = -h[M - 1 - n]$):**
  $$H(e^{j\omega}) = j\,e^{-j\omega\alpha} \sum_{n=0}^{\lfloor (M-2)/2 \rfloor} 2 h[n]\sin\!\left(\omega(\alpha - n)\right) = j A(\omega)\,e^{-j\omega\alpha}.$$

Because the amplitude factor $A(\omega)$ is strictly real, the unwrapped phase is strictly affine $\phi(\omega) = -\alpha\omega + \beta$ (up to $\pi$ sign flips at zeros of $A(\omega)$), proving **exact constant group delay $\tau_g(\omega) = -\frac{d\phi}{d\omega} = \alpha = \frac{M - 1}{2}$ samples** across every passband! Checking $\omega = 0$ and $\omega = \pi$ directly exposes the four structural zero constraints:
- **Type I** ($M$ odd, even sym): unconstrained at $0$ and $\pi$ (universal: LPF, HPF, BPF, BSF).
- **Type II** ($M$ even, even sym): $\cos(\pi(\alpha - n)) = 0 \implies H(e^{j\pi}) = 0$ (cannot implement HPF).
- **Type III** ($M$ odd, odd sym): forced zeros at both $\omega = 0$ and $\omega = \pi$ (Hilbert/differentiator on interior bands).
- **Type IV** ($M$ even, odd sym): forced zero at $\omega = 0$ only (ideal wideband differentiator/Hilbert).

### C. Group Delay Envelope Propagation and Butterworth DC Delay Derivation

Drive a filter $H(j\omega) = |H(j\omega)| e^{j\phi(\omega)}$ with a narrowband modulated packet $x(t) = m(t)\cos(\omega_0 t)$ whose envelope spectrum $M(j\Omega)$ concentrates around $|\Omega| \ll \omega_0$. Expand $\phi(\omega)$ in a first-order Taylor series about $\omega_0$:

$$\phi(\omega) \approx \phi(\omega_0) + \phi'(\omega_0)(\omega - \omega_0) = -\omega_0 \tau_p(\omega_0) - \tau_g(\omega_0)(\omega - \omega_0),$$

where $\tau_p(\omega_0) = -\phi(\omega_0)/\omega_0$ is phase delay and $\tau_g(\omega_0) = -\phi'(\omega_0)$ is group delay. With locally flat magnitude $|H(j\omega)| \approx |H(j\omega_0)|$, inverting the modulated spectrum shifts the envelope $m(t)$ by $\tau_g(\omega_0)$ and the carrier by $\tau_p(\omega_0)$:

$$y(t) \approx |H(j\omega_0)|\,m\!\left(t - \tau_g(\omega_0)\right)\cos\!\left(\omega_0\left(t - \tau_p(\omega_0)\right)\right).$$

For an $N$-th order Butterworth filter $H(s) = \prod_{k=1}^{N} \frac{-p_k}{s - p_k}$, logarithmic differentiation gives $\tau_g(\omega) = -\mathrm{Re}\!\left.\frac{H'(s)}{H(s)}\right|_{s=j\omega} = \mathrm{Re}\sum_{k=1}^{N} \frac{1}{j\omega - p_k}$. Evaluating at DC ($\omega = 0$) using $p_k = \omega_c e^{j\theta_k}$ with $\theta_k = \frac{\pi}{2} + \frac{(2k-1)\pi}{2N}$ sums a clean finite geometric series:

$$\tau_{\text{BW}}(0) = \sum_{k=1}^{N} \frac{-1}{p_k} = \frac{1}{\omega_c}\sum_{k=1}^{N} \sin\!\left(\frac{(2k-1)\pi}{2N}\right) = \frac{1}{\omega_c \sin(\pi / (2N))} = \frac{1}{2\pi f_c \sin(\pi / (2N))}.$$

### D. Bilinear Transform Stability Preservation and Frequency Prewarping Proof

Discretize the continuous integrator $y'(t) = x(t)$ over $[ (n-1)T, nT ]$ using the **trapezoidal rule**:

$$y[n] - y[n - 1] = \frac{T}{2}\left(x[n] + x[n - 1]\right) \implies \frac{Y(z)}{X(z)} = \frac{T}{2}\,\frac{1 + z^{-1}}{1 - z^{-1}} \triangleq \frac{1}{s}.$$

Inverting defines the **bilinear (Tustin) conformal mapping** $s = \frac{2}{T}\frac{1 - z^{-1}}{1 + z^{-1}} = \frac{2}{T}\frac{z - 1}{z + 1}$. Solving for $z = \frac{1 + (T/2) s}{1 - (T/2) s}$ with $s = \sigma + j\Omega$ yields:

$$|z|^2 = \frac{(1 + \sigma T / 2)^2 + (\Omega T / 2)^2}{(1 - \sigma T / 2)^2 + (\Omega T / 2)^2},$$

which is strictly $< 1$ iff $\sigma < 0$, $= 1$ iff $\sigma = 0$, and $> 1$ iff $\sigma > 0$. Thus the bilinear transform maps the **entire** $j\Omega$-axis monotonically one-to-one onto the unit circle ($-\pi < \omega < \pi$) with **zero aliasing** and guarantees causal stability preservation! Substituting $z = e^{j\omega}$ gives the exact nonlinear **frequency warping** relation:

$$s = j\Omega = \frac{2}{T}\frac{1 - e^{-j\omega}}{1 + e^{-j\omega}} = \frac{2}{T}\,\frac{e^{j\omega/2} - e^{-j\omega/2}}{e^{j\omega/2} + e^{-j\omega/2}} = j\,\frac{2}{T}\tan\!\left(\frac{\omega}{2}\right) \implies \Omega = \frac{2}{T}\tan\!\left(\frac{\omega}{2}\right).$$

To place a digital filter cutoff exactly at $\omega_c$, the analog prototype must be **prewarped** to $\Omega_c = \frac{2}{T}\tan(\omega_c / 2)$ before applying the substitution.

## 4. Quantitative Scaling & Regime Comparison

| Filter Family / Discretization | Passband Magnitude | Stopband Roll-Off / Aliasing | Group Delay Behavior | Structural Constraint |
| --- | --- | --- | --- | --- |
| Analog Butterworth (order $N$) | Maximally flat; $-3\text{ dB}$ at $f_c$ | $20N\text{ dB/dec}$; monotonic | $\tau_{\text{BW}}(0) = \frac{1}{2\pi f_c\sin(\pi/(2N))}$; peaks near $f_c$ | Higher $N$ raises order & delay peaking |
| Symmetric FIR (Types I–IV, $M$ taps) | Arbitrary ripple via window/Remez | Finite $M$; always BIBO stable | Exact constant $\tau_g = (M-1)/2$ samples | High tap count $M \propto f_s / \Delta f_{\text{trans}}$ |
| Discrete All-Pass ($|a| < 1$) | Flat $|H(e^{j\omega})| \equiv 1$ | Zero attenuation | Dispersive $\tau_{\text{ap}}(0) = \frac{1+a}{1-a}$ samples | Used solely for phase/delay equalization |
| Impulse Invariance ($z = e^{s T}$) | Linear $\Omega = \omega / T$ | Suffers high-frequency aliasing | Matches analog pulse shape | Unsuitable for HPF/BSF prototypes |
| Bilinear Transform ($s = \frac{2}{T}\frac{1-z^{-1}}{1+z^{-1}}$) | Exact prewarped cutoffs | Zero aliasing; exact LHP $\to |z|<1$ | Nonlinear phase warping near $\omega \to \pi$ | Compresses $\Omega \to \infty$ into $\omega = \pi$ |

## 5. Worked Example: Butterworth Order, Attenuation, FIR Delay, and Prewarping

1. **Butterworth Attenuation & Minimum Order Bound:**
   - A $5$-th order Butterworth filter ($f_c = 200\text{ Hz}$) at $f = 600\text{ Hz}$ ($f/f_c = 3$) achieves $A_{\text{dB}} = 10\log_{10}(1 + 3^{10}) = 10\log_{10}(59{,}050) \approx 47.712\text{ dB}$.
   - Suppose a filter specification requires $A_p \le 1.0\text{ dB}$ at $f_p = 400\text{ Hz}$ and $A_s \ge 32.0\text{ dB}$ at $f_s = 1000\text{ Hz}$. The exact continuous Butterworth order lower bound is:
     $$N_{\min} = \frac{\ln\!\left((10^{3.2} - 1)/(10^{0.1} - 1)\right)}{2\ln(1000 / 400)} = \frac{\ln(1583.893 / 0.258925)}{2\ln(2.5)} = \frac{8.7189}{1.8326} \approx 4.7577,$$
     requiring minimum integer order $N = \lceil 4.7577 \rceil = 5$.
2. **Symmetric FIR, CT First-Order, and DT All-Pass Group Delays:**
   - A $31$-tap Type-I symmetric FIR at $f_s = 1.5\text{ kHz}$ has constant delay $(31 - 1)/2 = 15$ samples $= 10.0\text{ ms}$.
   - For $H(s) = \frac{500}{s + 500}$ at $\omega = 500\text{ rad/s}$, $\tau_g = \frac{500}{500^2 + 500^2} = 1.0\text{ ms}$. For $H_{\text{ap}}(z) = \frac{z^{-1} - 0.6}{1 - 0.6 z^{-1}}$ at $\omega = 0$, $\tau_g(0) = \frac{1 + 0.6}{1 - 0.6} = 4.0$ samples.

## 6. Model Breakdown & Practical Signal-Chain Confounders

1. **Passband group-delay peaking underestimated by $\tau_{\text{BW}}(0)$:** High-order Butterworth filters exhibit strong group-delay peaking right below $f_c$ (for $N = 6$, peak $\tau_g$ near $0.9 f_c$ reaches $\approx 1.6\times \tau_{\text{BW}}(0)$), distorting broadband pulse shapes even when low-frequency delay appears modest.
2. **Analog component tolerances and op-amp gain-bandwidth limits:** $1\text{–}5\%$ resistor/capacitor tolerances shift high-$Q$ Butterworth pole pairs radially, creating passband ripple or degraded stopband rejection compared to nominal ideal poles.
3. **Bilinear warping distortion of wideband phase and transition slopes:** While prewarping matches specific cutoff edges $\Omega_c = \frac{2}{T}\tan(\omega_c / 2)$, frequencies approaching Nyquist ($\omega \to \pi$) compress nonlinearly, steepening stopband roll-off while distorting group delay relative to the analog prototype.
4. **Broadband failure of the narrowband group-delay approximation:** When a pulse bandwidth spans frequencies where $\phi''(\omega)$ is large or where $|H(j\omega)|$ varies sharply, higher-order dispersion spreads the waveform asymmetrically so no single scalar delay $\tau_g(\omega_0)$ describes arrival time.

All filter orders, cutoffs, and delay models here are original synthetic teaching examples with no hardware qualification, FCC RF compliance, or clinical device claims.
