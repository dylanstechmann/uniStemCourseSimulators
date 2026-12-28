# AI-assisted check: Catalog-wide worked-solution arithmetic, drafting text, hints, and numeric tolerances (2026-12-28)

**This is not a human review.** It was run on 2026-12-28 by an AI coding assistant across the 106-course catalog on material largely authored with AI assistance, so it is not an independent subject-matter review and changes no maturity, accreditation, or release gate. All 106 courses remain `partial`, unreviewed, and formative-only.

## Scope and method

- Built and ran `tools/worked_arithmetic_audit.py` across all 106 courses (49,891 texts, 27,385 numeric equations, 8,230 numeric keys) at exact display-rounding bound (`1.0`, zero slack), plus checks for four-significant-figure tolerance acceptance (when prompts do not specify tighter precision) and hints truncated at a decimal point.
- Hand-checked all 232 numeric items in the four newest Wave 20 courses (`algorithms-data-structures-scientific-software`, `computational-mechanics-fem-cfd-multiphysics`, `quantitative-neuroscience-neural-engineering`, `rf-microwave-electromagnetics-antennas`). Other question types and general module prose were not comprehensively reviewed.
- Wired `python tools/worked_arithmetic_audit.py --check` into CI (`.github/workflows/ci.yaml`) with unit tests in `tests/content/test_worked_arithmetic_audit.py`.

## Key defects fixed

- **Worked-solution and answer-key arithmetic across 75 courses:** fixed rounding/arithmetic slips and mismatched keys, including a radiation detection key (`0.9145982` -> `0.9151290`, `L_d` `210.79` -> `210.81`), FEM cantilever buckling coefficient (`2.50` -> `2.486`), semiconductor depletion width (`0.8241`), and pure-water self-ionization (`1.003 x 10^-7 mol/L`, `5.50 x 10^-8 S/cm`).
- **Drafting leftovers hiding factual errors:**
  - `computer-architecture-embedded-systems` module 15: corrected response time fixed point (`8.00 ms`, not `8.80 ms`) and removed the false claim that response-time analysis imposed a tighter clock floor than utilization when `T_1` and `T_2` divide `T_3`.
  - `hvac-cleanrooms-environmental-control` module 01: corrected swapped parallel-path lower bound (`U_par`) and isothermal-plane upper bound (`U_iso`) headings.
  - `regenerative-medicine` module 14 (plus manifest and flashcard): fixed impossible `150 um` channel inside a `120 um` Krogh radius by re-spacing to `R_K = 240 um` and recomputing the oxygen drop (`0.0529 mol/m^3`).
  - Cleaned remaining visible drafting phrases in `electrochemistry`, `feedback-control`, `immunology`, `machine-learning-autonomous-science`, `quantitative-neuroscience`, `synthetic-biology-genetic-circuits`, `thermodynamics`, and `water-resources`.
- **Hints:** rewrote 22 truncated or answer-leaking hints in `chemical-engineering-foundations` as method-only hints.
- **Tolerances and grader feedback:** widened 200+ overly tight non-integer tolerances to accept 4-significant-figure rounding (or stated required precision explicitly in 14 prompts where tighter precision is pedagogically intended), widened 5 keys that rejected their own printed solutions, and added the feedback-only `insufficient_precision` diagnosis in `backend/courselab/grading.py` and `frontend/src/components/FeedbackView.tsx` (policy version unchanged at `practice-v11`).
- **Versioning and snapshots:** patch-bumped all 75 touched courses, refreshed all 17 affected pinned `docs/*_REVIEW_SNAPSHOT.md` files while preserving prior snapshots verbatim, updated biochemistry candidate prerequisite digests, and regenerated `docs/ASSESSMENT_CANDIDATE_REPORT.md`.

## Remaining limitations

- `tools/worked_arithmetic_audit.py` checks internal arithmetic consistency and tolerance bounds; it cannot verify whether an author chose the right physical/mathematical model or whether a source supports a claim.
- Deferred for a future batch: older courses that spell digits as words inside worked-example formulas (~17+ courses) and 312 multi-part answers not shown in digits.
