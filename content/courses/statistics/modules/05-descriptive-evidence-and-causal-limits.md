# Descriptive differences and inferential limits

A group mean is a summary of the observations in that group. For two groups with sample sizes $n_1$ and $n_0$, define the observed difference as the treatment-group sample mean minus the comparison-group sample mean:

$$
\bar{y}_{\text{treat}} = \frac{1}{n_1}\sum_{i=1}^{n_1} y_{1i}, \qquad \bar{y}_{\text{comp}} = \frac{1}{n_0}\sum_{j=1}^{n_0} y_{0j}, \qquad \hat{\Delta} = \bar{y}_{\text{treat}} - \bar{y}_{\text{comp}}.
$$

The sign depends on this subtraction order, so state the direction before interpreting it. In a synthetic example, if the vehicle group has a sample mean of $10.0\;\mu\text{M}$ and the compound group has a sample mean of $14.0\;\mu\text{M}$, then the observed difference is

$$
\hat{\Delta} = \bar{y}_{\text{compound}} - \bar{y}_{\text{vehicle}} = 14.0\;\mu\text{M} - 10.0\;\mu\text{M} = +4.0\;\mu\text{M}.
$$

The plus sign means the compound group's sample mean is higher. It does not mean every treated replicate is higher than every vehicle replicate.

The difference $\hat{\Delta}$ is descriptive: it summarizes the samples that were observed. A population-level effect $\Delta = \mu_1 - \mu_0$ is an inference beyond those sampled observations. To quantify sampling uncertainty, an analyst needs within-group variation, dependence structure, independent sample sizes, and an analysis model. Even for the simplest two-independent-groups standard error,

$$
\operatorname{SE}(\hat{\Delta}) = \sqrt{\frac{s_1^2}{n_1} + \frac{s_0^2}{n_0}},
$$

two group means without standard deviations ($s_1, s_0$), replicate values, or sample sizes ($n_1, n_0$) cannot recover $\operatorname{SE}(\hat{\Delta})$ or establish whether $\hat{\Delta}$ is statistically distinguishable from sampling variation. A numerical difference can be computed even when its uncertainty cannot be reconstructed from the supplied summary.

Causal language needs design information too. Let $Y(1)$ and $Y(0)$ denote a unit's potential outcomes under treatment ($T = 1$) and control ($T = 0$). Adding and subtracting $E[Y(0) \mid T = 1]$ decomposes the population mean difference into a causal term and a selection-bias term:

$$
\underbrace{E[Y \mid T = 1] - E[Y \mid T = 0]}_{\text{observed association}} = \underbrace{E[Y(1) - Y(0) \mid T = 1]}_{\text{causal effect among treated}} + \underbrace{\Bigl(E[Y(0) \mid T = 1] - E[Y(0) \mid T = 0]\Bigr)}_{\text{baseline selection / confounding bias}}.
$$

If units were randomly assigned to treatment, $T$ is independent of $(Y(0), Y(1))$, so the selection-bias term vanishes in expectation and the between-group comparison can estimate an effect of assignment under assumptions about adherence, missingness, and no interference. If treatment was chosen by participants or assigned according to baseline condition, the selection-bias term can be nonzero and confounding may explain some or all of the observed difference. A table of group averages does not reveal how assignment occurred. Therefore, a defensible interpretation reports the observed contrast and names missing evidence rather than claiming a mechanism or cause.

Use a four-step check when reading a compact data summary: (1) identify the observational or randomized unit; (2) calculate the contrast in the stated direction and preserve its unit; (3) ask whether variability and dependence information are present; and (4) check whether allocation supports the causal wording. For the example above, the supported statement is that the compound group's sample mean is $4.0\;\mu\text{M}$ higher. Without assignment details and replicate-level variability, the summary alone does not establish causation, statistical uncertainty, or the distribution of individual responses. Those conclusions require additional design and data information.

## Plotting replicated measurements

A graph of group summaries is a second representation of the data, not a substitute for the underlying design. Put the manipulated or explanatory quantity on the horizontal axis and the measured outcome on the vertical axis. State both units in the labels. Before plotting a group mean, calculate it from the independent experimental replicates that belong to that group; repeated measurements nested inside one donor do not become independent donors when averaged or graphed.

For the supplied synthetic dose–response example, computing the sample mean at each tested concentration yields three summary coordinates:

$$
\begin{aligned}
x = 0\;\mu\text{M}: &\quad \bar{y}_0 = \frac{4.8 + 5.0 + 5.2}{3} = 5.0\text{ signal units} \implies (0,\; 5), \\
x = 2\;\mu\text{M}: &\quad \bar{y}_2 = \frac{9.8 + 10.0 + 10.2}{3} = 10.0\text{ signal units} \implies (2,\; 10), \\
x = 4\;\mu\text{M}: &\quad \bar{y}_4 = \frac{14.8 + 15.0 + 15.2}{3} = 15.0\text{ signal units} \implies (4,\; 15).
\end{aligned}
$$

The plotted summary coordinates are therefore $(0, 5)$, $(2, 10)$, and $(4, 15)$. A dot plot preserves each condition's location on the stated linear axes. Connecting those points would visually suggest values between tested doses, so a connecting line needs a model-based justification and should not be read as measured data.

The mean-only graph compresses each replicate group to one location. It hides the three individual values, within-group spread, and precision of the estimated means. A fuller report could show all observations, a clearly defined uncertainty interval, or both. The uncertainty display must match the intended quantity (for example, sample standard deviation $s$ for within-group spread or a confidence interval $\bar{y} \pm t^*\,s/\sqrt{n}$ for uncertainty in a mean) and the replication structure. The three mean points alone do not test whether a trend is linear, establish a dose–response mechanism, or quantify sampling uncertainty. A plot supports description; causal interpretation still depends on assignment and other design evidence.
