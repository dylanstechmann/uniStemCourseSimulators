# Research Integrity, Bayesian False-Discovery Rate, Multiplicity, and Publication Bias

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial execution, regulatory audit certification, or legal misconduct adjudication claims.

## 1. Scientific Misconduct vs. Questionable Research Practices

Research integrity protects the epistemic reliability of scientific claims. Core integrity violations—**fabrication** (inventing data), **falsification** (manipulating images, baselines, or records to misrepresent findings), and **plagiarism**—destroy trust directly. Yet across large research portfolios, **questionable research practices (QRPs)** often distort published literature more pervasively because they operate within nominal statistical workflows:

- **p-hacking / analytic flexibility:** Testing multiple endpoints, covariate subsets, or outlier exclusions until $p < \alpha$ without multiplicity correction.
- **HARKing (Hypothesizing After the Results are Known):** Presenting an exploratory post-hoc pattern as an a priori confirmatory test.
- **File-drawer publication bias:** Publishing statistically significant positive findings with high probability while suppressing null or negative replications.

Pre-registration, locked analysis plans, and mandatory reporting of all primary outcomes convert hidden flexibility into auditable confirmatory evidence.

## 2. First-Principles Formal Derivation: Bayesian FPRP, Competing-Team Inflation, and Multiplicity Bounds

### 2.1 Contingency-Table Derivation of Ioannidis PPV, FPRP, and the Zero-Alpha Bias Floor

Consider a research field testing hypotheses drawn from a pool where the pre-study odds of a true relationship versus a null relationship equal $R = P(H_1) / P(H_0)$. Normalizing probabilities gives exact prior shares:

$$P(H_1) = \frac{R}{R + 1}, \qquad P(H_0) = \frac{1}{R + 1}.$$

Each study evaluates a hypothesis at Type I error threshold $\alpha = P(\text{Sig} \mid H_0)$ and statistical power $1 - \beta = P(\text{Sig} \mid H_1)$. Without analytical bias ($u = 0$), joint probability masses are $P(\text{Sig}, H_1) = \frac{(1 - \beta)R}{R + 1}$ and $P(\text{Sig}, H_0) = \frac{\alpha}{R + 1}$. Applying Bayes' rule yields the unbiased **Positive Predictive Value ($\text{PPV}_0$)**:

$$\text{PPV}_0 = P(H_1 \mid \text{Sig}) = \frac{(1 - \beta)\,R}{(1 - \beta)\,R + \alpha}.$$

Now introduce analytical or reporting **bias parameter $u \in [0, 1]$**, representing the fraction of studies that would otherwise remain non-significant (missed true effects $\beta P(H_1)$ and true nulls $(1 - \alpha) P(H_0)$) that are pushed over the significance line via flexible covariate selection, selective outlier dropping, or post-hoc endpoint switching. Reallocating mass $u$ from the non-significant column into the reported-positive ($\text{Rep}+$) column gives:

$$P(\text{Rep}+, H_1) = \frac{R}{R + 1}\left[(1 - \beta) + u\,\beta\right], \qquad P(\text{Rep}+, H_0) = \frac{1}{R + 1}\left[\alpha + u\,(1 - \alpha)\right].$$

Dividing $P(\text{Rep}+, H_1)$ by total reported positives $P(\text{Rep}+) = P(\text{Rep}+, H_1) + P(\text{Rep}+, H_0)$ cancels $1 / (R + 1)$ and yields the exact **Ioannidis PPV** and its complement, the **Bayesian False Positive Report Probability ($\text{FPRP} = 1 - \text{PPV}$)**:

$$\text{PPV}(R, \alpha, \beta, u) = \frac{(1 - \beta)\,R + u\,\beta\,R}{(1 - \beta)\,R + \alpha + u\,\beta\,R + u\,(1 - \alpha)}, \qquad \text{FPRP} = \frac{\alpha + u\,(1 - \alpha)}{(1 - \beta)\,R + \alpha + u\,\beta\,R + u\,(1 - \alpha)}.$$

Two asymptotic limits prove why procedural integrity matters more than nominal $p$-value thresholds alone:

1. **Zero-alpha ceiling under persistent bias ($\alpha \to 0$ at fixed $u > 0$):**
   $$\lim_{\alpha \to 0} \text{PPV}(R, \alpha, \beta, u) = \frac{\left[(1 - \beta) + u\,\beta\right]\,R}{\left[(1 - \beta) + u\,\beta\right]\,R + u} < 1.$$
   Even lowering $\alpha$ from $0.05$ to $0.005$ or $10^{-6}$ cannot eliminate false discoveries when analytical flexibility $u > 0$ remains unchecked, because the denominator retains the irreducible bias floor $u$.
