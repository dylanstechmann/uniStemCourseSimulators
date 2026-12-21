# Ethical Frameworks, Principlism, Belmont/Helsinki Foundations, and Quantitative Decision Models

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial execution, regulatory approval, dosing, or institutional IRB authorization claims.

## 1. Principlism, Belmont, and Helsinki as Analytic Constraints

Modern biomedical research ethics relies on structured normative principles that bound acceptable inquiry before empirical protocols begin. The **Belmont Report** (1979) organizes research ethics around three core commitments:

1. **Respect for Persons:** Treating autonomous agents as decision-makers capable of informed deliberation while protecting individuals with diminished decision-making capacity.
2. **Beneficence:** Maximizing plausible scientific or societal benefit while minimizing foreseeable physical, informational, and psychological harm.
3. **Justice:** Distributing research burdens and benefits fairly across populations rather than concentrating risk on vulnerable groups while reserving downstream benefits for others.

Beauchamp and Childress extend these commitments into **four-principle principlism** by separating non-maleficence (avoiding net harm) from beneficence (actively promoting welfare) alongside autonomy and justice. The World Medical Association **Declaration of Helsinki** articulates complementary research safeguards: scientific validity is itself an ethical prerequisite (an underpowered or poorly designed study imposes risk without epistemic gain), independent oversight must precede initiation, and individual participant welfare takes priority over aggregate scientific curiosity.

Because competing principles often pull in opposite directions—for instance, maximizing statistical certainty versus minimizing participant exposure to uncertain risk—rigorous bioethical analysis pairs qualitative principle specification with quantitative decision theory.

## 2. First-Principles Formal Derivation: Decision Frontiers, EVPI, and Moral Uncertainty

### 2.1 Expected-Utility Switching Frontiers, Harm-Aversion Bounds, and Value of Information

Let an oversight board or research team choose among discrete study governance policies $a \in \mathcal{A}$ across uncertain scientific or risk states $s \in \mathcal{S}$ occurring with subjective prior probabilities $p(s) \ge 0$ ($\sum_{s \in \mathcal{S}} p(s) = 1$). Under **Bayesian expected utility**, each action-state outcome carries a scalar net value $U(a, s)$ decomposing into epistemic or societal benefit $B(a, s)$ and harm $H(a, s)$ weighted by a harm-aversion coefficient $\lambda > 0$:

$$E[U(a)] = \sum_{s \in \mathcal{S}} p(s)\,U(a, s), \qquad U(a, s) = B(a, s) - \lambda\,H(a, s).$$

Expected utility maximization selects $a^* = \arg\max_{a \in \mathcal{A}} E[U(a)]$. To identify where governance recommendations flip under epistemic or normative disagreement, consider two policies $a_1$ (conservative staged review) and $a_2$ (accelerated release) across two hazard states $s_1$ (benign, probability $p_1 = p$) and $s_2$ (severe artifact, probability $p_2 = 1 - p$), where $U(a_2, s_1) > U(a_1, s_1)$ and $U(a_1, s_2) > U(a_2, s_2)$. Equating $E[U(a_1)] = E[U(a_2)]$ yields:

$$p\,U(a_1, s_1) + (1 - p)\,U(a_1, s_2) = p\,U(a_2, s_1) + (1 - p)\,U(a_2, s_2).$$

Collecting terms in $p$ gives the exact **probability switching threshold** $p^*$:

$$p^* = \frac{U(a_1, s_2) - U(a_2, s_2)}{\left[U(a_2, s_1) - U(a_1, s_1)\right] + \left[U(a_1, s_2) - U(a_2, s_2)\right]}.$$

Whenever $p < p^*$, conservative policy $a_1$ strictly dominates in expectation; whenever $p > p^*$, accelerated policy $a_2$ leads. Notice that both numerator and denominator depend solely on state-wise utility gaps—precisely the ex-post regrets defined below.

