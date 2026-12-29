# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes verified outputs for `assignments/capstone-candidates.csv`. Every arithmetic step and unit conversion is documented explicitly so learners can audit their spreadsheets or Python scripts independently. This material belongs to an AI-assisted personal hobby and learning open-source STEM project; it is unreviewed, formative-only, non-safety-critical, and strictly non-operational. Passing these five algebraic screens confers NO DO-178C avionics software assurance, NO IEC 62304 medical-device software compliance, NO ISO 26262 or IEC 61508 functional-safety sign-off, NO clinical or production deployment authorization, no academic credit, and no HR credentialing.

## Screening thresholds summary

1. **Link 1 — Algorithmic & graph-query budget (`algorithmic_latency`):** $t_{\mathrm{query}} = c_{\mathrm{node}} \log_2(N)$, $t_{\mathrm{graph}} = c_{\mathrm{edge}} (E \log_2 V) / 1000$, $t_{\mathrm{alg}} = t_{\mathrm{query}} + t_{\mathrm{graph}} \le 25.0\ \mathrm{ms}$ **and** $u_{\mathrm{frame}} = 100\,t_{\mathrm{alg}} / T_{\mathrm{frame}} \le 65.0\%$.
2. **Link 2 — Cache-blocked Roofline kernel (`roofline_memory`):** $P_{\mathrm{att}} = \min(B_{\mathrm{GB/s}} I_{\mathrm{op/B}}, P_{\mathrm{peak}})$, $t_{\mathrm{kern}} = 1000\,W_{\mathrm{GFLOP}} / P_{\mathrm{att}} \le 40.0\ \mathrm{ms}$ **and** $\eta_{\mathrm{roof}} = 100\,P_{\mathrm{att}} / P_{\mathrm{peak}} \ge 50.0\%$.
3. **Link 3 — Work-span parallel DAG & coupled makespan (`parallel_schedule`):** $W_{\mathrm{batch}} = k_{\mathrm{stage}} t_{\mathrm{kern}}$, $T_{\mathrm{par}} = (W_{\mathrm{batch}} - T_\infty) / P_{\mathrm{cores}} + T_\infty$, $T_{\mathrm{e2e}} = t_{\mathrm{alg}} + T_{\mathrm{par}} \le 60.0\ \mathrm{ms}$ **and** $\eta_{\mathrm{par}} = 100\,W_{\mathrm{batch}} / (P_{\mathrm{cores}} T_{\mathrm{par}}) \ge 45.0\%$.
4. **Link 4 — Probabilistic Bloom deduplication & memory (`probabilistic_memory`):** $p_{\mathrm{fp}} = 100(1 - e^{-k n / m})^k \le 1.00\%$ **and** $M_{\mathrm{tot}} = m / 8{,}000{,}000 + M_{\mathrm{ws}} \le 512.0\ \mathrm{MB}$.
5. **Link 5 — Zero-license open-source TCO & test coverage (`software_economics`):** $C_{\mathrm{TCO}} = C_{\mathrm{hw}} + C_{\mathrm{eng}} + C_{\mathrm{ci}} + C_{\mathrm{lic}} \le 900.0\ \mathrm{CU}$ **and** $\rho_{\mathrm{cov}} \ge 90.0\%$.

## Rehearsal candidate R_PIPE_1

Inputs: $c_{\mathrm{node}} = 0.50\ \mathrm{ms}$, $\log_2 N = 16$, $c_{\mathrm{edge}} = 0.25\ \mathrm{ms}$, $E = 4000$, $\log_2 V = 10$, $T_{\mathrm{frame}} = 40.0\ \mathrm{ms}$, $B = 40.0\ \mathrm{GB/s}$, $I = 5.0\ \mathrm{ops/byte}$, $P_{\mathrm{peak}} = 320.0\ \mathrm{GFLOP/s}$, $W = 4.80\ \mathrm{GFLOP}$, $k_{\mathrm{stage}} = 4$, $T_\infty = 16.0\ \mathrm{ms}$, $P_{\mathrm{cores}} = 4$, $k_{\mathrm{hash}} = 7$, $n = 8{,}000{,}000$, $m = 80{,}000{,}000\ \mathrm{bits}$, $M_{\mathrm{ws}} = 320.0\ \mathrm{MB}$, $C_{\mathrm{hw}} = 320.0$, $C_{\mathrm{eng}} = 310.0$, $C_{\mathrm{ci}} = 150.0$, $C_{\mathrm{lic}} = 0.0\ \mathrm{CU}$, $\rho_{\mathrm{cov}} = 94.0\%$.

