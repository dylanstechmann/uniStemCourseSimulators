# Discrete-Time LTI Convolution Sum, Difference Equations, and Impulse/Step Response

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical claims.

## 1. The Discrete-Time Convolution Sum and Support

Every discrete-time LTI system is uniquely characterized by its unit-sample (impulse) response $h[n] = \mathcal{T}\{\delta[n]\}$, yielding the discrete-time convolution sum:

$$y[n] = (x * h)[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k] = \sum_{k=-\infty}^{\infty} h[k]\,x[n - k].$$

If $x[n]$ has finite support $[N_{x1}, N_{x2}]$ ($L_x = N_{x2} - N_{x1} + 1$ samples) and $h[n]$ has finite support $[N_{h1}, N_{h2}]$ ($L_h$ samples), then $y[n]$ is zero outside $[N_{x1} + N_{h1}, N_{x2} + N_{h2}]$, giving output length $L_y = L_x + L_h - 1$. A DT LTI system is causal if and only if $h[n] = 0$ for $n < 0$, and BIBO stable if and only if its impulse response is absolutely summable ($h \in \ell^1(\mathbb{Z})$):

$$\|h\|_{\ell^1} = \sum_{n=-\infty}^{\infty} |h[n]| < \infty.$$

For a causal geometric impulse response $h[n] = C r^n u[n]$, absolute summability holds if and only if $|r| < 1$, yielding $\sum_{n=0}^\infty |C|\,|r|^n = |C| / (1 - |r|)$.

## 2. Linear Constant-Coefficient Difference Equations (LCCDEs)

Many causal discrete-time filters and numerical physical discretizations are specified recursively by an $N$-th order linear constant-coefficient difference equation:

$$\sum_{k=0}^{N} a_k\,y[n - k] = \sum_{m=0}^{M} b_m\,x[n - m], \qquad a_0 \neq 0.$$

Solving an LCCDE forward for $n \ge 0$ requires $N$ auxiliary conditions (typically $y[-1], \dots, y[-N]$) and splits cleanly into two physically meaningful parts:
- **Zero-Input Response $y_{\text{zi}}[n]$:** Response with $x[n] \equiv 0$ driven solely by initial memory $y[-1], \dots, y[-N]$.
- **Zero-State Response $y_{\text{zs}}[n]$:** Response with initial rest ($y[-1] = \dots = y[-N] = 0$) driven solely by $x[n]$.

Only the zero-state map $x[n] \mapsto y_{\text{zs}}[n]$ (with initial rest) is linear and time-invariant. When initial memory is nonzero, doubling $x[n]$ does not double the total output $y[n] = y_{\text{zi}}[n] + y_{\text{zs}}[n]$ because $y_{\text{zi}}[n]$ remains unchanged.

## 3. FIR vs. IIR Impulse Responses and Steady-State Step Gain

When $a_k = 0$ for all $k \ge 1$, $y[n] = \frac{1}{a_0}\sum_{m=0}^M b_m x[n - m]$ has a **Finite Impulse Response (FIR)** of length at most $M + 1$ and is automatically BIBO stable for bounded coefficients. When at least one $a_k \neq 0$ ($k \ge 1$) produces non-canceling feedback poles, the impulse response generally persists forever (**Infinite Impulse Response, IIR**).

If the system is BIBO stable and driven by a unit step $x[n] = u[n]$, the steady-state step value $y_{\text{ss}} = \lim_{n\to\infty} y[n]$ satisfies $y[n - k] \to y_{\text{ss}}$ and $x[n - m] \to 1$, giving the algebraic DC gain directly from the coefficients:

$$y_{\text{ss}} = H(1) = \frac{\sum_{m=0}^{M} b_m}{\sum_{k=0}^{N} a_k}.$$

## 4. First-Principles Derivation

### A. Discrete Convolution Sum and Support-Bound Proof

Write any sequence identically as a weighted superposition of shifted unit samples $x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k]$. Applying a linear, shift-invariant operator $\mathcal{T}$ with $\mathcal{T}\{\delta[n]\} = h[n]$ gives:

$$y[n] = \mathcal{T}\!\left\{\sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k]\right\} = \sum_{k=-\infty}^{\infty} x[k]\,\mathcal{T}\{\delta[n - k]\} = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k].$$

