# Feedforward Neural Networks, Backpropagation Chain Rule & Gradient Conditioning

## Learning aims

Linear models and fixed polynomial expansions struggle when high-dimensional scientific inputs—multi-wavelength spectra, descriptor vectors, or structured kinetic profiles—interact nonlinearly across dozens of covariates. Multilayer perceptrons (feedforward neural networks) learn hierarchical nonlinear feature representations jointly with the output predictor. This module formulates forward propagation, derives reverse-mode automatic differentiation (backpropagation) via matrix calculus, analyzes vanishing and exploding gradients across depth, and derives Xavier/Glorot and He variance-preserving weight initializations.

## Network architecture and expressive capacity

An $L$-layer feedforward neural network composes affine transformations with elementwise nonlinear activation functions $\phi(\cdot)$. Starting from input $\mathbf{a}^{(0)} = \mathbf{x} \in \mathbb{R}^{d_0}$, each layer $l = 1, \dots, L$ computes

$$\mathbf{z}^{(l)} = \mathbf{W}^{(l)} \mathbf{a}^{(l-1)} + \mathbf{b}^{(l)}, \qquad \mathbf{a}^{(l)} = \phi_l\!\left(\mathbf{z}^{(l)}\right),$$

where $\mathbf{W}^{(l)} \in \mathbb{R}^{d_l \times d_{l-1}}$ and $\mathbf{b}^{(l)} \in \mathbb{R}^{d_l}$. The parameter count of layer $l$ is $d_l(d_{l-1} + 1)$, so total trainable parameters sum to $\sum_{l=1}^L d_l(d_{l-1} + 1)$. Without nonlinearities ($\phi_l(z) = z$), composing $L$ affine maps collapses algebraically to a single affine transformation $\mathbf{W}_{\mathrm{eff}}\mathbf{x} + \mathbf{b}_{\mathrm{eff}}$ regardless of depth.

Choice of activation strongly shapes optimization dynamics:
- **Logistic sigmoid** $\sigma(z) = (1 + e^{-z})^{-1}$ satisfies $\max_z \sigma'(z) = \sigma(0)(1 - \sigma(0)) = 0.25$ and saturates exponentially for $|z| \gg 4$.
- **Hyperbolic tangent** $\tanh(z)$ is zero-centered with $\tanh'(0) = 1$, avoiding the strictly positive activation drift of sigmoid, but still saturates for $|z| \gg 3$.
- **Rectified Linear Unit (ReLU)** $\operatorname{ReLU}(z) = \max(0, z)$ has constant unit derivative on $(0, \infty)$, eliminating positive-side gradient saturation at the cost of zero slope on $(-\infty, 0)$ ("dying ReLU" neurons when large negative bias updates push all samples below zero).
- **Smooth variants (GELU, SiLU/Swish)** retain near-unit slope for large positive inputs while providing smooth curvature near zero, useful when modeling smooth physical potential-energy surfaces whose derivatives must remain continuous.

## Derivation: backpropagation recurrences and variance-preserving initialization

Given a scalar sample loss $\mathcal{L}(\mathbf{a}^{(L)}, y)$, reverse-mode differentiation computes the gradient with respect to every weight and bias in a single backward pass whose flop cost is proportional to one forward pass. Define the **layer error signal** (pre-activation adjoint) at layer $l$:

$$\boldsymbol{\delta}^{(l)} \triangleq \frac{\partial \mathcal{L}}{\partial \mathbf{z}^{(l)}} \in \mathbb{R}^{d_l}.$$

At the output layer $L$, $\boldsymbol{\delta}^{(L)} = \nabla_{\mathbf{a}^{(L)}} \mathcal{L} \odot \phi_L'(\mathbf{z}^{(L)})$, where $\odot$ denotes elementwise Hadamard multiplication (note that for softmax + cross-entropy or linear + MSE, the combined output adjoint simplifies directly to $\boldsymbol{\delta}^{(L)} = \mathbf{p} - \mathbf{y}$ or $2(\hat{\mathbf{y}} - \mathbf{y})$). For every hidden layer $l = L - 1, \dots, 1$, applying the multivariable chain rule through $\mathbf{z}^{(l+1)} = \mathbf{W}^{(l+1)} \phi_l(\mathbf{z}^{(l)}) + \mathbf{b}^{(l+1)}$ yields the backpropagation recurrence:

