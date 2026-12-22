# Drawings, BOM revision, risk and release-evidence governance

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All dossiers, roles, suppliers, lots, and records are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No feeds/speeds, standard-specific compliance checklist, supplier approval, or production release is supplied.

## Learning objectives

1. Audit drawing/BOM revision alignment, ordinal risk matrices, control plans, supplier-lot traceability, first-article verification, nonconformance closure, and change control.
2. Derive exact binomial zero-defect acceptance confidence bounds and fail-closed Boolean release-gate conjunctions to quantify why small first-article samples cannot certify lot reliability.
3. Enforce bounded synthetic dispositions (`synthetic_review_complete` versus `evidence_gaps_remain`) while preserving the boundary requiring a named authorized human release role outside this course.

## 1. Controlled configuration definition and change alignment

A fabrication release package rests on a synchronized configuration baseline: the **engineering drawing** defines geometry, datums, materials, surface requirements, and tolerances, while the **bill of materials (BOM)** defines exact constituent parts, material specifications, and revision levels. Whenever a drawing revision advances without synchronized updates to the BOM, process plan, control plan, risk analysis, and inspection records, an evidence break opens—even if the geometric edit appears visually minor. Supplier material certificates and received-lot identifiers must trace directly to the active controlled revision; an archival certificate from an older revision or different heat cannot substantiate a revised material or route.

Configuration control requires more than versioned filenames. A defensible engineering change notice (ECN) records what changed, the physical justification, every impacted requirement, requalification scope, disposition of existing inventory or work-in-process, and required organizational signatures. Missing change-review documentation stays *unknown*, never presumed as "no impact."

## 2. First-principles derivations: zero-defect sampling bounds and fail-closed gate logic

### A. Binomial zero-defect upper confidence bound (and the Rule of Three)

A recurring design-review trap is assuming that inspecting $n$ parts with zero observed defects proves a $0\%$ lot defect rate. Let a large production lot have true unknown nonconforming fraction $p \in [0, 1]$. Under independent random sampling without substantial finite-population depletion, the probability of observing $k = 0$ nonconforming units in $n$ independent inspected parts is:

$$P(k = 0 \mid p, n) = (1 - p)^n.$$

To bound consumer risk so that a lot with defect fraction $p \ge p_{\max}$ would pass with zero observed defects with probability at most $\beta = 1 - C$ (where $C \in (0, 1)$ is the declared one-sided confidence level, such as $C = 0.90$ or $C = 0.95$), set $(1 - p_{\max})^n = 1 - C$ and solve for $p_{\max}$:

$$p_{\max} = 1 - (1 - C)^{1/n}.$$

Inverting this identity gives the minimum independent sample size $n_{\min}$ required to demonstrate $p < p_{\max}$ at confidence $C$ when zero failures occur:

$$n_{\min} = \left\lceil \frac{\ln(1 - C)}{\ln(1 - p_{\max})} \right\rceil.$$

For small $p_{\max} \ll 1$, the Maclaurin approximation $\ln(1 - p_{\max}) \approx -p_{\max}$ yields the classic asymptotic bound $p_{\max} \approx -\frac{\ln(1 - C)}{n}$. At $C = 0.95$, $-\ln(0.05) \approx 2.9957 \approx 3$, deriving the widely cited **Rule of Three** ($p_{\max} \approx 3/n$). Crucially, evaluate the exact formula for a single first-article part ($n = 1$) at $C = 0.95$: $p_{\max} = 1 - 0.05^1 = 95\%$! Even at $n = 20$ zero-defect parts and $C = 0.90$, $p_{\max} = 1 - 0.10^{1/20} \approx 10.87\%$. This proves mathematically why **first-article inspection (FAI)** verifies that a process *can* build to the controlled definition, while never certifying low-ppm production reliability.

### B. Coverage ratios, verified closure, ordinal RPN limits, and Boolean gate conjunction

Governance audits track three distinct accounting quantities that must never be conflated:

1. **First-article characteristic coverage:** For $n_{\text{ver}}$ verified characteristics out of $n_{\text{tot}}$ drawing requirements,
   $$f_{\text{FAI}} = \frac{n_{\text{ver}}}{n_{\text{tot}}} \times 100\%.$$
   Even $f_{\text{FAI}} = 95\%$ leaves $5\%$ of requirements unverified—any missing critical safety or datum feature holds the review.
2. **Verified nonconformance report (NCR) closure:** Out of $n_{\text{open,tot}}$ opened discrepancies, only discrepancies with independent verification of corrective action ($n_{\text{closed,ver}}$) belong in the numerator:
   $$f_{\text{NCR}} = \frac{n_{\text{closed,ver}}}{n_{\text{open,tot}}} \times 100\%.$$
   Records marked "closed" administratively without verification evidence remain unverified; deleting an open NCR row violates traceability.
3. **Ordinal Risk Priority Number (RPN):** Multiplying ordinal severity ($S$), occurrence ($O$), and detection ($D$) ranks produces:
   $$\text{RPN} = S \times O \times D.$$
   Because $S, O, D$ are ordinal scales rather than calibrated probabilities, $\text{RPN}$ is *not* a failure probability or percentage risk; high severity ($S = 9$ or $10$) demands mandatory mitigation even when low $O \times D$ yields a modest product.

