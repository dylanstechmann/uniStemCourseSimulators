# Target Perturbation, Functional Genetic Screens, and Multiple-Testing Control

**Course:** Drug Discovery and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading for educational and preclinical modeling only, with no clinical trial, regulatory submission or FDA/EMA approval, prescribing, medical-advice, commercialization, or human dosing claims.

## 1. Functional Target Perturbation and Effect-Size Scaling

Preclinical target validation tests whether perturbing a candidate gene or protein alters a disease-relevant cellular phenotype beyond background assay noise. In arrayed or pooled CRISPR-Cas9 knockout and RNA interference (RNAi) screens, raw readouts such as normalized guide-RNA (sgRNA) abundance or viability luminescence span orders of magnitude with multiplicative biological variance. The $\log_2$ fold change ($\text{LFC}$) converts ratios into symmetric additive shifts:

$$\text{LFC} = \log_2\!\left(\frac{\mu_{\text{treat}}}{\mu_{\text{ctrl}}}\right),$$

where $\mu_{\text{treat}}$ and $\mu_{\text{ctrl}}$ denote depth-normalized mean abundances (counts per million plus a stabilizing pseudocount $c_0$). Thus $\text{LFC} = -2.0$ indicates fourfold depletion, whereas $\text{LFC} = +1.0$ indicates twofold enrichment.

Fold change alone cannot separate reproducible perturbation from noisy dispersion. To incorporate replicate variance across biological batches or independent guides targeting one locus, preclinical screens use the strictly standardized mean difference ($\text{SSMD}$):

$$\text{SSMD} = \frac{\mu_{\text{treat}} - \mu_{\text{ctrl}}}{\sqrt{\sigma_{\text{treat}}^2 + \sigma_{\text{ctrl}}^2 - 2\,\text{Cov}(\text{treat}, \text{ctrl})}}.$$

For unpaired arms ($\text{Cov} = 0$) with standard deviations $\sigma_1$ and $\sigma_2$, the denominator reduces to $\sqrt{\sigma_1^2 + \sigma_2^2}$, whereas for paired plate-matched differences $d_i = X_{\text{treat},i} - X_{\text{ctrl},i}$ with mean $\bar{d}$ and standard deviation $s_d$, $\text{SSMD} = \bar{d} / s_d$. Target hits typically require $|\text{LFC}| \ge 1.0$ and $|\text{SSMD}| \ge 3.0$ across multiple non-overlapping guides.

## 2. First-Principles Derivation: Paired SSMD Variance Gain, BH FDR Control, and Sequential Bayesian Updating

### 2.1 Paired vs. Unpaired Difference Variance and SSMD Amplification

Consider an arrayed functional screen run across $n$ independent biological plate batches where each batch $i \in \{1, \dots, n\}$ contains both a target-perturbed arm $X_{t,i}$ and a matched non-targeting control arm $X_{c,i}$. Because wells on the same plate share passage age, incubator humidity, and reagent lot, we decompose each observation into a shared batch effect $B_i \sim (0, \sigma_B^2)$ and independent arm-specific residual errors $\varepsilon_{t,i} \sim (0, \sigma_{\varepsilon,t}^2)$ and $\varepsilon_{c,i} \sim (0, \sigma_{\varepsilon,c}^2)$:

$$X_{t,i} = \mu_t + B_i + \varepsilon_{t,i}, \qquad X_{c,i} = \mu_c + B_i + \varepsilon_{c,i}.$$

The marginal variances are $\sigma_t^2 = \sigma_B^2 + \sigma_{\varepsilon,t}^2$ and $\sigma_c^2 = \sigma_B^2 + \sigma_{\varepsilon,c}^2$, while the cross-arm covariance is $\text{Cov}(X_{t,i}, X_{c,i}) = \text{Var}(B_i) = \sigma_B^2 = \rho\,\sigma_t \sigma_c$, where $\rho \in [0, 1)$ is the inter-arm batch correlation. Taking the paired difference $d_i = X_{t,i} - X_{c,i}$ cancels $B_i$ identically:

$$\text{Var}(d_i) = \text{Var}(X_{t,i}) + \text{Var}(X_{c,i}) - 2\,\text{Cov}(X_{t,i}, X_{c,i}) = \sigma_t^2 + \sigma_c^2 - 2\rho\,\sigma_t \sigma_c = \sigma_{\varepsilon,t}^2 + \sigma_{\varepsilon,c}^2.$$

In the homoscedastic special case $\sigma_t = \sigma_c = \sigma$, the unpaired denominator is $\sqrt{2}\,\sigma$ whereas the paired denominator is $\sqrt{2(1 - \rho)}\,\sigma$. Consequently, the exact ratio of paired to unpaired $|\text{SSMD}|$ is

