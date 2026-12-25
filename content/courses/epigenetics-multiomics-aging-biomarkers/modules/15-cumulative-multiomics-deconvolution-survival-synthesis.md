# Cumulative Synthesis: Multi-Omics Deconvolution, Longitudinal Pace Attenuation & Survival Hazard Calibration

## Learning aims

Up to this point we analyzed chromatin biophysics, CpG epimutation drift, bisulfite statistics, cell-type deconvolution, technical-noise ICC attenuation, and Gompertz–Cox survival calibration in distinct modules. In real quantitative aging-biomarker pipelines, however, **these stages do not act in isolation—they compose multiplicatively and additively across one coupled error chain**. Shallow sequencing or single-probe noise inflates $\sigma_{\mathrm{tech}}$, which lowers $\mathrm{ICC}$, which attenuates Cox log-hazard estimates $\hat{\beta}_{\mathrm{obs}}$ exponentially into depressed Hazard Ratios, while unadjusted myeloid composition shifts simultaneously inject extraneous variance $\sigma_{p,\mathrm{comp}}^2$ into longitudinal pace slopes! Improving one isolated stage while neglecting a dominant variance bottleneck yields negligible end-to-end gain. In this cumulative synthesis module we derive the unified longitudinal pace-reliability variance budget across biological signal, composition drift, and follow-up-scaled technical noise; propagate technical attenuation into observed survival Hazard Ratios; compute variance-share diagnostics and logarithmic elasticities; and evaluate leveraged rescue strategies across synthetic biomarker regimes.

## The coupled epigenomic-to-survival signal chain

Trace an individual longitudinal aging-biomarker observation from raw genomic DNA to survival association:
1. **Assay precision & PC denoising (Modules 4 & 9):** Bisulfite conversion accuracy, read depth $N$, and multi-CpG PC projection determine baseline single-timepoint technical SD $\sigma_{\mathrm{tech}}$.
2. **Tissue composition deconvolution (Module 8):** Constrained NNLS adjustment determines how much residual cell-composition drift variance $\sigma_{p,\mathrm{comp}}^2$ leaks into longitudinal pace estimates across follow-up interval $\Delta t$.
3. **Longitudinal pace reliability (Module 9):** Biological pace variance $\sigma_{p,\mathrm{bio}}^2$ competes against both residual composition variance $\sigma_{p,\mathrm{comp}}^2$ and two-point technical slope variance $2\sigma_{\mathrm{tech}}^2 / (\Delta t)^2$.
4. **Survival hazard calibration (Module 10):** Any remaining measurement reliability loss ($\mathrm{ICC}_X < 1$) attenuates observed Cox log-hazard slope $\hat{\beta}_{\mathrm{obs}} = \beta_{\mathrm{true}}\,\mathrm{ICC}_X$, compressing observed 1-SD Hazard Ratios $\mathrm{HR}_{\mathrm{obs}} = \exp(\beta_{\mathrm{true}}\,\mathrm{ICC}_X)$ exponentially toward $1.0$ and shrinking apparent statistical power!

## Derivation: Unified longitudinal pace ICC, variance shares, attenuated Cox HR, and coupled elasticities

### 1. Three-component longitudinal pace variance budget and $\mathrm{ICC}_{\mathrm{pace}}(\Delta t)$

Consider measuring an individual's empirical pace of epigenetic aging $\hat{p} = \big(E_{\mathrm{obs}}(t_2) - E_{\mathrm{obs}}(t_1)\big) / \Delta t$ across a follow-up window $\Delta t = t_2 - t_1 > 0$. Decompose the observed pace into three mutually independent variance components: true cell-intrinsic biological pace ($\sigma_{p,\mathrm{bio}}^2$), unadjusted longitudinal cell-composition drift ($\sigma_{p,\mathrm{comp}}^2$), and two-point technical assay noise ($2\sigma_{\mathrm{tech}}^2 / (\Delta t)^2$):

$$\begin{aligned}
\sigma_{p,\mathrm{tot}}^2(\Delta t) &= \sigma_{p,\mathrm{bio}}^2 + \sigma_{p,\mathrm{comp}}^2 + \frac{2\,\sigma_{\mathrm{tech}}^2}{(\Delta t)^2}, \\
\mathrm{ICC}_{\mathrm{pace}}(\Delta t) &= \frac{\sigma_{p,\mathrm{bio}}^2}{\sigma_{p,\mathrm{bio}}^2 + \sigma_{p,\mathrm{comp}}^2 + \frac{2\,\sigma_{\mathrm{tech}}^2}{(\Delta t)^2}}.
\end{aligned}$$

Define the exact fractional **variance shares** summing to $100\%$:

$$\begin{aligned}
s_{\mathrm{bio}} &= \frac{\sigma_{p,\mathrm{bio}}^2}{\sigma_{p,\mathrm{tot}}^2} = \mathrm{ICC}_{\mathrm{pace}}, \qquad s_{\mathrm{comp}} = \frac{\sigma_{p,\mathrm{comp}}^2}{\sigma_{p,\mathrm{tot}}^2}, \qquad s_{\mathrm{tech}}(\Delta t) = \frac{2\,\sigma_{\mathrm{tech}}^2 / (\Delta t)^2}{\sigma_{p,\mathrm{tot}}^2}.
\end{aligned}$$

Notice the powerful engineering diagnostic hidden inside $(s_{\mathrm{comp}}, s_{\mathrm{tech}})$:
- When $s_{\mathrm{tech}} \gg s_{\mathrm{comp}}$ (short follow-up $\Delta t$ with noisy single-CpG clocks), even perfect cell-type deconvolution barely budges $\mathrm{ICC}_{\mathrm{pace}}$; **PC denoising, deep targeted amplicon depth, or longer $\Delta t$** is the highest-leverage intervention!
- Conversely, once PC denoising pushes $s_{\mathrm{tech}} \to 0$ (or at long $\Delta t \ge 5\ \text{yr}$), **composition variance $s_{\mathrm{comp}}$** becomes the hard upper ceiling on reliability—meaning NNLS deconvolution is indispensable to prevent transient inflammatory skewing from mimicking intrinsic aging!

### 2. Propagation of reliability attenuation into observed Cox Hazard Ratios

When a standardized biomarker with true biological Cox log-hazard coefficient $\beta_{\mathrm{true}}$ per biological SD is measured with reliability $\mathrm{ICC}_X \in (0, 1]$, errors-in-variables attenuation scales the observed log-hazard linearly and the observed 1-SD Hazard Ratio exponentially:

$$\begin{aligned}
\hat{\beta}_{\mathrm{obs}} &= \beta_{\mathrm{true}}\,\mathrm{ICC}_X, \\
\mathrm{HR}_{\mathrm{obs}}(1\ \mathrm{SD}) &= \exp\!\big(\beta_{\mathrm{true}}\,\mathrm{ICC}_X\big) = \big(\mathrm{HR}_{\mathrm{true}}\big)^{\mathrm{ICC}_X}.
\end{aligned}$$

### 3. Multi-scale logarithmic elasticities across the coupled pipeline

Differentiating $\ln(\ln \mathrm{HR}_{\mathrm{obs}}) = \ln \beta_{\mathrm{true}} + \ln \mathrm{ICC}_X$ and $\ln \mathrm{ICC}_{\mathrm{pace}}$ with respect to each control parameter reveals the exact dimensionless sensitivities (logarithmic elasticities):

$$\begin{aligned}
\mathcal{E}_{\mathrm{ICC}}^{\ln \mathrm{HR}} &= \frac{\partial \ln(\ln \mathrm{HR}_{\mathrm{obs}})}{\partial \ln \mathrm{ICC}_X} = +1.0, \\
\mathcal{E}_{\Delta t}^{\mathrm{ICC}_{\mathrm{pace}}} &= \frac{\partial \ln \mathrm{ICC}_{\mathrm{pace}}}{\partial \ln \Delta t} = +2\,s_{\mathrm{tech}}(\Delta t), \\
\mathcal{E}_{\sigma_{\mathrm{tech}}}^{\mathrm{ICC}_{\mathrm{pace}}} &= \frac{\partial \ln \mathrm{ICC}_{\mathrm{pace}}}{\partial \ln \sigma_{\mathrm{tech}}} = -2\,s_{\mathrm{tech}}(\Delta t).
\end{aligned}$$

Because $\Delta t$ and $\sigma_{\mathrm{tech}}$ enter quadratically inside the technical noise term, the elasticity magnitude equals **twice** the technical variance share ($2 s_{\mathrm{tech}}$)! Whenever technical noise dominates ($s_{\mathrm{tech}} \approx 0.60$), a $10\%$ reduction in $\sigma_{\mathrm{tech}}$ (or $10\%$ extension of $\Delta t$) delivers a $+12\%$ relative lift in pace reliability, whereas diminishing returns set in naturally once $s_{\mathrm{tech}}$ drops below $0.10$.

## Fully worked example

Consider a synthetic longitudinal cohort pipeline tracking epigenetic pace of aging with true biological pace SD $\sigma_{p,\mathrm{bio}} = 0.25\ \text{bio-yr/yr}$ ($\sigma_{p,\mathrm{bio}}^2 = 0.0625$), residual unadjusted cell-composition drift SD $\sigma_{p,\mathrm{comp}} = 0.15\ \text{bio-yr/yr}$ ($\sigma_{p,\mathrm{comp}}^2 = 0.0225$), and single-timepoint technical assay SD $\sigma_{\mathrm{tech}} = 0.50\ \text{yr}$:

1. **Longitudinal pace reliability $\mathrm{ICC}_{\mathrm{pace}}(\Delta t)$ at $\Delta t = 2.0\ \text{yr}$ (`base`) versus $\Delta t = 5.0\ \text{yr}$ (`q-02`):**
   - At $\Delta t = 2.0\ \text{yr}$, two-point technical slope variance is $2(0.50)^2 / 2.0^2 = 0.50 / 4.0 = 0.1250$:

$$\begin{aligned}
\sigma_{p,\mathrm{tot}}^2(2.0) &= 0.0625 + 0.0225 + 0.1250 = 0.2100, \\
\mathrm{ICC}_{\mathrm{pace}}(2.0) &= \frac{0.0625}{0.2100} = 0.297619 \quad (29.76\%).
\end{aligned}$$

   - Extending longitudinal follow-up to $\Delta t = 5.0\ \text{yr}$ slashes technical variance $6.25$-fold to $2(0.50)^2 / 5.0^2 = 0.50 / 25.0 = 0.0200$:

$$\begin{aligned}
\sigma_{p,\mathrm{tot}}^2(5.0) &= 0.0625 + 0.0225 + 0.0200 = 0.1050, \\
\mathrm{ICC}_{\mathrm{pace}}(5.0) &= \frac{0.0625}{0.1050} = 0.595238 \quad (59.52\%).
\end{aligned}$$

   Simply extending follow-up from $2$ to $5$ years doubles longitudinal pace reliability!

2. **Technical-noise variance share and prioritization lever at $\Delta t = 2.0\ \text{yr}$:**

$$\begin{aligned}
s_{\mathrm{tech}}(2.0) &= 100\% \times \frac{0.1250}{0.2100} = 59.52\%, \\
s_{\mathrm{comp}}(2.0) &= 100\% \times \frac{0.0225}{0.2100} = 10.71\%, \qquad s_{\mathrm{bio}}(2.0) = 29.76\%.
\end{aligned}$$

   Because technical variance accounts for nearly $60\%$ of total pace variance at $2\ \text{years}$, cutting $\sigma_{\mathrm{tech}}$ via PC denoising or deep targeted amplicons paired with longer $\Delta t$ yields far greater reliability gain than deconvolution alone—until $\Delta t = 5.0\ \text{yr}$, where $s_{\mathrm{comp}}$ rises to $21.43\%$ and NNLS composition adjustment becomes equally essential (lifting $\mathrm{ICC}_{\mathrm{pace}}$ from $59.52\%$ all the way to $0.0625 / 0.0825 = 75.76\%$ if $\sigma_{p,\mathrm{comp}} \to 0$!).

3. **Attenuated observed Cox Hazard Ratio under imperfect clock reliability:**
   Suppose the true biological association with mortality is $\beta_{\mathrm{true}} = 0.50$ per SD (true $\mathrm{HR}_{\mathrm{true}} = \exp(0.50) = 1.6487$). When measured through a noisy bulk clock carrying $\mathrm{ICC}_X = 0.60$, observed log-hazard shrinks to $0.50 \times 0.60 = 0.30$, compressing the observed 1-SD Hazard Ratio to:

$$\begin{aligned}
\mathrm{HR}_{\mathrm{obs}} &= \exp(0.50 \times 0.60) = \exp(0.30) = 1.3499\ \text{fold}.
\end{aligned}$$

   Without auditing $\mathrm{ICC}_X$, a downstream analyst might mistakenly conclude the biological pathway has only a weak survival association when in reality $40\%$ of the log-hazard signal was erased by assay noise!

## Regimes, model breakdown and non-clinical scope

The additive variance-decomposition and multiplicative Cox-attenuation formulas unify multi-stage epigenomic pipelines powerfully, yet simplify real longitudinal biology in three respects:
- **Correlated biological aging and immunosenescence ($\mathrm{Cov}(p_{\mathrm{bio}}, p_{\mathrm{comp}}) \neq 0$):** In real aging humans, intrinsic hematopoietic stem-cell aging *drives* myeloid skewing, creating positive covariance between intrinsic epigenetic drift and composition change; subtracting composition indiscriminately can remove genuine biological signal along with acute transient confounding unless both unadjusted and composition-adjusted models are reported side by side.
- **Non-linear survival attenuation and competing mortality:** Under Cox partial likelihood, errors-in-variables attenuation is slightly stronger than exact linear $\mathrm{ICC}_X$ scaling when $\beta_{\mathrm{true}}$ is large or event rates are high, requiring regression calibration or SIMEX checks on dense survival datasets.
- **Multi-wave longitudinal linear mixed-effects slopes:** Measuring $K \ge 3$ repeated time points instead of just two endpoints lowers technical slope variance faster than $2\sigma_{\mathrm{tech}}^2 / (\Delta t)^2$ by leveraging intermediate time points inside hierarchical random-slope models.

All variance budgets, reliabilities, and hazard ratios in this cumulative synthesis are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it grants no university credit, includes zero actionable wet-lab or clinical trial protocols, and makes strictly zero clinical, diagnostic, or longevity therapy claims.
