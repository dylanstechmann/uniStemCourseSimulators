# Reliability Architecture, Fault Tree Cut Sets, and Quantitative FMEA Budgets

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Reliability Functions, Hazard Rate, and Survival Distributions

Biomedical benchtop instruments, continuous monitoring electronics, and electromechanical actuators must sustain specified performance probabilities across a planned operating mission $t_m$. Let $T > 0$ be the continuous random time-to-failure of a non-repairable component with probability density $f(t)$ and cumulative failure probability (unreliability) $F(t) = P(T \le t)$. The **reliability (survival) function** is $R(t) = P(T > t) = 1 - F(t)$.

The **instantaneous hazard rate** (conditional failure rate given survival up to $t$) is defined as:

$$h(t) = \lim_{\Delta t \to 0} \frac{P(t < T \le t + \Delta t \mid T > t)}{\Delta t} = \frac{f(t)}{R(t)} = -\frac{1}{R(t)}\frac{dR}{dt}.$$

Integrating $-\frac{dR}{R} = h(\tau)\,d\tau$ from $0$ to $t$ with initial condition $R(0) = 1$ yields the universal reliability-hazard identity:

$$R(t) = \exp\!\left(-\int_0^t h(\tau)\,d\tau\right) = \exp\!\left(-H(t)\right), \qquad \text{MTTF} = \int_0^\infty t\,f(t)\,dt = \int_0^\infty R(t)\,dt,$$

where $H(t) = \int_0^t h(\tau)\,d\tau$ is the cumulative hazard and the integration-by-parts identity $\text{MTTF} = \int_0^\infty R(t)\,dt$ holds for any non-negative lifetime distribution with finite mean.

## 2. First-Principles Derivation: Exponential vs. Weibull Scaling, Redundancy, and FTA Minimal Cut Sets

### 2.1 Exponential Constant-Hazard Survival and Weibull Bathtub Scaling

Two parametric hazard models span the classical engineering **bathtub curve**:

1. **Constant-hazard exponential model ($h(t) = \lambda$):** Integrating $H(t) = \lambda t$ gives memoryless survival and mean time to failure:
   $$R(t) = e^{-\lambda t}, \qquad \text{MTTF} = \int_0^\infty e^{-\lambda t}\,dt = \frac{1}{\lambda}.$$
   Evaluating conditional survival $P(T > t + s \mid T > t) = \frac{R(t + s)}{R(t)} = \frac{e^{-\lambda(t+s)}}{e^{-\lambda t}} = e^{-\lambda s} = R(s)$ proves the **memoryless property**: a surviving constant-hazard component is statistically "as good as new," so preventive scheduled replacement cannot improve reliability in the flat random-failure mid-life regime.
2. **Two-parameter Weibull model ($h(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1}$):** Integrating the power-law hazard with shape parameter $\beta > 0$ and characteristic scale life $\eta > 0$ yields:
   $$H(t) = \int_0^t \frac{\beta}{\eta}\left(\frac{\tau}{\eta}\right)^{\beta - 1} d\tau = \left(\frac{t}{\eta}\right)^\beta \implies R(t) = \exp\!\left[-\left(\frac{t}{\eta}\right)^\beta\right], \qquad \text{MTTF} = \eta\,\Gamma\!\left(1 + \frac{1}{\beta}\right).$$
   Notice that at $t = \eta$, $R(\eta) = e^{-1} = 0.3679$ ($63.2\%$ failed) for *every* $\beta$, while the shape exponent $\beta$ cleanly partitions all three bathtub phases:
   - **$\beta < 1$ (Infant mortality / early-life burn-in):** $h(t)$ decreases strictly with time; factory burn-in screening removes weak solder joints or early defects before shipment.
   - **$\beta = 1$ (Useful random-failure life):** $h(t) = 1/\eta = \lambda$ recovers the constant-hazard exponential model.
   - **$\beta > 1$ (Wear-out / fatigue / bearing degradation):** $h(t)$ increases strictly with time ($\beta = 2$ gives Rayleigh linearly rising hazard), justifying preventive part replacement well before $t \sim \eta$.

### 2.2 Series, Active Parallel, and $k$-out-of-$n$ Redundancy Architectures

For $m$ statistically independent subsystems operating simultaneously over mission time $t$:

- **Series architecture (no redundancy):** Every unit must survive, so survival probabilities multiply and hazards add linearly:
  $$R_{\text{series}}(t) = \prod_{i=1}^m R_i(t) = \exp\!\left(-\int_0^t \sum_{i=1}^m h_i(\tau)\,d\tau\right) \implies \lambda_{\text{sys}} = \sum_{i=1}^m \lambda_i \quad \text{(exponential)}.$$
