# Continuous- and Discrete-Time Signals: Symmetry, Energy/Power, and Transformations

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational RF-licensing, diagnostic medical-device, or hardware-certification claims.

## 1. Signal Domains, Energy, and Average Power

A continuous-time (CT) signal $x(t)$ maps real time $t \in \mathbb{R}$ to real or complex amplitudes, whereas a discrete-time (DT) signal $x[n]$ is indexed strictly over integers $n \in \mathbb{Z}$. Separating signals by finite total energy versus finite non-zero average power determines which transform representations converge without generalized functions.

In normalized amplitude units ($1\text{ }\Omega$ load convention), total CT signal energy $E_\infty$ and time-averaged power $P_\infty$ are defined by:

$$E_\infty = \int_{-\infty}^{\infty} |x(t)|^2\,dt, \qquad P_\infty = \lim_{T \to \infty} \frac{1}{2T} \int_{-T}^{T} |x(t)|^2\,dt.$$

In discrete time, integrals become sums over integer indices:

$$E_\infty = \sum_{n=-\infty}^{\infty} |x[n]|^2, \qquad P_\infty = \lim_{N \to \infty} \frac{1}{2N+1} \sum_{n=-N}^{N} |x[n]|^2.$$

An **energy signal** satisfies $0 < E_\infty < \infty$ and therefore $P_\infty = 0$ (for example, $x(t) = A e^{-\alpha t} u(t)$ with $\alpha > 0$, which integrates to $E_\infty = A^2/(2\alpha)$). A **power signal** satisfies $0 < P_\infty < \infty$ and $E_\infty = \infty$; any periodic waveform with finite power per period falls into this class. If $x(t)$ is periodic with fundamental period $T_0$, its average power simplifies to one period integral $\frac{1}{T_0}\int_0^{T_0} |x(t)|^2\,dt$, and for a sum of orthogonal complex exponentials or non-degenerate sinusoids at distinct harmonic frequencies, cross terms vanish so total average power equals the sum of individual modal powers $\sum_k |A_k|^2/2$ for real cosines/sines.

## 2. Independent-Variable Transformations and DT Periodicity

Affine transformations of the independent variable $y(t) = x(a t - b)$ combine time shifting, scaling, and reversal ($a < 0$). Evaluating $y(t)$ safely avoids order-of-operations mistakes by factoring out the scaling coefficient $a$:

$$y(t) = x\!\left(a\left(t - \frac{b}{a}\right)\right).$$

Equivalently, any boundary or feature occurring at $t_0$ in $x(t)$ moves to $t = (t_0 + b)/a$ in $y(t)$. When $a > 1$, the waveform compresses horizontally by factor $a$; when $0 < a < 1$, it stretches; when $a < 0$, it reflects across $t = 0$. In discrete time, scaling $x[k n]$ by integer $k > 1$ decimates samples (discarding indices not divisible by $k$), whereas $x[n/k]$ requires inserting zeros for non-integer ratios.

Discrete-time sinusoids $x[n] = \cos(\omega_0 n + \phi)$ exhibit a major structural difference from continuous-time sinusoids. Because $n$ takes integer values only, $x[n + N] = x[n]$ holds for a positive integer $N$ if and only if $\omega_0 N = 2\pi m$ for some integer $m$, i.e., $\omega_0 / (2\pi) = m/N \in \mathbb{Q}$ is rational. Furthermore, $\omega_0$ and $\omega_0 + 2\pi k$ produce identical discrete sample sequences, so the highest distinct oscillation rate for a real DT sinusoid occurs at $\omega_0 = \pi$ radians per sample (alternating sign $(-1)^n$).

## 3. Even–Odd Symmetry and Orthogonal Energy Decomposition

Any signal defined on symmetric support decomposes uniquely into an even component $x_e$ and an odd component $x_o$:

$$x_e(t) = \frac{x(t) + x(-t)}{2}, \qquad x_o(t) = \frac{x(t) - x(-t)}{2}, \qquad x(t) = x_e(t) + x_o(t).$$