2. **Total-bias collapse ($u \to 1$):**
   $$\lim_{u \to 1} \text{PPV}(R, \alpha, \beta, u) = \frac{R}{R + 1} = P(H_1).$$
   When all non-significant results can be massaged into nominal positives, empirical testing carries zero diagnostic information above raw prior probability!

Even with **zero individual-lab bias** ($u = 0$), **multi-team priority racing** degrades literature reliability. If $n_{\text{teams}}$ independent groups test the same hypothesis and the claim enters the literature whenever *at least one* team clears $p < \alpha$, the probability of at least one true discovery becomes $1 - \beta^{n_{\text{teams}}}$ while the probability of at least one false positive inflates to $1 - (1 - \alpha)^{n_{\text{teams}}}$:

$$\text{PPV}_{\text{comp}} = \frac{R\,\left(1 - \beta^{n_{\text{teams}}}\right)}{R\,\left(1 - \beta^{n_{\text{teams}}}\right) + 1 - (1 - \alpha)^{n_{\text{teams}}}}.$$

Because $\beta^{n_{\text{teams}}}$ quickly saturates near $0$ while $1 - (1 - \alpha)^{n_{\text{teams}}}$ climbs linearly as $\approx n_{\text{teams}}\,\alpha$, intense priority competition collapses $\text{PPV}_{\text{comp}}$ unless null replications are co-published.

### 2.2 Multiplicity Inflation (Šidák, Bonferroni, FDR) and Publication-Odds Amplification

Testing $m$ independent null hypotheses simultaneously at per-test threshold $\alpha$ without multiplicity adjustment produces at least one false positive with **Family-Wise Error Rate (FWER)**:

$$\text{FWER} = 1 - P(\text{all } m \text{ nulls retained}) = 1 - (1 - \alpha)^m.$$

Inverting $\text{FWER} = \alpha_{\text{target}}$ yields the exact independent **Šidák threshold** $\alpha_{\text{Sid}} = 1 - (1 - \alpha_{\text{target}})^{1/m}$. By Bernoulli's inequality $(1 - x)^m \ge 1 - m x$ for $x \in [0, 1]$, setting $\alpha_{\text{Bonf}} = \alpha_{\text{target}} / m$ guarantees $\text{FWER} \le \alpha_{\text{target}}$ even when tests are arbitrarily correlated (requiring no independence assumption). For high-dimensional screens ($m \sim 10^3\text{–}10^5$) where strict FWER control destroys power, the **Benjamini–Hochberg procedure** sorts $p$-values $p_{(1)} \le \dots \le p_{(m)}$ and rejects up to the largest rank $k$ satisfying $p_{(k)} \le \frac{k}{m}\,q$, controlling expected False Discovery Rate $\text{FDR} = E[V / \max(R_{\text{rej}}, 1)] \le q$ instead of $\text{FWER}$.

Finally, model **file-drawer publication bias** where statistically significant results publish with probability $q_1$ and null results publish with probability $q_0 < q_1$. If fraction $p_{\text{sig}}$ of all conducted studies achieve $p < \alpha$, the observed positive share among published papers is:

$$f_{\text{obs}} = \frac{q_1\,p_{\text{sig}}}{q_1\,p_{\text{sig}} + q_0\,(1 - p_{\text{sig}})}.$$

Forming the published odds ratio isolates the exact selection distortion:

$$\frac{f_{\text{obs}}}{1 - f_{\text{obs}}} = \left(\frac{q_1}{q_0}\right)\,\frac{p_{\text{sig}}}{1 - p_{\text{sig}}}.$$

A six-fold preference for publishing positive findings ($q_1 / q_0 = 6$) directly multiplies apparent literature positive odds by six, convincing downstream readers that a noisy field is overwhelmingly reproducible.

## 3. Quantitative Scaling and Regime Comparison

The table compares five research-integrity regimes (all evaluated at nominal $\alpha = 0.05$ and study power $1 - \beta = 0.80$ unless noted):

| Synthetic Research Regime | Parameters | Resulting $\text{PPV}$ | False Positive Report Prob. ($\text{FPRP}$) | Effective False-Positive Rate | Primary Structural Integrity Remedy |
| --- | --- | ---: | ---: | ---: | --- |
| Pre-registered confirmatory | $R = 1.00,\ u = 0.05$ | $0.893$ | $0.107$ | $0.0975$ | Maintain locked protocol & open code |
| Unbiased exploratory screen | $R = 0.10,\ u = 0.00$ | $0.615$ | $0.385$ | $0.0500$ | Tighten $\alpha$ (e.g., $0.005$) & independent replication |
| Biased translational ($u = 0.20$) | $R = 0.25,\ u = 0.20$ | $0.467$ | $0.533$ | $0.2400$ | Pre-registration to drive $u \to 0$ |
| Exploratory + QRP bias ($u = 0.25$) | $R = 0.10,\ u = 0.25$ | $0.228$ | $0.772$ | $0.2875$ | Registered reports; $\alpha$-tightening alone fails |
| Competing-teams race ($n_{\text{teams}} = 6$) | $R = 0.10,\ u = 0.00$ | $0.274$ | $0.726$ | $0.2649$ | Mandatory null-result publication & registries |

