# Decoupling stiffness from ligand density and mobility: redesigning the experiment

The package's case describes a stiff hydrogel that increases a differentiation marker. Stiffness was raised by adding crosslinker, and the crosslinker also reduced the mobility of the adhesive ligand. The result is the classic confounded experiment: more crosslinker means a stiffer gel and a less mobile ligand at the same time, so a rise in the marker could be due to either. This lesson quantifies how much a confounded design costs, shows how to measure the quantity that was not controlled (ligand mobility, by photobleaching recovery), proposes a crossed design that separates the factors, and counts the independent units that such a design really has. All values are synthetic and the plan is a way of reasoning, not a protocol.

## Learning objectives

By the end of this lesson, you should be able to:

1. Quantify the loss of precision caused by two correlated explanatory variables.
2. Compute a diffusion coefficient from a photobleaching recovery time and use it to characterize ligand mobility.
3. Plan a crossed design and its replication, with the gel as the independent unit.

## What a confounded design costs

Consider regressing a marker response $y$ on two standardized predictors $x_1$ (log stiffness) and $x_2$ (ligand mobility) with sample correlation $r$:

$$
y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \epsilon, \qquad \frac{1}{n} X^\top X = \begin{pmatrix} 1 & r \\ r & 1 \end{pmatrix}.
$$

Inverting the Gram matrix gives the sampling covariance of the ordinary least-squares slopes $\hat{\boldsymbol{\beta}} = (\hat{\beta}_1, \hat{\beta}_2)^\top$:

$$
\mathrm{Cov}(\hat{\boldsymbol{\beta}}) = \frac{\sigma_\epsilon^2}{n(1 - r^2)}\begin{pmatrix} 1 & -r \\ -r & 1 \end{pmatrix} \implies \mathrm{VIF} = \frac{1}{1 - r^2}, \qquad \frac{\mathrm{SE}(\hat{\beta}_j)}{\mathrm{SE}_{\perp}(\hat{\beta}_j)} = \sqrt{\mathrm{VIF}} = \frac{1}{\sqrt{1 - r^2}}.
$$

Here $\mathrm{VIF}$ is the **variance inflation factor** relative to an orthogonal (uncorrelated, $r = 0$) design. Suppose stiffness and ligand mobility co-vary across formulations with correlation $r = 0.95$:

$$
\mathrm{VIF} = \frac{1}{1 - 0.95^2} = \frac{1}{0.0975} = 10.26, \qquad \sqrt{\mathrm{VIF}} = \sqrt{10.26} = 3.20.
$$

Each effect estimate has a standard error $\mathbf{3.20\text{ times}}$ larger than in an orthogonal design, requiring roughly $10$ times as many independent gels to match the same precision. As $r \to 1$, $\mathrm{VIF} \to \infty$ (the matrix $X^\top X$ becomes singular): the two predictors are completely collinear, and the data show only that the marker rises with crosslinker. Varying the factors independently ($r = 0$) restores $\mathrm{VIF} = 1$.

## Measuring the quantity that was not controlled: ligand mobility

Lateral mobility of a tethered ligand can be quantified by **fluorescence recovery after photobleaching (FRAP)**. A focused laser bleaches fluorophores inside a circular spot of radius $w$; unbleached molecules then enter the bleached zone by two-dimensional Fickian diffusion,

$$
\frac{\partial c}{\partial t} = D\,\nabla^2 c,
$$

yielding the Axelrod–Soumpasis half-recovery relation for a uniform circular bleach profile of radius $w$ and half-recovery time $t_{1/2}$:

$$
D \approx \frac{0.224\,w^2}{t_{1/2}}.
$$

**Synthetic example:** with bleach radius $w = 5\;\mu\mathrm{m}$, a lightly crosslinked gel recovers with $t_{1/2} = 12\;\mathrm{s}$, whereas a heavily crosslinked gel recovers with $t_{1/2} = 30\;\mathrm{s}$:

$$
D_{\mathrm{light}} = \frac{0.224 \times 5^2}{12} = 0.467\;\mu\mathrm{m}^2/\mathrm{s}, \qquad D_{\mathrm{heavy}} = \frac{0.224 \times 5^2}{30} = 0.187\;\mu\mathrm{m}^2/\mathrm{s}, \qquad \frac{D_{\mathrm{light}}}{D_{\mathrm{heavy}}} = \frac{30}{12} = 2.5.
$$

Mobility therefore differs by a factor of $\mathbf{2.5}$ between formulations, so $D$ must be measured and reported for each gel alongside $G'(\omega)$ and $G''(\omega)$ at culture conditions (see the rheology lesson) and verified surface ligand density.

## A crossed design

The redesigned experiment varies the factors independently so $r = 0$ ($\mathrm{VIF} = 1$). It crosses three logarithmically spaced stiffness levels (for example $1$, $10$, and $100\;\mathrm{kPa}$, adjusted without altering ligand density or mobility by decoupling polymer backbone chemistry from crosslink presentation) with two verified ligand densities (low and high), plus a non-adhesive surface control and a scrambled-peptide control. With $3$ independent gels per stiffness–ligand cell across $3 \times 2 = 6$ combinations, there are $6 \times 3 = 18$ independent gels. Imaging $m = 20$ cells per gel yields $18 \times 20 = 360$ cell observations, yet only $18$ independent experimental units; inference must therefore operate on gel-level summaries or an explicit nested hierarchical model.

