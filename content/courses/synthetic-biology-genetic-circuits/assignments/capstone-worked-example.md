# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` data from `assignments/capstone-rehearsal.csv` and summarizes the verified per-link screening outcomes for `assignments/capstone-candidates.csv`. Learners can use these explicit intermediate calculations to validate their own audit scripts step by step. All values represent strictly benign, abstract synthetic reporter circuit teaching models; this worked example is formative, unreviewed, non-clinical, and non-GMP, and carries zero wet-lab or biosafety operational authorization.

## Five synthetic screening thresholds

1. **Dynamic range & leakiness (Link 1):** $\mathrm{DR} = y_{\max} / y_{\min} \ge 25.0$ (equivalently relative leakiness $y_{\min}/y_{\max} \le 4.0\%$) with $y_{\min} > 0$.
2. **Toggle-switch bistability margin (Link 2):** For $n = 2$ symmetric mutual repression ($u^*(1 + (u^*)^2) = \alpha$), the saddle Jacobian eigenvalue satisfies $\lambda_1 = \frac{(u^*)^2 - 1}{(u^*)^2 + 1} \ge 0.25$.
3. **Host ribosomal burden retention (Link 3):** $g(c) = g_0 / (1 + b c)$ must satisfy both viability ($g(c) \ge 0.25\ \mathrm{h}^{-1}$; otherwise flag `burden-collapsed`) and relative retention $g(c) / g_0 \ge 0.70$ (otherwise flag `burden`).
4. **Evolutionary stability half-life (Link 4):** With selective fitness cost $s = b c / (1 + b c)$ and initial escaper fraction $f_0$, generational half-life $T_{50} = \frac{1}{s}\ln\!\left(\frac{1 - f_0}{f_0}\right) \ge 25.0$ generations.
5. **Layered biocontainment escape audit (Link 5):** Both `decades_1` and `decades_2` must be non-missing (otherwise flag `missing-containment`), `independence_status == "independent"`, and effective containment $D_{\mathrm{eff}} = -\log_{10}(p_{\mathrm{eff}}) \ge 8.0$ decades (where common-mode coupling with decade $d_{\mathrm{cm}}$ gives $p_{\mathrm{eff}} = 1 - (1 - 10^{-d_{\mathrm{cm}}})(1 - 10^{-(d_1 + d_2)})$ and fails as `containment-coupled` whenever coupled below $8.0$ decades).

## Rehearsal design R_SYN_1

- **Dynamic range:** $y_{\max} = 100.0\ \mathrm{RPU}$, $y_{\min} = 2.0\ \mathrm{RPU} \implies \mathrm{DR} = 100.0 / 2.0 = 50.00 \ge 25.0$ (relative leakiness $2.00\%$; pass).
- **Toggle bistability:** $\alpha = 10.000$ gives exact symmetric fixed point $u^* = 2.000$ ($2(1 + 4) = 10$). Thus $\lambda_1 = (4.00 - 1.00) / (4.00 + 1.00) = 3 / 5 = +0.6000 \ge 0.25$ (pass).
- **Ribosomal burden:** $g_0 = 1.20\ \mathrm{h}^{-1}$, $b = 0.05$, $c = 5.0 \implies b c = 0.2500$, $g(c) = 1.20 / 1.25 = 0.9600\ \mathrm{h}^{-1}$, retention $g / g_0 = 0.8000 \ge 0.70$, selective cost $s = 0.25 / 1.25 = 0.2000$ (pass).
- **Evolutionary retention:** $f_0 = 0.001 \implies \ln((1 - 0.001)/0.001) = \ln(999) = 6.9068$. Therefore $T_{50} = 6.9068 / 0.2000 = 34.534$ generations $\ge 25.0$ (pass).
- **Layered biocontainment:** `independence_status = independent`, $d_1 = 4.5$, $d_2 = 4.5 \implies D_{\mathrm{eff}} = 4.5 + 4.5 = 9.000 \ge 8.0$ decades (pass).

**Result for `R_SYN_1`:** passes all five synthetic circuit screens (`0` failed links).

## Rehearsal design R_SYN_2

