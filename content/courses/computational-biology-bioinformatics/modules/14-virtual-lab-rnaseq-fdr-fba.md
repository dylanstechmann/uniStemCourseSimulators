# Virtual Lab: Synthetic RNA-Seq/FDR, Flux Balance Analysis & Leakage Audit

## Learning aims

This quantitative virtual lab unifies the statistical bioinformatics and constraint-based systems modeling tools developed across Modules 6, 7, 9, and 13 into one reproducible analytical pipeline. Using three authored `synthetic-original` CSV datasets, learners reconcile transcriptomic normalization (CPM, RPK, TPM), negative-binomial variance, Bonferroni versus Benjamini-Hochberg multiple-testing rejections, linear-programming Flux Balance Analysis (FBA) across aerobic/anaerobic regimes, and aging-clock cross-validation leakage diagnostics—while preserving missing entries, flagging infeasible models, and isolating batch-confounded features.

## Dataset map and provenance

All three datasets live inside `labs/` and carry `data_status = synthetic-original` on every row. No external patient data, clinical cohorts, or wet-lab instrument files are included.

1. `labs/rnaseq-counts-fdr-synthetic.csv` contains ten synthetic genes (`SYN_G01` through `SYN_G10`) with columns `gene_id`, `data_status`, `length_kb`, `raw_count_ctrl`, `raw_count_trt`, `lib_size_ctrl` ($2{,}000{,}000$), `lib_size_trt` ($2{,}500{,}000$), `dispersion_alpha`, `raw_p_value`, `batch_confounded`, and `notes`.
   - `SYN_G01` through `SYN_G08` are complete, unconfounded tested genes ($m = 8$).
   - `SYN_G09` intentionally leaves `length_kb` and `raw_p_value` **blank** (missing transcript annotation and excluded p-value). Learners may compute its CPM and $\log_2\mathrm{FC}$, but must preserve TPM and p-value as missing—never silently zero-filling!
   - `SYN_G10` has complete counts and raw $p = 0.0008$, yet carries `batch_confounded = yes` because treatment and sequencing lane are $100\%$ collinear. It must be excluded from unconfounded biological differential-expression claims.

2. `labs/metabolic-flux-fba-synthetic.csv` contains six constraint regimes (`FBA_1` through `FBA_6`) for the 3-metabolite, 5-flux core synthetic metabolic network from Module 9, with columns `condition_id`, `data_status`, `u_max_mmol_gh`, `o_max_mmol_gh`, `atpm_mmol_gh`, `optimal_v_bio_mmol_gh`, `optimal_v_resp_mmol_gh`, `optimal_v_ferm_mmol_gh`, `regime`, and `notes`.
   - `FBA_1` through `FBA_4` span oxygen-limited overflow, carbon-limited respiration, and anaerobic fermentation.
   - `FBA_5` ($u_{\max} = 1.0$, $o_{\max} = 0.0$, $m_{\mathrm{ATPM}} = 4.0$) is **strictly infeasible** (maximum ATP production $2.0 < 4.0$ maintenance requirement) and leaves optimal fluxes blank.
   - `FBA_6` intentionally leaves `o_max_mmol_gh` **blank**; learners must preserve it as an unspecified bound rather than substituting $0$.

3. `labs/aging-clock-cv-synthetic.csv` contains eight synthetic evaluation splits (`CV_1`–`CV_3`, `LEAK_1`–`LEAK_3`, `LEAK_EXT`, and `BATCH_1`) comparing strict nested 5-fold CV against pre-split feature screening and batch-confounded evaluation ($p = 2{,}000$, $n = 120$ training / $80$ external).

## Derivation: Reconciling the three quantitative pipelines

### 1. RNA-seq normalization, NB dispersion, and multiple testing

For each gene $g$ with valid counts and library sizes $L_{\mathrm{ctrl}} = 2 \times 10^{6}$ and $L_{\mathrm{trt}} = 2.5 \times 10^{6}$:

$$\begin{aligned}
\mathrm{CPM}_{g, c} &= \frac{C_{g, c}}{L_c} \times 10^{6}, \qquad
\log_2 \mathrm{FC}_g = \log_2\!\left(\frac{\mathrm{CPM}_{g, \mathrm{trt}}}{\mathrm{CPM}_{g, \mathrm{ctrl}}}\right), \\
\mathrm{RPK}_{g, c} &= \frac{C_{g, c}}{\ell_g}, \qquad
\mathrm{TPM}_{g, c} = \frac{\mathrm{RPK}_{g, c}}{\sum_{j \in \mathcal{L}} \mathrm{RPK}_{j, c}} \times 10^{6}, \\
\mathrm{Var}_{\mathrm{NB}}(C_{g, \mathrm{trt}}) &= C_{g, \mathrm{trt}} + \alpha_g C_{g, \mathrm{trt}}^2,
\end{aligned}$$

where $\mathcal{L}$ is the set of $9$ genes with non-missing `length_kb` (`SYN_G01`–`SYN_G08` and `SYN_G10`; explicitly omitting `SYN_G09` from the denominator without imputing a fake length).

Across the $m = 8$ unconfounded tested genes (`SYN_G01`–`SYN_G08`), order their raw $p$-values $p_{(1)} \le \cdots \le p_{(8)}$ and compare against:

$$\begin{aligned}
\text{Bonferroni }(\alpha = 0.05): &\quad p_{(k)} \le \frac{0.05}{8} = 0.00625, \\
\text{Benjamini-Hochberg }(q = 0.05): &\quad p_{(k)} \le \frac{k}{8} \times 0.05 = 0.00625 k.
\end{aligned}$$

### 2. Core FBA stoichiometric LP verification

Recall the steady-state balances ($S v = [0, 0, m_{\mathrm{ATPM}}]^\top$) from Module 9:

$$\begin{aligned}
v_{\mathrm{bio}}^{(\mathrm{O}_2)} &= \frac{2 u_{\max} + 10 o_{\max} - m_{\mathrm{ATPM}}}{20}, \\
v_{\mathrm{bio}}^{(\mathrm{C})} &= \frac{22 u_{\max} - m_{\mathrm{ATPM}}}{30}, \\
v_{\mathrm{bio}}^* &= \min\!\big(v_{\mathrm{bio}}^{(\mathrm{O}_2)},\; v_{\mathrm{bio}}^{(\mathrm{C})}\big) \quad \text{if } 2 u_{\max} + 10 \min(o_{\max}, 2 u_{\max}) \ge m_{\mathrm{ATPM}}.
\end{aligned}$$

Once $v_{\mathrm{bio}}^*$ is found, verify both mass balances explicitly: $v_{\mathrm{resp}}^* = \min(o_{\max}, 2 u_{\max} - v_{\mathrm{bio}}^*)$ and $v_{\mathrm{ferm}}^* = 2 u_{\max} - v_{\mathrm{resp}}^* - v_{\mathrm{bio}}^* \ge 0$.

### 3. Leakage bias quantification

Define the **optimism gap** between leaky internal CV and true external generalization on the synthetic clock table:

$$\Delta_{\mathrm{leak}} = \mathrm{MAE}_{\mathrm{external}} - \overline{\mathrm{MAE}}_{\mathrm{leaky\ CV}}.$$

A large positive $\Delta_{\mathrm{leak}}$ coupled with `leakage_flag = leaked` flags invalid model selection even when internal CV appears far superior to nested CV.

## Fully worked example

