# Aging clocks and partial reprogramming: evaluating rejuvenation claims

"Rejuvenation" is increasingly claimed on the basis of a molecular aging clock moving backward. Some such results are real and scientifically important; others reflect measurement noise, a change in which cells were sampled, or cells losing their identity. This lesson explains how clocks are built, what can move them, and how to design a partial-reprogramming experiment whose conclusion survives those alternatives.

## Learning objectives

By the end of this lesson, you should be able to:

1. Explain how epigenetic clocks are trained and calculate age acceleration as a residual from a reference calibration.
2. Evaluate whether a change in clock age after an intervention supports rejuvenation, considering measurement error, cell-composition shifts, regression to the mean, and loss of cell identity.
3. Design measurements for a partial-reprogramming experiment that separate youthful features from dedifferentiation and tumor risk.

## How an epigenetic clock is built

DNA methylation at some CpG sites changes with age in reproducible directions. An **epigenetic clock** is a penalized linear regression model (typically elastic net) that predicts a target $y_i$ from methylation fractions $m_{ij} \in [0, 1]$ at $p$ selected CpG sites:

$$\hat{y}_i = \beta_0 + \sum_{j=1}^{p} \beta_j m_{ij}, \qquad \min_{\beta_0,\beta}\left[\frac{1}{2n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2 + \lambda\left(\alpha\|\beta\|_1 + \frac{1 - \alpha}{2}\|\beta\|_2^2\right)\right].$$

Clock prediction accuracy on held-out samples is commonly summarized by mean absolute error ($\text{MAE}$) and root-mean-square error ($\text{RMSE}$), which decomposes squared error into systematic bias squared plus error variance:

$$\text{MAE} = \frac{1}{n}\sum_{i=1}^{n}|\hat{y}_i - y_i|, \qquad \text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(\hat{y}_i - y_i)^2}, \qquad \text{RMSE}^2 = \text{Bias}^2 + \operatorname{Var}(\hat{y} - y).$$

A widely used pan-tissue clock (2013) combined 353 CpGs and was trained on thousands of samples from many tissues; its estimates are near zero for embryonic and induced pluripotent stem cells. Other clocks were trained in blood, on composite clinical phenotypes, on mortality risk, or on the rate of change across repeated measures.

**The training target defines what a clock means.** A clock trained to predict chronological age can be very accurate for age while tracking health only weakly. A clock trained on mortality risk carries more health information but inherits the populations and risk factors it was trained on.

**Age acceleration ($\text{AA}$)** is usually the residual from regressing clock age $\hat{y}_i$ on chronological age $t_i$ in a reference population:

$$\text{AA}_i = \hat{y}_i - (a + b\,t_i), \qquad (\hat{y}_i - t_i) - \text{AA}_i = a + (b - 1)\,t_i.$$

Using the raw difference ($\hat{y}_i - t_i$) is biased whenever the calibration slope $b$ differs from $1$, because the discrepancy $a + (b - 1)t_i$ then shifts systematically with chronological age.

## Why a clock can move without rejuvenation

- **Technical noise.** Array batch, preprocessing, and probe reliability matter. Repeated measurement of the same DNA can differ by years for some clocks; reliability-focused constructions reduce but do not remove this noise.
- **Cell composition.** A blood clock partly reflects the proportions $w_c$ of cell types (such as naive and memory lymphocytes), so bulk clock estimates behave approximately as a composition-weighted mixture $\hat{y}_{\text{bulk}} \approx \sum_c w_c \hat{y}_c$. A treatment that shifts cell proportions $w_c$ can move $\hat{y}_{\text{bulk}}$ without changing the state of any individual cell.
- **Regression to the mean.** If participants are selected because their baseline age acceleration $X_1$ is extreme, then under test–retest correlation $\rho \in (0, 1)$ the expected retest deviation shrinks toward the population mean $\mu$ even with zero biological effect:

$$\mathbb{E}[X_2 - \mu \mid X_1 = x_1] = \rho\,(x_1 - \mu).$$

  Only a randomized comparison group separates this statistical artifact from a true intervention effect.
