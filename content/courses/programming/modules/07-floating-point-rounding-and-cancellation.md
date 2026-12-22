# Floating-point arithmetic in scientific code: rounding, cancellation and comparing numbers safely

Computers store most numbers in binary floating point with about $16$ significant decimal digits. That is plenty for almost any measurement, yet scientific code still produces wrong answers from rounding: a variance computed as zero, a test that fails because `0.1 + 0.2` is not `0.3`, a difference of two large numbers with no correct digits. These failures are predictable. This lesson explains machine precision, shows how subtracting nearly equal numbers destroys accuracy, and gives safe ways to compute and compare.

## Learning objectives

By the end of this lesson, you should be able to:

1. Explain machine epsilon and compute the spacing between representable floating-point numbers near a given value.
2. Diagnose catastrophic cancellation, estimate the digits lost, and choose a numerically stable formula.
3. Write comparisons and tests with appropriate absolute and relative tolerances.

## Machine precision

Double-precision (IEEE 754 binary64) floating point stores a normalized real number as a sign bit $s \in \{0,1\}$, a $53$-bit binary significand ($1$ implicit leading bit plus $52$ stored fraction bits $b_1,\dots,b_{52}$), and an exponent $e \in [-1022, 1023]$:

$$
x = (-1)^s \left(1 + \sum_{k=1}^{52} b_k\,2^{-k}\right) 2^e, \qquad \varepsilon_{\text{mach}} = 2^{-52} \approx 2.220 \times 10^{-16}, \qquad u = \frac{\varepsilon_{\text{mach}}}{2} = 2^{-53}.
$$

**Machine epsilon**, $\varepsilon_{\text{mach}} \approx 2.220 \times 10^{-16}$, is the gap between $1$ and the next larger representable number. Near any nonzero value $x$, representable numbers are spaced at the approximate scale $|x|\,\varepsilon_{\text{mach}}$ (and exact binade spacing $\operatorname{ulp}(x) = 2^{\lfloor\log_2|x|\rfloor - 52}$), so every rounded value satisfies the fundamental floating-point model $\operatorname{fl}(x) = x(1 + \delta)$ with $|\delta| \le u = \varepsilon_{\text{mach}}/2$. Near $10^8$, the scale estimate $|x|\,\varepsilon_{\text{mach}}$ is about $2.2 \times 10^{-8}$.

Many decimal fractions have no exact binary representation, just as $1/3$ has none in decimal. In Python, `0.1 + 0.2 == 0.3` is `False`, because the sum is stored as `0.30000000000000004`. The error is tiny in relative terms ($\approx 1.85 \times 10^{-16}$), but an exact equality test notices it.

## Catastrophic cancellation

Subtracting two nearly equal numbers keeps their absolute error while shrinking the result, so the relative error explodes. If perturbed inputs $\tilde{a} = a(1+\delta_a)$ and $\tilde{b} = b(1+\delta_b)$ satisfy $|\delta_a|, |\delta_b| \le \delta$, then the relative error in the computed difference $\tilde{d} = \tilde{a} - \tilde{b}$ obeys

$$
\frac{|\tilde{d} - (a - b)|}{|a - b|} = \frac{|a\,\delta_a - b\,\delta_b|}{|a - b|} \le \frac{|a| + |b|}{|a - b|}\,\delta,
$$

giving an amplification factor of order $|a|/|a - b|$ (and up to $2|a|/|a-b|$ in the worst-case opposite-sign perturbation). With $a = 1.0000001$, $b = 1.0$ and $\delta = 10^{-12}$, the single-input scale $\delta\,|a|/|a - b| = 10^{-12} \times 1.0000001 / 10^{-7} \approx 10^{-5}$ shows roughly five decimal digits lost in the difference $a - b = 10^{-7}$.

**A real example: variance.** The textbook one-pass shortcut $\operatorname{Var}(x) = \overline{x^2} - \bar{x}^2$ subtracts two large, nearly equal numbers whenever the mean $\bar{x}$ is large compared with the spread $s$. For the synthetic values $100{,}000{,}001$, $100{,}000{,}002$, $100{,}000{,}003$ (say, a timestamp in microseconds), the true population variance is $\sigma^2 = 2/3 \approx 0.6667$. In double precision the shortcut returns **0.0**: $\overline{x^2} \approx 10^{16}$, while the variance is about $1.5 \times 10^{16}$ times smaller — exceeding the $16$ decimal digits available. The approximate number of decimal digits lost is

