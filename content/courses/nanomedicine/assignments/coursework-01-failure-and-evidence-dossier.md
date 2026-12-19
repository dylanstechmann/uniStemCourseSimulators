# Assignment 1: Cumulative Failure & Evidence Audit Dossier (Open, Ungraded)

**Status:** optional, ungraded Week 14 integrative coursework (`nanomedicine-15`). Complete the six public checkpoints in **Practice gradebook** (`nanomedicine-15-practice`) and the zero-point integrative self-check (`nanomedicine:case`) in **Case studio**. All scenarios are synthetic; no clinical, regulatory, or GMP release claim is made.

## Learning objectives

1. Reconcile a multi-stage synthetic nanocarrier failure dossier spanning DLS/mass-balance metrology, Vroman corona masking, Renkin–Pappenheimer hindrance, and two-compartment AUC.
2. Identify fabricated, missing, or misapplied evidence (such as zero-filled zeta records, buffer-only corona assumptions, or invalid Higuchi extrapolation).
3. Formulate bounded, falsifiable diagnostic checks without crossing into clinical dosing, regulatory strategy, or manufacturing protocols.

## Synthetic dossier scenario: Lot `NM-FAIL-09`

An internal synthetic dossier reports that Lot `NM-FAIL-09` (nominal 90 nm PEGylated liposome carrying a small-molecule payload) achieved "strong targeting" in vitro yet failed completely in a synthetic two-compartment preclinical model. Audit the four flawed claims below using quantitative calculations from Weeks 1–14:

1. **Claim A (Metrology & Stoichiometry):** The dossier reports `m_feed = 20.0 mg`, `m_encap = 11.0 mg`, `m_free = 4.0 mg`, and `m_lipid = 55.0 mg`, claiming `EE = 55.0%` proves clean loading, while replacing an unreadable zeta potential cell with `0.0 mV` because the buffer appeared clear.
   - *Audit check:* `MBR = (11.0 + 4.0) / 20.0 × 100% = 75.0%`, leaving `5.0 mg` (25.0%) unaccounted for! Meanwhile `D/L = 11.0 / 55.0 = 0.200`, and an unreadable zeta cell must be flagged `unknown`, not coerced to `0.0 mV`.
2. **Claim B (Stealth & Corona):** PEG2k (`N = 45.45`, `a = 0.35 nm`, `R_F = 3.458 nm`) was grafted at `σ = 0.0625 chains/nm²`, and the dossier claims "full brush stealth" because ligands bound receptors cleanly in PBS buffer.
   - *Audit check:* Anchor spacing is `D = (0.0625)^(-1/2) = 4.00 nm > R_F = 3.458 nm` (`D/R_F = 1.157`), which is the **mushroom regime**, not a brush! Buffer binding ignores competitive Vroman corona masking (`f_exposed`).
3. **Claim C (Tissue Penetration & Release):** A sub-population of 240 nm aggregates (`R_h = 120 nm`) entered a synthetic ECM model of effective pore radius `r_p = 150 nm` (`λ = 0.80`), and the dossier fitted Higuchi kinetics out to `F = 0.92`.
   - *Audit check:* At `λ = 0.80`, Renkin–Pappenheimer gives `Φ = (1 − 0.80)² = 0.040`, and `D_eff/D_0 = 0.040 × (1 − 2.104(0.80) + 2.09(0.512) − 0.95(0.32768)) = 0.040 × 0.07558 = 0.00302` (0.30% of bulk diffusivity). Furthermore, Higuchi is invalid above `F = 0.60`.
4. **Claim D (Preclinical Exposure & Translation):** Plasma concentration followed `C_1(t) = 40.0 exp(−2.0 t) + 10.0 exp(−0.20 t)` µg/mL (`M_0 = 100 µg`, `V_1 = 2.0 mL`), and the dossier claims `AUC = 50.0 / 2.20 = 22.7 µg·h/mL` and proposes scaling directly to human clinical trial dosing.
   - *Audit check:* Correct `AUC_0→∞ = 40.0/2.0 + 10.0/0.20 = 20.0 + 50.0 = 70.0 µg·h/mL`, giving `CL = 100 / 70.0 = 1.429 mL/h`. Most critically, scaling synthetic preclinical curves directly to human dosing or clinical trials violates the strict non-clinical boundary of this course.

## Common mistakes

- Accepting `AUC = (A + B) / (α + β)` instead of integrating each exponential term separately.
- Allowing buffer-only binding to stand in for protein-corona-exposed targeting efficiency.
- Overlooking missing mass balance (`25%` unrecovered) or zero-coerced metrology cells.

## Comparator link

Compare integrative engineering failure analysis with [MIT OCW 20.380J](https://ocw.mit.edu/courses/20-380j-biological-engineering-design-spring-2010/pages/syllabus/).
