# Sampling Statistics, Gy's Particulate Variance, QA/QC Recovery, and Control Limits

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Total Measurement Variance: Sampling vs. Analytical Error

Even the most precise instrument cannot rescue a non-representative sample. Because total variance combines independent sampling ($\sigma_s^2$) and analytical ($\sigma_a^2$) stages,

$$\sigma_{\text{total}}^2 = \sigma_s^2 + \sigma_a^2,$$

improving analytical precision when $\sigma_s \gg \sigma_a$ yields negligible gain. Collecting $n_s$ independent field samples and running $n_a$ analytical replicates per sample gives variance of the overall mean:

$$\sigma_{\bar{x}}^2 = \frac{\sigma_s^2}{n_s} + \frac{\sigma_a^2}{n_s n_a}.$$

This immediately exposes a common pseudo-replication mistake: running $n_a = 10$ instrumental injections on $n_s = 1$ homogenized vial reduces $\sigma_a^2 / 10$ but leaves $\sigma_s^2$ completely unreduced!

## 2. Particulate Sampling Variance: Ingamells' Constant and Gy's Fundamental Equation

When sampling granular or heterogeneous solids (ores, powders, composite particles), **fundamental sampling error (FSE)** arises purely from discrete particle-count randomness. If analyte-bearing particles (fraction $p$, mass fraction $a_L$) and gangue particles are randomly mixed in a sample of mass $m_s$, **Ingamells' sampling constant** $K_s$ relates relative sampling standard deviation $R_{\text{samp}}$ ($\%$) to minimum sample mass:

$$m_s\,R_{\text{samp}}^2 = K_s \quad \text{or} \quad \sigma_{\text{FSE,rel}}^2 = \frac{C\,d^3}{m_s} \quad \text{(Pierre Gy's simplified scaling, when } m_s \ll M_{\text{lot}}\text{)},$$

where $d$ is nominal top particle diameter (e.g., $95\%$ passing sieve size) and $C$ is Gy's sampling constant encapsulating mineralogical composition ($c$), liberation ($l$), particle shape ($f$), and size-range ($g$) factors. Because FSE variance scales with **$d^3$** (particle volume), reducing particle diameter by half via comminution shrinks required sample mass by **$8\times$** at constant relative variance!

## 3. Blank, Spike-Recovery, Control Charts, and Method-Transfer Equivalence

Quality assurance and quality control (QA/QC) decouple matrix bias, contamination, and temporal drift from true sample variation:
- **Procedural and field blanks:** Monitor background contamination. Subtracting an uncharacterized or drifting blank without propagating $\sigma_{\text{blank}}^2$ understates total uncertainty.
- **Matrix spike recovery ($\%R$):** Adding known spike $\Delta C_{\text{spike}}$ to a split sample with unspiked concentration $C_{\text{unspiked}}$ yields:
  $$\%R = 100 \times \frac{C_{\text{spiked}} - C_{\text{unspiked}}}{\Delta C_{\text{spike}}}.$$
  Note that spike recovery can fail to detect **extraction inefficiency** for tightly bound native analyte (since spiked free analyte is often easier to extract than endogenous matrix-bound analyte).
- **Shewhart $\bar{X}$ control charts:** Under statistical control with established baseline mean $\mu_0$ and within-run standard deviation $\sigma_0$, warning limits sit at $\mu_0 \pm 2\sigma_0$ ($\approx 95.4\%$ expected coverage) and action limits sit at $\mu_0 \pm 3\sigma_0$ ($\approx 99.73\%$ coverage). Runs showing trends (e.g., 7 consecutive points on one side of $\mu_0$) signal systematic drift before a single point exceeds $\pm 3\sigma_0$.
- **Method-transfer comparison (bias & equivalence bounds):** Comparing a candidate method against a reference method across paired synthetic samples checks whether the mean difference $\bar{d}$ and its confidence interval lie entirely inside a pre-specified equivalence margin $[-\Delta_{\text{eq}}, +\Delta_{\text{eq}}]$ (two one-sided tests, TOST), rather than misinterpreting a non-significant $p$-value from an underpowered $t$-test as proof of equivalence!

## 4. Worked Example: Sampling vs. Analytical Variance, Gy Mass Scaling, and Spike Recovery

1. **Variance partitioning & pseudo-replication:** Suppose a synthetic lot has sampling standard deviation $\sigma_s = 6.00\%$ and analytical standard deviation $\sigma_a = 1.50\%$.
   - Collecting $n_s = 1$ sample and running $n_a = 9$ injections gives total relative standard error:
     $$\sigma_{\bar{x}} = \sqrt{\frac{6.00^2}{1} + \frac{1.50^2}{1 \times 9}} = \sqrt{36.00 + 0.25} = 6.021\%.$$
   - Collecting $n_s = 4$ independent samples with $n_a = 2$ injections each gives:
     $$\sigma_{\bar{x}} = \sqrt{\frac{6.00^2}{4} + \frac{1.50^2}{4 \times 2}} = \sqrt{9.00 + 0.28125} = 3.046\%,$$
     cutting error nearly in half with $8$ total injections instead of $9$!
2. **Gy's particle-size scaling:** If a synthetic granular material with $d_1 = 2.00\text{ mm}$ requires $m_{s,1} = 400\text{ g}$ to achieve $R_{\text{samp}} = 1.00\%$, grinding particles to $d_2 = 0.500\text{ mm}$ ($4\times$ smaller) reduces required mass by $4^3 = 64\times$ to $m_{s,2} = 400 / 64 = 6.25\text{ g}$.
3. **Matrix spike recovery:** A synthetic sample reads $C_{\text{unspiked}} = 12.4\ \mu\text{M}$; after spiking $\Delta C_{\text{spike}} = 10.0\ \mu\text{M}$ (volume-corrected), it reads $C_{\text{spiked}} = 21.1\ \mu\text{M}$, giving $\%R = 100 \times (21.1 - 12.4) / 10.0 = 87.0\%$.

## 5. Model Boundaries and Non-Operational Scope

Gy's FSE formula assumes ideal random mixing (zero segregation/grouping error) and known liberation factor; Shewhart limits assume stationary Gaussian errors. No regulatory GMP release criteria, FDA/EMA method-validation sign-offs, or physical sample-splitting protocols are supplied.
