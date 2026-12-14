# Research Integrity, Bayesian False-Discovery Rate, Multiplicity, and Publication Bias

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial execution, regulatory audit certification, or legal misconduct adjudication claims.

## 1. Scientific Misconduct vs. Questionable Research Practices

Research integrity protects the epistemic reliability of scientific claims. Core integrity violations—**fabrication** (inventing data), **falsification** (manipulating images, baselines, or records to misrepresent findings), and **plagiarism**—destroy trust directly. Yet across large research portfolios, **questionable research practices (QRPs)** often distort published literature more pervasively because they operate within nominal statistical workflows:

- **p-hacking / analytic flexibility:** Testing multiple endpoints, covariate subsets, or outlier exclusions until $p < \alpha$ without multiplicity correction.
- **HARKing (Hypothesizing After the Results are Known):** Presenting an exploratory post-hoc pattern as an a priori confirmatory test.
- **File-drawer publication bias:** Publishing statistically significant positive findings with high probability while suppressing null or negative replications.

Pre-registration, locked analysis plans, and mandatory reporting of all primary outcomes convert hidden flexibility into auditable confirmatory evidence.

## 2. Bayesian Positive Predictive Value (Ioannidis Framework) and Multiplicity

In a scientific field where the prior ratio of true hypotheses to false hypotheses is $R = P(H_1) / P(H_0)$ (so prior probability is $R / (1 + R)$), suppose studies test with Type I error $\alpha$ and statistical power $1 - \beta$. Without analytical bias, the **Positive Predictive Value (PPV)**—the posterior probability that a statistically significant claim is actually true—is:

$$\text{PPV}_0 = \frac{(1 - \beta)\,R}{(1 - \beta)\,R + \alpha}.$$

Now introduce analytical or reporting **bias parameter $u \in [0, 1]$**, representing the fraction of non-significant findings (both missed true effects $\beta R$ and true nulls $1 - \alpha$) that are pushed across the significance threshold via selective analysis, post-hoc subgrouping, or selective reporting. The biased PPV becomes:

$$\text{PPV}(R, \alpha, \beta, u) = \frac{(1 - \beta)\,R + u\,\beta\,R}{(1 - \beta)\,R + \alpha + u\,\beta\,R + u\,(1 - \alpha)}.$$

Notice two sharp implications:
1. When prior odds $R$ are low (exploratory screening or high-dimensional biomarker discovery, e.g., $R = 0.10$), even an unbiased well-powered study ($\alpha = 0.05$, $1 - \beta = 0.80$) reaches only $\text{PPV}_0 = \frac{0.080}{0.080 + 0.050} = 0.615$—nearly $38.5\%$ of nominal positives are false!
2. When bias $u = 0.25$ enters at $R = 0.10$, $\text{PPV}$ collapses to $\frac{0.080 + 0.005}{0.080 + 0.050 + 0.005 + 0.2375} = 0.228$ ($77.2\%$ false discovery!).

Separately, testing $m$ independent null hypotheses at nominal threshold $\alpha$ without correction inflates the **Family-Wise Error Rate (FWER)**:

$$\text{FWER} = 1 - (1 - \alpha)^m.$$

Under **Bonferroni correction**, setting per-test threshold $\alpha_{\text{adj}} = \alpha / m$ bounds $\text{FWER} \le \alpha$.

Finally, under **publication bias**, if positive findings are published with odds ratio $\omega_{\text{pub}} = \frac{P(\text{pub} \mid \text{sig}) / (1 - P(\text{pub} \mid \text{sig}))}{P(\text{pub} \mid \text{null}) / (1 - P(\text{pub} \mid \text{null}))}$, an apparent literature positive fraction $f_{\text{lit}}$ can arise even when true underlying replication success is much lower. If significant results publish with probability $q_1$ and null results publish with probability $q_0 < q_1$, observed positive share among published papers is:

$$f_{\text{obs}} = \frac{q_1\,p_{\text{sig}}}{q_1\,p_{\text{sig}} + q_0\,(1 - p_{\text{sig}})}.$$

## 3. Worked Example: Bias Collapse of PPV and Publication Selection

Consider a translational assay literature with pre-study odds $R = 0.25$ ($20\%$ prior true rate), $\alpha = 0.05$, and statistical power $1 - \beta = 0.80$ ($\beta = 0.20$):

1. **Unbiased PPV ($u = 0$):**
   $$\text{PPV}_0 = \frac{0.80 \times 0.25}{0.80 \times 0.25 + 0.05} = \frac{0.200}{0.250} = 0.800 \quad (80.0\%).$$
2. **With $u = 0.20$ analytical/reporting bias:**
   Numerator $= 0.200 + 0.20(0.20)(0.25) = 0.210$.
   Denominator $= 0.200 + 0.050 + 0.010 + 0.20(0.95) = 0.450$.
   Thus $\text{PPV} = 0.210 / 0.450 = 0.4667$ ($46.67\%$), dropping below $50\%$ solely from QRP bias.
3. **Multiplicity check:** Running $m = 8$ unadjusted endpoint comparisons at $\alpha = 0.05$ inflates $\text{FWER} = 1 - (0.95)^8 = 0.3366$ ($33.66\%$).
4. **Publication filter:** If only $p_{\text{sig}} = 0.25$ of all conducted studies are truly significant, and $q_1 = 0.90$ of significant studies publish versus $q_0 = 0.15$ of null studies, the published literature displays $f_{\text{obs}} = \frac{0.90(0.25)}{0.90(0.25) + 0.15(0.75)} = \frac{0.225}{0.3375} = 0.6667$ ($66.7\%$ apparent positive rate).

## 4. Model Assumptions and Scope Boundaries

The Ioannidis PPV equation treats bias $u$ as symmetric across missed true positives and true nulls and discretizes significance at a single binary threshold $\alpha$. Real Bayesian evidence synthesis incorporates exact likelihood ratios and continuous effect-size shrinkage. All scenarios are synthetic analytical exercises; legal misconduct proceedings and clinical regulatory audits are outside course scope.
