# Reliability Engineering: Weibull Hazard Scaling, Redundancy, FMEA RPN, and Accelerated Life Testing

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Weibull Distribution, Hazard Rate, and $B_p$ Life Quantiles

Time-to-failure modeling in reliability engineering captures evolving physical failure rates across a component's lifecycle through the two-parameter **Weibull distribution**, parameterized by dimensionless shape $\beta > 0$ and characteristic life (scale) $\eta > 0$ (where $R(\eta) = e^{-1} \approx 0.3679$, regardless of $\beta$):

$$R(t) = \exp\!\left[-\left(\frac{t}{\eta}\right)^{\beta}\right], \qquad h(t) = \frac{f(t)}{R(t)} = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1}.$$

The shape parameter $\beta$ diagnoses the active physical failure regime along the classical bathtub curve:

- **$\beta < 1$ (decreasing hazard):** Infant mortality caused by latent manufacturing flaws, assembly defects, or weak solder joints (remediated via burn-in screening and quality control).
- **$\beta = 1$ (constant hazard $h = 1/\eta$):** Memoryless exponential random failures ($\text{MTTF} = \eta$; preventive replacement provides zero reliability benefit).
- **$\beta > 1$ (increasing hazard):** Wear-out physics such as fatigue crack propagation, bearing spalling, elastomeric seal hardening, or dielectric aging (remediated via scheduled preventive replacement or stress derating).

Inverting $R(B_p) = 1 - p/100$ yields the $B_p$ quantile life (for example, $B_{10}$ life where $10\%$ fail and $90\%$ survive), and double-taking natural logarithms linearizes survival data for Weibull probability plotting:

$$B_p = \eta\,\left[-\ln\!\left(1 - \frac{p}{100}\right)\right]^{1/\beta}, \qquad \ln\!\left[-\ln R(t)\right] = \beta\ln t - \beta\ln\eta.$$

## 2. Series/Parallel Redundancy, FMEA, and Arrhenius Acceleration

For statistically independent subsystems, a **series** architecture fails if *any* component fails ($R_{\text{sys}} = \prod_{i=1}^{m} R_i$), whereas an active **parallel** architecture fails only if *every* component fails ($R_{\text{sys}} = 1 - \prod_{i=1}^{m}(1 - R_i)$).

Design Failure Modes and Effects Analysis (**FMEA**) ranks failure modes on ordinal 1–10 scales for Severity ($S$), Occurrence ($O$), and Detection ($D$), forming Risk Priority Number $RPN = S \times O \times D$. Crucially, a catastrophic hazard ($S = 10$) with low occurrence ($O = 2$) and reliable detection ($D = 2$) yields $RPN = 40$—far smaller than a trivial nuisance mode ($S = 3, O = 7, D = 7 \implies RPN = 147$). Sound reliability reviews therefore gate directly on Severity and Criticality ($S \times O$) or Action Priority tables rather than thresholding on $RPN$ alone.

