# Convolutional Feature Maps & Semantic Segmentation Metrics (IoU/Dice) for Microscopy

## Learning aims

Automated fluorescence and brightfield microscopy generates megapixel image fields in which biological phenotypes—nuclei counts, organelle morphology, confluence area, and colony boundaries—must be extracted automatically without flattening pixels into unstructured vectors. Flattening a $256 \times 256$ grayscale tile into a dense layer with $256$ hidden units requires over $16.7$ million weights in the first layer alone and destroys 2D spatial locality and translation equivariance. This module derives 2D discrete convolution output geometry, parameter sharing and receptive-field growth across stacked layers, and pixel-level semantic segmentation metrics (Intersection over Union and Dice-Sørensen coefficient) alongside their exact algebraic conversion and class-imbalance behavior.

## Spatial convolution, parameter sharing, and receptive fields

A 2D convolutional layer applies $C_{\mathrm{out}}$ learned spatial filters of size $K \times K$ across $C_{\mathrm{in}}$ input channels (e.g., DAPI nuclear stain, GFP reporter, and phase contrast give $C_{\mathrm{in}} = 3$). For a square input feature map of spatial size $H_{\mathrm{in}} \times W_{\mathrm{in}}$, kernel size $K$, zero-padding $P$ on each side, stride $S$, and dilation factor $D \ge 1$, the effective kernel span is $K_{\mathrm{eff}} = D(K - 1) + 1$, and the output spatial dimensions are

$$H_{\mathrm{out}} = \left\lfloor \frac{H_{\mathrm{in}} + 2P - D(K - 1) - 1}{S} \right\rfloor + 1, \qquad W_{\mathrm{out}} = \left\lfloor \frac{W_{\mathrm{in}} + 2P - D(K - 1) - 1}{S} \right\rfloor + 1.$$

For standard undilated convolution ($D = 1$), this simplifies to $H_{\mathrm{out}} = \lfloor (H_{\mathrm{in}} + 2P - K)/S \rfloor + 1$. Each of the $C_{\mathrm{out}}$ filters spans all $C_{\mathrm{in}}$ input channels plus one scalar bias term, giving a total parameter count completely independent of image resolution:

$$N_{\mathrm{params}} = C_{\mathrm{out}} \left(C_{\mathrm{in}} K^2 + 1\right).$$

Parameter sharing enforces **translation equivariance**: shifting a cell nucleus by $(\Delta x, \Delta y)$ in the input microscope tile shifts its corresponding activation peak in the feature map by $(\Delta x / S, \Delta y / S)$ (up to boundary effects). Stacking multiple small kernels expands the **receptive field** (the input patch influencing one output activation) while using far fewer parameters and adding extra nonlinearities compared with one huge kernel. For a sequence of layers $l = 1, \dots, L$ with kernel sizes $K_l$ and strides $S_l$ (starting with $r_0 = 1$ and cumulative stride $j_0 = 1$), the exact receptive field obeys the linear recurrence:

$$r_l = r_{l-1} + (K_l - 1)\, j_{l-1}, \qquad j_l = j_{l-1} \cdot S_l.$$

In particular, two consecutive stride-1 $3 \times 3$ convolutions have receptive field $r_2 = 1 + 2(1) + 2(1) = 5$ (matching a single $5 \times 5$ kernel), yet use only $2 \times 9 C^2 = 18 C^2$ weights instead of $25 C^2$—a $28\%$ parameter savings plus an extra ReLU nonlinearity!

## Derivation: semantic segmentation overlap metrics (IoU, Dice) and soft Dice loss

In microscopy cell segmentation, an encoder-decoder architecture (such as a U-Net with skip connections combining fine spatial boundary features from early layers with coarse semantic context from deep layers) classifies every pixel $(u, v)$ as foreground (cell/nucleus, $y_{uv} = 1$) or background ($y_{uv} = 0$). Because foreground cells may occupy only $5\%$ of a sparse field of view, raw pixel accuracy is heavily inflated by true-negative background pixels ($95\%$ accuracy from predicting all-background!).

Semantic segmentation therefore relies on foreground overlap sets. Let $A$ be the set of predicted foreground pixels and $B$ be the set of ground-truth foreground pixels, with pixel counts $\mathrm{TP} = |A \cap B|$, $\mathrm{FP} = |A \setminus B|$, and $\mathrm{FN} = |B \setminus A|$. The **Intersection over Union (IoU / Jaccard index)** and **Dice-Sørensen coefficient (F1 overlap)** are defined as

$$\begin{aligned}
\mathrm{IoU}\ (J) &= \frac{|A \cap B|}{|A \cup B|} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FP} + \mathrm{FN}}, \\
\mathrm{Dice}\ (D) &= \frac{2|A \cap B|}{|A| + |B|} = \frac{2\,\mathrm{TP}}{2\,\mathrm{TP} + \mathrm{FP} + \mathrm{FN}}.
\end{aligned}$$

Notice that $|A| + |B| = |A \cup B| + |A \cap B|$. Dividing numerator and denominator of Dice by $|A \cup B|$ yields the exact bidirectional rational conversions between Dice and IoU:

$$D = \frac{2\,|A \cap B| / |A \cup B|}{1 + |A \cap B| / |A \cup B|} = \frac{2J}{1 + J}, \qquad J = \frac{D}{2 - D}.$$