If $x[k] = 0$ outside $N_{x1} \le k \le N_{x2}$ and $h[m] = 0$ outside $N_{h1} \le m \le N_{h2}$, a nonzero term $x[k]\,h[n - k]$ requires simultaneously $N_{x1} \le k \le N_{x2}$ and $N_{h1} \le n - k \le N_{h2}$. Adding the two inequalities yields $N_{x1} + N_{h1} \le n \le N_{x2} + N_{h2}$, proving the output span contains at most:

$$L_y = (N_{x2} + N_{h2}) - (N_{x1} + N_{h1}) + 1 = (N_{x2} - N_{x1} + 1) + (N_{h2} - N_{h1} + 1) - 1 = L_x + L_h - 1$$

nonzero samples.

### B. Homogeneous + Particular LCCDE Solution Structure

Write the LCCDE using the backward shift operator $q^{-1} y[n] = y[n - 1]$:

$$A(q^{-1})\,y[n] = B(q^{-1})\,x[n], \qquad A(q^{-1}) = \sum_{k=0}^{N} a_k q^{-k}, \quad B(q^{-1}) = \sum_{m=0}^{M} b_m q^{-m}.$$

Because $A(q^{-1})$ is linear, any two solutions $y_1[n], y_2[n]$ to the forced equation satisfy $A(q^{-1})(y_1[n] - y_2[n]) = 0$. Therefore every solution decomposes into a particular solution $y_p[n]$ plus a homogeneous solution $y_h[n]$ lying in $\ker(A(q^{-1}))$:

$$y[n] = y_h[n] + y_p[n].$$

Substituting the geometric trial ansatz $y_h[n] = r^n$ ($r \ne 0$) into $\sum_{k=0}^N a_k y_h[n - k] = 0$ and multiplying by $r^{N - n}$ yields the $N$-th degree **characteristic polynomial**:

$$\sum_{k=0}^{N} a_k r^{N - k} = a_0 \prod_{i=1}^{p} (r - r_i)^{m_i} = 0, \qquad \sum_{i=1}^{p} m_i = N.$$

If a root $r_i$ has multiplicity $m_i = 1$, it contributes $c_i r_i^n$. If $m_i > 1$, differentiating $(q - r_i)^{m_i} r^n = (r - r_i)^{m_i} r^n$ with respect to $r$ up to $m_i - 1$ times at $r = r_i$ proves that the $m_i$ linearly independent basis modes are $r_i^n, n r_i^n, \dots, n^{m_i - 1} r_i^n$. Hence the general homogeneous solution is:

$$y_h[n] = \sum_{i=1}^{p} \left(\sum_{j=0}^{m_i - 1} c_{i,j}\,n^j\right) r_i^n.$$

For $x[n] = \delta[n]$ under initial rest ($y[-1] = \dots = y[-N] = 0$), solving the recursion forward generates $h[0], \dots, h[N - 1]$ directly from $a_k, b_m$, which uniquely fix all $N$ constants $c_{i,j}$ (plus finite impulses $\delta[n - l]$ if $M \ge N$).

### C. Zero-Input vs. Zero-State Linearity Decomposition Proof

Let $\mathbf{y}_0 = (y[-1], y[-2], \dots, y[-N])^T \in \mathbb{C}^N$ collect the initial memory prior to $n = 0$. Define two auxiliary problems on $n \ge 0$:
1. $A(q^{-1}) y_{\text{zi}}[n] = 0$ with initial state $\mathbf{y}_0$.
2. $A(q^{-1}) y_{\text{zs}}[n] = B(q^{-1}) x[n]$ with initial rest $\mathbf{0}$.

Form the sum $y[n] = y_{\text{zi}}[n] + y_{\text{zs}}[n]$. By linearity of $A(q^{-1})$, for every $n \ge 0$:

$$A(q^{-1})\!\left(y_{\text{zi}}[n] + y_{\text{zs}}[n]\right) = A(q^{-1}) y_{\text{zi}}[n] + A(q^{-1}) y_{\text{zs}}[n] = 0 + B(q^{-1}) x[n],$$

