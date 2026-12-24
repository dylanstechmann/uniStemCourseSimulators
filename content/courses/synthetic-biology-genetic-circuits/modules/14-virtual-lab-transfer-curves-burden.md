# Virtual Lab: Synthetic Circuit Transfer Curves, Host Burden & Biocontainment Audit

## Learning aims

Real synthetic biology characterization requires auditing messy multi-table experimental datasets where missing replicates, instrument clipping, host viability collapse, and coupled containment failure modes hide inside otherwise well-behaved spreadsheets. This quantitative virtual lab integrates the core analytical tools of Modules 2, 7, 8, 12, and 13 across three authored `synthetic-original` CSV tables in `labs/`. Learners verify repressed Hill transfer curves and MEFL conversions, validate host growth-rate feedback, productivity optima, and evolutionary half-lives $T_{50}$, and audit layered biocontainment escape decades—while strictly preserving blank entries, quarantining detector-saturated or viability-collapsed records, and rejecting invalid common-mode independence assumptions.

## Dataset map and provenance

All three tables carry `data_status = synthetic-original` on every row. No real laboratory instrument logs, biological strains, clinical samples, or operational biosafety test records are included.

1. `labs/transfer-curve-rpu-synthetic.csv` records ten repressor doses (`TC_01` through `TC_10`) characterizing synthetic inverter `INV_A` ($y_{\min} = 2.0\ \mathrm{RPU}$, $y_{\max} = 102.0\ \mathrm{RPU}$, $K = 20.0\ \mathrm{nM}$, $n = 2$, calibration factor `ref_mefl_per_rpu = 1000`):
   - `TC_01` through `TC_08` are complete, unclipped triplicate measurements spanning $R = 0$ to $1{,}000\ \mathrm{nM}$ (`qc_status = ok`).
   - `TC_09` ($R = 30.0\ \mathrm{nM}$) intentionally leaves `rep_2_rpu` and `rep_3_rpu` **blank** (`qc_status = missing-replicates`). Learners must preserve missing replicates rather than zero-filling (which would collapse its three-replicate mean from $32.8$ down to a bogus $10.93\ \mathrm{RPU}$!).
   - `TC_10` ($R = 5.0\ \mathrm{nM}$) carries `qc_status = detector-saturated` because plate-reader gain clipped all three replicates at $100.0\ \mathrm{RPU}$ (exceeding the true model $96.12\ \mathrm{RPU}$ with artificially zero variance); it must be quarantined from Hill curve fitting!

2. `labs/burden-growth-feedback-synthetic.csv` records eight heterologous expression-load runs (`BG_01` through `BG_08`) for the linear proteome-partitioning chassis ($g_0 = 1.20\ \mathrm{h}^{-1}$, $b = 0.05$, $k_{\mathrm{prod}} = 100.0\ \mathrm{RPU}$, initial escaper fraction $f_0 = 0.001$, viability floor $g_{\min} = 0.25\ \mathrm{h}^{-1}$):
   - `BG_01` through `BG_06` span empty control ($c = 0$) through severe overload ($c = 60$), peaking cleanly at `BG_04` ($c = 20$, $b c = 1$).
   - `BG_07` ($c = 100$) drops host growth rate to $g = 0.2000\ \mathrm{h}^{-1} < 0.25\ \mathrm{h}^{-1}$ (`status = viability-collapsed`), leaving `observed_prod_rpu_h` blank because steady-state exponential production fails below the viability floor!
   - `BG_08` ($c = 15$) leaves both `observed_growth_1_h` and `observed_prod_rpu_h` **blank** (`status = missing-growth-assay`); never substitute $0$!

