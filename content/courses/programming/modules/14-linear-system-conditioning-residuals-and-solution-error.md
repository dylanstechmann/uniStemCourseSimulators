# Linear-system conditioning, residuals and solution error

Numerical software can return a vector that nearly satisfies a linear system while the underlying solution remains highly sensitive to small input changes. This lesson separates three ideas: the conditioning of the mathematical problem, the residual or backward error of a computed vector, and the stability of the algorithm that produced it. The worked system is deliberately small so every quantity can be checked by hand.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute a linear-system residual and compare a computed vector with a known reference solution.
2. Calculate an infinity-norm condition number for a small matrix and interpret its sensitivity implication.
3. Distinguish problem conditioning, backward error, and algorithm stability when assessing a numerical result.

## A nearly dependent two-equation system

Treat the displayed decimal coefficients as exact synthetic values for $\mathbf{A}\mathbf{x} = \mathbf{b}$:

$$
\mathbf{A} = \begin{bmatrix} 1 & 1 \\ 1 & 1.0001 \end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix} 2 \\ 2.0001 \end{bmatrix}, \qquad \mathbf{x} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}.
$$

The determinant is $\det(\mathbf{A}) = 1(1.0001) - 1(1) = 0.0001 = 10^{-4}$, so the rows are nearly linearly dependent. A small difference between the rows has to distinguish the two unknowns.

For the induced matrix infinity norm $\|\mathbf{A}\|_\infty = \max_i \sum_j |a_{ij}|$ (largest absolute row sum), we have $\|\mathbf{A}\|_\infty = \max(2,\; 2.0001) = 2.0001$. Inverting the $2 \times 2$ matrix directly gives

$$
\mathbf{A}^{-1} = \frac{1}{\det(\mathbf{A})}\begin{bmatrix} 1.0001 & -1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 10001 & -10000 \\ -10000 & 10000 \end{bmatrix},
$$

so $\|\mathbf{A}^{-1}\|_\infty = \max(10001 + 10000,\; 10000 + 10000) = 20001$, and the infinity-norm condition number is

$$
\kappa_\infty(\mathbf{A}) = \|\mathbf{A}\|_\infty\,\|\mathbf{A}^{-1}\|_\infty = 2.0001 \times 20001 = 40004.0001.
$$

This large value signals that small relative perturbations to the input can produce much larger relative changes in the solution. Specifically, if $\mathbf{A}\hat{\mathbf{x}} = \mathbf{b} - \mathbf{r}$ (equivalently $\mathbf{A}(\hat{\mathbf{x}} - \mathbf{x}) = -\mathbf{r}$), submultiplicativity $\|\hat{\mathbf{x}} - \mathbf{x}\| \le \|\mathbf{A}^{-1}\|\,\|\mathbf{r}\|$ combined with $\|\mathbf{b}\| \le \|\mathbf{A}\|\,\|\mathbf{x}\|$ yields the fundamental forward-error bound:

$$
\frac{\|\hat{\mathbf{x}} - \mathbf{x}\|}{\|\mathbf{x}\|} \le \kappa(\mathbf{A})\,\frac{\|\mathbf{r}\|}{\|\mathbf{b}\|}.
$$

A condition number is a sensitivity measure for the problem and the stated norm; it does not diagnose a particular solver implementation by itself.

## Residual versus forward error

Suppose a numerical routine returns $\hat{\mathbf{x}} = [0.5,\; 1.5]^\top$. Its residual is

$$
\mathbf{r} = \mathbf{b} - \mathbf{A}\hat{\mathbf{x}} = \begin{bmatrix} 2 \\ 2.0001 \end{bmatrix} - \begin{bmatrix} 2 \\ 2.00015 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.00005 \end{bmatrix}, \qquad \|\mathbf{r}\|_\infty = 5 \times 10^{-5}.
$$

