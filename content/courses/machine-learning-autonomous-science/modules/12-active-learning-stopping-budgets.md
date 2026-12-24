# Active Learning Batch Selection & Experimental Stopping Budgets

## Learning aims

Real autonomous and semi-autonomous laboratories rarely execute one experiment at a time: liquid handlers dispense 24-, 96-, or 384-well plates in parallel, and multi-furnace materials arrays anneal a batch of $q$ compositions overnight. Selecting the top-$q$ highest individual acquisition scores from a single GP snapshot fails catastrophically because the top $q$ points cluster tightly around the exact same peak, wasting $q - 1$ wells on redundant measurements. This module derives pool-based active learning criteria (entropy, BALD, and determinant/D-optimal batch diversity), sequential greedy kriging-believer / local-penalization batch selection, and quantitative experimental stopping budgets linking expected marginal improvement to assay round cost.

## Sequential versus batch experimental design

In **active learning** (aimed at globally reducing surrogate error across $\mathcal{X}$) versus **Bayesian optimization** (aimed at finding $\arg\max f(\mathbf{x})$), parallel batch construction selects a set $S = \{\mathbf{x}_1, \dots, \mathbf{x}_q\} \subset \mathcal{X}_{\mathrm{pool}}$ of size $q$ before receiving any new outcomes from the current plate.

For Gaussian process models, the **mutual information (information gain)** gained about the latent function $f$ from observing a batch $S$ with noisy covariance submatrix $\mathbf{K}_{SS} + \sigma_n^2 \mathbf{I}_q$ is

$$\mathrm{IG}(S) = I(\mathbf{y}_S;\, f) = \frac{1}{2}\ln\det\!\left(\mathbf{I}_q + \sigma_n^{-2}\mathbf{K}_{SS}\right).$$

This set function is **monotone and submodular**: adding a new point $\mathbf{x}$ to a smaller batch $A$ yields at least as much marginal information gain as adding it to a larger batch $B \supseteq A$. By Nemhauser's theorem on greedy maximization of monotone submodular functions, greedily picking one point at a time conditioned on the **updated posterior covariance** achieves at least $(1 - 1/e) \approx 63.2\%$ of the combinatorially intractable optimal batch information gain!

## Derivation: conditional variance update, kriging believer, BALD, and stopping budgets

A remarkable algebraic fact about Gaussian processes is that **posterior variance does not depend on the observed values $\mathbf{y}$**—only on the selected input locations $\mathbf{X}$! Suppose we pick the first point $\mathbf{x}_1$ of a batch of size $q$ with posterior variance $\sigma_0^2(\mathbf{x}_1) > 0$. Before running the wet-lab plate, we can immediately compute the exact post-observation predictive variance at every remaining candidate $\mathbf{x}$ using the rank-1 Schur complement update:

$$\sigma_1^2(\mathbf{x}) = \sigma_0^2(\mathbf{x}) - \frac{\left(\operatorname{Cov}_0(f(\mathbf{x}), f(\mathbf{x}_1))\right)^2}{\sigma_0^2(\mathbf{x}_1) + \sigma_n^2}.$$

Two immediate consequences govern batch selection:
- If candidate $\mathbf{x}$ is nearly identical to $\mathbf{x}_1$, then $\operatorname{Cov}_0(f(\mathbf{x}), f(\mathbf{x}_1)) \approx \sigma_0^2(\mathbf{x}_1)$, collapsing $\sigma_1^2(\mathbf{x})$ down near the noise-limited floor and automatically repelling the second batch member $\mathbf{x}_2$ toward an unexplored region!
- For **batch Bayesian optimization**, the **Kriging Believer (Constant Liar)** heuristic temporarily plugs the current posterior mean $\tilde{y}_1 = \mu_0(\mathbf{x}_1)$ (a "hallucinated" observation that leaves $\mu$ unchanged while collapsing $\sigma^2$ locally via the exact rank-1 update above) and re-maximizes UCB or EI to select $\mathbf{x}_2, \dots, \mathbf{x}_q$.

For active classification with an ensemble or Monte Carlo dropout posterior of $M$ parameter draws $\{p_m(y \mid \mathbf{x})\}_{m=1}^M$, total predictive uncertainty mixes aleatoric noise with epistemic disagreement. **Bayesian Active Learning by Disagreement (BALD)** isolates pure epistemic information gain as the difference between total predictive entropy and expected conditional entropy:

$$\mathrm{BALD}(\mathbf{x}) = H\!\left(\bar{p}(y \mid \mathbf{x})\right) - \frac{1}{M}\sum_{m=1}^{M} H\!\left(p_m(y \mid \mathbf{x})\right),$$

where $\bar{p} = \frac{1}{M}\sum_m p_m$ and $H(p) = -\sum_c p_c \ln p_c$ (in nats, or $\log_2$ in bits). A noisy ambiguous point where every ensemble member agrees on $(0.5, 0.5)$ has high total entropy ($0.693$ nats) but **zero** BALD score ($0.693 - 0.693 = 0$), saving experimental budget from futile irreducible noise!

