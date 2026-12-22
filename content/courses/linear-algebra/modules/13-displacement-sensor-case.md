# Two displacement sensors: a small residual and an unreliable answer

The course case asks why nearly collinear sensor columns can yield a tiny residual and yet produce unreliable displacement estimates. This capstone turns that question into a reproducible mathematical analysis combining exact solutions, singular directions, statistical noise propagation, and experimental redesign. The goal is to report what the data support, what is supplied by assumptions, and what an additional measurement should distinguish. All displacements, signal units, calibrations, and repeated observations here are synthetic. They describe a mathematical exercise, not a validated tissue measurement system.

## Learning objectives

1. Diagnose a sensor model using singular directions, perturbations, and residuals.
2. Propagate a stated noise covariance and distinguish random error from calibration bias.
3. Compare a redesigned geometry and regularization, then specify independent validation.

## State the measurement model

Let $\mathbf{x} = (x_1, x_2)^\top$ be two displacement components in a common arbitrary teaching unit, and let the two sensor signals obey the linear measurement model

$$
\mathbf{b} = A\mathbf{x} + \boldsymbol{\varepsilon}, \qquad A = \begin{bmatrix}1 & 0.99 \\ 0.99 & 1\end{bmatrix}.
$$

The two columns of $A$ are nearly parallel. A reference displacement $\mathbf{x} = (2, 3)^\top$ produces ideal noiseless signals $\mathbf{b}_{\mathrm{ideal}} = A\mathbf{x} = (4.97, 4.98)^\top$. Although $\det A = 1 - 0.99^2 = 0.0199 \ne 0$, the $2$-norm condition number is $\kappa_2(A) = 199$. The determinant carries no universal threshold for reliability because its numerical scale changes with units; singular values together with a stated noise model form the interpretable diagnostic.

Decomposing $A$ along its orthonormal singular vectors $\mathbf{q}_+ = \frac{1}{\sqrt{2}}(1, 1)^\top$ and $\mathbf{q}_- = \frac{1}{\sqrt{2}}(1, -1)^\top$ gives

$$
A = 1.99\,\mathbf{q}_+\mathbf{q}_+^\top + 0.01\,\mathbf{q}_-\mathbf{q}_-^\top, \qquad \sigma_1 = 1.99, \qquad \sigma_2 = 0.01, \qquad \kappa_2(A) = \frac{\sigma_1}{\sigma_2} = 199.
$$

Separate what can be measured cleanly from what cannot: the sum $x_1 + x_2$ (aligned with $\mathbf{q}_+$) is observed with gain $1.99$, whereas the difference $x_1 - x_2$ (aligned with $\mathbf{q}_-$) is attenuated to gain $0.01$. A single scalar condition number summarizes the worst-case direction; the singular vectors specify exactly which linear combination carries that fragility.

## An exact fit can be wrong

For measured signals $\mathbf{b} = (4.98, 4.97)^\top$, solve $x_1 + 0.99x_2 = 4.98$ and $0.99x_1 + x_2 = 4.97$. Subtracting and adding the two equations separates the singular directions immediately:

$$
0.01(x_1 - x_2) = 0.01 \implies x_1 - x_2 = 1,
\qquad
1.99(x_1 + x_2) = 9.95 \implies x_1 + x_2 = 5,
$$

yielding the exact solution $\hat{\mathbf{x}} = (3, 2)^\top$ with residual $\mathbf{r} = \mathbf{b} - A\hat{\mathbf{x}} = \mathbf{0}$. Compared with the true reference $\mathbf{x} = (2, 3)^\top$, however, the estimation error is $\|\hat{\mathbf{x}} - \mathbf{x}\|_2 = \|(1, -1)^\top\|_2 = \sqrt{2} \approx 1.4142$. A tiny opposite-sign signal perturbation $\delta\mathbf{b} = (0.01, -0.01)^\top$ completely reversed the sign of $x_1 - x_2$. A residual plot alone cannot expose this failure because two independent equations always fit two unknowns with zero residual.