$$\frac{|\text{SSMD}_{\text{paired}}|}{|\text{SSMD}_{\text{unpaired}}|} = \frac{1}{\sqrt{1 - \rho}}.$$

When shared batch drift accounts for $\rho = 0.75$ of total variance, plate-matched pairing doubles $|\text{SSMD}|$ ($1/\sqrt{0.25} = 2.00$) without adding a single extra well. Ignoring pairing in an arrayed screen leaves $\sigma_B^2$ inside the denominator and masks genuine biological targets.

### 2.2 Multiple-Hypothesis Testing and Derivation of the Benjamini–Hochberg Bound

Genome-scale perturbation libraries evaluate $m \sim 10^4$ hypotheses simultaneously, of which an unknown number $m_0 = \pi_0 m$ are true nulls ($H_{0,j}$) and $m_1 = m - m_0 = \pi_1 m$ are true causal targets ($H_{1,j}$). Controlling the family-wise error rate ($\text{FWER} = P(V \ge 1)$, where $V$ is the count of false rejections) via the Bonferroni threshold $\alpha_{\text{adj}} = \alpha / m$ follows from Boole's union bound $P\left(\bigcup_{j \in \mathcal{H}_0} \{p_j \le \alpha/m\}\right) \le m_0 \cdot (\alpha/m) \le \alpha$. While strict, Bonferroni severely inflates false negatives in exploratory discovery.

Instead, screeners bound the expected false discovery proportion ($\text{FDP} = V / \max(R, 1)$, where $R$ is total rejections):

$$\text{FDR} = \mathbb{E}[\text{FDP}] = \mathbb{E}\!\left[\frac{V}{\max(R, 1)}\right].$$

Let sorted $p$-values be $p_{(1)} \le p_{(2)} \le \dots \le p_{(m)}$. Suppose a fixed threshold $t \in (0, 1)$ rejects $R(t) = \sum_{j=1}^m \mathbf{1}\{p_j \le t\}$ hypotheses. Under calibrated continuous nulls $p_j \sim \text{Uniform}(0, 1)$ for $j \in \mathcal{H}_0$, the expected number of false discoveries is $\mathbb{E}[V(t)] = m_0 t \le m t$. Setting the conservative plug-in ratio $\widehat{\text{FDP}}(t) = \frac{m t}{R(t)}$ equal to target ceiling $q$ and evaluating at the observed order statistics $t = p_{(k)}$ (where $R(p_{(k)}) = k$) gives the exact Benjamini–Hochberg (BH) step-up inequality:

$$\frac{m\,p_{(k)}}{k} \le q \iff p_{(k)} \le \frac{k}{m}\,q.$$

Selecting the largest rank $k^*$ satisfying this condition rejects hypotheses $1, \dots, k^*$. To assign every gene an individual FDR-adjusted score ($q$-value) that preserves rank ordering, define the smallest $q$ at which hypothesis $i$ would be rejected. Because hypothesis $i$ is rejected whenever any larger rank $j \ge i$ satisfies $\frac{m}{j} p_{(j)} \le q$, the exact BH adjusted $q$-value is

$$q_{(i)} = \min_{j \ge i}\!\left(\frac{m}{j}\,p_{(j)}\right),$$

which computes recursively from the largest rank downward:

$$q_{(m)} = p_{(m)}, \qquad q_{(i)} = \min\!\left(q_{(i+1)},\;\frac{m}{i}\,p_{(i)}\right).$$

Under independence (or positive regression dependency on a subset, PRDS), conditioning on the remaining $m - 1$ $p$-values via the Benjamini–Hochberg induction proves that $\mathbb{E}[\text{FDP}] = \frac{m_0}{m}\,q = \pi_0\,q \le q$. Notice that if raw ratios $\frac{m}{i} p_{(i)}$ dip below a predecessor—for instance, rank 3 yields $0.095$ while rank 2 yielded $0.105$—the backward minimum pulls $q_{(2)}$ down to $0.095$, ensuring monotonicity and rejecting both ranks at $q = 0.10$.

### 2.3 Bayesian Prior Updating, Genetic Odds-Ratio Enrichment, and Two-Stage Rescue PPV

A low $p$-value or passing BH $q$-value does not guarantee high posterior certainty that a hit is a true causal target when the prior probability $\pi_1 = P(H_1)$ is small. Expressing Bayes' theorem in odds form clarifies both single-stage screening and orthogonal validation. Let prior odds be $O_0 = \frac{\pi_1}{1 - \pi_1}$. For a primary test with statistical power (sensitivity) $1 - \beta_1 = P(\text{hit}_1 \mid H_1)$ and false-positive rate $\alpha_1 = P(\text{hit}_1 \mid H_0)$, the primary likelihood ratio is $\text{LR}_1 = \frac{1 - \beta_1}{\alpha_1}$. Multiplying prior odds by $\text{LR}_1$ yields posterior odds $O_1 = O_0\,\text{LR}_1$, and converting back to probability gives the single-stage positive predictive value ($\text{PPV}_1$):