In the special case of a purely causal CT signal ($x(t) = 0$ for $t < 0$), $x(t)$ and $x(-t)$ have disjoint support except at the measure-zero point $t = 0$, guaranteeing $E_e = E_o = \frac{1}{2} E_x$. In discrete time, however, the sample $n = 0$ carries nonzero point mass $|x[0]|^2$, creating an exact boundary asymmetry between $E_e$ and $E_o$ derived below.

## 4. First-Principles Derivation

### A. Hilbert-Space $L^2 / \ell^2$ Geometry and Energy–Power Mutual Exclusion

Finite-energy CT signals form the complex Hilbert space $L^2(\mathbb{R})$ equipped with the inner product and induced norm:

$$\langle x, y \rangle_{L^2} = \int_{-\infty}^{\infty} x(t)\,y^*(t)\,dt, \qquad \|x\|_{L^2} = \sqrt{\langle x, x \rangle_{L^2}} = \sqrt{E_\infty}.$$

Similarly, finite-energy DT sequences form $\ell^2(\mathbb{Z})$ with $\langle x, y \rangle_{\ell^2} = \sum_{n=-\infty}^{\infty} x[n]\,y^*[n]$. By the Cauchy–Schwarz inequality $|\langle x, y \rangle| \le \|x\|\,\|y\|$, the energy of any sum $x + y$ satisfies:

$$E_{x+y} = \|x + y\|^2 = \|x\|^2 + \|y\|^2 + 2\,\mathrm{Re}\langle x, y \rangle.$$

When $\langle x, y \rangle = 0$ (orthogonality), energies add linearly: $E_{x+y} = E_x + E_y$. Analogously, finite-power periodic signals with common period $T_0$ admit the time-averaged inner product $\langle x, y \rangle_P = \frac{1}{T_0}\int_0^{T_0} x(t)\,y^*(t)\,dt$. For two distinct harmonics $e^{j k \omega_0 t}$ and $e^{j m \omega_0 t}$ ($k \ne m$, $\omega_0 = 2\pi / T_0$),

$$\langle e^{j k \omega_0 t}, e^{j m \omega_0 t} \rangle_P = \frac{1}{T_0}\int_0^{T_0} e^{j(k - m)\omega_0 t}\,dt = \left.\frac{e^{j(k - m)\omega_0 t}}{j(k - m)\omega_0 T_0}\right|_0^{T_0} = \frac{e^{j 2\pi (k-m)} - 1}{j 2\pi (k - m)} = 0,$$

proving that distinct harmonics are mutually orthogonal and total average power equals the sum of component powers.

To prove mutual exclusion between finite-energy and finite-power classes, suppose $0 \le E_\infty < \infty$. For every $T > 0$, $\int_{-T}^T |x(t)|^2\,dt \le E_\infty$, so

$$0 \le P_\infty = \lim_{T \to \infty} \frac{1}{2T}\int_{-T}^{T} |x(t)|^2\,dt \le \lim_{T \to \infty} \frac{E_\infty}{2T} = 0 \implies P_\infty = 0.$$

Conversely, if $P_\infty > 0$, there exists $T_1 > 0$ such that for all $T \ge T_1$, $\frac{1}{2T}\int_{-T}^{T} |x(t)|^2\,dt \ge \frac{1}{2} P_\infty$, implying $\int_{-T}^{T} |x(t)|^2\,dt \ge T P_\infty \to \infty$ as $T \to \infty$; hence $E_\infty = \infty$. Signals such as $x(t) = t\,u(t)$ have $E_\infty = \infty$ and $P_\infty = \infty$, belonging to neither class.

### B. Orthogonal Projection Proof of Even–Odd Decomposition (CT vs. DT)

Define the time-reversal reflection operator $(\mathcal{R} x)(t) = x(-t)$. Because $\mathcal{R}^2 = \mathcal{I}$ and substituting $u = -t$ yields $\langle \mathcal{R} x, y \rangle = \langle x, \mathcal{R} y \rangle$, $\mathcal{R}$ is unitary and self-adjoint with eigenvalues $+1$ (even subspace $\mathcal{V}_e$) and $-1$ (odd subspace $\mathcal{V}_o$). The even and odd projectors are:

$$\mathcal{P}_e = \frac{\mathcal{I} + \mathcal{R}}{2}, \qquad \mathcal{P}_o = \frac{\mathcal{I} - \mathcal{R}}{2}.$$

Direct operator algebra verifies idempotence and orthogonality:

$$\mathcal{P}_e^2 = \frac{\mathcal{I} + 2\mathcal{R} + \mathcal{R}^2}{4} = \mathcal{P}_e, \qquad \mathcal{P}_o^2 = \mathcal{P}_o, \qquad \mathcal{P}_e \mathcal{P}_o = \frac{\mathcal{I} - \mathcal{R}^2}{4} = 0, \qquad \mathcal{P}_e + \mathcal{P}_o = \mathcal{I}.$$

Since $\mathcal{P}_e^\dagger = \mathcal{P}_e$, any $x \in L^2(\mathbb{R})$ or $\ell^2(\mathbb{Z})$ satisfies:

$$\langle x_e, x_o \rangle = \langle \mathcal{P}_e x, \mathcal{P}_o x \rangle = \langle x, \mathcal{P}_e \mathcal{P}_o x \rangle = 0 \implies \|x\|^2 = \|x_e\|^2 + \|x_o\|^2 \implies E_x = E_e + E_o.$$

Now evaluate the difference $E_e - E_o$ directly:

$$E_e - E_o = \frac{1}{4}\|x + \mathcal{R}x\|^2 - \frac{1}{4}\|x - \mathcal{R}x\|^2 = \mathrm{Re}\langle x, \mathcal{R}x \rangle.$$

In **continuous time**, if $x(t)$ is causal ($x(t) = 0$ for $t < 0$), then $x(t)\,x^*(-t) = 0$ everywhere except possibly at $t = 0$, which has Lebesgue measure zero; therefore $\langle x, \mathcal{R} x \rangle_{L^2} = 0$ and $E_e = E_o = \frac{1}{2} E_x$. In **discrete time**, however, a causal sequence ($x[n] = 0$ for $n < 0$) overlaps its reflection precisely at $n = 0$:

$$\langle x, \mathcal{R} x \rangle_{\ell^2} = \sum_{n=-\infty}^{\infty} x[n]\,x^*[-n] = |x[0]|^2 \implies E_e = \frac{E_x + |x[0]|^2}{2}, \qquad E_o = \frac{E_x - |x[0]|^2}{2}.$$

Thus $x_e[0] = x[0]$ retains the full origin energy while $x_o[0] = 0$, proving why naively applying $E_e = 0.5 E_x$ to a causal DT sequence with $x[0] \ne 0$ underestimates $E_e$ by $\frac{1}{2}|x[0]|^2$.

### C. Discrete-Time Complex Exponential Periodicity Condition

Consider $x[n] = e^{j\omega_0 n}$ with $\omega_0 \in \mathbb{R}$. Requiring $x[n + N] = x[n]$ for all $n \in \mathbb{Z}$ and some positive integer $N \in \mathbb{Z}^+$ gives:

$$e^{j\omega_0 (n + N)} = e^{j\omega_0 n} \iff e^{j\omega_0 N} = 1 \iff \omega_0 N = 2\pi m \quad (m \in \mathbb{Z}) \iff \frac{\omega_0}{2\pi} = \frac{m}{N} \in \mathbb{Q}.$$

Whenever $\omega_0 / (2\pi)$ is rational and expressed in lowest terms as $m_0 / N_0$ with $\gcd(|m_0|, N_0) = 1$ and $N_0 \ge 1$, the **fundamental period** is $N_0$, and $x[n]$ completes $|m_0|$ continuous cycles over $N_0$ discrete samples. If $\omega_0 / (2\pi) \notin \mathbb{Q}$ (for example $\omega_0 = 1\text{ rad/sample}$, where $1/(2\pi)$ is irrational), no positive integer $N$ satisfies $\omega_0 N = 2\pi m$, so $e^{j n}$ is strictly **aperiodic** in discrete time despite being periodic in continuous time. Moreover, replacing $\omega_0$ with $\omega_0 + 2\pi k$ ($k \in \mathbb{Z}$) gives $e^{j(\omega_0 + 2\pi k)n} = e^{j\omega_0 n} e^{j 2\pi k n} = e^{j\omega_0 n}$, establishing exact $2\pi$-periodicity in the discrete frequency parameter $\omega_0$.

