# Target Perturbation, Functional Genetic Screens, and Multiple-Testing Control

**Course:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, regulatory approval, commercialization, or human dosing claims.

## 1. Functional Target Perturbation and Effect-Size Scaling

Preclinical target validation begins by testing whether perturbing a candidate gene or protein alters a disease-relevant cellular phenotype beyond background assay noise. In arrayed or pooled CRISPR-Cas9 knockout and RNA interference (RNAi) screens, raw readouts such as normalized guide-RNA (sgRNA) abundance or cell-viability luminescence are commonly transformed onto a logarithmic scale. The $\log_2$ fold change ($\text{LFC}$) between perturbed and reference populations is defined as

$$\text{LFC} = \log_2\!\left(\frac{\mu_{\text{treat}}}{\mu_{\text{ctrl}}}\right),$$

where $\mu_{\text{treat}}$ and $\mu_{\text{ctrl}}$ denote mean normalized abundances after sequencing-depth normalization (for example, counts per million plus a stabilizing pseudocount). A $\text{LFC} = -2.0$ indicates a fourfold depletion relative to control, whereas $\text{LFC} = +1.0$ indicates twofold enrichment.

Fold change alone cannot distinguish reproducible biological perturbation from noisy variance. To incorporate variance across biological replicates or independent sgRNA guides targeting the same locus, preclinical screening uses the strictly standardized mean difference ($\text{SSMD}$):

$$\text{SSMD} = \frac{\mu_{\text{treat}} - \mu_{\text{ctrl}}}{\sqrt{\sigma_{\text{treat}}^2 + \sigma_{\text{ctrl}}^2 - 2\,\text{Cov}(\text{treat}, \text{ctrl})}}.$$

For unpaired independent arms ($\text{Cov} = 0$) with standard deviations $\sigma_1$ and $\sigma_2$, the denominator reduces to $\sqrt{\sigma_1^2 + \sigma_2^2}$, whereas for paired plate-matched differences $d_i$ with sample mean $\bar{d}$ and standard deviation $s_d$, $\text{SSMD} = \bar{d} / s_d$. A target-level hit typically requires both substantial magnitude ($|\text{LFC}| \ge 1.0$) and high $|\text{SSMD}| \ge 3.0$ across multiple non-overlapping guides to rule out single-guide off-target cleavage or seed-sequence RNAi artifacts.

## 2. Multiple-Hypothesis Testing and Benjamini–Hochberg FDR Control

Genome-scale perturbation libraries evaluate $m \sim 10^4$ hypotheses simultaneously. Controlling the family-wise error rate (FWER) via Bonferroni correction ($\alpha_{\text{adj}} = \alpha / m$) preserves high specificity at the cost of severe false-negative inflation in exploratory target discovery. Instead, screeners bound the expected proportion of false discoveries among rejected hypotheses—the false discovery rate ($\text{FDR}$)—using the Benjamini–Hochberg (BH) step-up procedure.

Given sorted $p$-values $p_{(1)} \le p_{(2)} \le \dots \le p_{(m)}$ across $m$ tested targets and target false-discovery ceiling $q \in (0, 1)$, the BH rule finds the largest rank $k$ satisfying

$$p_{(k)} \le \frac{k}{m}\,q,$$

and rejects hypotheses $1, \dots, k$. Equivalently, the step-up BH adjusted $p$-value ($q$-value) is computed recursively from largest rank downward:

$$q_{(m)} = p_{(m)}, \qquad q_{(i)} = \min\!\left(q_{(i+1)},\;\frac{m}{i}\,p_{(i)}\right).$$

Monotonic enforcement from $i = m$ down to $i = 1$ guarantees that a target with a smaller raw $p$-value never receives a larger adjusted $q$-value. Under independence or positive regression dependency among tests, $\mathbb{E}[\text{FDP}] \le \frac{m_0}{m} q \le q$, where $m_0$ is the unknown count of true null genes.

## 3. Bayesian Prior Updating and Positive Predictive Value

