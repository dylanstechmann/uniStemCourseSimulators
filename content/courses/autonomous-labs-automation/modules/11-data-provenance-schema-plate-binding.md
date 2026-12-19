# Automated Data Provenance, Schema Validation, Barcode Binding & Missing-Channel Preservation

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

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

## First-Principles Derivation

### Cryptographic Hash-Chain and Merkle Plate-to-Sample Provenance Binding

Let $H: \{0, 1\}^* \to \{0, 1\}^b$ denote a collision-resistant cryptographic hash function ($b = 256$ bits for SHA-256). For a $W$-well microplate ($W \in \{96, 384\}$), encode each well record $i \in \{1, \dots, W\}$ into a canonical byte string $m_i$ binding `(run_id, plate_barcode, well_id, reagent_lot, raw_channels, evidence_status)` with fixed field ordering and explicit blank encoding for unrecorded channels.

To bind individual wells compactly to a plate while preventing second-preimage structural ambiguity, hash each leaf with a domain-separation byte `0x00` and recursively combine adjacent pairs into internal nodes with domain byte `0x01` to form a binary **Merkle tree** culminating in the plate root digest $R_{\text{plate}}$:

$$h_i^{(0)} = H(\texttt{0x00} \parallel m_i), \qquad h_j^{(\ell+1)} = H\!\left(\texttt{0x01} \parallel h_{2j}^{(\ell)} \parallel h_{2j+1}^{(\ell)}\right), \qquad R_{\text{plate}} = h_0^{(D)}$$

where tree depth is $D = \lceil \log_2 W \rceil$ ($D = 7$ for 96-well plates, $D = 9$ for 384-well plates). Across sequential campaign steps $t = 1, 2, \dots, T$, link every plate root, protocol manifest digest $h_{\text{proto},t}$, and prior chain state $C_{t-1}$ into an append-only **hash chain**:

$$C_t = H\!\left(C_{t-1} \parallel R_{\text{plate},t} \parallel h_{\text{proto},t} \parallel \tau_t\right)$$

Two quantitative guarantees follow immediately:
1. **Collision resistance via the birthday bound:** Modeling $H$ as a random oracle over $2^b$ outputs, the probability that any two distinct records among $N$ archived observations collide is bounded by:
   $$P_{\text{coll}}(N) \approx 1 - \exp\!\left(-\frac{N(N - 1)}{2^{b+1}}\right) \approx \frac{N^2}{2^{b+1}}$$
   For SHA-256 ($2^{257} \approx 2.3 \times 10^{77}$) and $N = 10^9$ well records, $P_{\text{coll}} \approx 4.3 \times 10^{-60}$—effectively zero across physical timescales.
2. **Logarithmic single-well audit verification:** Proving that a single outlier well $m_i$ belongs unaltered to campaign root $C_t$ requires transmitting only $D = \lceil \log_2 W \rceil$ sibling digests ($7$ hashes for 96 wells, $9$ for 384 wells) rather than rehashing the entire multi-gigabyte archive.

### Relational Foreign-Key Invariants and Exact Zero-Imputation Bias Proof

At the database schema level, prevent silent plate swaps and orphaned reads by enforcing a composite primary key $K = (\text{run\_id}, \text{plate\_barcode}, \text{well\_id})$ and a **bijective foreign-key invariant** between the planned deck manifest table $\mathcal{M}_{\text{plan}}$ and the acquired measurement table $\mathcal{M}_{\text{obs}}$:

$$\pi_{\text{FK}}: \mathcal{M}_{\text{obs}}[K] \xrightarrow{\;\sim\;} \mathcal{M}_{\text{plan}}[K]$$

Injectivity rejects duplicate writes onto the same `(plate_barcode, well_id)` coordinate; surjectivity flags missing or swapped plate barcodes immediately rather than silently dropping rows or joining by fragile row-index order.

