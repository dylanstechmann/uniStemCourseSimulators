# Statistical Process Control (SPC): Shewhart Xbar-R/s Charts, ARL, and Process Capability (Cp, Cpk)

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Rational Subgrouping and Shewhart Control Charts

Statistical Process Control (SPC) separates **common-cause** variation (inherent stationary process noise) from **special-cause** (assignable) shifts using time-ordered **rational subgroups** of size $n$ collected closely in time so within-subgroup scatter isolates short-term process standard deviation $\sigma$ while between-subgroup comparisons expose drift or sudden steps. For $\bar{X}$–$R$ charts tracking subgroup means $\bar{X}_i$ and ranges $R_i = \max - \min$:

$$UCL_{\bar{X}},\, LCL_{\bar{X}} = \bar{\bar{X}} \pm A_2 \bar{R}, \qquad UCL_R = D_4 \bar{R}, \qquad LCL_R = D_3 \bar{R},$$

where $A_2 = 3 / (d_2 \sqrt{n})$ and $\hat{\sigma} = \bar{R} / d_2$ (or $\hat{\sigma} = \bar{s} / c_4$ on $\bar{X}$–$s$ charts for $n \ge 10$) construct $\pm 3\sigma$ action limits around grand average $\bar{\bar{X}}$. Crucially, **control limits express the voice of the process (derived from process data)** and are never copied from print specification limits ($USL, LSL$, the voice of the customer)! A process can stay well inside drawing tolerances while statistically out of control (actively drifting toward eventual scrap), or be perfectly in statistical control yet too wide to satisfy overly tight tolerances.

## 2. Average Run Length (ARL) and Shift Detection Sensitivity

For independent normal subgroups plotted against $\pm 3\sigma$ control limits, the single-sample false-alarm probability when in control is $\alpha = 2\Phi(-3) = 0.00270$, defining the in-control **Average Run Length**:

$$ARL_0 = \frac{1}{\alpha} \approx 370.4\text{ subgroups}.$$

If the process mean shifts by $\delta$ individual standard deviations ($\mu_1 = \mu_0 + \delta\sigma$), the subgroup mean shifts by $\delta\sqrt{n}$ standard errors of $\bar{X}$. The single-subgroup detection probability is $1 - \beta = \Phi(-3 + \delta\sqrt{n}) + \Phi(-3 - \delta\sqrt{n})$, yielding out-of-control run length $ARL_1 = 1 / (1 - \beta)$. Increasing subgroup size $n$ accelerates shift detection sharply, whereas small shifts ($\delta = 0.5$) monitored with individuals ($n = 1$) average $ARL_1 \approx 155$ samples before triggering a single $3\sigma$ violation unless Western Electric run rules or EWMA/CUSUM charts are employed.

## 3. Process Capability Indices ($C_p$, $C_{pk}$, and $C_{pm}$)

Only *after* verifying statistical stability on control charts do capability indices carry predictive meaning. Comparing print tolerance width $[LSL, USL]$ against short-term $6\hat{\sigma}$ spread defines **potential capability** $C_p$ and **centered capability** $C_{pk}$:

$$C_p = \frac{USL - LSL}{6\,\hat{\sigma}}, \qquad C_{pk} = \min\!\left(\frac{USL - \mu}{3\,\hat{\sigma}},\; \frac{\mu - LSL}{3\,\hat{\sigma}}\right) = C_p\,(1 - k_{\text{off}}),$$

where off-center fraction $k_{\text{off}} = |\mu - m| / ((USL - LSL)/2)$ relative to midpoint $m = (USL + LSL)/2$. Note $C_{pk} \le C_p$ always, with equality if and only if $\mu = m$. For a centered normal process, $C_{pk} = 1.00$ corresponds to $3\sigma$ clearance ($2700\text{ ppm}$ two-sided out-of-spec), whereas $C_{pk} = 4/3 \approx 1.333$ corresponds to exact $4\sigma$ clearance ($63.3\text{ ppm}$; at $1.330$, $3.99\sigma$ gives $66.1\text{ ppm}$).

## 4. First-Principles Derivation: Shewhart Constants, Exact ARL Scaling, and Capability–Loss Bounds

### 4.1 Order-Statistic Origin of $d_2, d_3, A_2, D_3, D_4$