$$\text{PPV}_1 = \frac{O_1}{1 + O_1} = \frac{(1 - \beta_1)\,\pi_1}{(1 - \beta_1)\,\pi_1 + \alpha_1\,(1 - \pi_1)}.$$

When human genetic association studies (such as loss-of-function burden or Mendelian loci) provide an independent enrichment odds ratio $\text{OR}_{\text{gen}} > 1$ for a candidate target class before screening, the prior odds shift multiplicatively from baseline $O_{\text{base}}$ to $O_{\text{gen}} = \text{OR}_{\text{gen}}\,O_{\text{base}}$, directly raising the starting $\pi_1 = O_{\text{gen}} / (1 + O_{\text{gen}})$.

Now suppose primary hits enter an independent orthogonal secondary assay—most rigorously, cDNA rescue expressing an sgRNA-resistant silent mutant of the candidate gene—with sensitivity $1 - \beta_2$ and false-positive rate $\alpha_2$ (likelihood ratio $\text{LR}_2 = \frac{1 - \beta_2}{\alpha_2}$). Under conditional independence of assay errors given true target status, Bayes' rule chains multiplicatively:

$$O_{\text{post}} = O_0 \cdot \text{LR}_1 \cdot \text{LR}_2 = \frac{\pi_1}{1 - \pi_1} \cdot \frac{1 - \beta_1}{\alpha_1} \cdot \frac{1 - \beta_2}{\alpha_2}, \qquad \text{PPV}_2 = \frac{O_{\text{post}}}{1 + O_{\text{post}}}.$$

Even when a genome-wide screen starts at $\pi_1 = 0.010$ ($O_0 = 1/99$) where unadjusted $\alpha_1 = 0.05$, $1 - \beta_1 = 0.80$ ($\text{LR}_1 = 16$) produces only $\text{PPV}_1 = \frac{16}{115} = 0.1391$ ($86.1\%$ false positives!), passing hits through a clean cDNA rescue assay ($1 - \beta_2 = 0.90$, $\alpha_2 = 0.020$, $\text{LR}_2 = 45$) multiplies posterior odds to $O_{\text{post}} = \frac{720}{99} = 7.273$, lifting $\text{PPV}_2$ to $\frac{720}{819} = 0.8791$.

## 3. Quantitative Scaling and Regime Comparison

The table below compares statistical behavior across synthetic preclinical target-discovery regimes (assuming fixed primary power $1 - \beta_1 = 0.80$ and, for two-stage validation, orthogonal rescue $\text{LR}_2 = 0.90 / 0.050 = 18.0$).

| Screening regime | Tested genes $m$ | Prior $\pi_1$ | Significance rule | Primary $\text{LR}_1$ | Single-stage $\text{PPV}_1$ | Two-stage rescue $\text{PPV}_2$ | Dominant failure risk |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- |
| Genome-wide CRISPR (naive $\alpha$) | $20{,}000$ | $0.005$ | Raw $\alpha = 0.05$ | $16.0$ | $0.0744$ | $0.591$ | Massive false-positive flood ($>92\%$ primary noise) |
| Genome-wide CRISPR (tight $\alpha$) | $20{,}000$ | $0.010$ | BH-selected $\alpha_{\text{eff}} = 0.005$ | $160.0$ | $0.618$ | $0.967$ | Copy-number toxicity mimicking essentiality |
| Focused arrayed kinase panel | $500$ | $0.040$ | BH $q^* = 0.10$ ($\alpha_{\text{eff}} = 0.020$) | $40.0$ | $0.625$ | $0.968$ | Unmodeled plate drift lowering unpaired $|\text{SSMD}|$ |
| Genetically enriched sub-library ($\text{OR}_{\text{gen}} = 4$) | $250$ | $0.143$ | Paired BH ($\alpha_{\text{eff}} = 0.020$) | $40.0$ | $0.870$ | $0.992$ | Cell-line context mismatch vs. primary tissue |
| Bonferroni FWER genome-wide | $20{,}000$ | $0.010$ | $\alpha_{\text{adj}} = 2.5 \times 10^{-6}$ | $>10^5$ | $>0.999$ | $>0.999$ | Severe false-negative loss of moderate-effect targets |

## 4. Worked Example: Synthetic Target Screen Triage

