# Numerical differentiation: truncation, noise and a defensible step size

**Status:** original instruction and open practice, developed with substantial AI assistance. Work with synthetic functions and tables; the browser does not run learner code. This reading belongs beside the quadrature lesson in week 7. Its goal is to choose and test a derivative approximation, rather than to equate a small step with accuracy.

## Derive the formulas before using them

Let $f$ be a smooth scalar function evaluated near $x$ with step $h > 0$. Expanding $f(x + h)$ in a Taylor series around $x$ gives $f(x + h) = f(x) + h f'(x) + \frac{h^2}{2} f''(x) + O(h^3)$, yielding the **forward difference** quotient:

$$
D_f(h) = \frac{f(x + h) - f(x)}{h} = f'(x) + \frac{h}{2}\,f''(x) + O(h^2).
$$

The leading truncation error is first order, $O(h)$, whenever $f''(x)$ is finite and nonzero. This statement concerns exact evaluations of a smooth mathematical function.

Subtracting the Taylor expansions at $x + h$ and $x - h$ cancels all even-order terms, yielding the second-order **central difference** quotient, while adding them isolates the second derivative:

$$
\begin{aligned}
D_c(h) &= \frac{f(x + h) - f(x - h)}{2h} = f'(x) + \frac{h^2}{6}\,f'''(x) + O(h^4), \\
D_2(h) &= \frac{f(x + h) - 2f(x) + f(x - h)}{h^2} = f''(x) + \frac{h^2}{12}\,f^{(4)}(x) + O(h^4).
\end{aligned}
$$

Central differentiation uses two symmetric evaluations and achieves $O(h^2)$ truncation error under $C^3$ smoothness. This is not permission to sample outside a function's domain. At a boundary, use an appropriate one-sided formula or reformulate the problem. Note that $D_2(h)$ has dimensions of units of $f$ divided by squared units of $x$. Applying a first-derivative formula twice requires specifying the grids and boundary treatment; it is not the same operation as applying this three-point formula once to arbitrary observations.

## A calculation with a known truth

Use $f(x) = x^3$, $x = 2$ and $h = 0.1$. Then $f(2) = 8$, $f(2.1) = 9.261$ and $f(1.9) = 6.859$. The forward estimate is $D_f(0.1) = 12.61$ and the central estimate is $D_c(0.1) = 12.01$. The exact derivative is $f'(2) = 12$, so their signed errors are $+0.61$ and $+0.01$. For this cubic, $D_f(h) - 12 = 6h + h^2$ and $D_c(h) - 12 = h^2$ exactly. Halving $h$ to $0.05$ gives $D_f(0.05) = 12.3025$ and $D_c(0.05) = 12.0025$. The central error decreases by an exact factor of $4$, while the forward error decreases only approximately by $2$ because it contains both first- and second-order terms.

The three-point second derivative is $D_2(0.1) = (9.261 - 16 + 6.859) / 0.01 = 12$. Its exactness for this cubic ($f^{(4)} \equiv 0$) does not imply exactness for a quartic or noisy table. Polynomial test cases are useful because they isolate implementation mistakes, but testing only polynomials that a formula differentiates exactly cannot reveal its general truncation error.

## Roundoff and evaluation error reverse the refinement trend

Suppose each function evaluation carries an absolute error at most $\delta$ (for floating-point evaluation near scale $|f|$, $\delta \sim u\,|f| = \frac{1}{2}\varepsilon_{\text{mach}}|f|$). The forward numerator can carry error up to $2\delta$, contributing at most $2\delta / |h|$ to the derivative error; for the central quotient, dividing by $2h$ gives an evaluation-error bound of $\delta / |h|$. This bound treats errors adversarially; random measurement noise calls for a distributional model instead.