$$
\Delta D \approx \log_{10}\!\left(\frac{\bar{x}^2}{\sigma^2}\right) = \log_{10}\!\left(\frac{(100{,}000{,}002)^2}{2/3}\right) \approx 16.2.
$$

```python
xs = [1e8 + 1, 1e8 + 2, 1e8 + 3]
m = sum(xs) / len(xs)
naive = sum(x * x for x in xs) / len(xs) - m * m        # 0.0
two_pass = sum((x - m) ** 2 for x in xs) / len(xs)      # 0.6666666666666666
```

The **two-pass** formula centers each observation before squaring, while **Welford's one-pass algorithm** updates the mean $\bar{x}_k$ and centered sum of squares $M_{2,k}$ incrementally without ever forming $\overline{x^2}$:

$$
\sigma^2_{\text{two-pass}} = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar{x})^2, \qquad
\begin{cases}
\bar{x}_k = \bar{x}_{k-1} + \dfrac{x_k - \bar{x}_{k-1}}{k}, \\[6pt]
M_{2,k} = M_{2,k-1} + (x_k - \bar{x}_{k-1})(x_k - \bar{x}_k).
\end{cases}
$$

Because the centered deviations $x_i - \bar{x} \in \{-1, 0, +1\}$ are small and exact, both methods avoid cancellation. Library functions (`statistics.pvariance`, `numpy.var`) use stable methods; writing the shortcut by hand is where the bug enters. Centering data before fitting (subtracting $\bar{x}$) helps regression for the same reason.

## Comparing floating-point numbers

Replace exact equality with a tolerance:

- **Relative tolerance** scales with magnitude: $|a - b| \le \mathrm{rtol} \cdot \max(|a|, |b|)$. Good for most quantities.
- **Absolute tolerance** handles values near zero, where a relative test would demand impossible precision: $|a - b| \le \mathrm{atol}$.
- Python's `math.isclose(a, b, rel_tol=1e-9, abs_tol=0.0)` tests the symmetric envelope

$$
|a - b| \le \max\!\Bigl(\mathrm{rtol}\cdot\max(|a|, |b|),\;\mathrm{atol}\Bigr),
$$

while NumPy's `np.isclose(a, b, rtol=..., atol=...)` uses the additive bound $|a - b| \le \mathrm{atol} + \mathrm{rtol}\,|b|$. Choose tolerances from the problem: a quantity computed by a method with error $10^{-6}$ cannot be tested at $10^{-12}$.

Tolerances belong in tests (see the testing lesson), in convergence checks for iterative solvers, and anywhere code branches on a computed number.

## Other traps

- **Summation order:** adding many small numbers to one large one can lose them all (absorption when $|x_{\text{small}}| < u\,|x_{\text{large}}|$); summing small values first, or using compensated summation (`math.fsum`, Kahan summation), keeps them.
- **Integer conversions:** integers above $2^{53} \approx 9.007 \times 10^{15}$ cannot all be represented exactly as doubles, which matters for large identifiers read as floats from spreadsheets.
- **Overflow and underflow:** products of many probabilities underflow below the smallest positive normalized binary64 float ($2^{-1022} \approx 2.225 \times 10^{-308}$) to zero; work with sums of logarithms instead.

## Common mistakes

- Testing floats with `==`.
- Computing variance with $\overline{x^2} - \bar{x}^2$.
- Using a fixed absolute tolerance for quantities that span many orders of magnitude.
- Multiplying many small probabilities directly.

## Worked example

**Problem.** A likelihood is the product of $N = 500$ probabilities, each $p_i \approx 0.01$. What happens, and what is the fix?

**Step 1.** The direct product is $L = \prod_{i=1}^{500} 0.01 = 10^{-1000}$, far below the smallest positive normal double ($2.225 \times 10^{-308}$) and subnormal double ($4.94 \times 10^{-324}$): it underflows to `0.0`.

**Step 2.** Convert products to sums in log-space:

$$
\ell = \ln L = \sum_{i=1}^{500} \ln p_i = 500 \ln(0.01) \approx -2302.585,
$$

which is about $-2302.6$, a perfectly ordinary representable double.

**Step 3.** Compare models by differences of log-likelihoods $\ell_2 - \ell_1 = \ln(L_2/L_1)$, which are what statistical tests use anyway.

## Limits of this lesson

Examples use IEEE 754 double precision as in standard Python. Other types ($32$-bit floats on GPUs with $\varepsilon_{\text{mach}} = 2^{-23} \approx 1.192 \times 10^{-7}$, decimal or arbitrary-precision arithmetic) have different limits.
