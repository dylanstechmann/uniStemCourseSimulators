# Discrete-Time Fourier Series (DTFS) and Discrete-Time Fourier Transform (DTFT): Periodicity and Parseval

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or licensing claims.

## 1. Discrete-Time Fourier Series (DTFS) for $N$-Periodic Sequences

Because $e^{j (2\pi/N)(k + N) n} = e^{j (2\pi/N) k n}$ for all integers $n$ and $k$, there are only $N$ distinct harmonically related DT complex exponentials of period $N$. Consequently, the DTFS is an exact finite $N$-term expansion with zero convergence or Gibbs overshoot issues:

$$x[n] = \sum_{k=0}^{N-1} a_k\,e^{j k (2\pi/N) n}, \qquad a_k = \frac{1}{N} \sum_{n=0}^{N-1} x[n]\,e^{-j k (2\pi/N) n}.$$

Both $x[n]$ and $a_k$ repeat with period $N$, and Parseval's relation equates average sample power over one period to $\sum_{k=0}^{N-1} |a_k|^2$.

## 2. Discrete-Time Fourier Transform (DTFT) and Operational Properties

For aperiodic sequences $x[n] \in \ell^1(\mathbb{Z})$ or $\ell^2(\mathbb{Z})$, the DTFT produces a continuous, **$2\pi$-periodic** spectrum $X(e^{j\omega})$:

$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n}, \qquad x[n] = \frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{j\omega})\,e^{j\omega n}\,d\omega.$$

High discrete frequencies cluster near $\omega = \pm\pi$ (alternating $(-1)^n$), while DC sits at $\omega = 0$ and $\pm 2\pi k$. Key pairs and properties include:
- **Geometric Sequence:** $a^n u[n] \leftrightarrow \frac{1}{1 - a e^{-j\omega}}$ for $|a| < 1$.
- **Ideal DT Low-Pass Filter:** $H(e^{j\omega}) = 1$ on $|\omega| \le \omega_c < \pi$ and $0$ on $(\omega_c, \pi]$ inverts to $h[n] = \frac{\sin(\omega_c n)}{\pi n}$ ($h[0] = \omega_c / \pi$).
- **Convolution & Differencing:** $(x * h)[n] \leftrightarrow X(e^{j\omega}) H(e^{j\omega})$; first-order differencing $x[n] - x[n-1]$ multiplies $X(e^{j\omega})$ by $(1 - e^{-j\omega}) = 2j e^{-j\omega/2}\sin(\omega/2)$.
- **Modulation:** $x[n] \cos(\omega_0 n) \leftrightarrow \frac{1}{2}\left[X(e^{j(\omega - \omega_0)}) + X(e^{j(\omega + \omega_0)})\right]$, evaluated modulo $2\pi$.

## 3. First-Principles Derivation

### A. Finite-Dimensional $\mathbb{C}^N$ Unitary Orthogonality of the DTFS

Define the $N$ complex harmonic vectors $\phi_k[n] = e^{j \frac{2\pi}{N} k n}$ for $k, n \in \{0, 1, \dots, N-1\}$. Their discrete inner product evaluates via the finite geometric sum:

$$\sum_{n=0}^{N-1} \phi_m[n]\,\phi_k^*[n] = \sum_{n=0}^{N-1} \left(e^{j \frac{2\pi}{N}(m - k)}\right)^n = \begin{cases} N, & m - k \equiv 0 \pmod{N}, \\[4pt] \dfrac{1 - e^{j 2\pi(m - k)}}{1 - e^{j \frac{2\pi}{N}(m - k)}} = 0, & m - k \not\equiv 0 \pmod{N}. \end{cases}$$

Writing $U_{n,k} = \frac{1}{\sqrt{N}} e^{j \frac{2\pi}{N} k n}$ forms an $N \times N$ unitary matrix ($U^\dagger U = I_N$, $U^{-1} = U^\dagger$). Therefore, any vector $\mathbf{x} \in \mathbb{C}^N$ expands **identically** with zero truncation residual as $\mathbf{x} = \sqrt{N}\,U \mathbf{a}$ with $\mathbf{a} = \frac{1}{\sqrt{N}} U^\dagger \mathbf{x}$, immediately recovering the DTFS pair and proving DTFS Parseval conservation via unitary norm preservation:

$$\frac{1}{N}\sum_{n=0}^{N-1} |x[n]|^2 = \frac{1}{N}\|\mathbf{x}\|_2^2 = \frac{1}{N}\|\sqrt{N}\,U \mathbf{a}\|_2^2 = \|\mathbf{a}\|_2^2 = \sum_{k=0}^{N-1} |a_k|^2.$$

### B. Limiting Derivation of the $2\pi$-Periodic DTFT from Aperiodic Sequences

Take a finite-duration (or $\ell^1$-decaying) aperiodic sequence $x[n]$ and construct its $N$-periodic replication $\tilde{x}_N[n] = \sum_{r=-\infty}^{\infty} x[n - r N]$ for large $N$. Choosing the symmetric index range $n \in [-\lfloor (N-1)/2 \rfloor, \lfloor N/2 \rfloor]$ so $\tilde{x}_N[n] = x[n]$ on one period, the DTFS coefficients satisfy:

$$N a_k = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j \omega_k n} = X(e^{j\omega_k}), \qquad \omega_k = \frac{2\pi k}{N}, \quad \Delta\omega = \frac{2\pi}{N}.$$

Substituting $a_k = \frac{\Delta\omega}{2\pi} X(e^{j\omega_k})$ into the synthesis sum over one symmetric frequency period $\omega_k \in (-\pi, \pi]$ gives:

$$\tilde{x}_N[n] = \frac{1}{2\pi}\sum_{k} X(e^{j\omega_k})\,e^{j\omega_k n}\,\Delta\omega.$$

Letting $N \to \infty$ sends $\Delta\omega \to d\omega$ and $\tilde{x}_N[n] \to x[n]$ while keeping the frequency integration interval fixed at $[-\pi, \pi]$ (unlike the CTFT, whose interval expands to $(-\infty, \infty)$!):

$$x[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi} X(e^{j\omega})\,e^{j\omega n}\,d\omega.$$

Strict $2\pi$-periodicity $X(e^{j(\omega + 2\pi)}) = \sum_n x[n] e^{-j\omega n} e^{-j 2\pi n} = X(e^{j\omega})$ holds unconditionally because $e^{-j 2\pi n} = 1$ for every integer $n \in \mathbb{Z}$. Direct substitution confirms exact inversion:

$$\frac{1}{2\pi}\int_{-\pi}^{\pi} \left\{\sum_{m=-\infty}^{\infty} x[m]\,e^{-j\omega m}\right\} e^{j\omega n}\,d\omega = \sum_{m=-\infty}^{\infty} x[m]\left\{\frac{1}{2\pi}\int_{-\pi}^{\pi} e^{j\omega(n - m)}\,d\omega\right\} = \sum_{m=-\infty}^{\infty} x[m]\,\delta[n - m] = x[n].$$

### C. Dirichlet-Kernel Windowing and Periodic Frequency Convolution

Multiplying an infinite sequence $x[n]$ by a finite causal rectangular window $w_M[n] = 1$ for $0 \le n \le M - 1$ (and $0$ elsewhere) produces $x_w[n] = x[n]\,w_M[n]$. Substituting the inverse DTFT of $x[n]$ into the forward DTFT of $x_w[n]$ yields **periodic (circular) convolution** over $[-\pi, \pi]$:

$$X_w(e^{j\omega}) = \sum_{n=-\infty}^{\infty} \left\{\frac{1}{2\pi}\int_{-\pi}^{\pi} X(e^{j\theta})\,e^{j\theta n}\,d\theta\right\} w_M[n]\,e^{-j\omega n} = \frac{1}{2\pi}\int_{-\pi}^{\pi} X(e^{j\theta})\,W_M\!\left(e^{j(\omega - \theta)}\right) d\theta.$$

Evaluating the geometric sum for $W_M(e^{j\omega})$ yields the **discrete Dirichlet kernel**:

$$W_M(e^{j\omega}) = \sum_{n=0}^{M-1} e^{-j\omega n} = \frac{1 - e^{-j\omega M}}{1 - e^{-j\omega}} = e^{-j\omega\frac{M - 1}{2}}\,\frac{\sin(\omega M / 2)}{\sin(\omega / 2)}.$$

Its first nulls occur at $\omega = \pm 2\pi / M$ (main-lobe width $4\pi / M$), with linear phase slope $-(M-1)/2$. Consequently, truncating an ideal brick-wall LPF impulse $h[n] = \frac{\sin(\omega_c n)}{\pi n}$ to $M$ taps convolves the ideal step transition with $W_M(e^{j\omega})$, smearing the cutoff over width $\sim 4\pi/M$ and producing persistent $\approx 8.95\%$ passband/stopband Gibbs ripples regardless of $M$.

### D. DTFT Parseval Energy Theorem

For $x, y \in \ell^2(\mathbb{Z})$, substitute $y^*[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi} Y^*(e^{j\omega})\,e^{-j\omega n}\,d\omega$ into $\sum_{n=-\infty}^{\infty} x[n]\,y^*[n]$ and interchange sum and integral:

$$\sum_{n=-\infty}^{\infty} x[n]\,y^*[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi} Y^*(e^{j\omega})\left\{\sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n}\right\} d\omega = \frac{1}{2\pi}\int_{-\pi}^{\pi} X(e^{j\omega})\,Y^*(e^{j\omega})\,d\omega.$$

Setting $y = x$ proves **DTFT Parseval's theorem**:

$$E_\infty = \sum_{n=-\infty}^{\infty} |x[n]|^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi} |X(e^{j\omega})|^2\,d\omega,$$

allowing exact closed-form $\ell^2$ energy evaluation of infinite sinc or modulated-sinc sequences directly from boxcar frequency support without summing infinite series term by term.