More observations help only to the extent that they supply independent information about the weak direction $\mathbf{q}_-$. Repeating the same two sensors reduces random variance under an independence assumption without improving $\kappa_2(A)$. Adding a sensor with a genuinely distinct sensitivity row increases $\sigma_{\min}$ directly. Adding a duplicate sensor whose noise is strongly correlated with an existing sensor supplies far less information than an independent sensor; the full noise covariance matrix matters.

## From noise to parameter uncertainty

Assume the random measurement error $\boldsymbol{\varepsilon}$ has zero mean ($\mathbb{E}[\boldsymbol{\varepsilon}] = \mathbf{0}$) and isotropic covariance $\operatorname{Cov}(\boldsymbol{\varepsilon}) = s^2 I_2$ with $s = 0.01$ signal units. This is a stated model, not an inference from the five demonstration repeats in the virtual lab. For the unregularized estimator $\hat{\mathbf{x}} = A^{-1}\mathbf{b} = \mathbf{x} + A^{-1}\boldsymbol{\varepsilon}$, linear covariance propagation gives

$$
\operatorname{Cov}(\hat{\mathbf{x}}) = A^{-1}\operatorname{Cov}(\boldsymbol{\varepsilon})A^{-\top} = s^2 A^{-1}A^{-\top} = s^2\left(\frac{1}{\sigma_1^2}\mathbf{q}_+\mathbf{q}_+^\top + \frac{1}{\sigma_2^2}\mathbf{q}_-\mathbf{q}_-^\top\right).
$$

In singular coordinates, the modal standard deviations are $s/\sigma_1 = 0.01 / 1.99 \approx 0.005025$ along $\mathbf{q}_+$ and $s/\sigma_2 = 0.01 / 0.01 = 1$ along $\mathbf{q}_-$. Each Cartesian coordinate mixes both directions with equal weight $1/2$:

$$
\operatorname{Var}(\hat{x}_1) = \operatorname{Var}(\hat{x}_2) = \frac{s^2}{2}\left(\frac{1}{1.99^2} + \frac{1}{0.01^2}\right) \approx 0.500013,
\qquad
\operatorname{SD}(\hat{x}_1) = \operatorname{SD}(\hat{x}_2) \approx 0.707116.
$$

Their off-diagonal covariance $\operatorname{Cov}(\hat{x}_1, \hat{x}_2) = \frac{s^2}{2}(1/\sigma_1^2 - 1/\sigma_2^2) \approx -0.499987$ is strongly negative, because a random error that pushes $\hat{x}_1$ upward simultaneously pulls $\hat{x}_2$ downward while leaving their sum nearly intact.

If $N = 25$ independent signal pairs measure the same fixed displacement and their average $\bar{\mathbf{b}}$ is inverted, the covariance scales by $1/N$:

$$
\operatorname{Cov}(\bar{\hat{\mathbf{x}}}) = \frac{1}{N}\operatorname{Cov}(\hat{\mathbf{x}}) \implies \operatorname{SD}_{\mathrm{weak}} = \frac{s}{\sigma_2\sqrt{N}} = \frac{1}{\sqrt{25}} = 0.2.
$$

This $\sqrt{N}$ reduction holds only under independent errors, stable calibration, and a constant true displacement. Shared drift or a fixed sensor offset does not average away: $25$ repeated readouts from one drifting calibration are not equivalent to $25$ independent calibrations. Likewise, a standard deviation is not automatically a confidence interval; coverage statements require distributional assumptions or a justified resampling design.

## Calibration bias is a different problem

Suppose the second sensor carries a fixed positive offset $\delta\mathbf{b}_{\mathrm{bias}} = (0, 0.01)^\top$ while the first has none. Averaging arbitrarily many repeats preserves this systematic bias intact. Inverting $A\,\delta\mathbf{x}_{\mathrm{bias}} = (0, 0.01)^\top$ yields

$$
\delta\mathbf{x}_{\mathrm{bias}} = A^{-1}\begin{bmatrix}0 \\ 0.01\end{bmatrix} = \frac{1}{0.0199}\begin{bmatrix}1 & -0.99 \\ -0.99 & 1\end{bmatrix}\begin{bmatrix}0 \\ 0.01\end{bmatrix} \approx \begin{bmatrix}-0.497487 \\ 0.502513\end{bmatrix}.
$$