Finally, every scientific campaign operates under finite reagent, instrument-hour, and personnel budgets. Running round $t+1$ costs $c_{\mathrm{assay}} > 0$ (in normalized budget units) and delivers a synthetic expected value $V_0 \cdot \max_{\mathbf{x}} \mathrm{EI}_t(\mathbf{x})$, where $V_0 > 0$ is an explicitly declared utility scaling constant converting expected assay-response gain into budget units. Defining the **Expected Net Benefit** and **Stopping Benefit-to-Cost Ratio (BCR)**:

$$\Delta U_t = V_0 \max_{\mathbf{x} \in \mathcal{X}} \mathrm{EI}_t(\mathbf{x}) - c_{\mathrm{assay}}, \qquad \mathrm{BCR}_{\mathrm{stop}} = \frac{V_0 \max_{\mathbf{x} \in \mathcal{X}} \mathrm{EI}_t(\mathbf{x})}{c_{\mathrm{assay}}}.$$

Under the myopic economic stopping rule, the campaign terminates as soon as $\mathrm{BCR}_{\mathrm{stop}} < 1.00$ (equivalently $\Delta U_t < 0$) OR the hard cumulative budget cap $B_{\max}$ is reached ($t \cdot c_{\mathrm{assay}} + c_{\mathrm{assay}} > B_{\max}$).

## Fully worked example

First, apply the rank-1 GP variance update to a 2-point batch selection step: prior to picking $\mathbf{x}_1$, candidate $\mathbf{x}_1$ has $\sigma_0^2(\mathbf{x}_1) = 3.00$, candidate $\mathbf{x}_2$ has $\sigma_0^2(\mathbf{x}_2) = 2.80$, posterior covariance between them is $\operatorname{Cov}_0(f(\mathbf{x}_1), f(\mathbf{x}_2)) = 2.40$, and observation noise variance is $\sigma_n^2 = 0.20$. Second, compute the BALD score (in nats) for a binary ensemble of $M = 2$ models predicting $p_1 = 0.90$ and $p_2 = 0.10$ at query $\mathbf{x}_A$ versus $p_1 = 0.50$ and $p_2 = 0.50$ at query $\mathbf{x}_B$. Third, evaluate a stopping budget where $\max \mathrm{EI} = 0.45$ units, utility scale $V_0 = 8.0$ budget units per yield unit, and assay round cost $c_{\mathrm{assay}} = 4.0$ budget units.

1. **Rank-1 batch variance update at $\mathbf{x}_2$ after selecting $\mathbf{x}_1$:**

$$\sigma_1^2(\mathbf{x}_2) = 2.80 - \frac{2.40^2}{3.00 + 0.20} = 2.80 - \frac{5.76}{3.20} = 2.80 - 1.80 = 1.00, \qquad \sigma_1(\mathbf{x}_2) = 1.00.$$

Observing $\mathbf{x}_1$ slashes $\mathbf{x}_2$'s variance by $64.3\%$ even before the assay finishes, encouraging the batch builder to place its second well elsewhere!
2. **BALD epistemic score comparison:**
   - For $\mathbf{x}_A$ ($p_1 = 0.90, p_2 = 0.10$): mean probability $\bar{p} = 0.50 \implies H(\bar{p}) = \ln 2 = 0.69315$ nats. Individual entropies: $H(0.90) = H(0.10) = -(0.90\ln 0.90 + 0.10\ln 0.10) = 0.32508$ nats. Hence $\mathrm{BALD}(\mathbf{x}_A) = 0.69315 - 0.32508 = 0.36806$ nats (strong epistemic disagreement!).
   - For $\mathbf{x}_B$ ($p_1 = 0.50, p_2 = 0.50$): $H(\bar{p}) = 0.69315$ nats, mean individual entropy $= 0.69315$ nats, so $\mathrm{BALD}(\mathbf{x}_B) = 0.0000$ nats (pure aleatoric ambiguity!).
3. **Experimental stopping decision:**

$$\mathrm{BCR}_{\mathrm{stop}} = \frac{8.0 \times 0.45}{4.0} = \frac{3.60}{4.0} = 0.900 < 1.00, \qquad \Delta U = 3.60 - 4.00 = -0.40\ \text{budget units}.$$

Because $\mathrm{BCR}_{\mathrm{stop}} = 0.900 < 1.00$, the myopic stopping rule recommends **halting** the synthetic campaign rather than spending another plate round whose expected marginal improvement does not cover cost.

## Regimes and model breakdown

Myopic one-step stopping rules ($\mathrm{BCR}_{\mathrm{stop}} < 1$) can terminate prematurely when a multi-step exploration sequence is needed to escape a flat plateau—non-myopic lookahead or a minimum exploration budget floor helps prevent premature stopping. Conversely, batch kriging-believer heuristics can under-explore when the surrogate's lengthscale $\ell$ is overestimated (exaggerating correlation and suppressing truly informative nearby candidates) or over-select noisy outliers if $\sigma_n^2$ is underestimated. Remember also that utility conversion $V_0$ is an explicitly assumed synthetic economic scale, not an objective physical law; sensitivity analysis across plausible $V_0$ and $c_{\mathrm{assay}}$ ranges is mandatory (Lesson 15). All batch schedules and stopping budgets in this package are synthetic educational simulations and do not authorize automated liquid-handler execution or physical lab scheduling.
