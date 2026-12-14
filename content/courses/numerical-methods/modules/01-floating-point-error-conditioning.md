# IEEE-754 Floating-Point Arithmetic, Rounding Error, Conditioning, and Stability

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Binary64 Representation and Unit Roundoff

Digital scientific computation represents real numbers on a finite discrete grid. Under the IEEE-754 double-precision (`binary64`) standard, a normalized nonzero floating-point number takes the form:

$$x = (-1)^s \left(1 + \sum_{k=1}^{52} b_k 2^{-k}\right) 2^E, \qquad -1022 \le E \le 1023,$$

where $s \in \{0, 1\}$ is the sign bit, $E$ is the unbiased exponent stored with bias $1023$ in 11 bits, and the 52 explicitly stored fraction bits yield $p = 53$ bits of binary significand precision. The spacing between $1.0$ and the next larger representable `binary64` value is machine epsilon:

$$\epsilon_{\text{mach}} = 2^{-52} \approx 2.220446049250313 \times 10^{-16}.$$

Near any normalized value $x$ with $2^E \le |x| < 2^{E+1}$, the distance to adjacent representable numbers is one unit in the last place, $\operatorname{ulp}(x) = 2^{E - 52} = 2^E \epsilon_{\text{mach}}$. When an exact real quantity $z$ is rounded to nearest-even $\operatorname{fl}(z)$, the relative rounding error is bounded by unit roundoff $u = \frac{1}{2}\epsilon_{\text{mach}} = 2^{-53} \approx 1.110223 \times 10^{-16}$:

$$\operatorname{fl}(z) = z(1 + \delta), \qquad |\delta| \le u.$$

Subnormal numbers fill the gap between $0$ and the smallest normalized magnitude $2^{-1022} \approx 2.225 \times 10^{-308}$ with gradually degrading relative precision down to $2^{-1074}$, preventing abrupt underflow jumps when subtracting nearly equal tiny quantities.

## 2. Forward Error, Backward Error, and Problem Conditioning

Evaluating a mathematical function $f(x)$ via an algorithm $\tilde{f}(x)$ introduces rounding perturbations. Two distinct diagnostics separate the sensitivity of the problem itself from the quality of the algorithm:

- **Forward error:** $\Delta y = \tilde{f}(x) - f(x)$, measuring deviation in output space.
- **Backward error:** The smallest input perturbation $\Delta x$ such that $\tilde{f}(x) = f(x + \Delta x)$. An algorithm is *backward stable* if $|\Delta x| / |x| = O(u)$ for every admissible input.

The sensitivity of the underlying mathematical map $f$ is measured by its relative condition number:

$$\kappa(f, x) = \lim_{\epsilon \to 0} \sup_{|\Delta x| \le \epsilon |x|} \frac{|f(x + \Delta x) - f(x)| / |f(x)|}{|\Delta x| / |x|} = \left|\frac{x\,f'(x)}{f(x)}\right|$$

for differentiable scalar maps. The fundamental error bound connects all three concepts:

$$\text{relative forward error} \lesssim \kappa(f, x) \times \text{relative backward error}.$$

Even an ideally backward-stable algorithm loses roughly $\log_{10}\kappa$ decimal digits of accuracy when $\kappa(f, x) \gg 1$. Conversely, an unstable algorithm generates large backward error even on well-conditioned problems ($\kappa \approx 1$).

## 3. Subtractive Cancellation and Stable Reformulation

Subtracting two nearly equal floating-point numbers $a \approx b$ that already carry relative errors $\delta_a, \delta_b \sim u$ leaves an absolute error of size $|a|\,u$ divided by the tiny difference $|a - b|$:

$$\frac{|(a - b) - (\hat{a} - \hat{b})|}{|a - b|} \le \frac{|a| + |b|}{|a - b|} u.$$

If $a$ and $b$ agree in their leading $m$ binary bits (or $d$ decimal digits), subtraction cancels those leading bits and amplifies prior rounding errors by $2^m$ (or $10^d$). Common algebraic remedies eliminate cancellation without changing the exact mathematical expression:
1. **Rationalization:** Replace $\sqrt{x + \delta} - \sqrt{x}$ with $\frac{\delta}{\sqrt{x + \delta} + \sqrt{x}}$ when $|\delta| \ll x$.
2. **Quadratic root reformulation:** For $ax^2 + bx + c = 0$ with $b > 0$ and $b^2 \gg 4ac$, compute the larger-magnitude root $x_1 = \frac{-b - \sqrt{b^2 - 4ac}}{2a}$ and obtain the smaller root via Vieta's product $x_2 = \frac{c}{a x_1}$.
3. **Specialized primitives:** Use $\operatorname{expm1}(x) = e^x - 1$ and $\operatorname{log1p}(x) = \ln(1 + x)$ for $|x| \ll 1$, or Kahan compensated summation when summing many terms of mixed magnitude.

## 4. Worked Example: Conditioning, Cancellation, and Vieta Reformulation

Consider evaluating $f(x) = \sqrt{x^2 + 1} - x$ at $x = 1.00 \times 10^4$, and separately solving $x^2 + 2000\,x + 1 = 0$:

1. **Relative condition number of $f(x) = \sqrt{x^2 + 1} - x$:** Since $f'(x) = \frac{x}{\sqrt{x^2+1}} - 1 = -\frac{f(x)}{\sqrt{x^2+1}}$,
   $$\kappa(f, x) = \left|\frac{x\,f'(x)}{f(x)}\right| = \frac{x}{\sqrt{x^2 + 1}} \approx 1.000.$$
   The problem itself is well-conditioned ($\kappa \approx 1$): small relative input perturbations produce small relative output perturbations.
2. **Cancellation in the naive formula:** At $x = 1.00 \times 10^4$, $\sqrt{x^2 + 1} \approx 10000.00005$, which shares 8 leading decimal digits with $x$. In 64-bit arithmetic, direct subtraction discards roughly $\log_{10}(2x^2) \approx 8.3$ decimal digits of the available 15.95 digits, leaving only ~7–8 accurate digits. Rationalizing to $f(x) = \frac{1}{\sqrt{x^2 + 1} + x} \approx 4.9999999875 \times 10^{-5}$ sums positive terms and preserves full `binary64` precision.
3. **ULP spacing near $x = 100$:** Since $2^6 = 64 \le 100 < 128 = 2^7$, $E = 6$, so $\operatorname{ulp}(100) = 2^{6 - 52} = 2^{-46} \approx 1.421085 \times 10^{-14}$.
4. **Quadratic root via Vieta's relation:** For $x^2 + 2000\,x + 1 = 0$, $x_1 = -1000 - \sqrt{10^6 - 1} \approx -1999.999500000$, and $x_2 = 1 / x_1 \approx -5.000001250000 \times 10^{-4}$, avoiding cancellation in $-1000 + \sqrt{10^6 - 1}$.

## 5. Model Assumptions and Scope Boundaries

IEEE-754 bounds assume round-to-nearest-even execution without fused multiply-add (FMA) reordering unless FMA contraction is explicitly accounted for, and exclude overflow ($|x| > 1.7977 \times 10^{308}$), subnormal underflow, and division by zero. Conditioning measures sensitivity of exact mathematical functions and does not replace empirical residual checks in multi-step solvers. All examples are synthetic numerical illustrations carrying no software-certification or operational safety warranty.
