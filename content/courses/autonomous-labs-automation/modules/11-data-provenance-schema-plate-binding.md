# Automated Data Provenance, Schema Validation, Barcode Binding & Missing-Channel Preservation

High-throughput automation accelerates error propagation just as easily as data collection: one swapped microplate barcode or one silent zero-imputation script can invalidate an entire campaign of closed-loop surrogate fits. Rigorous automated data pipelines enforce cryptographic content hashing, strict bijection between physical plate barcodes and well-map schemas, and explicit null/blank preservation for unrecorded sensor channels.

## 1. Content-Addressed Provenance & Append-Only Audit Trails

Reproducible autonomous campaigns link every measurement table back to its exact protocol manifest, reagent lot ledger, and software commit using cryptographic SHA-256 digests. If a plate-reader CSV of bytes $B$ is recorded with digest $h = \text{SHA-256}(B)$, any single-character post-hoc edit changes $h$ completely, alerting downstream validation checks.

Each run record should capture a deterministic provenance tuple:
- `run_id` and UTC ISO-8601 timestamp
- `protocol_manifest_sha256` (exact liquid-handling parameters)
- `plate_barcode` and `deck_slot_id`
- `data_status` (`synthetic-original` in this course) and `evidence_status`

## 2. Barcode-to-Well-Map Bijection & Schema Checks

Before merging inline gravimetric checks or plate-reader outputs into a Bayesian optimizer, a deterministic schema validator checks:
1. **Unique barcode binding:** Every scanned `plate_barcode` maps 1-to-1 to a single expected plate layout (96 wells A1–H12 or 384 wells A1–P24) with zero duplicate `(plate_barcode, well_id)` keys.
2. **Type and finite-value constraints:** Numeric channels are finite IEEE-754 floats (rejecting `NaN`, `Inf`, or text strings inside numeric columns) and fall within declared physical domain bounds unless flagged.
3. **Control-well presence:** Every plate contains its designated blank/negative/positive reference wells at the exact expected coordinates before computing normalized responses.

## 3. Missing-Channel Preservation vs. Zero-Imputation Bias

In multi-channel synthetic datasets, an unrecorded sensor channel (such as a skipped gravimetric balance reading or a darkened optical well) **must remain blank (`""` or `null`)** and carry an explicit status label (e.g., `gravimetric-optical-unrecorded`), never `0` or `0.0`. Substituting zero for a missing reading injects severe bias into every downstream calculation:

Suppose four valid replicate wells yield volumes $V = [99.4,\ 100.2,\ 99.8,\ 100.6]\ \mu\text{L}$, giving true sample mean $\bar{V} = 100.00\ \mu\text{L}$ and sample standard deviation $s = 0.5164\ \mu\text{L}$ ($\text{CV} = 0.516\%$). If a fifth unrecorded well is silently imputed as $0.0\ \mu\text{L}$:
- The corrupted 5-value mean drops to $\bar{V}_{\text{bad}} = 400.0 / 5 = 80.00\ \mu\text{L}$ ($-20\%$ bias).
- The corrupted sample standard deviation explodes to:
  $$s_{\text{bad}} = \sqrt{\frac{(19.4)^2 + (20.2)^2 + (19.8)^2 + (20.6)^2 + (-80.0)^2}{4}} = \sqrt{\frac{8000.80}{4}} = 44.72\ \mu\text{L}$$
- Apparent $\text{CV}\%$ jumps from $0.516\%$ to $55.9\%$—more than a $100\times$ distortion—while simultaneously fooling an optimizer into treating that condition as catastrophically failed!

## 4. Correlated Scenario Rows & Experimental Unit Integrity

Tabular traces from one workcell run frequently vary multiple parameters simultaneously or repeat technical channels from the same tip, plate, or reagent batch. Treating $m$ technical reads from one dispensed column as $m$ independent replicates commits **pseudoreplication**, shrinking reported standard error artificially by $\sqrt{m}$ without adding true independent experimental units.

## 5. Worked Numerical Example: Synthetic Provenance & Missing-Channel Audit `SynthProv-11`

Consider a synthetic 5-well gravimetric check where Wells A1–A4 record $[49.8,\ 50.1,\ 50.3,\ 49.8]\ \mu\text{L}$ and Well A5 has `gravimetric_delta_mg = ""` (`evidence_status = "gravimetric-optical-unrecorded"`).

1. **Correct missing-preserving statistics ($n = 4$ valid wells):**
   - Mean: $\bar{V} = (49.8 + 50.1 + 50.3 + 49.8) / 4 = 200.0 / 4 = 50.00\ \mu\text{L}$.
   - Sample variance: $s^2 = [(-0.2)^2 + (0.1)^2 + (0.3)^2 + (-0.2)^2] / 3 = (0.04 + 0.01 + 0.09 + 0.04) / 3 = 0.0600\ \mu\text{L}^2$.
   - Sample SD and CV%: $s = \sqrt{0.0600} = 0.2449\ \mu\text{L}$, $\text{CV}\% = (0.2449 / 50.00) \times 100\% = 0.490\%$.
2. **Corrupted zero-imputed statistics ($n = 5$):**
   - Mean collapses to $200.0 / 5 = 40.00\ \mu\text{L}$.
   - Variance becomes $[(9.8)^2 + (10.1)^2 + (10.3)^2 + (9.8)^2 + (-40.0)^2] / 4 = 2000.18 / 4 = 500.045\ \mu\text{L}^2 \implies s = 22.36\ \mu\text{L}$, inflating CV% to $55.90\%$.

## 6. Model Boundaries

Technical provenance hashing and schema checks verify structural integrity of digital records within this synthetic course model; they do not constitute 21 CFR Part 11, GLP, or GMP regulatory electronic-record compliance.