Analogously, holding probabilities fixed while varying the normative **harm-aversion weight** $\lambda$, let $E[B(a)] = \sum_s p(s) B(a, s)$ and $E[H(a)] = \sum_s p(s) H(a, s)$ with $E[B(a_2)] > E[B(a_1)]$ and $E[H(a_2)] > E[H(a_1)]$. Setting $E[B(a_1)] - \lambda E[H(a_1)] = E[B(a_2)] - \lambda E[H(a_2)]$ solves directly for the **critical harm-aversion switching threshold** $\lambda^*$:

$$\lambda^* = \frac{E[B(a_2)] - E[B(a_1)]}{E[H(a_2)] - E[H(a_1)]}.$$

This marginal benefit-to-harm ratio translates qualitative non-maleficence debates into an auditable bound: any committee placing more than $\lambda^*$ units of moral weight per unit harm must select the conservative safeguard $a_1$, whereas risk-tolerant committees with $\lambda < \lambda^*$ prefer $a_2$.

Before committing irreversibly under uncertainty, oversight boards often ask whether running a preliminary low-risk verification assay is ethically worthwhile. That question is bounded from above by the **Expected Value of Perfect Information (EVPI)**—the expected gain from learning the true state $s$ prior to choosing $a$:

$$\text{EVPI} = \sum_{s \in \mathcal{S}} p(s)\max_{a \in \mathcal{A}} U(a, s) - \max_{a \in \mathcal{A}} \sum_{s \in \mathcal{S}} p(s)\,U(a, s).$$

To connect EVPI to regret theory, define ex-post **opportunity regret** in state $s$ as $R(a, s) = \max_{a' \in \mathcal{A}} U(a', s) - U(a, s) \ge 0$. Taking expectations over $s$ for any fixed policy $a$ yields:

$$E[R(a, s)] = \sum_{s \in \mathcal{S}} p(s)\max_{a' \in \mathcal{A}} U(a', s) - E[U(a)].$$

Because the first term is independent of $a$, minimizing expected regret $E[R(a, s)]$ produces the exact same optimal action $a^*$ as maximizing expected utility $E[U(a)]$, and evaluating $E[R(a^*, s)]$ proves the fundamental identity:

$$\text{EVPI} = \min_{a \in \mathcal{A}} E[R(a, s)] = E[R(a^*, s)] \ge 0.$$

Equivalently, an ethics board should never expend more than $\text{EVPI}$ units of delay cost or participant burden on an uncertainty-resolving pilot test, because even an idealized oracle cannot create more decision value than eliminating the optimal policy's expected regret.

### 2.2 Minimax Regret, Side Constraints, and Intertheoretic Moral Uncertainty

When prior probabilities $p(s)$ are deeply ambiguous or catastrophic downside harms make average-case weighting unacceptable, **minimax regret** abandons state probabilities altogether and minimizes the worst-case ex-post opportunity loss:

$$R_{\max}(a) = \max_{s \in \mathcal{S}} R(a, s), \qquad a_{\text{MMR}} = \arg\min_{a \in \mathcal{A}} R_{\max}(a).$$

In a two-policy, two-state matrix with positive off-diagonal regrets $R_{11} = R(a_1, s_1)$ and $R_{22} = R(a_2, s_2)$ (and $R_{12} = R_{21} = 0$), pure minimax regret selects $a_1$ whenever $R_{11} < R_{22}$, which algebraically matches expected utility at the exact **equal-regret threshold** $p^* = R_{22} / (R_{11} + R_{22})$ whenever $p^* > 0.50$. If randomized policies mixing $a_1$ with probability $\alpha$ and $a_2$ with probability $1 - \alpha$ were permitted, equalizing state regrets $\alpha R_{11} = (1 - \alpha) R_{22}$ yields the theoretical minimum worst-case regret $R_{\text{mix}}^* = \frac{R_{11} R_{22}}{R_{11} + R_{22}}$, though research governance typically restricts choices to deterministic protocols.