- **Active parallel redundancy ($1$-out-of-$n$):** System failure occurs only when all $n$ independent branches fail simultaneously, multiplying *unreliabilities* $Q_i = 1 - R_i$:
  $$R_{\text{parallel}}(t) = 1 - \prod_{i=1}^n \left(1 - R_i(t)\right) = 1 - (1 - R(t))^n \quad \text{(identical units)}.$$
  Computing the MTTF of a two-unit identical exponential parallel pair exposes a subtle non-intuitive limit:
  $$\text{MTTF}_{\text{par},2} = \int_0^\infty \left[1 - (1 - e^{-\lambda t})^2\right] dt = \int_0^\infty \left(2 e^{-\lambda t} - e^{-2\lambda t}\right) dt = \frac{2}{\lambda} - \frac{1}{2\lambda} = \frac{3}{2\lambda}.$$
  Parallel redundancy raises MTTF by only $50\%$ (not $100\%$), yet for short missions ($\lambda t \ll 1$), unreliability plunges quadratically from $Q_1 \approx \lambda t$ down to $Q_{\text{par},2} \approx (\lambda t)^2$!
- **General $k$-out-of-$n$ voting architecture:** When $n$ identical independent channels (each with reliability $R$) must deliver at least $k$ working outputs (e.g., $2$-out-of-$3$ triple-modular sensor voting to tolerate one faulty sensor without single-point false alarms):
  $$R_{k/n} = \sum_{j=k}^n \binom{n}{j}\,R^j\,(1 - R)^{n - j}.$$
  For $k = 2, n = 3$, this expands cleanly to $R_{2/3} = 3 R^2(1 - R) + R^3 = 3 R^2 - 2 R^3$, which improves over a single unit ($R_{2/3} > R$) strictly whenever $R > 0.50$.

### 2.3 Fault Tree Analysis (FTA) Minimal Cut Sets and Quantitative FMEA Allocation

**Fault Tree Analysis (FTA)** translates a defined system failure **top event** $T$ into a Boolean structure function of basic component failure events using AND (intersection $\cap$) and OR (union $\cup$) gates. Applying Boolean distributive and absorption laws reduces any coherent fault tree to its **minimal cut sets** $C_1, C_2, \dots, C_m$—each being an irreducible smallest subset of basic events whose simultaneous occurrence triggers $T$ ($T = \bigcup_{i=1}^m C_i$).

By the **Poincaré inclusion–exclusion theorem**, the exact top-event failure probability is:

$$P(T) = P\!\left(\bigcup_{i=1}^m C_i\right) = \sum_{i=1}^m P(C_i) - \sum_{1 \le i < j \le m} P(C_i \cap C_j) + \sum_{1 \le i < j < k \le m} P(C_i \cap C_j \cap C_k) - \cdots.$$

For two independent minimal cut sets $C_1$ and $C_2$ sharing no basic events, this is exact with two terms: $P(T) = P(C_1) + P(C_2) - P(C_1)\,P(C_2)$. When many rare cut sets exist ($P(C_i) \ll 1$), truncating at the first sum provides the conservative **rare-event upper bound** $P(T) \le \sum_{i=1}^m P(C_i)$, while the **Esary–Proschan bound** $P(T) \le 1 - \prod_{i=1}^m (1 - P(C_i))$ tightens the estimate even when cut sets share repeated basic events. Crucially, any single-element cut set $\{A\}$ represents a **single-point failure** dominating system risk unless removed by redundancy.

Bottom-up **Failure Modes and Effects Analysis (FMEA)** complements FTA by cataloging every component failure mode. Although qualitative FMEA tables compute an ordinal Risk Priority Number $\text{RPN} = S \times O \times D$ (Severity $\times$ Occurrence $\times$ Detection), multiplying non-linear ordinal ranks suffers a fatal mathematical flaw: a catastrophic severity event ($S = 10, O = 2, D = 2 \implies \text{RPN} = 40$) ranks *below* a harmless cosmetic nuisance ($S = 2, O = 5, D = 5 \implies \text{RPN} = 50$). Quantitative engineering FMEA therefore replaces raw RPN ranking with explicit top-down **hazard-rate budget allocation** ($\sum_i \lambda_i \le \lambda_{\text{target}}$) and mandatory single-fault-tolerance rules on all high-severity tiers.

## 3. Quantitative Scaling & Regime Comparison Table