Because $0 \le J \le 1$, it follows immediately that $J \le D$ everywhere, with equality only at $J = 0$ and $J = 1$. Moreover, $D$ is strictly more forgiving of small boundary mismatches than $J$: an IoU of $0.50$ corresponds to a Dice score of $2(0.50)/1.50 = 0.6667$, and an IoU of $0.80$ corresponds to a Dice score of $1.60 / 1.80 = 0.8889$.

To train a segmentation network directly for high overlap under severe foreground scarcity, binary indicator masks are replaced with continuous pixel probabilities $\hat{p}_i \in (0, 1)$ to form the differentiable **soft Dice loss** with small numerical stabilizer $\epsilon > 0$:

$$\mathcal{L}_{\mathrm{Dice}} = 1 - \frac{2 \sum_{i} \hat{p}_i y_i + \epsilon}{\sum_{i} \hat{p}_i + \sum_{i} y_i + \epsilon}.$$

Wait: a subtle pitfall in cell phenotyping is that **semantic segmentation** merges touching cells into one foreground blob! Two adjacent nuclei fused by a 1-pixel bridge can achieve pixel IoU $> 0.96$ while undercounting cells by $50\%$. Distinguishing individual touching cells requires **instance segmentation** (predicting instance boundaries, distance transforms, or object masks) and object-level Average Precision across IoU matching thresholds (e.g., $\mathrm{AP}_{50}$ or $\mathrm{AP}_{75}$).

## Fully worked example

A synthetic fluorescence microscopy pipeline processes a $64 \times 64$ input image with $C_{\mathrm{in}} = 3$ channels through:
- Layer 1: $C_{\mathrm{out}} = 16$ filters, $K_1 = 3$, $P_1 = 1$, $S_1 = 1$.
- Layer 2: $2 \times 2$ max pooling ($K_2 = 2$, $P_2 = 0$, $S_2 = 2$).
- Layer 3: $C_{\mathrm{out}} = 32$ filters, $K_3 = 3$, $P_3 = 0$, $S_3 = 1$.

Additionally, on a synthetic cell mask tile of $10{,}000$ pixels, a segmentation network yields $\mathrm{TP} = 720$, $\mathrm{FP} = 180$, $\mathrm{FN} = 100$, and $\mathrm{TN} = 9{,}000$ pixels (scale $0.50\ \mu\mathrm{m}$ per pixel).

1. **Output spatial dimensions and Layer-1 parameters:**
   - After Layer 1: $H_1 = \lfloor (64 + 2(1) - 3)/1 \rfloor + 1 = 64$, so output is $64 \times 64 \times 16$. Layer-1 parameters: $16 \times (3 \times 3^2 + 1) = 16 \times 28 = 448$.
   - After Layer 2 ($2 \times 2$ pool, $S_2 = 2$): $H_2 = \lfloor (64 - 2)/2 \rfloor + 1 = 32$, so output is $32 \times 32 \times 16$.
   - After Layer 3 ($K_3 = 3, P_3 = 0, S_3 = 1$): $H_3 = \lfloor (32 + 0 - 3)/1 \rfloor + 1 = 30$, so output is $30 \times 30 \times 32$. Layer-3 parameters: $32 \times (16 \times 9 + 1) = 32 \times 145 = 4{,}640$.
2. **Receptive field at Layer 3:**
   - Start: $r_0 = 1, j_0 = 1$.
   - After Layer 1 ($K_1 = 3, S_1 = 1$): $r_1 = 1 + 2(1) = 3$, $j_1 = 1$.
   - After Layer 2 ($K_2 = 2, S_2 = 2$): $r_2 = 3 + 1(1) = 4$, $j_2 = 2$.
   - After Layer 3 ($K_3 = 3, S_3 = 1$): $r_3 = 4 + 2(2) = 8$, $j_3 = 2$.
   Each Layer-3 activation aggregates an $8 \times 8$ pixel patch ($4.0\ \mu\mathrm{m} \times 4.0\ \mu\mathrm{m}$ at $0.50\ \mu\mathrm{m}$/pixel).
3. **Segmentation IoU, Dice, and physical area:**

$$\begin{aligned}
\mathrm{IoU} &= \frac{720}{720 + 180 + 100} = \frac{720}{1000} = 0.7200, \\
\mathrm{Dice} &= \frac{2(720)}{2(720) + 180 + 100} = \frac{1440}{1720} = 0.83721.
\end{aligned}$$

Cross-checking the algebraic conversion: $\frac{2(0.72)}{1 + 0.72} = \frac{1.44}{1.72} = 0.83721$, exact agreement! Note that pixel accuracy is $(720 + 9000)/10000 = 97.2\%$, completely masking the $28\%$ union mismatch captured by IoU.

## Regimes and model breakdown

Standard 2D CNNs assume uniform pixel calibration across tiles, stationary illumination/staining statistics, and local spatial patterns smaller than the final receptive field. They degrade rapidly under microscope objective changes (scale shift), exposure/photobleaching drift, out-of-focus planes, or crowded overlapping nuclei where semantic IoU hides cell-merging errors. Importantly, segmentation models trained on one cell line or staining protocol must be validated on held-out plates and biological replicates rather than randomly split crops from the same slide (which leaks background and illumination artifacts; Lesson 13). All microscopy tiles and metrics here are synthetic teaching constructs and never represent clinical pathology diagnostics.
