# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` data from `assignments/capstone-rehearsal.csv` and summarizes the verified per-link screening outcomes for `assignments/capstone-candidates.csv`. Learners can use these explicit intermediate calculations to verify their own five-link audit scripts step by step. All values represent strictly benign, abstract synthetic model scaffold binders and research enzymes; this worked example is formative, unreviewed, non-clinical, and non-GMP, with zero wet-lab, therapeutic, or regulatory claims.

## Five synthetic screening thresholds

1. **Thermal stability margin at $310.0\ \mathrm{K}$ (Link 1):** $T_m \ge 320.0\ \mathrm{K}$ (otherwise `stability-unfolded`), $T_m \ge 335.0\ \mathrm{K}$, and Gibbs-Helmholtz unfolding free energy $\Delta G_u(310.0\ \mathrm{K}) \ge 15.0\ \mathrm{kJ/mol}$ (otherwise `stability`).
2. **SPR affinity & kinetic residence half-life (Link 2):** $K_D = (k_{\mathrm{off}} / k_{\mathrm{on}}) \times 10^{9} \le 25.0\ \mathrm{nM}$ AND $t_{1/2} = \ln 2 / k_{\mathrm{off}} \ge 100.0\ \mathrm{s}$ (otherwise `affinity-kinetics`).
3. **Structure-prediction confidence audit (Link 3):** Both `plddt_core` and `pae_interface_A` non-blank (otherwise `missing-structure-audit`), `plddt_core >= 80.0` (otherwise `low-plddt`), and `pae_interface_A <= 8.0` $\text{\AA}$ (if `plddt_core >= 80.0` and `pae_interface_A > 8.0`, flag `hinge-pae-trap`).
4. **Soluble expression & reagent yield (Link 4):** $f_{\mathrm{sol}} \ge 0.25$ (otherwise `aggregation-collapsed`), $f_{\mathrm{sol}} \ge 0.50$, and $Y_{\mathrm{sol}} = Y_{\mathrm{tot}}\,f_{\mathrm{sol}} \ge 80.0\ \mathrm{mg/L}$ (otherwise `solubility`).
5. **Virtual-screening enrichment & decoy audit (Link 5):** `top1_actives` non-blank (otherwise `missing-enrichment`), `decoy_status == "property-matched"` (otherwise `decoy-biased`), and $\mathrm{EF}_{1\%} = (n_{\mathrm{act},1\%} / N_{\mathrm{sel}}) / (N_{\mathrm{act}} / N_{\mathrm{tot}}) \ge 20.0$ (otherwise `low-enrichment`).

## Rehearsal design R_ENG_1

- **Link 1 (Thermal stability):** $T_m = 345.0\ \mathrm{K}$, $\Delta H_m = 300.0\ \mathrm{kJ/mol}$, $\Delta C_p = 4.50\ \mathrm{kJ/(mol \cdot K)}$. At $T = 310.0\ \mathrm{K}$: $300.0(1 - 310/345) = 30.435\ \mathrm{kJ/mol}$; heat-capacity curvature term $4.50[35.0 - 310.0\ln(345/310)] = 4.50(1.8386) = 8.274\ \mathrm{kJ/mol} \implies \Delta G_u(310) = 22.161\ \mathrm{kJ/mol} \ge 15.0$ and $T_m = 345.0 \ge 335.0\ \mathrm{K}$ (pass).
- **Link 2 (SPR affinity & kinetics):** $k_{\mathrm{on}} = 250{,}000\ \mathrm{M^{-1}s^{-1}}$, $k_{\mathrm{off}} = 0.0040\ \mathrm{s}^{-1} \implies K_D = 16.00\ \mathrm{nM} \le 25.0$ and $t_{1/2} = 0.69315 / 0.0040 = 173.29\ \mathrm{s} \ge 100.0\ \mathrm{s}$ (pass).
- **Link 3 (Structure confidence):** `plddt_core = 91.5 >= 80.0` and `pae_interface_A = 4.2 <= 8.0` $\text{\AA}$ (pass).
- **Link 4 (Soluble yield):** $Y_{\mathrm{tot}} = 200.0\ \mathrm{mg/L}$, $f_{\mathrm{sol}} = 0.75 \implies Y_{\mathrm{sol}} = 150.0\ \mathrm{mg/L} \ge 80.0$ and $f_{\mathrm{sol}} \ge 0.50$ (pass).
- **Link 5 (Screening enrichment):** `decoy_status = property-matched`, $\mathrm{EF}_{1\%} = (30 / 100) / (100 / 10{,}000) = 30.00 \ge 20.0$ (pass).

**Result for `R_ENG_1`:** passes all five synthetic engineering screens (`0` failed links).