3. `labs/biocontainment-escape-audit-synthetic.csv` records eight containment architectures (`BC_01` through `BC_08`) with columns `arch_id`, `data_status`, `n_layers`, `decades_1`, `decades_2`, `decades_3`, `common_mode_decades`, `n_cells_log10`, `effective_decades`, `expected_escapers`, `independence_status`, and `notes`:
   - `BC_01` through `BC_04` verify $1$-, $2$-, and $3$-layer independent containment.
   - `BC_05` through `BC_07` demonstrate **common-mode and cross-feeding coupling**, where actual effective containment collapses to the common-mode floor despite high nominal layer sums.
   - `BC_08` leaves `decades_2`, `effective_decades`, and `expected_escapers` **blank** (`independence_status = missing-layer2-assay`); never copy Layer 1 into an unmeasured Layer 2!

## Derivation: Reconciliation formulas across the three lab tables

### 1. Transfer-curve mean, MEFL scaling, and Hill residuals

For each `qc_status = ok` row $i$ with triplicates $(r_{i,1}, r_{i,2}, r_{i,3})$ and repressor dose $R_i$:

$$\begin{aligned}
\bar{y}_i &= \frac{r_{i,1} + r_{i,2} + r_{i,3}}{3}, \qquad \mathrm{MEFL}_i = \bar{y}_i \times C_{\mathrm{MEFL/RPU}}, \\
y_{\mathrm{model}}(R_i) &= y_{\min} + (y_{\max} - y_{\min})\frac{K^2}{K^2 + R_i^2} = 2.0 + \frac{40{,}000}{400 + R_i^2}.
\end{aligned}$$

Dynamic range is verified from the unrepressed and deeply repressed asymptotes: $\mathrm{DR}_{\mathrm{model}} = 102.0 / 2.0 = 51.0$-fold (while the empirical ratio between `TC_01` at $R = 0$ and `TC_08` at $R = 1{,}000\ \mathrm{nM}$ is $102.0 / 2.04 = 50.0$-fold because $R = 1{,}000\ \mathrm{nM}$ retains $0.04\ \mathrm{RPU}$ residual unrepressed tail!).

### 2. Burden growth, productivity optimum, and evolutionary $T_{50}$

For every non-missing row with load index $c_j$, unburdened growth $g_0$, and coefficient $b$:

$$\begin{aligned}
g(c_j) &= \frac{g_0}{1 + b c_j}, \qquad s(c_j) = \frac{b c_j}{1 + b c_j}, \\
P_{\mathrm{rate}}(c_j) &= k_{\mathrm{prod}}\,g_0\,\frac{b c_j}{(1 + b c_j)^2}, \qquad T_{50}(c_j) = \frac{\ln((1 - f_0) / f_0)}{s(c_j)} \quad (c_j > 0).
\end{aligned}$$

Check the viability gate $g(c_j) \ge 0.25\ \mathrm{h}^{-1}$ before reporting steady-state volumetric productivity!

### 3. Containment decades and Poisson expected escapers

For an architecture with non-missing layer decades $\{d_m\}$ and optional common-mode decade $d_{\mathrm{cm}}$ challenged with $N = 10^{n_{\mathrm{cells}}}$ cells:

$$\begin{aligned}
p_{\mathrm{ind}} &= 10^{-\sum d_m}, \\
p_{\mathrm{eff}} &= \begin{cases} p_{\mathrm{ind}} & \text{if independent,} \\ 1 - \big(1 - 10^{-d_{\mathrm{cm}}}\big)\big(1 - p_{\mathrm{ind}}\big) & \text{if common-mode or cross-feeding coupled,} \end{cases} \\
D_{\mathrm{eff}} &= -\log_{10}(p_{\mathrm{eff}}), \qquad \lambda = N p_{\mathrm{eff}}, \qquad P(X \ge 1) = 1 - \exp(-\lambda).
\end{aligned}$$

## Fully worked example

