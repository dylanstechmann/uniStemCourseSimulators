# Virtual Lab: Asymptotic Scaling, Cache-Blocked Roofline & Autonomous-Lab DAG Scheduler Calibration

## Learning aims

Clean textbook scaling curves—$O(n \log n)$ sorting, linear Roofline bandwidth ramps, and Brent's work-span makespan formula—rarely arrive unblemished in real scientific performance benchmarks. Profiling logs drop hardware counter frames during high-rate telemetry bursts, deterministic quicksort implementations silently hit quadratic worst-case blow-ups on presorted sensor timestamps, power-of-two array strides trigger catastrophic cache-set conflict thrashing, and careless global mutexes with adjacent shared counters stall 10-core schedulers behind false sharing! Fitting an unweighted regression across every row without inspecting operating metadata extracts wildly corrupted algorithmic constants, bogus memory bandwidths, and misleading parallel spans that wreck downstream pipeline capacity planning.

This virtual laboratory builds disciplined performance-benchmark metrology across three `synthetic-original` CSV tables stored in `labs/`:
1. `labs/asymptotic-scaling-benchmark-synthetic.csv` — synthetic $n \log_2 n$ key-sorting timing sweep across uniform random batches, probing linear step-cost calibration $c_{\mathrm{Ki}}$ and adversarial presorted-pivot breakdown;
2. `labs/cache-blocked-roofline-synthetic.csv` — synthetic blocked matrix/stencil Roofline sweep across arithmetic intensity $I$, probing sustained bandwidth $B_{\max}$, compute ceiling $P_{\max}$, ridge point $I^*$, and strided cache-thrashing breakdown;
3. `labs/dag-parallel-scheduler-synthetic.csv` — synthetic autonomous-lab DAG work-stealing makespan sweep across core counts $P$, probing serial work $T_1$, critical-path span $T_\infty$, and global-mutex / false-sharing serialization breakdown.

Each dataset intentionally contains **one missing telemetry observation** (`A4`, `R4`, `D4`) and **one out-of-regime physical/algorithmic breakdown row** (`A6`, `R6`, `D6`). Your objective is to apply regime gates *before* extracting calibration constants, keep raw missing cells strictly un-imputed with separately labeled model forecasts, and quantify every breakdown residual cleanly.

## Virtual-lab data hygiene and synthetic provenance

Every row across all three CSV files carries `data_status = synthetic-original`. No external SPEC benchmarks, vendor hardware counters, or third-party cloud telemetry logs were imported. Two non-negotiable scientific-benchmark integrity rules govern every calculation in this laboratory:

- **Rule 1 — Preserve blank telemetry cells strictly un-imputed:** Dropped profiling frames (`A4` at $n = 16{,}384$, `R4` at $I = 6.00\ \mathrm{ops/byte}$, and `D4` at $P = 5$ cores) represent lost benchmark instrumentation packets. Never zero-fill missing cells, never overwrite measured CSV columns with fitted estimates, and never silently drop rows from the provenance ledger! Preserve the raw measured fields blank and report predictions in a clearly labeled `model_predicted` column.
- **Rule 2 — Quarantine out-of-regime breakdowns prior to fitting:** Asymptotic, Roofline, and work-span equations hold strictly inside their stated operating regimes. Inspect metadata flags (`mode`, `layout_mode`, `sync_mode`) to quarantine adversarial pivot row `A6`, strided thrashing row `R6`, and global-mutex false-sharing row `D6` before fitting clean parameters!

## Derivation: linearized calibration models and breakdown diagnostics

### Lab 1 — Empirical $O(n \log n)$ calibration & adversarial pivot gate (`labs/asymptotic-scaling-benchmark-synthetic.csv`)

Express binary-kilostep comparison work as $W_{\mathrm{Ki}}(n) = (n \log_2 n) / 1024$. Inside the clean uniform-random regime (`mode = uniform`), sort wall-clock runtime linearizes directly through the origin in $W_{\mathrm{Ki}}$:

$$
t_{\mathrm{sort}}(n) = c_{\mathrm{Ki}}\,W_{\mathrm{Ki}}(n) = c_{\mathrm{Ki}}\,\frac{n \log_2 n}{1024},
$$

where $c_{\mathrm{Ki}}$ (in milliseconds per binary kilostep) is the exact proportionality constant. Feeding a presorted input to an unrandomized last-element Lomuto quicksort (`mode = adversarial_sorted_pivot`) collapses partition balance to $1$ vs. $n - 1$, turning $\Theta(n \log n)$ into $\Theta(n^2)$ and inflating runtime by a large multiplicative factor (`ops_ratio = 16.00`) at fixed $n$!

### Lab 2 — Piecewise-linear Roofline fit & conflict-thrashing gate (`labs/cache-blocked-roofline-synthetic.csv`)

For clean contiguous cache-blocked kernels (`layout_mode = blocked_contiguous`), attained throughput obeys the piecewise-linear Roofline envelope:

$$
P(I) = \min\bigl(B_{\max}\,I,\; P_{\max}\bigr), \qquad I^* = \frac{P_{\max}}{B_{\max}}, \qquad \eta_{\mathrm{BW}}(I) = 100\,\frac{P(I)}{B_{\max}\,I}\%.
$$

Every memory-bound point ($I < I^*$) satisfies $P(I) / I = B_{\max}$ at $\eta_{\mathrm{BW}} = 100\%$, while compute-bound points ($I > I^*$) sit flat at $P_{\max}$ with declining fractional bandwidth demand $\eta_{\mathrm{BW}} = 100 (I^* / I)\%$. Switching to power-of-two non-unit strides (`layout_mode = strided_thrashing`) triggers set-associative cache conflict misses, slashing effective bandwidth well below $B_{\max}$ even inside the memory-bound region!

### Lab 3 — Work–Span DAG makespan inversion & lock-contention gate (`labs/dag-parallel-scheduler-synthetic.csv`)

Under lock-free work stealing (`sync_mode = lock_free_dag`), Brent's work-span makespan law linearizes cleanly in reciprocal core count $1 / P$:

$$
T_P = T_\infty + \bigl(T_1 - T_\infty\bigr)\frac{1}{P}, \qquad S(P) = \frac{T_1}{T_P}.
$$

Regressing $T_P$ against $1 / P$ across clean lock-free rows recovers the critical-path span $T_\infty$ directly as the y-intercept ($1 / P \to 0$) and parallelizable work $(T_1 - T_\infty)$ directly as the slope! Introducing a global mutex and unpadded shared counters on 10 cores (`sync_mode = global_mutex_false_sharing`) breaks the independent-work assumption and forces massive serialization and MESI cache-line ping-ponging!

## Fully worked example

Reconcile all three synthetic CSV files row by row and verify every fitted constant, blank-row forecast, and breakdown residual:

1. **Table 1 (`labs/asymptotic-scaling-benchmark-synthetic.csv`):**
   - Clean uniform rows: `A1` ($n = 2048,\; W_{\mathrm{Ki}} = 22.00,\; t = 5.500\ \mathrm{ms}$), `A2` ($4096,\; 48.00,\; 12.000\ \mathrm{ms}$), `A3` ($8192,\; 104.00,\; 26.000\ \mathrm{ms}$), and `A5` ($32{,}768,\; 480.00,\; 120.000\ \mathrm{ms}$). Every clean row gives exact ratio $t / W_{\mathrm{Ki}} = 0.250\ \mathrm{ms/kstep}$.
   - Blank row `A4` ($n = 16{,}384,\; \log_2 n = 14,\; W_{\mathrm{Ki}} = 224.00$): raw cells stay blank; labeled forecast is:
     $$
     t_{\mathrm{pred}}(\mathrm{A4}) = (0.250)(224.00) = 56.00\ \mathrm{ms}.
     $$
     (Extrapolating the same clean constant to $n = 65{,}536$, where $\log_2 n = 16$ and $W_{\mathrm{Ki}} = 1024.0$, predicts $t_{\mathrm{pred}} = 0.250 \times 1024.0 = 256.0\ \mathrm{ms}$.)
   - Breakdown row `A6` ($n = 8192$, `mode = adversarial_sorted_pivot`): runtime surges to $416.00\ \mathrm{ms}$—exactly $16.0\times$ slower than clean `A3`'s $26.00\ \mathrm{ms}$—proving why `A6` must be quarantined prior to fitting $c_{\mathrm{Ki}}$!

