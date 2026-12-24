# Logistic & Softmax Probabilistic Classifiers

## Learning aims

Many scientific workflows ask categorical questions rather than continuous ones: did a synthetic compound show target binding activity ($y \in \{0, 1\}$), or which of $K$ morphological cell states appears in a microscopy crop ($y \in \{1, \dots, K\}$)? Treating binary labels as continuous targets in least-squares regression produces unbounded outputs outside $[0, 1]$ and distorts decision boundaries when extreme outliers sit far on the correct side of the margin. This module derives logistic regression and multiclass softmax regression from Bernoulli and categorical log-likelihoods, proves convexity of the negative log-likelihood (cross-entropy), computes log-odds interpretations, and demonstrates why $\ell_2$ regularization prevents weight divergence on linearly separable laboratory data.

## Probabilistic formulation: sigmoid, log-odds, and softmax

In binary logistic regression, the linear score (logit) $z = \mathbf{w}^\top \mathbf{x} + b \in \mathbb{R}$ maps to the class-1 posterior probability through the logistic sigmoid function:

$$p(y = 1 \mid \mathbf{x}; \mathbf{w}, b) = \sigma(z) = \frac{1}{1 + e^{-z}}, \qquad p(y = 0 \mid \mathbf{x}; \mathbf{w}, b) = 1 - \sigma(z) = \sigma(-z).$$

Inverting $\sigma(z)$ yields the **log-odds (logit)** representation:

$$\ln\!\left(\frac{p(y = 1 \mid \mathbf{x})}{1 - p(y = 1 \mid \mathbf{x})}\right) = \mathbf{w}^\top \mathbf{x} + b.$$

Each coefficient $w_j$ therefore equals the additive change in log-odds—and $e^{w_j}$ equals the multiplicative change in odds—associated with a one-unit increase in feature $x_j$ holding all other covariates fixed. The decision boundary for a probability threshold $\tau \in (0, 1)$ is the affine hyperplane $\mathbf{w}^\top \mathbf{x} + b = \ln(\tau / (1 - \tau))$; at $\tau = 0.5$, the boundary is simply $\mathbf{w}^\top \mathbf{x} + b = 0$.

For $K \ge 3$ mutually exclusive classes with per-class linear scores $z_k = \mathbf{w}_k^\top \mathbf{x} + b_k$, the **softmax** function converts the logit vector $\mathbf{z} \in \mathbb{R}^K$ into a valid probability simplex vector:

$$p_k(\mathbf{x}) = \frac{e^{z_k}}{\sum_{j=1}^{K} e^{z_j}}, \qquad \sum_{k=1}^{K} p_k(\mathbf{x}) = 1, \quad p_k(\mathbf{x}) > 0.$$

Softmax is shift-invariant: subtracting $m = \max_j z_j$ from every logit leaves $p_k$ mathematically unchanged while preventing floating-point overflow during numerical evaluation (the log-sum-exp stabilization trick).

## Derivation: cross-entropy gradient, Hessian convexity, and separability divergence

Given i.i.d. binary observations $\{(\mathbf{x}_i, y_i)\}_{i=1}^n$ with $y_i \in \{0, 1\}$ and augmented vectors $\tilde{\mathbf{x}}_i = (\mathbf{x}_i^\top, 1)^\top$, maximizing the Bernoulli log-likelihood $\sum_{i=1}^n [y_i \ln p_i + (1 - y_i)\ln(1 - p_i)]$ is equivalent to minimizing the mean binary cross-entropy (negative log-likelihood):

$$J(\mathbf{w}) = -\frac{1}{n} \sum_{i=1}^{n} \left[y_i \ln p_i + (1 - y_i)\ln(1 - p_i)\right], \qquad p_i = \sigma(\mathbf{w}^\top \tilde{\mathbf{x}}_i).$$

Using the fundamental sigmoid derivative identity $\sigma'(z) = \sigma(z)(1 - \sigma(z))$, differentiate each sample loss $\ell_i = -y_i \ln \sigma(z_i) - (1 - y_i)\ln(1 - \sigma(z_i))$ with respect to the logit $z_i$:

$$\begin{aligned}
\frac{\partial \ell_i}{\partial z_i}
&= -\frac{y_i}{p_i}\, p_i(1 - p_i) + \frac{1 - y_i}{1 - p_i}\, p_i(1 - p_i) \\
&= -y_i(1 - p_i) + (1 - y_i)p_i = p_i - y_i.
\end{aligned}$$

Remarkably, the probability denominators cancel identically, giving a clean prediction-minus-label residual! By the chain rule, the gradient and Hessian of $J(\mathbf{w})$ are

$$\begin{aligned}
\nabla_{\mathbf{w}} J(\mathbf{w}) &= \frac{1}{n} \sum_{i=1}^{n} (p_i - y_i)\tilde{\mathbf{x}}_i = \frac{1}{n}\tilde{\mathbf{X}}^\top (\mathbf{p} - \mathbf{y}), \\
\nabla_{\mathbf{w}}^2 J(\mathbf{w}) &= \frac{1}{n} \sum_{i=1}^{n} p_i(1 - p_i)\,\tilde{\mathbf{x}}_i \tilde{\mathbf{x}}_i^\top = \frac{1}{n}\tilde{\mathbf{X}}^\top \mathbf{D} \tilde{\mathbf{X}},
\end{aligned}$$