1. **Transfer-curve reconciliation (`labs/transfer-curve-rpu-synthetic.csv`):**
   - At `TC_03` ($R = 20.0\ \mathrm{nM}$): replicate mean $(51.0 + 52.0 + 53.0)/3 = 52.00\ \mathrm{RPU}$ ($52{,}000\ \mathrm{MEFL}$), matching $y_{\mathrm{model}}(20) = 2.0 + 100.0(400/800) = 52.00\ \mathrm{RPU}$ exactly!
   - At `TC_04` ($R = 40.0\ \mathrm{nM}$): replicate mean $22.00\ \mathrm{RPU}$ ($22{,}000\ \mathrm{MEFL}$), matching $2.0 + 100.0(400/2{,}000) = 22.00\ \mathrm{RPU}$!
   - At `TC_09` ($R = 30.0\ \mathrm{nM}$): only `rep_1_rpu = 32.8` is present (close to model $2.0 + 100.0(400/1{,}300) = 32.77\ \mathrm{RPU}$); `rep_2_rpu` and `rep_3_rpu` remain explicitly missing—never averaged as zeros!
   - At `TC_10`: flagged `detector-saturated` and excluded from regression fits.

2. **Burden & evolutionary reconciliation (`labs/burden-growth-feedback-synthetic.csv`):**
   - `BG_04` ($c = 20.0$, $b c = 1.00$): $g = 1.20 / 2.00 = 0.6000\ \mathrm{h}^{-1}$, $s = 0.5000$, $P_{\mathrm{rate}} = 120.0(1.00 / 4.00) = 30.00\ \mathrm{RPU/h}$ (global productivity maximum!), $T_{50} = \ln(999)/0.5000 = 13.81$ generations.
   - `BG_05` ($c = 40.0$, $b c = 2.00$): $g = 0.4000\ \mathrm{h}^{-1}$, $s = 0.6667$, $P_{\mathrm{rate}} = 120.0(2.00 / 9.00) = 26.67\ \mathrm{RPU/h}$ (strictly below `BG_04` despite double load!), $T_{50} = 10.36$ generations.
   - `BG_07` ($c = 100.0$): $g = 1.20 / 6.00 = 0.2000\ \mathrm{h}^{-1} < 0.25\ \mathrm{h}^{-1}$ (`viability-collapsed`), productivity intentionally blank.
   - `BG_08` ($c = 15.0$): growth and productivity intentionally blank (`missing-growth-assay`).

3. **Biocontainment audit reconciliation (`labs/biocontainment-escape-audit-synthetic.csv`):**
   - `BC_02` ($4.0 + 4.0 = 8.0$ decades, $N = 10^{8}$): $\lambda = 1.000$ expected escaper ($63.21\%$ probability of $\ge 1$ escaper).
   - `BC_05` ($4.0 + 4.0 + 4.0$ independent layers coupled by $d_{\mathrm{cm}} = 5.0$, $N = 10^{8}$): effective containment drops from $12.0$ to $5.000$ decades, producing $\lambda = 1{,}000$ expected escapers!
   - `BC_06` ($5.0 + 5.0$ layers coupled by $d_{\mathrm{cm}} = 7.0$, $N = 10^{8}$): $p_{\mathrm{eff}} = 1.001 \times 10^{-7}$ ($D_{\mathrm{eff}} = 6.9996$ decades), $\lambda = 10.01$ escapers ($99.995\%$ risk of $\ge 1$ escaper).
   - `BC_08`: Layer 2 unmeasured—preserved explicitly as `missing-layer2-assay`.

## Regimes, model breakdown and biosafety/non-clinical scope

Reconciling these three tables underscores a core data-hygiene principle in quantitative bioengineering: silent imputation corrupts every downstream inference. Zero-filling missing transfer-curve replicates biases Hill cooperativity fits; ignoring detector saturation artificially flattens $y_{\max}$ and inflates apparent $K$; reporting steady-state yield for a viability-collapsed burden regime hides physiological arrest; and blindly summing containment decades across common-mode-coupled barriers overstates reliability by many orders of magnitude.

All three CSV files are strictly `synthetic-original` teaching datasets representing abstract benign reporter models. This virtual lab is unreviewed, formative-only, non-clinical, and non-GMP, with zero laboratory protocols or biosafety certification.