Suppose a synthetic arrayed CRISPR viability screen tests $m = 500$ metabolic kinases at BH target $q^* = 0.10$. Top-ranked raw $p$-values are $p_{(1)} = 1.20 \times 10^{-4}$, $p_{(2)} = 3.50 \times 10^{-4}$, $p_{(3)} = 5.80 \times 10^{-4}$, $p_{(4)} = 1.10 \times 10^{-3}$, and $p_{(5)} = 1.40 \times 10^{-3}$, giving non-decreasing BH ratios $\frac{m}{i}\,p_{(i)}$:
- Rank $1$: $0.0600$; Rank $2$: $0.0875$; Rank $3$: $0.09667$; Rank $4$: $0.1375$; Rank $5$: $0.1400$.

Because these ratios are already monotone, backward adjustment leaves each $q_{(i)}$ unchanged; ranks $1\text{–}3$ pass ($q_{(3)} = 0.09667 \le 0.10$) while rank $4$ fails ($0.1375 > 0.10$).

For Rank $2$, normalized abundance drops from $\mu_{\text{ctrl}} = 100.0$ ($\sigma_{\text{ctrl}} = 6.0$) to $\mu_{\text{treat}} = 25.0$ ($\sigma_{\text{treat}} = 4.0$):

$$\text{LFC} = \log_2\!\left(\frac{25.0}{100.0}\right) = -2.00, \qquad \text{SSMD} = \frac{25.0 - 100.0}{\sqrt{4.0^2 + 6.0^2}} = \frac{-75.0}{\sqrt{52}} = -10.40.$$

If plate pairing reveals positive inter-arm correlation $\rho = 0.50$ ($\text{Cov} = 0.50 \times 4.0 \times 6.0 = 12.0$), the paired denominator tightens to $\sqrt{16 + 36 - 24} = \sqrt{28} = 5.292$, raising $|\text{SSMD}_{\text{paired}}|$ from $10.40$ to $14.17$.

Finally, if prior target prevalence is $\pi_1 = 0.040$, primary power is $1 - \beta_1 = 0.85$, and effective false-positive rate is $\alpha_1 = 0.020$, the single-stage positive predictive value is

$$\text{PPV}_1 = \frac{0.85 \times 0.040}{0.85 \times 0.040 + 0.020 \times 0.960} = \frac{0.0340}{0.0532} = 0.6391.$$

Advancing Rank $2$ into an independent cDNA rescue experiment ($1 - \beta_2 = 0.90$, $\alpha_2 = 0.050$, $\text{LR}_2 = 18.0$) multiplies posterior odds from $O_1 = 0.0340 / 0.0192 = 1.771$ to $O_2 = 1.771 \times 18.0 = 31.88$, elevating $\text{PPV}_2 = 31.88 / 32.88 = 0.9696$.

## 5. Model Breakdown and Experimental Confounders

1. **CRISPR copy-number toxicity:** In aneuploid cell lines, Cas9 double-strand breaks inside amplified chromosomal amplicons cause DNA-damage arrest unrelated to gene function, producing large negative $\text{LFC}$ and $|\text{SSMD}|$ that survive BH control unless corrected for copy number or confirmed by catalytically dead dCas9 (CRISPRi).
2. **RNAi seed-sequence off-targets:** Short interfering RNAs bind $3'$ UTRs via nucleotides $2\text{–}8$ like microRNAs; distinct siRNAs sharing a seed motif can co-deplete an unintended essential gene unless rescued by RNAi-resistant cDNA.
3. **Broken BH null calibration:** Plate-edge drift or batch correlation concentrates null $p$-values near zero rather than $\text{Uniform}(0, 1)$, pushing true FDP well above the nominal BH ceiling $q^*$.
4. **Pseudocount compression and non-independent follow-up:** Large pseudocounts $c_0$ compress $|\text{LFC}|$ at low read counts, while repeating a correlated primary readout instead of an orthogonal cDNA rescue violates conditional independence in $O_2 = O_0\,\text{LR}_1\,\text{LR}_2$ and double-counts noise as confirmation.

## 6. Model Assumptions and Scope Boundaries

Benjamini–Hochberg guarantees assume calibrated null $p$-values and independence or PRDS test-statistic dependence; batch effects across microtiter plates or unmodeled copy-number amplification distort null distributions and inflate false positives. Strong genetic depletion in immortalized cell lines demonstrates cellular dependency under specific culture conditions, not whole-organism physiology, target druggability, or therapeutic safety. All numerical scenarios above are synthetic educational and preclinical models; human clinical trials, regulatory submissions (FDA/EMA), prescribing, medical advice, human dosing calculations, and commercialization are strictly excluded from this course.
