# FMEA and FMECA Critique: Severity, Occurrence, Detection, Criticality Numbers and RPN Ordering Pathologies

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard and does not authorize design or maintenance action.

Failure mode and effects analysis examines how synthetic components or functions can fail and what consequences follow. FMECA adds criticality analysis. Scores for severity, occurrence and detection are widely used, but they are judgement-based and can create misleading rankings when multiplied.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain FMEA and FMECA scoring for severity, occurrence, detection and criticality numbers.
2. Compute risk priority numbers and criticality products from synthetic worksheet scores.
3. Critique RPN ordering pathologies, subjective anchors and unsupported post-action re-scoring.

## Scoring arithmetic and critique

Two common teaching products are

$$
\text{RPN}=S\times O\times D,\qquad C=\lambda_{\text{mode}}\,t\,S.
$$

Here $S$, $O$ and $D$ are severity, occurrence and detection scores, while $C$ combines failure rate, exposure time and severity. Multiplication is transparent but not neutral. A low-severity, high-occurrence mode can outrank a rare, catastrophic mode. Detection scores are especially sensitive to assumed inspection effectiveness, and teams can anchor scales differently.

## RPN ordering pathologies

An RPN ordering can hide a severe failure mode behind a higher numeric score from a frequent but less severe mode. Criticality methods weight severity differently and can expose that issue. Re-scoring after recommended actions without independent evidence can also make reductions look larger than they are. An FMEA worksheet is a structured prompt for review, not a certification or a complete risk assessment.

## Fully worked example

A synthetic worksheet lists mode A with severity 9, occurrence 4 and detection 5. Its RPN is $9\times 4\times 5=180$. Mode B has severity 7, occurrence 8 and detection 5, giving $7\times 8\times 5=280$. Mode B has the higher RPN, yet mode A has the higher severity and should still be reviewed carefully; this is an RPN ordering pathology. A synthetic criticality product with rate 0.0005 per hour, exposure 1000 hours and severity 8 equals $0.0005\times 1000\times 8=4.0$. Neither the RPN nor the criticality number proves that the real failure mode has been controlled.

## Common mistakes

- Treating the highest RPN as the only failure mode that matters.
- Using inconsistent severity or occurrence anchors across teams.
- Ignoring a high-severity mode because its RPN is numerically lower.
- Re-scoring actions without independent evidence of effect.
- Presenting an FMEA score as a certification or regulatory finding.

## Limits

All modes, scores, rates and actions are synthetic. FMEA and FMECA arithmetic are structured judgement aids and do not establish real risk acceptability, compliance, certification or operational safety. Real analyses require cross-functional review, evidence and configuration control. Lessons 5 and 9 connect dependence and protection-layer reasoning.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and Process or Product Monitoring and Control chapter, MIT OCW 16.842 systems engineering syllabus (link-only references and comparators). No source text, table, figure or dataset is reproduced.
