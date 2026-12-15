# Virtual Lab: Cache AMAT, DMA Bus Utilization, and Real-Time Schedulability Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every node identifier, cache miss rate, cycle count, bus rate, and response time in [embedded-timing-traces.csv](/api/v1/courses/computer-architecture-embedded-systems/resources/labs/embedded-timing-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is a silicon measurement, hardware certification record, or operational firmware recipe.

## 1. Experimental Question and Learning Objectives

Embedded firmware engineers reconcile telemetry across three coupled architectural layers: memory-hierarchy latency (L1/L2 caches and DRAM), framed peripheral bus traffic, and real-time worst-case response bounds. Given synthetic trace logs `TRACE01` through `TRACE06` in `embedded-timing-traces.csv`, how do we recompute metric AMAT from cycle counters, audit framed bus saturation, flag missing-telemetry records without inventing zeros, and diagnose deadline misses?

By completing this virtual lab, you will:
1. Recompute two-level cache $\text{AMAT}_{\text{cycles}}$ and $\text{AMAT}_{\text{ns}}$ across synthetic processor nodes while preserving unrecorded L2 telemetry blanks rather than imputing zero.
2. Compute framed peripheral bus wire rate, goodput efficiency, and utilization percentage $U_{\text{bus}}$ from sample rates and frame lengths.
3. Reconcile real-time response-time slack ($\text{deadline\_ms} - \text{rta\_worst\_ms}$) against bus saturation and explicitly recognize correlated synthetic rows as non-independent scenarios.

## 2. Dataset and Data Dictionary

Download [embedded-timing-traces.csv](/api/v1/courses/computer-architecture-embedded-systems/resources/labs/embedded-timing-traces.csv) and work on a preserved copy. Confirm there are **6** unique rows (`TRACE01` through `TRACE06`) and **16** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `trace_id`, `fictional_node` | string | Synthetic trace and node identifiers (`SynthNode-A1..F6`) |
| `data_status` | string | Must remain `synthetic-original` |
| `clk_mhz` | $\text{MHz}$ | Core clock frequency ($T_{\text{clk,ns}} = 1000 / f_{\text{MHz}}$) |
| `l1_hit_cycles`, `l1_miss_rate` | cycles, fraction | L1 hit latency and L1 miss rate ($\text{MR}_{\text{L1}}$) |
| `l2_hit_cycles`, `l2_local_miss_rate` | cycles, fraction | L2 hit latency and local L2 miss rate; blank in `TRACE05` means unrecorded |
| `mem_penalty_cycles` | cycles | DRAM miss penalty in core cycles; blank in `TRACE05` means unrecorded |
| `bus_rate_kbps`, `sample_rate_hz` | $\text{kbit/s}$, $\text{Hz}$ | Nominal bus link bit rate and periodic frame transmission rate |
| `payload_bits_per_frame`, `wire_bits_per_frame` | bits | Useful payload bits vs. total framed wire bits per packet |
| `rta_worst_ms`, `deadline_ms` | $\text{ms}$ | Exact worst-case response time and relative deadline |
| `evidence_status` | string | `complete`, `bus-saturation-deadline-miss`, or `l2-telemetry-unrecorded` |

## 3. Governing Equations and Unit Conversions

1. **Clock period and two-level AMAT:**
   $$T_{\text{clk,ns}} = \frac{1000}{\text{clk\_mhz}} \quad [\text{ns}],$$
   $$\text{AMAT}_{\text{cycles}} = C_{\text{L1}} + \text{MR}_{\text{L1}} \left(C_{\text{L2}} + \text{MR}_{\text{L2,local}} \cdot C_{\text{mem}}\right), \qquad \text{AMAT}_{\text{ns}} = \text{AMAT}_{\text{cycles}} \cdot T_{\text{clk,ns}}.$$
2. **Framed bus wire rate, goodput efficiency, and utilization:**
   $$R_{\text{wire,kbps}} = \frac{f_{\text{sample}} \cdot b_{\text{wire}}}{1000}, \qquad U_{\text{bus}} (\%) = 100 \cdot \frac{R_{\text{wire,kbps}}}{R_{\text{bus,kbps}}}, \qquad \eta_{\text{frame}} = \frac{b_{\text{payload}}}{b_{\text{wire}}}.$$
3. **Real-time deadline slack:**
   $$\text{Slack} = D - R_{\text{worst}} \quad [\text{ms}].$$
   Negative slack ($\text{Slack} < 0$) denotes a confirmed deadline miss.

## 4. Worked Reconciliation of Record `TRACE01`

For `TRACE01` (`SynthNode-A1`):
- **Clock period:** $T_{\text{clk,ns}} = 1000 / 100 = 10.00\text{ ns}$.
- **Two-level AMAT:** $\text{AMAT}_{\text{cycles}} = 1 + 0.05 \times (8 + 0.20 \times 100) = 1 + 0.05 \times 28 = 2.40\text{ cycles}$, giving $\text{AMAT}_{\text{ns}} = 2.40 \times 10.00 = 24.00\text{ ns}$.
- **Bus utilization and framing efficiency:** $R_{\text{wire}} = (4000 \times 100) / 1000 = 400.0\text{ kbit/s}$, so $U_{\text{bus}} = 100 \times (400.0 / 1000) = 40.0\%$, and goodput efficiency $\eta_{\text{frame}} = 64 / 100 = 0.640$.
- **Deadline slack:** $\text{Slack} = 5.00 - 4.20 = +0.80\text{ ms}$ (meets deadline with comfortable bus margin).

## 5. Analysis Sequence and Self-Check

1. Recompute $\text{AMAT}_{\text{cycles}}$ and $\text{AMAT}_{\text{ns}}$ for all rows containing complete L2/DRAM counters (`TRACE01`–`TRACE04`, `TRACE06`). For `TRACE05` (`l2-telemetry-unrecorded`), keep both L2 miss rate and AMAT explicitly **unknown** rather than substituting `0` (substituting zero would falsely drop $\text{AMAT}$ to $1 + 0.06 \times 8 = 1.48\text{ cycles}$!).
2. Recompute $U_{\text{bus}}$ across all six traces. Inspect why `TRACE04` reaches $U_{\text{bus}} = 96.0\%$ alongside $\text{AMAT}_{\text{ns}} = 65.0\text{ ns}$ and negative slack ($5.00 - 6.40 = -1.40\text{ ms}$): severe peripheral bus saturation and elevated DRAM misses together push worst-case response past the $5.00\text{ ms}$ deadline.
3. Remember that `TRACE01`–`TRACE06` are six correlated scenario rows representing distinct architectural configurations, **not** $n = 6$ independent statistical samples of one physical board—never average them into confidence intervals.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: cache AMAT, DMA bus utilization, and real-time schedulability`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs free of hardware timer jitter, thermal throttling, and bus arbitration glitches. This lab supplies no board bring-up procedure, logic-analyzer wiring, or safety-certification evidence. Original text and dataset: CC BY 4.0, AI-assisted synthetic authoring.