$$\begin{aligned}
\boldsymbol{\delta}^{(l)} &= \left(\mathbf{W}^{(l+1)\top} \boldsymbol{\delta}^{(l+1)}\right) \odot \phi_l'\!\left(\mathbf{z}^{(l)}\right), \\
\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{(l)}} &= \boldsymbol{\delta}^{(l)} \left(\mathbf{a}^{(l-1)}\right)^\top, \qquad \frac{\partial \mathcal{L}}{\partial \mathbf{b}^{(l)}} = \boldsymbol{\delta}^{(l)}.
\end{aligned}$$

Unrolling this recurrence across $L - l$ layers exposes the exact mechanism of **vanishing and exploding gradients**:

$$\boldsymbol{\delta}^{(l)} = \left(\prod_{k=l}^{L-1} \operatorname{diag}\!\left(\phi_k'(\mathbf{z}^{(k)})\right) \mathbf{W}^{(k+1)\top}\right) \boldsymbol{\delta}^{(L)}.$$

Suppose a deep sigmoid network has $10$ hidden layers with typical weight spectral scale $\approx 1$ and $\sigma'(z) \le 0.25$. Even at the maximum derivative $0.25$, the gradient norm attenuates by at least $0.25^{10} = 9.54 \times 10^{-7}$ across ten layers! Early layers receive virtually zero learning signal while late layers overfit. Conversely, if typical singular values of $\operatorname{diag}(\phi_k')\mathbf{W}^{(k+1)\top}$ exceed $1$, gradient norms explode exponentially as $r^{L-l}$, causing numerical overflow and unstable SGD jumps.

Variance-preserving initialization controls this product at step $0$. Consider one pre-activation scalar $z_i^{(l)} = \sum_{j=1}^{n_{\mathrm{in}}} W_{ij}^{(l)} a_j^{(l-1)}$ with zero-mean independent weights $W_{ij}^{(l)}$ of variance $\sigma_W^2$ and zero-mean activations of variance $v_{l-1}$ (for linear/tanh near zero, $\phi'(0) = 1$):

$$\operatorname{Var}\!\left(z_i^{(l)}\right) = \sum_{j=1}^{n_{\mathrm{in}}} \operatorname{Var}\!\left(W_{ij}^{(l)}\right)\operatorname{Var}\!\left(a_j^{(l-1)}\right) = n_{\mathrm{in}} \sigma_W^2\, v_{l-1}.$$

Maintaining $\operatorname{Var}(z_i^{(l)}) = v_{l-1}$ forward requires $\sigma_W^2 = 1/n_{\mathrm{in}}$, while preserving backward adjoint variance $\operatorname{Var}(\delta_j^{(l-1)}) = \operatorname{Var}(\delta_i^{(l)})$ requires $\sigma_W^2 = 1/n_{\mathrm{out}}$. Averaging the two constraints gives **Xavier/Glorot initialization**:

$$\sigma_{W,\mathrm{Glorot}}^2 = \frac{2}{n_{\mathrm{in}} + n_{\mathrm{out}}}.$$

For **ReLU** networks, symmetric zero-mean pre-activations are zeroed out half the time, so $\mathbb{E}[a_j^2] = \frac{1}{2}\operatorname{Var}(z_j)$. Compensating for that exact factor of $1/2$ yields **He (Kaiming) initialization**:

$$\sigma_{W,\mathrm{He}}^2 = \frac{2}{n_{\mathrm{in}}}.$$

Residual skip connections ($\mathbf{a}^{(l)} = \mathbf{a}^{(l-1)} + \mathcal{F}(\mathbf{a}^{(l-1)})$) further improve gradient conditioning by adding an identity matrix $\mathbf{I}$ to every layer Jacobian $\frac{\partial \mathbf{a}^{(l)}}{\partial \mathbf{a}^{(l-1)}} = \mathbf{I} + \frac{\partial \mathcal{F}}{\partial \mathbf{a}^{(l-1)}}$, creating an unobstructed gradient highway across dozens of layers.

## Fully worked example

Trace one exact forward and backward pass on a scalar 2-layer ReLU network predicting a synthetic fluorescence yield $y = 4.0$ from input $x = 2.0$. Hidden layer: $w_1 = 0.50$, $b_1 = 0.20$, ReLU activation. Output layer: $w_2 = 1.50$, $b_2 = 0.10$, linear output, squared loss $\mathcal{L} = \frac{1}{2}(\hat{y} - y)^2$. Also compute the He initialization standard deviation for a dense layer with $n_{\mathrm{in}} = 128$ inputs and $n_{\mathrm{out}} = 64$ outputs, and the total parameter count of an MLP with layer widths $16 \to 64 \to 32 \to 1$.

1. **Forward pass:**

$$\begin{aligned}
z^{(1)} &= w_1 x + b_1 = 0.50(2.0) + 0.20 = 1.20, \\
a^{(1)} &= \operatorname{ReLU}(1.20) = 1.20, \\
\hat{y} &= w_2 a^{(1)} + b_2 = 1.50(1.20) + 0.10 = 1.90, \\
\mathcal{L} &= \frac{1}{2}(1.90 - 4.00)^2 = \frac{1}{2}(-2.10)^2 = 2.205.
\end{aligned}$$

2. **Backward pass (chain rule):**

$$\begin{aligned}
\delta^{(2)} &= \frac{\partial \mathcal{L}}{\partial \hat{y}} = \hat{y} - y = 1.90 - 4.00 = -2.10, \\
\frac{\partial \mathcal{L}}{\partial w_2} &= \delta^{(2)} a^{(1)} = (-2.10)(1.20) = -2.52, \qquad \frac{\partial \mathcal{L}}{\partial b_2} = -2.10, \\
\delta^{(1)} &= \left(w_2 \delta^{(2)}\right) \mathbb{I}[z^{(1)} > 0] = (1.50)(-2.10)(1) = -3.15, \\
\frac{\partial \mathcal{L}}{\partial w_1} &= \delta^{(1)} x = (-3.15)(2.0) = -6.30, \qquad \frac{\partial \mathcal{L}}{\partial b_1} = -3.15.
\end{aligned}$$

With learning rate $\eta = 0.05$, the updated first-layer weight moves to $w_1^{\mathrm{new}} = 0.50 - 0.05(-6.30) = 0.815$, reducing loss directly. Notice what would happen if $z^{(1)} = -0.20 < 0$: $\mathbb{I}[z^{(1)} > 0] = 0$, killing $\delta^{(1)}$, $\partial \mathcal{L}/\partial w_1$, and $\partial \mathcal{L}/\partial b_1$ to exact zero!
3. **He initialization std ($n_{\mathrm{in}} = 128$):** $\sigma_{\mathrm{He}} = \sqrt{2 / 128} = \sqrt{1/64} = 0.125$. (By contrast, Glorot std for $128 \to 64$ is $\sqrt{2 / (128 + 64)} = \sqrt{2 / 192} = 0.1021$.)
4. **Parameter count for $16 \to 64 \to 32 \to 1$:** $(16 + 1)\times 64 + (64 + 1)\times 32 + (32 + 1)\times 1 = 1088 + 2080 + 33 = 3201$ trainable parameters.

## Regimes and model breakdown

Feedforward neural networks shine when sample size is moderate to large ($n \gtrsim 10^3$–$10^6$) and domain signals involve dense nonlinear interactions without an obvious low-order analytical basis. On tiny wet-lab datasets ($n = 20$–$150$ plates), overparameterized MLPs easily memorize training plates while providing unreliable epistemic uncertainty outside the training convex hull—precisely where Gaussian processes (Lesson 9) or regularized physics-informed surrogates outperform vanilla MLPs. Furthermore, neural loss surfaces are non-convex; gradient clipping, weight decay, normalization layers (LayerNorm/BatchNorm), and multi-seed ensembles are needed to stabilize training and guard against bad local optima. All exercises here are synthetic and formative only.
