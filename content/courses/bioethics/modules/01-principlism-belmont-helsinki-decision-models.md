# Ethical Frameworks, Principlism, Belmont/Helsinki Foundations, and Quantitative Decision Models

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial execution, regulatory approval, dosing, or institutional IRB authorization claims.

## 1. Principlism, Belmont, and Helsinki as Analytic Constraints

Modern biomedical research ethics relies on structured normative principles that bound acceptable inquiry before empirical protocols begin. The **Belmont Report** (1979) organizes research ethics around three core commitments:

1. **Respect for Persons:** Treating autonomous agents as decision-makers capable of informed deliberation while protecting individuals with diminished decision-making capacity.
2. **Beneficence:** Maximizing plausible scientific or societal benefit while minimizing foreseeable physical, informational, and psychological harm.
3. **Justice:** Distributing research burdens and benefits fairly across populations rather than concentrating risk on vulnerable groups while reserving downstream benefits for others.

Beauchamp and Childress extend these commitments into **four-principle principlism** by separating non-maleficence (avoiding net harm) from beneficence (actively promoting welfare) alongside autonomy and justice. The World Medical Association **Declaration of Helsinki** articulates complementary research safeguards: scientific validity is itself an ethical prerequisite (an underpowered or poorly designed study imposes risk without epistemic gain), independent oversight must precede initiation, and individual participant welfare takes priority over aggregate scientific curiosity.

Because competing principles often pull in opposite directions—for instance, maximizing statistical certainty versus minimizing participant exposure to uncertain risk—rigorous bioethical analysis pairs qualitative principle specification with quantitative decision theory.

## 2. Expected Utility, Minimax Regret, and Moral Uncertainty

Let an oversight board or research team choose among discrete study governance policies $a \in \mathcal{A}$ across uncertain scientific or risk states $s \in \mathcal{S}$ occurring with probability $p(s)$. Under **Bayesian expected utility**, each outcome carries a scalar net value $U(a, s)$ combining epistemic benefit $B(a, s)$ and harm $H(a, s)$:

$$E[U(a)] = \sum_{s \in \mathcal{S}} p(s)\,U(a, s), \qquad U(a, s) = B(a, s) - \lambda\,H(a, s),$$

where $\lambda > 0$ represents harm-aversion weighting relative to unit benefit. Expected utility maximization selects $a^* = \arg\max_a E[U(a)]$.

When probabilities $p(s)$ are deeply ambiguous or catastrophic downside harms make average-case weighting unacceptable, **minimax regret** evaluates the opportunity loss of choosing action $a$ instead of the ex-post best action in state $s$:

$$R(a, s) = \max_{a' \in \mathcal{A}} U(a', s) - U(a, s), \qquad a_{\text{MMR}} = \arg\min_{a \in \mathcal{A}} \max_{s \in \mathcal{S}} R(a, s).$$

To formalize **moral uncertainty** across distinct ethical frameworks—say, a consequentialist criterion $V_C(a)$ and a rights-bounded deontological criterion $V_D(a)$ assigned normalized credence weights $w_C + w_D = 1$—we compute expected choiceworthiness after normalizing both value scales to common intervals:

$$EC(a) = w_C\,V_C(a) + w_D\,V_D(a).$$

Notice that non-maleficence constraints often act as **lexicographic side constraints**: an option $a$ violating an absolute harm ceiling ($H(a, s) > H_{\max}$ in a non-negligible state) is excluded from $\mathcal{A}$ prior to maximizing expected utility.

## 3. Worked Example: Expected Utility vs. Minimax Regret in Governance Selection

Consider a synthetic regenerative-assay governance choice between two archival validation designs ($a_1$: conservative staged review; $a_2$: accelerated pooled release) under two equally plausible hazard states ($s_1$: low artifact rate, $p_1 = 0.60$; $s_2$: severe assay artifact, $p_2 = 0.40$). Suppose net utilities are:

- State $s_1$: $U(a_1, s_1) = 40$, $U(a_2, s_1) = 70$.
- State $s_2$: $U(a_1, s_2) = 20$, $U(a_2, s_2) = -30$.

1. **Expected utility:**
   $$E[U(a_1)] = 0.60(40) + 0.40(20) = 24 + 8 = 32,$$
   $$E[U(a_2)] = 0.60(70) + 0.40(-30) = 42 - 12 = 30.$$
   Conservative action $a_1$ leads slightly ($32 > 30$).
2. **Minimax regret:**
   - In $s_1$, best utility is $70$, so $R(a_1, s_1) = 70 - 40 = 30$ and $R(a_2, s_1) = 0$.
   - In $s_2$, best utility is $20$, so $R(a_1, s_2) = 0$ and $R(a_2, s_2) = 20 - (-30) = 50$.
   Maximum regrets are $\max_s R(a_1, s) = 30$ and $\max_s R(a_2, s) = 50$. Thus minimax regret also selects $a_1$ ($30 < 50$), with a sharper margin than expected utility because $a_2$'s downside in $s_2$ creates large regret.
3. **Moral uncertainty weighting:** If consequentialist score favors $a_2$ ($V_C(a_1) = 0.65, V_C(a_2) = 0.85$) with credence $w_C = 0.40$, while deontological safeguard score favors $a_1$ ($V_D(a_1) = 0.90, V_D(a_2) = 0.30$) with credence $w_D = 0.60$, then:
   $$EC(a_1) = 0.40(0.65) + 0.60(0.90) = 0.800, \qquad EC(a_2) = 0.40(0.85) + 0.60(0.30) = 0.520.$$

## 4. Model Assumptions and Scope Boundaries

Quantitative utility and regret matrices clarify trade-offs and sensitivity thresholds, but they presuppose commensurable cardinal scales and well-defined state partitions. In real ethics committees, lexicographic protections for participant rights cannot simply be traded against aggregate utility points. All frameworks, utilities, and scenarios here are synthetic pedagogical models; clinical trial execution protocols, FDA/EMA regulatory submissions, human dosing schedules, and institutional IRB legal approvals are strictly excluded from this course.