Combining truncation and evaluation error gives the central-difference error envelope $E(h) = A h^2 + B/h$ for $h > 0$, where $A = |f'''(x)|/6$ and $B = \delta$ are expressed in compatible units. Minimizing $E(h)$ via $E'(h) = 2Ah - B/h^2 = 0$ (verified to be a strict minimum by $E''(h^*) = 6A > 0$) yields the **optimal step size** $h^*$ and minimum error envelope:

$$
E(h) = A h^2 + \frac{B}{h} \implies h^* = \left(\frac{B}{2A}\right)^{1/3}, \qquad E(h^*) = 3\left(\frac{A B^2}{4}\right)^{1/3}.
$$

If $A = 0.5$ and $B = 10^{-6}$ in a declared normalized problem, then $h^* = (10^{-6}/1)^{1/3} = 0.01$ and $E(h^*) = 0.5(10^{-4}) + 10^{-4} = 0.00015$. At $h = 0.001$, the bound rises to $E(0.001) = 0.0010005$: tenfold refinement made the bound worse.

When $B \sim \varepsilon_{\text{mach}}$ in nondimensionalized coordinates, the balance gives the canonical scaling $h^* \sim \varepsilon_{\text{mach}}^{1/3} \approx 6 \times 10^{-6}$ for central differences (with best attainable error $\sim \varepsilon_{\text{mach}}^{2/3} \approx 3.7 \times 10^{-11}$), compared with $h^* \sim \varepsilon_{\text{mach}}^{1/2} \approx 1.5 \times 10^{-8}$ for forward differences (whose envelope $A_f h + B_f/h$ achieves best error $\sim \varepsilon_{\text{mach}}^{1/2}$). These are scale estimates after nondimensionalizing the argument and function — not universal literal steps. Units, derivative magnitudes, discontinuities, function-evaluation error and noise all matter. Use a step expressed on a meaningful input scale and inspect a sweep of values.

## Noisy observations are a different input problem

Suppose observations $y(x - h)$ and $y(x + h)$ carry zero-mean random errors with standard deviation $\sigma$. Propagating variance through the linear combination $D_c(h) = [y(x+h) - y(x-h)] / (2h)$ gives

$$
\operatorname{Var}\!\bigl(D_c(h)\bigr) = \frac{\sigma^2 + \sigma^2 - 2\operatorname{Cov}\!\bigl(y(x+h),\, y(x-h)\bigr)}{4h^2} \;\xrightarrow{\text{independent}}\; \mathrm{SD}\!\bigl(D_c(h)\bigr) = \frac{\sigma}{\sqrt{2}\,h}.
$$

For independent errors with $\sigma = 0.02$ and $h = 0.1$ in declared observation/argument units, $\mathrm{SD}(D_c(0.1)) = 0.02 / (0.1\sqrt{2}) \approx 0.141421$ derivative units. Increasing the separation to $h = 0.2$ halves this standard deviation to approximately $0.070711$, while quadrupling smooth-function $O(h^2)$ truncation bias. A claimed derivative needs a bias/noise trade-off, not only a machine-epsilon argument.

If the two errors are correlated, their covariance enters the numerator above directly. Repeated readings at the same $x$ do not create new independent specimens. For irregularly spaced data, fitting a local polynomial and differentiating it may be useful, but the fit order, neighborhood and uncertainty model become part of the method. Blindly applying a symmetric equal-step stencil to unequal spacing changes the quantity being approximated.

## Use Richardson extrapolation conditionally

If $D_c(h) = f'(x) + C h^2 + O(h^4)$, combining $D_c(h)$ and $D_c(h/2)$ cancels the leading $O(h^2)$ truncation error and estimates the fine-grid error magnitude:

$$
D_{\text{Rich}}(h) = \frac{4 D_c(h/2) - D_c(h)}{3} = f'(x) + O(h^4), \qquad |D_c(h/2) - f'(x)| \approx \frac{|D_c(h/2) - D_c(h)|}{3}.
$$

For the cubic example, $D_{\text{Rich}}(0.1) = [4(12.0025) - 12.01]/3 = 12$, and the fine-grid leading error estimate is $|12.0025 - 12.01|/3 = 0.0025$.

This argument fails when refinement changes the problem or when evaluation noise dominates (where extrapolating magnifies roundoff/noise!). An extrapolated answer with more printed digits is not automatically more accurate. Check at least three steps, compare successive differences and explain which error model is plausible. Near a kink, a derivative may not exist; a convergent one-sided quotient can describe only the corresponding one-sided derivative.

## Implement an explicit contract locally

```python
import math


def central_difference(function, x, step):
    if not math.isfinite(x) or not math.isfinite(step) or step <= 0:
        raise ValueError("finite x and a positive finite step are required")
    left, right = x - step, x + step
    if left == x or right == x:
        raise ValueError("the step is not resolved at this input scale")
    low, high = function(left), function(right)
    if not math.isfinite(low) or not math.isfinite(high):
        raise ValueError("function evaluations must be finite")
    return (high - low) / (2 * step)
```

This function deliberately does not infer units, choose a step, smooth observations or catch every possible domain exception. Its caller supplies a function defined at both endpoints and interprets the result. Tests should include constants, linear and cubic functions, a domain boundary, an unresolved step at large $x$, and nonfinite output. A test that only checks whether the function returns a number misses the method's purpose.

## Practice and report

For a separate rehearsal, use $f(x) = x^3$ at $x = 1$ with $h = 0.2$ and $h = 0.1$. Work the forward and central formulas, compute signed errors against $f'(1) = 3$, and then extrapolate the two central estimates. In a second task, use $E(h) = 2h^2 + 0.000032/h$ to choose the positive minimum $h^*$; calculate both error contributions at the chosen step. Keep these synthetic error constants distinct from an empirically established uncertainty model.

Report the definition of the derivative, input/output units, stencil, domain, step sweep and known-answer tests. Show an error-versus-step table before drawing a conclusion from one estimate. Separate numerical error for the declared function from uncertainty in whether the function describes observations. Common failures are dropping the denominator's factor of two, losing units, treating exact-polynomial agreement as universal validation and continuing to shrink $h$ after noise dominates.

## Scope and attribution

This lesson covers scalar finite differences and their assumptions. Higher-dimensional gradients, automatic differentiation, complex-step methods and rigorous statistical smoothing remain further topics. The scope comparator is [MIT OCW 2.086, Fall 2014 calendar](https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/pages/calendar/), whose opening unit includes numerical differentiation. The [syllabus](https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/pages/syllabus/) supplies the broader computational-methods boundary. No source exercise, code, text or dataset is reproduced. Original material is CC BY 4.0; qualified review and measured workload remain outstanding.