1. **RNA-seq & FDR reconciliation (`SYN_G01`–`SYN_G10`):**
   - For `SYN_G01` ($\ell = 2.0\ \mathrm{kb}$, $C_{\mathrm{ctrl}} = 200$, $C_{\mathrm{trt}} = 1{,}000$, $\alpha = 0.10$):
     $\mathrm{CPM}_{\mathrm{ctrl}} = 100.0$, $\mathrm{CPM}_{\mathrm{trt}} = 400.0$, $\log_2\mathrm{FC} = \log_2(400 / 100) = +2.000$.
     Summing RPK across the $9$ complete-length rows yields $\sum \mathrm{RPK}_{\mathrm{ctrl}} = 1{,}510.0$ and $\sum \mathrm{RPK}_{\mathrm{trt}} = 2{,}676.5$, giving $\mathrm{TPM}_{\mathrm{ctrl}} = (100 / 1{,}510) \times 10^{6} = 66{,}225.2$ and $\mathrm{TPM}_{\mathrm{trt}} = (500 / 2{,}676.5) \times 10^{6} = 186{,}811.1$. Its NB treatment variance is $1{,}000 + 0.10 \times 1{,}000^2 = 101{,}000$ ($101\times$ Poisson).
   - For `SYN_G09` (missing `length_kb` and `raw_p_value`): $\mathrm{CPM}_{\mathrm{ctrl}} = 80.0$, $\mathrm{CPM}_{\mathrm{trt}} = 160.0$ ($\log_2\mathrm{FC} = +1.000$), while TPM and FDR status remain explicitly `N/A (missing)`.
   - Across the $8$ unconfounded tested genes (`SYN_G01`–`SYN_G08`), Bonferroni ($\le 0.00625$) rejects **2** genes (`SYN_G01` at $0.0004$, `SYN_G02` at $0.0020$), whereas Benjamini-Hochberg at $q = 0.05$ rejects **4** genes (`SYN_G01` through `SYN_G04`, since $p_{(4)} = 0.0180 \le 4/8 \times 0.05 = 0.0250$, while $p_{(5)} = 0.0450 > 0.03125$). Including batch-confounded `SYN_G10` ($p = 0.0008$) would falsely declare a fifth discovery whose effect is collinear with sequencing lane!

2. **FBA regime reconciliation (`FBA_1`–`FBA_6`):**
   - `FBA_1` ($u_{\max} = 10, o_{\max} = 12, m_{\mathrm{ATPM}} = 4$): $v_{\mathrm{bio}}^* = 6.800\ \mathrm{mmol/(g\cdot h)}$, $v_{\mathrm{resp}}^* = 12.000$, $v_{\mathrm{ferm}}^* = 1.200$ (oxygen-limited overflow).
   - `FBA_2` ($u_{\max} = 5, o_{\max} = 12, m_{\mathrm{ATPM}} = 4$): carbon limit binds ($106/30 = 3.5333 < 6.30$), giving $v_{\mathrm{bio}}^* = 3.533\ \mathrm{mmol/(g\cdot h)}$, $v_{\mathrm{resp}}^* = 6.467$, $v_{\mathrm{ferm}}^* = 0.000$.
   - `FBA_5` ($u_{\max} = 1, o_{\max} = 0, m_{\mathrm{ATPM}} = 4$): maximum ATP flux is $2(1) = 2.0 < 4.0$, confirmed **infeasible**.
   - `FBA_6`: `o_max_mmol_gh` is blank; do not impute $0$ (which would falsely classify it as anaerobic).

3. **Clock leakage audit (`labs/aging-clock-cv-synthetic.csv`):**
   Mean nested CV MAE is $(4.2 + 4.5 + 4.8) / 3 = 4.50$ (mean $R^2 = 0.690$). Mean leaky CV MAE is $(1.6 + 1.8 + 1.7) / 3 = 1.70$ (mean $R^2 = 0.930$), yet external synthetic cohort `LEAK_EXT` jumps to $\mathrm{MAE} = 6.80$ ($R^2 = 0.34$), revealing an optimism gap $\Delta_{\mathrm{leak}} = 6.80 - 1.70 = +5.10$ synthetic age units!

## Regimes, model breakdown and non-clinical scope

Reconciling these three synthetic tables demonstrates why bioinformatics pipelines require end-to-end provenance hygiene: a single imputed blank length biases every other gene's TPM denominator; one unflagged batch-confounded gene contaminates FDR-ranked top hits; zero-filling an omitted oxygen flux bound turns a missing measurement into a false anaerobic prediction; and pre-split feature screening creates illusory predictive accuracy that vanishes out-of-sample.

This virtual lab uses exclusively `synthetic-original` teaching datasets and is strictly formative, unreviewed, and non-clinical. It provides no clinical RNA-seq biomarker qualification, no metabolic diagnostic assay validation, and no biological-age testing guidance.