where $\mathbf{D} = \operatorname{diag}(p_1(1 - p_1), \dots, p_n(1 - p_n))$. For any nonzero vector $\mathbf{v} \in \mathbb{R}^{p+1}$,

$$\mathbf{v}^\top \nabla_{\mathbf{w}}^2 J(\mathbf{w})\,\mathbf{v} = \frac{1}{n}\sum_{i=1}^n p_i(1 - p_i)(\tilde{\mathbf{x}}_i^\top \mathbf{v})^2 \ge 0$$

because $p_i(1 - p_i) \in (0, 0.25]$ everywhere. Hence logistic cross-entropy is globally convex with smoothness upper bound $L \le \frac{1}{4n}\lambda_{\max}(\tilde{\mathbf{X}}^\top \tilde{\mathbf{X}})$!

For $K$-class softmax with one-hot label vector $\mathbf{y}_i \in \{0, 1\}^K$, the categorical cross-entropy loss $\ell_i = -\sum_{k=1}^K y_{ik}\ln p_{ik}$ enjoys the exact same cancellation:

$$\frac{\partial \ell_i}{\partial z_{ik}} = p_{ik} - y_{ik}, \qquad \nabla_{\mathbf{w}_k} J = \frac{1}{n}\sum_{i=1}^{n} (p_{ik} - y_{ik})\tilde{\mathbf{x}}_i.$$

Why is $\ell_2$ regularization almost always paired with logistic regression? Suppose a small synthetic assay dataset is **linearly separable**: there exists $\mathbf{u}$ such that $(2y_i - 1)\mathbf{u}^\top \tilde{\mathbf{x}}_i > 0$ for all $i$. Scaling $\mathbf{w} = c\mathbf{u}$ as $c \to +\infty$ drives $p_i \to y_i$ for every training sample and pushes $J(c\mathbf{u}) \to 0$, so the unregularized infimum is never attained at finite $\|\mathbf{w}\|_2$! Unregularized weights march toward infinity, producing saturated probabilities ($0.999999$) that suffer catastrophic cross-entropy penalties whenever a slightly shifted test sample lands on the wrong side of the boundary. Adding $\frac{\lambda}{2}\|\mathbf{w}\|_2^2$ makes the objective $\lambda$-strongly convex with a unique finite optimum and well-behaved probabilities.

## Fully worked example

A synthetic binary high-throughput screen predicts whether a small molecule inhibits a target enzyme ($y = 1$) from two standardized descriptors: hydrophobicity $x_1$ and polar surface index $x_2$, with fitted parameters $\mathbf{w} = (1.60, -0.90)^\top$ and intercept $b = -0.40$. Evaluate a candidate compound at $\mathbf{x} = (1.50, 0.80)^\top$, compute its predicted probability, odds, binary cross-entropy if the true assay outcome is $y = 1$, and gradient contribution on $w_1$. Then evaluate a 3-class phenotype softmax logit vector $\mathbf{z} = (2.0, 1.0, 0.0)^\top$.

1. **Binary logit and probability:**

$$z = 1.60(1.50) + (-0.90)(0.80) - 0.40 = 2.40 - 0.72 - 0.40 = 1.28.$$

$$\hat{p} = \sigma(1.28) = \frac{1}{1 + e^{-1.28}} = \frac{1}{1 + 0.27804} = 0.78245.$$

2. **Odds and log-odds effect:** The predicted odds of activity are $\hat{p}/(1 - \hat{p}) = e^{1.28} = 3.5966$ (roughly $3.6:1$). Increasing $x_1$ by $1$ unit multiplies the odds by $e^{1.60} = 4.9530$.
3. **Binary cross-entropy and gradient:** For $y = 1$, $\ell = -\ln(0.78245) = 0.24533$ nats. The residual is $\hat{p} - y = 0.78245 - 1 = -0.21755$, so the single-sample gradient component on $w_1$ is $(\hat{p} - y)x_1 = (-0.21755)(1.50) = -0.32633$ (pushing $w_1$ slightly upward under gradient descent).
4. **3-class softmax stabilized calculation:** Subtract $m = 2.0$ to obtain shifted logits $(0.0, -1.0, -2.0)$. The exponentials are $e^0 = 1.0000$, $e^{-1} = 0.36788$, and $e^{-2} = 0.13534$, summing to $Z = 1.50321$. Therefore:

$$p_1 = \frac{1.0000}{1.50321} = 0.66524, \qquad p_2 = \frac{0.36788}{1.50321} = 0.24473, \qquad p_3 = \frac{0.13534}{1.50321} = 0.09003.$$

If the true class is class 2 ($y_2 = 1$), the categorical cross-entropy loss is $-\ln(0.24473) = 1.4076$ nats.

## Regimes and model breakdown

Linear logistic and softmax classifiers yield fast, convex, interpretable baseline probability models when log-odds are approximately affine in engineered scientific descriptors. They fail when class boundaries are strongly nonlinear (e.g., concentric viability bands or epistatic interaction pairs) unless augmented with interaction/polynomial/kernel features or neural representations. Equally important, even when class separation is linear, default threshold $\tau = 0.5$ is suboptimal under rare-event prevalence or asymmetric false-positive vs. false-negative assay costs (addressed in Lesson 5), and overparameterized models can emit severely miscalibrated probabilities despite strong ranking accuracy (addressed in Lesson 6). All scenarios are synthetic teaching models, not clinical diagnostic classifiers.
