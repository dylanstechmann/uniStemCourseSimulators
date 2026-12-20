# Discrete Fourier Transform (DFT), Cooley–Tukey FFT Complexity, Spectral Leakage, and Windowing

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or RF-certification claims.

## 1. The $N$-Point DFT and Frequency-Bin Resolution

Digital computation evaluates the continuous DTFT $X(e^{j\omega})$ at $N$ uniform frequencies $\omega_k = 2\pi k / N$ ($k = 0, \dots, N-1$) for a finite $N$-point block $x[0], \dots, x[N-1]$:

$$X[k] = \sum_{n=0}^{N-1} x[n]\,W_N^{k n}, \qquad x[n] = \frac{1}{N} \sum_{k=0}^{N-1} X[k]\,W_N^{-k n}, \qquad W_N \triangleq e^{-j \frac{2\pi}{N}}.$$

With $1/N$ on the inverse transform, Parseval's identity is $\sum_{n=0}^{N-1} |x[n]|^2 = \frac{1}{N}\sum_{k=0}^{N-1} |X[k]|^2$. When $x[n]$ originates from uniform sampling at rate $f_s$, bin $k$ maps to physical frequency $f_k = k \Delta f$ ($0 \le k \le N/2$), with spacing set by total capture duration $T_{\text{obs}} = N / f_s$:

$$\Delta f = \frac{f_s}{N} = \frac{1}{T_{\text{obs}}}.$$

Zero-padding a length-$L$ record to $N > L$ interpolates denser points along the **same** underlying DTFT (reducing scalloping loss between bins) without narrowing the intrinsic main-lobe resolution set by $L / f_s$.

## 2. First-Principles Derivation

### A. Sampling the DTFT and Time-Domain Aliasing Proof

Suppose an arbitrary sequence $x[n]$ has DTFT $X(e^{j\omega})$, and we sample $X(e^{j\omega})$ at $N$ uniformly spaced frequencies $X_s[k] \triangleq X(e^{j 2\pi k / N})$ ($k = 0, \dots, N-1$). Computing the $N$-point inverse DFT of $X_s[k]$ yields:

$$\tilde{x}[n] = \frac{1}{N}\sum_{k=0}^{N-1} \left\{\sum_{m=-\infty}^{\infty} x[m]\,e^{-j \frac{2\pi}{N} k m}\right\} e^{j \frac{2\pi}{N} k n} = \sum_{m=-\infty}^{\infty} x[m]\left\{\frac{1}{N}\sum_{k=0}^{N-1} e^{j \frac{2\pi}{N} k (n - m)}\right\}.$$

By finite geometric orthogonality, the braced sum equals $1$ whenever $n - m = r N$ ($r \in \mathbb{Z}$) and $0$ otherwise, proving the **discrete Poisson time-aliasing identity**:

$$\tilde{x}[n] = \sum_{r=-\infty}^{\infty} x[n - r N].$$

Thus $N$-point frequency sampling produces periodic overlap of $x[n]$ shifted by multiples of $N$. Exact recovery $\tilde{x}[n] = x[n]$ on $0 \le n \le N - 1$ holds if and only if $x[n]$ is supported within an interval of length $L \le N$.

### B. Circular vs. Linear Convolution and Zero-Padding Requirement

Let $x[n]$ (length $L_x$, supported on $[0, L_x - 1]$) and $h[n]$ (length $L_h$, supported on $[0, L_h - 1]$) be zero-padded to block length $N$, and form the pointwise DFT product $Y[k] = X[k]\,H[k]$. Because $X[k] = X(e^{j 2\pi k/N})$ and $H[k] = H(e^{j 2\pi k/N})$, $Y[k]$ samples the DTFT $Y_{\text{lin}}(e^{j\omega}) = X(e^{j\omega}) H(e^{j\omega})$ of the **linear convolution** $y_{\text{lin}}[n] = (x * h)[n]$, whose support spans $[0, L_x + L_h - 2]$ (length $L_x + L_h - 1$).

Applying the time-aliasing identity above immediately shows that the inverse $N$-point DFT computes **circular convolution** $y_{\text{circ}}[n]$:

$$y_{\text{circ}}[n] = (x \circledast_N h)[n] = \sum_{m=0}^{N-1} x[m]\,h[(n - m) \bmod N] = \sum_{r=-\infty}^{\infty} y_{\text{lin}}[n - r N].$$

For $r \ge 1$, the wrapped tail $y_{\text{lin}}[n + N]$ overlaps $[0, N-1]$ whenever $L_x + L_h - 2 \ge N$. Therefore, $y_{\text{circ}}[n] = y_{\text{lin}}[n]$ for all $0 \le n \le N - 1$ if and only if the zero-padded FFT length satisfies:

$$N \ge L_x + L_h - 1.$$

### C. Radix-2 Cooley–Tukey Decimation-in-Time (DIT) Butterfly Derivation

Direct DFT evaluation requires $N^2$ complex multiplications. Assume $N = 2^\nu$ is a power of two and split the sum into even indices ($n = 2r$) and odd indices ($n = 2r + 1$), $r = 0, \dots, N/2 - 1$:

