# Mechanical Tolerance Stacks, Clearance Margins, and Design-Verification Sample Sizing

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. One-Dimensional Assembly Tolerance Loop Formulation

Disposable diagnostic cartridges, optical alignment barrels, and fluidic valve seats stack multiple machined or molded components into closed mechanical chains. Defining a critical functional assembly clearance (or interference) $g$ as a linear vector loop over $m$ individual part dimensions $L_i$ with directional sensitivities $c_i = \partial g / \partial L_i$ (typically $c_i \in \{+1, -1\}$ in 1D collinear stacks, or general geometric leverage ratios in 2D/3D chains):

$$g = \sum_{i=1}^m c_i\,L_i, \qquad \mu_g = \sum_{i=1}^m c_i\,\mu_i,$$

where each component carries nominal dimension $\mu_i$ and symmetric bilateral drawing tolerance $\pm t_i$. Ensuring functional clearance ($g > 0$) without driving part tolerances into uneconomical precision grinding requires choosing the right stack aggregation model—Worst-Case, pure RSS, Bender's shifted RSS, or Monte Carlo simulation—and verifying finished assemblies using statistically justified sampling plans.

## 2. First-Principles Derivation: Tolerance Stack Models, Zero-Failure Binomial Proof, and OC Curves

### 2.1 Worst-Case, Pure RSS, Bender $1.5$-Shift Factor, and Monte Carlo Stack-Up

Assuming each component tolerance represents a symmetric process capability window $t_i = 3\,C_{p,i}\,\sigma_i$ (commonly $t_i = 3\sigma_i$ at $C_p = 1.0$):

1. **Worst-case (arithmetic) stack:** Sums every absolute tolerance linearly, guaranteeing zero interference across $100\%$ of conforming parts:
   $$t_{\text{WC}} = \sum_{i=1}^m |c_i|\,t_i, \qquad g_{\min,\text{WC}} = \mu_g - \sum_{i=1}^m |c_i|\,t_i.$$
2. **Pure statistical RSS stack:** Assumes all $m$ part dimensions are mutually independent, normal, and perfectly centered at nominal ($\mu_i$ invariant over time). Adding variances $\sigma_g^2 = \sum_{i=1}^m (c_i \sigma_i)^2$ gives:
   $$t_{\text{RSS}} = \sqrt{\sum_{i=1}^m (c_i\,t_i)^2}, \qquad g_{\min,\text{RSS}} = \mu_g - \sqrt{\sum_{i=1}^m (c_i\,t_i)^2},$$
   corresponding to a $99.865\%$ one-sided clearance probability ($z = 3.0$, i.e., $1350\text{ ppm}$ interference risk) when every part runs at $C_p = C_{pk} = 1.0$.
3. **Bender's $1.5$-factor shifted RSS stack:** In real multi-batch manufacturing, tool wear, cavity shifts, and supplier lot changes prevent process means from staying fixed at nominal. Allowing typical long-term mean drift up to $\pm 1.5\sigma$ or non-normal flat-topped lot distributions inflates assembly dispersion above pure RSS. Applying **Bender's empirical $1.5$ shift factor** scales the RSS half-width (capped at $t_{\text{WC}}$ whenever $1.5\,t_{\text{RSS}} > t_{\text{WC}}$):
   $$t_{\text{Bender}} = \min\!\left(1.5\,\sqrt{\sum_{i=1}^m (c_i\,t_i)^2},\;\sum_{i=1}^m |c_i|\,t_i\right), \qquad g_{\min,\text{Bender}} = \mu_g - t_{\text{Bender}}.$$
   Because $\frac{t_{\text{WC}}}{t_{\text{RSS}}} \le \sqrt{m}$, Bender's $1.5$ factor provides a practical bridge between optimistic pure RSS and prohibitive worst-case stacks whenever $m \ge 3$.
4. **Monte Carlo tolerance simulation:** When the assembly gap is nonlinear ($g = f(L_1, \dots, L_m)$, such as angled cam slots, Hertzian deflections, or coupled multi-cavity mold correlations $\boldsymbol{\Sigma}_L$), analytical RSS breaks down. Drawing $N_{\text{MC}}$ random realizations $\mathbf{L}^{(r)}$ from the joint distribution (including skewed, uniform, or correlated dimensions) directly estimates interference probability $\hat{p}_{\text{fail}} = \frac{1}{N_{\text{MC}}}\sum_{r=1}^{N_{\text{MC}}} \mathbf{1}\!\left\{f(\mathbf{L}^{(r)}) \le 0\right\}$ with binomial Monte Carlo standard error $\mathrm{SE}(\hat{p}_{\text{fail}}) = \sqrt{\hat{p}_{\text{fail}}(1 - \hat{p}_{\text{fail}})/N_{\text{MC}}}$ (requiring $N_{\text{MC}} \ge 10^5$ draws to resolve $10^{-3}$ tail rates cleanly).

