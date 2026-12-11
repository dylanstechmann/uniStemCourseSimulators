# Assessment and study tools

The current application serves lesson and course-level formative practice from the FastAPI backend. Learners can use guest sessions or accounts; enrollment pins a package version; attempts and feedback persist in PostgreSQL. The practice gradebook reports formative evidence only. No current course offers a weighted grade, credit, or a summative exam.

## Formative practice

Lesson items and course-level practice sets use deterministic grading with answer specifications held server-side and learner responses checked against explicit rubric fields. The learner API returns a whitelisted question view; it does not return grader solutions. The authoring bank in the public repository is explicitly marked `public-practice-authoring`, so its keys are visible in source. These public practice keys are not protected exam materials and are never used to represent a summative assessment.

Week 8 of Foundations of Cell and Molecular Biology links two original ungraded synthesis readings and a 25-question, 44-point cumulative practice rehearsal over weeks 1–7. The UI labels it ungraded and not a midterm. Items submit individually, show immediate practice feedback, and persist like other practice attempts. The endpoint checks the enrollment-pinned source digest and only serves IDs explicitly listed in a `mode: practice`, `type: practice` manifest activity backed by `question-banks/practice.json`. It refuses other sources and does not return `solution_spec` or answer feedback.

Numerical items can require units, tolerances, dimensions, and significant figures. Structured items are composed of separately scored fields; they do not grade unrestricted prose. File-upload checks parse small UTF-8 CSV data as data and never execute it. Authored variants use signed, short-lived tokens bound to course, version, and question. The production graded-assignment route is separate: it uses version-pinned private sources, deadlines and attempt policies, and answer-free learner views. No shipped course currently uses that graded route.

The React **Case studio** exposes the existing self-assessed design tasks in all 33 partial courses at `#/course/<course-id>/cases`. Public readers can inspect each prompt and authored checklist. Enrolled learners can save a private response and their own checklist marks for the current course version. The server pins a visible prompt/checklist snapshot and digest to each draft; older versions and changed prompts retain separate drafts. Optimistic revision checks prevent a stale browser tab from overwriting a newer saved response. Drafts are included in learner exports and account deletion, and guest registration retains them. Archived case views are read-only. Drafts and self-checks do not create attempts, scores, objective evidence, or grades. Experimental reasoning, causal claims, and design tradeoffs require more than string matching.

## Study support

- **Retrieval cards:** cards appear with developed lessons; learners can use them for self-assessment. After revealing an answer, an enrolled learner can self-rate recall (again/hard/good/easy). The server stores each rating append-only with the card's text digest and schedules the next review with the documented `retrieval-schedule-v1` SM-2-style rule (10-minute relearn, then 1 day, 6 days, and interval × ease, capped at 365 days). A course **Review queue** lists due, not-yet-reviewed and later cards. Editing a card's text restarts its schedule. Ratings never change practice scores, objective evidence or grades; they are a study aid, not mastery evidence.
- **Notes and bookmarks:** server-backed learner notes and course bookmarks can be exported or deleted with account data.
- **Progress:** marked reading state is stored separately from quiz scores and does not certify mastery.
- **Scientific calculators:** the React **Study tools** page offers fifteen local tools: dilution, buffer pH, enzyme kinetics, RC charging and discharging, diffusion timescale, Ohm's law, cubic crystal diffraction, reactive stream balance, tolerance stack, process capability indices, habitat ledger, habitat outage budget, shared workspace timing, water storage interval, and storage-versus-generation dispatch. The main navigation and current course views link to it; each calculator has a direct `#/tools/<tool-id>` route, labeled units, model assumptions, related course links, finite/cross-field/overflow validation, and keyboard-accessible live results. Cubic diffraction is limited to a synthetic first-order cubic model. Stream balance is only steady 1 mol A → 1 mol B synthetic arithmetic with no recycle. Tolerance RSS is omitted until independent variation is explicitly selected and remains conditional. Cp/Cpk are omitted for unknown or unstable process states and are shown only after an explicit stable declaration; neither arithmetic nor a declaration proves capability, acceptance or release approval. Calculations are local scratch work and do not submit answers or affect grades. The habitat-ledger behavior and legacy implementations remain preserved.

## Authoring and validation checklist

When adding a course or changing a problem:

1. State a prerequisite and measurable outcome that the item practices.
2. Define the system boundary, sign convention, units, and approximations in numerical problems.
3. Recalculate the answer independently; include a tolerance suitable for rounding, not a tolerance that hides a modeling error.
4. Make the hint point to a method and the explanation show the reasoning, not only the answer.
5. For biology or engineering cases, ask learners to distinguish a measurable result from a causal, functional, or translational conclusion.
6. Cite public comparators and write original notes and questions rather than importing restricted course text or answer keys.

## RC comparison exercise

Open the RC charging and discharging calculator. With the default 100 kΩ and 10 μF, the time constant is 1 s. At 0.693147 s, predict the voltage remaining on an initially charged capacitor discharging through the resistor. It retains about half its initial voltage and one quarter of its initial energy because stored energy is proportional to voltage squared. Double the resistor and find the new time to half voltage (about 1.38629 s). The capacitor charging from zero in the separate step-response example reaches half the step at that same time. The exercise connects the local circuit readings on filter recovery and stored energy with the first-order circuit topics in sessions L13–L14. [MIT OCW 6.002, Spring 2007 calendar](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/calendar/)

## Diffusion comparison exercise

Open the Diffusion timescale calculator and enter a distance of 2 μm and a diffusivity of 1 × 10⁻¹² m²/s. The characteristic scale is 4 s. Along a line, an initially localized cloud reaches a root-mean-square displacement of 2 μm in 2 s. Across a plane it reaches the same radial RMS displacement in 1 s because each of the two independent coordinates contributes to the squared distance. Predict what happens at 4 μm, then check the calculator. All three times increase fourfold. These times describe ensemble spreading in free space. Arrival at a target requires specifying its geometry and boundary conditions. [MIT OpenCourseWare 18.366, Fall 2006, lecture 1 notes](https://ocw.mit.edu/courses/18-366-random-walks-and-diffusion-fall-2006/resources/lec01-1/)

## Current limitations

The curriculum remains incomplete: all catalog packages are partial or planning-only, and no course passes the project's complete-course gate. There is no protected exam-key repository, timed exam mode, independent reviewer sign-off, full mastery model, general code-execution sandbox, collaborative annotation, or laboratory safety supervision. Practice indicators do not establish learning transfer, university equivalency, credit, or course completion. Specialized experimental activities require qualified review before formal instructional use.