To compress multi-year wear-out life tests into feasible lab durations, **Arrhenius Accelerated Life Testing (ALT)** elevates absolute test temperature $T_{\text{test}} > T_{\text{use}}$ (in kelvins) when degradation obeys a single thermally activated mechanism with activation energy $E_a$ (Boltzmann's constant $k_B = 8.6173 \times 10^{-5}\text{ eV/K}$):

$$AF = \exp\!\left[\frac{E_a}{k_B}\left(\frac{1}{T_{\text{use}}} - \frac{1}{T_{\text{test}}}\right)\right], \qquad t_{\text{use}} = AF \cdot t_{\text{test}}.$$

## 3. First-Principles Derivation: Hazard ODE, $k$-out-of-$n$ & Cut-Set Bounds, and Zero-Failure Sizing

### 3.1 Differential Survival–Hazard Relationship and Weibull Moments

Define cumulative failure probability $F(t) = P(T \le t) = 1 - R(t)$ with density $f(t) = F'(t) = -R'(t)$. The instantaneous **hazard rate** $h(t)$ is the conditional failure rate given survival up to time $t$:

$$h(t) = \lim_{\Delta t \to 0^{+}} \frac{P(t \le T < t + \Delta t \mid T \ge t)}{\Delta t} = \frac{f(t)}{R(t)} = -\frac{R'(t)}{R(t)} = -\frac{d}{dt}\ln R(t).$$

Integrating from $0$ to $t$ with initial condition $R(0) = 1$ yields the universal reliability law in terms of cumulative hazard $H(t) = \int_0^t h(u)\,du$:

$$R(t) = \exp\!\left(-\int_{0}^{t} h(u)\,du\right) = e^{-H(t)}.$$

Substituting the power-law Weibull hazard $h(t) = \frac{\beta}{\eta}(t/\eta)^{\beta - 1}$ immediately integrates to $H(t) = (t/\eta)^\beta$, yielding $R(t) = \exp(-(t/\eta)^\beta)$. Integrating survival over $[0, \infty)$ via substitution $u = (t/\eta)^\beta$ ($t = \eta u^{1/\beta}$, $dt = \frac{\eta}{\beta}u^{1/\beta - 1}du$) gives the exact Weibull Mean Time To Failure:

$$\text{MTTF} = \int_{0}^{\infty} R(t)\,dt = \eta\int_{0}^{\infty} \frac{1}{\beta}u^{1/\beta - 1} e^{-u}\,du = \eta\,\Gamma\!\left(1 + \frac{1}{\beta}\right),$$

where $\Gamma(\cdot)$ is the Gamma function ($\text{MTTF} = \eta$ at $\beta = 1$, $\text{MTTF} = \frac{\sqrt{\pi}}{2}\eta \approx 0.8862\,\eta$ at $\beta = 2$, and $\text{MTTF} = 2\eta$ at $\beta = 0.5$ due to the heavy right tail of infant-mortality survivors!).

### 3.2 Series Competing Risks, $k$-out-of-$n$ Redundancy, and Fault-Tree Minimal Cut Sets

1. **Series competing-risks hazard addition:** Because $R_{\text{sys}}(t) = \prod_{i=1}^{m} R_i(t) = \exp\!\left(-\sum_{i=1}^{m} H_i(t)\right)$, differentiating $-\ln R_{\text{sys}}(t)$ proves that **series hazard rates add identically**: $h_{\text{sys}}(t) = \sum_{i=1}^{m} h_i(t)$. For $m$ identical independent Weibull components sharing shape $\beta$, the system itself remains Weibull with shrunk characteristic life $\eta_{\text{sys}} = \eta\,m^{-1/\beta}$!
2. **$k$-out-of-$n$ active voting redundancy:** A system of $n$ identical independent units with component reliability $R(t)$ succeeds when at least $k$ units survive:
   $$R_{k/n}(t) = \sum_{j=k}^{n} \binom{n}{j} R(t)^j \left[1 - R(t)\right]^{n - j}.$$
   For **Triple Modular Redundancy ($2$-out-of-$3$ voting)**, $R_{2/3} = 3 R^2(1 - R) + R^3 = 3 R^2 - 2 R^3$. Solving $3 R^2 - 2 R^3 - R = -R(R - 1)(2R - 1) > 0$ proves a crisp threshold: $2$-out-of-$3$ voting outperforms a single unit **if and only if** $R > 0.50$ (below $R = 0.50$, majority voting actually *worsens* reliability because two failures become more probable than one!).
3. **Fault-Tree Minimal Cut Sets and Common-Cause Failure (CCF):** In complex networks or fault trees, a **minimal cut set** $M_r$ is a smallest set of basic component failures whose simultaneous occurrence causes system failure. System failure is the union $\bigcup_{r=1}^{s} M_r$. By inclusion–exclusion, exact system unreliability $Q_{\text{sys}} = 1 - R_{\text{sys}}$ obeys the **rare-event upper bound** and **independent cut-set approximation**:
   $$Q_{\text{sys}} = P\!\left(\bigcup_{r=1}^{s} M_r\right) \le \sum_{r=1}^{s} P(M_r), \qquad Q_{\text{sys}} \approx 1 - \prod_{r=1}^{s}\left[1 - P(M_r)\right].$$
   If a $2$-out-of-$3$ sensor triad feeds a single-point voter with reliability $R_v$, the minimal cut sets are $\{V\}, \{C_1, C_2\}, \{C_1, C_3\}, \{C_2, C_3\}$ and exact reliability is $R_{\text{sys}} = R_v\,(3 R^2 - 2 R^3)$: the voter caps system reliability at $R_v$ no matter how reliable the channels are! Likewise, under a **$\beta$-factor common-cause model** where fraction $\beta_{\text{CCF}}$ of component failure probability $Q = 1 - R$ strikes both channels of a 2-unit parallel pair simultaneously, unreliability becomes:
   $$Q_{\text{par,CCF}} = (1 - \beta_{\text{CCF}})^2 Q^2 + \beta_{\text{CCF}}\,Q.$$
   At $Q = 0.01$ ($R = 0.99$), ideal independent redundancy achieves $Q^2 = 0.0001$, whereas just $5\%$ common-cause coupling ($\beta_{\text{CCF}} = 0.05$) raises unreliability $6\times$ to $0.00059$!

### 3.3 Arrhenius Physics and Zero-Failure Demonstration Sample Sizing

When degradation proceeds via thermally activated chemical or diffusion kinetics with rate $r(T) = A_r \exp(-E_a / (k_B T))$, characteristic life scales inversely with rate ($\eta(T) \propto 1/r(T)$), directly producing $AF = \eta(T_{\text{use}}) / \eta(T_{\text{test}}) = \exp\!\left[\frac{E_a}{k_B}\left(\frac{1}{T_{\text{use}}} - \frac{1}{T_{\text{test}}}\right)\right]$.

To verify a reliability target $R(t_{\text{req}}) \ge R_{\text{req}}$ at confidence level $C$ (e.g., $C = 0.90$) using a **zero-failure Weibull demonstration test** on $n$ identical units each tested for equivalent use time $t_{\text{eq}} = AF \cdot t_{\text{test}}$ with known shape $\beta$, observe that under the boundary hypothesis $R(t_{\text{req}}) = R_{\text{req}}$ we have $\eta^{-\beta} = -\ln(R_{\text{req}}) / t_{\text{req}}^\beta$. The probability that all $n$ units survive $t_{\text{eq}}$ without a single failure is $[R(t_{\text{eq}})]^n = \exp\!\left(-n\,(t_{\text{eq}}/\eta)^\beta\right) = R_{\text{req}}^{\,n(t_{\text{eq}}/t_{\text{req}})^\beta}$. Setting this false-pass probability equal to $1 - C$ solves directly for the minimum test sample size:

$$n = \frac{\ln(1 - C)}{\ln R_{\text{req}}}\left(\frac{t_{\text{req}}}{AF \cdot t_{\text{test}}}\right)^{\beta}.$$

Notice the immense leverage of wear-out exponent $\beta > 1$ ("Bogey testing"): testing $2\times$ longer than $t_{\text{req}}$ at $\beta = 2.0$ cuts required prototype count $n$ by $2^2 = 4\times$!

## 4. Quantitative Scaling and Regime Comparison

### Table 4A: Weibull Failure Regimes and Maintenance Strategy

| Shape $\beta$ | Hazard $h(t)$ Trend | $B_{10} / \eta$ | $\text{MTTF} / \eta = \Gamma(1 + 1/\beta)$ | Dominant Physics | Optimal Engineering Response |
| ---: | --- | ---: | ---: | --- | --- |
| $0.5$ | Rapidly decreasing | $0.0111$ | $2.000$ | Severe infant mortality / defects | Burn-in screening; tighten manufacturing QC |
| $1.0$ | Constant ($1/\eta$) | $0.1054$ | $1.000$ | Random external shocks / memoryless | Redundancy; preventive replacement useless |
| $2.0$ | Linearly increasing | $0.3246$ | $0.886$ | Fatigue, seal wear, bearing rolling contact | Stress derating; scheduled preventive replacement |
| $3.5$ | Steeply increasing | $0.5257$ | $0.900$ | Rapid wear-out / corrosion breakthrough | Tight overhaul intervals before $B_{10}$ knee |

### Table 4B: System Redundancy Scaling at Component Reliability $R = 0.900$ ($Q = 0.100$)

| Architecture | Exact Reliability Expression | $R_{\text{sys}}$ ($R = 0.900$) | Unreliability $Q_{\text{sys}}$ | Failure-Rate Bottleneck |
| --- | --- | ---: | ---: | --- |
| 2-unit Series | $R^2$ | $0.8100$ | $0.1900$ | Weakest link; hazards sum |
| Single Unit | $R$ | $0.9000$ | $0.1000$ | Baseline component physics |
| 2-out-of-3 Voting (ideal) | $3R^2 - 2R^3$ | $0.9720$ | $0.0280$ | Beats single unit iff $R > 0.50$ |
| 2-out-of-3 + Series Voter ($R_v = 0.980$) | $R_v(3R^2 - 2R^3)$ | $0.9526$ | $0.0474$ | Single-point voter dominates cut sets |
| 2-unit Parallel (independent) | $1 - (1 - R)^2$ | $0.9900$ | $0.0100$ | Independent dual failure required |
| 2-unit Parallel ($\beta_{\text{CCF}} = 0.05$) | $1 - [(0.95)^2 Q^2 + 0.05 Q]$ | $0.9860$ | $0.0140$ | Common-cause coupling caps gain |

## 5. Worked Example: Synthetic Weibull $B_{10}$ Life, Redundancy, and Arrhenius Factor

Consider a synthetic seal assembly modeled with Weibull parameters $\beta = 2.00$ and $\eta = 4000\text{ h}$, operating at $T_{\text{use}} = 310\text{ K}$ and accelerated at $T_{\text{test}} = 360\text{ K}$ with activation energy $E_a = 0.700\text{ eV}$:

1. **Survival at $t = 1200\text{ h}$ & $B_{10}$ life:**
   $$R(1200) = \exp\!\left[-\left(\frac{1200}{4000}\right)^{2.00}\right] = \exp(-0.0900) = 0.91393,$$
   $$B_{10} = 4000\,[-\ln(0.90)]^{1/2.00} = 4000\,(0.105361)^{0.5} = 1298.4\text{ h},$$
   with $\text{MTTF} = 4000\,\Gamma(1.5) = 4000(0.8862) = 3545\text{ h}$—notice $B_{10}$ is nearly $3\times$ shorter than MTTF!
2. **Active parallel & $2$-out-of-$3$ backup:** Two independent parallel units raise mission reliability to $R_{\text{par}} = 1 - (1 - 0.91393)^2 = 1 - 0.08607^2 = 0.99259$, while a $2$-out-of-$3$ voting triad achieves $R_{2/3} = 3(0.91393)^2 - 2(0.91393)^3 = 0.97905$.
3. **Arrhenius acceleration:**
   $$AF = \exp\!\left[\frac{0.700}{8.6173 \times 10^{-5}}\left(\frac{1}{310} - \frac{1}{360}\right)\right] = \exp\!\left(8123.2 \times 4.4803 \times 10^{-4}\right) = \exp(3.6394) = 38.07,$$
   compressing $38{,}070\text{ h}$ of field wear into $1000\text{ h}$ of accelerated oven testing.
4. **Zero-failure test check:** Demonstrating $R(1200\text{ h}) \ge 0.90$ at $90\%$ confidence ($C = 0.90$) with $\beta = 2.00$ tested for $t_{\text{eq}} = 1200\text{ h}$ requires $n = \lceil \ln(0.10) / \ln(0.90) \rceil = \lceil 21.85 \rceil = 22$ zero-failure units, dropping to just $n = \lceil 21.85 / 4 \rceil = 6$ units if equivalent test duration doubles to $2400\text{ h}$!

## 6. Model Breakdown and Experimental Confounders

1. **Common-Cause Failures Breaking Parallel Independence:** Shared power rails, vibration modes, contaminated elastomer batches, or cooling loss defeat independent parallel multiplication $1 - Q^2$; physically diverse redundancy and CCF modeling are mandatory in safety-critical engineering.
2. **Arrhenius Mechanism Switching Above Thermal Thresholds:** Pushing $T_{\text{test}}$ past a polymer glass-transition temperature $T_g$, solder reflow threshold, or lubricant oxidation boundary triggers a new high-$E_a$ failure mode absent at $T_{\text{use}}$, producing drastically misleading $AF$ extrapolations. Testing at $\ge 3$ temperature tiers verifies Arrhenius linearity and checks whether Weibull $\beta$ stays constant across stress levels!
3. **Right-Censoring and Competing Failure Modes:** Stopping a life test when half the units still run (Type I/II censoring) or mixing distinct failure mechanisms (early infant defects + late fatigue) produces kinked, non-linear Weibull plots; dropping censored survivors biases $\hat{\eta}$ severely downward and requires Maximum Likelihood Estimation (MLE) for censored competing-risk data.
4. **FMEA RPN Multiplication Bias:** Because $S, O, D$ are non-interval ordinal ranks, multiplying them creates gaps and ties that can rank catastrophic $S = 10$ modes below harmless nuisance modes; always audit $S \ge 9$ rows unconditionally.

## 7. Assumptions and Scope Boundaries

Series, parallel, and $k$-out-of-$n$ formulas assume statistically independent failures unless common-cause coupling is modeled explicitly. Arrhenius scaling assumes a single invariant thermal activation energy $E_a$ and constant Weibull shape $\beta$ across $T_{\text{use}}$ to $T_{\text{test}}$. All reliability calculations here are original synthetic engineering teaching models and explicitly exclude clinical shelf-life claims, medical-device FDA/EMA regulatory qualification, PE safety stamping, or commercial warranty certification.
