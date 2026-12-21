# Sampling Statistics, Gy's Particulate Variance, QA/QC Recovery, and Control Limits

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Total Measurement Variance: Sampling vs. Analytical Error

Even the most precise analytical instrument cannot rescue a non-representative sample. Because total variance combines independent field sampling ($\sigma_s^2$) and laboratory analytical ($\sigma_a^2$) stages,

$$\sigma_{\text{total}}^2 = \sigma_s^2 + \sigma_a^2,$$

improving instrumental repeatability when $\sigma_s \gg \sigma_a$ yields negligible gain. Collecting $n_s$ independent field samples and running $n_a$ analytical replicates per sample gives variance of the grand mean:

$$\sigma_{\bar{x}}^2 = \frac{\sigma_s^2}{n_s} + \frac{\sigma_a^2}{n_s n_a}.$$

This immediately exposes a common **pseudo-replication** fallacy: running $n_a = 10$ instrumental injections on $n_s = 1$ homogenized vial reduces $\sigma_a^2 / 10$ while leaving $\sigma_s^2$ completely unreduced!

## 2. Particulate Sampling Variance, Spike Recovery, Control Charts, and Method Equivalence

When sampling granular or heterogeneous solids (ores, powders, composite particles), **fundamental sampling error (FSE)** arises purely from discrete particle-count randomness. **Ingamells' sampling constant** $K_s$ and **Pierre Gy's simplified scaling** (for sample mass $m_s \ll M_{\text{lot}}$) link relative sampling precision $R_{\text{samp}}$ ($\%$) to sample mass $m_s$ and nominal top particle diameter $d$:

$$m_s\,R_{\text{samp}}^2 = K_s, \qquad \sigma_{\text{FSE,rel}}^2 = \frac{C_{\text{Gy}}\,d^3}{m_s},$$

where $C_{\text{Gy}} = c\,l\,f\,g$ combines mineralogical composition ($c$), liberation ($l$), particle shape ($f$), and size-range ($g$) factors. Because variance scales cubically with **$d^3$**, halving particle diameter via comminution cuts required sample mass **$8\times$** at constant variance.

Quality assurance and quality control (QA/QC) decouple matrix bias, contamination, and temporal drift from true sample variation:
- **Procedural and field blanks:** Monitor background contamination; blank variance $\sigma_{\text{blank}}^2$ must be propagated rather than ignored.
- **Matrix spike recovery ($\%R$):** Adding known spike $\Delta C_{\text{spike}}$ to a split sample reading $C_{\text{unspiked}}$ yields:
  $$\%R = 100 \times \frac{C_{\text{spiked}} - C_{\text{unspiked}}}{\Delta C_{\text{spike}}}.$$
- **Shewhart $\bar{X}$ control charts:** Around established baseline mean $\mu_0$ and within-run standard deviation $\sigma_0$, warning limits sit at $\mu_0 \pm 2\sigma_0$ ($\approx 95.4\%$ coverage) and action limits sit at $\mu_0 \pm 3\sigma_0$ ($\approx 99.73\%$ coverage); directional run rules (such as $7$ consecutive points on one side of $\mu_0$) detect systematic drift before a single point breaches $\pm 3\sigma_0$.
- **Method-transfer equivalence (TOST):** Demonstrating equivalence between a candidate and reference method requires showing that the confidence interval of mean paired bias $\bar{d}$ lies entirely inside $[-\Delta_{\text{eq}}, +\Delta_{\text{eq}}]$ via two one-sided tests, rather than misinterpreting a non-significant $p > 0.05$ on small $n$ as proof of equivalence.

## 3. First-Principles Derivation: Cost-Optimal Sampling Allocation, Binomial-to-Gy $d^3$ Scaling, and the Horwitz Reproducibility Trumpet

### 3.1 Nested Random-Effects Variance and Cost-Optimal Replicate Allocation ($n_a^*$)

Model the $j$-th analytical reading ($j = 1, \dots, n_a$) performed on the $i$-th independent field sample ($i = 1, \dots, n_s$) as $X_{ij} = \mu + S_i + A_{ij}$, where $S_i \sim (0, \sigma_s^2)$ and $A_{ij} \sim (0, \sigma_a^2)$ are mutually independent. Averaging over all $n_s n_a$ readings yields:

$$\bar{X} = \mu + \frac{1}{n_s}\sum_{i=1}^{n_s} S_i + \frac{1}{n_s n_a}\sum_{i=1}^{n_s}\sum_{j=1}^{n_a} A_{ij} \implies \text{Var}(\bar{X}) = \frac{\sigma_s^2}{n_s} + \frac{\sigma_a^2}{n_s n_a}.$$

