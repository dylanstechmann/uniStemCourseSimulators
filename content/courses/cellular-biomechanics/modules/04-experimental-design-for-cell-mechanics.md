# Experimental design for cell mechanics

Mechanobiology experiments often change a material property while cells also respond to ligand presentation, geometry, preparation batch, and their own state. A design must make those variables distinguishable. Crossing factors, measuring what cells actually experience, and defining the independent experimental unit before collecting observations turn a comparison into an interpretable test.

## Cross factors to separate their effects

Suppose the question is whether cell response changes with substrate stiffness, ligand density, or their combination. A 2×2 factorial design uses both low and high levels of each factor ($i \in \{\mathrm{Soft}, \mathrm{Stiff}\}$, $j \in \{\mathrm{Low}, \mathrm{High}\}$), with all four combinations represented:

| Stiffness | Low ligand density | High ligand density |
| --- | ---: | ---: |
| Soft | 10 | 14 |
| Stiff | 16 | 28 |

Let $\bar{y}_{ij}$ denote the mean response in stiffness level $i$ and ligand level $j$ (synthetic values in arbitrary units: $\bar{y}_{\mathrm{SL}} = 10$, $\bar{y}_{\mathrm{SH}} = 14$, $\bar{y}_{\mathrm{TL}} = 16$, $\bar{y}_{\mathrm{TH}} = 28$). In a two-factor linear model with main effects and interaction,

$$
\mathbb{E}[Y_{ij}] = \mu + \alpha_i + \beta_j + (\alpha\beta)_{ij},
$$

the two marginal main contrasts and the difference-of-differences **interaction** contrast are

$$
\begin{aligned}
\Delta_E &= \frac{\bar{y}_{\mathrm{TL}} + \bar{y}_{\mathrm{TH}}}{2} - \frac{\bar{y}_{\mathrm{SL}} + \bar{y}_{\mathrm{SH}}}{2} = \frac{16 + 28}{2} - \frac{10 + 14}{2} = 22 - 12 = 10, \\
\Delta_L &= \frac{\bar{y}_{\mathrm{SH}} + \bar{y}_{\mathrm{TH}}}{2} - \frac{\bar{y}_{\mathrm{SL}} + \bar{y}_{\mathrm{TL}}}{2} = \frac{14 + 28}{2} - \frac{10 + 16}{2} = 21 - 13 = 8, \\
\Delta_{E \times L} &= (\bar{y}_{\mathrm{TH}} - \bar{y}_{\mathrm{SH}}) - (\bar{y}_{\mathrm{TL}} - \bar{y}_{\mathrm{SL}}) = (28 - 14) - (16 - 10) = 14 - 6 = 8.
\end{aligned}
$$

A nonzero interaction ($\Delta_{E \times L} = 8$) means the observed stiffness contrast depends on ligand density in this example ($6$ units at low ligand density versus $14$ units at high ligand density); it is not a claim that the same values apply to a real cell system.

If stiffness and ligand density always change together (observing only the diagonal cells $\bar{y}_{\mathrm{SL}}$ and $\bar{y}_{\mathrm{TH}}$), their difference $\bar{y}_{\mathrm{TH}} - \bar{y}_{\mathrm{SL}} = 18$ conflates both main effects and the interaction, so the separate effects cannot be estimated from those observations alone. A crossed design prevents one factor from standing in for the other, although it does not automatically control every material property. Hydrogels can also differ in ligand coupling, swelling, pore structure, topography, and viscoelastic relaxation. Measure and report the material properties relevant to the cell-facing surface, and check whether the method used to change stiffness also changes ligand availability or mobility.

## Define assignment and replication

The **experimental unit** is the independently prepared unit that receives a condition. If stiffness and ligand density are assigned to independently fabricated gels or dishes, those gels or dishes provide the **independent replication**. Cells measured within a gel share its material preparation and environment. They provide subsamples that describe within-gel heterogeneity, but counting each cell as an independent replicate exaggerates the amount of independent evidence.

Formally, for cell $c \in \{1, \dots, m\}$ nested inside gel $g \in \{1, \dots, n_g\}$ in condition $k$, write a hierarchical variance-component model:

$$
Y_{kgc} = \mu_k + b_{kg} + \epsilon_{kgc}, \qquad \mathrm{Var}(b_{kg}) = \sigma_{\mathrm{gel}}^2, \qquad \mathrm{Var}(\epsilon_{kgc}) = \sigma_{\mathrm{cell}}^2,
$$

where $b_{kg}$ is the gel-level random effect and $\epsilon_{kgc}$ is within-gel cell-to-cell variation. Averaging the $m$ cells on each gel and then averaging across $n_g$ independent gels yields the true variance of the condition mean $\bar{Y}_k$:

$$
\mathrm{Var}(\bar{Y}_{kg\cdot}) = \sigma_{\mathrm{gel}}^2 + \frac{\sigma_{\mathrm{cell}}^2}{m}, \qquad \mathrm{Var}(\bar{Y}_k) = \frac{\sigma_{\mathrm{gel}}^2}{n_g} + \frac{\sigma_{\mathrm{cell}}^2}{n_g m} = \frac{\sigma_{\mathrm{tot}}^2}{n_{\mathrm{eff}}}.
$$

