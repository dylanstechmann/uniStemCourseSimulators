# Multiple-Testing Control: Bonferroni FWER & Benjamini-Hochberg FDR

## Learning aims

Modern genomics routinely tests $m = 20{,}000$ genes in RNA-seq, $m = 10^{6}$ single-nucleotide variants in GWAS, or $m = 4.5 \times 10^{5}$ methylation loci in one experiment. Evaluating every test at an unadjusted nominal significance threshold $\alpha = 0.05$ guarantees an avalanche of false discoveries even under a completely null biology: with $20{,}000$ truly null genes, $0.05 \times 20{,}000 = 1{,}000$ genes will achieve $p \le 0.05$ purely by chance. This module derives Family-Wise Error Rate (FWER) control via the Bonferroni and Šidák corrections, contrasts FWER with False Discovery Rate (FDR), derives the Benjamini-Hochberg (BH) step-up procedure and BH-adjusted $q$-values, and examines dependence and $p$-value calibration diagnostics.

## Confusion matrix of simultaneous hypothesis testing

Suppose $m$ hypotheses $H_{0,1}, \dots, H_{0,m}$ are tested simultaneously, of which $m_0$ are truly null and $m_1 = m - m_0$ are truly non-null. Let $R$ be the total number of rejected hypotheses, split into $V$ **false positives** (Type I errors among the $m_0$ nulls) and $S$ **true positives** ($R = V + S$). Two distinct global error rates govern discovery lists:

1. **Family-Wise Error Rate (FWER):** the probability of making *at least one* false rejection anywhere in the family:

$$\mathrm{FWER} = P(V \ge 1).$$

2. **False Discovery Rate (FDR):** the expected *proportion* of false discoveries among all rejected hypotheses (defining $V / R = 0$ whenever $R = 0$):

$$\mathrm{FDR} = \mathbb{E}\!\left[\frac{V}{\max(R, 1)}\right] = \mathbb{E}\!\left[\frac{V}{R} \,\Big|\, R > 0\right] P(R > 0).$$

When all hypotheses are null ($m_0 = m$), every rejection is false ($V = R$), so $\mathrm{FDR} = P(R > 0) = \mathrm{FWER}$. Whenever many true signals exist ($m_1 \gg 0$), however, controlling FWER at $0.05$ sacrifices immense statistical power to prevent even a single false positive out of hundreds of true hits, whereas controlling FDR at $q = 0.05$ accepts an expected $5\%$ false-discovery fraction among reported hits while retaining high discovery power.

## Derivation: Bonferroni union bound and Benjamini-Hochberg step-up control

### 1. Bonferroni and Šidák FWER bounds

Let $A_i = \{p_i \le \alpha_{\mathrm{adj}}\}$ denote the event of falsely rejecting true null hypothesis $i \in \mathcal{I}_0$ (where $|\mathcal{I}_0| = m_0 \le m$). Under calibrated null $p$-values satisfying $P(p_i \le t) \le t$, Boole's inequality (the union bound) holds **without any independence assumption**:

$$\begin{aligned}
\mathrm{FWER} &= P\!\left(\bigcup_{i \in \mathcal{I}_0} A_i\right)
               \le \sum_{i \in \mathcal{I}_0} P(A_i)
               \le m_0 \alpha_{\mathrm{adj}} \le m \alpha_{\mathrm{adj}}.
\end{aligned}$$

Setting the per-test threshold to $\alpha_{\mathrm{Bonf}} = \alpha / m$ therefore guarantees $\mathrm{FWER} \le \alpha$ for *arbitrary* correlation structures across genes. Under strict independence of all $m$ null tests, the exact global Type I error rate at per-test threshold $\alpha_0$ is $1 - (1 - \alpha_0)^m$, yielding the Šidák threshold $\alpha_{\mathrm{Sidak}} = 1 - (1 - \alpha)^{1/m}$, which closely tracks $\alpha / m$ when $\alpha$ is small.

### 2. Benjamini-Hochberg (BH) step-up procedure

Sort the $m$ observed $p$-values in ascending order:

$$p_{(1)} \le p_{(2)} \le \cdots \le p_{(m)}.$$

For a target FDR level $q \in (0, 1)$, compare each ordered $p$-value against the linear rank threshold

$$p_{\mathrm{crit}}(k) = \frac{k}{m}\, q, \qquad k = 1, 2, \dots, m.$$

The BH rule finds the **largest** rank $k^*$ satisfying $p_{(k^*)} \le (k^* / m) q$, and rejects *all* hypotheses $1, 2, \dots, k^*$—even if an earlier rank $j < k^*$ transiently exceeded $(j / m) q$! Notice why this is called a **step-up** procedure: you scan downward from $k = m$ to $k = 1$ and stop at the first crossing.

Why does $p_{(k)} \le (k / m) q$ control FDR? Suppose a fixed threshold $t$ yields $R(t)$ rejections. Under uniform null $p$-values, the expected number of false positives at threshold $t$ is $\mathbb{E}[V(t)] = m_0 t \le m t$. Replacing the unknown ratio $V(t) / R(t)$ by the plug-in estimate $\widehat{\mathrm{FDP}}(t) = m t / R(t)$ and demanding $\widehat{\mathrm{FDP}}(p_{(k)}) \le q$ gives