Suppose collecting each field sample costs $c_s$ and performing each analytical measurement costs $c_a$, so total campaign cost is $C_{\text{tot}} = n_s c_s + n_s n_a c_a = n_s (c_s + n_a c_a)$. To minimize $C_{\text{tot}}$ for any fixed target variance $V_0 = \frac{1}{n_s}(\sigma_s^2 + \sigma_a^2/n_a)$, eliminate $n_s = (\sigma_s^2 + \sigma_a^2 / n_a)/V_0$:

$$C_{\text{tot}}(n_a) = \frac{1}{V_0}\left(\sigma_s^2 + \frac{\sigma_a^2}{n_a}\right)\left(c_s + n_a c_a\right) = \frac{1}{V_0}\left(\sigma_s^2 c_s + \sigma_a^2 c_a + n_a \sigma_s^2 c_a + \frac{\sigma_a^2 c_s}{n_a}\right).$$

Differentiating with respect to $n_a$ and setting $dC_{\text{tot}}/dn_a = 0$ (verifying $d^2 C_{\text{tot}}/dn_a^2 = \frac{2\sigma_a^2 c_s}{V_0 n_a^3} > 0$) yields the exact **cost-optimal number of analytical replicates per field sample**:

$$\sigma_s^2 c_a - \frac{\sigma_a^2 c_s}{(n_a^*)^2} = 0 \implies n_a^* = \frac{\sigma_a}{\sigma_s}\sqrt{\frac{c_s}{c_a}}.$$

Observe the practical decision rule: $n_a^*$ is completely independent of the target precision $V_0$! Once $n_a^*$ is fixed (rounding up to at least $1$ if $n_a^* < 1$), hitting a tighter variance target $V_0$ is achieved solely by scaling the number of independent field samples $n_s$.

### 3.2 Derivation of Gy's Cubic $d^3 / m_s$ Law from Binomial Particle Statistics

Consider an idealized well-mixed granular lot containing two equal-density ($\rho_p$) particle classes of characteristic diameter $d$ and shape factor $f$ (particle volume $v_p = f d^3$, particle mass $m_p = \rho_p f d^3$): analyte-bearing grains present at number fraction $p$ and inert gangue grains at fraction $1 - p$. Drawing a random sample of total mass $m_s$ collects $N_p = m_s / m_p = m_s / (\rho_p f d^3)$ discrete particles.

The number of analyte grains $k$ inside the sample follows a binomial distribution with mean $\mathbb{E}[k] = N_p p$ and variance $\text{Var}(k) = N_p p (1 - p)$ (when $m_s \ll M_{\text{lot}}$). Therefore, the squared relative standard deviation (fundamental sampling variance) of measured analyte fraction $\hat{p} = k / N_p$ is:

$$\sigma_{\text{FSE,rel}}^2 = \frac{\text{Var}(k)}{(\mathbb{E}[k])^2} = \frac{N_p p (1 - p)}{N_p^2 p^2} = \frac{1 - p}{N_p\,p} = \frac{(1 - p)\,\rho_p\,f\,d^3}{p\,m_s}.$$

Recognizing the mineralogical composition constant $c = \frac{1 - p}{p}\rho_p$ (generalized by Gy to include unequal grain densities, size-range factor $g$, and liberation factor $l$, plus finite-lot correction $1 - m_s/M_{\text{lot}}$) yields Gy's fundamental equation:

$$\sigma_{\text{FSE,rel}}^2 = \left(\frac{1}{m_s} - \frac{1}{M_{\text{lot}}}\right) c\,l\,f\,g\,d^3 = \left(\frac{1}{m_s} - \frac{1}{M_{\text{lot}}}\right) C_{\text{Gy}}\,d^3.$$

Notice why trace particulate analysis ($p \ll 1$, "nugget effect") is notoriously unforgiving: both smaller analyte fraction $p$ and larger particle diameter $d^3$ multiply the minimum required sample mass $m_s$ rapidly!

### 3.3 The Horwitz Trumpet Empirical Reproducibility Law and Method Precision Budgets

Across thousands of collaborative interlaboratory method-validation studies spanning pure chemicals ($C_{\text{frac}} = 1$) down to trace contaminants ($C_{\text{frac}} = 10^{-7}$), William Horwitz discovered a striking empirical power law linking expected interlaboratory reproducibility relative standard deviation $\text{RSD}_R$ ($\%$) to dimensionless analyte mass fraction $C_{\text{frac}}$ (e.g., $1\text{ ppm} = 10^{-6}$, $1\text{ ppb} = 10^{-9}$):