and on $n \in \{-N, \dots, -1\}$ the initial vector is $\mathbf{y}_0 + \mathbf{0} = \mathbf{y}_0$. By uniqueness of the forward recursion ($a_0 \ne 0$), $y[n] = y_{\text{zi}}[n] + y_{\text{zs}}[n]$ identically for all $n \ge 0$. Notice that $y_{\text{zi}}$ is linear in $\mathbf{y}_0$ and $y_{\text{zs}}$ is linear (and shift-invariant for causal inputs) in $x[n]$, so total output is **bilinearly separable** across $(\mathbf{y}_0, x)$—not linear in $x$ alone unless $\mathbf{y}_0 = \mathbf{0}$. Moreover, note the structural distinction: $y_{\text{zi}}[n]$ consists purely of homogeneous modes, whereas $y_{\text{zs}}[n]$ generally contains **both** particular modes and homogeneous transient modes needed to enforce initial rest.

### D. Exact Necessary-and-Sufficient $\ell^1(\mathbb{Z})$ BIBO Stability Proof

**Sufficiency:** If $\|h\|_{\ell^1} = \sum_{k=-\infty}^{\infty} |h[k]| < \infty$ and $|x[n]| \le B_x$ for all $n$, then:

$$|y[n]| = \left|\sum_{k=-\infty}^{\infty} h[k]\,x[n - k]\right| \le \sum_{k=-\infty}^{\infty} |h[k]|\,|x[n - k]| \le B_x \|h\|_{\ell^1} < \infty.$$

**Necessity and Peak Attainment:** Construct the bounded input $x_*[n] = B_x\,\mathrm{sgn}\!\left(h[-n]\right)$ (or $B_x h^*[-n]/|h[-n]|$ for complex $h$, $0$ where $h = 0$). Then $|x_*[n]| \le B_x$ for all $n$, while at $n = 0$:

$$y_*[0] = \sum_{k=-\infty}^{\infty} h[k]\,x_*[-k] = B_x \sum_{k=-\infty}^{\infty} |h[k]| = B_x \|h\|_{\ell^1}.$$

Thus $\|h\|_{\ell^1} < \infty$ is both necessary and sufficient for BIBO stability. Applying the ratio test to every causal LCCDE mode $n^j r_i^n u[n]$ gives $\lim_{n\to\infty} \frac{(n+1)^j |r_i|^{n+1}}{n^j |r_i|^n} = |r_i|$, proving a causal LCCDE (without pole–zero cancellations hiding unstable modes) is BIBO stable if and only if **every characteristic root satisfies $|r_i| < 1$** (strictly inside the unit circle). Even a simple root right on $|r_i| = 1$ (e.g., an accumulator $r = 1$ or marginal resonator $r = e^{\pm j\omega_0}$) gives $\sum_{n=0}^\infty |r_i|^n = \infty$ and is BIBO unstable.

## 5. Quantitative Scaling & Regime Comparison

| DT System Structure | Impulse Length $L_h$ | BIBO Criterion | Transient Decay Rate / Scaling |
| --- | --- | --- | --- |
| Non-recursive FIR ($a_{k\ge 1} = 0$) | Finite ($L_h \le M + 1$) | Always stable for bounded $b_m$ | Exact finite settling in $M$ samples |
| Causal stable IIR ($0 < |r_{\max}| < 1$) | Infinite | $\|h\|_{\ell^1} < \infty \iff \max_i |r_i| < 1$ | Envelope decays as $|r_{\max}|^n$; settling $\approx \frac{\ln(1/\epsilon)}{\ln(1/|r_{\max}|)}$ |
| Marginally damped IIR ($|r_{\max}| = 1$) | Infinite | Unstable ($\|h\|_{\ell^1} = \infty$) | Bounded sinusoid at $\angle r_i$ grows linearly as $O(n)$ |
| Unstable IIR ($|r_{\max}| > 1$) | Infinite | Unstable ($\|h\|_{\ell^1} = \infty$) | Exponential divergence $|r_{\max}|^n \to \infty$ |
| Alternating-sign IIR ($r_i < 0$) | Infinite | $\|h\|_{\ell^1} > |H(1)|$ | Worst-case input $(-1)^n$ hits Nyquist gain $|H(-1)|$ |

## 6. Worked Example: Convolution, Zero-Input/Zero-State Split, and Alternating $\ell^1$ Norm

