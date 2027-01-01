# Corrective and Preventive Action: Action Types, Effectiveness, and Closure Evidence

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with a CAPA regulation or quality-system standard and authorizes no corrective action. No physical wet-lab execution is claimed.

When a problem is found, the first reaction is usually to fix it. Fixing the immediate problem is necessary, but a quality system also asks whether the underlying cause was addressed and whether a similar problem might occur in the future. Corrective and preventive action (CAPA) is the structured set of actions, effectiveness checks and closure evidence that answers those questions. The vocabulary matters: a correction, a corrective action and a preventive action are different things.

## Learning objectives

By the end of this lesson you should be able to:

1. Distinguish correction, corrective action and preventive action in synthetic quality events.
2. Describe effectiveness checks, CAPA closure evidence and common failure modes.
3. Evaluate a synthetic CAPA and calculate recurrence reduction and closure-evidence completeness.

## Correction, corrective action and preventive action

A correction fixes the immediate detected problem. Replacing a mislabeled reagent rack or repeating a failed run is a correction. A corrective action addresses a cause of a problem that has already occurred, for example revising a confusing form, adding a verification step or retraining after a root-cause investigation. A preventive action addresses a potential problem before it occurs, for example adding a design control or a monitoring check based on a known risk.

The categories can overlap in practice, but conflating them hides whether the underlying cause was addressed. A corrective action should be linked to an investigation or other evidence of cause. It should have an owner, a due date, an implementation record and a plan to verify effectiveness. A preventive action should identify the risk it addresses and the evidence that the action reduces it. Neither is complete simply because a document says it was performed.

## Effectiveness checks and closure evidence

An effectiveness check asks whether the action actually worked. It needs a predefined measure, a time window, a data source and a decision rule. If the measure is defined after the data are seen, the check can be shaped to pass. Data should come from after implementation and should be sufficient to detect the problem if it recurred. Independent review helps test whether the evidence supports closure.

Closure evidence typically includes the completed action, evidence of implementation, effectiveness results against the predefined criteria, associated training or document changes and approval of closure. A CAPA closed with only a statement that the fix was made has no evidence that the fix worked. A recurrence after implementation is a signal that the action was incomplete, the cause analysis was wrong or implementation failed. The CAPA should remain open and the investigation updated.

## Recurrence and evidence arithmetic

Recurrence percentages before and after an action are

$$
P_{\text{before}} = \frac{N_{\text{before}}}{T_{\text{before}}} \times 100\%, \qquad
P_{\text{after}} = \frac{N_{\text{after}}}{T_{\text{after}}} \times 100\%.
$$

The absolute reduction in percentage points is $P_{\text{before}} - P_{\text{after}}$, while the relative reduction is $(P_{\text{before}} - P_{\text{after}})/P_{\text{before}} \times 100\%$. Closure-evidence completeness is documented elements divided by required elements, multiplied by 100. These numbers support a judgement; they do not replace the effectiveness criteria or proof of implementation.

## Fully worked example

A synthetic CAPA record has **9** required closure-evidence elements and **7** documented, giving $7/9 \times 100 = 77.78\%$ completeness. The process had **8** recurrences in **40** runs before the CAPA and **2** recurrences in **40** runs after. Before is $8/40 \times 100 = 20\%$ and after is $2/40 \times 100 = 5\%$, an absolute reduction of **15 percentage points** and a relative reduction of $(20-5)/20 \times 100 = 75\%$. Suppose the effectiveness review is missing and a similar error recurs two months later. The action is a corrective action with incomplete or failed effectiveness evidence; it should remain open, the recurrence should be investigated and the missing review completed rather than closing the CAPA on the strength of the rate change alone.

## Common mistakes

- Calling the immediate fix a corrective action and closing the record.
- Defining the effectiveness measure after seeing the results.
- Closing a CAPA without evidence that the action was implemented.
- Ignoring a recurrence or treating it as unrelated without investigation.
- Assigning a preventive action without naming the risk it addresses.
- Treating a falling recurrence rate as sufficient closure evidence when the review and implementation records are missing.

## Limits

The CAPA records, counts, percentages and outcomes are synthetic. This lesson teaches awareness-level CAPA concepts and simple arithmetic; it does not provide an operational CAPA procedure or establish compliance with 21 CFR Part 58, 42 CFR Part 493 or another framework. Real CAPA systems follow the laboratory's quality procedures and approval authorities.

## Sources

eCFR 21 CFR Part 58 and 42 CFR Part 493 (link-only awareness references), and the WHO Laboratory Quality Management System Handbook (link-only reference for process improvement and occurrence management). No source text, table, regulation or figure is reproduced.