Let $X_1, \dots, X_n \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(\mu, \sigma^2)$ be a rational subgroup, and define standardized normal variables $Z_j = (X_j - \mu)/\sigma$ with standardized range $W = Z_{(n)} - Z_{(1)} = R / \sigma$. Because $W$ depends solely on subgroup size $n$, its exact mean $d_2(n) = E[W]$ and standard deviation $d_3(n) = \text{SD}(W)$ are tabulated universal constants (for $n = 5$: $d_2 = 2.326$, $d_3 = 0.864$). Immediately:

$$E[R] = d_2\,\sigma \implies \hat{\sigma} = \frac{\bar{R}}{d_2} \text{ is unbiased for } \sigma,$$

$$\text{SD}(\bar{X}) = \frac{\sigma}{\sqrt{n}} \implies 3\,\widehat{\text{SD}}(\bar{X}) = \frac{3}{d_2\sqrt{n}}\,\bar{R} = A_2\,\bar{R}, \qquad A_2 = \frac{3}{d_2\sqrt{n}}.$$

Similarly, placing $\pm 3\sigma_R$ limits around $E[R] = d_2\sigma$ uses $\text{SD}(R) = d_3\sigma = (d_3 / d_2) E[R]$, yielding:

$$UCL_R = \left(1 + \frac{3 d_3}{d_2}\right)\bar{R} = D_4\,\bar{R}, \qquad LCL_R = \max\!\left(0,\; 1 - \frac{3 d_3}{d_2}\right)\bar{R} = D_3\,\bar{R}.$$

For $n \le 6$, $3 d_3 / d_2 > 1$ (for $n = 5$, $3(0.864)/2.326 = 1.114 > 1$), which is why $D_3 = 0$ for every subgroup size $n \le 6$: a lower range limit cannot fall below zero! For $n \ge 10$, range efficiency drops rapidly relative to sample standard deviation $s$, so $\bar{X}$–$s$ charts replace $\bar{R}/d_2$ with $\bar{s}/c_4$.

### 4.2 Geometric Run-Length Distribution, Shift Power, and Inspection Burden

Because independent subgroups signal out-of-control independently with probability $p$ on each sample, the run length $RL$ (number of subgroups until the first point breaches $\pm 3\sigma$) follows a geometric distribution $P(RL = k) = (1 - p)^{k-1} p$ ($k = 1, 2, \dots$), whose exact mean and standard deviation are:

$$ARL = E[RL] = \frac{1}{p}, \qquad \text{SD}(RL) = \frac{\sqrt{1 - p}}{p}.$$

Notice a vital practical fact: when $p$ is small, $\text{SD}(RL) \approx ARL$ (for $ARL_0 = 370.4$, $\text{SD}(RL_0) = 369.9$), meaning individual run lengths are highly right-skewed—roughly $24\%$ of in-control runs trigger a false alarm within the first $100$ subgroups!

Under a sustained mean shift $\mu_1 = \mu_0 + \delta\sigma$, the subgroup mean obeys $\bar{X} \sim \mathcal{N}(\mu_0 + \delta\sigma,\, \sigma^2/n)$. Standardizing the two control boundaries $\mu_0 \pm 3\sigma/\sqrt{n}$ gives exact single-sample signal probability:

$$p(\delta, n) = 1 - \beta = P\!\left(\bar{X} > \mu_0 + \frac{3\sigma}{\sqrt{n}}\right) + P\!\left(\bar{X} < \mu_0 - \frac{3\sigma}{\sqrt{n}}\right) = \Phi(-3 + \delta\sqrt{n}) + \Phi(-3 - \delta\sqrt{n}).$$

With sampling interval $h$ hours between subgroups, the **Average Time to Signal** is $ATS = h \cdot ARL_1$, and the **Average Number of Units Inspected** prior to detection is $ANI = n \cdot ARL_1$, letting engineers optimize subgroup size $n$ against inspection labor cost!

### 4.3 Nonconformance Bounds, Taguchi $C_{pm}$, and Short-Term vs. Long-Term Indices