To formalize **moral uncertainty** across distinct ethical frameworks—for example, a consequentialist criterion $v_C(a)$ and a rights-bounded deontological criterion $v_D(a)$ assigned normalized credence weights $w_C + w_D = 1$—raw unnormalized scores cannot be summed directly because a theory with arbitrarily wider numerical units would dominate every decision (**intertheoretic fanaticism**). Applying **range normalization** maps each theory $k \in \{C, D\}$ onto $[0, 1]$ across the feasible set $\mathcal{A}_{\text{feas}}$:

$$V_k(a) = \frac{v_k(a) - \min_{a' \in \mathcal{A}_{\text{feas}}} v_k(a')}{\max_{a' \in \mathcal{A}_{\text{feas}}} v_k(a') - \min_{a' \in \mathcal{A}_{\text{feas}}} v_k(a')}, \qquad EC(a) = w_C\,V_C(a) + w_D\,V_D(a).$$

Finally, Belmont non-maleficence and Helsinki participant-primacy rules act as **lexicographic side constraints**: rather than folding severe rights violations into a smooth scalar penalty $\lambda H$, they filter the feasible policy space prior to optimization:

$$\mathcal{A}_{\text{feas}} = \left\{\,a \in \mathcal{A} : \max_{s : p(s) > \tau_{\min}} H(a, s) \le H_{\max}\,\right\}.$$

Any policy exceeding the absolute harm ceiling $H_{\max}$ in a non-negligible state is eliminated before $E[U(a)]$, $R_{\max}(a)$, or $EC(a)$ is evaluated.

## 3. Quantitative Scaling and Regime Comparison

The table compares five formal governance decision criteria applied to a synthetic two-state policy choice with competing upside benefit and downside artifact risk:

| Decision Criterion | Formal Rule | Relies on Prior $p(s)$? | Protects Against Severe Downside? | Primary Analytic Strength | Dominant Failure Mode |
| --- | --- | --- | --- | --- | --- |
| Risk-neutral expected utility | $\arg\max_a \sum_s p(s)\left[B(a,s) - H(a,s)\right]$ | Yes (linearly sensitive) | Weak (high gain can offset harm) | Maximizes average epistemic payoff | Approves catastrophic tail risk if $p(s_2)$ is small |
| Harm-averse weighted EU ($\lambda > 1$) | $\arg\max_a \left(E[B(a)] - \lambda E[H(a)]\right)$ | Yes (flips at $\lambda^*$) | Moderate (scales linearly with $\lambda$) | Explicit benefit-to-harm trade-off ratio | Requires defensible cardinal scale for $\lambda$ |
| Minimax regret | $\arg\min_a \max_s R(a, s)$ | No (prior-free) | High (caps worst opportunity loss) | Robust under deep probability ambiguity | Sensitive to irrelevant alternatives added to $\mathcal{A}$ |
| Lexicographic side-constrained EU | Optimize $E[U]$ over $\mathcal{A}_{\text{feas}}$ ($H \le H_{\max}$) | Yes (inside $\mathcal{A}_{\text{feas}}$) | Strict (hard harm boundary) | Encodes Helsinki participant primacy cleanly | Discontinuous cliff near boundary $H_{\max}$ |
| Normalized moral uncertainty | $\arg\max_a \sum_k w_k V_k(a)$ | Optional inside each $V_k$ | Depends on deontological credence $w_D$ | Transparent pluralistic aggregation | Scale-normalization dependence across theories |

Across regimes, combining a lexicographic harm ceiling with sensitivity checks on $p^*$, $\lambda^*$, and $\text{EVPI}$ exposes whether a recommendation is structurally robust or an artifact of fragile prior assumptions.

## 4. Worked Example: Expected Utility, Minimax Regret, Switching Bounds, and EVPI

Consider a synthetic regenerative-assay governance choice between two archival validation designs ($a_1$: conservative staged review; $a_2$: accelerated pooled release) under two competing hazard states ($s_1$: low artifact rate, $p_1 = 0.60$; $s_2$: severe assay artifact, $p_2 = 0.40$). Suppose net utilities are:

- State $s_1$: $U(a_1, s_1) = 40$, $U(a_2, s_1) = 70$.
- State $s_2$: $U(a_1, s_2) = 20$, $U(a_2, s_2) = -30$.