- **Link 1 (`algorithmic_latency`):** $t_{\mathrm{query}} = 0.50(16) = 8.00\ \mathrm{ms}$ and $t_{\mathrm{graph}} = 0.25(4000 \times 10) / 1000 = 10.00\ \mathrm{ms}$:
  $$
  t_{\mathrm{alg}} = 8.00 + 10.00 = 18.00\ \mathrm{ms} \quad (\text{pass}), \qquad u_{\mathrm{frame}} = 100\frac{18.00}{40.0} = 45.0\% \quad (\text{pass}).
  $$
- **Link 2 (`roofline_memory`):** $B I = 40.0(5.0) = 200.0 < 320.0 \implies P_{\mathrm{att}} = 200.0\ \mathrm{GFLOP/s}$:
  $$
  t_{\mathrm{kern}} = 1000\frac{4.80}{200.0} = 24.00\ \mathrm{ms} \quad (\text{pass}), \qquad \eta_{\mathrm{roof}} = 100\frac{200.0}{320.0} = 62.5\% \quad (\text{pass}).
  $$
- **Link 3 (`parallel_schedule`):** $W_{\mathrm{batch}} = 4(24.00) = 96.00\ \mathrm{ms}$, $T_{\mathrm{par}} = (96.00 - 16.0) / 4 + 16.0 = 36.00\ \mathrm{ms}$:
  $$
  T_{\mathrm{e2e}} = 18.00 + 36.00 = 54.00\ \mathrm{ms} \quad (\text{pass}), \qquad \eta_{\mathrm{par}} = 100\frac{96.00}{4(36.00)} = 66.67\% \quad (\text{pass}).
  $$
- **Link 4 (`probabilistic_memory`):** $k n / m = 7(8\times 10^6)/(80\times 10^6) = 0.700$, giving $p_{\mathrm{fp}} = 100(1 - e^{-0.700})^7 = 0.8194\%$ (**pass**) and $M_{\mathrm{tot}} = 80{,}000{,}000 / 8{,}000{,}000 + 320.0 = 10.0 + 320.0 = 330.0\ \mathrm{MB}$ (**pass**).
- **Link 5 (`software_economics`):** $C_{\mathrm{TCO}} = 320.0 + 310.0 + 150.0 + 0.0 = 780.0\ \mathrm{CU}$ (**pass**) and $\rho_{\mathrm{cov}} = 94.0\%$ (**pass**).

`R_PIPE_1` clears all five synthetic screens cleanly.

## Rehearsal candidate R_PIPE_2

Inputs differing from `R_PIPE_1`: $c_{\mathrm{node}} = 0.75\ \mathrm{ms}$, $c_{\mathrm{edge}} = 0.40\ \mathrm{ms}$, $B = 30.0\ \mathrm{GB/s}$, $I = 4.0\ \mathrm{ops/byte}$, $W = 6.00\ \mathrm{GFLOP}$, $T_\infty = 20.0\ \mathrm{ms}$, $k_{\mathrm{hash}} = 5$, $C_{\mathrm{lic}} = 240.0\ \mathrm{CU}$, $\rho_{\mathrm{cov}} = 82.0\%$.

