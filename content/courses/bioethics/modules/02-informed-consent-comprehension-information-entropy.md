# Informed Consent, Comprehension Metrics, Framing Bias, and Decision Capacity

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial execution, regulatory approval, dosing, or institutional consent-form certification claims.

## 1. Autonomy, Disclosure, and Comprehension Gaps

Under the Belmont principle of Respect for Persons, valid informed consent requires four analytical conditions: **disclosure** of material risks and alternatives, **comprehension** by the prospective participant, **voluntariness** free of coercion or undue inducement, and **decisional capacity**. Treating a signed document as equivalent to informed consent commits a formal validity error whenever readability barriers, cognitive overload, or framing distortions prevent genuine understanding.

In regenerative and genomic research, two structural challenges complicate consent:

- **Therapeutic misconception:** Participants confuse exploratory research procedures—whose primary goal is generalizable knowledge—with personalized care designed solely for their individual benefit.
- **Broad vs. dynamic governance in biobanking:** Secondary reuse of banked biospecimens and sequence data over decades means exact future hypotheses are unknown at collection, shifting ethical weight toward transparent governance boundaries, re-contact options, and withdrawal limits (once data are aggregated or shared, deletion cannot be absolute).

## 2. First-Principles Formal Derivation: Comprehension Decay, Teach-Back Convergence, and Framing Distortion

### 2.1 Multiplicative Domain Decay, Iterative Teach-Back Convergence, and Correlation Bounds

Suppose an informed-consent audit requires accurate comprehension across $m$ core domains (non-therapeutic research purpose, primary physical or informational risks, secondary data-sharing scope, and withdrawal boundaries). Let $I_j \in \{0, 1\}$ denote whether a participant passes domain $j$, with baseline pass probability $c_j = P(I_j = 1)$ and failure probability $f_j = 1 - c_j$. Under approximate domain independence, the **joint effective comprehension rate** across all $m$ domains is:

$$C_{\text{eff}} = P\!\left(\bigcap_{j=1}^{m} \{I_j = 1\}\right) = \prod_{j=1}^{m} (1 - f_j) = \exp\!\left(\sum_{j=1}^{m} \ln(1 - f_j)\right).$$

Using the Maclaurin expansion $\ln(1 - f_j) = -f_j - \frac{1}{2}f_j^2 - \dots \le -f_j$, joint comprehension decays at least exponentially with cumulative domain failure $\sum_j f_j$:

$$C_{\text{eff}} \le \exp\!\left(-\sum_{j=1}^{m} f_j\right) \qquad (f_j \in [0, 1)).$$

Thus an apparently modest $15\%$ failure rate per domain across four independent domains reduces full joint comprehension to $(0.85)^4 = 0.5220$ ($52.20\%$), while adding six technical legal clauses at $10\%$ failure each drops joint understanding below $0.5220 \times (0.90)^6 = 0.2774$—proving mathematically why bloated disclosure documents destroy comprehension even when individual paragraphs appear readable. From an information-theoretic perspective, residual comprehension uncertainty on domain $j$ is captured by binary Shannon entropy:

$$H_2(c_j) = -c_j \log_2 c_j - (1 - c_j) \log_2(1 - c_j) \quad [\text{bits}],$$

which peaks at $1.0\text{ bit}$ when $c_j = 0.50$ (coin-flip guessing) and collapses toward $0\text{ bits}$ only as $c_j \to 1$.

Now introduce **iterative active teach-back**, where participants who miss domain $j$ receive plain-language clarification and re-explanation. If each teach-back round independently resolves remaining failure with conditional recovery probability $r_j \in (0, 1)$, the failure probability obeys the first-order recurrence $f_{j,k} = f_{j,k-1}(1 - r_j)$:

$$f_{j,k} = f_{j,0}(1 - r_j)^k, \qquad c_{j,k} = 1 - f_{j,0}(1 - r_j)^k.$$

Setting $k = 1$ recovers the single-round formula $c_{j,\text{post}} = c_{j,0} + (1 - c_{j,0})\,r_j = 1 - f_{j,0}(1 - r_j)$. Inverting for the minimum number of teach-back rounds $k^*$ needed to suppress domain-$j$ residual failure below an ethical tolerance $f_{\max} < f_{j,0}$ yields:

$$k^* = \left\lceil \frac{\ln(f_{\max} / f_{j,0})}{\ln(1 - r_j)} \right\rceil.$$

What if reading literacy or cognitive load creates positive dependence across domains rather than statistical independence? Applying Boole's union bound $P\!\left(\bigcup_j \{I_j = 0\}\right) \le \sum_j f_j$ alongside monotonicity $P\!\left(\bigcap_j \{I_j = 1\}\right) \le \min_j P(I_j = 1)$ gives the distribution-free **Fréchet–Hoeffding comprehension bounds**:

