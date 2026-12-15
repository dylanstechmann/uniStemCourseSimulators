# Discrete Fourier Transform, FFT Complexity, Aliasing, and Spectral Differentiation

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Discrete Fourier Transform, Unitarity, and Parseval's Identity

Sampling a periodic function $u(x)$ on $[0, 2\pi)$ at $N$ equispaced grid points $x_j = 2\pi j / N$ ($j = 0, \dots, N-1$) maps the physical vector $u \in \mathbb{C}^N$ to discrete Fourier coefficients $\hat{u} \in \mathbb{C}^N$ via the **Discrete Fourier Transform (DFT)** and its inverse:

$$\hat{u}_k = \sum_{j=0}^{N-1} u_j\,e^{-i 2\pi j k / N}, \qquad u_j = \frac{1}{N}\sum_{k=0}^{N-1} \hat{u}_k\,e^{+i 2\pi j k / N}.$$

Normalizing by $1/\sqrt{N}$ makes the DFT matrix $U_{kj} = \frac{1}{\sqrt{N}} e^{-i 2\pi j k / N}$ **unitary** ($U^* U = I_N$, condition number $\kappa_2(U) = 1.0$), yielding **Parseval's energy conservation**:

$$\sum_{j=0}^{N-1} |u_j|^2 = \frac{1}{N} \sum_{k=0}^{N-1} |\hat{u}_k|^2.$$

## 2. Cooley–Tukey FFT Complexity and Butterfly Recursion

Direct matrix-vector multiplication $F_N u$ requires $N^2$ complex multiply-add operations. When $N = 2^m$ is a power of two, the **Cooley–Tukey Fast Fourier Transform (FFT)** splits $\hat{u}_k$ into even-indexed ($u_{2r}$) and odd-indexed ($u_{2r+1}$) sub-sequences of length $N/2$:

$$\hat{u}_k = E_k + \omega_N^k O_k, \qquad \hat{u}_{k + N/2} = E_k - \omega_N^k O_k, \qquad \omega_N = e^{-i 2\pi / N},$$

using the periodicity $E_{k+N/2} = E_k$, $O_{k+N/2} = O_k$, and half-period symmetry $\omega_N^{k + N/2} = -\omega_N^k$. The recurrence $T(N) = 2\,T(N/2) + cN$ yields **$O(N \log_2 N)$** arithmetic complexity (specifically $\approx 5 N \log_2 N$ real floating-point operations for complex-to-complex radix-2 FFT). For $N = 1024 = 2^{10}$, $N^2 = 1.049 \times 10^6$ versus $N\log_2 N = 1.024 \times 10^4$—a hundredfold speedup.

## 3. Sampling, Nyquist Frequency, and Aliasing Wrap-Around

Sampling a continuous signal $g(t) = \cos(2\pi f t)$ at rate $f_s = 1/\Delta t$ defines the **Nyquist frequency** $f_{\text{Nyq}} = f_s / 2$. Any frequency $|f| > f_{\text{Nyq}}$ cannot be distinguished from lower frequencies because $e^{i 2\pi (f \pm m f_s) n \Delta t} = e^{i 2\pi f n \Delta t}$ for integer $m$. The observed aliased frequency folded into $[0, f_s/2]$ is:

$$f_{\text{alias}} = \min_{m \in \mathbb{Z}} |f - m f_s|.$$

For real-valued inputs $u_j \in \mathbb{R}$, Hermitian symmetry $\hat{u}_{N-k} = \overline{\hat{u}_k}$ holds, and the $k$-th DFT bin corresponds to frequency $f_k = k f_s / N$ for $0 \le k \le N/2$.

## 4. Spectral Differentiation and Exponential vs. Algebraic Convergence

Differentiating the trigonometric interpolant on $[0, 2\pi)$ multiplies each centered wavenumber $k \in \{-N/2+1, \dots, N/2-1\}$ by $ik$ (setting the Nyquist mode $k = N/2$ weight to $0$ for odd derivatives):

$$\widehat{(u')}_k = i k\,\hat{u}_k, \qquad \widehat{(u'')}_k = -k^2\,\hat{u}_k.$$

For $C^\infty$ periodic analytic functions, spectral differentiation converges **exponentially** ($O(e^{-\alpha N})$), far surpassing fixed-order finite differences. However, if $u(x)$ is non-periodic across endpoints or has a jump discontinuity, Fourier modes decay only as $O(1/k)$, producing persistent ~9% **Gibbs overshoot** near jumps.

## 5. Worked Example: FFT Operation Savings, Aliasing Fold, and Parseval Check

1. **Aliasing fold:** A cosine wave at $f = 135\text{ Hz}$ is sampled at $f_s = 100\text{ Hz}$ (Nyquist $f_{\text{Nyq}} = 50\text{ Hz}$). Evaluating $|f - m f_s|$ for integers $m$: $m = 1 \implies |135 - 100| = 35\text{ Hz} \le 50\text{ Hz}$, so the sampled trace appears identically as a $35\text{ Hz}$ wave.
2. **4-point DFT and Parseval:** For $u = [1, 0, -1, 0]^T$:
   - $\hat{u}_0 = 1 + 0 - 1 + 0 = 0$.
   - $\hat{u}_1 = 1 + 0 - (-1)e^{-i\pi} = 1 - (-1) = 2$.
   - $\hat{u}_2 = 1 + 0 - 1 + 0 = 0$.
   - $\hat{u}_3 = 1 - (-1)e^{-i3\pi} = 2$.
   - Physical energy: $\sum |u_j|^2 = 1^2 + (-1)^2 = 2$; spectral energy: $\frac{1}{4}(0 + 2^2 + 0 + 2^2) = \frac{8}{4} = 2$, confirming Parseval's identity.
3. **Complexity ratio:** At $N = 4096 = 2^{12}$, direct DFT complexity $N^2 = 16{,}777{,}216$ exceeds $N\log_2 N = 4096 \times 12 = 49{,}152$ by a factor of $4096 / 12 \approx 341.3\times$.

## 6. Model Assumptions and Scope Boundaries

Standard DFT spectral differentiation assumes periodic domains and uniform grids; non-periodic boundary-value problems require Chebyshev/Legendre polynomial bases to avoid artificial boundary discontinuities. Spectral convolution ($u * v = \text{IFFT}(\text{FFT}(u)\odot\text{FFT}(v))$) implements *circular* convolution unless zero-padded to length $\ge N_u + N_v - 1$. All examples are synthetic numerical illustrations.