Denoting one-sided capabilities $C_{pu} = (USL - \mu)/(3\sigma)$ and $C_{pl} = (\mu - LSL)/(3\sigma)$ with $C_{pk} = \min(C_{pu}, C_{pl})$, the exact normal nonconformance fraction outside $[LSL, USL]$ is $p_{\text{OOS}} = \Phi(-3 C_{pu}) + \Phi(-3 C_{pl})$. Because $0 \le \Phi(-3\max(C_{pu}, C_{pl})) \le \Phi(-3 C_{pk})$, knowing $C_{pk}$ alone brackets total defect rate tightly:

$$\Phi(-3 C_{pk}) \le p_{\text{OOS}} \le 2\,\Phi(-3 C_{pk}).$$

Linking directly back to Module 10's quadratic quality loss $E[L] = k[\sigma^2 + (\mu - T)^2]$, the **Taguchi capability index $C_{pm}$** replaces $\sigma$ in $C_p$ with the root-mean-square deviation from target $T$:

$$C_{pm} = \frac{USL - LSL}{6\sqrt{\sigma^2 + (\mu - T)^2}} = \frac{C_p}{\sqrt{1 + \left(\frac{\mu - T}{\sigma}\right)^2}}.$$

Unlike $C_{pk}$ (which penalizes off-target shift linearly and can still appear high when tolerance is wide), $C_{pm}$ drops strictly whenever $|\mu - T| > 0$ and satisfies $C_{pm} \le \frac{USL - LSL}{6|\mu - T|}$ regardless of how small $\sigma$ becomes! Finally, always distinguish short-term **capability** ($C_p, C_{pk}$, using within-subgroup $\hat{\sigma}_{\text{within}} = \bar{R}/d_2$) from long-term **performance** ($P_p, P_{pk}$, using overall sample $s_{\text{overall}}$ across all subgroups): a wide gap $C_p \gg P_p$ diagnoses significant between-subgroup drift or setup shifts even when instantaneous machining precision is strong.

## 5. Quantitative Scaling and Regime Comparison

### Table 5A: Shewhart $\bar{X}$ Shift Sensitivity ($ARL_1$ and Units Inspected $ANI = n \cdot ARL_1$)

| Mean Shift $\delta$ (in $\sigma$) | $n = 1$ ($ARL_1$ / $ANI$) | $n = 5$ ($ARL_1$ / $ANI$) | $n = 10$ ($ARL_1$ / $ANI$) | Operational Interpretation |
| --- | ---: | ---: | ---: | --- |
| $0.0$ (in control) | $370.4$ / $370$ | $370.4$ / $1852$ | $370.4$ / $3704$ | False-alarm baseline ($\alpha = 0.00270$) |
| $0.5$ (small drift) | $155.2$ / $155$ | $33.4$ / $167$ | $12.8$ / $128$ | Shewhart sluggish; EWMA/CUSUM strongly preferred |
| $1.0$ (moderate shift) | $43.9$ / $44$ | $4.50$ / $22.5$ | $1.77$ / $17.7$ | $n = 5\text{–}10$ detects rapidly with lower $ANI$ than $n=1$ |
| $1.5$ (large shift) | $15.0$ / $15$ | $1.57$ / $7.8$ | $1.04$ / $10.4$ | Near-immediate detection at $n \ge 5$ |
| $2.0$ (severe step) | $6.30$ / $6.3$ | $1.08$ / $5.4$ | $1.00$ / $10.0$ | Almost certain single-sample signal at $n = 5$ |

### Table 5B: Centered Normal Process Capability Benchmarks

| Centered $C_p = C_{pk}$ | One-Sided Clearance | Two-Sided Defect Rate (ppm) | Industrial Benchmark Tier |
| ---: | ---: | ---: | --- |
| $1.000$ | $3.00\,\sigma$ | $2700\text{ ppm}$ | Bare minimum historical $3\sigma$ boundary |
| $1.333$ ($4/3$) | $4.00\,\sigma$ | $63.3\text{ ppm}$ | Standard precision manufacturing gate ($C_{pk} \ge 1.33$) |
| $1.667$ ($5/3$) | $5.00\,\sigma$ | $0.57\text{ ppm}$ | High-reliability / critical feature target |
| $2.000$ | $6.00\,\sigma$ | $0.002\text{ ppm}$ (centered) | Six-Sigma centered ($3.4\text{ ppm}$ under $1.5\sigma$ shift) |

## 6. Worked Example: Synthetic Shaft-Diameter SPC and Capability Audit

