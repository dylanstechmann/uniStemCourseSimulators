# Scope Crosswalk

## Included quantitative scope

- Cancer hallmarks, clonal evolution, and growth kinetics: exponential growth, doubling time, detection-time logarithms, Gompertz saturation, and subclone-frequency reasoning.
- Oncogene activation and tumor-suppressor inactivation: Poisson probability of at least one driver event, mean waiting time for two sequential hits, cumulative two-hit probability, haploinsufficiency, and dominant-negative dosage.
- Mutational processes: per-megabase burden, signature-share attribution, clock-like accumulation rates, and the distinction between pattern, process, and cause.
- Chromatin and epigenetics: stabilized methylation beta values, Hill repression of expression, repression fold change, writer–reader–eraser dependencies, enhancer hijacking, and synthetic lethality.
- Tumor microenvironment: oxygen diffusion length, geometric hypoxic fraction, glucose-to-lactate stoichiometry, and regional metabolic coupling.
- Tumor immunology: predicted presented neoantigen counts, effector-to-target killing fractions, required effector ratios, and antigen-loss, checkpoint, and suppressive-cell escape.
- Metastasis: per-cell seeding probability, multi-step cascade products, and the shed-cell number required for a 50 percent take probability.
- Precision oncology: sensitivity, specificity, positive and negative predictive values, prevalence transport, panel tumor mutational burden, and circulating tumor DNA mutant-copy counts.
- Targeted therapy: Hill fractional inhibition, resistant-subclone outgrowth time, independent combination failure probability, and therapeutic index.
- Immunotherapy: receptor occupancy, engineered-cell expansion fold, log-kill surviving fraction, and response-versus-benefit limits.
- Clinical genomics: variant allele fraction, depth required for a detection target, prior-to-posterior odds update, and variant-of-uncertain-significance reporting.
- Computational cancer genomics: counts per million, log2 fold change, Benjamini-Hochberg q-values, batch confounding, and missing-data hygiene.
- Ethics and evidence: absolute risk reduction, number needed to treat, overdiagnosis fraction, and the difference between efficacy under trial conditions and effectiveness under access conditions.
- Two synthetic virtual-lab tables and an optional synthetic capstone audit with five private milestones.

## Non-overlap boundary above existing repository courses

This package is scoped **above** `molecular-biology` (transcription, replication, and gene regulation), `genetics` (inheritance and somatic variation), `cell-biology` (cell cycle, signaling, and death), and `biochemistry` (enzyme kinetics and metabolism). It does not repeat their core derivations; it applies them to cancer-specific quantities. It is also distinct from `immunology` (which develops immune-system fundamentals) and from `systems-pharmacology-pkpd-drug-metabolism` (which develops pharmacokinetics and ADME). The immunotherapy and targeted-therapy modules here use simplified pharmacodynamic arithmetic, not PK/PD model building.

## Explicitly excluded or deferred scope

- Patient diagnosis, staging, prognosis, treatment selection, dosing, and clinical decision support.
- Histopathology, radiology, surgery, radiation oncology, and pathology workflow.
- Clinical trial operations, regulatory submissions, companion-diagnostic validation, and laboratory-developed test accreditation.
- Wet-lab protocols, biospecimen collection, cell culture, animal models, and any biohazard or pathogen workflow.
- Full pharmacokinetic modeling, health-economic modeling, cost-effectiveness analysis, and budget-impact analysis.
- Pediatric oncology, rare cancers, hereditary cancer counseling, and germline risk communication.

## Comparator access honesty

The ten link-only comparators and references in `content/sources/registry.json` (`moonc-mit-hst-161`, `moonc-nci-genetics`, `moonc-nci-targeted`, `moonc-nci-immunotherapy`, `moonc-genome-glossary-cancer`, `moonc-clinvar`, `moonc-cosmic`, `moonc-gdc`, `moonc-cbioportal`, `moonc-oncokb`) were URL-checked on 2027-01-01 and recorded as `url-checked-not-imported`. Zero third-party prose, figures, homework problems, code, or datasets were copied, adapted, or imported. The MIT OCW HST.161 syllabus is used as a scope comparator only; it is not reproduced and does not imply endorsement or equivalence.

## Prerequisite alignment

Builds on `molecular-biology` (DNA replication, transcription, and regulation), `genetics` (inheritance, somatic variation, and genome structure), `cell-biology` (cell cycle, signaling, and apoptosis), and `biochemistry` (protein structure, enzyme kinetics, and metabolism), with recommended support from `immunology` and `statistics`.
