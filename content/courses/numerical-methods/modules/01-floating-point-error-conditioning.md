# IEEE-754 Floating-Point Arithmetic, Rounding Error, Conditioning, and Stability

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Binary64 Representation and Unit Roundoff

Digital scientific computation represents real numbers on a finite discrete grid. Under the IEEE-754 double-precision (`binary64`) standard, a normalized nonzero floating-point number takes the form:

$$x = (-1)^s \left(1 + \sum_{k=1}^{52} b_k 2^{-k}\right) 2^E, \qquad -1022 \le E \le 1023,$$

where $s \in \{0, 1\}$ is the sign bit, $E$ is the unbiased exponent stored with bias $1023$ in $11$ bits, and the $52$ explicitly stored fraction bits yield $p = 53$ bits of binary significand precision (an implicit leading $1$ bit precedes the binary point). The spacing between $1.0$ and the next larger representable `binary64` value is machine epsilon:

$$\varepsilon_{\mathrm{mach}} = 2^{-52} \approx 2.220446 \times 10^{-16}.$$

Near any normalized value $x$ satisfying $2^E \le |x| < 2^{E+1}$, the gap between adjacent representable numbers is one unit in the last place, $\operatorname{ulp}(x) = 2^{E - 52} = 2^E \varepsilon_{\mathrm{mach}}$. When an exact real quantity $z$ inside the normalized range is rounded to nearest-even $\operatorname{fl}(z)$, the relative rounding error is bounded by unit roundoff $u = \frac{1}{2}\varepsilon_{\mathrm{mach}} = 2^{-53} \approx 1.110223 \times 10^{-16}$:

$$\operatorname{fl}(z) = z(1 + \delta), \qquad |\delta| \le u.$$

Subnormal numbers fill the gap between $0$ and the smallest normalized magnitude $2^{-1022} \approx 2.225 \times 10^{-308}$ with fixed absolute spacing $2^{-1074}$ and gradually degrading relative precision, preventing abrupt underflow jumps when subtracting nearly equal tiny quantities.

## 2. Forward Error, Backward Error, and Problem Conditioning

Evaluating a mathematical function $f(x)$ via a finite-precision algorithm $\tilde{f}(x)$ introduces rounding perturbations. Two distinct diagnostics separate the intrinsic sensitivity of the mathematical problem from the numerical quality of the algorithm:

- **Forward error:** $\Delta y = \tilde{f}(x) - f(x)$, measuring discrepancy in output space (relative forward error $|\tilde{f}(x) - f(x)| / |f(x)|$).
- **Backward error:** The smallest input perturbation $\Delta x$ such that $\tilde{f}(x) = f(x + \Delta x)$. An algorithm is *backward stable* if $|\Delta x| / |x| = O(u)$ for every admissible input.

The sensitivity of the underlying mathematical map $f$ is measured by its relative condition number:

