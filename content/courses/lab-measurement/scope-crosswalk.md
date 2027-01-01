# Laboratory Measurement scope crosswalk

This crosswalk compares the local package, version 0.5.0, with MIT OpenCourseWare 5.310 Laboratory Chemistry, Fall 2019 ([syllabus](https://ocw.mit.edu/courses/5-310-laboratory-chemistry-fall-2019/pages/syllabus/), [calendar](https://ocw.mit.edu/courses/5-310-laboratory-chemistry-fall-2019/pages/calendar/)). It was compiled with AI assistance on 2026-10-30 from the syllabus's course description and the calendar's lecture and experiment titles, updated on 2026-12-21 for version 0.2.0 (first-principles derivations, quantitative regime tables, and derivation-level practice items across lessons 1–6), updated on 2026-12-25 for version 0.3.1 (Wave 18D: +2 AST-allowlisted `symbolic` items and +2 fixed-axis interactive `graph` items, 70 → 74 practice items while preserving 44 numeric items), and updated on 2027-01-01 for version 0.5.0 (Wave 23: added lessons 7 and 8 on titration/volumetric analysis and formal bench uncertainty, 24 practice items 75 → 99 and 8 retrieval cards 32 → 40). It is an agent-run comparison, not a review by the owner or by a laboratory instructor. Topic alignment establishes no equivalence, credit or endorsement.

5.310 is a full-semester laboratory course built around five experiments (ferrocene, the Ellen Swallow Richards lab, essential oils, esterification and catalase) with lectures on the chemistry and instruments behind them. This package is an eight-week foundation module on measurement, so most of 5.310's instrumental and synthetic scope is deliberately outside it. Status labels: **covered** means a local reading develops the topic with a worked example and practice; **shallow** means part of it is taught; **absent** means no local instruction; **local extension** means 5.310's published titles and description do not name the topic.

| Topic | MIT 5.310 Fall 2019 | Local lessons | Status |
| --- | --- | --- | --- |
| Laboratory safety | Week 1 mandatory safety lecture | — | Absent here by design: biosafety is layer 1 of the track; the cabinet simulation exists on the bench page |
| Measurement of pH | Named in the course description | [5](modules/05-ph-measurement-and-buffer-preparation.md) | Covered: calibration, slope acceptance, mV-to-pH conversion, buffer planning and temperature |
| Visible–ultraviolet spectrophotometry | Named in the course description | [6](modules/06-spectrophotometry-and-standard-curves.md) | Covered for absorbance, Beer–Lambert, blanks and standard curves; instrument optics are not taught |
| Error analysis and data analysis | L4, "What's Significant in Laboratory Measurement? Error Analysis"; description names data analysis | [2](modules/02-dilutions-and-dilution-series.md), [3](modules/03-measuring-volume-and-checking-pipettes.md), [4](modules/04-balances-and-weighing.md), [6](modules/06-spectrophotometry-and-standard-curves.md), [8](modules/08-formal-uncertainty-at-the-bench.md) | Covered at foundation level: quadrature propagation across serial dilutions, ISO 8655 Z-factor force balance, tare-difference variance and minimum weight, Ringbom noise, stray-light ceiling, OLS inverse uncertainty, and now Type A/Type B components, sensitivity coefficients, combined and expanded uncertainty with a stated coverage factor, and a synthetic uncertainty budget; covariance, non-linear propagation and accreditation-grade budgets remain outside scope |
| Preparation of chemical materials | Named in the course description | [1](modules/01-concentration-and-solution-preparation.md) | Covered for solutions; synthesis and purification are absent |
| Lab notebooks and reports | L3, "Writing Up the Lab Report"; notebooks referenced in the syllabus | — | Absent: record-keeping appears only as advice inside lessons |
| Kinetics | Named in the description; catalase experiment | — | Absent |
| Gas and liquid chromatography, IR, NMR, mass spectrometry, polarimetry, X-ray diffraction | Named in the description; lectures L13–L15 | — | Absent by design |
| Organic synthesis | Ferrocene, essential oils and esterification experiments | — | Absent by design |
| Titration and volumetric analysis | Not named in the published titles or description | [7](modules/07-titration-and-volumetric-analysis.md) | Local extension: equivalence versus endpoint, primary standards and standardization, burette reading and significant figures, indicator selection, error sources, and a synthetic weak-acid/strong-base assay; non-operational and without SOP or regulatory claims |
| Volumetric glassware and micropipettes | Not named in the published titles or description | [3](modules/03-measuring-volume-and-checking-pipettes.md) | Local extension, with the gravimetric pipette simulation |
| Balances and weighing | Not named | [4](modules/04-balances-and-weighing.md) | Local extension |
| Dilution series and plate counts | Not named | [2](modules/02-dilutions-and-dilution-series.md) | Local extension, with the BAM plate-count simulation |
| Graded laboratory reports, quizzes and oral reports | Five reports, quizzes and an oral report | Open practice only | Absent by design: all practice is formative |

## Remaining gaps

- Laboratory notebooks, data integrity and report writing.
- Kinetics measurements and instrumental techniques beyond UV–visible absorbance.
- Covariance terms, non-linear or Monte Carlo uncertainty propagation, weighted calibration fits and accreditation-grade budgets beyond the foundation uncertainty lesson.
- Review by a qualified laboratory instructor, measured workload and any graded assessment.
