# Equipment Qualification, Calibration, Maintenance, and Out-of-Service Handling

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with 21 CFR Part 58, 42 CFR Part 493 or any quality-system standard and provides no instrument service procedure. No physical wet-lab execution is claimed.

Equipment produces measurements only while it remains fit for use. Qualification, calibration, maintenance and out-of-service controls are the evidence that an instrument was suitable when it was used. The concepts are easy to list and easy to skip: an instrument that powers on is not necessarily calibrated, and an instrument that passed calibration last year is not necessarily due today. The synthetic log `labs/equipment-calibration-log-synthetic.csv` contains teaching records for both in-service and out-of-service equipment.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain IQ/OQ/PQ concepts, calibration intervals and maintenance records at awareness level.
2. Describe out-of-service handling and return-to-service requirements for synthetic equipment.
3. Calculate calibration due dates and overdue intervals, and interpret synthetic equipment status.

## Qualification, calibration and maintenance concepts

Installation qualification (IQ) confirms that equipment is installed as intended, with the right utilities, environment and connections. Operational qualification (OQ) checks that the instrument operates within specified limits across its intended operating range. Performance qualification (PQ) checks that the instrument performs for its intended routine use, often with method-specific materials and acceptance criteria. Qualification is a lifecycle concept; it is not a one-time purchase form.

Calibration compares an instrument response with a reference of known value and adjusts or verifies it against tolerance. Calibration intervals depend on the instrument, stability, use, manufacturer guidance and historical performance. A calibration record typically identifies the instrument, date, standard, tolerance, measured values, result, performer and next due date. Maintenance records document preventive service, repairs, parts, adjustments and verification. Both calibration and maintenance need to be retrievable when an investigation asks whether the instrument was fit for a specific run.

## Out-of-service handling

When an instrument fails calibration or has a known fault, the first control is containment: remove it from service or clearly flag it so another analyst cannot use it. Next, assess the impact on results produced since the last acceptable calibration, document the maintenance and correction, recalibrate and verify return to service. Return-to-service is a decision supported by evidence; it is not merely the fact that the repair is finished.

A status field in a log is only a summary of that decision. The reviewer should ask whether the out-of-service flag was set at the right time, whether affected runs were reviewed and whether the return-to-service verification met tolerance. The synthetic equipment table includes a balance with a measured value outside its tolerance and a spectrophotometer whose error exceeds its stated limit, both marked out-of-service for discussion.

## Due-date arithmetic

A calibration due date is obtained by adding the interval to the last acceptable calibration date:

$$
D_{\text{due}} = D_{\text{last}} + \Delta_{\text{interval}}.
$$

Overdue days on an evaluation date are

$$
D_{\text{overdue}} = D_{\text{evaluated}} - D_{\text{due}},
$$

when the evaluation date is later than the due date. Maintenance intervals use the same date arithmetic. The arithmetic identifies timing; the quality decision still depends on the instrument's actual performance and the laboratory's procedures.

## Fully worked example

A synthetic pipette was calibrated on **2026-01-10** with a **180-day** interval. Adding 180 days gives a due date of **2026-07-09**. On **2026-07-20**, the pipette is therefore $11$ days overdue and should be taken out of service pending calibration and impact review. A synthetic balance has target **500**, tolerance **plus or minus 1.0%** and measured **506.5**. The absolute deviation is **6.5**, which is $6.5/500 \times 100 = 1.3\%$ error, above the 1.0% tolerance, so its out-of-service status is consistent with the evidence. In the graph exercise, summary calibration deviations rise from a mean of 0.2% at day 0 to 2.3% at day 90, illustrating a drift pattern that would trigger investigation before the formal due date if the trend exceeded the allowed tolerance.

## Common mistakes

- Treating power-on or a passing morning check as equivalent to calibration.
- Using an instrument after its due date because no patient result looked wrong yet.
- Leaving an out-of-service instrument available in the same location without a clear tag.
- Closing a repair without recalibration and return-to-service verification.
- Recording the maintenance date but not the work performed or the next interval.
- Waiting for the due date when a check-standard trend already shows drift.

## Limits

The instruments, dates, tolerances and measurements are synthetic. This lesson teaches awareness-level qualification, calibration, maintenance and out-of-service concepts with basic date arithmetic; it does not provide service procedures, calibration standards or compliance advice for GLP, CLIA or any other framework. Real equipment must follow manufacturer instructions and the laboratory's validated quality system.

## Sources

ASCP BOC MB credential page (link-only scope comparator), eCFR 21 CFR Part 58 (link-only awareness reference), and the WHO Laboratory Quality Management System Handbook (link-only reference for equipment concepts). No source text, table, regulation or figure is reproduced.