### 2.2 Zero-Failure and $c$-Failure Binomial Attribute Sample-Size Proof

When design verification tests pass/fail attributes (such as cartridge seal leakage, snap-fit retention, or drop survival) without continuous variable distributions, each independent unit is a Bernoulli trial passing with true unknown reliability $R = 1 - p$ ($p$ is true defect fraction). Observing $k$ failures among $n$ independent tested units follows the binomial distribution $P(K = k \mid R) = \binom{n}{k}(1 - R)^k R^{n - k}$.

To demonstrate with statistical confidence $C = 1 - \alpha$ that true reliability meets or exceeds target $R$ when at most $c$ failures are allowed, the probability of mistakenly passing a borderline-unacceptable lot (true reliability equal to $R$) must not exceed consumer risk $\alpha = 1 - C$:

$$P(K \le c \mid R) = \sum_{k=0}^c \binom{n}{k}\,(1 - R)^k\,R^{n - k} \le \alpha = 1 - C.$$

For a **zero-failure ($c = 0$) verification plan**, the sum collapses to a single term $R^n \le \alpha$. Taking natural logarithms of both sides—carefully **reversing the inequality** because $0 < R < 1 \implies \ln(R) < 0$—yields the exact **success-run sample-size theorem**:

$$n\,\ln(R) \le \ln(\alpha) \implies n \ge \frac{\ln(\alpha)}{\ln(R)} = \frac{\ln(1 - C)}{\ln(R)}, \qquad n = \left\lceil \frac{\ln(1 - C)}{\ln(R)} \right\rceil.$$

Evaluating key reliability–confidence benchmarks illustrates the steep nonlinear sample-size cost:
- $R = 0.90,\,C = 0.95$: $n = \lceil \ln(0.05) / \ln(0.90) \rceil = \lceil 28.43 \rceil = 29$ units.
- $R = 0.95,\,C = 0.95$: $n = \lceil \ln(0.05) / \ln(0.95) \rceil = \lceil 58.40 \rceil = 59$ units (the classic "95/95" attribute sample size).
- $R = 0.99,\,C = 0.95$: $n = \lceil \ln(0.05) / \ln(0.99) \rceil = \lceil 298.07 \rceil = 299$ units.

Permitting $c = 1$ failure requires solving $R^n + n(1 - R)R^{n-1} \le \alpha$; at $R = 0.95,\,C = 0.95$, sample size rises from $n = 59$ to $n = 93$ units.

### 2.3 Operating Characteristic (OC) Curve and Producer vs. Consumer Risk Trade-Off

Every sampling plan $(n, c)$ is completely characterized by its **Operating Characteristic (OC) curve**, which plots lot acceptance probability $P_a(p)$ as a function of true incoming defect fraction $p = 1 - R$:

$$P_a(p) = \sum_{k=0}^c \binom{n}{k}\,p^k\,(1 - p)^{n - k}.$$

Two competing risks anchor the OC curve:
- **Consumer's risk ($\beta_{\text{cons}} = P_a(\text{RQL})$):** Probability of falsely accepting a poor lot at the Rejectable Quality Limit ($\text{RQL} = 1 - R_{\text{target}}$). By construction, the $n = 59, c = 0$ plan fixes $\beta_{\text{cons}} \le 0.05$ at $\text{RQL} = 5.0\%$.
- **Producer's risk ($\alpha_{\text{prod}} = 1 - P_a(\text{AQL})$):** Probability of falsely *rejecting* a genuinely good lot operating at the Acceptable Quality Limit ($\text{AQL}$).

Look at the hidden trap of $c = 0$ zero-failure plans: because $P_a(p) = (1 - p)^n$ is strictly convex and drops steeply right from $p = 0$, a genuinely good lot with only $1.0\%$ defects ($\text{AQL} = 0.01$) tested under the $n = 59, c = 0$ plan passes with probability $0.99^{59} = 0.5527$, exposing the manufacturer to an alarming **producer's risk of $\alpha_{\text{prod}} = 44.73\%$**! Increasing the plan to $n = 93, c = 1$ preserves the exact same $95/95$ consumer protection ($\beta_{\text{cons}} \le 5\%$ at $p = 5\%$) while nearly halving producer's risk at $\text{AQL} = 1\%$ down to $1 - (0.99^{93} + 93(0.01)(0.99^{92})) = 23.84\%$.

Within V-model engineering, **verification** (*"did we build the instrument right?"*) uses these tolerance stacks and sample plans against quantitative engineering specifications, whereas **validation** (*"did we build the right instrument?"*) evaluates integrated bench usability and operational fitness under realistic scenarios.

## 3. Quantitative Scaling & Regime Comparison Table