$$\begin{aligned}
\frac{m \, p_{(k)}}{k} &\le q \iff p_{(k)} \le \frac{k}{m} q.
\end{aligned}$$

Benjamini and Hochberg proved rigorously that under independence (and later Benjamini and Yekutieli proved under positive regression dependence on a subset, PRDS), this step-up rule achieves exact bound $\mathrm{FDR} \le (m_0 / m) q \le q$. Equivalently, **BH-adjusted $p$-values** (often reported as `padj` or $q$-values) enforce monotonicity from rank $m$ down to $1$:

$$\begin{aligned}
\tilde{p}_{(m)} &= \min\!\big(1,\; p_{(m)}\big), \\
\tilde{p}_{(k)} &= \min\!\left(\tilde{p}_{(k+1)},\; \frac{m}{k}\, p_{(k)}\right), \qquad k = m-1, \dots, 1.
\end{aligned}$$

Under arbitrary *negative* or adversarial dependence across tests, the Benjamini-Yekutieli (BY) procedure replaces $q$ by $q / H_m$, where $H_m = \sum_{j=1}^{m} 1/j \approx \ln m + 0.5772$ is the $m$-th harmonic number.

## Fully worked example

Consider a synthetic screen of $m = 10$ candidate genes tested at target FWER $\alpha = 0.05$ and target FDR $q = 0.05$, returning sorted raw $p$-values:

$$p_{(1 \dots 10)} = [0.001,\; 0.004,\; 0.014,\; 0.019,\; 0.024,\; 0.042,\; 0.18,\; 0.35,\; 0.61,\; 0.88].$$

1. **Unadjusted testing at $\alpha = 0.05$:** six genes ($k = 1 \dots 6$) have $p \le 0.05$, with no family-level control. Under complete global null, $\mathrm{FWER} = 1 - (0.95)^{10} = 0.4013$ ($40.1\%$ chance of at least one false positive).
2. **Bonferroni FWER control at $\alpha = 0.05$:**
   $\alpha_{\mathrm{Bonf}} = 0.05 / 10 = 0.0050$. Only $k = 1$ ($0.001$) and $k = 2$ ($0.004$) pass, yielding **2** rejections.
3. **Benjamini-Hochberg FDR control at $q = 0.05$:**
   Compare $p_{(k)}$ against $p_{\mathrm{crit}}(k) = 0.005 k$:
   - $k = 1$: $0.001 \le 0.005$ (pass)
   - $k = 2$: $0.004 \le 0.010$ (pass)
   - $k = 3$: $0.014 \le 0.015$ (pass)
   - $k = 4$: $0.019 \le 0.020$ (pass)
   - $k = 5$: $0.024 \le 0.025$ (pass)
   - $k = 6$: $0.042 > 0.030$ (fail), and all $k \ge 7$ fail.
   The largest crossing rank is $k^* = 5$, so BH rejects **5** hypotheses ($k = 1 \dots 5$).
4. **Compute the BH-adjusted $p$-value for rank $k = 4$:**
   Raw scaled values $(m/k) p_{(k)}$ are: at $k = 6$, $(10/6)(0.042) = 0.070$; at $k = 5$, $(10/5)(0.024) = 0.048$; at $k = 4$, $(10/4)(0.019) = 0.0475$; at $k = 3$, $(10/3)(0.014) = 0.0467$. Because $0.0475 \le 0.048$, $\tilde{p}_{(4)} = 0.0475 \le 0.05$. Notice what would happen if $p_{(3)}$ had been $0.016$ instead of $0.014$: even though $p_{(3)} > 0.015$, because $k^* = 5$ satisfies $p_{(5)} = 0.024 \le 0.025$, the step-up rule *still* rejects ranks $1 \dots 5$ and caps $\tilde{p}_{(3)} = \min(0.0475, 0.0533) = 0.0475$!

## Regimes, model breakdown and non-clinical scope

Multiple-testing corrections rely critically on **well-calibrated null $p$-values**—meaning truly null hypotheses must follow a $\mathrm{Uniform}(0, 1)$ distribution (producing a flat histogram near $p \in [0.5, 1]$ with a spike near $0$ if signals exist). Both Bonferroni and BH fail silently when:
- **Unmodeled batch confounding or population stratification** inflates test statistics globally, creating an excess of small null $p$-values (genomic inflation factor $\lambda_{\mathrm{GC}} \gg 1$); BH then emits a long list of falsely "FDR-controlled" discoveries.
- **Post-hoc filtering on test statistics** (e.g., removing genes based on between-group fold change before computing $m$) distorts the null distribution and invalidates FDR control; only *independent* filtering using quantities orthogonal to the test statistic under the null (such as overall mean expression across all samples pooled) preserves validity.
- **Strong negative correlations** violate the PRDS assumption of standard BH, requiring Benjamini-Yekutieli or permutation-based empirical FDR.

All gene lists, $p$-value arrays, and FDR cutoffs in this module are synthetic-original instructional examples. They are strictly formative and non-clinical and must not be used to set regulatory clinical-trial multiplicity gates or diagnostic biomarker discovery thresholds.
