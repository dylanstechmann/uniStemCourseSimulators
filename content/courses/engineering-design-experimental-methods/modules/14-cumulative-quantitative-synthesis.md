# Cumulative Quantitative Synthesis: End-to-End Design, DOE, Uncertainty, and Reliability Audit

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Linking Design Architecture to Experimental Verification in a Unified Chain

Engineering design and experimental methods form a closed quantitative loop rather than disconnected checklists. Functional requirements derived in QFD set allowable tolerances $\Delta_{\text{allow}}$, dimensional $\Pi$-scaling links reduced-scale bench tests to full-scale loads, GUM/Monte Carlo budgets quantify instrument uncertainty against $\Delta_{\text{allow}}$, Gage R&R verifies that measurement resolution ($ndc \ge 5$) can actually observe process shifts, fractional/full factorials and RSM locate robust operating windows, SPC guards temporal stability, and Weibull analysis bounds $B_p$ life.

When chaining models across this lifecycle, unit consistency and variance accounting act as sanity checks:
- **GUM variance propagation** scales as $\sqrt{\sum c_i^2 u_i^2}$ in units of the measurand.
- **Process variance & measurement variance** combine orthogonally as $\sigma_{\text{obs}}^2 = \sigma_{\text{proc}}^2 + \sigma_{\text{GRR}}^2$, meaning true capability $C_{pk,\text{true}}$ exceeds observed capability $C_{pk,\text{obs}}$ whenever $\sigma_{\text{GRR}} > 0$.
- **Asymptotic limit checks:** As $u_c \to 0$, $r_U \to 0$; as $\sigma_{\text{GRR}} \to 0$, $ndc \to \infty$ and observed capability converges to true capability; as $\mu_{\text{shift}} \to 0$, $C_{pk} \to C_p$; as $t \to 0$, Weibull $R(t) \to 1$ while $B_p \to 0$ as $p \to 0$.

## 2. Quantifying Propagated Measurement Attenuation of Capability

Suppose true short-term process standard deviation is $\sigma_{\text{proc}}$ and measurement standard deviation is $\sigma_{\text{GRR}}$. An inspector observing raw readings sees inflated spread $\sigma_{\text{obs}} = \sqrt{\sigma_{\text{proc}}^2 + \sigma_{\text{GRR}}^2}$. Consequently, the ratio of observed potential capability to true potential capability is:

$$\frac{C_{p,\text{obs}}}{C_{p,\text{true}}} = \frac{\sigma_{\text{proc}}}{\sqrt{\sigma_{\text{proc}}^2 + \sigma_{\text{GRR}}^2}} = \frac{1}{\sqrt{1 + (\sigma_{\text{GRR}} / \sigma_{\text{proc}})^2}}.$$

Even when $\sigma_{\text{GRR}}$ equals half of $\sigma_{\text{proc}}$, observed capability drops by $1 - 1/\sqrt{1.25} = 10.6\%$. Checking this attenuation prevents engineers from needlessly tightening tooling when the real bottleneck is noisy metrology.

## 3. Worked Example: End-to-End Synthetic Verification Audit

Consider a synthetic precision valve spring characterized across five linked checks with half-tolerance $\Delta_{\text{allow}} = 0.600\text{ mm}$:

1. **QFD & Similitude:** Normalized QFD importance share is $T_1 / \sum T_j = 6.30 / 12.60 = 0.500$, and a $1:2$ Euler-matched bench model ($\lambda_L = 0.50$, $V_m = 2 V_p$) measuring $\Delta p_m = 32.0\text{ kPa}$ predicts $\Delta p_p = 32.0 / 4 = 8.00\text{ kPa}$.
2. **GUM & MSA:** With $u_A = 0.024\text{ mm}$, $u_B = 0.032\text{ mm}$ ($r = 0$, $k = 2.00$), $u_c = 0.0400\text{ mm}$, $U_{95} = 0.0800\text{ mm}$, and $r_U = 0.0800 / 0.600 = 0.1333$. Meanwhile, $\sigma_{\text{GRR}} = 0.0200\text{ mm}$ yields $\% \text{Tol}_{GRR} = 100(3 \times 0.0200 / 0.600) = 10.00\%$.
3. **Attenuated capability & Weibull:** With true $\sigma_{\text{proc}} = 0.100\text{ mm}$ and $\mu_{\text{shift}} = 0.060\text{ mm}$, true $C_{pk} = 0.540 / 0.300 = 1.800$, while $\sigma_{\text{obs}} = \sqrt{0.100^2 + 0.020^2} = 0.10198\text{ mm}$ attenuates observed $C_{pk,\text{obs}} = 0.540 / (3 \times 0.10198) = 1.765$. Weibull $\beta = 2.50, \eta = 4000\text{ h}$ gives $B_{10} = 4000(-\ln 0.90)^{0.40} = 1626.0\text{ h}$.

## 4. Assumptions and Scope Boundaries

Chaining linearized tolerances, normal capability, and single-mode Weibull laws assumes independent error sources and stationary process statistics. All audit examples are synthetic instructional syntheses with no clinical trial, regulatory submission, or commercial quality-system claims.