Thus $\delta x_1 \approx -0.497487$ and $\delta x_2 \approx 0.502513$: the estimate is severely biased even when repeat-to-repeat spread becomes tiny. Always include zero controls, reference displacements exciting both $\mathbf{q}_+$ and $\mathbf{q}_-$, and independent calibration checks. Small repeat spread certifies precision under that repeat protocol, not accuracy relative to ground truth.

## Redesign versus a penalty

Now consider a redesigned synthetic sensor geometry $G = \begin{bmatrix}1 & 0.2 \\ 0.2 & 1\end{bmatrix}$, which has singular gains $\sigma_1 = 1.2$, $\sigma_2 = 0.8$, and $\kappa_2(G) = 1.5$. Under the same independent noise $s = 0.01$, each coordinate variance drops sharply:

$$
\operatorname{Var}(\hat{x}_1) = \operatorname{Var}(\hat{x}_2) = \frac{s^2}{2}\left(\frac{1}{1.2^2} + \frac{1}{0.8^2}\right) \approx 1.12847 \times 10^{-4},
\qquad
\operatorname{SD}(\hat{x}_i) \approx 0.010623.
$$

The weak-direction standard deviation falls to $s / 0.8 = 0.0125$, an $80$-fold improvement over $A$. These comparisons assume comparable calibrated signal units and noise levels; a redesign that raises singular gains while greatly increasing sensor noise may not lower net uncertainty.

Ridge regularization ($\min_{\mathbf{x}} \|A\mathbf{x} - \mathbf{b}\|_2^2 + \alpha\|\mathbf{x}\|_2^2$) is an alternative estimator when hardware redesign is unavailable, but it supplies a shrinkage convention rather than a new measurement. With $\alpha = 0.01$, the difference mode is shrunk by $\sigma_2^2 / (\sigma_2^2 + \alpha) \approx 0.0099$, reducing variance at the cost of biasing $\hat{\mathbf{x}}$ toward $x_1 = x_2$. Always report $\alpha$, its units, and the validation scheme used to choose it. If the scientifically important observable is precisely the difference $x_1 - x_2$, suppressing that direction can hide the target signal; an improved effective condition number after regularization does not prove the experiment identified the difference.

## Worked example

Plan an independent validation using reference displacements $\mathbf{x}^{(1)} = (2, 3)^\top$ and $\mathbf{x}^{(2)} = (3, 2)^\top$, which share the same sum ($5$) and have opposite differences ($\mp 1$). Under the poor geometry $A$, the ideal signals are $(4.97, 4.98)^\top$ and $(4.98, 4.97)^\top$, whereas under the redesigned geometry $G$ they are $(2.6, 3.4)^\top$ and $(3.4, 2.6)^\top$:

$$
\|A(\mathbf{x}^{(1)} - \mathbf{x}^{(2)})\|_2 = \sqrt{0.01^2 + (-0.01)^2} \approx 0.014142,
\qquad
\|G(\mathbf{x}^{(1)} - \mathbf{x}^{(2)})\|_2 = \sqrt{(-0.8)^2 + 0.8^2} \approx 1.131371.
$$

Test both the common and difference directions on fresh measurements after freezing the calibration and estimator. Reserve these reference observations strictly for evaluation rather than tuning $\alpha$ on them, and report directional bias alongside repeat variability rather than only an average signal residual.

## Common mistakes

- Claiming a zero residual establishes accurate displacement recovery.
- Reporting repeat precision as accuracy despite uncalibrated systematic bias.
- Counting correlated repeats as statistically independent observations.
- Applying ridge regularization without disclosing the bias and shrinkage convention it introduces.
- Validating only a common-mode displacement ($x_1 = x_2$) when the fragile direction is the difference ($x_1 - x_2$).

## Limits of this lesson

All uncertainty numbers assume linear sensor response, exactly known matrices, and the stated independent equal-variance noise model. No real sensor, tissue model, experimental protocol, or calibration accuracy is established. The case checklist remains self-assessment; no written project is graded and no instructor review is claimed.
