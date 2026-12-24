# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` data from `labs/capstone-rehearsal-synthetic.csv` and summarizes the expected audit outcomes for `labs/capstone-candidates-synthetic.csv`. It allows learners to verify their arithmetic pipeline step by step. It is strictly formative, unreviewed, and non-clinical, and does not constitute a diagnostic protocol, therapeutic ranking, or wet-lab design.

## Screening thresholds

The five synthetic teaching screens are:
1. **Expression shift:** $|\log_2\mathrm{FC}| = |\log_2(\mathrm{CPM}_{\mathrm{trt}} / \mathrm{CPM}_{\mathrm{ctrl}})| \ge 1.00$.
2. **Benjamini-Hochberg FDR ($q = 0.05$):** non-missing $p_{\mathrm{raw}} \le p_{\mathrm{crit}} = (k / m) \times 0.05$.
3. **Core FBA growth flux:** feasible steady-state LP ($2 u_{\max} + 10 \min(o_{\max}, 2 u_{\max}) \ge m_{\mathrm{ATPM}}$) with $v_{\mathrm{bio}}^* = \min\big((2 u_{\max} + 10 o_{\max} - m_{\mathrm{ATPM}})/20,\; (22 u_{\max} - m_{\mathrm{ATPM}})/30\big) \ge 2.00\ \mathrm{mmol/(g\cdot h)}$.
4. **Cooperative Hill ($n = 2$) activation:** $\theta = x^2 / (K^2 + x^2) \ge 0.50$.
5. **Clock leakage audit:** `leakage_status == "clean"` AND `clock_nested_mae <= 5.0` synthetic age units.

## Rehearsal candidate R_BIO_1

- **Expression:** $\mathrm{CPM}_{\mathrm{ctrl}} = (200 / 2{,}000{,}000) \times 10^{6} = 100.0$; $\mathrm{CPM}_{\mathrm{trt}} = (1{,}000 / 2{,}500{,}000) \times 10^{6} = 400.0$; $\log_2\mathrm{FC} = \log_2(400 / 100) = +2.0000$ (pass, $|\log_2\mathrm{FC}| \ge 1.00$).
- **BH FDR:** rank $k = 2$, $m = 20 \implies p_{\mathrm{crit}} = (2 / 20) \times 0.05 = 0.0050$. Observed $p_{\mathrm{raw}} = 0.0030 \le 0.0050$ (pass).
- **FBA growth:** $u_{\max} = 10.0$, $o_{\max} = 12.0$, $m_{\mathrm{ATPM}} = 4.0$. Max ATP $= 2(10) + 10(12) = 140 \ge 4.0$ (feasible). Oxygen-limited value $= (20 + 120 - 4)/20 = 6.8000$; carbon-limited value $= (220 - 4)/30 = 7.2000$. Thus $v_{\mathrm{bio}}^* = 6.8000\ \mathrm{mmol/(g\cdot h)}$ (pass, $\ge 2.00$), with $v_{\mathrm{ferm}}^* = 1.2000\ \mathrm{mmol/(g\cdot h)}$.
- **Hill occupancy:** $x = 30.0\ \mathrm{nM}$, $K = 20.0\ \mathrm{nM} \implies \theta = 900 / (400 + 900) = 900 / 1{,}300 = 0.6923$ (pass, $\ge 0.50$).
- **Clock audit:** `leakage_status = clean`, nested MAE $= 3.8 \le 5.0$ (pass).

**Result for `R_BIO_1`:** passes all five synthetic algebraic screens (`0` failed links).

## Rehearsal candidate R_BIO_2

- **Expression:** $\mathrm{CPM}_{\mathrm{ctrl}} = 100.0$; $\mathrm{CPM}_{\mathrm{trt}} = (750 / 2{,}500{,}000) \times 10^{6} = 300.0$; $\log_2\mathrm{FC} = \log_2(3.0) = +1.5850$ (pass, $\ge 1.00$).
- **BH FDR:** rank $k = 3$, $m = 20 \implies p_{\mathrm{crit}} = (3 / 20) \times 0.05 = 0.0075$. Observed $p_{\mathrm{raw}} = 0.0220 > 0.0075$ (fail `fdr`).
- **FBA growth:** anaerobic $u_{\max} = 10.0$, $o_{\max} = 0.0$, $m_{\mathrm{ATPM}} = 4.0 \implies v_{\mathrm{bio}}^* = (20 + 0 - 4)/20 = 0.8000\ \mathrm{mmol/(g\cdot h)}$ (fail `fba`, $< 2.00$).
- **Hill occupancy:** $x = 25.0\ \mathrm{nM}$, $K = 20.0\ \mathrm{nM} \implies \theta = 625 / (400 + 625) = 625 / 1{,}025 = 0.6098$ (pass, $\ge 0.50$).
- **Clock audit:** reported MAE $= 1.9$, yet `leakage_status = leaked` (pre-split feature selection invalidates the error estimate; fail `clock-audit`).

**Result for `R_BIO_2`:** fails three links (`fdr`, `fba`, `clock-audit`) while passing `expression` and `hill`.

## Candidate dataset reconciliation summary (`labs/capstone-candidates-synthetic.csv`)

| Candidate | $\log_2\mathrm{FC}$ | $p_{\mathrm{raw}}$ vs $p_{\mathrm{crit}}$ | $v_{\mathrm{bio}}^*$ ($\mathrm{mmol/(g\cdot h)}$) | Hill $\theta$ | Clock MAE (status) | Screens failed |
|---|---|---|---|---|---|---|
| `P_BIO_1` | $+2.2630$ | $0.0012 \le 0.0025$ | $3.6000$ (O$_2$-limited) | $0.8000$ | $4.2$ (`clean`) | none |
| `P_BIO_2` | $+2.0000$ | $0.0350 > 0.0100$ | $4.2667$ (C-limited) | $0.2647$ | $4.6$ (`clean`) | `fdr`, `hill` |
| `P_BIO_3` | $+0.2630$ | $0.0040 \le 0.0050$ | $5.8000$ (O$_2$-limited) | $0.7538$ | $1.8$ (`leaked`) | `expression`, `clock-audit` |
| `P_BIO_4` | $+1.8480$ | missing vs $0.0050$ | infeasible (ATP $2 < 4$) | $0.6923$ | $4.4$ (`clean`) | `missing-p`, `fba-infeasible` |

## Sensitivity and boundary notes

Notice `P_BIO_2`: its FBA vertex shifts to the carbon-limited regime ($u_{\max} = 6.0, o_{\max} = 12.0 \implies (22 \times 6 - 4)/30 = 128/30 = 4.2667$), so increasing oxygen capacity $o_{\max}$ further has zero effect on growth flux! Meanwhile, `P_BIO_3` shows why automated scripts must check hygiene metadata before thresholding numeric MAE: naive filtering on `MAE <= 5.0` would falsely pass a leaked model. Finally, `P_BIO_4` demonstrates preserving blank p-values and infeasible LP states without silent coercion to zero. All outcomes remain strictly synthetic and non-clinical.
