# Virtual Lab 1: Nanoparticle DLS, Zeta Potential & Encapsulation Mass-Balance Metrology

**Activity type:** synthetic-data analysis with public, ungraded formative checks and CSV summary upload.
**Course package:** Nanomedicine & Targeted Drug Delivery (`0.1.0`). **Data status:** every value in `nanoparticle-metrology.csv` is `synthetic-original`. Nothing here is an experimental measurement, instrument calibration procedure, or GMP batch-release specification.
**Dataset:** [nanoparticle-metrology.csv](nanoparticle-metrology.csv).

## Experimental question

Five synthetic nanocarrier batches (`nm-b01` through `nm-b05`), each measured in triplicate (`replicate` 1 to 3), were logged for hydrodynamic diameter (`d_h_nm`), number-weighted diameter (`d_number_nm`), polydispersity index (`pdi`), zeta potential (`zeta_mv`), feed drug mass (`feed_drug_mg`), encapsulated drug mass (`encap_drug_mg`), unencapsulated filtrate drug mass (`free_drug_mg`), and carrier lipid mass (`lipid_mg`). You must:
1. Reconcile triplicate means for the four fully validated/interpretable metrology rows (`nm-b01` through `nm-b04`) and upload the summary CSV.
2. Compute Encapsulation Efficiency (`EE`), Drug-to-Lipid ratio (`D/L`), and Mass-Balance Recovery (`MBR`) per batch.
3. Diagnose why `nm-b04` shows a large divergence between `d_h_nm` and `d_number_nm`, and audit `nm-b05` without coercing its blank `zeta_mv` field to zero.

## Learning objectives

1. Aggregate replicate synthetic DLS, zeta, and drug mass measurements while preserving missing or unvalidated records.
2. Recompute batch Encapsulation Efficiency, Drug-to-Lipid ratio, and Mass-Balance Recovery closure from raw mass columns.
3. Separate Rayleigh intensity-skewed aggregation (`nm-b04`) and unrecovered mass deficits (`nm-b05`) from acceptable monodisperse carrier metrics.

## Data dictionary

| Column | Meaning and bounded scope |
| --- | --- |
| `batch_id` | Synthetic batch identifier (`nm-b01` to `nm-b05`) |
| `replicate` | Synthetic measurement replicate index (1, 2, or 3) |
| `d_h_nm` | Intensity-weighted z-average hydrodynamic diameter (nm) |
| `d_number_nm` | Number-weighted diameter estimate (nm) |
| `pdi` | Cumulant polydispersity index (dimensionless) |
| `zeta_mv` | Apparent zeta potential (mV); blank means probe unvalidated/unknown |
| `feed_drug_mg` | Initial synthetic drug mass added (mg) |
| `encap_drug_mg` | Drug mass retained in carrier fraction (mg) |
| `free_drug_mg` | Unencapsulated drug mass recovered in filtrate (mg) |
| `lipid_mg` | Total carrier lipid mass (mg) |
| `data_status`, `evidence_status` | Provenance (`synthetic-original`) and validation flag |

## Work sequence

Open **Practice gradebook** and select **Virtual lab 1: nanoparticle metrology (ungraded practice)**.

1. **Summary table upload (`nm-b01` to `nm-b04`).** Compute the replicate count (`replicates = 3`) and arithmetic means for `d_h_nm`, `pdi`, `zeta_mv`, and `encap_drug_mg` across `nm-b01`, `nm-b02`, `nm-b03`, and `nm-b04`. Upload a CSV with key column `batch_id` and columns `batch_id,replicates,d_h_nm,pdi,zeta_mv,encap_drug_mg`. Keep `nm-b05` out of the numeric `zeta_mv` summary because its zeta probe is unvalidated!
2. **Stoichiometry & mass-balance closure.** For each batch, compute `EE = (mean encap_drug_mg / feed_drug_mg) × 100%`, `D/L = mean encap_drug_mg / mean lipid_mg`, and `MBR = (mean encap_drug_mg + mean free_drug_mg) / feed_drug_mg × 100%`.
3. **Worked verification check (`nm-b01`).** In `nm-b01`, the three `d_h_nm` replicates (98.4, 100.2, 101.4 nm) average to 100.0 nm, `pdi` averages to 0.080, `zeta_mv` averages to −19.0 mV, `encap_drug_mg` averages to 7.80 mg, `free_drug_mg` averages to 2.00 mg, and `lipid_mg` is 40.00 mg. Therefore `EE = 7.80 / 10.00 × 100% = 78.0%`, `D/L = 7.80 / 40.00 = 0.195`, and `MBR = (7.80 + 2.00) / 10.00 × 100% = 98.0%` (2.0% minor handling loss).
4. **Anomaly diagnosis (`nm-b04` vs `nm-b05`).** Compare `nm-b04` (`d_h_nm = 260.0 nm`, `d_number_nm = 84.0 nm`, `pdi = 0.420`) against `nm-b05` (`d_h_nm = 112.0 nm`, `pdi = 0.150`, blank `zeta_mv`, `encap_drug_mg = 4.50 mg`, `free_drug_mg = 2.50 mg` from `10.00 mg` feed). Explain why `nm-b04` reflects Rayleigh $d^6$ aggregate skew while `nm-b05` exhibits a 30.0% mass-balance deficit plus an unvalidated zeta record.

## Common mistakes

- Averaging across batches instead of computing means within each `batch_id`.
- Replacing blank `zeta_mv` cells in `nm-b05` with `0.0 mV`.
- Reporting `EE = 45.0%` for `nm-b05` without noting the 3.00 mg (30.0%) unrecovered mass gap.
- Ignoring the >3× ratio between `d_h_nm` (260 nm) and `d_number_nm` (84 nm) in `nm-b04`.

## Comparator link

Compare characterization concepts with [MIT OCW 2.674](https://ocw.mit.edu/courses/2-674-micro-nano-engineering-laboratory-spring-2016/).
