# Mechanical Tolerance Stacks, Clearance Margins, and Design-Verification Sample Sizing

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. One-Dimensional Assembly Tolerance Loop Stack-Up

Precision disposable cartridges, optical mounts, and valve seats accumulate dimensional variation across mechanical mating chains. Modeling a 1D assembly clearance $g = \sum_{i=1}^m c_i L_i$ with directional sensitivities $c_i \in \{+1, -1\}$ and symmetric component tolerances $\pm t_i$ ($t_i = 3\sigma_i$), nominal clearance is $\mu_g = \sum c_i \mu_i$. Two bounding minimum clearances determine interference risk:

- **Worst-case minimum clearance:**
  $$g_{\min,\text{WC}} = \mu_g - \sum_{i=1}^m |c_i|\,t_i.$$
- **Statistical RSS $3\sigma$ minimum clearance:** Assuming independent, centered normal component dimensions:
  $$\sigma_g = \sqrt{\sum_{i=1}^m (c_i\,\sigma_i)^2}, \qquad g_{\min,\text{RSS}} = \mu_g - \sqrt{\sum_{i=1}^m (c_i\,t_i)^2}.$$

Positive $g_{\min,\text{WC}} > 0$ guarantees zero assembly interference even under simultaneous worst-case extremes, whereas $g_{\min,\text{RSS}} > 0$ targets $99.865\%$ one-sided clearance probability when worst-case tolerancing would be cost-prohibitive.

## 2. Binomial Zero-Failure Reliability Demonstration Sample Sizing

When verifying pass/fail attribute specifications (such as seal burst pressure or snap-fit retention), binomial reliability demonstration links required reliability $R \in (0, 1)$, confidence level $C = 1 - \alpha$, and zero-failure sample size $n$. Because the probability of observing $0$ failures in $n$ independent Bernoulli trials when true reliability equals $R$ is $R^n$, bounding false acceptance at $\alpha = 1 - C$ requires $R^n \le 1 - C$:

$$n = \left\lceil \frac{\ln(1 - C)}{\ln(R)} \right\rceil.$$

Notice how demanding high reliability inflates sample size sharply: at $C = 0.95$, raising $R$ from $0.90$ ($n = 29$) to $0.95$ ($n = 59$) roughly doubles $n$, and raising $R$ to $0.99$ drives $n = 299$ units.

## 3. Engineering Verification vs. Stakeholder Validation

Within V-model engineering, **verification** asks whether the physical unit meets its quantitative design specifications (*"did we build the instrument right?"*), whereas **validation** tests whether the finished system satisfies intended operational needs in realistic bench scenarios (*"did we build the right instrument?"*). Both activities use controlled sample plans and independent acceptance criteria.

## 4. Worked Example: Cartridge Clearance Stack and Binomial Sample Plan

Analyze a synthetic sensor cartridge seat where $g = L_{\text{housing}} - L_{\text{seal}} - L_{\text{insert}}$ with $L_{\text{housing}} = 25.00 \pm 0.060\text{ mm}$, $L_{\text{seal}} = 4.50 \pm 0.030\text{ mm}$, and $L_{\text{insert}} = 20.10 \pm 0.040\text{ mm}$:

1. **Nominal and minimum clearances:**
   $$\mu_g = 25.00 - 4.50 - 20.10 = 0.400\text{ mm},$$
   $$g_{\min,\text{WC}} = 0.400 - (0.060 + 0.030 + 0.040) = 0.270\text{ mm},$$
   $$g_{\min,\text{RSS}} = 0.400 - \sqrt{0.060^2 + 0.030^2 + 0.040^2} = 0.400 - 0.07810 = 0.3219\text{ mm}.$$
2. **Zero-failure verification sample size:** Demonstrating $R = 0.95$ at $95\%$ confidence ($C = 0.95$) with zero failures requires:
   $$n = \left\lceil \frac{\ln(0.05)}{\ln(0.95)} \right\rceil = \left\lceil \frac{-2.99573}{-0.051293} \right\rceil = \lceil 58.40 \rceil = 59\text{ units}.$$

## 5. Model Assumptions and Scope Boundaries

The RSS stack assumes independent lot distributions centered at nominal without batch-to-batch mean shifts (often corrected by adding a $1.5\sigma$ Bender shift factor in production). Zero-failure binomial sizing assumes identically distributed units and does not quantify margin magnitude above failure thresholds. All models are strictly pre-clinical engineering sizing tools.