$$\max\!\left(0,\; 1 - \sum_{j=1}^{m} f_j\right) \le C_{\text{eff}} \le \min_{1 \le j \le m} c_j.$$

Even under perfect positive correlation across domains (the most optimistic upper bound), joint comprehension can never exceed the weakest single domain $\min_j c_j$, reinforcing that targeted teach-back must prioritize the hardest domain (such as genomic sharing or non-therapeutic research intent) rather than merely averaging quiz scores.

### 2.2 Bayesian Log-Odds Framing Distortion, Risk-Ratio Invariance, and Opt-Out Inertia Bounds

Consent validity is further distorted by **asymmetric benefit framing**, **relative-only risk communication**, and **passive default inertia**. Let $H$ denote a prospective participant's belief that an exploratory research protocol will deliver direct individualized therapeutic benefit, with baseline prior probability $P(H) \in (0, 1)$. Suppose consent phrasing $E$ occurs with likelihood $P(E \mid H) = s$ when individualized benefit truly exists and $P(E \mid \neg H) = q$ under purely exploratory research. Bayes' theorem gives:

$$P(H \mid E) = \frac{s\,P(H)}{s\,P(H) + q\,(1 - P(H))}.$$

Dividing $P(H \mid E)$ by $1 - P(H \mid E)$ converts Bayesian misconception updating into additive **log-odds form**:

$$\ln\frac{P(H \mid E)}{1 - P(H \mid E)} = \ln\frac{P(H)}{1 - P(H)} + \ln\!\left(\frac{s}{q}\right),$$

where $\Lambda = s / q$ is the **framing likelihood ratio**. When promotional or ambiguous phrasing makes $q$ small relative to $s$ (for example, describing exploratory biomarker characterization using therapeutic metaphors), $\ln\Lambda > 0$ drives posterior misconception $P(H \mid E)$ sharply upward despite a low objective prior $P(H)$. Conversely, explicit non-therapeutic counter-framing drives $s / q \ll 1$, shifting posterior log-odds downward toward accurate calibration.

A parallel distortion arises in risk disclosure: presenting a synthetic procedure's adverse event shift solely as a relative risk ratio $\text{RR} = p_1 / p_0$ violates **framing invariance** because $\text{RR} = 2.0$ describes both a trivial absolute risk shift ($0.0005 \to 0.0010$, absolute increase $\text{ARI} = 0.0005$) and a major shift ($0.10 \to 0.20$, $\text{ARI} = 0.10$). Disclosing both baseline frequency $p_0$ and absolute risk difference $|p_1 - p_0|$ in natural frequencies eliminates denominator neglect.

Finally, compare a passive **opt-out** enrollment workflow (nominal enrollment $E_{\text{nom,out}}$, uncomprehending default inertia fraction $u_{\text{inert}}$) against an active **opt-in** workflow ($E_{\text{nom,in}}$, residual uncomprehending fraction $u_{\text{in}} \ll u_{\text{inert}}$). Defining **autonomous valid enrollment** as $E_{\text{auto}} = E_{\text{nom}}(1 - u_{\text{inert}})$, active opt-in strictly outperforms passive opt-out whenever:

$$E_{\text{nom,out}}(1 - u_{\text{inert}}) < E_{\text{nom,in}}(1 - u_{\text{in}}) \quad \Longleftrightarrow \quad u_{\text{inert}} > 1 - \frac{E_{\text{nom,in}}}{E_{\text{nom,out}}}(1 - u_{\text{in}}).$$

Thus whenever default friction drives inertia above this critical threshold, high nominal opt-out counts represent ethically invalid sign-ups rather than genuine participant authorization.

## 3. Quantitative Scaling and Regime Comparison

The table compares five synthetic consent architectures across $m = 4$ independent comprehension domains (baseline failure $f_0 = 0.20$ per domain, $P(H) = 0.15$ prior therapeutic belief) to show how protocol structure shapes autonomous enrollment:

| Synthetic Consent Architecture | Per-Domain Pass $c_j$ | Independent Joint $C_{\text{eff}}$ | Domain Entropy $H_2(c_j)$ (bits) | Autonomous Enrollment $E_{\text{auto}}$ | Dominant Ethical Trade-Off |
| --- | ---: | ---: | ---: | ---: | --- |
| Passive opt-out (long form, $E_{\text{nom}} = 0.88, u_{\text{inert}} = 0.45$) | $0.800$ | $0.410$ | $0.722$ | $0.484$ | High nominal uptake masking large uncomprehending inertia |
| Standard written opt-in ($E_{\text{nom}} = 0.62, u_{\text{in}} = 0.05$) | $0.800$ | $0.410$ | $0.722$ | $0.589$ | Preserves voluntariness but leaves $59\%$ missing $\ge 1$ domain |
| Opt-in + 1-round teach-back ($r = 0.60$) | $0.920$ | $0.716$ | $0.402$ | $0.589$ | Cuts joint comprehension failure by more than half |
| Opt-in + 2-round teach-back ($r = 0.60$) | $0.968$ | $0.878$ | $0.204$ | $0.589$ | High joint fidelity; adds moderate staff time per participant |
| Dynamic modular re-consent (layered, $r = 0.60$, $k = 2$) | $0.968$ | $0.878$ | $0.204$ | $0.589$ | Sustains autonomy across long-term biobank secondary uses |