Here $\sigma_{\mathrm{tot}}^2 = \sigma_{\mathrm{gel}}^2 + \sigma_{\mathrm{cell}}^2$, and the effective sample size is governed by the intraclass correlation coefficient $\mathrm{ICC}$:

$$
\mathrm{ICC} = \frac{\sigma_{\mathrm{gel}}^2}{\sigma_{\mathrm{gel}}^2 + \sigma_{\mathrm{cell}}^2}, \qquad n_{\mathrm{eff}} = \frac{n_g m}{1 + (m - 1)\,\mathrm{ICC}}.
$$

For example, $n_g = 3$ independently prepared gels per condition with $m = 20$ cells measured on each produce $n_g m = 60$ cell observations per condition, but only $3$ independently assigned gels. Whenever $\sigma_{\mathrm{gel}}^2 > 0$, even letting $m \to \infty$ leaves $n_{\mathrm{eff}} \le n_g / \mathrm{ICC}$ and an irreducible variance floor $\sigma_{\mathrm{gel}}^2 / n_g$. One option is to summarize cells within each gel and compare gel-level values; a hierarchical model retains cell-level observations while representing cells nested within gels and gels nested within preparation batches or donors. The analysis must reflect the actual assignment and sampling structure; a more complex model cannot create independent replication that the design did not collect.

Batch and donor variation can be handled in the design as well as in the analysis. When feasible, distribute all four conditions across each preparation batch (randomized complete block design) so that batch is orthogonal to stiffness and ligand level. **Randomize** condition position and processing order within a batch, and record donor or cell-source information. If each batch receives only one condition, a batch effect is completely confounded with the condition effect.

## Verify the cue and measure a defined response

The nominal label “soft” or “high ligand” is not the measurement. Characterize stiffness using a stated method and relevant deformation range; quantify ligand density or coupling with a suitable measurement; and document other material features that may co-vary. Verify that the material remains comparable over the exposure and measurement window. A surface coating can change access to the underlying material, while swelling or relaxation can change the mechanics presented to cells.

Choose one **primary endpoint** before interpreting the results, state when and how it will be measured, and define the contrast of interest. Include controls that test the measurement range and biological responsiveness, and include negative or baseline comparisons appropriate to the question. Image fields with a prespecified selection rule and blinded analysis where practical. Representative images can illustrate a result but cannot substitute for the distribution of observations or for independent preparations.

**Worked design.** In the synthetic table, the stiffness contrast is $\Delta_E = 10$ units on average, but it differs by ligand level: $6$ units at low density and $14$ units at high density. Reporting only the average stiffness contrast would hide that the response pattern depends on the second factor. A suitable summary includes the four cell-condition means, the two main contrasts, the interaction contrast, and **uncertainty** based on the independent units. If twenty cells are nested within each gel, uncertainty should not be computed as though all sixty cells per condition were independent gels.

## Plan precision around independent units

More measured cells per gel shrink $\sigma_{\mathrm{cell}}^2 / m$, improving the estimate of a gel's mean or characterizing within-gel heterogeneity, but they do not reduce $\sigma_{\mathrm{gel}}^2 / n_g$. Comparing the sampling variance of a main contrast (averaging across the other factor) against the difference-of-differences interaction contrast with $n_g$ balanced gels per cell and gel-mean variance $\sigma_{\bar{g}}^2 = \sigma_{\mathrm{gel}}^2 + \sigma_{\mathrm{cell}}^2 / m$ shows why interaction tests demand greater replication:

$$
\mathrm{Var}(\hat{\Delta}_E) = \mathrm{Var}(\hat{\Delta}_L) = \frac{\sigma_{\bar{g}}^2}{n_g}, \qquad \mathrm{Var}(\hat{\Delta}_{E \times L}) = \frac{4\,\sigma_{\bar{g}}^2}{n_g}.
$$

Because $\hat{\Delta}_{E \times L}$ sums four independent condition means with unit coefficients ($\pm 1$), its variance is four times that of a marginal main contrast (and twice that of a single two-arm comparison, $2\sigma_{\bar{g}}^2 / n_g$). Achieving the same standard error on an interaction contrast as on a main effect therefore requires four times as many independent gels per condition. Plan $n_g$ from the smallest effect that matters, between-unit variability, and the intended interaction test. Report effect sizes and uncertainty intervals, not just a thresholded significance result, and show batch or donor variation when it is part of the design.

Keep the primary endpoint, exclusion rules, factor levels, randomization, and analysis plan explicit before looking at outcome differences. Record preparation, calibration, imaging, and analysis versions so a later comparison can distinguish biology from a changed measurement pipeline. These principles support experimental reasoning; this lesson is not a hydrogel fabrication, cell-handling, or measurement protocol. All displayed values are synthetic.

## Common mistakes

- Changing stiffness and ligand density together, then attributing the response to one factor.
- Treating cells sampled from the same gel as independent experimental units.
- Assuming a factorial design controls unmeasured changes in swelling, topography, or ligand coupling.
- Reporting only a main effect when the response varies across the other factor.
- Showing representative images without a predefined endpoint, independent replication, or uncertainty.
