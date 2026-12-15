# Cumulative Quantitative Synthesis: Time–Frequency–Transform Duality in a Synthetic Signal Chain

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical claims.

## 1. End-to-End Correspondence Across Continuous and Discrete Domains

Mastery of signals and systems hinges on tracking one physical system consistently across time, frequency, sampling, and transform planes. Consider a causal first-order continuous-time prototype with impulse response $h_c(t) = \alpha e^{-\alpha t} u(t)$ ($\alpha > 0$), Laplace transform $H_c(s) = \frac{\alpha}{s + \alpha}$ ($\text{Re}(s) > -\alpha$), and frequency response $H_c(j 2\pi f) = \frac{\alpha}{\alpha + j 2\pi f}$. Across domains, four exact correspondences hold:

1. **Time Decay vs. Bandwidth:** The $-3\text{ dB}$ cutoff frequency is $f_{3\text{dB}} = \alpha / (2\pi)$, so faster exponential decay in time widens frequency bandwidth inversely.
2. **Impulse-Invariant Pole Mapping ($s \to z$):** Sampling $h_c(t)$ at period $T_s = 1/f_s$ maps the continuous-time pole $s_p = -\alpha$ to the discrete-time pole $z_p = e^{s_p T_s} = e^{-\alpha T_s}$ inside the unit circle ($0 < z_p < 1$), guaranteeing causal BIBO stability whenever $\alpha > 0$.
3. **Bilinear Transformation Frequency Warping:** Mapping the $j\omega$-axis to the unit circle via $s = \frac{2}{T_s}\frac{1 - z^{-1}}{1 + z^{-1}}$ avoids aliasing entirely at the cost of nonlinear tangent frequency warping between analog $\omega_a$ and digital $\omega_d$:
   $$\omega_a = \frac{2}{T_s}\tan\!\left(\frac{\omega_d}{2}\right).$$
4. **Energy Conservation & Nyquist Attenuation:** Total continuous-time impulse energy $\int_0^\infty |h_c(t)|^2 dt = \alpha / 2$ matches the Parseval CTFT integral, while analog attenuation at the Nyquist limit $f_s / 2$ equals $10\log_{10}(1 + (\pi f_s / \alpha)^2)\text{ dB}$.

## 2. Conservation Audit and Domain-Mismatch Checks

When converting continuous prototypes into discrete algorithms, engineers check three invariants before trusting simulated outputs:
- **Stability Preservation:** Left-half-plane poles ($\text{Re}(s_p) < 0$) map inside $|z_p| < 1$ under both $z = e^{s T_s}$ and the bilinear transform.
- **DC Gain Calibration:** Under impulse invariance $h_d[n] = T_s h_c(n T_s)$, the discrete DC gain approaches $1$ only as $\alpha T_s \ll 1$, whereas bilinear transformation preserves exact DC gain $H_d(1) = H_c(0)$ for all $T_s$.
- **FFT Bin Alignment:** A sampled system observed over $N_{\text{FFT}}$ samples resolves spectrum at $\Delta f = f_s / N_{\text{FFT}}$.

## 3. Worked Example: Multi-Domain Audit of $h_c(t) = 200 e^{-200 t} u(t)$

Suppose $\alpha = 200\text{ s}^{-1}$ is sampled at $f_s = 2000\text{ Hz}$ ($T_s = 0.5\text{ ms}$) with $N_{\text{FFT}} = 512$:

1. **Continuous $-3\text{ dB}$ Bandwidth:** $f_{3\text{dB}} = 200 / (2\pi) = 31.831\text{ Hz}$.
2. **Impulse-Invariant Z-Plane Pole:** $z_p = e^{-200 \times 0.0005} = e^{-0.1} = 0.904837 < 1$.
3. **Bilinear Pre-Warped Analog Frequency for $\omega_d = \pi/2$:** $\omega_a = \frac{2}{0.0005}\tan(\pi/4) = 4000.0\text{ rad/s}$ ($636.62\text{ Hz}$, higher than linear $f_s/4 = 500\text{ Hz}$ due to tangent warping).
4. **Nyquist Attenuation and Bin Resolution:** At $f_s/2 = 1000\text{ Hz}$, $A_{\text{dB}} = 10\log_{10}(1 + (2000\pi/200)^2) = 10\log_{10}(1 + 100\pi^2) = 29.9474\text{ dB}$, and $\Delta f = 2000 / 512 = 3.90625\text{ Hz}$.

## 4. Model Assumptions and Scope Boundaries

Bilinear pre-warping aligns exactly one critical cutoff frequency; multi-band magnitude shapes warp progressively toward Nyquist ($\omega_d \to \pi$). All models remain deterministic synthetic benchmarks without hardware clock jitter or regulatory compliance claims.