### D. Affine Time-Scaling and Shifting Non-Commutativity and Energy Scaling

Define the time-shift operator $(\mathcal{S}_b x)(t) = x(t - b)$ and time-dilation operator $(\mathcal{D}_a x)(t) = x(a t)$ for $a \ne 0$. Composing them in both orders reveals strict non-commutativity:

$$(\mathcal{D}_a \circ \mathcal{S}_b x)(t) = (\mathcal{S}_b x)(a t) = x(a t - b), \qquad (\mathcal{S}_b \circ \mathcal{D}_a x)(t) = (\mathcal{D}_a x)(t - b) = x(a(t - b)) = x(a t - a b).$$

The two compositions coincide if and only if $b(a - 1) = 0$ (no shift or no scaling). To synthesize $y(t) = x(a t - b)$ cleanly, either shift first by $b$ then scale by $a$ ($\mathcal{D}_a \circ \mathcal{S}_b$), or scale first by $a$ then shift by $b/a$ ($\mathcal{S}_{b/a} \circ \mathcal{D}_a$).

To find the exact energy of $y(t) = x(a t - b)$ for $x \in L^2(\mathbb{R})$, substitute $u = a t - b$ ($du = a\,dt$). For $a > 0$, limits $(-\infty, \infty)$ remain unchanged; for $a < 0$, limits reverse to $(\infty, -\infty)$, introducing a minus sign that turns $1/a$ into $1/|a|$:

$$E_y = \int_{-\infty}^{\infty} |x(a t - b)|^2\,dt = \frac{1}{|a|}\int_{-\infty}^{\infty} |x(u)|^2\,du = \frac{E_x}{|a|}.$$

Pure time shifting ($|a| = 1$) and time reversal ($a = -1$) are unitary isometries preserving total signal energy, whereas time compression ($|a| > 1$) shrinks energy inversely with $|a|$ while preserving average power $P_y = P_x$ for power signals.

## 5. Quantitative Scaling & Regime Comparison

| Signal Class / Transformation | Governing Mathematical Criterion | Energy $E_\infty$ & Power $P_\infty$ | Critical Distinction / Breakdown Threshold |
| --- | --- | --- | --- |
| CT energy signal ($L^2$) | $\int_{-\infty}^{\infty} |x(t)|^2\,dt < \infty$ | $0 < E_\infty < \infty$, $P_\infty = 0$ | Decaying tail must exceed $t^{-1/2}$ as $|t| \to \infty$ |
| Periodic power signal | $x(t + T_0) = x(t)$ or $x[n + N] = x[n]$ | $E_\infty = \infty$, $P_\infty = \frac{1}{T_0}\int_{T_0}|x|^2\,dt$ | Cross-power vanishes iff harmonic frequencies are distinct |
| Causal even–odd split (CT vs. DT) | $x_e = \mathcal{P}_e x$, $x_o = \mathcal{P}_o x$ | CT: $E_e = E_o = \frac{1}{2}E_x$; DT: $E_e = \frac{E_x + |x[0]|^2}{2}$ | Ignoring $|x[0]|^2$ biases causal DT $E_e$ low by $\frac{1}{2}|x[0]|^2$ |
| Affine transform $x(a t - b)$ | $\mathcal{D}_a \circ \mathcal{S}_b = \mathcal{S}_{b/a} \circ \mathcal{D}_a$ | $E_y = E_x / |a|$; $P_y = P_x$ | Swapping shift/scale order shifts support by $b(1 - 1/a)$ |
| DT sinusoid $\cos(\omega_0 n)$ | $\omega_0 / (2\pi) = m / N \in \mathbb{Q}$ | Periodic iff rational; max rate at $\omega_0 = \pi$ | Irrational $\omega_0/(2\pi)$ never repeats; $|\omega_0| > \pi$ aliases |

