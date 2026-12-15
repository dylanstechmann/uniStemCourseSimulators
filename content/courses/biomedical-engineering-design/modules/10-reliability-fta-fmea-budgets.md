# Reliability Architecture, Fault Tree Cut Sets, and Quantitative FMEA Budgets

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Series, Active Parallel, and $k$-out-of-$n$ Reliability Architectures

Evaluating whether a biomedical instrument meets uptime targets over mission duration $t_m$ requires combining component reliability functions $R_i(t) = P(T_i > t)$. Under constant failure rate $\lambda_i$, exponential survival obeys $R_i(t) = e^{-\lambda_i t}$ with mean time to failure $\text{MTTF}_i = 1/\lambda_i$.

- **Series architecture:** Every subsystem must operate; total hazard adds and reliability multiplies:
  $$R_{\text{series}}(t) = \prod_{i=1}^m R_i(t) = \exp\left(-t\sum_{i=1}^m \lambda_i\right), \qquad \lambda_{\text{sys}} = \sum_{i=1}^m \lambda_i.$$
- **Active parallel redundancy ($1$-out-of-$n$):** System fails only if all $n$ independent branches fail simultaneously:
  $$R_{\text{parallel}}(t) = 1 - \prod_{i=1}^n \left(1 - R_i(t)\right).$$
- **General $k$-out-of-$n$ voting:** With $n$ identical independent channels of reliability $R$, at least $k$ must survive:
  $$R_{k/n} = \sum_{j=k}^n \binom{n}{j}\,R^j\,(1 - R)^{n - j}.$$

## 2. Fault Tree Analysis (FTA) and Minimal Cut Sets

Fault Tree Analysis models top-down logical combinations of basic failure events (AND/OR gates) that trigger a defined system top event $T$. Reducing the Boolean tree yields **minimal cut sets** $C_1, C_2, \dots, C_m$—each being a smallest combination of basic events whose simultaneous occurrence guarantees $T$. For two independent minimal cut sets $C_1$ and $C_2$, exact inclusion-exclusion gives:

$$P(T) = P(C_1 \cup C_2) = P(C_1) + P(C_2) - P(C_1)\,P(C_2).$$

For many rare minimal cut sets ($P(C_j) \ll 1$), the first-order rare-event upper bound $P(T) \le \sum_j P(C_j)$ provides a rapid conservative screening estimate.

## 3. Quantitative FMEA Hazard Allocation

Failure Modes and Effects Analysis (FMEA) inventories component failure modes, causes, and local/system effects. While qualitative tables often compute an integer Risk Priority Number $\text{RPN} = S \times O \times D$ (Severity $\times$ Occurrence $\times$ Detection), multiplying ordinal ratings suffers a well-known mathematical pitfall: a high-severity hazard with low occurrence and high detectability can produce the exact same RPN as a minor nuisance failure! Quantitative engineering FMEA therefore supplements ordinal screening with explicit failure-rate budgets $\lambda_{\text{mode}} \le \lambda_{\text{alloc}}$ and single-fault tolerance gates for catastrophic severity tiers.

## 4. Worked Example: Series-Parallel Instrument Node and Fault Tree

1. **Series-parallel subsystem:** A synthetic monitor pairs a series power supply ($R_1 = 0.990$) with two active parallel redundant pressure sensors ($R_2 = 0.950$ each):
   $$R_{\text{pair}} = 1 - (1 - 0.950)^2 = 0.9975, \qquad R_{\text{sys}} = 0.990 \times 0.9975 = 0.987525.$$
2. **Fault tree minimal cut sets:** Suppose $T$ occurs if both independent power rails $A$ and $B$ fail ($P(A) = 0.020$, $P(B) = 0.030$) OR if watchdog comparator $C$ fails ($P(C) = 0.0040$). Minimal cut sets are $C_1 = \{A, B\}$ with $P(C_1) = 0.00060$ and $C_2 = \{C\}$ with $P(C_2) = 0.0040$:
   $$P(T) = 0.00060 + 0.0040 - (0.00060)(0.0040) = 0.0045976.$$

## 5. Model Assumptions and Scope Boundaries

Series-parallel and minimal-cut-set equations assume statistically independent component failures and neglect common-cause failures (shared power surges, thermal overstress, or firmware bugs) unless explicitly modeled as a single-point cut set. Constant hazard $\lambda$ ignores infant-mortality and wear-out phases. These reliability models are strictly non-clinical engineering tools and do not constitute regulatory risk-management dossier compliance.
