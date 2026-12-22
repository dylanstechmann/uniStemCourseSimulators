# Centered PCA, scaling and interpretation

Principal component analysis (PCA) identifies orthogonal directions of maximal variance in a data matrix. Its algebra comes directly from symmetric covariance matrices and the SVD, but its scientific meaning depends critically on how data were centered, what measurement units were chosen, and which samples were included. A clean separation in a PCA scatterplot can reflect an acquisition batch offset just as easily as a biological mechanism. This lesson carries out a complete two-variable PCA by hand, proves the exact correspondence between covariance eigenvalues and data singular values, and demonstrates why standardization changes the geometric question. All observations are synthetic. No component is evidence about a real population.

## Learning objectives

1. Center observations, form a sample covariance matrix, and compute principal axes.
2. Calculate scores, explained variance, and a rank-one reconstruction error.
3. Evaluate scaling, confounding, and leakage in a PCA workflow.

## Center before interpreting variation

Rows represent $n$ samples and columns represent $p$ variables. Consider the four synthetic observations $(8, 19)$, $(12, 21)$, $(10, 19)$, and $(10, 21)$. Their column-mean vector is $\bar{\mathbf{x}} = (10, 20)^\top$. Subtracting $\bar{\mathbf{x}}^\top$ from every row produces the centered data matrix $Z = X - \mathbf{1}\bar{\mathbf{x}}^\top$, whose columns each sum to zero, and the unbiased sample covariance matrix $C = \frac{1}{n - 1}Z^\top Z$ (with $n = 4$):

$$
Z = \begin{bmatrix}
-2 & -1 \\
2 & 1 \\
0 & -1 \\
0 & 1
\end{bmatrix},
\qquad
C = \frac{1}{n - 1}Z^\top Z = \frac{1}{3}\begin{bmatrix}8 & 4 \\ 4 & 4\end{bmatrix} = \begin{bmatrix}8/3 & 4/3 \\ 4/3 & 4/3\end{bmatrix}.
$$

We divide by $n - 1 = 3$ because these four rows are treated as a sample; a population convention divides by $n = 4$, scaling every eigenvalue by $(n - 1)/n$ while leaving the principal axes $\mathbf{q}_i$ and explained-variance fractions unchanged.

An SVD of the uncentered matrix $X$ answers a different question: it minimizes squared error relative to the origin $\mathbf{0}$, so the large mean vector $(10, 20)^\top$ dominates its leading singular direction. Centered PCA describes variation around the sample mean $\bar{\mathbf{x}}$. An uncentered decomposition is legitimate in certain applications, but it must be named and interpreted explicitly. Centering is a modeling choice, not an optional formatting detail.

## Covariance axes and scores

The sample covariance matrix $C$ has trace $\operatorname{tr}(C) = 8/3 + 4/3 = 4$ and determinant $\det(C) = (8/3)(4/3) - (4/3)^2 = 16/9$. Its characteristic equation is

$$
\lambda^2 - 4\lambda + \frac{16}{9} = 0 \implies \lambda_{1,2} = 2 \pm \frac{2\sqrt{5}}{3},
$$

giving $\lambda_1 \approx 3.490712$ and $\lambda_2 \approx 0.509288$. Both eigenvalues are nonnegative, as required for every positive semidefinite covariance matrix $C = \frac{1}{n - 1}Z^\top Z$. The dominant eigenvector angle is

$$
\theta = \frac{1}{2}\operatorname{atan2}(2c_{12},\, c_{11} - c_{22}) = \frac{1}{2}\operatorname{atan2}\!\left(\frac{8}{3},\, \frac{4}{3}\right) = \frac{1}{2}\operatorname{atan2}(2, 1) \approx 31.7175^\circ.
$$

Set $\mathbf{q}_1 = (\cos\theta, \sin\theta)^\top$ and $\mathbf{q}_2 = (-\sin\theta, \cos\theta)^\top$. The overall sign of each unit eigenvector is arbitrary: replacing $\mathbf{q}_1$ by $-\mathbf{q}_1$ flips the sign of every first-component score while leaving pairwise distances and reconstructions unchanged.

Each centered observation row $\mathbf{z}_i^\top$ has first principal component score $t_{i,1} = \mathbf{z}_i^\top\mathbf{q}_1$ and rank-one centered reconstruction $\hat{\mathbf{z}}_i = t_{i,1}\mathbf{q}_1$. For the second observation, $\mathbf{z}_2 = (2, 1)^\top$:

$$
t_{2,1} = \mathbf{z}_2^\top\mathbf{q}_1 = 2\cos\theta + \sin\theta \approx 2.227033,
\qquad
\hat{\mathbf{z}}_2 = t_{2,1}\mathbf{q}_1 \approx \begin{bmatrix}1.8944 \\ 1.1708\end{bmatrix}.
$$

Adding the mean vector $\bar{\mathbf{x}} = (10, 20)^\top$ returns to the original coordinates ($\hat{\mathbf{x}}_2 = \bar{\mathbf{x}} + t_{2,1}\mathbf{q}_1$); omitting that step reconstructs a centered deviation rather than an observation. The reconstruction residual $\mathbf{z}_2 - \hat{\mathbf{z}}_2$ is orthogonal to $\mathbf{q}_1$ and lies strictly along the discarded axis $\mathbf{q}_2$.

Writing the SVD of the centered data as $Z = U\Sigma V^\top$ yields

$$
C = \frac{1}{n - 1}Z^\top Z = \frac{1}{n - 1}V(\Sigma^\top \Sigma)V^\top
\implies
\mathbf{v}_i = \pm\mathbf{q}_i, \qquad \sigma_i^2 = (n - 1)\lambda_i.
$$

