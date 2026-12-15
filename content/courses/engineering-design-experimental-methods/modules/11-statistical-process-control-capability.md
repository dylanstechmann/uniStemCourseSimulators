# Statistical Process Control (SPC): Shewhart Xbar-R/s Charts, ARL, and Process Capability (Cp, Cpk)

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Rational Subgrouping and Shewhart Control Charts

Statistical Process Control (SPC) distinguishes **common-cause** variation (inherent random noise stable over time) from **special-cause** (assignable) shifts using time-ordered rational subgroups of size $n$ drawn close together in time so within-subgroup variation captures short-term process noise $\sigma$. For $\bar{X}$–$R$ charts using subgroup means $\bar{X}_i$ and ranges $R_i = \max - \min$:

$$UCL_{\bar{X}},\, LCL_{\bar{X}} = \bar{\bar{X}} \pm A_2 \bar{R}, \qquad UCL_R = D_4 \bar{R}, \qquad LCL_R = D_3 \bar{R},$$

where $A_2 = 3 / (d_2\sqrt{n})$ and $\hat{\sigma} = \bar{R} / d_2$ (or $\hat{\sigma} = \bar{s} / c_4$ on $\bar{X}$–$s$ charts) provide $3\sigma$ limits around the grand average $\bar{\bar{X}}$. Crucially, **control limits are derived from process data**, never copied from engineering print specification limits! A process can sit entirely inside print tolerances yet be statistically out of control (predictably drifting), or be perfectly in control yet incapable of meeting overly tight tolerances.

## 2. Average Run Length (ARL) and Shift Detection Sensitivity

For independent normal subgroups with $\pm 3\sigma$ limits, the false-alarm probability on a single in-control sample is $\alpha = 2\Phi(-3) = 0.00270$, yielding an in-control **Average Run Length**:

$$ARL_0 = \frac{1}{\alpha} \approx 370.4 \text{ subgroups}.$$

If the process mean shifts by $\delta$ standard deviations of the underlying individual distribution (so the subgroup mean shifts by $\delta\sqrt{n}$ standard errors of $\bar{X}$), the single-point detection probability is $1 - \beta = \Phi(-3 + \delta\sqrt{n}) + \Phi(-3 - \delta\sqrt{n})$, and the out-of-control run length is $ARL_1 = 1 / (1 - \beta)$. Larger subgroup sizes $n$ sharpen shift detection rapidly, whereas small shifts ($\delta = 0.5$) with $n=1$ require $\approx 155$ samples on average unless supplementary Western Electric run rules or EWMA/CUSUM charts are used.

## 3. Process Capability Indices ($C_p$, $C_{pk}$) and Nonconformance Rates

Only *after* verifying statistical stability on control charts do capability indices carry predictive meaning. Comparing specification width $[LSL, USL]$ against short-term $6\hat{\sigma}$ spread defines **potential capability** $C_p$ and **centered capability** $C_{pk}$:

$$C_p = \frac{USL - LSL}{6\,\hat{\sigma}}, \qquad C_{pk} = \min\!\left(\frac{USL - \mu}{3\,\hat{\sigma}},\; \frac{\mu - LSL}{3\,\hat{\sigma}}\right) = C_p\,(1 - k_{\text{off}}),$$

where off-center fraction $k_{\text{off}} = |\mu - m| / ((USL - LSL)/2)$. Notice $C_{pk} \le C_p$ always, with equality if and only if $\mu = (USL + LSL)/2$. For a centered normal process, $C_{pk} = 1.00$ corresponds to $3\sigma$ clearance ($2700\text{ ppm}$ two-sided out-of-spec), whereas $C_{pk} = 1.33$ corresponds to $4\sigma$ clearance ($63.3\text{ ppm}$ two-sided out-of-spec).

## 4. Worked Example: Synthetic Shaft-Diameter SPC and Capability Audit

A lathe operation runs with specification $20.000 \pm 0.060\text{ mm}$ ($LSL = 19.940$, $USL = 20.060\text{ mm}$). Twenty subgroups of size $n = 5$ ($d_2 = 2.326$, $A_2 = 0.577$, $D_3 = 0$, $D_4 = 2.114$) exhibit $\bar{\bar{X}} = 20.008\text{ mm}$ and $\bar{R} = 0.027912\text{ mm}$ with stable $R$-chart points:

1. **Control limits & $\hat{\sigma}$:** $UCL_{\bar{X}} = 20.008 + 0.577(0.027912) = 20.0241\text{ mm}$, $LCL_{\bar{X}} = 19.9919\text{ mm}$, $UCL_R = 2.114(0.027912) = 0.05901\text{ mm}$, and $\hat{\sigma} = 0.027912 / 2.326 = 0.01200\text{ mm}$.
2. **Capability indices:** $C_p = \frac{20.060 - 19.940}{6(0.01200)} = \frac{0.120}{0.0720} = 1.667$. Upper clearance is $(20.060 - 20.008)/(3 \times 0.01200) = 1.444$, while lower clearance is $(20.008 - 19.940)/(0.0360) = 1.889$, giving $C_{pk} = 1.444 \ge 1.33$.
3. **Shift ARL:** Under a $1.0\sigma$ mean shift ($\delta\sqrt{n} = \sqrt{5} = 2.236$), $1 - \beta \approx \Phi(-0.764) = 0.2224$, so $ARL_1 \approx 4.50$ subgroups.

## 5. Assumptions and Scope Boundaries

Standard Shewhart capability formulas require approximate normality, independent residuals (no strong autocorrelation), and demonstrated statistical control prior to computing $C_{pk}$. Non-normal skewed characteristics require transformation or percentile capability before estimating tail defects. All examples here are synthetic manufacturing metrology models with no clinical or commercial compliance claims.