$$\kappa(f, x) = \lim_{\varepsilon \to 0} \sup_{|\Delta x| \le \varepsilon |x|} \frac{|f(x + \Delta x) - f(x)| / |f(x)|}{|\Delta x| / |x|} = \left|\frac{x\,f'(x)}{f(x)}\right|$$

for differentiable scalar maps with $f(x) \neq 0$. The fundamental error relation connects all three concepts:

$$\left|\frac{\Delta y}{y}\right| \lesssim \kappa(f, x)\,\varepsilon_{\mathrm{back}}.$$

Even an ideally backward-stable algorithm loses roughly $\log_{10}\kappa$ decimal digits of accuracy when $\kappa(f, x) \gg 1$. Conversely, an unstable algorithm generates large backward error even on well-conditioned problems ($\kappa \approx 1$).

## 3. Subtractive Cancellation and Stable Reformulation

Subtracting two nearly equal floating-point numbers $a \approx b$ that already carry relative errors $\delta_a, \delta_b$ of size $u$ leaves an absolute error of size $(|a| + |b|) u$ divided by the tiny difference $|a - b|$:

$$\frac{|(a - b) - (\hat{a} - \hat{b})|}{|a - b|} \le \frac{|a| + |b|}{|a - b|}\,u.$$

If $a$ and $b$ agree in their leading $m$ binary bits (or $d$ decimal digits), subtraction cancels those leading bits and amplifies prior rounding errors by roughly $2^m$ (or $10^d$). Common algebraic remedies eliminate cancellation without altering the exact mathematical map:
1. **Rationalization:** Replace $\sqrt{x + \delta} - \sqrt{x}$ with $\frac{\delta}{\sqrt{x + \delta} + \sqrt{x}}$ when $|\delta| \ll x$.
2. **Quadratic root reformulation:** For $ax^2 + bx + c = 0$ with $b > 0$ and $b^2 \gg 4ac$, compute the larger-magnitude root $x_1 = \frac{-b - \sqrt{b^2 - 4ac}}{2a}$ and obtain the smaller root via Vieta's product $x_2 = \frac{c}{a x_1}$.
3. **Specialized primitives and compensated summation:** Use $\operatorname{expm1}(x) = e^x - 1$ and $\operatorname{log1p}(x) = \ln(1 + x)$ for $|x| \ll 1$, or Kahan compensated summation when accumulating many terms of disparate magnitudes.

## 4. First-Principles Derivation

### A. IEEE-754 Binary64 Machine Epsilon and Unit Roundoff Proof

Consider any positive real number $z$ inside the normalized binade $2^E \le z < 2^{E+1}$. Writing $z = m \cdot 2^E$ with real significand $m \in [1, 2)$, the representable `binary64` significands partition $[1, 2)$ uniformly into $2^{52}$ subintervals of width $2^{-52}$. The distance between adjacent representable numbers in this binade is therefore

$$\operatorname{ulp}(z) = 2^{-52} \cdot 2^E = 2^{E - 52}.$$

In particular, on the unit binade $E = 0$ ($1 \le z < 2$), the spacing immediately above $1$ is $\varepsilon_{\mathrm{mach}} = \operatorname{ulp}(1) = 2^{-52}$, so $1 + 2^{-52}$ is the smallest floating-point number strictly greater than $1$. Under round-to-nearest-even, $\operatorname{fl}(z)$ selects the nearest grid point on the lattice spaced by $\operatorname{ulp}(z)$, guaranteeing an absolute rounding error bounded by half the spacing:

$$|\operatorname{fl}(z) - z| \le \frac{1}{2}\operatorname{ulp}(z) = \frac{1}{2} \cdot 2^{E - 52} = 2^{E - 53}.$$

Dividing by the minimum magnitude $|z| \ge 2^E$ in the binade yields the uniform relative error bound:

$$\left|\frac{\operatorname{fl}(z) - z}{z}\right| \le \frac{2^{E - 53}}{2^E} = 2^{-53} = \frac{1}{2}\varepsilon_{\mathrm{mach}} \equiv u.$$

Setting $\delta = (\operatorname{fl}(z) - z)/z$ establishes the fundamental IEEE-754 rounding axiom $\operatorname{fl}(z) = z(1 + \delta)$ with $|\delta| \le u = 2^{-53}$ (and identically $\operatorname{fl}(x \circ y) = (x \circ y)(1 + \delta)$ for each elementary arithmetic operation $\circ \in \{+, -, \times, /\}$). When $z$ sits near the top of the binade ($m \to 2$), the worst-case relative error tightens to $u / 2 = 2^{-54}$, which produces the familiar factor-of-two "wobble" in relative rounding precision across each power-of-two boundary.

### B. Backward-to-Forward Error Relation via First-Order Perturbation

Let $f: D \subseteq \mathbb{R} \to \mathbb{R}$ be twice continuously differentiable near $x \neq 0$ with $f(x) \neq 0$, and suppose an algorithm outputs $\tilde{y} = \tilde{f}(x) = f(x + \Delta x)$ with relative backward error $\varepsilon_{\mathrm{back}} = |\Delta x| / |x|$. Expanding $f(x + \Delta x)$ by Taylor's theorem gives

$$\Delta y = \tilde{y} - y = f(x + \Delta x) - f(x) = f'(x)\,\Delta x + \frac{1}{2} f''(\xi)\,(\Delta x)^2,$$

for some $\xi$ between $x$ and $x + \Delta x$. Dividing both sides by $y = f(x)$ and factoring out $\Delta x / x$ produces

$$\frac{\Delta y}{y} = \left(\frac{x\,f'(x)}{f(x)}\right)\frac{\Delta x}{x} + \frac{x^2 f''(\xi)}{2 f(x)}\left(\frac{\Delta x}{x}\right)^2.$$

Taking absolute values and retaining the dominant first-order term as $\varepsilon_{\mathrm{back}} \to 0$ yields the sharp asymptotic bound

$$\left|\frac{\Delta y}{y}\right| \le \left|\frac{x\,f'(x)}{f(x)}\right| \left|\frac{\Delta x}{x}\right| + O(\varepsilon_{\mathrm{back}}^2) = \kappa(f, x)\,\varepsilon_{\mathrm{back}} + O(\varepsilon_{\mathrm{back}}^2).$$

For vector maps $f: \mathbb{R}^n \to \mathbb{R}^m$ with Jacobian $J(x)$, the identical Taylor expansion $\Delta y = J(x)\,\Delta x + O(\|\Delta x\|^2)$ yields $\kappa(f, x) = \|J(x)\| \|x\| / \|f(x)\|$ in any consistent operator norm. This derivation proves why algorithmic stability and problem conditioning decouple cleanly: backward stability guarantees $\varepsilon_{\mathrm{back}} = O(u)$, while $\kappa(f, x)$ is an intrinsic property of $f$ at $x$ that no stable re-coding can lower below its mathematical value.

### C. Catastrophic Cancellation Amplification Bound and Sterbenz Lemma

Suppose exact inputs $a, b \in \mathbb{R}$ with $a \neq b$ are approximated by floating-point representations $\hat{a} = a(1 + \delta_a)$ and $\hat{b} = b(1 + \delta_b)$ where $|\delta_a|, |\delta_b| \le u$. Subtracting $\hat{a}$ and $\hat{b}$ in floating-point arithmetic introduces one additional rounding $\delta_-$ with $|\delta_-| \le u$:

$$\operatorname{fl}(\hat{a} - \hat{b}) = (\hat{a} - \hat{b})(1 + \delta_-) = \big((a - b) + a\delta_a - b\delta_b\big)(1 + \delta_-).$$

Subtracting the exact difference $y = a - b$ and dropping second-order $O(u^2)$ cross terms gives the forward error

$$\Delta y = \operatorname{fl}(\hat{a} - \hat{b}) - (a - b) = a\delta_a - b\delta_b + (a - b)\delta_- + O(u^2).$$

Dividing by $|a - b|$ and applying the triangle inequality yields the exact first-order relative error bound:

$$\left|\frac{\Delta y}{a - b}\right| \le \frac{|a|\,|\delta_a| + |b|\,|\delta_b|}{|a - b|} + |\delta_-| + O(u^2) \le \left(\frac{|a| + |b|}{|a - b|} + 1\right) u + O(u^2).$$

Remarkably, by **Sterbenz's Lemma**, if $a$ and $b$ are already exact floating-point numbers satisfying $\frac{1}{2} b \le a \le 2b$, then the subtraction $a - b$ itself is *exact* ($\delta_- = 0$)! The catastrophe therefore stems not from the subtraction rounding step $\delta_-$, which vanishes under Sterbenz's Lemma, but from the amplification factor $\kappa_{\mathrm{sub}}(a, b) = \frac{|a| + |b|}{|a - b|}$ magnifying *pre-existing* upstream rounding errors $\delta_a, \delta_b$ into the leading bits of the result. When $|a - b| / (|a| + |b|) = 10^{-d}$, approximately $d = \log_{10}\!\left(\frac{|a| + |b|}{|a - b|}\right)$ decimal digits are irrevocably destroyed.

## 5. Quantitative Scaling & Regime Comparison

| Precision / Operation Regime | Characteristic Parameter | Exact Error / Amplification Law | Decimal Precision Impact (`binary64`) |
| --- | --- | --- | --- |
| IEEE-754 `binary32` (single) | $p = 24$, $u = 2^{-24} \approx 5.96 \times 10^{-8}$ | $|\operatorname{fl}(z) - z| / |z| \le 2^{-24}$ | $\approx 7.22$ significant decimal digits |
| IEEE-754 `binary64` (double) | $p = 53$, $u = 2^{-53} \approx 1.11 \times 10^{-16}$ | $|\operatorname{fl}(z) - z| / |z| \le 2^{-53}$ | $\approx 15.95$ significant decimal digits |
| Well-conditioned backward-stable map | $\kappa(f, x) = O(1)$, $\varepsilon_{\mathrm{back}} = O(u)$ | $|\Delta y / y| \lesssim \kappa u \sim 10^{-16}$ | Retains $15\text{–}16$ digits |
| Ill-conditioned backward-stable map | $\kappa(f, x) \gg 1$, $\varepsilon_{\mathrm{back}} = O(u)$ | $|\Delta y / y| \lesssim \kappa u$ | Loses $\approx \log_{10}\kappa$ digits; total loss at $\kappa \gtrsim u^{-1}$ |
| Subtractive cancellation ($a \approx b$) | Relative gap $\eta = |a - b| / (|a| + |b|) \ll 1$ | $|\Delta y / y| \le \eta^{-1} u$ | Loses $\approx \log_{10}(1/\eta)$ digits even when overall $\kappa(f, x) \approx 1$ |
| Naive vs. Kahan sum ($N$ terms) | Summation length $N$ | Naive: $O(N u)$; Kahan: $(2u + O(N u^2))$ | Kahan removes $O(N u)$ drift until $N u \gtrsim 1$ |

## 6. Worked Example: Conditioning, Cancellation, and Vieta Reformulation

Consider evaluating $f(x) = \sqrt{x^2 + 1} - x$ at $x = 1.00 \times 10^4$, and separately solving $x^2 + 2000\,x + 1 = 0$:

1. **Relative condition number of $f(x) = \sqrt{x^2 + 1} - x$:** Since $f'(x) = \frac{x}{\sqrt{x^2+1}} - 1 = -\frac{f(x)}{\sqrt{x^2+1}}$,
   $$\kappa(f, x) = \left|\frac{x\,f'(x)}{f(x)}\right| = \frac{x}{\sqrt{x^2 + 1}} \approx 1.000.$$
   The problem itself is well-conditioned ($\kappa \approx 1$): small relative input perturbations produce small relative output perturbations.
2. **Cancellation in the naive formula:** At $x = 1.00 \times 10^4$, $\sqrt{x^2 + 1} \approx 10000.00005$, sharing $8$ leading decimal digits with $x$. In `binary64` arithmetic, direct subtraction discards roughly $\log_{10}(2x^2) \approx 8.30$ decimal digits of the available $15.95$ digits, leaving only $\sim 7\text{–}8$ accurate digits. Rationalizing to $f(x) = \frac{1}{\sqrt{x^2 + 1} + x} \approx 5.000000 \times 10^{-5}$ sums positive terms and preserves full `binary64` precision.
3. **ULP spacing near $x = 100$:** Since $2^6 = 64 \le 100 < 128 = 2^7$, $E = 6$, so $\operatorname{ulp}(100) = 2^{6 - 52} = 2^{-46} \approx 1.421085 \times 10^{-14}$.
4. **Quadratic root via Vieta's relation:** For $x^2 + 2000\,x + 1 = 0$, $x_1 = -1000 - \sqrt{10^6 - 1} \approx -1999.999500$, and $x_2 = 1 / x_1 \approx -5.000001 \times 10^{-4}$, avoiding cancellation in $-1000 + \sqrt{10^6 - 1}$.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Subnormal underflow and overflow cliffs:** Once $|z| < 2^{-1022}$, relative rounding error grows from $u = 2^{-53}$ up to $O(1)$ near $2^{-1074}$, invalidating the uniform $\operatorname{fl}(z) = z(1 + \delta)$ bound; conversely, intermediate squaring (as in $\sqrt{a^2 + b^2}$ for $a \sim 10^{200}$) overflows past $1.7977 \times 10^{308}$ unless rescaled via $\operatorname{hypot}(a, b)$.
2. **Compiler FMA contraction and non-associativity:** Hardware fused multiply-add ($\operatorname{fma}(a, b, c) = \operatorname{fl}(ab + c)$ with one rounding instead of two) and parallel reduction reordering break strict bitwise reproducibility and can alter cancellation sign tests (such as $a^2 - b^2$ near $a = b$).
3. **Hidden cancellation inside naive algebraic equivalents:** Evaluating a one-pass sample variance $\frac{1}{N}\sum x_i^2 - \bar{x}^2$ when $\sigma \ll |\bar{x}|$ can yield catastrophic digit loss or even negative floating-point variance, requiring Welford's shifted recurrence instead.
4. **Conflating small residual with small forward error:** Checking $|f(\tilde{x})| \le 10^{-12}$ certifies only small *residual* (closely tied to backward error), not small forward error $|\tilde{x} - x^*|$ whenever $\kappa(f, x) \gg 1$.

All floating-point examples and bounds here are synthetic numerical illustrations carrying no DO-178C flight-software qualification, FDA medical-algorithm clearance, or operational safety warranty.