A lathe operation runs with specification $20.000 \pm 0.060\text{ mm}$ ($LSL = 19.940\text{ mm}$, $USL = 20.060\text{ mm}$, target $T = 20.000\text{ mm}$). Twenty rational subgroups of size $n = 5$ ($d_2 = 2.326$, $A_2 = 0.577$, $D_3 = 0$, $D_4 = 2.114$) exhibit $\bar{\bar{X}} = 20.008\text{ mm}$ and $\bar{R} = 0.027912\text{ mm}$ with all $R_i$ and $\bar{X}_i$ points in statistical control:

1. **Control limits & short-term $\hat{\sigma}$:**
   $$UCL_{\bar{X}} = 20.008 + 0.577(0.027912) = 20.0241\text{ mm}, \qquad LCL_{\bar{X}} = 19.9919\text{ mm},$$
   $$UCL_R = 2.114(0.027912) = 0.05901\text{ mm}, \qquad LCL_R = 0, \qquad \hat{\sigma} = \frac{0.027912}{2.326} = 0.01200\text{ mm}.$$
2. **Capability indices ($C_p$, $C_{pk}$, $C_{pm}$):**
   $$C_p = \frac{20.060 - 19.940}{6(0.01200)} = \frac{0.120}{0.0720} = 1.667, \qquad C_{pk} = \min\!\left(\frac{20.060 - 20.008}{0.0360},\; \frac{20.008 - 19.940}{0.0360}\right) = \min(1.444,\; 1.889) = 1.444.$$
   Since $C_{pk} = 1.444 \ge 1.33$, the stable process clears the screening threshold. Evaluating Taguchi $C_{pm}$ around $T = 20.000\text{ mm}$ ($\mu - T = +0.008\text{ mm}$) gives $\sqrt{0.0120^2 + 0.0080^2} = 0.01442\text{ mm}$ and $C_{pm} = 0.120 / (6 \times 0.01442) = 1.387$, reflecting the $+0.008\text{ mm}$ centering offset directly.
3. **Shift ARL check:** Under a $+1.0\sigma$ mean shift ($\delta\sqrt{n} = \sqrt{5} = 2.2361$), two-sided detection probability is $1 - \beta = \Phi(-3 + 2.2361) + \Phi(-3 - 2.2361) = \Phi(-0.7639) + \Phi(-5.2361) = 0.22245$, so $ARL_1 = 1 / 0.22245 = 4.50$ subgroups ($ANI = 22.5$ inspected shafts).

## 7. Model Breakdown and Experimental Confounders

1. **Irrational Subgrouping (Multi-Stream Mixing):** Combining one part from each of five separate mold cavities inside a single subgroup injects cavity-to-cavity offset into within-subgroup $\bar{R}$, widening $UCL_{\bar{X}} - LCL_{\bar{X}}$ and blinding the $\bar{X}$ chart to real machine drift! Track distinct streams separately or stratify subgroups within one cavity.
2. **Serial Autocorrelation (Tool Wear / Thermal Inertia):** Continuous machining or chemical processes often exhibit positive lag-1 autocorrelation ($\rho_1 > 0.5$). Consecutive samples look artificially close, shrinking $\bar{R}$, narrowing control limits, and flooding operators with false alarms; monitor residuals of a time-series (ARIMA/EWMA) model instead.
3. **Non-Normal Skewed Characteristics:** Geometric runout, flatness, and particle counts are bounded below at zero and strongly right-skewed. Applying Gaussian $C_{pk}$ formulas directly misstates tail PPM by orders of magnitude—use Box–Cox transformations or empirical percentile capability ($C_{pk,\text{pct}}$) on verified stable data.
4. **Computing $C_{pk}$ on Unstable Data:** Reporting $C_{pk} = 1.45$ from an out-of-control process is statistically meaningless because future mean and variance are unpredictable until assignable causes are removed.

## 8. Assumptions and Scope Boundaries

Standard Shewhart $\bar{X}$–$R$ limits and normal capability formulas require rational subgrouping, independent residuals, approximate normality, verified measurement adequacy (Module 6), and demonstrated statistical control prior to capability estimation. All examples here are original synthetic manufacturing metrology models and exclude clinical lab QC accreditation, FDA GMP compliance release, PE stamping, or commercial warranty claims.