| Reliability / Risk Regime | Mathematical Signature | Short-Mission Scaling ($Q \ll 1$) | Validity Criterion | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| Exponential random life | $h(t) = \lambda$, $R(t) = e^{-\lambda t}$ | $Q(t) \approx \lambda t$ | Memoryless flat bathtub ($\beta = 1$) | Unnecessary preventive swaps waste cost without lowering $\lambda$ |
| Weibull wear-out | $h(t) = \frac{\beta}{\eta}(t/\eta)^{\beta-1}$, $\beta > 1$ | $Q(t) \approx (t/\eta)^\beta$ | Progressive fatigue, seal wear, bearing aging | Exponential extrapolation severely overestimates late-life survival |
| Active parallel ($1$-out-of-$n$) | $R_{\text{par}} = 1 - (1 - R)^n$ | $Q_{\text{sys}} \approx Q^n$ | Truly independent failure causes | Common-cause failure ($\beta_{\text{CCF}}$) collapses $Q^n$ back to $\beta_{\text{CCF}} Q$ |
| Triple-modular voting ($2$-of-$3$) | $R_{2/3} = 3R^2 - 2R^3$ | $Q_{2/3} \approx 3 Q^2$ | $R > 0.50$; reliable majority voter | Single-point voter failure caps $R_{\text{sys}} \le R_{\text{voter}}$ |
| FTA rare-event bound | $P(T) \le \sum_i P(C_i)$ | Tight when $\sum P(C_i) \ll 0.1$ | Coherent fault tree; rare cut sets | Omitting shared basic events between cut sets miscomputes $P(C_i \cap C_j)$ |

## 4. Worked Example: Series-Parallel Node, Fault Tree Cut Sets, and Weibull Voting

1. **Series-parallel subsystem:** A synthetic benchtop pressure monitor pairs a series power supply ($R_1 = 0.990$) with two active parallel redundant pressure sensors ($R_2 = 0.950$ each):
   $$R_{\text{pair}} = 1 - (1 - 0.950)^2 = 0.9975, \qquad R_{\text{sys}} = 0.990 \times 0.9975 = 0.987525.$$
   Notice the series power supply accounts for $80\%$ of total system unreliability ($0.010$ vs. $0.0025$).
2. **Fault tree minimal cut sets:** Top event $T$ occurs if both independent rails $A$ and $B$ fail ($P(A) = 0.020$, $P(B) = 0.030$) OR if watchdog comparator $C$ fails ($P(C) = 0.0040$). Minimal cut sets are $C_1 = \{A, B\}$ ($P(C_1) = 0.00060$) and $C_2 = \{C\}$ ($P(C_2) = 0.0040$):
   $$P(T) = 0.00060 + 0.0040 - (0.00060)(0.0040) = 0.0045976.$$
3. **Weibull wear-out with $2$-out-of-$3$ voting:** Three independent wear-out valves have Weibull parameters $\beta = 2.50$ and $\eta = 10000\text{ h}$. At mission time $t = 2500\text{ h}$, single-valve survival is $R(2500) = \exp[-(0.25)^{2.50}] = e^{-0.03125} = 0.96923$, and $2$-out-of-$3$ voting raises reliability to $R_{2/3} = 3(0.96923)^2 - 2(0.96923)^3 = 0.99722$, slashing unreliability by $11\times$ (from $3.08\%$ to $0.278\%$).

## 5. Model Breakdown & Engineering Confounders

1. **Common-cause failures (CCF):** Shared voltage spikes, shared cooling loss, or identical embedded-firmware bugs defeat parallel redundancy simultaneously; a mere $5\%$ beta-factor ($\beta_{\text{CCF}} = 0.05$) floors dual-channel unreliability at $0.05\,Q$ regardless of how small $Q^2$ becomes.
2. **Voter and switch single-point failures:** In $k$-out-of-$n$ or standby architectures, the switching relay or majority voter sits in series with the redundant block and must be modeled explicitly in the fault tree.
3. **Non-constant mission stress and dormant undetected faults:** Components sitting in standby suffer latent dormant failures unless periodically exercised by self-test diagnostics, violating active-parallel independence.
4. **Ordinal RPN misallocation:** Relying on raw $S \times O \times D$ thresholds instead of severity-stratified failure-rate budgets can leave single-point high-severity cut sets unmitigated.

All reliability, FTA, and FMEA calculations in this module are strictly non-clinical synthetic engineering exercises and do not constitute ISO 14971 regulatory risk-management dossier compliance.