| Stack / Sampling Method | Mathematical Expression | Key Statistical Assumption | Sample / Cost Scaling | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| Worst-case 1D stack | $g_{\min} = \mu_g - \sum |c_i| t_i$ | None (deterministic extremes) | Cost rises sharply with $m$ | Over-specifies tight tolerances unnecessarily in long chains |
| Pure statistical RSS | $g_{\min} = \mu_g - \sqrt{\sum (c_i t_i)^2}$ | Independent centered normals | Half-width grows as $\sqrt{m}$ | Unmodeled lot mean shift causes unexpected field interference |
| Bender $1.5$-shifted RSS | $g_{\min} = \mu_g - 1.5\sqrt{\sum (c_i t_i)^2}$ | $\pm 1.5\sigma$ long-term drift buffer | Intermediate ($m \ge 3$) | Overshoots worst-case if blindly applied when $m = 2$ |
| Zero-failure attribute ($c = 0$) | $n = \lceil \ln(1-C)/\ln(R) \rceil$ | i.i.d. Bernoulli trials | $n \approx \frac{-\ln\alpha}{1 - R}$ (steep near $R\to 1$) | High producer risk ($\alpha_{\text{prod}} = 44.7\%$ at $1\%$ AQL for $n=59$) |
| Variable tolerance interval | $\bar{x} \pm k_{(n, P, 1-\alpha)} s$ | Verified normal continuous metric | Much smaller $n$ than attribute | Non-normality or hidden outliers invalidate parametric $k$ |

## 4. Worked Example: Cartridge Clearance Stack and Binomial OC-Curve Audit

Analyze a synthetic sensor cartridge seat where $g = L_{\text{housing}} - L_{\text{seal}} - L_{\text{insert}}$ with $L_{\text{housing}} = 25.00 \pm 0.060\text{ mm}$, $L_{\text{seal}} = 4.50 \pm 0.030\text{ mm}$, and $L_{\text{insert}} = 20.10 \pm 0.040\text{ mm}$:

1. **Nominal, worst-case, pure RSS, and Bender $1.5$-shift minimum clearances:**
   $$\mu_g = 25.00 - 4.50 - 20.10 = 0.400\text{ mm},$$
   $$t_{\text{WC}} = 0.060 + 0.030 + 0.040 = 0.130\text{ mm} \implies g_{\min,\text{WC}} = 0.270\text{ mm},$$
   $$t_{\text{RSS}} = \sqrt{0.060^2 + 0.030^2 + 0.040^2} = 0.07810\text{ mm} \implies g_{\min,\text{RSS}} = 0.3219\text{ mm},$$
   $$t_{\text{Bender}} = 1.5(0.07810) = 0.1172\text{ mm} < 0.130\text{ mm} \implies g_{\min,\text{Bender}} = 0.2828\text{ mm}.$$
   All three bounds remain strictly positive, ensuring assembly clearance even under simultaneous drift.
2. **Zero-failure sample size and OC-curve producer risk:** Proving $R = 0.95$ at $95\%$ confidence ($C = 0.95$, $\alpha = 0.05$) with $c = 0$ failures requires:
   $$n = \left\lceil \frac{\ln(0.05)}{\ln(0.95)} \right\rceil = \left\lceil \frac{-2.99573}{-0.051293} \right\rceil = \lceil 58.40 \rceil = 59\text{ units}.$$
   If true production runs at $1.00\%$ defect rate ($p = 0.010$), acceptance probability is $P_a(0.01) = 0.99^{59} = 0.5527$, so producer's risk is $\alpha_{\text{prod}} = 44.73\%$—motivating either variable-data testing (measuring clearance continuously rather than pass/fail) or raising true process capability so $p \ll 0.001$.

## 5. Model Breakdown & Engineering Confounders

1. **Correlated dimensions within one machined feature or mold:** Two steps cut by the same CNC setup or molded in the same cavity drift together thermally, violating RSS independence and requiring correlated covariance stacks or Monte Carlo sampling.
2. **Geometric dimensioning and tolerancing (GD&T) 3D bonus and tilt:** Pure 1D linear stacks ignore perpendicularity, flatness, and concentricity runout, which couple into angular Abbe tilt across tall cartridge housings.
3. **Batch-to-batch non-independence in binomial sampling:** Testing $59$ consecutive parts molded from a single cavity in one hour fails to sample inter-lot, inter-cavity, and raw-resin variability, invalidating the i.i.d. Bernoulli assumption.
4. **Zero-margin blindness of pass/fail attributes:** Passing $59/59$ units proves statistical reliability only at the binary threshold and cannot distinguish a unit clearing by $0.001\text{ mm}$ from one clearing by $0.250\text{ mm}$; variable metrology exposes weak margins far earlier.

All tolerance stacks and verification sampling models in this module are strictly pre-clinical synthetic engineering sizing tools and carry no regulatory quality-system or clinical device release claims.