Now derive the exact analytical statistical damage caused when an ETL script violates missing-channel preservation by imputing $0.0$ for $k$ unrecorded blank channels alongside $n$ valid replicate measurements $\{x_1, \dots, x_n\}$ having true sample mean $\bar{x}_n = \frac{1}{n}\sum_{i=1}^n x_i > 0$ and unbiased sample variance $s_n^2 = \frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x}_n)^2$. Letting $N = n + k$ and missing fraction $f_0 = k / (n + k)$, the corrupted mean collapses linearly:

$$\bar{x}_{\text{imp}} = \frac{1}{n + k}\left(\sum_{i=1}^{n} x_i + k \cdot 0\right) = \frac{n}{n + k}\,\bar{x}_n = (1 - f_0)\,\bar{x}_n$$

To derive the exact corrupted sample variance $s_{\text{imp}}^2$, expand the corrupted sum of squared deviations around $\bar{x}_{\text{imp}}$ by adding and subtracting $\bar{x}_n$ inside the first sum (parallel-axis / Huygens–Steiner theorem; the cross-term vanishes because $\sum_{i=1}^n (x_i - \bar{x}_n) = 0$):

$$\sum_{i=1}^{n} (x_i - \bar{x}_{\text{imp}})^2 + k(0 - \bar{x}_{\text{imp}})^2 = \sum_{i=1}^{n} (x_i - \bar{x}_n)^2 + n(\bar{x}_n - \bar{x}_{\text{imp}})^2 + k\,\bar{x}_{\text{imp}}^2$$

Substituting $\bar{x}_n - \bar{x}_{\text{imp}} = \frac{k}{n + k}\bar{x}_n$ and $\bar{x}_{\text{imp}} = \frac{n}{n + k}\bar{x}_n$ simplifies the bias terms algebraically:

$$n\left(\frac{k}{n + k}\right)^2 \bar{x}_n^2 + k\left(\frac{n}{n + k}\right)^2 \bar{x}_n^2 = \frac{n k (k + n)}{(n + k)^2}\,\bar{x}_n^2 = \frac{n k}{n + k}\,\bar{x}_n^2$$

Dividing by $N - 1 = n + k - 1$ gives the exact closed-form zero-imputed variance and corrupted coefficient of variation:

$$s_{\text{imp}}^2 = \frac{(n - 1)\,s_n^2 + \frac{n k}{n + k}\,\bar{x}_n^2}{n + k - 1}, \qquad \text{CV}_{\text{imp}}\% = \frac{s_{\text{imp}}}{\bar{x}_{\text{imp}}} \times 100\%$$

Setting $s_n \to 0$ isolates an **irreducible zero-imputation CV floor** that depends purely on $(n, k)$ and holds even for a perfectly noiseless pipette:

$$\text{CV}_{\text{imp}}\% \ge \frac{\sqrt{\frac{n k}{(n + k)(n + k - 1)}}\,\bar{x}_n}{\frac{n}{n + k}\,\bar{x}_n} \times 100\% = \sqrt{\frac{k(n + k)}{n(n + k - 1)}} \times 100\%$$

For $n = 4$ valid wells and just $k = 1$ zero-imputed blank, $\sqrt{5 / 16} \times 100\% = 55.90\%$—explaining mathematically why a single zero-imputed cell inflates sub-$1\%$ pipetting CV by over two orders of magnitude while simultaneously fooling a closed-loop Bayesian optimizer into abandoning an optimal region!

## 3. Correlated Scenario Rows & Experimental Unit Integrity

Tabular traces from one workcell run frequently vary multiple parameters simultaneously or repeat technical channels from the same tip, plate, or reagent batch. Treating $m$ technical reads from one dispensed column as $m$ independent replicates commits **pseudoreplication**, shrinking reported standard error artificially by $\sqrt{m}$ without adding true independent experimental units.

## Quantitative Scaling & Regime Comparison

