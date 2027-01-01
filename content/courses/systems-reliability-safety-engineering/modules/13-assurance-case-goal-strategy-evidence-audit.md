# Assurance Cases: Goal-Strategy-Evidence Structure and Counter-Evidence Auditing

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard, does not validate a real system and does not authorize operational release.

An assurance case argues that a system satisfies a stated claim by linking goals to strategies and evidence. A goal states what is claimed, a strategy explains how evidence supports the goal, and evidence items supply observations, tests or analyses. The structure makes reasoning inspectable, but only if links are specific and counter-evidence is audited.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain the goal-strategy-evidence structure of a synthetic assurance case.
2. Map claims, strategies and evidence items and compute linkage completeness for a synthetic case.
3. Identify unresolved defeaters and counter-evidence in a synthetic assurance argument.

## Linkage completeness and defeaters

Linkage completeness and unsupported items can be summarized as

$$
C_{\text{link}}=\frac{N_{\text{linked}}}{N_{\text{required}}}\times 100\%,\qquad G_{\text{open}}=N_{\text{required}}-N_{\text{linked}}.
$$

A strategy that asserts support without specifying how evidence links to the goal is weak. A claim supported only by a summary slide without underlying analysis is weak. A defeater is a counter-argument or contrary observation that could weaken or refute a claim. Counter-evidence auditing records defeaters, tests whether they are resolved and checks whether evidence matches the claimed configuration.

## Counter-evidence audit

Supporting evidence can be present while a known defeater remains unresolved. A synthetic review should list claims, strategies, evidence and defeaters, compute linkage percentages and state clearly what remains open. Linkage completeness does not prove that the claims are true; it only describes whether required links are present. An assurance case is an argument to be challenged, not a certificate.

## Fully worked example

A synthetic assurance case has 12 claims with supporting evidence for 9, giving $9/12\times 100\% = 75\%$ supported-claim share. In another synthetic case, 18 evidence items include 11 supported, 4 defeated and 3 untested, leaving $4+3=7$ unsupported items. A third synthetic map has 24 required evidence items with 18 linked, giving $18/24\times 100\% = 75\%$ linkage completeness and $24-18=6$ unresolved items. In each case the arithmetic summarizes the argument structure and does not prove the claims are true, certify the system or authorize operation.

## Common mistakes

- Treating a linked evidence table as proof that claims are true.
- Ignoring an unresolved defeater because most evidence looks supportive.
- Citing a summary slide without underlying analysis.
- Using evidence from a different configuration than the claimed system.
- Presenting assurance-case structure as certification or release approval.

## Limits

All claims, strategies, evidence items and defeaters are synthetic. Assurance-case mapping is a structured reasoning aid and does not establish real-system safety, compliance, certification or operational authorization. Real assurance cases require qualified review and configuration-controlled evidence. Lesson 14 integrates these checks into a coupled evidence audit.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and basic reliability terms section, MIT OCW 16.842 syllabus and MIT OCW 18.05 probability page (link-only references and comparators). No source text, table, figure or dataset is reproduced.