2. **Table 2 (`labs/cache-blocked-roofline-synthetic.csv`):**
   - Clean contiguous rows: `R1` ($I = 1.00,\; 40.00\ \mathrm{GFLOP/s}$), `R2` ($2.00,\; 80.00$), `R3` ($4.00,\; 160.00$) establish exact sustained bandwidth $B_{\max} = 40.0\ \mathrm{GB/s}$ ($\eta_{\mathrm{BW}} = 100.0\%$), while `R5` ($I = 12.00,\; 320.00\ \mathrm{GFLOP/s},\; \eta_{\mathrm{BW}} = 66.67\%$) establishes compute ceiling $P_{\max} = 320.0\ \mathrm{GFLOP/s}$ and ridge point $I^* = 320.0 / 40.0 = 8.00\ \mathrm{ops/byte}$.
   - Blank row `R4` ($I = 6.00 < I^* = 8.00$): raw cells stay blank; because $I = 6.00$ lies strictly in the memory-bound regime, labeled prediction is:
     $$
     P_{\mathrm{pred}}(\mathrm{R4}) = \min\bigl(40.0 \times 6.00,\; 320.0\bigr) = 240.0\ \mathrm{GFLOP/s}.
     $$
   - Breakdown row `R6` ($I = 4.00$, `layout_mode = strided_thrashing`): performance collapses to $28.00\ \mathrm{GFLOP/s}$ ($17.50\%$ of clean bandwidth, an $82.5\%$ drop below clean `R3`'s $160.0\ \mathrm{GFLOP/s}$!).

3. **Table 3 (`labs/dag-parallel-scheduler-synthetic.csv`):**
   - Clean lock-free rows: `D1` ($P = 1,\; 96.00\ \mathrm{ms}$), `D2` ($2,\; 56.00\ \mathrm{ms}$), `D3` ($4,\; 36.00\ \mathrm{ms}$), and `D5` ($10,\; 24.00\ \mathrm{ms}$). Solving $T_1 = 96.00\ \mathrm{ms}$ and $T_{10} = T_\infty + (96.00 - T_\infty)/10 = 24.00 \implies 0.9\,T_\infty = 14.40 \implies T_\infty = 16.00\ \mathrm{ms}$ and $T_1 - T_\infty = 80.00\ \mathrm{ms}$ reproduces `D2` ($56.00$) and `D3` ($36.00$) identically!
   - Blank row `D4` ($P = 5$): raw cells stay blank; labeled prediction is:
     $$
     T_{5,\mathrm{pred}}(\mathrm{D4}) = \frac{80.00}{5} + 16.00 = 32.00\ \mathrm{ms}, \qquad S_{\mathrm{pred}}(5) = \frac{96.00}{32.00} = 3.000.
     $$
   - Breakdown row `D6` ($P = 10$, `sync_mode = global_mutex_false_sharing`): makespan balloons to $72.00\ \mathrm{ms}$ ($S = 1.333$)—exactly $3.0\times$ slower than clean lock-free `D5`'s $24.00\ \mathrm{ms}$!

## Regimes and model breakdown

Three empirical benchmarking cautions remain beyond clean metadata gating:
- **Thermal throttling & CPU frequency drift:** Sustained workstation benchmarks warm silicon packages and drop turbo clocks over time; lock CPU governors and interleave randomized benchmark order to prevent secular timing bias.
- **Cold-cache vs. warm-cache measurements:** First-iteration cold sweeps include compulsory DRAM/page-table faults absent from warmed loops; always declare cache state explicitly when publishing Roofline numbers.
- **Non-safety-critical virtual-lab scope:** All three CSV tables are `synthetic-original` educational fixtures belonging to an AI-assisted hobby and learning STEM project; they confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 certification and no academic credit.
