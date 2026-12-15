# Case Analysis: Normative and Statistical Model Identifiability in Bioethics

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no institutional IRB legal authority, clinical trial protocol approval, or regulatory certification claims.

## 1. Why Single Scalar Audits Fail Model Identifiability

Governance dashboards frequently summarize complex ethical or statistical systems with a single scalar metric—a study's reported positive fraction, a single subgroup's calibration score, an aggregate utility average, or a point re-identification estimate. Just as two distinct physical models can yield identical outputs at one operating point, distinct normative or statistical mechanisms can produce **identical scalar summaries** on a single probe while diverging sharply under perturbation.

Recognizing **parameter and normative non-identifiability** prevents oversight boards from mistaking a passing scalar summary for unambiguous ethical soundness.

## 2. Three Bioethical Degeneracies and Orthogonal Diagnostics

1. **Prior Odds vs. Analytical Bias Degeneracy in $\text{PPV}$:**
   At fixed $\alpha = 0.05$ and power $1 - \beta = 0.80$, two very different literatures can produce the **exact same nominal $\text{PPV}$** or the **exact same apparent published positive rate**! For example, an exploratory literature with low prior odds $R_1 = 0.25$ and low bias $u_1 = 0.05$ yields:
   $$\text{PPV}_1 = \frac{0.80(0.25) + 0.05(0.20)(0.25)}{0.80(0.25) + 0.05 + 0.05(0.20)(0.25) + 0.05(0.95)} = \frac{0.2025}{0.3000} = 0.6750.$$
   Meanwhile, a higher-prior literature with $R_2 = 0.60$ but substantial QRP bias $u_2 = 0.30$ yields:
   $$\text{PPV}_2 = \frac{0.80(0.60) + 0.30(0.20)(0.60)}{0.80(0.60) + 0.05 + 0.30(0.20)(0.60) + 0.30(0.95)} = \frac{0.5160}{0.8510} = 0.6063.$$
   Even closer, adjusting $R$ and $u$ along the level curve $\text{PPV}(R, u) = c$ yields infinitely many $(R, u)$ pairs with identical $\text{PPV}$ at a single $(\alpha, 1-\beta)$ setting! **Orthogonal diagnostic:** Audit pre-registration completeness and vary $\alpha$ (e.g., $\alpha = 0.05 \to 0.005$); as $\alpha$ tightens, low-bias studies converge rapidly toward $1.0$, whereas high-$u$ studies remain dragged down by the $u(1-\alpha)$ bias floor!

2. **Utilitarian Mean vs. Atkinson Inequality Degeneracy:**
   Any two allocations $(u_1, u_2)$ and $(u'_1, u'_2)$ sharing the same average $\bar{U} = (u_1 + u_2)/2$ are indistinguishable to a pure utilitarian ($\eta = 0$). **Orthogonal diagnostic:** Evaluate $U_{\text{EDE}}(\eta)$ across $\eta \in \{0, 1, 2\}$ and check the minimum subgroup score $\min_i u_i$; unequal allocations diverge sharply as $\eta$ increases.

3. **Aggregate Accuracy vs. Subgroup Disparity Degeneracy:**
   Two classifiers can report identical overall accuracy (e.g., $85\%$) while one achieves balanced $\text{TPR}_A \approx \text{TPR}_B$ and the other concentrates false negatives in a minority subgroup ($w_B = 0.15$). **Orthogonal diagnostic:** Disaggregate confusion matrices by subgroup and test Chouldechova consistency across $(\text{TPR}_g, \text{FPR}_g, \text{PPV}_g, p_g)$.

## 3. Worked Example: Breaking the $\text{PPV}$ Bias-Prior Degeneracy

Suppose two research programs (`Model M1`: low prior $R_1 = 0.25$, zero bias $u_1 = 0$; `Model M2`: high prior $R_2 = 0.80$, heavy bias $u_2 = 0.40$) are tested at power $1 - \beta = 0.80$:

1. **At standard $\alpha = 0.05$:**
   - $\text{PPV}_1(0.05) = \frac{0.200}{0.200 + 0.050} = 0.8000$.
   - $\text{PPV}_2(0.05) = \frac{0.80(0.80) + 0.40(0.20)(0.80)}{0.640 + 0.050 + 0.064 + 0.40(0.95)} = \frac{0.704}{1.134} = 0.6208$.
   Even if $R_2$ is tuned so $\text{PPV}_2(0.05) = 0.8000$ (specifically $R_2 = \frac{0.80(0.05 + 0.38)}{0.20(0.80 + 0.08)} \approx 1.955$! Wait: let's check: at $R_2 = 1.9545, u_2 = 0.40$, $\text{PPV}_2(0.05) = 0.8000$ identically to `M1`!):
2. **Orthogonal perturbation ($\alpha = 0.005$, maintaining $1-\beta = 0.80$):**
   - $\text{PPV}_1(0.005) = \frac{0.200}{0.200 + 0.005} = 0.9756$ ($+0.1756$ jump!).
   - $\text{PPV}_2(0.005)$ with $R_2 = 1.9545, u_2 = 0.40$: numerator $= 1.71996$, denominator $= 1.71996 + 0.005 + 0.40(0.995) = 2.12296$, so $\text{PPV}_2(0.005) = 0.8102$ ($+0.0102$ barely moves!).
   Tightening $\alpha$ tenfold cleanly breaks the degeneracy because $u(1-\alpha)$ dominates when bias is high!

## 4. Model Assumptions and Scope Boundaries

Perturbing $\alpha$ at fixed power assumes sample size increases sufficiently to hold $1 - \beta = 0.80$; otherwise tightening $\alpha$ reduces power simultaneously. All diagnostics above establish mathematical identifiability within synthetic analytical models, not legal evidentiary standards, institutional IRB/IACUC rulings, or clinical trial protocol approvals.