Finally, formalize the nine release-evidence gates—drawing/BOM alignment, engineering/safety review, material/process qualification, calibrated inspection/MSA, lot traceability, first-article evidence, verified NCR closure, change control, and named authorized release role—as binary indicators $g_j \in \{0, 1\}$. Fail-closed governance requires logical **conjunction (AND)**, never weighted averaging:

$$D_{\text{synth}} = \bigwedge_{j=1}^{m} g_j = \prod_{j=1}^{m} g_j.$$

If every fictional teaching gate satisfies $g_j = 1$, $D_{\text{synth}} = 1$ yields `synthetic_review_complete` (never `production_approved`). If *any single* gate is missing, open, unstable, or unauthorized ($g_j = 0$), $D_{\text{synth}} = 0$ immediately enforces `evidence_gaps_remain` with an explicit hold.

## 3. Quantitative governance and evidence-gate regime comparison

| Evidence Artifact | Governing Quantitative Metric | What It Actually Establishes | What It Cannot Establish |
| --- | --- | --- | --- |
| Drawing / BOM baseline | Revision parity ($g_1 = 1$) | Synchronized configuration identity | Structural or process feasibility |
| FMEA / risk matrix | $\text{RPN} = S \times O \times D$ (ordinal) | Relative review prioritization | Quantitative failure probability |
| First-article inspection (FAI) | $f_{\text{FAI}} = n_{\text{ver}}/n_{\text{tot}}$ | Sample matches controlled definition | Ongoing SPC stability or lot ppm |
| Zero-defect lot sample | $p_{\max} = 1 - (1 - C)^{1/n}$ | One-sided upper defect bound at $C$ | Zero-defect guarantee ($p = 0$) |
| NCR verification log | $f_{\text{NCR}} = n_{\text{closed,ver}}/n_{\text{open,tot}}$ | Verified containment & closure | Closure of unverified/deleted rows |
| Full 9-gate chain | $D_{\text{synth}} = \prod_{j=1}^{9} g_j$ | Bounded synthetic audit completeness | Production approval or human release |

## 4. Worked synthetic examples

1. **RPN, first-article coverage, and verified closure:** A fictional failure mode with ordinal ratings $S = 8$, $O = 4$, and $D = 5$ gives $\text{RPN} = 8 \times 4 \times 5 = 160$ (an ordinal priority index, not $160\%$ risk; adding $8 + 4 + 5 = 17$ miscomputes the product). Verifying $18$ of $24$ drawing characteristics yields $f_{\text{FAI}} = 18 / 24 \times 100\% = 75.0\%$, leaving $6$ open requirements. Having $6$ verified closures out of $12$ opened NCRs gives $f_{\text{NCR}} = 6 / 12 \times 100\% = 50.0\%$; excluding unverified items from the denominator to claim $6 / 6 = 100\%$ falsifies closure status.
2. **Zero-defect binomial upper bound:** Suppose $n = 20$ independent random parts from a large fictional lot pass inspection with $k = 0$ defects at declared confidence $C = 0.90$ ($\beta = 0.10$). Evaluating the exact binomial tail bound gives:
   $$p_{\max} = \left(1 - 0.10^{1/20}\right) \times 100\% = (1 - 0.891251) \times 100\% \approx 10.87\%.$$
   Reporting $0\%$ ignores sampling uncertainty completely, and substituting $1/n = 5\%$ understates the $90\%$ confidence upper bound by more than half. At $n = 30$ and $C = 0.95$, $p_{\max} = (1 - 0.05^{1/30}) \times 100\% \approx 9.50\%$.

## 5. Fabrication failure modes and model-boundary limits

1. **Correlated sampling breaking binomial independence:** Evaluating $p_{\max} = 1 - (1 - C)^{1/n}$ on $20$ consecutive parts taken from a single stable five-minute run or a single mold cavity violates random lot sampling and misses shift-to-shift or cavity-to-cavity failures.
2. **Silent unlinked certificates:** Accepting a supplier material test report whose heat number does not match the received lot leaves actual alloy chemistry and temper unverified.
3. **Checklist theater versus real release authority:** Completing all nine synthetic gates yields `synthetic_review_complete` solely inside this educational dossier. Real fabrication release requires qualified engineering/safety review, calibrated MSA, supplier qualification, and a **named authorized human release** role outside all coursework and automated tools.

## 6. Scope and application links

MIT 2.008 and 2.830J provide broader manufacturing-system and process-control comparators; NIST/SEMATECH supplies monitoring reference links. The owner's [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment), [machine-cad-agent](https://github.com/dylanstechmann/machine-cad-agent), and [diaper-changing-machines](https://github.com/dylanstechmann/diaper-changing-machines) repositories are personal hobby and learning projects linked solely for digital-concept evidence-gap context. No code, CAD, BOM, drawing, parameter, or validation claim is imported, and this package remains partial, unreviewed, and formative-only.
