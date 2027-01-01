# Human Reliability and Procedures: Nominal HEP, Recovery Credit and Dependency Limits

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard and does not authorize procedures or operational decisions.

Human reliability analysis estimates the probability that a person fails to perform a required action correctly. Nominal human error probabilities (HEPs) are baseline values before recovery or dependency adjustments. Procedures, cues, time and training can support recovery, but credit must be justified.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain nominal human error probability, recovery credit and dependency limits in synthetic procedures.
2. Compute combined HEP and recovery-adjusted HEP values for synthetic procedural steps.
3. Evaluate human-reliability evidence for over-claimed recovery credit and unstated dependence.

## Combining steps and recovery credit

For two independent synthetic steps with nominal HEP values, the combined HEP is

$$
\text{HEP}_{\text{comb}}=1-\prod_i(1-\text{HEP}_i),
$$

and a simple recovery adjustment is

$$
\text{HEP}_{\text{eff}}=\text{HEP}(1-P_{\text{rec}}).
$$

Recovery credit $P_{\text{rec}}$ is only defensible when the operator has time, clear cues, training, procedures and independence from the initiating failure. Shared indications, tight time pressure or dependence between steps can make the independent product optimistic.

## Dependency limits

Human steps often share cues, procedures, environment and shift conditions. If a failure in one step corrupts the indication needed for the next, errors correlate and simple multiplication underestimates failure probability. A synthetic analysis should state the dependence assumption, name the shared factor and present a bounded range rather than a single precise number. Procedures and checklists support performance but do not eliminate error or prove safety.

## Fully worked example

A synthetic procedure has two independent steps with nominal HEP values 0.01 and 0.02. The combined HEP is $1-(0.99)(0.98)=1-0.9702=0.0298$. A step with nominal HEP 0.02 and proposed recovery probability 0.4 has recovery-adjusted HEP $0.02\times(1-0.4)=0.012$. A second synthetic procedure with HEP values 0.02 and 0.05 gives combined $1-(0.98)(0.95)=0.069$, and recovery probability 0.5 on the second step gives $0.05\times(1-0.5)=0.025$ if accepted. That credit is conditional on evidence of time, cues, training and independence, not automatic.

## Common mistakes

- Treating a recovery step as eliminating human error.
- Granting full recovery credit without time, cue or training evidence.
- Ignoring dependence between steps that share indications or procedures.
- Averaging HEP values instead of combining independent step probabilities.
- Presenting HEP arithmetic as a human-factors certification or operational proof.

## Limits

All steps, HEP values and recovery probabilities are synthetic. The arithmetic is a bounded teaching model and does not establish real operator reliability, procedure adequacy, compliance or safe operation. Real human-reliability analysis requires qualified evidence and validation. Lesson 14 integrates human reliability with other evidence streams.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and Process or Product Monitoring and Control chapter, MIT OCW 16.842 systems engineering syllabus (link-only references and comparators). No source text, table, figure or dataset is reproduced.
