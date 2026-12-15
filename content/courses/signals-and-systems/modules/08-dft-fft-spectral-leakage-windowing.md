# Discrete Fourier Transform (DFT), Cooley–Tukey FFT Complexity, Spectral Leakage, and Windowing

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or RF-certification claims.

## 1. The $N$-Point DFT and Frequency-Bin Resolution

While the DTFT evaluates $X(e^{j\omega})$ over a continuum $\omega \in [0, 2\pi)$, digital computation samples $X(e^{j\omega})$ at $N$ uniform frequencies $\omega_k = 2\pi k / N$ ($k = 0, 1, \dots, N-1$) for a finite $N$-point block $x[0], \dots, x[N-1]$:

$$X[k] = \sum_{n=0}^{N-1} x[n]\,e^{-j \frac{2\pi}{N} k n}, \qquad x[n] = \frac{1}{N} \sum_{k=0}^{N-1} X[k]\,e^{j \frac{2\pi}{N} k n}.$$

Notice the normalization convention: unlike the $1/N$ factor on the forward DTFS analysis sum, the standard DFT puts $1/N$ on the inverse transform (making Parseval's identity $\sum_{n=0}^{N-1}|x[n]|^2 = \frac{1}{N}\sum_{k=0}^{N-1}|X[k]|^2$). When $x[n]$ originates from uniform sampling at rate $f_s$, bin $k$ corresponds to physical frequency $f_k = k \Delta f$ for $0 \le k \le N/2$, with bin spacing and frequency resolution governed by total observation duration $T_{\text{obs}} = N / f_s$:

$$\Delta f = \frac{f_s}{N} = \frac{1}{T_{\text{obs}}}.$$

Zero-padding a length-$L$ signal to $N > L$ interpolates denser points along the **same** underlying DTFT (reducing scalloping loss between bins) without narrowing the main-lobe width set by $L$.

## 2. Radix-2 Cooley–Tukey FFT Arithmetic Complexity

Direct evaluation of all $N$ DFT bins requires $N^2$ complex multiplications and $N(N-1)$ complex additions. When $N = 2^\nu$ is a power of two, the decimation-in-time Cooley–Tukey Fast Fourier Transform (FFT) splits the sum recursively into even- and odd-indexed length-$N/2$ DFTs using twiddle-factor symmetry $W_N^{k + N/2} = -W_N^k$:

$$\text{Complex multiplications (radix-2 FFT)} \approx \frac{N}{2}\log_2 N, \qquad \text{Speedup ratio} = \frac{N^2}{(N/2)\log_2 N} = \frac{2N}{\log_2 N}.$$

For $N = 4096 = 2^{12}$, direct evaluation needs $16{,}777{,}216$ complex multiplications compared to $24{,}576$ for radix-2 FFT—a $682.7\times$ reduction.

## 3. Circular Convolution, Spectral Leakage, and Tapered Windows

Multiplying two $N$-point DFTs $Y[k] = X[k] H[k]$ yields $N$-point **circular convolution** $x[n] \circledast_N h[n]$, which matches linear convolution only if $N \ge L_x + L_h - 1$ (zero-padding both sequences to avoid time-domain wraparound aliasing).

When truncating an eternal sinusoid $e^{j\omega_0 n}$ with an $N$-point window $w[n]$, the DTFT becomes $W(e^{j(\omega - \omega_0)})$. If $\omega_0 = 2\pi k_0 / N$ with integer $k_0$, all remaining $N-1$ DFT bins sit on exact zeros of the rectangular Dirichlet kernel, producing zero leakage. If $k_0$ is non-integer, energy spills across every bin (**spectral leakage**).

Replacing the rectangular window ($w_{\text{rect}}[n] = 1$, peak sidelobe $-13.3\text{ dB}$, null-to-null main-lobe width $2\Delta f$) with a raised-cosine **Hann window**

$$w_{\text{Hann}}[n] = 0.5\left(1 - \cos\!\left(\frac{2\pi n}{N}\right)\right)$$

trades a $2\times$ wider main lobe ($4\Delta f$ null-to-null, coherent amplitude gain $0.5$) for dramatically lower sidelobes ($-31.5\text{ dB}$ peak sidelobe and $18\text{ dB/octave}$ decay), preventing strong tones from masking nearby weak components.

## 4. Worked Example: Bin Mapping, FFT Speedup, and Window Main Lobe

Suppose $f_s = 8.0\text{ kHz}$ and $N = 512$ samples:

1. **Bin Spacing and Frequency:** $\Delta f = 8000 / 512 = 15.625\text{ Hz}$. Bin $k = 64$ maps to $64 \times 15.625 = 1000.0\text{ Hz}$.
2. **FFT Speedup:** At $N = 512 = 2^9$, $\text{Speedup} = 2(512)/9 = 1024/9 \approx 113.78\times$.
3. **Hann Main-Lobe Width and Coherent Gain:** The Hann window's null-to-null main-lobe width is $4 \Delta f = 62.5\text{ Hz}$ (twice the rectangular width $31.25\text{ Hz}$), and raw sinusoidal peak amplitudes scale by the coherent gain $G_c = 0.5$.

## 5. Model Assumptions and Scope Boundaries

Complex-multiply counts assume textbook radix-2 decimation without hardware-specific SIMD, cache, or mixed-radix optimizations. Hann window periodic vs. symmetric endpoints differ by $O(1/N)$ in coherent gain; in large-$N$ asymptotic expressions $G_c = 0.5$ is exact for the periodic definition $\frac{1}{N}\sum_{n=0}^{N-1} w_{\text{Hann}}[n]$.