Comparing rows 2 and 4 makes the diagnostic sharp: at $R = 0.10$, unbiased studies reach $\text{PPV}_0 = 0.615$ ($\text{FPRP} = 38.5\%$), whereas adding $u = 0.25$ analytical bias collapses $\text{PPV}$ to $\frac{0.080 + 0.005}{0.080 + 0.050 + 0.005 + 0.2375} = 0.2282$ ($77.2\%$ false discovery), and even six honest racing teams without null reporting suffer a $72.6\%$ false-positive rate!

## 4. Worked Example: Bias Collapse of PPV, Multiplicity, and Publication Selection

Consider a translational assay literature with pre-study odds $R = 0.25$ ($20.0\%$ prior true rate), $\alpha = 0.05$, and statistical power $1 - \beta = 0.80$ ($\beta = 0.20$):

1. **Unbiased PPV ($u = 0$):**
   $$\text{PPV}_0 = \frac{0.80 \times 0.25}{0.80 \times 0.25 + 0.05} = \frac{0.200}{0.250} = 0.8000 \quad (80.0\%).$$
2. **With $u = 0.20$ analytical/reporting bias:**
   Numerator $= 0.200 + 0.20(0.20)(0.25) = 0.210$.
   Denominator $= 0.200 + 0.050 + 0.010 + 0.20(0.95) = 0.450$.
   Thus $\text{PPV} = 0.210 / 0.450 = 0.4667$ ($46.67\%$, $\text{FPRP} = 53.33\%$), dropping below $50\%$ solely from QRP bias. Even tightening $\alpha \to 0$ at $u = 0.20$ would plateau at $\frac{0.210}{0.210 + 0.20} = 0.5122$, confirming that pre-registration ($u \to 0$) is irreplaceable.
3. **Multiplicity check:** Running $m = 8$ unadjusted endpoint comparisons at $\alpha = 0.05$ inflates $\text{FWER} = 1 - (0.95)^8 = 0.3366$ ($33.66\%$). Bonferroni restores $\text{FWER} \le 0.05$ using $\alpha_{\text{Bonf}} = 0.05 / 8 = 0.00625$ (slightly stricter than exact Šidák $\alpha_{\text{Sid}} = 1 - 0.95^{1/8} = 0.00639$).
4. **Publication filter:** If only $p_{\text{sig}} = 0.25$ of all conducted studies are truly significant, and $q_1 = 0.90$ of significant studies publish versus $q_0 = 0.15$ of null studies ($q_1 / q_0 = 6.0$), the published literature displays $f_{\text{obs}} = \frac{0.90(0.25)}{0.90(0.25) + 0.15(0.75)} = \frac{0.225}{0.3375} = 0.6667$ ($66.7\%$ apparent positive rate, $2.0$ odds versus true $1/3$ odds).

## 5. Model Breakdown and Governance Confounders

Binary Ioannidis equations capture macro-level incentives cleanly, yet five statistical and sociological confounders arise in real research audits:

- **Continuous $p$-values vs. binary dichotomization:** Treating every study as a bare pass/fail at $\alpha = 0.05$ discards evidence strength; a pre-registered finding at $p = 10^{-5}$ carries a vastly larger Bayes factor than a borderline $p = 0.048$ result.
- **Asymmetric bias across $H_0$ and $H_1$:** Real analytical flexibility often affects true nulls and underpowered true effects unequally ($u_0 \neq u_1$), and effect-size inflation (the "winner's curse") persists even when a true effect exists ($H_1$), distorting replication sample-size estimates.
- **Correlated hypotheses in multiplicity correction:** When $m$ biomarkers share a biological pathway, tests are positively correlated so exact $\text{FWER}$ lies below $1 - (1 - \alpha)^m$, making Bonferroni overly conservative while still preserving valid upper-bound control.
- **Unobservable prior odds $R$:** Pre-study odds $R$ cannot be measured directly from published data alone; as explored in model-identifiability analysis, high $(R, u)$ and low $(R, u)$ literatures can produce identical observed $\text{PPV}$ at a single $\alpha$.
- **Strategic gaming of surrogate metrics:** Mandating raw open-data badges or nominal checklists without verifying locked timestamps and primary-endpoint concordance can shift bias from $p$-hacking into covert outcome-switching before registration.

## 6. Scope Boundaries

All prior odds, bias fractions, multiplicity counts, and publication probabilities above are synthetic analytical exercises designed to illustrate epistemic reliability. Clinical trial auditing, regulatory Good Laboratory Practice inspections, and institutional or legal research-misconduct adjudication procedures are strictly excluded from course scope.