1. **Expected utility:**
   $$E[U(a_1)] = 0.60(40) + 0.40(20) = 24 + 8 = 32.0,$$
   $$E[U(a_2)] = 0.60(70) + 0.40(-30) = 42 - 12 = 30.0.$$
   Conservative action $a_1$ leads slightly ($32.0 > 30.0$).
2. **Minimax regret:**
   - In $s_1$, best utility is $70$, so $R(a_1, s_1) = 70 - 40 = 30$ and $R(a_2, s_1) = 0$.
   - In $s_2$, best utility is $20$, so $R(a_1, s_2) = 0$ and $R(a_2, s_2) = 20 - (-30) = 50$.
   Maximum regrets are $\max_s R(a_1, s) = 30$ and $\max_s R(a_2, s) = 50$. Thus minimax regret also selects $a_1$ ($30 < 50$), with a sharper margin than expected utility because $a_2$'s downside in $s_2$ creates large regret.
3. **Switching threshold $p^*$ and EVPI:**
   - The probability indifference point is $p^* = \frac{50}{30 + 50} = 0.625$: $p_1$ would need to rise only $2.5$ percentage points above $0.60$ before risk-neutral expected utility flips to $a_2$.
   - With perfect state information, expected utility is $0.60(70) + 0.40(20) = 50.0$, so:
     $$\text{EVPI} = 50.0 - 32.0 = 18.0 = E[R(a_1, s)] = 0.60(30) + 0.40(0).$$
   Thus a pre-release pilot assay costing less than $18.0$ utility units in delay or burden is worth running before choosing between $a_1$ and $a_2$.
4. **Moral uncertainty weighting:** If a normalized consequentialist score favors $a_2$ ($V_C(a_1) = 0.65, V_C(a_2) = 0.85$) with credence $w_C = 0.40$, while a normalized deontological safeguard score favors $a_1$ ($V_D(a_1) = 0.90, V_D(a_2) = 0.30$) with credence $w_D = 0.60$, then:
   $$EC(a_1) = 0.40(0.65) + 0.60(0.90) = 0.800, \qquad EC(a_2) = 0.40(0.85) + 0.60(0.30) = 0.520.$$

## 5. Model Breakdown and Governance Confounders

Formal decision matrices clarify ethical trade-offs, but five structural confounders cause quantitative models to break down if applied uncritically:

- **Incommensurability of harms and benefits:** Compressing irreversible participant injury, loss of public trust, and incremental scientific insight into one scalar $U = B - \lambda H$ masks qualitative moral differences that principlism treats as non-fungible.
- **State-space omission ("unknown unknowns"):** Expected utility and EVPI sum strictly over enumerated states $\mathcal{S}$; unmodeled failure modes (e.g., emergent downstream misuse or unexpected cohort re-identification) receive implicit zero probability and distort $p^*$.
- **Independence-of-irrelevant-alternatives failure in minimax regret:** Adding a high-upside but infeasible or ethically disqualified policy $a_3$ alters $\max_{a'} U(a', s)$ and can flip the minimax-regret ranking between $a_1$ and $a_2$ unless lexicographic filtering removes inadmissible options first.
- **Scale-choice manipulation under moral uncertainty:** Range normalization depends on the extreme endpoints of $\mathcal{A}_{\text{feas}}$, while variance normalization depends on how many redundant variations of similar policies are listed; both require sensitivity audits.
- **Institutional incentive distortion:** Committees anchored on optimistic investigator priors $p_1$ or narrow stakeholder representation can misestimate both $H(a, s)$ and $\lambda$, underscoring why Helsinki mandates independent review rather than self-scored utility tables.

## 6. Scope Boundaries

All frameworks, utilities, regret matrices, and EVPI calculations here are synthetic pedagogical models intended for conceptual bioethics reasoning. Clinical trial execution protocols, FDA/EMA regulatory submissions, human dosing schedules, clinical ethics consultations, and institutional IRB legal approvals are strictly excluded from this course.
