# Conditioning, error bounds and regularization

A full-rank measurement matrix can still determine its unknowns poorly. Rank asks whether an exact inverse exists; conditioning asks how much the answer moves when the data move. This distinction matters whenever two columns encode nearly the same measurement. Elimination can return many decimal places while the trailing digits carry little real information about the underlying displacement. This lesson separates sensitivity of the mathematical problem from stability of a numerical algorithm, derives absolute and relative perturbation bounds from first principles, and shows how ridge regularization modifies the estimator. All matrices, displacements, and errors below are synthetic teaching values.

## Learning objectives

1. Calculate a $2$-norm condition number and apply a right-hand-side perturbation bound.
2. Distinguish numerical stability, measurement uncertainty, and a small residual.
3. Calculate a ridge estimate and explain its bias and dependence on scaling.

## A direction the sensors barely see

Let $A = \begin{bmatrix}1 & 0.99 \\ 0.99 & 1\end{bmatrix}$ and let the true displacement be $\mathbf{x} = (2, 3)^\top$. The noiseless signal vector is $\mathbf{b} = A\mathbf{x} = (4.97, 4.98)^\top$. Because $A$ is symmetric positive definite, its orthonormal eigenvectors $\mathbf{q}_+ = \frac{1}{\sqrt{2}}(1, 1)^\top$ and $\mathbf{q}_- = \frac{1}{\sqrt{2}}(1, -1)^\top$ are also its singular vectors, with singular values equal to its eigenvalues:

$$
A\mathbf{q}_+ = 1.99\,\mathbf{q}_+, \qquad A\mathbf{q}_- = 0.01\,\mathbf{q}_-, \qquad \kappa_2(A) = \frac{\sigma_{\max}}{\sigma_{\min}} = \frac{1.99}{0.01} = 199.
$$

The common-mode displacement along $\mathbf{q}_+$ is amplified strongly ($\sigma_{\max} = 1.99$), while the difference mode along $\mathbf{q}_-$ is attenuated to $\sigma_{\min} = 0.01$. The $2$-norm condition number $\kappa_2(A) = 199$ depends on the Euclidean norm and the stated coordinate scales; changing norms or rescaling variables changes its numerical value.

Now perturb the signals by $\delta\mathbf{b} = (0.01, -0.01)^\top$, a small error in opposite directions. Because $\delta\mathbf{b}$ lies purely along the weak singular vector $\mathbf{q}_-$, inverting $A$ amplifies it by $1/\sigma_{\min} = 100$:

$$
\delta\mathbf{x} = A^{-1}\delta\mathbf{b} = \frac{1}{0.01}\delta\mathbf{b} = \begin{bmatrix}1 \\ -1\end{bmatrix},
\qquad
\hat{\mathbf{x}} = \mathbf{x} + \delta\mathbf{x} = \begin{bmatrix}3 \\ 2\end{bmatrix}.
$$

The reported solution jumps from $(2, 3)^\top$ to $(3, 2)^\top$, even though the signals shifted by only about $0.2\%$. Its residual $\mathbf{r} = (\mathbf{b} + \delta\mathbf{b}) - A\hat{\mathbf{x}}$ is identically $\mathbf{0}$ in exact arithmetic: a small residual measures agreement with the supplied data, not closeness to the unobserved truth. Here two independent equations fit two unknowns exactly.

## Absolute and relative bounds

For any fixed invertible matrix $A$, the induced $2$-norm and its inverse satisfy $\|A\|_2 = \sigma_{\max}$ and $\|A^{-1}\|_2 = 1/\sigma_{\min}$. From $\delta\mathbf{x} = A^{-1}\delta\mathbf{b}$ and $\|\mathbf{b}\|_2 = \|A\mathbf{x}\|_2 \le \|A\|_2\|\mathbf{x}\|_2$, we obtain the absolute and relative perturbation bounds:

