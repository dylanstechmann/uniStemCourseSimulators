# Cumulative Synthesis: Coupled Surrogate-Calibration-Acquisition-Budget Chains

## Learning aims

Autonomous experimentation pipelines are coupled mathematical chains, not independent software widgets. A small bias in feature preprocessing propagates into an underestimated validation RMSE; an underestimated GP observation noise $\sigma_n^2$ shrinks posterior variance $\sigma_*^2$, distorting both UCB and Expected Improvement; and a miscalibrated probability head corrupts downstream Bayes-optimal thresholds and economic stopping budgets. This synthesis module couples every major quantitative link of the course into one unified sensitivity calculation, derives analytical Jacobians of Expected Improvement and stopping ratios with respect to surrogate parameters, and formalizes structural non-identifiability across the full DBTL chain.

## One coupled chain from features to experimental stopping

Consider an end-to-end synthetic DBTL assay iteration linking raw covariates $\mathbf{x}$ to an experimental run/stop decision:

1. **Representation and split hygiene:** Non-leaky group-aware preprocessing maps $\mathbf{x}$ into invariant descriptors and estimates grouped out-of-sample error $\mathrm{RMSE}_{\mathrm{val}}$ alongside shift drop $\Delta F_1$.
2. **Probabilistic surrogate:** A Gaussian process (or calibrated ensemble) converts historical data $\mathcal{D}_t$ into posterior mean $\mu(\mathbf{x}_*)$ and epistemic variance $\sigma_*^2 = k_{**} - \mathbf{k}_*^\top(\mathbf{K} + \sigma_n^2 \mathbf{I})^{-1}\mathbf{k}_* > 0$.
3. **Calibration verification:** Held-out reliability bins verify $\mathrm{ECE} \le \epsilon_{\max}$ so predicted probabilities and credible intervals match empirical hit frequencies before any cost-sensitive decision is evaluated.
4. **Acquisition evaluation:** $\alpha_{\mathrm{UCB}} = \mu + \kappa \sigma_*$ and $\mathrm{EI} = (\mu - y^+)\Phi(z) + \sigma_* \phi(z)$ rank candidate conditions across unexplored regions.
5. **Stopping budget:** $\mathrm{BCR}_{\mathrm{stop}} = V_0\,\mathrm{EI}/c_{\mathrm{assay}}$ decides whether marginal expected experimental gain justifies spending the next assay round cost $c_{\mathrm{assay}}$.

Each stage feeds the next nonlinearly. Importantly, passing an upstream accuracy screen ($\mathrm{RMSE}_{\mathrm{val}} \le 1.25$) never guarantees downstream calibration or positive stopping utility—as rehearsal candidate `R_ML_2` demonstrated by passing RMSE ($1.00$) while failing BCR ($0.035$), ECE ($0.080$), and shift ($\Delta F_1 = 0.150$).

## Derivation: exact sensitivity derivatives of EI and the stopping boundary

How sensitive is the economic stopping ratio $\mathrm{BCR}_{\mathrm{stop}} = \frac{V_0}{c_{\mathrm{assay}}}\,\mathrm{EI}(\mu, \sigma_*, y^+)$ to errors in the surrogate's predicted mean $\mu$ or epistemic standard deviation $\sigma_*$? Differentiate $\mathrm{EI} = (\mu - y^+)\Phi(z) + \sigma_* \phi(z)$ using $z = (\mu - y^+)/\sigma_*$, $\Phi'(z) = \phi(z)$, and $\phi'(z) = -z\phi(z)$:

$$\begin{aligned}
\frac{\partial \mathrm{EI}}{\partial \mu} &= \Phi(z) + (\mu - y^+)\phi(z)\frac{1}{\sigma_*} + \sigma_*(-z\phi(z))\frac{1}{\sigma_*} \\
&= \Phi(z) + z\phi(z) - z\phi(z) = \Phi(z), \\[6pt]
\frac{\partial \mathrm{EI}}{\partial \sigma_*} &= (\mu - y^+)\phi(z)\!\left(-\frac{z}{\sigma_*}\right) + \phi(z) + \sigma_*(-z\phi(z))\!\left(-\frac{z}{\sigma_*}\right) \\
&= -z^2\phi(z) + \phi(z) + z^2\phi(z) = \phi(z).
\end{aligned}$$

The cross-terms cancel identically, yielding an extraordinarily clean first-order perturbation law for Expected Improvement and the stopping ratio:

$$\begin{aligned}
\delta\mathrm{EI} &\approx \Phi(z)\,\delta\mu + \phi(z)\,\delta\sigma_*, \\
\frac{\delta \mathrm{BCR}_{\mathrm{stop}}}{\mathrm{BCR}_{\mathrm{stop}}} &\approx \frac{\delta V_0}{V_0} - \frac{\delta c_{\mathrm{assay}}}{c_{\mathrm{assay}}} + \frac{\Phi(z)\,\delta\mu + \phi(z)\,\delta\sigma_*}{\mathrm{EI}}.
\end{aligned}$$