Adding two structured teach-back rounds reduces per-domain entropy more than $3.5$-fold ($0.722 \to 0.204\text{ bits}$) and lifts four-domain joint comprehension from $41.0\%$ to $87.8\%$ without resorting to coercive defaults.

## 4. Worked Example: Teach-Back Recovery, Multi-Round Ceiling, and Autonomous Enrollment

Suppose a synthetic biobank consent module tests three independent comprehension domains with baseline pass rates $c_1 = 0.80$, $c_2 = 0.75$, and $c_3 = 0.90$ (failures $f_1 = 0.20$, $f_2 = 0.25$, $f_3 = 0.10$):

1. **Baseline joint comprehension and correlation bounds:**
   $$C_{\text{eff,0}} = 0.80 \times 0.75 \times 0.90 = 0.5400 \quad (54.00\%).$$
   Even under arbitrary positive correlation across domains, Fréchet–Hoeffding bounds confine $C_{\text{eff,0}}$ to $[1 - (0.20 + 0.25 + 0.10),\; 0.75] = [0.450, 0.750]$.
2. **With single-round targeted teach-back ($r = 0.60$ recovery on each failed domain):**
   - $c_{1,\text{post}} = 1 - 0.20(1 - 0.60) = 0.920$,
   - $c_{2,\text{post}} = 1 - 0.25(1 - 0.60) = 0.900$,
   - $c_{3,\text{post}} = 1 - 0.10(1 - 0.60) = 0.960$.
   Joint post-remediation comprehension rises to:
   $$C_{\text{eff,post}} = 0.920 \times 0.900 \times 0.960 = 0.79488 \quad (79.49\%),$$
   a gain of $+25.49$ percentage points. To drive the hardest domain ($f_{2,0} = 0.25$) below $f_{\max} = 0.05$ at $r = 0.60$ requires $k^* = \lceil \ln(0.05/0.25) / \ln(0.40) \rceil = \lceil 1.756 \rceil = 2$ rounds (achieving $f_{2,2} = 0.25 \times 0.40^2 = 0.040$).
3. **Default comparison and inertia threshold:** An opt-out workflow enrolls $E_{\text{nom}} = 0.88$ with $u_{\text{inert}} = 0.45$ non-comprehending inertia, yielding $E_{\text{auto}} = 0.88(1 - 0.45) = 0.484$. An active opt-in workflow with teach-back enrolls $E_{\text{nom}} = 0.62$ with $u_{\text{in}} = 0.05$, yielding $E_{\text{auto}} = 0.62(0.95) = 0.589 > 0.484$. Here the critical inertia threshold is $u_{\text{inert}}^* = 1 - \frac{0.62}{0.88}(0.95) = 0.3307$: any opt-out inertia above $33.1\%$ leaves opt-out ethically inferior on autonomous enrollment.

## 5. Model Breakdown and Governance Confounders

Quantitative consent metrics expose hidden comprehension bottlenecks, yet five practical confounders limit algebraic models:

- **Cross-domain correlation and linguistic load:** Literacy, numeracy, and domain jargon correlate positively across questions, shifting true $C_{\text{eff}}$ above the independent product while leaving the $\min_j c_j$ ceiling intact; conversely, survey fatigue introduces negative tail performance on late-appearing items.
- **Diminishing teach-back recovery ($r_k$ decay):** Assuming constant recovery $r$ across repeated rounds ignores that participants remaining uncomprehending after round 1 often face deeper language, sensory, or decisional-capacity barriers where $r_2 < r_1$ unless the medium itself changes (e.g., visual aids or native-language interpretation).
- **Rote memorization vs. genuine comprehension:** Short-term teach-back recall can reflect parroting keywords without grasping practical consequences such as familial genomic identifiability or irreversible data aggregation.
- **Structural power asymmetry and subtle coercion:** Even a participant scoring $100\%$ on comprehension checks lacks valid voluntariness if research enrollment is perceived as a prerequisite for standard institutional access or financial survival.
- **Non-stationary preferences in longitudinal biobanks:** Initial comprehension decays over multi-year storage horizons as novel analytical technologies (such as AI foundation models trained on genomic repositories) emerge after collection, limiting static one-time consent models.

## 6. Scope Boundaries

All comprehension rates, teach-back recovery fractions, framing likelihoods, and enrollment ratios above are synthetic educational examples. Actual institutional consent forms, legal decisional-capacity determinations, pediatric or surrogate assent statutes, IRB review procedures, and clinical enrollment workflows are strictly excluded from this package.