$$
\|\delta\mathbf{x}\|_2 \le \|A^{-1}\|_2 \|\delta\mathbf{b}\|_2 = \frac{1}{\sigma_{\min}}\|\delta\mathbf{b}\|_2,
\qquad
\frac{\|\delta\mathbf{x}\|_2}{\|\mathbf{x}\|_2} \le \|A\|_2\|A^{-1}\|_2 \frac{\|\delta\mathbf{b}\|_2}{\|\mathbf{b}\|_2} = \kappa_2(A)\frac{\|\delta\mathbf{b}\|_2}{\|\mathbf{b}\|_2}.
$$

For the sensor matrix above, $\|A^{-1}\|_2 = 100$ and $\|\delta\mathbf{b}\|_2 = \sqrt{2} \times 0.01$, so the absolute bound is $\|\delta\mathbf{x}\|_2 \le 100(\sqrt{2} \times 0.01) = \sqrt{2}$. Equality is achieved here because $\delta\mathbf{b}$ aligns with $\mathbf{q}_-$. An equally large perturbation along $\mathbf{q}_+$ would produce a displacement error only $1/1.99$ as large as $\|\delta\mathbf{b}\|_2$. The condition number bounds the worst-case direction, not the realized error for every perturbation.

With $\|\mathbf{x}\|_2 = \sqrt{2^2 + 3^2} = \sqrt{13}$ and $\|\mathbf{b}\|_2 = \sqrt{4.97^2 + 4.98^2}$, the realized relative displacement error is $\|\delta\mathbf{x}\|_2 / \|\mathbf{x}\|_2 = \sqrt{2/13} \approx 0.3922$. Separately, if only a relative signal error budget $\|\delta\mathbf{b}\|_2 / \|\mathbf{b}\|_2 \le 0.001$ is specified, the worst-case relative displacement bound is $\kappa_2(A) \times 0.001 = 0.199$. That second number corresponds to a different hypothetical error budget rather than the specific $\delta\mathbf{b}$ above; always state which perturbation is being bounded.

If the matrix $A$ itself is uncertain by $\delta A$, the fixed-matrix bound is incomplete. Expanding $(A + \delta A)(\mathbf{x} + \delta\mathbf{x}) = \mathbf{b} + \delta\mathbf{b}$ and dropping the second-order term $(\delta A)(\delta\mathbf{x})$ gives the first-order perturbation equation

$$
A\,\delta\mathbf{x} \approx \delta\mathbf{b} - (\delta A)\mathbf{x}.
$$

Calibration uncertainty changes both the inverse and the interpretation of the data, so treating $A$ as exact when its entries came from noisy calibration understates total uncertainty.

## Stable software cannot supply missing information

A backward-stable numerical solver returns the exact solution to a slightly perturbed nearby problem. On a well-conditioned system ($\kappa_2(A) \approx 1$), a nearby problem implies a close answer; on a poorly conditioned system, a nearby problem can still produce a very different answer. $QR$ factorization and SVD reduce avoidable algorithmic roundoff, but neither can manufacture physical information that the experiment failed to measure. For full column rank, the Gram matrix $A^\top A$ has singular values $\sigma_i^2$, so

$$
\kappa_2(A^\top A) = \frac{\sigma_{\max}^2}{\sigma_{\min}^2} = \kappa_2(A)^2,
$$

which here equals $199^2 = 39{,}601$. Explicitly forming normal equations can therefore severely worsen floating-point sensitivity compared with $QR$ or SVD. That advantage applies to algorithmic rounding error, not to eliminating the underlying measurement sensitivity of $A$.

## Ridge changes the question

Ridge (Tikhonov) regularization selects $\mathbf{x}_\alpha$ to minimize a penalized least-squares objective with penalty parameter $\alpha > 0$:

$$
J_\alpha(\mathbf{x}) = \|A\mathbf{x} - \mathbf{b}\|_2^2 + \alpha\|\mathbf{x}\|_2^2
\implies
(A^\top A + \alpha I)\mathbf{x}_\alpha = A^\top\mathbf{b}.
$$

Inserting the SVD $A = U\Sigma V^\top$ shows that ridge multiplies each singular component of the unregularized inverse by a spectral filter factor $\phi_i = \sigma_i^2 / (\sigma_i^2 + \alpha) \in (0, 1)$:

