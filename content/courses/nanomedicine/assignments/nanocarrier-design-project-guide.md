# Optional Nanocarrier Design Project Guide: Multi-Constraint Screening of Synthetic Candidates

**Status:** open, optional, and ungraded (`0.1.0`). Five private milestone self-checks in the **Case studio** (`nanomedicine:project-m1-*` through `nanomedicine:project-m5-*`) save responses locally and are never submitted, scored, or graded. Nothing in this guide constitutes clinical dosing, human trial planning, regulatory approval, or manufacturing qualification.
**Data:** [nanocarrier-candidates.csv](nanocarrier-candidates.csv).

## Learning objectives

1. Compute PEG anchor spacing D, brush ratio D/R_F, endosomal escape yield Y_esc, and serial cytosolic delivery yield Y_net for synthetic nanocarrier candidates.
2. Apply non-compensatory hard screening constraints separately to distinguish rehearsal candidates (`NR-01`, `NR-02`) from project candidates (`NP-A`, `NP-B`, `NP-C`).
3. Document binding failure constraints, sensitivity, and missing experimental evidence across five private Case studio milestones.

## Rehearsal candidates (`NR-01`, `NR-02`) vs Project candidates (`NP-A`, `NP-B`, `NP-C`)

The CSV file [nanocarrier-candidates.csv](nanocarrier-candidates.csv) holds two rehearsal rows (`role = rehearsal`) and three project rows (`role = project`). The rehearsal and project use **different** threshold rules so that rehearsal answers never duplicate project answers:

- **Rehearsal screening rules (`NR-01`, `NR-02`):** `radius_nm <= 60.0`, `D/R_F <= 0.70`, `|zeta_mv| >= 15.0`, `dl_ratio >= 0.12`, `Y_esc >= 0.20`, and `Y_net >= 0.030`.
- **Project screening rules (`NP-A`, `NP-B`, `NP-C`):** `radius_nm <= 55.0`, `D/R_F <= 0.65`, `|zeta_mv| >= 15.0`, `dl_ratio >= 0.14`, `Y_esc >= 0.22`, and `Y_net >= 0.040`.

For every candidate, anchor spacing is D = (peg_sigma_nm2)^(−1/2), brush ratio is D / flory_rf_nm, endosomal escape yield is Y_esc = k_escape_h_inv / (k_escape_h_inv + k_deg_h_inv), and net cytosolic delivery efficiency is:

Y_net = (1 − f_burst) × f_circ × f_extr × f_exposed × Y_esc.

## Worked rehearsal preview (separate numerical illustration)

Consider a separate synthetic benchmark carrier `NB-00` (not in the CSV) with `radius_nm = 50.0`, `peg_sigma_nm2 = 0.25`, `flory_rf_nm = 4.0`, `zeta_mv = -18.0`, `dl_ratio = 0.16`, `k_escape_h_inv = 0.20`, `k_deg_h_inv = 0.80`, `f_burst = 0.10`, `f_exposed = 0.75`, `f_circ = 0.50`, and `f_extr = 0.50`.
1. **Brush ratio:** D = (0.25)^(−1/2) = 2.000 nm, so D/R_F = 2.000 / 4.0 = 0.500 (well inside the polymer-brush regime).
2. **Escape yield:** Y_esc = 0.20 / (0.20 + 0.80) = 0.200 (20.0%).
3. **Net yield:** Y_net = (1 − 0.10) × 0.50 × 0.50 × 0.75 × 0.200 = 0.90 × 0.25 × 0.75 × 0.200 = 0.03375 (3.38%).

## Project tasks and Case studio milestones (Week 13)

First complete the **Rehearsal practice** set in the Practice gradebook (`NR-01`, `NR-02`), then work through `NP-A`, `NP-B`, and `NP-C` across the five Case studio milestones:

| Milestone | Task | Where to check yourself |
| --- | --- | --- |
| Rehearsal | Recompute `NR-01` and `NR-02` metrics and identify `NR-01`'s escape failure vs `NR-02`'s pass | **Practice gradebook**: Nanocarrier project rehearsal |
| M1 (`:project-m1-scaling-stability`) | Verify radius, Renkin–Pappenheimer hindrance trend, and `|zeta_mv|` colloidal margin for `NP-A`, `NP-B`, `NP-C` | Case studio: project milestone 1 |
| M2 (`:project-m2-stealth-corona`) | Compute `D = sigma^(-1/2)` and `D/R_F` for `NP-A`, `NP-B`, `NP-C`; flag `NP-A`'s mushroom transition failure | Case studio: project milestone 2 |
| M3 (`:project-m3-transport-avidity`) | Audit `NP-C`'s oversized radius (72 nm) vs ECM penetration collapse (`f_extr = 0.25`) despite highest `dl_ratio` | Case studio: project milestone 3 |
| M4 (`:project-m4-escape-release`) | Compute `Y_esc` and `Y_net` for `NP-A`, `NP-B`, `NP-C`; build the hard-constraint pass/fail matrix | Case studio: project milestone 4 |
| M5 (`:project-m5-evidence-audit`) | Document missing experimental kinetics, protein-corona uncertainty, and non-clinical scope boundaries | Case studio: project milestone 5 |

## Common mistakes

- Using `NR-01` / `NR-02` rehearsal thresholds on `NP-A` / `NP-B` / `NP-C` project candidates.
- Computing D = 1 / sigma instead of sigma^(−1/2).
- Letting `NP-C`'s high drug-to-lipid ratio (0.22) override its failed radius (72 nm) and low `Y_net`.
- Interpreting a passing synthetic candidate as cleared for animal testing, human dosing, or GMP scale-up.

## Comparator link

Compare structured engineering design milestones with [MIT OCW 20.380J](https://ocw.mit.edu/courses/20-380j-biological-engineering-design-spring-2010/pages/syllabus/).