## 4. Quantitative Scaling & Regime Comparison

| Representation | Time Domain | Frequency Domain | Parseval Identity | Convergence / Artifact Regime |
| --- | --- | --- | --- | --- |
| DTFS | $N$-periodic discrete $x[n]$ | $N$-periodic discrete $a_k$ | $\frac{1}{N}\sum_{0}^{N-1}|x[n]|^2 = \sum_{0}^{N-1}|a_k|^2$ | Exact finite algebra; zero Gibbs overshoot |
| DTFT ($\ell^1$ sequence) | Aperiodic discrete $x[n]$ | $2\pi$-periodic continuous $X(e^{j\omega})$ | $\sum|x[n]|^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi}|X|^2\,d\omega$ | Uniformly continuous spectrum; no impulses |
| DTFT ($\ell^2 \setminus \ell^1$, e.g. sinc) | Slow $O(1/n)$ tail | Discontinuous boxcar on $[-\pi, \pi]$ | Valid in $\ell^2$ mean-square limit | Truncating to $M$ taps causes $\approx 8.95\%$ Gibbs ripples |
| Windowed DTFT $x[n]w_M[n]$ | Finite length $M$ | Circular convolution with $W_M(e^{j\omega})$ | Energy reduced by window taper | Main-lobe width $4\pi/M$ sets frequency resolution |
| DT modulation $x[n]\cos(\omega_0 n)$ | Real modulated sequence | Shifts $X$ by $\pm\omega_0 \pmod{2\pi}$ | $E_y = \frac{1}{2}E_x$ if shifted copies stay disjoint | Overlapping copies across $\pm\pi$ cause frequency wraparound |

## 5. Worked Example: Geometric DTFT, DTFS Power, Ideal LPF, and Modulated Sinc Energy

1. **Geometric Sequence Magnitude:** For $h[n] = 2 (0.6)^n u[n]$, $H(e^{j\omega}) = \frac{2}{1 - 0.6 e^{-j\omega}}$. At $\omega = \pi/2$, $|1 + j 0.6| = \sqrt{1.36} \approx 1.1662$, giving $|H(e^{j\pi/2})| = 2/\sqrt{1.36} \approx 1.7150$.
2. **DTFS Power & Ideal LPF Samples:** A period-$N=4$ sequence with $a_0 = 1.0$, $a_1 = a_3^* = 0.5 j$, $a_2 = -1.5$ has average power $1.0^2 + 2(0.5^2) + (-1.5)^2 = 3.75$. An ideal DT LPF with cutoff $\pi/3$ gives $h[0] = 1/3$ and $h[1] = \frac{\sin(\pi/3)}{\pi} \approx 0.2757$.
3. **Modulated DT Sinc Energy via Parseval:** Compute $E_\infty = \sum_{n=-\infty}^{\infty} |x[n]|^2$ for $x[n] = 7.0\,\frac{\sin(3\pi n / 8)}{\pi n}\cos\!\left(\frac{\pi}{2} n\right)$. The baseband factor $g[n] = 7.0\,\frac{\sin(3\pi n / 8)}{\pi n}$ has rectangular DTFT $G(e^{j\omega}) = 7.0$ on $[-3\pi/8, 3\pi/8]$. Multiplying by $\cos(\pi n / 2)$ shifts half-amplitude replicas ($3.5$) to $[\pi/8, 7\pi/8]$ and $[-7\pi/8, -\pi/8]$, which remain strictly inside $(-\pi, \pi)$ and disjoint (total spectral width $3\pi/2$). By DTFT Parseval:
   $$E_\infty = \frac{1}{2\pi}\left(\frac{3\pi}{2}\right)(3.5)^2 = \frac{3}{4}(12.25) = 9.1875.$$

## 6. Model Breakdown & Practical Signal-Chain Confounders

1. **Frequency wraparound across $\omega = \pm\pi$ during modulation:** If baseband cutoff $\omega_c$ and carrier $\omega_0$ satisfy $\omega_0 + \omega_c > \pi$, shifted replicas fold across $\pm\pi$ via $2\pi$-periodicity and interfere constructively/destructively, breaking the $E_y = \frac{1}{2} E_x$ energy halving rule.
2. **Non-causal truncation and delay overhead:** Implementing a finite causal FIR approximation to $\frac{\sin(\omega_c n)}{\pi n}$ requires shifting by $(M-1)/2$ samples and tapering with a smooth window (Hann, Hamming, or Kaiser) to suppress Gibbs stopband ripples below $-50\text{ dB}$.
3. **Non-uniform sample jitter:** DTFT $2\pi$-periodicity assumes exact uniform sampling intervals $n T_s$; clock jitter spreads narrowband tones into broadband phase-noise floors.
4. **Finite-word-length quantization:** Quantizing filter taps $h[n]$ shifts spectral zeros and caps achievable stopband attenuation near roughly $6 B\text{ dB}$ for $B$-bit coefficients.

All discrete sequences and spectra here are original synthetic teaching models and make no operational RF licensing, hardware qualification, or clinical device claims.