A statistically significant BH $q$-value does not imply high probability that a perturbed gene is a true causal target when the prior probability $\pi_1 = P(H_1)$ of genuine target causality is low. By Bayes' theorem, for a two-sided test with significance threshold $\alpha$ and statistical power $1 - \beta$, the positive predictive value ($\text{PPV}$) of a screen hit is

$$\text{PPV} = P(H_1 \mid \text{reject } H_0) = \frac{(1 - \beta)\,\pi_1}{(1 - \beta)\,\pi_1 + \alpha\,(1 - \pi_1)}.$$

When a genome-wide screen interrogates $m = 20{,}000$ genes where only $\pi_1 = 0.01$ ($200$ genes) truly drive the pathway, testing at $\alpha = 0.05$ with power $1 - \beta = 0.80$ yields $\text{PPV} = \frac{0.80 \times 0.01}{0.80 \times 0.01 + 0.05 \times 0.99} = 0.1391$, meaning roughly $86\%$ of unadjusted $\alpha = 0.05$ hits are false positives! Orthogonally validating candidates with a secondary rescue experiment (cDNA complementation resistant to the sgRNA) shifts the posterior odds via the likelihood ratio $\text{LR} = (1 - \beta_2) / \alpha_2$, rapidly concentrating evidence on genuine causal nodes.

## 4. Worked Example: Synthetic Target Screen Triage

Suppose a synthetic arrayed CRISPR viability screen tests $m = 500$ metabolic kinases at BH target $q^* = 0.10$. Five top-ranked genes produce raw $p$-values: $p_{(1)} = 1.20 \times 10^{-4}$, $p_{(2)} = 3.50 \times 10^{-4}$, $p_{(3)} = 5.80 \times 10^{-4}$, $p_{(4)} = 1.10 \times 10^{-3}$, and $p_{(5)} = 1.40 \times 10^{-3}$. Computing raw BH ratios $\frac{m}{i} p_{(i)}$:
- Rank $1$: $500 \times 1.20 \times 10^{-4} = 0.0600$.
- Rank $2$: $(500/2) \times 3.50 \times 10^{-4} = 0.0875$.
- Rank $3$: $(500/3) \times 5.80 \times 10^{-4} = 0.09667$.
- Rank $4$: $(500/4) \times 1.10 \times 10^{-3} = 0.1375$.
- Rank $5$: $(500/5) \times 1.40 \times 10^{-3} = 0.1400$.

Since $q_{(3)} = 0.09667 \le 0.10$ while $q_{(4)} = 0.1375 > 0.10$, ranks $1$ through $3$ pass BH FDR control at $10\%$. For Rank $2$, suppose normalized signal drops from $\mu_{\text{ctrl}} = 100.0$ ($\sigma_{\text{ctrl}} = 6.0$) to $\mu_{\text{treat}} = 25.0$ ($\sigma_{\text{treat}} = 4.0$):
$$\text{LFC} = \log_2\!\left(\frac{25.0}{100.0}\right) = -2.00, \qquad \text{SSMD} = \frac{25.0 - 100.0}{\sqrt{4.0^2 + 6.0^2}} = \frac{-75.0}{\sqrt{52}} = -10.40.$$
Finally, if prior target prevalence is $\pi_1 = 0.040$, power is $1 - \beta = 0.85$, and effective false-positive rate is $\alpha = 0.020$, then $\text{PPV} = \frac{0.85 \times 0.040}{0.85 \times 0.040 + 0.020 \times 0.960} = \frac{0.0340}{0.0532} = 0.6391$.

## 5. Model Assumptions and Scope Boundaries

Benjamini–Hochberg guarantees assume valid null $p$-value calibration and well-behaved test-statistic dependence; batch effects across microtiter plates or unmodeled copy-number amplification in CRISPR screens distort null distributions and inflate false positives. Strong genetic depletion in immortalized cell lines does not automatically translate to whole-organism physiology or therapeutic safety. All numerical scenarios above are synthetic pedagogical models; clinical trial endpoints, human dosing, regulatory submissions, and commercial deployment are excluded from this course.