- **Dynamic range:** $y_{\max} = 90.0\ \mathrm{RPU}$, $y_{\min} = 3.0\ \mathrm{RPU} \implies \mathrm{DR} = 30.00 \ge 25.0$ (pass).
- **Toggle bistability:** $\alpha = 4.875$ gives exact symmetric fixed point $u^* = 1.500$ ($1.5(1 + 2.25) = 4.875$). Thus $\lambda_1 = (2.25 - 1.00) / (2.25 + 1.00) = 1.25 / 3.25 = +0.3846 \ge 0.25$ (pass).
- **Ribosomal burden:** $g_0 = 1.20\ \mathrm{h}^{-1}$, $b = 0.05$, $c = 20.0 \implies b c = 1.000$, $g(c) = 0.6000\ \mathrm{h}^{-1}$, retention $g / g_0 = 0.5000 < 0.70$ (fail `burden`), selective cost $s = 0.5000$.
- **Evolutionary retention:** $f_0 = 0.001 \implies T_{50} = 6.9068 / 0.5000 = 13.814$ generations $< 25.0$ (fail `evolution`).
- **Layered biocontainment:** `independence_status = common-mode-coupled`, $d_1 = 5.0$, $d_2 = 5.0$, $d_{\mathrm{cm}} = 5.5$. Although naive addition suggests $10.0$ decades, common-mode failure sets $p_{\mathrm{eff}} \approx 10^{-5.5} + 10^{-10.0} = 3.162 \times 10^{-6}$, giving $D_{\mathrm{eff}} = 5.500 < 8.0$ decades (fail `containment-coupled`).

**Result for `R_SYN_2`:** fails three links (`burden`, `evolution`, `containment-coupled`) while passing `dynamic-range` and `bistability`.

## Candidate reconciliation summary (`assignments/capstone-candidates.csv`)

| Candidate | $\mathrm{DR}$ (fold) | Toggle $\lambda_1$ | $g(c)$ ($\mathrm{h}^{-1}$) & $g/g_0$ | $T_{50}$ (gen) | $D_{\mathrm{eff}}$ (decades) | Screens failed |
|---|---|---|---|---|---|---|
| `P_SYN_1` | $40.00$ | $+0.7241$ ($u^* = 2.5$) | $1.0000$ ($0.8333$) | $41.441$ | $9.500$ (`independent`) | none |
| `P_SYN_2` | $40.00$ | $-0.2195$ ($u^* = 0.8$) | $0.8889$ ($0.7407$) | $17.724$ | $8.500$ (`independent`) | `bistability`, `evolution` |
| `P_SYN_3` | $15.00$ | $+0.6000$ ($u^* = 2.0$) | $0.9600$ ($0.8000$) | $34.534$ | $6.000$ (`common-mode-coupled`) | `dynamic-range`, `containment-coupled` |
| `P_SYN_4` | $40.00$ | $+0.3846$ ($u^* = 1.5$) | $0.2000$ ($0.1667$, collapsed) | $8.288$ | missing (`missing-layer2-assay`) | `burden-collapsed`, `evolution`, `missing-containment` |

## Engineering boundary and hygiene notes

Notice `P_SYN_2`: its burden retention ($0.7407 \ge 0.70$) clears Link 3, yet its higher initial mutant/plasmid-free seeding fraction ($f_0 = 0.010$ instead of $0.001$) cuts evolutionary half-life to $17.724$ generations ($< 25.0$), while its insufficient dimensionless synthesis strength ($\alpha = 1.312 < 2.0$) leaves the toggle switch strictly monostable ($\lambda_1 = -0.2195 < 0$). Meanwhile, `P_SYN_3` shows how a $6.0$-decade common-mode coupling destroys an ostensibly $10.0$-decade two-layer architecture alongside excessive basal leakiness ($6.67\%$). Finally, `P_SYN_4` enforces explicit preservation of missing `decades_2` assays and viability-floor detection ($0.2000 < 0.25\ \mathrm{h}^{-1}$) without silent imputation. All findings remain strictly synthetic, non-clinical, and non-GMP.