Inspecting the sign and magnitude of $\Phi(z)$ and $\phi(z)$ reveals two sharply different regimes:
- **Exploitation regime ($z \gg 1$):** $\Phi(z) \to 1$ and $\phi(z) \to 0$, so EI tracks errors in the posterior mean $\delta\mu$ almost one-to-one while becoming insensitive to small errors in $\sigma_*$.
- **Boundary/exploration regime ($z \approx 0$):** $\Phi(0) = 0.500$ and $\phi(0) = 0.3989$, so a $+0.10$ unit error in $\sigma_*$ shifts EI nearly as much as a $+0.08$ unit error in $\mu$! Consequently, an uncalibrated GP that overestimates $\sigma_*$ by $20\%$ near $z \approx 0$ inflates $\mathrm{BCR}_{\mathrm{stop}}$ by roughly $20\%$, keeping an expensive campaign running past its true economic stopping point.

Furthermore, observe the **structural non-identifiability** inside $\mathrm{BCR}_{\mathrm{stop}} = \frac{V_0\,\mathrm{EI}}{c_{\mathrm{assay}}}$: doubling $V_0$ and halving $\mathrm{EI}$ (or doubling both $V_0$ and $c_{\mathrm{assay}}$) leaves $\mathrm{BCR}_{\mathrm{stop}}$ invariant! Likewise, inside the GP posterior variance $\sigma_*^2 = \sigma_f^2 - \frac{\sigma_f^4 \exp(-d^2/\ell^2)}{\sigma_f^2 + \sigma_n^2}$, a single held-out residual variance cannot separate shorter lengthscale $\ell$ from larger observation noise $\sigma_n^2$—a degeneracy analyzed quantitatively in Lesson 17.

## Fully worked example

Start from rehearsal candidate `R_ML_1`: $\mu = 10.60$, $y^+ = 10.20$, $\sigma_* = 1.200$, $z = +0.33333$, $\Phi(z) = 0.63056$, $\phi(z) = 0.37738$, $\mathrm{EI} = 0.70508$ units, $V_0 = 6.0$, $c_{\mathrm{assay}} = 4.0$, and baseline $\mathrm{BCR}_{\mathrm{stop}} = 1.05763$. Suppose a calibration audit reveals that the GP was slightly underconfident in its epistemic uncertainty (or alternatively overconfident by $\delta\sigma_* = -0.15$ units, lowering true $\sigma_*$ from $1.200$ to $1.050$ units). Predict the change in $\mathrm{EI}$ and $\mathrm{BCR}_{\mathrm{stop}}$ via the first-order sensitivity derivative, then compare with exact recomputation!

1. **First-order sensitivity prediction ($\delta\mu = 0$, $\delta\sigma_* = -0.15$):**

$$\begin{aligned}
\delta\mathrm{EI}_{\mathrm{lin}} &= \phi(0.33333)\,(-0.15) = 0.37738(-0.15) = -0.05661\ \mathrm{units}, \\
\mathrm{EI}_{\mathrm{lin}} &= 0.70508 - 0.05661 = 0.64847\ \mathrm{units}, \\
\mathrm{BCR}_{\mathrm{lin}} &= \frac{6.0 \times 0.64847}{4.0} = 0.9727 < 1.00.
\end{aligned}$$

2. **Exact nonlinear recomputation at $\sigma_*' = 1.050$:**
   - $z' = (10.60 - 10.20)/1.050 = +0.38095 \implies \Phi(z') = 0.64838$, $\phi(z') = 0.37102$.
   - $\mathrm{EI}' = 0.40(0.64838) + 1.050(0.37102) = 0.25935 + 0.38957 = 0.64892$ units.
   - $\mathrm{BCR}' = 6.0(0.64892)/4.0 = 0.9734 < 1.00$.

The linear derivative predicted the exact EI shift to within $0.00045$ units ($0.07\%$) and immediately revealed that a modest $-0.15$ unit correction in posterior std **flips `R_ML_1` from CONTINUE ($\mathrm{BCR} = 1.058$) to STOP ($\mathrm{BCR} = 0.973$)**! Notice that $\mathrm{RMSE}_{\mathrm{val}}$, $\mathrm{ECE}$, and $\Delta F_1$ did not change at all, yet the coupled decision reversed—illustrating why sensitivity margins are indispensable in any DBTL audit.

## Regimes and model breakdown

Coupled sensitivity budgets establish internal consistency and identify decision-flipping parameters within a fixed parametric model class. They do **not** capture structural misspecification outside the assumed family—such as non-Gaussian heavy-tailed measurement glitches, sudden reagent-lot concept drift, or unmodeled safety/toxicity constraints in real chemical spaces. Reporting both analytical margins and unmodeled failure modes is the hallmark of trustworthy scientific ML. All calculations and scenarios in this course remain strictly synthetic and formative, providing no physical-actuator authorization or clinical decision support.
