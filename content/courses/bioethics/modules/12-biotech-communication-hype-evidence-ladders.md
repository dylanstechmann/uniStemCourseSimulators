# Responsible Scientific Communication, Hype Audits, and Uncertainty Reporting

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no FDA/EMA promotional labeling review, commercial marketing claims, or patient medical counseling guidance.

## 1. Epistemic Honesty Between Discovery and Translation

In regenerative medicine, geroscience, and gene editing, public expectations outpace validated evidence whenever preliminary cell-culture or animal observations are communicated as imminent cures. Responsible scientific communication enforces three ethical constraints:

1. **Evidence-ladder placement:** Explicitly distinguish *in silico* or *in vitro* mechanistic hypotheses, animal surrogate markers, and validated functional endpoints without implying human efficacy from preclinical plausibility.
2. **Absolute alongside relative framing:** Reporting only Relative Risk Reduction ($\text{RRR}$) without baseline event rates and Absolute Risk Reduction ($\text{ARR}$) systematically inflates perceived effect magnitude.
3. **Denominator and limitation visibility:** Disclosing sample sizes, failed controls, null secondary endpoints, and financial or academic conflicts of interest lets readers calibrate trust accurately.

## 2. Quantitative Communication Audits: ARR, RRR, NNT, and Hype Inflation

Let a baseline reference group experience an adverse event rate $p_0 \in (0, 1)$ and an intervention group experience rate $p_1 \in [0, 1]$ (with $p_1 < p_0$ for benefit). Three standard effect metrics connect them:

$$\text{ARR} = p_0 - p_1, \qquad \text{RRR} = \frac{p_0 - p_1}{p_0} = 1 - \frac{p_1}{p_0}, \qquad \text{NNT}_{\text{syn}} = \frac{1}{\text{ARR}},$$

where $\text{NNT}_{\text{syn}}$ denotes the inverse absolute risk difference in synthetic cohort analysis (used strictly as a mathematical magnitude scale, not as a clinical prescribing metric).

When baseline risk $p_0$ is small, a large $\text{RRR}$ masks a tiny absolute change: e.g., reducing $p_0 = 0.0040$ to $p_1 = 0.0020$ produces $\text{RRR} = 50\%$ despite $\text{ARR} = 0.0020$ ($0.20$ percentage points, inverse scale $500$).

To audit **spin and hype inflation** between a pre-registered primary effect estimate $\Delta_{\text{reg}}$ and a press-release or abstract headline effect $\Delta_{\text{headline}}$ (often cherry-picked from a post-hoc subgroup or surrogate biomarker), define the **hype inflation ratio**:

$$H_{\text{inf}} = \frac{|\Delta_{\text{headline}}|}{|\Delta_{\text{reg}}|}.$$

Separately, **Bayesian communication updating** shows how a dramatic relative headline interacts with prior skepticism. If a claim has pre-study prior probability $P(T)$, true-positive confirmation likelihood $1 - \beta$, and false-positive noise rate $\alpha$, the posterior probability that the headline reflects a real effect is:

$$P(T \mid \text{Pos}) = \frac{(1 - \beta)\,P(T)}{(1 - \beta)\,P(T) + \alpha\,(1 - P(T))}.$$

## 3. Worked Example: Relative Framing Distortion and Hype Ratio

Consider a synthetic preclinical biomarker dataset comparing baseline incidence $p_0 = 0.025$ against perturbed incidence $p_1 = 0.015$:

1. **Absolute vs. relative difference:**
   $$\text{ARR} = 0.025 - 0.015 = 0.010 \quad (1.0\text{ percentage point}),$$
   $$\text{RRR} = \frac{0.010}{0.025} = 0.400 \quad (40.0\%), \qquad \frac{1}{\text{ARR}} = 100.$$
   A headline stating "40% reduction" without reporting $2.5\% \to 1.5\%$ conceals that $99$ out of $100$ synthetic units experience identical outcomes across arms.
2. **Hype inflation ratio:** If a pre-registered primary structural endpoint shows standardized improvement $\Delta_{\text{reg}} = 0.18$, while a secondary post-hoc subgroup transcript score shows $\Delta_{\text{headline}} = 0.63$, hype inflation is $H_{\text{inf}} = 0.63 / 0.18 = 3.50\times$.
3. **Prior skepticism check:** For an exploratory hypothesis with prior $P(T) = 0.10$, power $1 - \beta = 0.80$, and $\alpha = 0.05$, a single positive report yields posterior credibility:
   $$P(T \mid \text{Pos}) = \frac{0.80(0.10)}{0.80(0.10) + 0.05(0.90)} = \frac{0.080}{0.125} = 0.640 \quad (64.0\%).$$

## 4. Model Assumptions and Scope Boundaries

Simple scalar $\text{ARR}$ and $\text{RRR}$ compare point event probabilities over fixed observation windows without modeling censoring or competing risks. Hype inflation $H_{\text{inf}}$ measures numerical divergence between primary pre-registered estimates and headline selections, not authorial intent. All cohorts and endpoints are synthetic; clinical risk communication to patients, pharmaceutical advertising regulation, and clinical trial reporting mandates are excluded.