## 6. Worked Example: Energy, Shift-Scale Mapping, and DT Periodicity

Consider a causal CT signal $x(t) = 4.0 e^{-2.0 t} u(t)$, a DT multi-tone $z[n] = 6\cos\!\left(\frac{\pi}{4}n\right) + 2\sin\!\left(\frac{\pi}{2}n\right)$, and a causal DT sequence $w[n] = 6.0(0.5)^n u[n]$:

1. **CT Energy and Even-Part Split:**
   $$E_\infty = \int_0^\infty 16.0 e^{-4.0 t}\,dt = \frac{16.0}{4.0} = 4.0.$$
   Because $x(t)$ vanishes for $t < 0$, its even component $x_e(t) = 2.0 e^{-2.0|t|}$ carries exact energy $E_e = 0.5 \times 4.0 = 2.0$.
2. **Shift-Scale Support Mapping:** For $y(t) = x(4.0 t - 8.0)$, factoring $4.0(t - 2.0)$ places the onset at $t = 2.0\text{ s}$, speeds decay by $4\times$ to $\alpha_{\text{new}} = 8.0\text{ s}^{-1}$, and scales energy to $E_y = E_x / 4.0 = 1.0$.
3. **DT Period and Average Power:** The term $\cos(\pi n / 4)$ has fundamental period $N_1 = 8$ ($m = 1$), while $\sin(\pi n / 2)$ has $N_2 = 4$ ($m = 1$). Their common period is $\mathrm{lcm}(8, 4) = 8$. Because the two harmonic frequencies $\pi/4$ and $\pi/2$ are distinct inside $(0, \pi)$, cross terms sum to zero over $8$ samples, giving $P_\infty = \frac{6^2}{2} + \frac{2^2}{2} = 18 + 2 = 20.0$.
4. **Causal DT Even-Part Boundary Term:** For $w[n] = 6.0(0.5)^n u[n]$, $E_w = \frac{36.0}{1 - 0.25} = 48.0$ and $w[0] = 6.0$. The exact even-part energy is $E_{w,e} = \frac{1}{2}(48.0 + 36.0) = 42.0$, whereas $E_{w,o} = \frac{1}{2}(48.0 - 36.0) = 6.0$, summing to $42.0 + 6.0 = 48.0$.

## 7. Model Breakdown & Practical Signal-Chain Confounders

1. **Non-unit physical load impedance and reactive loading:** Normalized $L^2$ energy and average power integrals adopt a $1\text{ }\Omega$ resistive load convention; real front-end circuits terminate into frequency-dependent impedances $Z_L(\omega)$ where actual dissipated power depends on $\mathrm{Re}\{V(j\omega) I^*(j\omega)\}/2$.
2. **Finite observation window truncation:** Real instruments never integrate over $(-\infty, \infty)$ or take $T \to \infty$; estimating $P_\infty$ over a non-integer number of periods introduces cross-term leakage bias between otherwise orthogonal sinusoids.
3. **Finite-word-length quantization and clock drift:** Representing $x[n]$ with $B$-bit ADC quantization adds noise floor energy proportional to $2^{-2B}/12$, while crystal clock frequency error shifts nominal rational frequencies slightly off-grid so mathematically periodic tones exhibit slow phase walk over long captures.
4. **Nonlinear clipping and DC offset contamination:** A small unremoved sensor DC bias $c_0$ adds $c_0^2$ to average power and turns a finite-energy transient into an infinite-energy power signal; ADC rail saturation introduces odd harmonics that break harmonic orthogonality checks.

All waveforms and calculations in this reading are original synthetic deterministic models; stochastic noise power spectral densities, hardware ADC qualification, FCC RF spectral compliance testing, and clinical biosignal diagnostics remain strictly outside this course.
