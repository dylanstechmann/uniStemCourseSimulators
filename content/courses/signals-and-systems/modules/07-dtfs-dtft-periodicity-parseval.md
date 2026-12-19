# Discrete-Time Fourier Series (DTFS) and Discrete-Time Fourier Transform (DTFT): Periodicity and Parseval

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or licensing claims.

## 1. Discrete-Time Fourier Series (DTFS) for $N$-Periodic Sequences

Because $e^{j (2\pi/N)(k + N) n} = e^{j (2\pi/N) k n}$ for all integers $n$ and $k$, there are only $N$ distinct harmonically related DT complex exponentials of period $N$. Consequently, the DTFS is a finite $N$-term sum with no convergence or Gibbs overshoot issues:

$$x[n] = \sum_{k=0}^{N-1} a_k\,e^{j k (2\pi/N) n}, \qquad a_k = \frac{1}{N} \sum_{n=0}^{N-1} x[n]\,e^{-j k (2\pi/N) n}.$$

Both $x[n]$ and the coefficient sequence $a_k$ are periodic with period $N$. By Parseval's relation for the DTFS, average power equals the sum of squared coefficient magnitudes over one period:

$$P_{\text{avg}} = \frac{1}{N} \sum_{n=0}^{N-1} |x[n]|^2 = \sum_{k=0}^{N-1} |a_k|^2.$$

## 2. Discrete-Time Fourier Transform (DTFT) and $2\pi$-Periodicity

For aperiodic sequences $x[n] \in \ell_1(\mathbb{Z})$ or $\ell_2(\mathbb{Z})$, the DTFT maps an integer-indexed sequence to a **continuous** function of angular frequency $\omega$ that is **strictly periodic with period $2\pi$**:

$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n}, \qquad x[n] = \frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{j\omega})\,e^{j\omega n}\,d\omega.$$

Periodicity $X(e^{j(\omega + 2\pi)}) = X(e^{j\omega})$ is an exact mathematical consequence of $n \in \mathbb{Z}$. High discrete frequencies cluster around $\omega = \pm\pi$ (where $e^{j\pi n} = (-1)^n$ oscillates fastest), while low frequencies cluster near $\omega = 0$ and $\pm 2\pi k$. For real $x[n]$, $|X(e^{j\omega})|$ is even and $\angle X(e^{j\omega})$ is odd on $(-\pi, \pi]$.

Key DTFT operational pairs include:
- **Geometric Sequence:** $a^n u[n] \leftrightarrow \frac{1}{1 - a e^{-j\omega}}$ for $|a| < 1$.
- **Ideal DT Low-Pass Filter:** $H(e^{j\omega}) = 1$ for $|\omega| \le \omega_c$ ($0 < \omega_c < \pi$) and $0$ on $(\omega_c, \pi]$ inverts to $h[n] = \frac{\sin(\omega_c n)}{\pi n}$, with $h[0] = \omega_c / \pi$.
- **Parseval's Identity:** $\sum_{n=-\infty}^{\infty} |x[n]|^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |X(e^{j\omega})|^2\,d\omega$.

## 3. Convolution, Difference, and Modulation Properties

Discrete convolution $(x * h)[n]$ transforms into pointwise multiplication $X(e^{j\omega}) H(e^{j\omega})$, while windowing (multiplying $x[n] w[n]$ in time) produces **periodic circular convolution** $\frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{j\theta}) W(e^{j(\omega - \theta)})\,d\theta$ in frequency. Time-differencing $x[n] - x[n-1]$ multiplies $X(e^{j\omega})$ by $(1 - e^{-j\omega}) = 2j e^{-j\omega/2}\sin(\omega/2)$, suppressing DC and accentuating high frequencies near $\pi$.

## 4. Worked Example: Geometric DTFT Magnitude, DTFS Power, and Ideal Filter Impulse

1. **Geometric Sequence Magnitude:** For $h[n] = 2 (0.6)^n u[n]$, $H(e^{j\omega}) = \frac{2}{1 - 0.6 e^{-j\omega}}$. At $\omega = \pi/2$, $e^{-j\pi/2} = -j$, giving $|1 + j0.6| = \sqrt{1.36} \approx 1.16619$ and $|H(e^{j\pi/2})| = 2 / \sqrt{1.36} \approx 1.7150$.
2. **DTFS Power:** A period-$N=4$ real sequence has DTFS coefficients $a_0 = 1.0$, $a_1 = a_3^* = 0.5 j$, and $a_2 = -1.5$. Total average power is $1.0^2 + 2(0.5^2) + (-1.5)^2 = 1.0 + 0.5 + 2.25 = 3.75$.
3. **Ideal DT LPF Samples:** If $H(e^{j\omega}) = 1$ for $|\omega| \le \pi/3$, then $h[0] = \frac{\pi/3}{\pi} = 1/3$ and $h[1] = \frac{\sin(\pi/3)}{\pi} = \frac{\sqrt{3}}{2\pi} \approx 0.27566$.

## 5. Model Assumptions and Scope Boundaries

DTFS and DTFT expressions assume exact discrete indexing without sampling jitter or finite-word-length quantization. Ideal brick-wall DT filters ($\sin(\omega_c n)/(\pi n)$) are non-causal and infinite-length, requiring truncation and windowing for finite-length realization.
