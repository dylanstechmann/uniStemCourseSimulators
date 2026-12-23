# Experimental design, regression, and reproducibility

Good analysis begins before data collection. The design determines what was randomized, what counts as an independent replicate, which comparisons are supported, and what can be generalized. Regression can describe relationships and account for measured design factors, but it cannot repair a confounded experiment or create independent information that was never collected. Keep the scientific question, assignment mechanism, experimental unit, and analysis model connected from planning through reporting.

## Identify units and sources of variation

The **experimental unit** is the smallest unit independently assigned to a treatment or condition. It may be a person, animal, donor, culture dish, well, or batch, depending on where assignment occurs. An **observational unit** is where a value is recorded, such as a cell, image field, technical replicate, or time point. These can differ. Suppose treatment $i$ is assigned to $n_{\text{animal}}$ independent animals per group and $m_{\text{cell}}$ cells are measured per animal. Writing observation $k$ in animal $j$ of group $i$ as a two-level random-effects model shows why the two replication counts enter the variance of a group mean differently:

$$
\begin{aligned}
Y_{ijk} &= \mu + \tau_i + a_{ij} + \varepsilon_{ijk}, \qquad a_{ij} \sim (0, \sigma_a^2),\quad \varepsilon_{ijk} \sim (0, \sigma_\varepsilon^2), \\
\operatorname{Var}(\bar{Y}_{i\cdot\cdot}) &= \frac{\sigma_a^2}{n_{\text{animal}}} + \frac{\sigma_\varepsilon^2}{n_{\text{animal}}\,m_{\text{cell}}}.
\end{aligned}
$$

If a treatment is assigned to $n_{\text{animal}} = 4$ animals per group and $m_{\text{cell}} = 100$ cells are measured in each animal, the study has $4$ independently assigned animals per group, not $400$ independent animals. Increasing $m_{\text{cell}}$ shrinks only the second term $\sigma_\varepsilon^2 / (n_{\text{animal}}\,m_{\text{cell}})$, describing within-animal variation and refining each animal-level summary while leaving the between-animal variance term $\sigma_a^2 / n_{\text{animal}}$ untouched.

Replication means independently repeating the intervention at the unit relevant to the claim. Technical repeats of the same specimen help reveal instrument or processing variability. Biological or subject-level repeats represent variation across independent entities. Labels alone do not determine independence: separate wells may still share a single treated cell suspension, plate, litter, or processing event. Draw a hierarchy of assignment, sampling, and measurement before choosing an analysis. A multilevel model can represent dependence when the design contains enough independent groups; it cannot convert many subsamples from one assigned unit into many independently randomized units.

## Randomize and block for a reason

Random assignment of experimental units to conditions reduces systematic differences between groups in expectation, including differences from factors that were not measured. It does not guarantee balance in a small sample, and it does not make a nonrandom sample representative of a wider population. Randomize at the level where the intervention is assigned. If a treatment is applied to a whole dish, randomizing individual cells within that dish does not create cell-level treatment replication.

**Blocking** is useful when a known nuisance factor may shift the response, such as processing day, donor, plate, instrument, or starting-size category. Form blocks before treatment outcomes are known, then allocate each treatment within each block. This makes comparisons occur across more similar units and removes between-block variance from the treatment contrast. For example, if samples are measured on four days, distribute both conditions across every day and randomize processing order within day.

Consider what happens if blocking is violated and all controls are measured on day $1$ while every treated sample is measured on day $4$. Let $T_i \in \{0, 1\}$ indicate treatment and $D_{4,i} = \mathbb{I}(\text{day}_i = 4)$ indicate day $4$. Because $T_i = D_{4,i}$ for every unit $i$, the design columns are collinear:

$$
T_i = D_{4,i} \implies \beta_1 T_i + \gamma_4 D_{4,i} = (\beta_1 + \gamma_4)\,T_i.
$$

Treatment and day are algebraically entangled: any pair $(\beta_1 + c,\, \gamma_4 - c)$ yields the exact same fitted values, so adding “day” to a regression cannot separate their effects when the design contains no within-day treatment comparison. Blocking does not guarantee a benefit when the block variable is irrelevant, mishandled, or modeled inconsistently with the allocation.

Randomize processing order as well as treatment allocation when drift, operator learning, temperature, or instrument state could track the order. Blinding can reduce expectation-driven measurement choices. Record the allocation method, unit, blocks, exclusions, and outcome definitions. Randomization, blocking, and blinding address different paths to bias; none substitutes for adequate independent replication or reliable measurement.

## Use regression to represent the design

Regression expresses an expected outcome as a function of predictors. For a continuous response $Y_i$ with a treatment indicator $T_i \in \{0, 1\}$ and $D$ processing-day blocks (using day $1$ as the baseline), a linear model representing the randomized block design is

$$
Y_i = \beta_0 + \beta_1 T_i + \sum_{d=2}^{D} \gamma_d\,\mathbb{I}(\text{day}_i = d) + \varepsilon_i,
$$