| Provenance / Schema Architecture | Tamper Detection | Single-Well Verification Cost | Sample-Swap Defense | Missing-Channel Bias Risk |
| --- | --- | --- | --- | --- |
| Flat unhashed CSV + row-index join | None | Full manual inspection | None (silent row shift) | High if parser fills blanks with `0` |
| File-level SHA-256 manifest | Whole-file integrity | Rehash entire plate file ($O(W)$) | Partial (file-level only) | Depends on downstream ETL |
| Per-well Merkle tree + hash chain | Tamper-evident history | $O(\log_2 W)$ sibling hashes | Strong cryptographic binding | Low when `evidence_status` hashed |
| Strict composite FK bijection + null guard | Schema-level invariants | $O(1)$ indexed key lookup | Rejects orphan/duplicate keys | Zero imputation blocked by schema |
| Silent zero-imputation ETL | Masked by post-hoc overwrite | Corrupts summary aggregates | Obscures missing reads | Severe ($\text{CV} \ge \sqrt{\frac{k(n+k)}{n(n+k-1)}}$) |

## 4. Worked Numerical Example: Synthetic Provenance & Missing-Channel Audit `SynthProv-11`

Consider a synthetic 5-well gravimetric check where Wells A1–A4 record $[49.8,\ 50.1,\ 50.3,\ 49.8]\ \mu\text{L}$ and Well A5 has `gravimetric_delta_mg = ""` (`evidence_status = "gravimetric-optical-unrecorded"`).

1. **Correct missing-preserving statistics ($n = 4$ valid wells):**
   - Mean: $\bar{V} = (49.8 + 50.1 + 50.3 + 49.8) / 4 = 200.0 / 4 = 50.00\ \mu\text{L}$.
   - Sample variance: $s^2 = [(-0.2)^2 + (0.1)^2 + (0.3)^2 + (-0.2)^2] / 3 = (0.04 + 0.01 + 0.09 + 0.04) / 3 = 0.0600\ \mu\text{L}^2$.
   - Sample SD and CV%: $s = \sqrt{0.0600} = 0.2449\ \mu\text{L}$, $\text{CV}\% = (0.2449 / 50.00) \times 100\% = 0.490\%$.
2. **Corrupted zero-imputed statistics ($n = 4, k = 1, N = 5$):**
   - Mean collapses to $(4/5)(50.00) = 40.00\ \mu\text{L}$.
   - By the closed-form variance formula: $s_{\text{imp}}^2 = \frac{3(0.0600) + (4/5)(2500.0)}{4} = \frac{0.18 + 2000.0}{4} = 500.045\ \mu\text{L}^2 \implies s_{\text{imp}} = 22.36\ \mu\text{L}$, inflating CV% to $55.90\%$—matching the theoretical zero-imputation floor $\sqrt{5/16} = 55.90\%$ to four significant digits!

## Model Breakdown & Hardware Confounders

Cryptographic hashes and relational schemas verify digital integrity *after* sensor digitization, leaving four physical-to-digital boundary confounders exposed:
- **180-degree plate rotation inversion:** Standard 96-/384-well SBS skirts have symmetric outer dimensions; if a barcode sits on an end-face and the robotic gripper rotates a plate $180^\circ$ without checking the asymmetric A1 corner chamfer, Well A1 maps physically onto H12 while passing every barcode-to-schema check!
- **Locale and floating-point serialization drift:** Exporting CSV numbers with inconsistent decimal separators, trailing zeros, or platform-specific float rounding changes SHA-256 hashes across identical measurements unless canonical integer/fixed-format JSON serialization is enforced.
- **Unsynchronized instrument host clocks:** Multi-PC workcells without NTP/PTP synchronization record skewed UTC timestamps, scrambling causal ordering across hash chains when merging pressure logs with optical plate reads.
- **Legacy spreadsheet and SQL type coercion:** Opening raw CSVs in spreadsheet editors or naive SQL loaders silently converts empty strings `""` to `0`, strips leading zeros from barcodes, or reformats well IDs (`DEC1`, `MAR2`) as dates.

Technical provenance hashing, Merkle proofs, and schema invariants above verify abstract data-integrity models strictly within this unreviewed, formative course; they do not constitute 21 CFR Part 11, GLP, GMP, or clinical electronic-record compliance.
