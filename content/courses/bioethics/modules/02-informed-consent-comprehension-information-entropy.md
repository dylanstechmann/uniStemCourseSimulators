# Informed Consent, Comprehension Metrics, Framing Bias, and Decision Capacity

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial execution, regulatory approval, dosing, or institutional consent-form certification claims.

## 1. Autonomy, Disclosure, and Comprehension Gaps

Under the Belmont principle of Respect for Persons, valid informed consent requires four analytical conditions: **disclosure** of material risks and alternatives, **comprehension** by the prospective participant, **voluntariness** free of coercion or undue inducement, and **decisional capacity**. Treating a signed document as equivalent to informed consent commits a formal validity error whenever readability barriers, cognitive overload, or framing distortions prevent genuine understanding.

In regenerative and genomic research, two structural challenges complicate consent:

- **Therapeutic misconception:** Participants confuse exploratory research procedures—whose primary goal is generalizable knowledge—with personalized care designed solely for their individual benefit.
- **Broad vs. dynamic governance in biobanking:** Secondary reuse of banked biospecimens and sequence data over decades means exact future hypotheses are unknown at collection, shifting ethical weight toward transparent governance boundaries, re-contact options, and withdrawal limits (once data are aggregated or shared, deletion cannot be absolute).

## 2. Quantitative Consent Audits: Effective Comprehension and Framing

Suppose an informed-consent protocol requires accurate comprehension across $m$ independent core domains (purpose/non-therapeutic nature, primary risks, data-sharing scope, and withdrawal rights). If domain $j$ has failure probability $f_j$ (or pass probability $c_j = 1 - f_j$), the **joint effective comprehension rate** across all $m$ domains is:

$$C_{\text{eff}} = \prod_{j=1}^{m} (1 - f_j).$$

Because errors compound multiplicatively, an apparently modest $15\%$ failure rate per domain across four independent domains reduces full joint comprehension to $(0.85)^4 = 0.522$ ($52.2\%$). Adding **active teach-back** remediation—where participants who fail a comprehension check receive targeted plain-language clarification with conditional re-pass probability $r_j$—raises domain-$j$ post-remediation pass probability to:

$$c_{j,\text{post}} = c_j + (1 - c_j)\,r_j = 1 - f_j(1 - r_j).$$

Consent quality is also distorted by **risk framing** and **opt-in vs. opt-out defaults**. When baseline adverse-event probability $p_0$ is presented solely as a relative change rather than an absolute frequency, participants frequently anchor on the wrong prior. Using Bayes' rule, if a participant holds prior belief $P(H)$ that an exploratory assay yields personal benefit, and an ambiguous consent framing has likelihood $P(E \mid H) = s$ under true benefit versus $P(E \mid \neg H) = q$ under exploratory-only research, the posterior belief in personal benefit is:

$$P(H \mid E) = \frac{s\,P(H)}{s\,P(H) + q\,(1 - P(H))}.$$

When ambiguous phrasing makes $q$ large (e.g., conflating exploratory tissue characterization with individualized benefit), $P(H \mid E)$ remains elevated even when the true prior $P(H)$ is low—quantifying therapeutic misconception mathematically.

Similarly, if a passive opt-out design yields nominal enrollment fraction $E_{\text{nom}}$ but carries an uncomprehending inertia fraction $u_{\text{inert}}$ (participants enrolled solely due to default friction without comprehension), the **autonomous valid enrollment fraction** is $E_{\text{auto}} = E_{\text{nom}}(1 - u_{\text{inert}})$, which can fall below an active opt-in protocol with lower nominal uptake but near-zero inertia.

## 3. Worked Example: Teach-Back Recovery and Autonomous Enrollment

Suppose a synthetic biobank consent module tests three independent comprehension domains with baseline pass rates $c_1 = 0.80$, $c_2 = 0.75$, and $c_3 = 0.90$:

1. **Baseline joint comprehension:**
   $$C_{\text{eff,0}} = 0.80 \times 0.75 \times 0.90 = 0.540 \quad (54.0\%).$$
2. **With targeted teach-back ($r = 0.60$ recovery on each failed domain):**
   - $c_{1,\text{post}} = 1 - 0.20(1 - 0.60) = 0.920$,
   - $c_{2,\text{post}} = 1 - 0.25(1 - 0.60) = 0.900$,
   - $c_{3,\text{post}} = 1 - 0.10(1 - 0.60) = 0.960$.
   Joint post-remediation comprehension rises to:
   $$C_{\text{eff,post}} = 0.920 \times 0.900 \times 0.960 = 0.79488 \quad (79.49\%),$$
   a gain of $+25.49$ percentage points.
3. **Default comparison:** An opt-out workflow enrolls $E_{\text{nom}} = 0.88$ with $u_{\text{inert}} = 0.45$ non-comprehending inertia, yielding $E_{\text{auto}} = 0.88(1 - 0.45) = 0.484$. An active opt-in workflow with teach-back enrolls $E_{\text{nom}} = 0.62$ with $u_{\text{inert}} = 0.05$, yielding $E_{\text{auto}} = 0.62(0.95) = 0.589 > 0.484$.

## 4. Model Assumptions and Scope Boundaries

Independence across comprehension domains is a first-order approximation; in practice, literacy barriers correlate positively across domains, making joint failure slightly less severe than independent multiplication predicts while still far worse than single-item averages suggest. All numbers above are synthetic educational examples. Actual institutional consent forms, legal capacity determinations, pediatric/surrogate assent statutes, and clinical enrollment workflows are excluded from this package.
