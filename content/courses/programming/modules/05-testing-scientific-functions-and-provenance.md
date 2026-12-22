# Testing a scientific function: known answers, tolerances, seeds and provenance

A script that produces a number is not a result until you can say why the number is right and how someone else could get it again. Speed in research comes largely from trusting small pieces of code so that you can build on them without rechecking them every time. This lesson shows how to test a scientific function against answers you can work out by hand, how to compare floating-point numbers sensibly, how to make a random analysis repeatable, and what to record so that a figure can be traced back to its inputs.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write known-answer tests for a small scientific function, computing the expected values independently.
2. Choose a tolerance and explain why floating-point numbers are compared with a tolerance.
3. Make a stochastic analysis repeatable and record the provenance needed to reproduce a figure.

## A function worth testing

Under constant-rate exponential growth $N(t) = N_{\text{start}}\,2^{t/T_d}$, advancing by duration $\Delta t$ from $N_{\text{start}} > 0$ to $N_{\text{end}} > N_{\text{start}}$ satisfies $N_{\text{end}}/N_{\text{start}} = 2^{\Delta t / T_d}$. Taking natural logarithms yields the closed-form doubling time:

$$
T_d(N_{\text{start}}, N_{\text{end}}, \Delta t) = \Delta t\,\frac{\ln 2}{\ln(N_{\text{end}} / N_{\text{start}})} = \frac{\Delta t}{\log_2(N_{\text{end}} / N_{\text{start}})}.
$$

```python
import math

def doubling_time_hours(n_start, n_end, hours):
    """Exponential growth: time for the population to double."""
    if n_start <= 0 or n_end <= n_start or hours <= 0:
        raise ValueError("need 0 < n_start < n_end and hours > 0")
    return hours * math.log(2) / math.log(n_end / n_start)
```

The function does one thing, takes explicit inputs, returns a value and raises an error on inputs that violate $0 < N_{\text{start}} < N_{\text{end}}$ or $\Delta t > 0$. That makes it testable: nothing depends on hidden state, and each behavior can be checked on its own.

## Known-answer tests

Pick inputs whose answers you can derive without running the code.

- Growth from $1$ to $2$ over $10\;\text{h}$ is one doubling ($\log_2 2 = 1$), so $T_d = 10\;\text{h}$.
- Growth from $1$ to $4$ over $10\;\text{h}$ is two doublings ($\log_2 4 = 2$), so $T_d = 5\;\text{h}$ (the function returns `5.0`).
- Inputs that break the rules, such as a population that shrinks ($N_{\text{end}} \le N_{\text{start}}$) or zero hours ($\Delta t = 0$), must raise `ValueError`, not return a number.

Add **invariants**, mathematical properties that must hold for any valid input:

$$
\begin{aligned}
T_d(\alpha N_{\text{start}},\, \alpha N_{\text{end}},\, \Delta t) &= T_d(N_{\text{start}},\, N_{\text{end}},\, \Delta t) \qquad (\forall\,\alpha > 0), \\
N_2 > N_1 > N_{\text{start}} &\implies T_d(N_{\text{start}},\, N_2,\, \Delta t) < T_d(N_{\text{start}},\, N_1,\, \Delta t).
\end{aligned}
$$

A larger final count over the same time must give a shorter doubling time; multiplying both counts by a positive constant $\alpha$ must not change the answer because only the dimensionless ratio $N_{\text{end}}/N_{\text{start}}$ enters the logarithm; and the output carries the units of $\Delta t$. Invariants catch mistakes that a handful of fixed examples miss.

Compute expected values by a method that is independent of the code: by hand, with a different formula, or with a published value. A test whose expected value is produced by running the same function proves only that the code is deterministic.

## Floating-point numbers and tolerances

Computers store most real numbers approximately in IEEE 754 binary64 precision. In Python, `0.1 + 0.2` evaluates to `0.30000000000000004`, which differs from `0.3` by $2^{-54} \approx 5.55 \times 10^{-17}$. Comparing computed floats with `==` fails for reasons that have nothing to do with correctness. Compare with a combined relative-and-absolute tolerance — as implemented by `math.isclose(a, b, rel_tol=1e-9, abs_tol=0.0)`:

$$
|a - b| \le \max\!\Bigl(\mathrm{rtol}\cdot\max(|a|, |b|),\;\mathrm{atol}\Bigr),
$$

or `assertAlmostEqual`. Choose the tolerance from the problem: a relative tolerance of $\mathrm{rtol} = 10^{-9}$ is appropriate for a well-conditioned closed-form formula, while a numerical integrator has a method error that you must estimate and allow for. Tolerances that are too tight make tests fail on a different machine; tolerances that are too loose let real bugs through. A test should also use **relative** tolerance for numbers that span orders of magnitude.

## Randomness and reproducibility

Many analyses use random numbers: bootstrap intervals, simulations, train-test splits. Make them repeatable by creating a generator with an explicit seed (for example `numpy.random.default_rng(12345)`), passing it into the functions that need randomness and recording the seed with the result. A test with a fixed seed can check an exact output. A separate test can check a statistical property over $M$ independent seeds — for example, checking that the empirical coverage $\hat{p} = \frac{1}{M}\sum_{m=1}^M \mathbf{1}\{\theta \in I_m\}$ of a nominal $95\%$ bootstrap interval lies within a few binomial standard errors $\sqrt{p(1-p)/M}$ of $p = 0.95$:

$$
\hat{p} = \frac{1}{M}\sum_{m=1}^{M} \mathbf{1}\{\theta \in I_m\}, \qquad \mathrm{SE}(\hat{p}) = \sqrt{\frac{p(1 - p)}{M}},
$$

which also guards against a single lucky seed that happens to pass.

## Provenance: tracing a figure to its inputs

A figure that cannot be traced is hard to trust, including by its author a year later. Record with each result: a **hash** (for example SHA-256) of every input file, so a changed file is detected; the parameters and the random seed; the versions of the language and key libraries; and the code revision. Store these in a small text file next to the output. A useful final check is a clean rerun: delete the outputs, run the pipeline from the raw inputs on another machine or in a fresh environment, and confirm that the numbers match within the stated tolerance.

## Common mistakes

- Computing a test's expected value by running the function being tested.
- Comparing floating-point results with `==`.
- Choosing a tolerance by trial and error, so that it is either too tight to survive another machine or too loose to catch bugs.
- Using unseeded random numbers, or never recording the seed with the result.
- Checking a statistical property with one fixed seed that happens to work.
- Saving an output without hashes of the inputs, the parameters, the library versions and the code revision.

## Worked example

The populations and times are synthetic teaching values. `doubling_time_hours(1e5, 8e5, 30)` has fold change $8 \times 10^5 / 10^5 = 8 = 2^3$ (three doublings in $30\;\text{h}$), so $T_d = 30 / 3 = 10\;\text{h}$; the code returns `10.0`. For the culture that grew from $2.0 \times 10^5$ to $1.28 \times 10^6$ cells in $24\;\text{h}$, the fold change is $6.4$, and deriving the answer via base-2 logarithms gives

$$
\log_2(6.4) \approx 2.678072, \qquad T_d = \frac{24\;\text{h}}{\log_2(6.4)} \approx 8.9617\;\text{h} \approx 8.96\;\text{h}.
$$

A test for the second case would use `math.isclose(result, 8.9617, rel_tol=1e-4)`, with the expected value derived separately from the $\log_2$ form rather than from the natural-logarithm implementation under test.

## Limits of this lesson

The code is a short illustration, not a complete test suite, and the example growth model assumes exponential growth throughout. The lesson does not cover continuous integration, packaging or testing of code that reads files or the network.