$$\text{RSD}_R\ (\%) = 2^{\left(1 - 0.5\log_{10} C_{\text{frac}}\right)} = 2\,C_{\text{frac}}^{-0.1505}.$$

Taking $\log_{10}$ clarifies the scaling immediately: every **two orders of magnitude decrease** in concentration ($\Delta\log_{10} C_{\text{frac}} = -2$) increases the exponent by $+1$ and **doubles** expected interlaboratory $\text{RSD}_R$! Specifically:
- At $C_{\text{frac}} = 1$ ($100\%$ assay): $\text{RSD}_R = 2^1 = 2.0\%$.
- At $C_{\text{frac}} = 10^{-2}$ ($1\%$): $\text{RSD}_R = 2^2 = 4.0\%$.
- At $C_{\text{frac}} = 10^{-4}$ ($100\text{ ppm}$): $\text{RSD}_R = 2^3 = 8.0\%$.
- At $C_{\text{frac}} = 10^{-6}$ ($1\text{ ppm}$): $\text{RSD}_R = 2^4 = 16.0\%$.

Plotting $\pm \text{RSD}_R$ versus $-\log_{10} C_{\text{frac}}$ traces the iconic flaring **"Horwitz trumpet"**. Within-laboratory repeatability $\text{RSD}_r$ is typically $\frac{1}{2}$ to $\frac{2}{3}$ of $\text{RSD}_R$, and the **HorRat ratio** $\text{HorRat} = \text{RSD}_{R,\text{obs}} / \text{RSD}_{R,\text{Horwitz}}$ serves as a diagnostic precision benchmark (typically $0.5\text{–}1.5$ for well-behaved methods; below $C_{\text{frac}} \approx 1.2 \times 10^{-7}$, Thompson's modified function caps expected $\text{RSD}_R$ near $22\%$).

Meanwhile, in paired method-transfer comparison across $n$ split synthetic samples (differences $d_i = C_{\text{cand},i} - C_{\text{ref},i}$, mean $\bar{d}$, SD $s_d$), the **TOST** equivalence test requires **both** one-sided bounds of the $(1 - 2\alpha)$ confidence interval to remain strictly inside $[-\Delta_{\text{eq}}, +\Delta_{\text{eq}}]$:

$$\left[\bar{d} - t_{1-\alpha,\,n-1}\frac{s_d}{\sqrt{n}},\quad \bar{d} + t_{1-\alpha,\,n-1}\frac{s_d}{\sqrt{n}}\right] \subset \left[-\Delta_{\text{eq}}, +\Delta_{\text{eq}}\right].$$

A noisy, underpowered experiment with huge $s_d/\sqrt{n}$ fails TOST automatically (preventing false equivalence claims), whereas it falsely "passes" a naive two-sided null test ($H_0: \mu_d = 0$)!

## 4. Quantitative Scaling and Regime Comparison

| Sampling / QA-QC Regime | Governing Formula | Scaling Behavior | Key Diagnostic Criterion | Common Statistical Pitfall |
| --- | --- | --- | --- | --- |
| Sampling-dominated ($\sigma_s \gg \sigma_a$) | $\sigma_{\bar{x}}^2 = \frac{\sigma_s^2}{n_s} + \frac{\sigma_a^2}{n_s n_a}$ | Only $n_s$ shrinks $\sigma_{\bar{x}}$ | $n_a^* = (\sigma_a/\sigma_s)\sqrt{c_s/c_a} \le 1$ | Pseudo-replicating $n_a$ injections on $1$ vial |
| Particulate comminution (Gy FSE) | $\sigma_{\text{FSE,rel}}^2 = C_{\text{Gy}}\,d^3 / m_s$ | $m_s \propto d^3$ at fixed variance | Halving $d$ cuts $m_s$ by $8\times$ | Ignoring grouping/segregation error (GSE) |
| Macro vs. trace precision (Horwitz) | $\text{RSD}_R(\%) = 2^{(1 - 0.5\log_{10} C_{\text{frac}})}$ | Doubles every $100\times$ drop in $C_{\text{frac}}$ | $\text{HorRat} \in [0.5, 1.5]$; Thompson $22\%$ cap | Expecting $1\%$ RSD at sub-ppb levels |
| Shewhart $\bar{X}$ control chart | $\mu_0 \pm 2\sigma_0$ (warn), $\pm 3\sigma_0$ (action) | $0.27\%$ single-point false alarm | $7$-point one-sided run detects small bias early | Unmodeled drift autocorrelation |
| Method-transfer equivalence (TOST) | $\bar{d} \pm t_{1-\alpha, n-1} s_d/\sqrt{n} \subset [-\Delta_{\text{eq}}, \Delta_{\text{eq}}]$ | Requires both low $|\bar{d}|$ and small $s_d/\sqrt{n}$ | Rejects non-equivalence when CI stays inside bounds | Interpreting $p > 0.05$ on small $n$ as equivalence |

## 5. Worked Example: Variance Partitioning, Cost-Optimal $n_a^*$, Gy Scaling, Horwitz, and Spike Recovery

1. **Variance partitioning & cost-optimal allocation:** Suppose a synthetic lot has sampling standard deviation $\sigma_s = 6.00\%$ and analytical standard deviation $\sigma_a = 1.50\%$.
   - Collecting $n_s = 1$ sample and running $n_a = 9$ injections gives total relative standard error:
     $$\sigma_{\bar{x}} = \sqrt{\frac{6.00^2}{1} + \frac{1.50^2}{1 \times 9}} = \sqrt{36.00 + 0.25} = 6.021\%.$$
   - Collecting $n_s = 4$ independent samples with $n_a = 2$ injections each gives:
     $$\sigma_{\bar{x}} = \sqrt{\frac{6.00^2}{4} + \frac{1.50^2}{4 \times 2}} = \sqrt{9.00 + 0.28125} = 3.047\%,$$
     cutting error nearly in half with $8$ total injections instead of $9$! If collecting one field sample costs $160$ cost units and one injection costs $10$ cost units ($c_s/c_a = 16$), the cost-optimal replicate count is $n_a^* = (1.50/6.00)\sqrt{16} = 1.00$ injection per field sample.
2. **Gy's particle-size scaling:** If a synthetic granular material with $d_1 = 2.00\text{ mm}$ requires $m_{s,1} = 400\text{ g}$ to achieve $R_{\text{samp}} = 1.00\%$, grinding particles to $d_2 = 0.500\text{ mm}$ ($4\times$ smaller) reduces required mass by $4^3 = 64\times$ to $m_{s,2} = 400 / 64 = 6.25\text{ g}$.
3. **Horwitz precision benchmark and matrix spike recovery:** At trace mass fraction $C_{\text{frac}} = 1.00 \times 10^{-6}$ ($1.00\text{ ppm}$), the Horwitz equation predicts $\text{RSD}_R = 2^{(1 - 0.5(-6))} = 2^4 = 16.0\%$ (versus $8.00\%$ at $100\text{ ppm}$). Separately, a synthetic sample reads $C_{\text{unspiked}} = 12.4\ \mu\text{M}$; after spiking $\Delta C_{\text{spike}} = 10.0\ \mu\text{M}$ (volume-corrected), it reads $C_{\text{spiked}} = 21.1\ \mu\text{M}$, giving $\%R = 100 \times (21.1 - 12.4) / 10.0 = 87.0\%$.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Grouping and segregation error (GSE) violating random mixing:** Real granular powders stratify by density and particle size during vibration or pouring (fine dense grains sink). Grab sampling from the top of a segregated lot introduces huge systematic bias that Gy's random-mixing FSE formula cannot predict—only full-stream increment splitting eliminates GSE.
2. **Free-spike recovery blind spot for matrix-bound analytes:** Spiking dissolved free analyte onto a solid sediment or tissue immediately before extraction often produces $\%R \approx 98\%$ even when tightly sequestered endogenous analyte extracts at only $55\%$. Distinguishing true extraction yield requires matrix-matched certified reference materials or exhaustive re-extraction tests.
3. **Autocorrelated calibration drift on Shewhart charts:** Standard $\pm 2\sigma_0$ / $\pm 3\sigma_0$ limits assume stationary i.i.d. errors; slow column aging or reagent evaporation creates positive serial correlation that triggers premature run-rule alarms or masks gradual accuracy drift if $\sigma_0$ is estimated only from within-day duplicates.
4. **Misusing Horwitz limits as universal acceptance criteria:** The Horwitz curve is an empirical summary of historical collaborative trials, not a substitute for fitness-for-purpose error budgets; trace methods below $120\text{ ppb}$ deviate systematically from the raw power law toward Thompson's $\approx 22\%$ plateau.

### 6.2 Scope Boundaries

Gy's FSE scaling, Horwitz reproducibility benchmarks, Shewhart limits, and TOST equivalence intervals are synthetic statistical models. No regulatory GMP release criteria, FDA/EMA/ICH method-validation sign-offs, GLP audit trails, or physical sample-splitting hardware protocols are supplied.