$$
\mathbf{x}_\alpha = \sum_{i=1}^n \frac{\sigma_i^2}{\sigma_i^2 + \alpha}\,\frac{\mathbf{u}_i^\top\mathbf{b}}{\sigma_i}\,\mathbf{v}_i.
$$

With $\alpha = 0.01$, the common-mode filter factor is $1.99^2 / (1.99^2 + 0.01) = 3.9601 / 3.9701 \approx 0.9975$, whereas the difference-mode filter factor is $0.01^2 / (0.01^2 + 0.01) = 0.0001 / 0.0101 \approx 0.009901$. For the noiseless signal $\mathbf{b} = (4.97, 4.98)^\top$, decomposing $\mathbf{x} = (2.5, 2.5)^\top + (-0.5, 0.5)^\top$ into common and difference components gives

$$
\mathbf{x}_{0.01} \approx 0.9975\begin{bmatrix}2.5 \\ 2.5\end{bmatrix} + 0.009901\begin{bmatrix}-0.5 \\ 0.5\end{bmatrix} \approx \begin{bmatrix}2.4888 \\ 2.4987\end{bmatrix}.
$$

Ridge nearly eliminates the difference component because the penalty $\alpha\|\mathbf{x}\|_2^2$ supplies a prior preference toward smaller parameter norm that the sensors cannot determine reliably.

Regularization trades variance (sensitivity) for bias; it is not an additional measurement. Moreover, $\alpha$ has meaning only relative to the units and coordinate scales in $J_\alpha(\mathbf{x})$: converting a displacement from micrometers to meters alters an unscaled penalty dramatically. When parameters have differing physical scales, use a scaled penalty $\mathbf{x}^\top \Gamma^\top \Gamma \mathbf{x}$ or a justified prior. Choose $\alpha$ on training data via cross-validation or an explicit noise model and report that choice—never tune $\alpha$ on the held-out test observations and then treat them as an independent evaluation.

## Worked example

Replace $A$ with the improved sensor geometry $G = \begin{bmatrix}1 & 0.2 \\ 0.2 & 1\end{bmatrix}$. Its eigenvalues (and singular values) are $\sigma_1 = 1 + 0.2 = 1.2$ along $\mathbf{q}_+$ and $\sigma_2 = 1 - 0.2 = 0.8$ along $\mathbf{q}_-$, giving $\kappa_2(G) = 1.2 / 0.8 = 1.5$. Applying the same opposite-sign perturbation $\delta\mathbf{b} = (0.01, -0.01)^\top$ along $\mathbf{q}_-$ gives

$$
\delta\mathbf{x} = G^{-1}\delta\mathbf{b} = \frac{1}{0.8}\begin{bmatrix}0.01 \\ -0.01\end{bmatrix} = \begin{bmatrix}0.0125 \\ -0.0125\end{bmatrix},
\qquad
\|\delta\mathbf{x}\|_2 = \sqrt{2}(0.0125) \approx 0.01768.
$$

The redesigned geometry reduces directional sensitivity along $\mathbf{q}_-$ by a factor of $0.8 / 0.01 = 80$ relative to $A$, and the worst-case absolute amplification drops from $100$ to $\|G^{-1}\|_2 = 1 / 0.8 = 1.25$. This comparison assumes identical calibrated signal units and identical error budgets; changing both geometry and sensor noise requires recomputing the full error propagation.

## Common mistakes

- Confusing full rank ($\det A \ne 0$) with reliable parameter estimation.
- Treating $\kappa_2(A)$ as the realized error rather than a worst-case directional multiplier.
- Inferring accurate parameter recovery from a zero residual on an exactly determined $2 \times 2$ fit.
- Claiming that a backward-stable solver ($QR$ or SVD) cures nearly collinear measurement columns.
- Describing a ridge estimate $\mathbf{x}_\alpha$ as unbiased or invariant under coordinate rescaling.

## Limits of this lesson

The bounds use fixed, exactly known matrices and Euclidean norms. They are deterministic error bounds, not confidence intervals. Real sensor calibration and noise covariance require independent experimental evidence. The synthetic geometry comparison gives no specifications for a real tissue experiment or device.