## Rehearsal design R_ENG_2

- **Link 1 (Thermal stability):** $T_m = 342.0\ \mathrm{K}$, $\Delta H_m = 290.0$, $\Delta C_p = 4.50 \implies \Delta G_u(310) = 27.135 - 4.50(1.5462) = 20.177\ \mathrm{kJ/mol} \ge 15.0$ (pass).
- **Link 2 (SPR affinity & kinetics):** $k_{\mathrm{on}} = 400{,}000\ \mathrm{M^{-1}s^{-1}}$, $k_{\mathrm{off}} = 0.0050\ \mathrm{s}^{-1} \implies K_D = 12.50\ \mathrm{nM} \le 25.0$ and $t_{1/2} = 138.63\ \mathrm{s} \ge 100.0\ \mathrm{s}$ (pass).
- **Link 3 (Structure confidence):** `plddt_core = 92.0 >= 80.0`, yet `pae_interface_A = 19.5 > 8.0` $\text{\AA}$ (fail `hinge-pae-trap`).
- **Link 4 (Soluble yield):** $Y_{\mathrm{tot}} = 180.0\ \mathrm{mg/L}$, $f_{\mathrm{sol}} = 0.40 < 0.50 \implies Y_{\mathrm{sol}} = 72.0\ \mathrm{mg/L} < 80.0$ (fail `solubility`).
- **Link 5 (Screening enrichment):** nominal $\mathrm{EF}_{1\%} = 58.00$, yet `decoy_status = property-mismatched` (fail `decoy-biased`).

**Result for `R_ENG_2`:** fails three links (`hinge-pae-trap`, `solubility`, `decoy-biased`) while passing Links 1 and 2.

## Candidate reconciliation summary (`assignments/capstone-candidates.csv`)

| Candidate | $\Delta G_u(310)$ ($\mathrm{kJ/mol}$) & $T_m$ | $K_D$ ($\mathrm{nM}$) & $t_{1/2}$ ($\mathrm{s}$) | pLDDT & PAE ($\text{\AA}$) | $Y_{\mathrm{sol}}$ ($\mathrm{mg/L}$) & $f_{\mathrm{sol}}$ | $\mathrm{EF}_{1\%}$ & Decoy status | Screens failed |
|---|---|---|---|---|---|---|
| `P_ENG_1` | $24.801$ ($348.0\ \mathrm{K}$) | $10.00$ ($231.05\ \mathrm{s}$) | $93.0$, $3.8$ | $176.0$ ($0.80$) | $34.00$ (`property-matched`) | none |
| `P_ENG_2` | $21.334$ ($344.0\ \mathrm{K}$) | $15.00$ ($46.21\ \mathrm{s}$) | $89.5$, $16.4$ | $114.0$ ($0.60$) | $26.00$ (`property-matched`) | `affinity-kinetics`, `hinge-pae-trap` |
| `P_ENG_3` | $12.367$ ($330.0\ \mathrm{K}$) | $17.50$ ($198.04\ \mathrm{s}$) | $88.0$, $5.1$ | $112.0$ ($0.64$) | $62.00$ (`property-mismatched`) | `stability`, `decoy-biased` |
| `P_ENG_4` | $19.008$ ($340.0\ \mathrm{K}$) | $18.00$ ($154.03\ \mathrm{s}$) | $86.0$, missing | $36.0$ ($0.15$, collapsed) | missing (`missing-benchmark-split`) | `aggregation-collapsed`, `missing-structure-audit`, `missing-enrichment` |

## Engineering boundary and hygiene notes

Notice `P_ENG_2`: equilibrium $K_D = 15.00\ \mathrm{nM}$ looks strong, yet fast dissociation ($k_{\mathrm{off}} = 0.0150\ \mathrm{s}^{-1}$) drops residence half-life to $46.21\ \mathrm{s} < 100.0\ \mathrm{s}$, while high local `plddt_core = 89.5` masks an uncertain interface (`pae_interface_A = 16.4` $\text{\AA}$). Meanwhile, `P_ENG_3` illustrates why decoy-inflated $\mathrm{EF}_{1\%} = 62.00$ must be rejected alongside weak stability ($\Delta G_u(310) = 12.367\ \mathrm{kJ/mol}$, $T_m = 330.0\ \mathrm{K}$). Finally, `P_ENG_4` separates severe inclusion-body precipitation (`f_sol = 0.15 < 0.25` $\implies$ `aggregation-collapsed`) and preserves missing `pae_interface_A` and `top1_actives` fields cleanly without silent imputation. All findings remain strictly synthetic, benign, non-clinical, and non-GMP.
