# Equipment Investigation Arithmetic: Out-of-Tolerance Impact and Root-Cause Triage

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with a quality-system standard and gives no instrument troubleshooting procedure. No physical wet-lab execution is claimed.

An out-of-tolerance calibration is not only an equipment problem; it is a question about every result produced while the equipment was in that condition. Equipment investigation arithmetic bounds that question. The analyst calculates how far the measurement moved from target, compares the error with tolerance, identifies the time window since the last acceptable calibration and counts the runs and samples affected. Only then does root-cause triage begin. The synthetic table `labs/equipment-calibration-log-synthetic.csv` supplies teaching values for these calculations.

## Learning objectives

By the end of this lesson you should be able to:

1. Calculate absolute deviation, percentage error and affected-sample counts for synthetic out-of-tolerance events.
2. Calculate calibration due dates and overdue intervals for synthetic equipment records.
3. Triage a synthetic equipment failure using impact evidence and contributing-cause questions.

## Impact arithmetic

For a measured value and target, absolute deviation is

$$
d = |x_{\text{measured}} - x_{\text{target}}|,
$$

and absolute percentage error is

$$
e_{\%} = \frac{d}{x_{\text{target}}} \times 100\%.
$$

The tolerance is often stated as a percentage of target or as an absolute interval. Whichever form is used, the comparison must be made in the same units. If the tolerance is plus or minus 5.0% and the calculated error is 6.4%, the measurement is out of tolerance. The next calculation bounds affected work: multiply the number of runs per day, samples per run and days in the out-of-tolerance window. The result is the number of samples requiring impact review, not the number automatically declared invalid.

Due-date arithmetic is equally important. A calibration interval added to the last acceptable calibration date gives the due date; the difference between an evaluation date and the due date gives overdue days. A first instrument may still have hundreds of days remaining while a second instrument with a shorter interval is already overdue, as the due-date triage exercise shows.

## Root-cause triage and evidence

Triage should distinguish containment from cause. Confirm the failing measurement, keep the instrument out of service, and preserve the calibration data before modifying anything. Then examine contributing causes: was the check standard prepared correctly, was the calibration performed at the right temperature, did a maintenance event or reagent-lot change coincide with the drift, did the instrument show a trend before the failure? A root-cause conclusion is supported by evidence such as recalibration results, independent check standards, maintenance history and verification runs.

Common failure modes include an expired or mishandled calibrator, an instrument drift that was visible earlier, a repair that was not followed by verification, a data-entry error in the calibration log and a genuine hardware fault. Triage should also consider whether the error is random or systematic and whether the affected window can be narrowed using check-standard results. The goal is a bounded, documented decision: which results are held, which are released with justification and what evidence will allow the instrument to return to service.

## Fully worked example

A synthetic analyzer has target **500**, tolerance **plus or minus 5.0%** and measured **532**. The absolute deviation is $|532 - 500| = 32$, and the absolute percentage error is $32/500 \times 100 = 6.4\%$. Because 6.4% exceeds 5.0%, the analyzer is out of tolerance. Over a **5-day** window with **4** runs per day and **6** samples per run, the affected count is $5 \times 4 \times 6 = 120$ samples requiring impact review. In a second synthetic record, an instrument last calibrated on 2026-02-01 with a 365-day interval remains due on 2027-02-01, while another calibrated on 2026-01-05 with a 90-day interval was due on 2026-04-05 and is 5 days overdue on 2026-04-10. The second instrument needs impact review for its overdue window; the first does not.

## Common mistakes

- Comparing a percentage error with an absolute tolerance without converting units.
- Stopping at recalibration without assessing results produced during the out-of-tolerance window.
- Treating every affected result as invalid without an impact assessment, or releasing them without one.
- Enlarging the tolerance to avoid a failure instead of investigating it.
- Declaring a root cause without checking the calibration standard, maintenance history and verification evidence.
- Ignoring a drift trend because the formal due date has not arrived.

## Limits

All equipment values, windows, samples and outcomes are synthetic teaching data. This lesson teaches arithmetic and structured triage; it does not diagnose a real instrument, provide service instructions or establish compliance with GLP, CLIA or another framework. Real investigations require qualified personnel, manufacturer guidance and the laboratory's quality procedures.

## Sources

ASCP BOC MB credential page (link-only scope comparator), eCFR 21 CFR Part 58 (link-only awareness reference), and the WHO Laboratory Quality Management System Handbook (link-only reference for equipment and occurrence-management concepts). No source text, table, regulation or figure is reproduced.
