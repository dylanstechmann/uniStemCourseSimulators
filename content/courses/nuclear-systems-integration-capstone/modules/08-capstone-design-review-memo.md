# Capstone Design-Review Memo

A design-review memo is not a lab report with a conclusion bolted on. It is an argument that a reviewer can audit: here is the boundary, here is the evidence, here is the calculation, here is what the calculation cannot establish, and here is the decision the evidence supports. The capstone memo is short, but it must be complete. This reading describes a memo structure, an evidence hierarchy, a claim-classification table, and a review-response process. A worked example shows how the pieces fit together for a synthetic candidate.

## Structure

Use six sections. The first is the boundary and scope: system, interfaces, time window, and exclusions. The second is the input ledger: values, units, states, sources, and uncertainties. The third is the integration results: count rate, activity, transmission, thermal screen, decay-heat proxy, and fuel-cycle mass balance. The fourth is uncertainty and identifiability: which parameters are constrained, which are degenerate, and which probes would separate them. The fifth is the decision: pass/fail by screen, the limiting link, and the recommended next action. The sixth is the limitations and claims: what the memo does not establish.

A memo that reports only the fifth section is not auditable. A memo that reports only the first and sixth is not a technical result. The capstone expects all six, with the results and limitations adjacent rather than separated by many pages.

## Evidence hierarchy

Not all evidence has the same standing. A measured calibration in the same geometry is stronger than a manufacturer's generic efficiency curve. A validated model is stronger than a hand correlation. A hand correlation is stronger than an assumption. An assumption is still evidence if it is declared and tested for sensitivity, but it cannot carry a conclusion that depends on its exact value.

The memo should label each input with one of four evidence classes: `calculated`, `declared`, `assumed`, or `unidentified`. A calculated value follows from other ledger entries. A declared value is an input supplied by the scenario. An assumed value is a modeling choice with no independent support. An unidentified value is one that the data cannot separate from another parameter. The label is not a judgment about importance; it is a statement about provenance.

This classification prevents a common failure. A student computes an activity from a count rate and then writes "the activity is 7.4 Bq" as if it were measured. In fact, the activity is calculated from an assumed efficiency, an assumed emission probability, and a modeled transmission. The memo should say "the model-consistent activity is 7.4 Bq under the declared efficiency and transmission." That sentence is longer, but it is true.

## Claim classification

Separate three kinds of claim. A numerical claim is an arithmetic statement: "the net rate is 1.5 cps." A model claim is a statement about the model: "the two-layer transmission is 0.239 under the product-buildup approximation." An operational claim is a statement about the world: "the shield is adequate" or "the candidate is safe." The capstone permits the first two and excludes the third.

A useful table has columns for the claim, its evidence class, the calculation or source, and the boundary condition under which it holds. For example, "activity is below 8 Bq" is a numerical claim under the declared efficiency and transmission. "The candidate is licensable" is an operational claim and is out of scope. The table makes the category error visible before a reviewer has to find it.

The memo should also distinguish a screening threshold from a regulatory limit. A screen of 900 °C is a teaching value. A regulatory limit would require a code basis, a licensing basis, and a safety analysis that the capstone does not provide. Using the same word "limit" for both is a recipe for confusion.

## Uncertainty and identifiability

Report uncertainty in the units of the result. A relative uncertainty of 3% on a 7.4 Bq activity is 0.22 Bq. A temperature uncertainty of 40 K is not the same as a 40 K margin. The memo should show the dominant term and the combined value, not just a single sigma.

Identifiability is separate. A parameter can have a small uncertainty and still be unidentified if it is degenerate with another parameter. The count-rate chain is the clearest example: a change in efficiency can be exactly compensated by a change in activity, so a single count rate cannot separate them. The memo should state the degeneracy algebraically and propose a probe. A calibrated source in the same geometry is the natural probe for activity versus efficiency. A second shield thickness is the natural probe for attenuation versus buildup. A gap-conductance sweep or a measured fuel temperature is the probe for the thermal resistance split.

Sensitivity analysis should identify flip points. If a candidate passes the thermal screen by 10 K and the gap conductance uncertainty can add 100 K, the pass is not robust. The memo should report the margin and the flip condition, not just the nominal result. A robust pass has a margin larger than the plausible variation. A fragile pass is still a pass, but it is a pass that needs a better measurement before it can support a decision.

## Derivation

