# Virtual Lab: Synthetic Footing Bearing, Concrete Beam Capacity, and Site Runoff Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every pad identifier, load, footing dimension, beam section, rainfall rate, and runoff flow in [structural-site-traces.csv](/api/v1/courses/construction-engineering/resources/labs/structural-site-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is a field boring log, structural inspection record, PE calculation, or municipal drainage submittal.

## 1. Experimental Question and Learning Objectives

Civil site characterization integrates geotechnical foundation bearing checks, structural member flexural capacity verification, and surface-water runoff balancing across shared facility pads. When six synthetic pad records (`CE01` through `CE06`) combine footing geometry, beam cross-section parameters, and catchment rainfall data, how do we verify whether reported edge pressures match planar eccentricity equilibrium, compute Whitney nominal flexural strength, and handle missing hydrological channels without corrupting site averages?

By completing this virtual lab, you will:
1. Recompute footing eccentricity $e = M / P$, kern compliance ($e \le B/6$), and peak contact pressure $q_{\max}$ from applied vertical load and moment, flagging unmodeled demand–reporting discrepancies.
2. Compute Whitney rectangular stress-block depth $a$ and nominal flexural capacity $M_n$ across varying concrete grades and steel areas while checking tension-steel ductility.
3. Evaluate Rational peak storm discharge $Q_p = C i A / 360$ while preserving unrecorded catchment channels (`CE05`) as unknown rather than substituting zero.

## 2. Dataset and Data Dictionary

Download [structural-site-traces.csv](/api/v1/courses/construction-engineering/resources/labs/structural-site-traces.csv) and work on a preserved copy. Confirm there are **6** unique rows (`CE01`–`CE06`) grouped into two correlated sweep families (`footing-sweep` for `CE01`–`CE03` and `beam-hydrology-sweep` for `CE04`–`CE06`; rows within a sweep share facility model assumptions and are not independent statistical field replicates):

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_station` | string | Synthetic record and pad identifiers (`Fictional-Pad-A1`–`F6`) |
| `run_family`, `data_status` | string | Sweep family and `synthetic-original` provenance marker |
| `footing_width_b_m` | $\text{m}$ | Square footing width $B = L$ |
| `applied_load_p_kn`, `applied_moment_m_kn_m` | $\text{kN}$, $\text{kN}\cdot\text{m}$ | Concentric vertical load $P$ and uniaxial overturning moment $M$ |
| `bearing_q_ult_kpa`, `reported_qmax_kpa` | $\text{kPa}$ | Synthetic ultimate bearing $q_{\text{ult}}$ and reported peak edge pressure |
| `beam_b_mm`, `beam_d_mm`, `steel_area_as_mm2` | $\text{mm}$, $\text{mm}$, $\text{mm}^2$ | Rectangular reinforced concrete beam dimensions and tension steel area $A_s$ |
| `concrete_fc_mpa`, `steel_fy_mpa` | $\text{MPa}$ | Concrete cylinder strength $f'_c$ and steel yield strength $f_y$ |
| `catchment_area_ha`, `rainfall_i_mm_h` | $\text{ha}$, $\text{mm/h}$ | Subcatchment area $A$ and uniform storm intensity $i$ |
| `runoff_coeff_c`, `measured_peak_q_m3_s` | –, $\text{m}^3/\text{s}$ | Rational coefficient $C$ and peak discharge $Q_p$ (blank in `CE05` means unrecorded) |
| `evidence_status` | string | `complete`, `capacity-demand-mismatch`, or `hydrology-channel-unrecorded` |

## 3. Governing Equations

1. **Square-footing eccentricity and peak pressure (for $e \le B/6$):**
   $$e = \frac{M}{P}, \qquad q_{\max} = \frac{P}{B^2}\left(1 + \frac{6e}{B}\right) \quad [\text{kPa}], \qquad \text{FS}_{\text{bear}} = \frac{q_{\text{ult}}}{q_{\max}}.$$
2. **Whitney nominal flexural capacity (yielding steel assumed):**
   $$a = \frac{A_s f_y}{0.85 f'_c b} \quad [\text{mm}], \qquad M_n = A_s f_y \left(d - \frac{a}{2}\right) \times 10^{-6} \quad [\text{kN}\cdot\text{m}].$$
3. **Rational peak runoff discharge (when $C$ is recorded):**
   $$Q_p = \frac{C \cdot i_{\text{mm/h}} \cdot A_{\text{ha}}}{360} \quad [\text{m}^3/\text{s}].$$

## 4. Worked Reconciliation of Record `CE01`

For `CE01` (`Fictional-Pad-A1`, `footing-sweep`):
- **Footing eccentricity & bearing:** $B = 2.0\text{ m}$, $P = 320.0\text{ kN}$, $M = 32.0\text{ kN}\cdot\text{m}$ gives $e = 32.0 / 320.0 = 0.100\text{ m} \le B/6 = 0.333\text{ m}$. Thus $q_{\max} = \frac{320.0}{4.0}\left(1 + \frac{6(0.100)}{2.0}\right) = 80.0(1.30) = 104.0\text{ kPa}$, matching `reported_qmax_kpa = 104.0` exactly and giving $\text{FS}_{\text{bear}} = 420.0 / 104.0 = 4.038$.
- **Beam flexure:** $b = 300\text{ mm}$, $d = 500\text{ mm}$, $A_s = 1200\text{ mm}^2$, $f'_c = 30.0\text{ MPa}$, $f_y = 420.0\text{ MPa}$ yield $a = \frac{1200 \times 420}{0.85 \times 30 \times 300} = 65.88\text{ mm}$ and $M_n = 1200 \times 420 (500 - 32.94) \times 10^{-6} = 235.4\text{ kN}\cdot\text{m}$.
- **Site runoff:** $Q_p = \frac{0.70 \times 60.0 \times 1.80}{360} = 0.210\text{ m}^3/\text{s}$, matching `measured_peak_q_m3_s = 0.210`.

## 5. Analysis Sequence and Self-Check

1. Recompute $e$, $q_{\max}$, and $\text{FS}_{\text{bear}}$ for all six rows (`CE01`–`CE06`). Explain why `CE04` flags `capacity-demand-mismatch`: planar uniaxial equilibrium gives $q_{\max} = 120.0\text{ kPa}$, whereas `reported_qmax_kpa` is $195.0\text{ kPa}$ ($+75\text{ kPa}$ excess), signaling either unrecorded biaxial moment, load-ledger error, or soil lift-off not captured by the uniaxial input columns.
2. Recompute $a$ and $M_n$ for all six beams and verify that every beam remains under-reinforced.
3. Recompute $Q_p$ for `CE01`–`CE04` and `CE06`, and keep `CE05` explicitly marked as unrecorded (`hydrology-channel-unrecorded`)—blank entries mean missing data, never $C = 0$ or $Q_p = 0$.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic footing bearing, beam capacity, and site runoff`).

## 6. Limits and Provenance

All traces are deterministic synthetic calculations with zero field variability, idealized rigid footings, and uniform Rational storm intensity. This virtual lab supplies no geotechnical exploration standard, structural PE stamp, or stormwater permit. Original text and CSV dataset: CC BY 4.0, AI-assisted authoring.