corresponding conceptually to $\text{outcome} = \text{baseline} + \text{treatment effect} + \text{day effects} + \text{residual}$. The treatment coefficient $\beta_1$ estimates a conditional mean difference under the model. With randomized treatment allocation within each day, that comparison follows the design; with observational treatment assignment, adjusting for recorded predictors only addresses measured confounders and the model's assumptions. A regression coefficient does not become causal just because several covariates appear on the right-hand side. Unmeasured confounding, selection, measurement error, and a misspecified relationship may remain.

For a grouped or repeated design, the model may need donor, animal, dish, or subject effects, and measurements may need a repeated-measures covariance structure. Another defensible approach in a balanced nested design is to average the $m$ subsamples to one summary per independently assigned unit and analyze those unit-level means:

$$
\bar{Y}_{ij} = \frac{1}{m}\sum_{k=1}^{m} Y_{ijk} = \mu + \tau_i + u_{ij}, \qquad u_{ij} = a_{ij} + \bar{\varepsilon}_{ij}, \qquad \operatorname{Var}(u_{ij}) = \sigma_a^2 + \frac{\sigma_\varepsilon^2}{m}.
$$

Because each $\bar{Y}_{ij}$ belongs to one independently assigned unit, standard unit-level inference respects the true replication structure. The choice between unit-level summaries and a multilevel model depends on the target, design, and assumptions; report it explicitly. Do not use cell count or image count as the sample size when treatment assignment and generalization occur at a higher level.

## Read residuals as diagnostics, not proof

Residuals are observed outcomes minus fitted values from the model at the independent-unit level. For a linear regression with design matrix $X$ containing an intercept, ordinary least squares enforces orthogonality between the residual vector and every column of $X$:

$$
\hat{y}_i = \hat{\beta}_0 + \hat{\beta}_1 T_i + \sum_{d=2}^{D} \hat{\gamma}_d\,\mathbb{I}(\text{day}_i = d), \qquad e_i = y_i - \hat{y}_i, \qquad X^{\top} e = 0 \implies \sum_{i=1}^{N} e_i = 0,\quad \sum_{i=1}^{N} \hat{y}_i e_i = 0.
$$

A residual-versus-fitted plot ($e_i$ against $\hat{y}_i$) can reveal curvature, unequal spread, or influential points; residuals plotted in collection order can reveal drift or serial dependence; and a normal quantile plot can show departures from the normal-error approximation when that assumption is used for small-sample inference. Check whether the conditional mean is represented reasonably, whether spread changes with fitted values, whether observations are independent at the modeled level, and whether a few units dominate the fit. The relevant residuals are those from the analysis model at the level of independent units, not simply from a plot of every cell as if cells were independent.

Residual checks are informative but not a pass/fail certificate. With few independent units, plots have little ability to reveal modest departures. Normality concerns model errors or conditional residuals, not a requirement that every raw variable look normal. A good-looking plot cannot prove randomization, eliminate confounding, or establish that the sample represents the target population. Report meaningful deviations and consider a model or design matched to the data rather than applying a transformation solely to obtain a preferred $p$-value.

## Worked synthetic design

Suppose $24$ independent donor-derived samples are assigned to two conditions across $D = 4$ processing days. Place six samples in each day block, allocate three to each condition at random within every day, and randomize measurement order within each day. If the intervention is assigned to each donor-derived sample, there are $24$ experimental units, and the degrees of freedom for an additive treatment-plus-day model partition cleanly:

$$
\begin{aligned}
N &= 4\text{ days} \times 2\text{ conditions} \times 3\text{ donors} = 24\text{ experimental units}, \\
\mathrm{df}_{\text{total}} &= N - 1 = 23 = \underbrace{1}_{\text{treatment}} + \underbrace{3}_{\text{day blocks}} + \underbrace{19}_{\text{residual}}.
\end{aligned}
$$

Multiple wells, fields, or cells measured from a sample are nested observations. A model with treatment and day terms estimates the comparison while accounting for the block; a donor-level summary is another option for a simple design. Inspect residuals from that unit-level or grouped model. If condition A were run only on the first two days and condition B only on the last two, the treatment indicator would lie in the column span of the day indicators, and a day-adjusted treatment estimate would not be separately identified from the schedule.

This example is synthetic and illustrates a design, not an experimental protocol. Its interpretation still depends on the intended population, sample selection, measurement process, model, missing data, and faithful random allocation. The sample size is the number of independently assigned donor-derived units for this claim, not the number of images or cells.

## Make the work reproducible

Before analysis, record the primary outcome, estimand, independent unit, block structure, sample-size rationale, exclusions, planned contrasts, and treatment of missing observations. Preserve an analysis script that starts from clearly identified data and produces the reported summaries. Track data cleaning, software versions, and deviations from the plan. Share enough methods and metadata for another analyst to understand how records map to experimental units and how results were calculated, while respecting privacy and other governance limits.

Reproducibility is not the same as replication: rerunning code checks computational transparency, while repeating a study with new independent units checks whether evidence recurs. Both depend on a design that exposes the unit, comparison, and assumptions. MIT OpenCourseWare and the open methods papers listed for this lesson are optional, link-only references. No source wording, figure, exercise, or dataset has been copied or adapted.
