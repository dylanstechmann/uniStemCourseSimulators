# Longitudinal Survival Modeling: Gompertz–Makeham Mortality Hazard, MRDT Doubling Time & Cox Proportional-Hazards Calibration

## Learning aims

An epigenetic or multi-omic aging biomarker achieves scientific validity not by predicting chronological birth-certificate age accurately, but by predicting future demographic mortality hazard and longitudinal physiological transitions out-of-sample. Yet evaluating survival models properly requires uniting classical actuarial hazard dynamics with modern semi-parametric survival regression—and distinguishing **rank discrimination** (whether higher-scoring individuals experience events earlier) from **absolute risk calibration** (whether predicted survival probabilities match observed event rates). In this module we derive the Gompertz–Makeham mortality hazard function, mortality-rate doubling time ($\mathrm{MRDT}$), cumulative hazard integration, and conditional multi-year survival probabilities; link Cox proportional-hazards ratios to equivalent chronological-age hazard shifts; compute Harrell's concordance index ($C$-index); and diagnose proportional-hazards violations, right-censoring bias, and calibration–discrimination dissociation.

## Demographic mortality kinetics: intrinsic exponential aging versus extrinsic floors

Across adult mammalian populations, all-cause mortality hazard $h(t)$—defined as the instantaneous event rate at age $t$ given survival up to age $t$, $h(t) = -\frac{d}{dt}\ln S(t)$—follows Benjamin Gompertz's 1825 exponential law supplemented by William Makeham's 1860 age-independent extrinsic term:

$$\begin{aligned}
h(t) &= c + h_0\,\exp(\alpha t),
\end{aligned}$$

where:
- **$c \ge 0$ (Makeham extrinsic hazard floor):** captures age-independent baseline mortality (accidents, acute trauma, exogenous hazards) that dominates young-adult hazard curves and bends $\ln h(t)$ flat at early ages.
- **$h_0 > 0$ (Gompertz baseline intercept):** scales intrinsic baseline mortality vulnerability.
- **$\alpha > 0$ (Gompertz exponential slope, $\mathrm{yr}^{-1}$):** governs the actuarial **rate of demographic aging**; across human cohorts between ages $35$ and $85$, $\alpha \approx 0.075$ to $0.095\ \mathrm{yr}^{-1}$.

Distinguishing whether a biological factor lowers $h_0$ (a parallel vertical shift of the log-hazard line, corresponding to delayed onset or reduced baseline frailty without slowing the exponential rate) versus lowering $\alpha$ (flattening the slope and lengthening the doubling time) is one of the central analytical questions of quantitative demographic geroscience.

## Derivation: MRDT, exact Gompertz survival integration, Cox hazard ratios, and Harrell's C-index

### 1. Mortality-Rate Doubling Time ($\mathrm{MRDT}$) and log-hazard linearity

In the pure Gompertz regime ($h_0 e^{\alpha t} \gg c$), taking the natural logarithm yields a straight line against chronological age $t$:

$$\begin{aligned}
\ln h(t) &= \ln h_0 + \alpha\,t.
\end{aligned}$$

The **Mortality-Rate Doubling Time ($\mathrm{MRDT}$)** is the age increment required for intrinsic mortality hazard to double ($h(t + \mathrm{MRDT}) = 2\,h(t)$):

$$\begin{aligned}
\exp(\alpha\,\mathrm{MRDT}) &= 2 \implies \mathrm{MRDT} = \frac{\ln 2}{\alpha}.
\end{aligned}$$

At $\alpha = 0.080\ \mathrm{yr}^{-1}$, $\mathrm{MRDT} = 0.69315 / 0.080 = 8.66\ \text{years}$, meaning instantaneous mortality risk roughly doubles every $8.7$ years across mid- to late adulthood.

### 2. Cumulative hazard and conditional multi-year survival probability

Integrating $h(u) = c + h_0 e^{\alpha u}$ from age $t_1$ to age $t_2 > t_1$ gives the exact cumulative hazard increment $\Delta H(t_1, t_2)$ and exact conditional survival probability $S(t_2 \mid t_1) = S(t_2) / S(t_1)$:

$$\begin{aligned}
\Delta H(t_1, t_2) &= \int_{t_1}^{t_2} \big(c + h_0 e^{\alpha u}\big)\,du = c(t_2 - t_1) + \frac{h_0}{\alpha}\!\left(e^{\alpha t_2} - e^{\alpha t_1}\right), \\
S(t_2 \mid t_1) &= \exp\!\big(-\Delta H(t_1, t_2)\big).
\end{aligned}$$

Notice that evaluating survival over a $10$-year window via the crude constant-rate approximation $\exp(-10\,h(t_1))$ substantially *overestimates* survival at older ages because $h(u)$ more than doubles across the decade! Exact analytical integration eliminates this linearization bias completely.

### 3. Cox proportional-hazards ratios and equivalent chronological-age hazard shift

To evaluate how a standardized biomarker score $x$ (such as composition-adjusted PC epigenetic age acceleration or pace of aging, measured in standard deviations $\mathrm{SD}$) modifies mortality hazard while adjusting non-parametrically for age-specific baseline hazard $h_{\mathrm{base}}(t)$, the **Cox proportional-hazards model** specifies:

$$\begin{aligned}
h(t \mid x) &= h_{\mathrm{base}}(t)\,\exp(\beta\,x), \qquad \mathrm{HR}(\Delta x) = \frac{h(t \mid x + \Delta x)}{h(t \mid x)} = \exp(\beta\,\Delta x).
\end{aligned}$$

Comparing $\exp(\beta\,\Delta x)$ directly against a pure Gompertz baseline $h_{\mathrm{base}}(t) = h_0 e^{\alpha t}$ reveals the **equivalent chronological-age hazard shift** $\Delta t_{\mathrm{eq}}$—how many extra years of chronological aging produce the identical proportional hazard multiplier:

$$\begin{aligned}
\exp(\alpha\,\Delta t_{\mathrm{eq}}) &= \exp(\beta\,\Delta x) = \mathrm{HR}(\Delta x) \implies \Delta t_{\mathrm{eq}} = \frac{\beta\,\Delta x}{\alpha} = \frac{\ln \mathrm{HR}(\Delta x)}{\alpha}.
\end{aligned}$$

### 4. Harrell's concordance index ($C$-index) under right censoring

In longitudinal cohorts where many participants remain event-free at study end (right-censored), a pair of participants $(i, j)$ is **comparable** only if the participant with the shorter observed time actually experienced the event (say $T_i < T_j$ with event indicator $\delta_i = 1$). Letting $N_{\mathrm{comp}}$ denote total comparable pairs, $N_{\mathrm{conc}}$ the concordant pairs where the earlier-event participant also received the strictly higher predicted risk score, and $N_{\mathrm{tied}}$ the comparable pairs with identical predicted risk scores, **Harrell's $C$-index** equals:

$$\begin{aligned}
C &= \frac{N_{\mathrm{conc}} + 0.5\,N_{\mathrm{tied}}}{N_{\mathrm{comp}}}.
\end{aligned}$$

Random guessing yields $C = 0.50$, whereas perfect rank ordering yields $C = 1.00$. Crucially, because $C$ depends *only* on the rank order of predicted risks, multiplying every predicted risk probability by $0.1$ or $5.0$ leaves $C$ strictly unchanged while completely destroying absolute probability calibration! Rigorous survival audits therefore pair $C$-index with calibration slopes, expected-versus-observed (E/O) event ratios, and Integrated Brier Scores.

## Fully worked example

Consider the synthetic demographic cohort model `SynSurv-10`:

1. **Gompertz log-hazard checkpoints and Mortality-Rate Doubling Time ($\mathrm{MRDT}$):**
   - With $\ln h_0 = -9.0$ and $\alpha = 0.080\ \mathrm{yr}^{-1}$, log-hazard follows $\ln h(t) = -9.0 + 0.080\,t$, passing exactly through $(-5.80)$ at $t = 40\ \text{yr}$, $(-4.20)$ at $t = 60\ \text{yr}$, and $(-2.60)$ at $t = 80\ \text{yr}$.
   - For a steeper cohort with $\alpha = 0.085\ \mathrm{yr}^{-1}$ (`base`):

$$\begin{aligned}
\mathrm{MRDT} &= \frac{\ln 2}{0.085} = \frac{0.693147}{0.085} = 8.155\ \text{years}.
\end{aligned}$$

   - For a shallower demographic slope $\alpha = 0.070\ \mathrm{yr}^{-1}$ (`q-02`), $\mathrm{MRDT} = 0.693147 / 0.070 = 9.902\ \text{years}$.