$$X[k] = \sum_{r=0}^{N/2 - 1} x[2r]\,W_N^{2 r k} + W_N^k \sum_{r=0}^{N/2 - 1} x[2r + 1]\,W_N^{2 r k}.$$

Because $W_N^2 = e^{-j 2\pi (2)/N} = e^{-j 2\pi / (N/2)} = W_{N/2}$, each sum is an exact $(N/2)$-point DFT—call them $E[k]$ (even) and $O[k]$ (odd)—which are periodic in $k$ with period $N/2$. Exploiting half-period twiddle symmetry $W_N^{k + N/2} = e^{-j\pi} W_N^k = -W_N^k$ yields the **radix-2 DIT butterfly pair** for $k = 0, \dots, N/2 - 1$:

$$X[k] = E[k] + W_N^k\,O[k], \qquad X\!\left[k + \frac{N}{2}\right] = E[k] - W_N^k\,O[k].$$

Each pair shares **one** complex multiplication $W_N^k O[k]$, so combining two $(N/2)$-point DFTs costs $N/2$ complex multiplies. Letting $M(N)$ denote total complex multiplications yields the exact recurrence:

$$M(N) = 2 M\!\left(\frac{N}{2}\right) + \frac{N}{2}, \qquad M(1) = 0.$$

Unrolling $\nu = \log_2 N$ stages gives $M(N) = 2^\nu M(1) + \nu \frac{N}{2} = \frac{N}{2}\log_2 N$ ($O(N\log_2 N)$), producing an arithmetic speedup ratio over direct evaluation of:

$$\text{Speedup}(N) = \frac{N^2}{(N/2)\log_2 N} = \frac{2N}{\log_2 N}.$$

For $N = 4096 = 2^{12}$, direct DFT needs $16{,}777{,}216$ complex multiplies versus $24{,}576$ for radix-2 FFT—a $682.7\times$ reduction.

### D. Window Leakage, Hann vs. Rectangular Main-Lobe/Sidelobe Proof, and Scalloping Loss

Truncating a unit complex tone $e^{j\omega_0 n}$ with an $N$-point window $w[n]$ yields DTFT $X_w(e^{j\omega}) = W(e^{j(\omega - \omega_0)})$. For the rectangular window $w_{\text{rect}}[n] = 1$, $W_{\text{rect}}(e^{j\omega}) = e^{-j\omega(N-1)/2} \frac{\sin(\omega N / 2)}{\sin(\omega / 2)}$. If $\omega_0 = 2\pi k_0 / N$ with integer $k_0$, every bin $k \ne k_0$ sits on an exact zero of $W_{\text{rect}}$ (zero leakage); if $k_0$ is fractional ($k_0 = m + \delta$, $|\delta| \le 0.5$), bin energy leaks across all bins with slowly decaying $O(1/\Delta k)$ sidelobes ($-13.3\text{ dB}$ peak sidelobe, $-6\text{ dB/octave}$ decay) and worst-case half-bin ($\delta = 0.5$) scalloping attenuation $\mathrm{sinc}(0.5) = 2/\pi \approx 0.6366$ ($3.92\text{ dB}$ loss).

Now write the periodic **Hann window** in exponential form:

$$w_{\text{Hann}}[n] = \frac{1}{2}\left(1 - \cos\!\left(\frac{2\pi n}{N}\right)\right) = \frac{1}{2}\,w_{\text{rect}}[n] - \frac{1}{4} e^{j \frac{2\pi}{N} n} w_{\text{rect}}[n] - \frac{1}{4} e^{-j \frac{2\pi}{N} n} w_{\text{rect}}[n].$$

Taking the DTFT via modulation yields a three-term Dirichlet superposition:

$$W_{\text{Hann}}(e^{j\omega}) = \frac{1}{2}\,W_{\text{rect}}(e^{j\omega}) - \frac{1}{4}\,W_{\text{rect}}\!\left(e^{j(\omega - 2\pi/N)}\right) - \frac{1}{4}\,W_{\text{rect}}\!\left(e^{j(\omega + 2\pi/N)}\right).$$

Shifting the linear phase factor $e^{-j\omega(N-1)/2}$ by $\pm 2\pi/N$ introduces $e^{\pm j\pi} = -1$, flipping both $-\frac{1}{4}$ signs to $+\frac{1}{4}$ in the real Dirichlet envelope. For large $N$ with normalized bin offset $\delta = \frac{N\omega}{2\pi}$, normalizing by DC coherent gain $G_c = \frac{1}{N}\sum_{n=0}^{N-1} w_{\text{Hann}}[n] = \frac{1}{2}$ yields:

$$\frac{|W_{\text{Hann}}(\delta)|}{|W_{\text{Hann}}(0)|} \approx \left|\mathrm{sinc}(\delta) + \frac{1}{2}\mathrm{sinc}(\delta - 1) + \frac{1}{2}\mathrm{sinc}(\delta + 1)\right| = \left|\frac{\sin(\pi\delta)}{\pi\delta(1 - \delta^2)}\right|.$$