## The unit of analysis, with numbers

Let $\sigma_{\mathrm{gel}}$ be the standard deviation between independent gels and $\sigma_{\mathrm{cell}}$ be the standard deviation between cells within a gel. For $m$ cells averaged on each gel and $n_g$ gels per arm in a two-arm comparison, the gel-mean standard deviation $\sigma_{\bar{g}}$, the correct gel-level standard error $\mathrm{SE}_{\mathrm{gel}}$, and the invalid naive cell-level standard error $\mathrm{SE}_{\mathrm{naive}}$ (which treats all $n_g m$ cells as independent) are

$$
\sigma_{\bar{g}} = \sqrt{\sigma_{\mathrm{gel}}^2 + \frac{\sigma_{\mathrm{cell}}^2}{m}}, \qquad \mathrm{SE}_{\mathrm{gel}} = \sigma_{\bar{g}}\sqrt{\frac{2}{n_g}}, \qquad \mathrm{SE}_{\mathrm{naive}} = \sqrt{\sigma_{\mathrm{gel}}^2 + \sigma_{\mathrm{cell}}^2}\sqrt{\frac{2}{n_g m}}.
$$

For synthetic parameters $\sigma_{\mathrm{gel}} = 6$ points, $\sigma_{\mathrm{cell}} = 15$ points, $m = 20$ cells/gel, and $n_g = 9$ gels per arm ($180$ cells per arm):

$$
\begin{aligned}
\sigma_{\bar{g}} &= \sqrt{6^2 + \frac{15^2}{20}} = 6.87\;\text{points}, & \mathrm{SE}_{\mathrm{gel}} &= 6.87\sqrt{\frac{2}{9}} = 3.24\;\text{points}, \\
\sigma_{\mathrm{tot}} &= \sqrt{6^2 + 15^2} = 16.16\;\text{points}, & \mathrm{SE}_{\mathrm{naive}} &= 16.16\sqrt{\frac{2}{180}} = 1.70\;\text{points}.
\end{aligned}
$$

Treating the $180$ cells per arm as independent underestimates the true standard error by a factor of $3.24 / 1.70 = 1.90$. Because $\lim_{m \to \infty} \mathrm{SE}_{\mathrm{gel}} = \sigma_{\mathrm{gel}}\sqrt{2/n_g} = 2.83$ points, measuring more cells per gel cannot eliminate between-gel variation; increasing the number of independent gels $n_g$ is what improves precision.

## Common mistakes

- Raising stiffness by crosslinker concentration alone and attributing the biological outcome to stiffness.
- Reporting gel stiffness without measuring ligand density and FRAP mobility on the same formulations.
- Analyzing individual cells as independent replicates when gels are the experimental units.
- Imaging more cells per gel instead of preparing more independent gels.
- Omitting non-adhesive and scrambled-ligand specificity controls.
- Spacing stiffness values linearly across a multi-decade range.

## Worked example

**Problem.** Two explanatory variables are correlated with $r = 0.9$. Gels have a between-gel standard deviation of $\sigma_{\mathrm{gel}} = 5$ and a within-gel cell standard deviation of $\sigma_{\mathrm{cell}} = 12$, with $m = 15$ cells per gel and $n_g = 6$ gels per arm ($90$ cells per arm). Find the $\mathrm{VIF}$, the standard error of a difference between arms using gel means versus naively using cells, and the diffusion coefficient for a circular bleach spot of radius $w = 4\;\mu\mathrm{m}$ with $t_{1/2} = 20\;\mathrm{s}$.

**Step 1: variance inflation factor.**

$$
\mathrm{VIF} = \frac{1}{1 - 0.9^2} = \frac{1}{0.19} = 5.26.
$$

**Step 2: gel-level standard error.**

$$
\sigma_{\bar{g}} = \sqrt{5^2 + \frac{12^2}{15}} = 5.88, \qquad \mathrm{SE}_{\mathrm{gel}} = 5.88\sqrt{\frac{2}{6}} = 3.40.
$$

**Step 3: naive cell-level standard error.**

$$
\sigma_{\mathrm{tot}} = \sqrt{5^2 + 12^2} = 13.00, \qquad \mathrm{SE}_{\mathrm{naive}} = 13.00\sqrt{\frac{2}{90}} = 1.94,
$$

which is $3.40 / 1.94 = 1.75$ times too small.

**Step 4: ligand mobility.**

$$
D = \frac{0.224 \times 4^2}{20} = 0.179\;\mu\mathrm{m}^2/\mathrm{s}.
$$

## Limits of this lesson

All numbers are synthetic. The variance inflation factor is the large-sample result for two predictors in a linear model; real gels differ in more than two properties, and orthogonal control of stiffness, ligand density and mobility is hard to achieve chemically. The recovery formula assumes free diffusion in a circular spot. The design is an outline of how to reason, not a protocol.