2. **Exact conditional 10-year survival probability from age $60$ to age $70$:**
   In pure Gompertz mode ($c = 0$, $h_0 = 0.00010\ \mathrm{yr}^{-1}$, $\alpha = 0.080\ \mathrm{yr}^{-1}$), compute $\alpha t_1 = 4.80$ ($e^{4.80} = 121.5104$) and $\alpha t_2 = 5.60$ ($e^{5.60} = 270.4264$):

$$\begin{aligned}
\Delta H(60, 70) &= \frac{0.00010}{0.080}\,(270.4264 - 121.5104) = 0.00125 \times 148.9160 = 0.186145, \\
S(70 \mid 60) &= \exp(-0.186145) = 0.830153 \quad (83.02\%).
\end{aligned}$$

   Note that a crude midpoint-free initial-rate approximation $\exp(-10 \times 0.01215) = 88.56\%$ would overestimate 10-year survival by over $5.5$ percentage points!

3. **Cox proportional-hazards ratio and equivalent chronological-age hazard shift:**
   - A synthetic epigenetic pace score with Cox coefficient $\beta = 0.35$ per SD evaluated at a $+2.0\ \mathrm{SD}$ elevation gives:

$$\begin{aligned}
\mathrm{HR}(+2.0\ \mathrm{SD}) &= \exp(0.35 \times 2.0) = \exp(0.70) = 2.014\ \text{fold}.
\end{aligned}$$

   - Separately, under Gompertz $\alpha = 0.080\ \mathrm{yr}^{-1}$, an observed biomarker hazard ratio $\mathrm{HR} = 1.491825$ ($\ln \mathrm{HR} = 0.400$) corresponds to an equivalent chronological-age hazard shift of:

$$\begin{aligned}
\Delta t_{\mathrm{eq}} &= \frac{0.400}{0.080} = 5.00\ \text{years}.
\end{aligned}$$

4. **Harrell's concordance index ($C$-index):**
   Across $N_{\mathrm{comp}} = 400$ comparable pairs with $N_{\mathrm{conc}} = 296$ concordant and $N_{\mathrm{tied}} = 16$ tied predictions:

$$\begin{aligned}
C &= \frac{296 + 0.5 \times 16}{400} = \frac{304}{400} = 0.760.
\end{aligned}$$

## Regimes, model breakdown and non-clinical scope

Gompertz–Makeham hazards and Cox proportional-hazards regressions anchor longitudinal biomarker evaluation, yet break down in four critical demographic and statistical regimes:
- **Violation of proportional hazards across age:** Many biomarkers exhibit strong hazard ratios at age $55$ that attenuate sharply by age $85$ due to survivor selection (frailty heterogeneity); fitting a single time-invariant $\beta$ averages away non-proportionality unless audited via scaled Schoenfeld residuals and modeled with time-varying slopes $\beta(t)$.
- **Late-life mortality deceleration and unobserved heterogeneity (frailty):** Above age $90$, empirical cohort hazards often bend below the pure exponential Gompertz line—a pattern that can arise purely from progressive depletion of high-frailty subpopulations (Vaupel's heterogeneity effect) without any deceleration of individual biological aging.
- **Informative right censoring and competing risks:** Standard Kaplan–Meier and Cox estimators require independent (non-informative) censoring; if sicker participants drop out of longitudinal follow-up preferentially, censoring becomes informative and biases survival upward, while cause-specific events (e.g., cardiovascular versus cancer mortality) require Fine–Gray competing-risk cumulative incidence modeling.
- **Uncalibrated rank scores and incremental value over chronological age:** Reporting a headline $C = 0.85$ for a model containing chronological age plus an epigenetic clock often hides the fact that chronological age and sex alone already achieve $C = 0.84$; honest evaluation always reports incremental $\Delta C$, net reclassification, and out-of-sample calibration plots!

All hazard parameters, survival curves, and concordance figures for `SynSurv-10` are strictly benign `synthetic-original` demographic teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no university credit, carries zero clinical prognostic, actuarial underwriting, or medical risk-counseling validity, and makes strictly zero therapeutic claims.