- **Link 1 (`algorithmic_latency`):** $t_{\mathrm{query}} = 12.00\ \mathrm{ms}$, $t_{\mathrm{graph}} = 16.00\ \mathrm{ms} \implies t_{\mathrm{alg}} = 28.00\ \mathrm{ms}$ (**fails** $> 25.0$) and $u_{\mathrm{frame}} = 70.0\%$ (**fails** $> 65.0\%$).
- **Link 2 (`roofline_memory`):** $P_{\mathrm{att}} = 120.0\ \mathrm{GFLOP/s} \implies t_{\mathrm{kern}} = 50.00\ \mathrm{ms}$ (**fails** $> 40.0$) and $\eta_{\mathrm{roof}} = 37.5\%$ (**fails** $< 50.0\%$).
- **Link 3 (`parallel_schedule`):** $W_{\mathrm{batch}} = 200.0\ \mathrm{ms}$, $T_{\mathrm{par}} = (200.0 - 20.0)/4 + 20.0 = 65.00\ \mathrm{ms} \implies T_{\mathrm{e2e}} = 28.00 + 65.00 = 93.00\ \mathrm{ms}$ (**fails** $> 60.0$), even though $\eta_{\mathrm{par}} = 76.92\%$ passes $\ge 45.0\%$.
- **Link 4 (`probabilistic_memory`):** $k n / m = 0.500 \implies p_{\mathrm{fp}} = 100(1 - e^{-0.500})^5 = 0.9431\%$ (**pass**) and $M_{\mathrm{tot}} = 330.0\ \mathrm{MB}$ (**pass**).
- **Link 5 (`software_economics`):** $C_{\mathrm{TCO}} = 320 + 310 + 150 + 240 = 1020.0\ \mathrm{CU}$ (**fails** $> 900.0$) and $\rho_{\mathrm{cov}} = 82.0\%$ (**fails** $< 90.0\%$).

## Candidate dataset summary

| Candidate | $t_{\mathrm{alg}}$ (ms) | $u_{\mathrm{frame}}$ (%) | $t_{\mathrm{kern}}$ (ms) | $\eta_{\mathrm{roof}}$ (%) | $T_{\mathrm{e2e}}$ (ms) | $\eta_{\mathrm{par}}$ (%) | $p_{\mathrm{fp}}$ (%) | $M_{\mathrm{tot}}$ (MB) | $C_{\mathrm{TCO}}$ (CU) | $\rho_{\mathrm{cov}}$ (%) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_PIPE_1 | 26.80 | 67.0 | 45.00 | 37.5 | 63.30 | 61.64 | 0.8194 | 330.0 | 800.0 | 93.0 | algorithmic_latency, roofline_memory, parallel_schedule |
| P_PIPE_2 | 16.00 | 40.0 | 20.00 | 75.0 | 46.50 | 65.57 | 0.8194 | 310.0 | 820.0 | 95.0 | none |
| P_PIPE_3 | 18.00 | 45.0 | 24.00 | 62.5 | 54.00 | 66.67 | 4.6648 | 358.0 | 730.0 | 84.0 | probabilistic_memory, software_economics |
| P_PIPE_4 | 18.00 | 45.0 | 24.00 | 62.5 | 59.75 | 28.74 | 0.8194 | 530.0 | 1010.0 | 92.0 | parallel_schedule, probabilistic_memory, software_economics |

## Scope and limitations reminder

Only `R_PIPE_1` (rehearsal) and `P_PIPE_2` (evaluation) satisfy all five synthetic screens. Notice how `P_PIPE_3` clears total cost ($730.0\ \mathrm{CU} \le 900.0$) and RAM ($358.0\ \mathrm{MB} \le 512.0$) yet fails both Bloom false-positive ceiling ($4.665\% > 1.00\%$) and property-test coverage ($84.0\% < 90.0\%$), while `P_PIPE_4` clears $60.0\ \mathrm{ms}$ makespan ($59.75\ \mathrm{ms}$) yet fails parallel efficiency ($28.74\% < 45.0\%$), resident RAM ($530.0\ \mathrm{MB}$), and licensed TCO ($1010.0\ \mathrm{CU}$). Passing this desktop algebraic audit never constitutes DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical software certification, production deployment authorization, or academic credit.