The memo's quantitative core is a set of margins. For a screen with threshold $L$ and computed value $x$, define the signed margin $M=L-x$ for an upper-bound screen, or $M=x-L$ for a lower-bound screen. Normalize by the combined standard uncertainty $u$ to obtain a screening z-score,

$$z=\frac{M}{u}.$$

The z-score is not a probability and not a safety factor. It is a compact way to compare a margin with its uncertainty. A large positive $z$ means the screen is not sensitive to the declared uncertainty. A small or negative $z$ means the conclusion could flip. The memo can report both the raw margin and the z-score, but it must not convert the z-score into a compliance statement.

For a chain of multiplicative factors, the relative variance is the sum of the relative variances if the factors are independent:

$$\left(\frac{u_A}{A}\right)^2=\left(\frac{u_r}{r}\right)^2+\left(\frac{u_\varepsilon}{\varepsilon}\right)^2+\left(\frac{u_{P_\gamma}}{P_\gamma}\right)^2+\left(\frac{u_T}{T}\right)^2.$$

This is the same quadrature rule used in the activity link. The derivation assumes independence. If the factors are correlated, the covariance terms cannot be dropped, and the memo must say so.

## Fully worked example

A synthetic candidate has a net rate of 1.5 cps with a counting uncertainty of 0.05 cps, efficiency 0.25 with 2% relative uncertainty, emission probability 0.85 with 0.5% relative uncertainty, and transmission 0.239 with 3% relative uncertainty. The inferred activity is 29.54 Bq. The relative variance is

$$\left(\frac{0.05}{1.5}\right)^2+0.02^2+0.005^2+0.03^2=0.001111+0.0004+0.000025+0.0009=0.002436.$$

The relative uncertainty is 4.94%, or 1.458 Bq. The activity screen is 32.0 Bq, so the raw margin is 2.465 Bq and the z-score is $2.465/1.458=1.69$. The pass is positive but not overwhelming; a 5% shift in efficiency or transmission could materially reduce it. The memo should say that the activity screen is conditionally passed and that a calibrated efficiency measurement is the highest-value next step.

The thermal screen for the same candidate gives a centerline temperature of 857.8 °C against a 900 °C screen, a margin of 42.2 K. If the gap conductance uncertainty implies a 116 K swing, the z-score is $42.2/116=0.36$. The nominal pass is fragile. The memo should report the fragile pass and identify gap conductance as the dominant thermal uncertainty. The correct recommendation is not "the candidate is safe"; it is "the thermal screen passes nominally but is not robust to the declared gap-conductance range."

## Review response

A design review produces findings, not just a verdict. Each finding should have an identifier, the evidence, the affected claim, and a requested action. A finding can be "the transmission model is not identifiable from one thickness; provide a second-thickness measurement or remove the transmission claim." Another can be "the thermal margin is smaller than the gap-conductance uncertainty; report the pass as conditional." The response should say whether the finding is accepted, rejected with evidence, or deferred with a reason.

The capstone's self-assessment rubric rewards a memo that separates a numerical failure from a model limitation and that states what would change the conclusion. It penalizes a memo that hides an assumption, reports a single aggregate score, or converts a synthetic screen into an operational claim.

## Limits and review questions

The memo cannot establish radiation safety, licensing, waste classification, calibration traceability, or human-dose compliance. It cannot establish that a real fuel pin will not fail. It cannot establish that a real shield is adequate. It can establish that a synthetic candidate passes or fails declared algebraic screens under stated assumptions, and it can identify which assumptions dominate the conclusion.

A reviewer should ask whether every claim has an evidence class, whether every screen has a margin and an uncertainty, whether every degeneracy has a proposed probe, and whether the boundary statement appears before the conclusion. If the memo answers those questions, it is doing the work of an integration capstone. If it does not, the arithmetic may still be correct, but the argument is not.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-nrc-reactor-concepts` — NRC Students — Nuclear Reactor Concepts, U.S. Nuclear Regulatory Commission. https://www.nrc.gov/reading-rm/basic-ref/students.html
- `nsic-iaea-nuclear-energy` — IAEA — What is Nuclear Energy? The Fundamentals of Nuclear Power, International Atomic Energy Agency. https://www.iaea.org/newscenter/news/what-is-nuclear-energy-the-fundamentals-of-nuclear-power
- `nsic-doe-material-science` — DOE Fundamentals Handbook — Material Science, Volume 1 (DOE-HDBK-1017/1-93), U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1017-93_VOL1.pdf
