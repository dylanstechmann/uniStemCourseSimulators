# LOPA and SIL Arithmetic: Independent Protection Layers, PFD_avg and Risk-Reduction Factors at Awareness Level

**Status:** Original, unreviewed formative instruction with synthetic examples. It is bounded awareness only: it makes no SIL assignment, compliance finding, certification claim or operational authorization.

Layer of protection analysis (LOPA) structures risk reduction through independent protection layers. Each layer has a probability of failure on demand, and simple arithmetic multiplies layer PFDs when independence is assumed. This lesson teaches the arithmetic and its limits, not a compliance procedure.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain independent protection layers and LOPA-style PFD and risk-reduction-factor arithmetic at awareness level.
2. Compute combined PFD, mitigated frequency and risk-reduction factors from stated layer assumptions.
3. State why LOPA and SIL arithmetic does not by itself establish SIL, certification or compliance findings.

## PFD and risk-reduction arithmetic

For independent layers, combined PFD and risk-reduction factor are

$$
\text{PFD}_{\text{avg,total}}=\prod_j \text{PFD}_j,\qquad \text{RRF}=\frac{1}{\prod_j \text{PFD}_j}.
$$

A mitigated frequency multiplies the initiating-event frequency by the combined PFD. These expressions are arithmetic consequences of stated assumptions. They do not prove that layers are independent, that proof-test intervals are met, or that any safety instrumented function achieves a SIL.

## Independence and boundary conditions

Independence can fail through shared sensors, final elements, power supplies, control systems, maintenance procedures or common causes. A layer count or a worksheet label is not evidence of independence. Also, a SIL is a standards-based integrity claim with lifecycle, architecture and management requirements; the product of PFD assumptions is only one input and never a compliance finding by itself.

## Fully worked example

A synthetic LOPA-style calculation uses two independent protection layers with PFD values 0.05 and 0.02. The combined PFD is $0.05\times 0.02=0.001$, and the risk-reduction factor is $1/0.001=1000$. A second synthetic set with PFD values 0.1 and 0.02 gives combined PFD $0.1\times 0.02=0.002$ and $\text{RRF}=1/0.002=500$. If the initiating-event frequency is 0.2 per year, the mitigated frequency using the 0.1 and 0.05 pair is $0.2\times 0.1\times 0.05=0.001$ per year, with RRF $1/(0.1\times 0.05)=200$. Every number is a bounded arithmetic illustration; none is a SIL determination or compliance finding.

## Common mistakes

- Treating multiplied PFD values as proof that a layer set is independent.
- Reporting a compliance or SIL finding from arithmetic alone.
- Ignoring shared sensors, power supplies or maintenance.
- Confusing PFD_avg with proof-test interval or failure rate without stating units.
- Presenting a risk-reduction factor as a regulatory classification.

## Limits

All layers, PFD values, frequencies and reductions are synthetic. The lesson is bounded awareness and does not establish SIL, certification, compliance or operational safety. Real layer analysis requires qualified facilitation, standards knowledge and evidence. Lesson 13 treats assurance-case counter-evidence in more depth.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and Process or Product Monitoring and Control chapter, MIT OCW 16.842 systems engineering syllabus (link-only references and comparators). No source text, table, figure or dataset is reproduced.
