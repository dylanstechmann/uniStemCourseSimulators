# Case Analysis: Support-Reaction Indeterminacy, Friction Bounds, and Model Identifiability

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Why External Equilibrium Measurements Can Be Non-Unique

Engineering statics teaches not only how to compute reactions from known loads, but also how to recognize when scalar measurements fail to **identify** underlying physical parameters. Three canonical degeneracies arise repeatedly in structural and mechanical modeling:
1. **Distributed-load shape degeneracy:** External support reactions on a simply supported beam depend solely on the *total integrated load* $R = \int_0^L w(x)\,dx$ and its *centroid* $\bar{x}$. Consequently, infinitely many distinct symmetric load distributions sharing the same $(R, \bar{x})$ produce identical reactions $R_A$ and $R_B$.
2. **Non-impending static friction degeneracy:** Because Coulomb friction obeys the inequality $|f| \le \mu_s N$, measuring equilibrium forces on a stationary block pulled by horizontal force $F_0 < \mu_s N$ proves only $f = F_0$ and bounds $\mu_s \ge F_0 / N$—it cannot identify the true value of $\mu_s$.
3. **Statically indeterminate contact sharing:** A rigid four-legged table resting on a flat rigid floor or a block resting on multiple separated friction patches has more unknown reactions than rigid-body equilibrium equations, making individual leg loads indeterminate without elastic compliance (`mechanics-of-materials`).

## 2. Orthogonal Probes That Break Static Degeneracies

To discriminate between competing models that match external support reactions identically, an analyst must introduce an **orthogonal measurement** sensitive to internal force distribution or impending threshold transitions:
- **Internal bending-moment or curvature cut:** Even when two symmetric loads share identical $(R_A, R_B)$, their internal bending moments $M(L/2)$ diverge wherever load concentration shifts toward or away from midspan.
- **Impending-slip ramp test:** Increasing tangential load quasi-statically until first micro-slip initiates identifies $\mu_s = F_{\text{slip}} / N$ directly at the boundary of the friction cone.

## 3. Worked Example: Uniform vs. Symmetric Tent Load Identifiability

Compare two synthetic load profiles over a $4.00\text{ m}$ simply supported beam (pin $A$ at $x = 0$, roller $B$ at $x = 4.00\text{ m}$):
- **Model C1 (uniform load):** $w_0 = 15.0\text{ kN/m}$ across $0 \le x \le 4.00\text{ m}$ gives total load $60.0\text{ kN}$ and reactions $R_A = R_B = 30.0\text{ kN}$.
- **Model C2 (symmetric tent load):** $w(x)$ rises linearly from $0$ at both ends to $w_{\text{peak}} = 30.0\text{ kN/m}$ at $x = 2.00\text{ m}$, giving total load $\frac{1}{2}(4.00)(30.0) = 60.0\text{ kN}$ and identical reactions $R_A = R_B = 30.0\text{ kN}$.
- **Midspan moment separation:** At $x = 2.00\text{ m}$, Model C1 yields $M_{C1}(2.00) = \frac{15.0(4.00)^2}{8} = 30.0\text{ kN}\cdot\text{m}$. For Model C2, the half-triangle over $0 \le x \le 2.00\text{ m}$ carries $30.0\text{ kN}$ centered at $2/3\text{ m}$ left of midspan, giving $M_{C2}(2.00) = 30.0(2.00) - 30.0(2/3) = 40.0\text{ kN}\cdot\text{m}$—a $33.3\%$ increase over Model C1 despite identical support reactions!

## 4. Model Assumptions and Scope Boundaries

All model-identifiability comparisons assume rigid-body statics and known support geometry. Resolving indeterminate supports or designing beams to meet code-prescribed deflection and strength limits belongs to `mechanics-of-materials` and `structural-design-site-systems`, never replacing licensed PE engineering judgment or building-code review.