The computed vector $\hat{\mathbf{x}}$ exactly solves the nearby system with perturbed right-hand side $\tilde{\mathbf{b}} = [2,\; 2.00015]^\top$. The relative change in the right-hand side is $\|\tilde{\mathbf{b}} - \mathbf{b}\|_\infty / \|\mathbf{b}\|_\infty = 0.00005 / 2.0001 \approx 2.5 \times 10^{-5}$.

Yet the relative forward error compared with the exact solution $\mathbf{x} = [1, 1]^\top$ is

$$
\frac{\|\hat{\mathbf{x}} - \mathbf{x}\|_\infty}{\|\mathbf{x}\|_\infty} = \frac{\max(|-0.5|, |0.5|)}{1} = 0.5.
$$

A small residual therefore does not guarantee a small solution error when $\kappa_\infty(\mathbf{A})$ is large. Here the computed vector changes by $50\%$ in the infinity norm even though the right-hand side changes by only about $0.0025\%$, consistent with the bound $\kappa_\infty(\mathbf{A}) \cdot (2.5 \times 10^{-5}) \approx 1.0$.

A normwise relative backward-error measure (Rigal–Gaches backward error) for $\hat{\mathbf{x}}$ — giving the smallest relative perturbation $(\|\Delta\mathbf{A}\|_\infty / \|\mathbf{A}\|_\infty,\; \|\Delta\mathbf{b}\|_\infty / \|\mathbf{b}\|_\infty)$ such that $(\mathbf{A}+\Delta\mathbf{A})\hat{\mathbf{x}} = \mathbf{b} + \Delta\mathbf{b}$ — is

$$
\eta_\infty(\hat{\mathbf{x}}) = \frac{\|\mathbf{b} - \mathbf{A}\hat{\mathbf{x}}\|_\infty}{\|\mathbf{A}\|_\infty\|\hat{\mathbf{x}}\|_\infty + \|\mathbf{b}\|_\infty} = \frac{5 \times 10^{-5}}{2.0001(1.5) + 2.0001} \approx 1.0 \times 10^{-5}.
$$

This summarizes how closely the computed vector solves a nearby problem under the selected norm. Backward error and forward error answer different questions.

## Compare with a well-conditioned system

If $\mathbf{A} = \mathbf{I}$ (so $\kappa_\infty(\mathbf{I}) = 1$) and the same right-hand-side perturbation $\delta\mathbf{b} = [0,\; 0.00005]^\top$ is applied, then $\delta\mathbf{x} = \delta\mathbf{b}$. The relative solution change is $\|\delta\mathbf{x}\|_\infty / \|\mathbf{x}\|_\infty \approx 2.5 \times 10^{-5}$, matching the relative input change without amplification. The contrast comes from the different problem conditioning, not from changing the perturbation magnitude.

Conditioning describes how the mathematical problem responds to perturbed inputs. Stability describes how an algorithm's computed result relates to the exact solution of a nearby problem. A backward-stable method can have a tiny backward error ($\eta \sim \varepsilon_{\text{mach}}$) and still produce a forward-inaccurate answer when $\kappa(\mathbf{A})$ is large. Both properties matter when interpreting solver output.

## Practical checks and limits

1. Form $\mathbf{r} = \mathbf{b} - \mathbf{A}\hat{\mathbf{x}}$ and report its scale relative to $\|\mathbf{A}\|$, $\|\hat{\mathbf{x}}\|$, and $\|\mathbf{b}\|$ rather than relying on an unlabeled residual alone.
2. When a reference solution or independently justified bound is available, inspect forward error separately.
3. Estimate conditioning with an appropriate numerical routine in realistic problems; explicitly forming $\mathbf{A}^{-1}$ is used here only because the $2 \times 2$ example is hand-solvable.
4. State the norm and variable scaling. A condition number depends on these choices, while physical interpretation also depends on units and model meaning.

This original synthetic example develops one linear-system sensitivity strand. It does not compare direct, iterative, sparse, or eigenvalue algorithms, establish a universal tolerance, or validate a scientific model. MIT OCW 2.086 Fall 2014 is a curriculum comparator for the broader numerical-methods course; this lesson is narrower than that course.
