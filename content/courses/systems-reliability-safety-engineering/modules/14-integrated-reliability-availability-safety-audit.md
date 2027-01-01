# Cumulative Synthesis: Coupled Reliability-Availability-Safety Evidence Audit with a Synthetic Case

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard, does not validate a real system and does not authorize operational release. All evidence, counts and candidate outcomes are synthetic teaching data.

The earlier lessons developed separate evidence streams: hazard and life data, block diagrams, fault trees, common-cause dependence, availability, maintenance, FMEA, LOPA awareness, human reliability, spares, software evidence and assurance cases. An integrated audit combines those streams without collapsing them into one score. The goal is a bounded evidence-only conclusion that states what is present, what is missing, what is uncertain and what the audit cannot establish.

## Learning objectives

By the end of this lesson you should be able to:

1. Integrate coupled reliability, availability, safety and logistics evidence into one bounded synthetic audit.
2. Compute audit evidence completeness, open gap counts and screening percentages from synthetic tables.
3. Write a bounded evidence-only conclusion with non-certification and non-release disclaimers.

## Completeness, gaps and coupled metrics

Evidence completeness and open gaps are

$$
C_{\text{audit}}=\frac{N_{\text{present}}}{N_{\text{required}}}\times 100\%,\qquad G_{\text{open}}=N_{\text{total}}-N_{\text{closed}}.
$$

A synthetic teaching metric may combine modeled reliability and availability as

$$
J=R\times A.
$$

The product $J$ is only a teaching arithmetic illustration under stated factors; it does not replace a system model or prove operational readiness. Separate reporting matters: a strong documentation stream cannot cure an open safety or reliability gap, and a high availability value cannot justify ignoring an unresolved defeater.

## Bounded audit conclusion

An integrated synthetic audit should list evidence items with status, compute completeness and screening percentages, identify unresolved gaps and defeaters, and separate reliability, availability, safety and logistics evidence. The conclusion must state that synthetic evidence does not validate a real system and establishes no certification, compliance finding or operational release authorization. Missing evidence remains an open gap rather than an assumption.

## Fully worked example

A synthetic integrated audit has 30 required evidence items with 24 present, giving $24/30\times 100\% = 80\%$ completeness and $30-24=6$ open gaps. A second audit with 32 required and 26 present gives $26/32\times 100\% = 81.25\%$ completeness and 6 open gaps. A synthetic joint readiness metric multiplies reliability 0.90 by availability 0.95 to give $0.90\times 0.95=0.855$. In candidate screening with an 85% teaching threshold, candidate P1 has 18 of 20 items present, giving 90%, while P2 has 24 of 30 present, giving 80%, so P1 meets the threshold and P2 fails it. The audit memo reports these numbers with disclaimers and unresolved gaps; it makes no certification or release finding.

## Common mistakes

- Turning a completeness percentage into a compliance percentage.
- Averaging unrelated evidence streams into one score.
- Ignoring an open reliability or safety gap because documentation looks strong.
- Filling missing evidence by assumption instead of reporting a gap.
- Ending without a disclaimer or without naming unresolved gaps and defeaters.

## Limits

All evidence, counts, percentages, candidates and conclusions are synthetic. This lesson and the project guide do not provide a real audit, certification, compliance finding, SIL assignment, PE review or operational release. Real assurance audits require qualified personnel, validated data and governing engineering procedures.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and basic reliability terms section, MIT OCW 16.842 syllabus and MIT OCW 18.05 probability page (link-only references and comparators). No source text, table, figure or dataset is reproduced.