This single closed form proves all four Hann trade-offs simultaneously:
1. **Main-lobe doubling:** The poles at $\delta = \pm 1$ cancel zeros of $\sin(\pi\delta)$ (giving amplitude $0.5$ at $\delta = \pm 1$), pushing the first null to $\delta = \pm 2$ (null-to-null width $4\Delta f$, twice the rectangular $2\Delta f$).
2. **Rapid sidelobe cancellation:** For $|\delta| \gg 1$, the denominator scales as $\delta^3$, accelerating asymptotic roll-off from $-6\text{ dB/octave}$ to **$-18\text{ dB/octave}$** and slashing peak sidelobe from $-13.3\text{ dB}$ to **$-31.5\text{ dB}$**.
3. **Reduced half-bin scalloping loss:** Evaluating at $\delta = 0.5$ gives $\frac{1}{\pi(0.5)(0.75)} = \frac{8}{3\pi} \approx 0.8488$, limiting worst-case scalloping attenuation to $-20\log_{10}(8/(3\pi)) \approx 1.424\text{ dB}$ (versus $3.922\text{ dB}$ for rectangular).

## 3. Quantitative Scaling & Regime Comparison

| Window / Algorithm Choice | Main-Lobe Width (Null-to-Null) | Peak Sidelobe & Roll-Off | Coherent Gain $G_c$ | Worst-Case Scalloping Loss |
| --- | --- | --- | --- | --- |
| Rectangular ($w[n] = 1$) | $2\Delta f$ (finest two-tone resolution) | $-13.3\text{ dB}$; $-6\text{ dB/oct}$ | $1.000$ | $3.922\text{ dB}$ ($\delta = 0.5$) |
| Hann (raised cosine) | $4\Delta f$ | $-31.5\text{ dB}$; $-18\text{ dB/oct}$ | $0.500$ | $1.424\text{ dB}$ ($\delta = 0.5$) |
| Hamming ($0.54 - 0.46\cos$) | $4\Delta f$ | $-42.7\text{ dB}$; $-6\text{ dB/oct}$ | $0.540$ | $1.78\text{ dB}$ |
| Blackman (3-term cosine) | $6\Delta f$ | $-58.1\text{ dB}$; $-18\text{ dB/oct}$ | $0.420$ | $1.10\text{ dB}$ |
| Radix-2 FFT vs. Direct DFT | Same $\Delta f = f_s/N$ | Identical exact algebra | — | Speedup $2N / \log_2 N$ multiplies |

## 4. Worked Example: Bin Mapping, FFT Speedup, and Hann Scalloping Loss

Suppose $f_s = 8.0\text{ kHz}$ and $N = 512$ samples:

1. **Bin Spacing and Frequency:** $\Delta f = 8000 / 512 = 15.625\text{ Hz}$. Bin $k = 64$ maps to $64 \times 15.625 = 1000.0\text{ Hz}$.
2. **FFT Speedup:** At $N = 512 = 2^9$, $\text{Speedup} = 2(512)/9 = 1024/9 \approx 113.78\times$.
3. **Hann Main-Lobe Width, Coherent Gain, and Scalloping Loss:** The Hann null-to-null width is $4\Delta f = 62.5\text{ Hz}$ (twice rectangular $31.25\text{ Hz}$), coherent gain is $G_c = 0.5$, and a tone placed midway between bins ($\delta = 0.5$, e.g., $1007.8125\text{ Hz}$) reads at fraction $\frac{8}{3\pi} \approx 0.8488$ of its coherent-gain peak, an attenuation of $-20\log_{10}(8/(3\pi)) \approx 1.4236\text{ dB}$.

## 5. Model Breakdown & Practical Signal-Chain Confounders

1. **Zero-padding illusion of resolution:** Zero-padding $N_{\text{pad}} = 4 L$ interpolates smooth curves over the same $W(\omega)$ kernel and reduces scalloping loss, but cannot separate two tones spaced closer than the window main-lobe width set by actual capture duration $L / f_s$.
2. **Amplitude vs. power window scaling confusion:** Correcting single-tone peak magnitude requires dividing by coherent gain $G_c = \frac{1}{N}\sum w[n]$ ($0.5$ for Hann), whereas correcting broadband noise power spectral density requires dividing by equivalent noise bandwidth factor $\frac{1}{N}\sum w^2[n]$ ($3/8 = 0.375$ for Hann).
3. **Periodic vs. symmetric Hann endpoints:** Using $N-1$ instead of $N$ in the cosine denominator alters coherent gain by $O(1/N)$; spectral-analysis FFTs use the periodic form $2\pi n / N$, while symmetric FIR filter design uses $2\pi n / (N - 1)$.
4. **In-place butterfly bit-reversal and fixed-point scaling:** Real embedded FFT engines incur memory-stride overhead and require per-stage right-shifts ($1/2$ per butterfly stage) to prevent accumulator overflow, adding quantization noise proportional to $\log_2 N$.

All DFT/FFT parameters and window budgets here are original synthetic teaching models with no hardware benchmarking, RF compliance, or clinical diagnostic claims.
