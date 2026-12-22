# Calculus II scope crosswalk

This crosswalk compares the local package, version 0.8.0, with two openly published undergraduate single-variable calculus courses: MIT OpenCourseWare 18.01SC Single Variable Calculus, Fall 2010 ([syllabus](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/syllabus/), Units 3–5), and Harvard Math 1b Introduction to Functions and Calculus II and Differential Equations, taught by Robin Gottlieb in Spring 2004 ([syllabus](https://abel.math.harvard.edu/archive/1b_spring_04/syllabus.html)). It was compiled with AI assistance on 2026-10-28 from each comparator's public unit, part, session and weekly-block titles and from the local readings and practice. It is an agent-run comparison, not a review by the owner or by a mathematics instructor. It does not compare lecture content, problem sets, exams or workload, and topic alignment establishes no equivalence, credit or endorsement.

Two scope notes apply. MIT 18.01SC covers all of single-variable calculus, and the local package splits that sequence between Calculus I and Calculus II, so only 18.01SC's integration, series and applications units (Units 3 through 5) bear on this package. Harvard Math 1b is a second-semester course for students who already know basic calculus, and it spends its last third on differential equations, which the local catalog teaches in the Differential Equations course. Status labels: **covered** means a local reading develops the topic with a worked example and practice; **absent** means no local instruction; **elsewhere** means another local course teaches it. Local numbers are lesson IDs (calculus-2-N), and each links to its reading.

## Comparator map

| Topic | MIT 18.01SC | Harvard Math 1b | Local lessons | Status |
| --- | --- | --- | --- | --- |
| Definite integral and Riemann sums | Unit 3 Part A | Integration block, week 2 | — | Elsewhere: the Calculus I course |
| Substitution, integration by parts and partial fractions | Unit 4 Part B sessions 74–76 | Integration block, week 1 | [1](modules/01-integration-techniques-and-improper-integrals.md), [7](modules/07-integration-methods-and-domain-checks.md) | Covered |
| Trigonometric powers, trigonometric substitution and completing the square | Unit 4 Part A sessions 68–73 | Integration block, week 2 | [15](modules/15-trigonometric-integrals-substitution-and-completing-the-square.md) | Covered |
| Areas, volumes and volumes of revolution | Unit 3 Part B sessions 56–59; Unit 4 Part B session 77 | Integration block, weeks 2–3 | [13](modules/13-geometry-parametric-curves-and-radial-amounts.md) | Covered |
| Work | — | Integration block, weeks 3–4 ("Work: pulling, pushing, and pumping") | [3](modules/03-applications-of-integration-work-and-accumulation.md) | Covered; named only by Harvard |
| Arc length and surface area | Unit 4 Part B sessions 78–79 | Integration block, week 4 (arc length) | [13](modules/13-geometry-parametric-curves-and-radial-amounts.md), [16](modules/surface-elements-and-multiplicity.md) | Covered |
| Parametric curves and polar coordinates | Unit 4 Part C sessions 80–84 | — | [13](modules/13-geometry-parametric-curves-and-radial-amounts.md) | Covered |
| Average value and weighted averages | Unit 3 Part C sessions 60–61 ("Integrals and Averages"; "Integrals and Weighted Averages") | Integration block, week 4 ("Average value") | [22](modules/22-averages-weighted-averages-and-probability-densities.md) | Covered in 0.7.0; previously absent |
| Density and slicing: totals from a density | — | Integration block, week 3 ("Total mass from density; total population from population density") | [22](modules/22-averages-weighted-averages-and-probability-densities.md) | Covered in 0.7.0; named only by Harvard |
| Probability densities and the bell curve | Unit 3 Part C sessions 62 and 65 | Integration block, week 5 ("Probability") | [22](modules/22-averages-weighted-averages-and-probability-densities.md) | Covered in 0.7.0; previously absent |
| Numerical integration | Unit 3 Part C sessions 63–64 | — | [5](modules/05-integrals-as-accumulation-and-numerical-error.md) | Covered |
| L'Hôpital's rule and rates of growth | Unit 5 Part A sessions 87–90 | — | [14](modules/14-indeterminate-limits-and-lhopitals-rule.md) | Covered |
| Improper integrals, comparison and singularities | Unit 5 Part A sessions 91–93 | Integration block, week 4 | [8](modules/08-improper-integrals-and-comparison.md) | Covered |
| Sequences, geometric series and series comparison | Unit 5 Part B sessions 94–96 | Series block, weeks 5–6 | [2](modules/02-sequences-series-and-approximation-error.md), [9](modules/09-positive-series-and-convergence-tests.md) | Covered |
| Integral, ratio and alternating-series tests; absolute and conditional convergence | — | Series block, weeks 6–7 | [9](modules/09-positive-series-and-convergence-tests.md), [10](modules/10-alternating-series-and-error-certificates.md) | Covered; named only by Harvard |
| Power series, radius of convergence and operations | Unit 5 Part B sessions 97 and 100 | Series block, week 9 | [11](modules/11-power-series-radius-and-endpoints.md), [17](modules/limits-of-series-operations-and-taylor-representation.md) | Covered |
| Taylor polynomials, Taylor series and error | Unit 5 Part B sessions 98–99 | Series block, weeks 6 and 9 | [4](modules/04-power-series-and-taylor-error.md), [6](modules/06-taylor-approximations-and-error-bounds.md), [12](modules/12-taylor-polynomials-and-integrated-error.md) | Covered |
| Binomial series | — | Series block, week 9 | — | Absent; named only by Harvard |
| Differential equations: slope fields, separation of variables, linear equations, Euler's method, systems, second order | Unit 2 Part C (antiderivatives and differential equations) | Differential-equations block, weeks 10–13 | — | Elsewhere: the Differential Equations course |
| Exams | Exams 3 and 4 and a final | Two exams, a technique test and a final | — | Absent by policy: all practice is formative-only |

## What 0.7.0 changed

Averages and probability were the one strand that both comparators teach and the package lacked. 18.01SC gives Unit 3 Part C to integrals and averages, weighted averages, probability and the bell curve, and Harvard's integration block has average value, density and slicing, and probability. The new week-6 reading follows the accumulation lesson and uses the improper-integrals lesson. It develops the average value and the mean value theorem for integrals, totals from linear and population densities, density-weighted averages, probability densities with normalization, interval and tail probabilities, the mean and the median, the way an improper integral decides whether a density's total and mean are finite, and the bell curve as a case for numerical integration. It adds three objectives, 13 practice items and four retrieval cards.

## What 0.8.0 changed

Wave 11 upgrades all 18 core reading modules to multi-line display and inline KaTeX derivations and sets `accessibility.math_format` to `latex-with-text-alternative` without changing the comparator map, lesson objectives, practice items, seeded alternates, retrieval cards or recorded gaps.

## Remaining gaps

- The binomial series, named only by Harvard Math 1b.
- Graded homework and exams, measured workload, and review by a qualified person.
