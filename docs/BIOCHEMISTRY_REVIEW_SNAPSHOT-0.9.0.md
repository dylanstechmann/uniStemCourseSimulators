# Biochemistry review snapshot

This identifies a public package, not biochemical approval or semester equivalence.

- **Course package:** `biochemistry` 0.9.0
- **Public package archive SHA-256:** `8a3a862121cb6a9298441ddd76518b68713042a8695196043e479211eaef7cd2`
- **Manifest SHA-256:** `624bb0704a2af4de86e4cf97db8ec8f05a57010cd62a9e1fe2413ccae0187f96`
- **Archive inventory:** 101 files, 1,939,075 bytes
- **Calculated:** 2026-12-22
- **Reproduce:** `python tools/course_package_digest.py --course-id biochemistry`

Version 0.9.0 (Wave 12) upgrades all 35 core reading modules (`content/courses/biochemistry/modules/*.md`) with multi-line KaTeX display derivations (`216` display blocks, `>= 5` per module) and consistent inline LaTeX notation (`3,121` inline expressions, `0` KaTeX parse errors) spanning protein structure and ensembles, acid–base titration and isoelectric points, two-state folding and denaturant stability, ligand depletion and Hill/MWC/KNF allostery, the Bohr effect, 2,3-BPG and $\mathrm{CO}_2$/chloride transport, enzyme mechanisms and Michaelis–Menten/Lineweaver–Burk/inhibition kinetics, purification selectivity and recovery, bioenergetics, Nernst potentials, proton-motive force and ATP yields, glycolysis, TCA, gluconeogenesis, glycogen, PPP, beta-oxidation, urea cycle, amino-acid skeletons, ketone bodies, fatty-acid/TAG synthesis, cholesterol/lipoproteins, nucleotide synthesis and salvage, carbohydrates and GAGs, membrane packing/hydropathy/FRAP/flip-flop, GPCR/cAMP transducer signaling, alternating-access transport cycles, translation charging/proofreading filters, photosynthetic electron/proton/Calvin balances, metabolic control analysis, and midterm/final synthesis ledgers, and updates `accessibility.math_format` to `latex-with-text-alternative`. No question banks, seeded `authored-variants-v1` alternates, retrieval cards, virtual labs, homework assignments, rubrics, source maps, lesson IDs, or worked-example numerical values were altered, and zero human dosing, clinical, or diagnostic claims were added. In the inactive `assessment-specs/*-candidate.json` drafts, only the `prerequisite_sha256` hashes referencing the upgraded `0.9.0` modules were refreshed; `content_version` (`0.4.85`), `state` (`inactive-review-candidate`), `review.status` (`unreviewed`), candidate questions, datasets, rubrics, and activation gates remain untouched.

The package remains partial, unreviewed and formative-only; the previous [0.8.1 snapshot](BIOCHEMISTRY_REVIEW_SNAPSHOT-0.8.1.md), [0.8.0 snapshot](BIOCHEMISTRY_REVIEW_SNAPSHOT-0.8.0.md), and [0.7.0 snapshot](BIOCHEMISTRY_REVIEW_SNAPSHOT-0.7.0.md) are preserved verbatim beside the earlier archived snapshots.
