# Off-Target Editing Detection: Binomial Sequencing Sensitivity, UMI Collapsing, and Statistical Power

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Binomial Detection Probability and Minimum Sequencing Depth

Amplicon next-generation sequencing (NGS) screens candidate off-target loci by counting variant reads $X$ out of $n$ independent aligned molecules. Assuming independent sampling at a true off-target variant allele fraction (VAF) $p_{\text{true}}$ in the absence of sequencing error, $X \sim \text{Binomial}(n, p_{\text{true}})$. The probability of detecting at least one variant read ($X \ge 1$) is:

$$P(X \ge 1 \mid n, p_{\text{true}}) = 1 - (1 - p_{\text{true}})^n.$$

To guarantee detection power $1 - \alpha$ (e.g., $95\%$ power when $\alpha = 0.05$) at a target VAF sensitivity floor $p_{\text{true}}$, solving $(1 - p_{\text{true}})^n \le \alpha$ yields the minimum required independent read depth:

$$n_{\min} = \left\lceil \frac{\ln(\alpha)}{\ln(1 - p_{\text{true}})} \right\rceil \approx \frac{-\ln(\alpha)}{p_{\text{true}}}.$$

For $\alpha = 0.05$, $-\ln(0.05) = 2.9957 \approx 3.0$, producing the classic **rule of three**: observing $X = 0$ variant reads in $n$ independent reads places an approximate one-sided $95\%$ upper confidence bound on true off-target frequency of $p_{\text{upper},95} = 1 - 0.05^{1/n} \approx 3/n$. Thus $n = 300$ reads can only exclude $p_{\text{true}} \ge 1.0\%$, whereas excluding $p_{\text{true}} \ge 0.1\%$ ($10^{-3}$) requires $n \ge 2995$ independent molecules.

## 2. Background Error Floors, Statistical Contrast, and UMI Collapsing

Real short-read sequencers exhibit base-substitution and polymerase indel background error rate $p_{\text{err}}$ (often $0.05\%\text{–}0.2\%$). When $p_{\text{true}}$ approaches or falls below $p_{\text{err}}$, requiring $X \ge 1$ fails because mock-control samples also generate false-positive reads. Comparing treated sample $(X_t, n_t)$ against untreated mock control $(X_c, n_c)$ under pooled variance uses the two-proportion $Z$-statistic (with pooled proportion $\hat{p} = (X_t + X_c)/(n_t + n_c)$):

$$Z = \frac{\hat{p}_t - \hat{p}_c}{\sqrt{\hat{p}(1 - \hat{p})\left(\frac{1}{n_t} + \frac{1}{n_c}\right)}}.$$

Crucially, raw PCR-amplified read counts $N_{\text{raw}}$ are **not** independent template molecules: if each unique genomic template is tagged with a Unique Molecular Identifier (UMI) before PCR and yields $c_{\text{dup}}$ average PCR duplicates, the effective independent molecule count is only $n_{\text{UMI}} = N_{\text{raw}} / c_{\text{dup}}$. Treating $N_{\text{raw}}$ as independent molecules falsely inflates $Z$ by $\sqrt{c_{\text{dup}}}$ and understates $p_{\text{upper},95}$ by $c_{\text{dup}}$-fold.

## 3. Worked Example: Synthetic Depth Sizing, Rule-of-Three Bound, and UMI Correction

Suppose an off-target amplicon panel aims for $95\%$ power ($\alpha = 0.05$) to detect a $p_{\text{true}} = 0.0015$ ($0.15\%$) edit in an error-free UMI-collapsed assay, while a separate UMI library sequences $N_{\text{raw}} = 24{,}000$ reads with mean PCR duplication factor $c_{\text{dup}} = 8.0$ and finds $0$ edited UMI families.

1. **Minimum independent depth for $p_{\text{true}} = 0.0015$ at $95\%$ power:**
   $$n_{\min} = \frac{\ln(0.05)}{\ln(1 - 0.0015)} = \frac{-2.99573}{-0.0015011} = 1995.7 \implies 1996\text{ independent molecules}.$$
2. **Impact of UMI collapsing on the $95\%$ upper confidence bound:**
   Effective independent molecule count is $n_{\text{UMI}} = 24{,}000 / 8.0 = 3000$.
   Exact $95\%$ upper bound is $p_{\text{upper},95} = 1 - 0.05^{1/3000} = 9.981 \times 10^{-4}$ ($0.0998\%$, rule-of-three $3/3000 = 0.0010$). Had the analyst mistakenly used raw reads $N_{\text{raw}} = 24{,}000$, the reported bound would be $1.248 \times 10^{-4}$—an $8$-fold anti-conservative under-estimate of off-target risk.
3. **Two-proportion contrast:** Comparing $\hat{p}_t = 24/4000 = 0.0060$ against mock $\hat{p}_c = 6/4000 = 0.0015$ gives $\hat{p} = 30/8000 = 0.00375$, $\text{SE} = \sqrt{0.00375(0.99625)(2/4000)} = 1.3667 \times 10^{-3}$, and $Z = (0.0060 - 0.0015)/1.3667 \times 10^{-3} = 3.293$.

## 4. Model Assumptions and Scope Boundaries

Binomial read modeling assumes uniform primer amplification efficiency between edited and unedited alleles (neglecting large-deletion primer-site dropout) and identical error rates across mock and treated libraries. All sequencing figures are synthetic statistical models; clinical off-target clearance criteria, human biopsy genomics, and regulatory IND safety filings are strictly excluded.
