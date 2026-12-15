# Discrete-Time LTI Convolution Sum, Difference Equations, and Impulse/Step Response

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical claims.

## 1. The Discrete-Time Convolution Sum and Support

Representing an arbitrary sequence as $x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k]$ and invoking linearity and shift-invariance produces the discrete-time convolution sum:

$$y[n] = (x * h)[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k] = \sum_{k=-\infty}^{\infty} h[k]\,x[n - k].$$

If $x[n]$ has finite support $[N_{x1}, N_{x2}]$ ($L_x = N_{x2} - N_{x1} + 1$ samples) and $h[n]$ has finite support $[N_{h1}, N_{h2}]$ ($L_h$ samples), then $y[n]$ is zero outside $[N_{x1} + N_{h1}, N_{x2} + N_{h2}]$, giving output length $L_y = L_x + L_h - 1$. A DT LTI system is causal if and only if $h[n] = 0$ for $n < 0$, and BIBO stable if and only if its impulse response is absolutely summable:

$$\|h\|_{\ell_1} = \sum_{n=-\infty}^{\infty} |h[n]| < \infty.$$

For a causal geometric impulse response $h[n] = C r^n u[n]$, absolute summability holds if and only if $|r| < 1$, yielding $\sum_{n=0}^\infty |C||r|^n = |C| / (1 - |r|)$.

## 2. Linear Constant-Coefficient Difference Equations (LCCDEs)

Many causal discrete-time filters and physical discretizations are specified recursively by an $N$-th order linear constant-coefficient difference equation:

$$\sum_{k=0}^{N} a_k\,y[n - k] = \sum_{m=0}^{M} b_m\,x[n - m], \qquad a_0 \neq 0.$$

Solving an LCCDE requires $N$ auxiliary conditions (typically $y[-1], \dots, y[-N]$) and splits cleanly into two physically meaningful parts:
- **Zero-Input Response $y_{\text{zi}}[n]$:** Response with $x[n] \equiv 0$ driven solely by initial memory $y[-1], \dots, y[-N]$.
- **Zero-State Response $y_{\text{zs}}[n]$:** Response with initial rest ($y[-1] = \dots = y[-N] = 0$) driven solely by $x[n]$.

Only the zero-state map $x[n] \mapsto y_{\text{zs}}[n]$ (with initial rest) is linear and time-invariant! When $y[-1] \neq 0$, doubling $x[n]$ does not double the total output $y[n] = y_{\text{zi}}[n] + y_{\text{zs}}[n]$ because $y_{\text{zi}}[n]$ remains unchanged.

## 3. FIR vs. IIR Impulse Responses and Steady-State Step Gain

When $a_k = 0$ for all $k \ge 1$, $y[n] = \frac{1}{a_0}\sum_{m=0}^M b_m x[n - m]$ has a **Finite Impulse Response (FIR)** of length at most $M + 1$ and is automatically BIBO stable for bounded coefficients. When at least one $a_k \neq 0$ ($k \ge 1$) produces non-canceling feedback poles, the impulse response generally persists forever (**Infinite Impulse Response, IIR**).

If the system is BIBO stable and driven by a unit step $x[n] = u[n]$, the steady-state step value $y_{\text{ss}} = \lim_{n\to\infty} y[n]$ satisfies $y[n - k] \to y_{\text{ss}}$ and $x[n - m] \to 1$, giving the algebraic DC gain directly from the coefficients:

$$y_{\text{ss}} = H(1) = \frac{\sum_{m=0}^{M} b_m}{\sum_{k=0}^{N} a_k}.$$

## 4. Worked Example: Finite Convolution, Zero-Input/Zero-State Split, and Step Gain

Consider a causal first-order system $y[n] - 0.5 y[n-1] = 3 x[n]$ with initial state $y[-1] = 4$ and input $x[n] = 2 u[n]$:

1. **Impulse Response:** Setting initial rest and $x[n] = \delta[n]$ yields $h[n] = 3(0.5)^n u[n]$. Its $\ell_1$ norm is $3 / (1 - 0.5) = 6.0 < \infty$, confirming BIBO stability.
2. **Zero-Input vs. Zero-State at $n = 2$:**
   - With $x[n] = 0$: $y_{\text{zi}}[0] = 0.5(4) = 2$, $y_{\text{zi}}[1] = 1$, $y_{\text{zi}}[2] = 0.5(4)^0 \cdot 4(0.5)^3 = 0.5$.
   - With $y[-1] = 0$ and $x[n] = 2 u[n]$: $y_{\text{zs}}[2] = \sum_{k=0}^2 2 \cdot 3(0.5)^k = 6(1 + 0.5 + 0.25) = 10.5$.
   - Total output: $y[2] = y_{\text{zi}}[2] + y_{\text{zs}}[2] = 11.0$.
3. **Second-Order Steady-State Step Gain:** For $y[n] - 0.8 y[n-1] + 0.2 y[n-2] = 1.5 x[n] + 0.5 x[n-1]$, assuming stability (verify pole magnitudes before applying!), $y_{\text{ss}} = (1.5 + 0.5) / (1 - 0.8 + 0.2) = 2.0 / 0.4 = 5.0$.

## 5. Model Assumptions and Scope Boundaries

Infinite-precision real arithmetic is assumed throughout; fixed-point quantization limit cycles and coefficient rounding sensitivity in high-order direct-form IIR filters are outside this module. Always check characteristic root magnitudes $|r_k| < 1$ before invoking the steady-state step-gain formula $y_{\text{ss}} = H(1)$.