1. **First-Order Zero-Input vs. Zero-State Split:** Consider $y[n] - 0.5 y[n-1] = 3 x[n]$ with initial state $y[-1] = 4$ and input $x[n] = 2 u[n]$:
   - Impulse response (initial rest, $x[n] = \delta[n]$): $h[n] = 3(0.5)^n u[n]$, with $\|h\|_{\ell^1} = 3/(1 - 0.5) = 6.0 < \infty$.
   - Zero-input ($x[n] = 0$): $y_{\text{zi}}[n] = 4(0.5)^{n+1}$, giving $y_{\text{zi}}[0] = 2$, $y_{\text{zi}}[1] = 1$, $y_{\text{zi}}[2] = 0.5$.
   - Zero-state ($y[-1] = 0$): $y_{\text{zs}}[2] = \sum_{k=0}^2 2 \cdot 3(0.5)^k = 6(1 + 0.5 + 0.25) = 10.5$.
   - Total output: $y[2] = y_{\text{zi}}[2] + y_{\text{zs}}[2] = 11.0$.
2. **Second-Order Steady-State Step Gain:** For $y[n] - 0.8 y[n-1] + 0.2 y[n-2] = 1.5 x[n] + 0.5 x[n-1]$, roots are $0.4 \pm j 0.2$ with $|r| = \sqrt{0.20} \approx 0.447 < 1$ (BIBO stable), so $y_{\text{ss}} = (1.5 + 0.5)/(1 - 0.8 + 0.2) = 5.0$.
3. **Second-Order Characteristic Roots & Alternating $\ell^1$ Norm:** Consider causal $y[n] + 0.1 y[n-1] - 0.2 y[n-2] = 9.0 x[n]$ under initial rest. Its characteristic polynomial $r^2 + 0.1 r - 0.2 = (r + 0.5)(r - 0.4) = 0$ yields roots $r_1 = -0.5, r_2 = 0.4$ (both inside $|r| < 1$). Matching $h[0] = 9.0$ and $h[1] = -0.1(9.0) = -0.9$ gives $C_1 + C_2 = 9.0$ and $-0.5 C_1 + 0.4 C_2 = -0.9 \implies C_1 = 5.0, C_2 = 4.0$, so $h[n] = \left(5(-0.5)^n + 4(0.4)^n\right) u[n]$. For even $n = 2m$, $h[2m] > 0$; for odd $n = 2m + 1$, $h[2m+1] = -2.5(0.25)^m + 1.6(0.16)^m < 0$ for every $m \ge 0$. Hence $|h[n]| = (-1)^n h[n]$, yielding:
   $$\|h\|_{\ell^1} = \sum_{n=0}^{\infty} (-1)^n h[n] = \frac{5}{1 - 0.5} + \frac{4}{1 + 0.4} = 10 + \frac{20}{7} = \frac{90}{7} \approx 12.8571,$$
   strictly exceeding the DC step gain $H(1) = 9.0 / (1 + 0.1 - 0.2) = 10.0$.

## 7. Model Breakdown & Practical Signal-Chain Confounders

1. **Fixed-point quantization limit cycles in recursive IIR filters:** Infinite-precision LCCDE theory guarantees $y_{\text{zi}}[n] \to 0$ whenever $|r_i| < 1$, whereas fixed-point rounding inside feedback loops can sustain zero-input periodic limit-cycle oscillations even when $x[n] \equiv 0$.
2. **Coefficient quantization sensitivity in high-order direct-form IIRs:** Perturbing direct-form denominator coefficients $a_k$ by tiny finite-word-length errors moves clustered roots near $|r| \approx 1$ disproportionately (Wilkinson sensitivity), potentially pushing a stable filter outside $|r| = 1$ unless factored into second-order biquad cascades.
3. **Overflow wraparound nonlinearity:** Two's-complement arithmetic overflow inside recursive accumulators creates large-amplitude nonlinear oscillations; practical DSP implementations scale internal nodes using the $\ell^1$ norm bound (to guarantee zero overflow) or $\ell^2$ norm scaling with saturation guards.
4. **Hidden unstable modes via algebraic cancellation:** Canceling a pole–zero factor at $|r| \ge 1$ in an input–output difference equation masks an internally unstable state mode that still diverges under tiny nonzero initial conditions or floating-point rounding perturbations.

All difference equations and numerical trajectories here are original synthetic teaching models; physical embedded DSP firmware qualification, hardware control certification, and clinical instrumentation design remain strictly outside this course.