- **Context mismatch.** A clock trained on human blood or tissues may not transfer to cultured cells, other species, or disease states.

## Partial reprogramming

Forced expression of **OCT4, SOX2, KLF4, and c-MYC (OSKM)** can reprogram somatic cells into induced pluripotent stem cells, erasing somatic identity. In mice, sustained in vivo OSKM expression produced teratomas in multiple organs. **Partial reprogramming** uses shorter or cyclic induction to reset some age-associated features without crossing into dedifferentiation. In a progeroid mouse model, cyclic short-term OSKM induction ameliorated cellular and physiological hallmarks of aging and extended lifespan. Expressing OSK without c-MYC in retinal ganglion cells promoted axon regeneration after optic-nerve injury and reversed vision loss in a mouse glaucoma model and in aged mice. These are model-specific results; delivery, control of expression, and long-term safety in people are unsolved.

The central risk is a threshold. Beyond some dose and duration, cells lose lineage markers, express pluripotency genes, and can form tumors. A clock may keep moving "younger" as identity is lost, because a pluripotent cell is epigenetically young. **A bigger clock change is therefore not automatically a better rejuvenation.**

## Synthetic time course

The values below are **synthetic teaching data** for adult human dermal fibroblasts with doxycycline-inducible OSKM. Cultures were induced for the stated number of days, then grown for six days without induction before measurement. Four independent preparations were averaged per condition. Clock values come from a pan-tissue model applied to cultured cells, so they are relative indicators rather than calibrated ages.

| Induction (days) | Clock estimate (years) | Fibroblast-marker-positive cells (%) | Pluripotency-marker-positive cells (%) | Collagen secretion (relative to day 0) |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 52 | 96 | 0.1 | 1.00 |
| 4 | 44 | 93 | 0.3 | 1.05 |
| 8 | 37 | 71 | 2.5 | 0.80 |
| 12 | 30 | 38 | 11.0 | 0.45 |

The clock falls steadily with induction. Identity and function are retained only at day 4; by day 8 and day 12 fibroblast markers and collagen secretion fall while pluripotency-marker-positive cells rise. Only the day-4 condition is consistent with a younger-appearing profile that keeps cell identity, and even it needs durability, genome-integrity, and tumorigenicity testing before any claim.

## Common mistakes

- Calling a clock biological age without stating what it was trained to predict.
- Using the raw difference between clock age and chronological age, instead of a residual, when the calibration slope is not 1.
- Reading a lower clock value after an intervention as rejuvenation without a randomized comparison group.
- Assuming that a bigger clock change is a better rejuvenation, when loss of cell identity also makes cells look young.
- Reading a clock trained on human blood as calibrated years in cultured cells.
- Ignoring the threshold beyond which partial reprogramming causes dedifferentiation and tumor risk.

## Worked example: compute and interpret age acceleration

In a reference cohort, a clock calibrates as $\hat{y}_{\text{ref}}(t) = 4 + 0.92\,t$. For a $50$-year-old reading $\hat{y} = 55$ and an $80$-year-old reading $\hat{y} = 80$:

$$\text{AA}_{50} = 55 - (4 + 0.92 \times 50) = 55 - 50 = +5.0\text{ years},$$

$$\text{AA}_{80} = 80 - (4 + 0.92 \times 80) = 80 - 77.6 = +2.4\text{ years} \quad (\text{while raw } 80 - 80 = 0).$$

The raw difference happens to coincide with $\text{AA}$ at age $50$, but at age $80$ the raw difference is zero even though the residual is $+2.4$ years above the reference line. If this person were enrolled *because* of high acceleration, a lower value at follow-up would be expected even without treatment ($\mathbb{E}[X_2 - \mu \mid X_1] = \rho(X_1 - \mu)$), so a randomized control is required to attribute the change.

## Limits of this lesson

The time course is synthetic and is not a protocol. This lesson does not describe how to deliver reprogramming factors, does not endorse commercial biological-age tests, and does not treat a clock change as evidence of improved health, function, or lifespan.