Thus the right singular vectors of $Z$ are the PCA loading axes, and the leading singular value is $\sigma_1 = \sqrt{3\lambda_1} \approx 3.236068$. The first component explains a variance fraction

$$
\frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{\sigma_1^2}{\sigma_1^2 + \sigma_2^2} \approx 0.872678
$$

of the total sample variance in these variables and units—not a fraction of causal mechanism or predictive accuracy. By Eckart–Young, retaining one component produces total squared reconstruction error $\|Z - Z_1\|_F^2 = \sigma_2^2 = (n - 1)\lambda_2 \approx 1.527864$ and Frobenius error $\|Z - Z_1\|_F = \sigma_2 \approx 1.236068$ summed across all four observations. Dividing the squared error by $n$ gives a mean squared Euclidean error per observation, which is a distinct summary quantity.

## Scaling changes the geometry

The sample standard deviations are $s_1 = \sqrt{c_{11}} = \sqrt{8/3}$ and $s_2 = \sqrt{c_{22}} = \sqrt{4/3}$. Dividing each centered column by its standard deviation ($Z_{\mathrm{std}} = Z D_s^{-1}$ with $D_s = \operatorname{diag}(s_1, s_2)$) converts the sample covariance matrix into the correlation matrix $R = D_s^{-1} C D_s^{-1}$:

$$
R = \begin{bmatrix}1 & 1/\sqrt{2} \\ 1/\sqrt{2} & 1\end{bmatrix},
\qquad
\lambda_{1,2}(R) = 1 \pm \frac{1}{\sqrt{2}},
\qquad
\frac{\lambda_1(R)}{\lambda_1(R) + \lambda_2(R)} = \frac{1 + 1/\sqrt{2}}{2} \approx 0.853553.
$$

The leading standardized axis shifts to $(1, 1)^\top/\sqrt{2}$ at $45^\circ$, and its explained variance fraction becomes $0.853553$ rather than $0.872678$, because standardization forces both variables to have unit variance by construction.

Multiplying only the second variable by $100$ (a unit change) inflates its variance by $10{,}000$ and its covariance with the first variable by $100$, rotating an unstandardized PCA almost completely onto that variable. Standardization removes arbitrary unit rescaling when sample standard deviations scale proportionally. However, standardization also elevates a low-variance variable to equal weight even if most of its variation is measurement noise. Choosing between covariance PCA and correlation PCA depends on measurement units, noise levels, and the scientific question—neither convention is universally right.

## Confounding and independent evaluation

Suppose every sample processed in one laboratory batch carries an additive offset in both variables, and every sample from one treatment group was processed in that batch. PCA may separate treatments simply because it captures the large batch offset; it cannot distinguish batch from treatment in that confounded design. Annotate score plots with batches, acquisition times, groups, and covariates, and design balanced or independent replicates. Removing a principal component because it correlates with batch can also erase genuine signal when batch and treatment are confounded. Linear algebra cannot separate variables that the experimental design did not separate.

For predictive modeling, split the data before estimating means $\bar{\mathbf{x}}$, standard deviations $D_s$, or PCA axes $V$. Fit all preprocessing parameters on training samples only, and project validation or test rows with those frozen quantities:

$$
T_{\mathrm{test}} = \left(X_{\mathrm{test}} - \mathbf{1}\bar{\mathbf{x}}_{\mathrm{train}}^\top\right) D_{s,\mathrm{train}}^{-1} V_{\mathrm{train}}.
$$

Recomputing means, scales, or eigenvectors using held-out observations leaks evaluation information into the representation, and selecting the number of components on the test set compromises test validity. Variance preservation on training data never substitutes for evaluating predictive performance on independent samples.

## Worked example

Consider two centered columns with diagonal sample covariance $C = \begin{bmatrix}9 & 0 \\ 0 & 1\end{bmatrix}$. Unstandardized covariance PCA selects the first coordinate axis $\mathbf{e}_1$ with $\lambda_1 = 9$ and explains $9 / (9 + 1) = 0.9$ of total variance. Dividing by standard deviations $(s_1, s_2) = (3, 1)$ transforms the covariance into the correlation matrix $R = I_2 = \begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}$: both eigenvalues equal $1$, each explains $0.5$, and there is no unique leading axis—any orthonormal pair is an equally valid eigenbasis. Reporting a "stable $45^\circ$ biological axis" in this repeated-eigenvalue setting would overinterpret an arbitrary tie-breaking choice by software. Even when eigenvalues are distinct but close, the leading eigenvector can rotate sharply under small sample perturbations; inspect stability rather than trusting a single loading vector.

## Common mistakes

- Using uncentered singular vectors of $X$ while describing variation around the sample mean.
- Mixing $n$ and $n - 1$ between the covariance matrix $C$ and singular-value relation $\sigma_i^2 = (n - 1)\lambda_i$.
- Comparing unstandardized loadings across variables in incompatible units without stating the scaling convention.
- Treating fraction of variance explained as fraction of biological mechanism or causal effect.
- Fitting centering, scaling, or PCA axes on held-out data, or interpreting confounded groups causally.

## Limits of this lesson

PCA captures linear variance under squared Euclidean distances. Outliers, missing values, nonlinear manifolds, dependent samples, and variable measurement noise require additional modeling decisions. The four synthetic rows establish neither population principal axes nor robust confidence intervals, and the lesson makes no claim about any real biomarker, treatment, or mechanism.
