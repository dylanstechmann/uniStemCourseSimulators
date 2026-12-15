# Virtual Lab: Coupled Spectroscopy & Catalytic-Yield Mass-Balance Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Organic Chemistry II: Synthesis, Catalysis & Spectroscopic Analysis (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every compound, elemental count, isotopic percentage, IR wavenumber, catalytic loading, and molar recovery in [spectroscopy-catalysis-traces.csv](/api/v1/courses/organic-chemistry-2/resources/labs/spectroscopy-catalysis-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is an experimental measurement, wet-lab spectrometer calibration, or clinical claim.

## 1. Analytical Question and Learning Objectives

Modern synthetic organic verification pairs spectroscopic structure constraints (elemental degree of unsaturation, MS isotopic envelopes, and carbonyl IR stretching wavenumbers) with quantitative catalytic mass-balance accounting (isolated product, recovered starting material, identified byproduct, turnover number TON, and turnover frequency TOF). Across synthetic records `OC01` through `OC06`, how do we verify whether mass balances close, detect unrecorded isotopic channels without silent zero-imputation, and compute catalyst efficiency?

By completing this virtual lab, you will:
1. Compute formula Double Bond Equivalents ($\text{DBE}$) and reconcile MS $M+1 / M+2$ isotopic ratios and IR carbonyl wavenumbers against elemental compositions.
2. Preserve missing isotopic channels (`OC05` blank `ms_m_plus_2_pct`) as unrecorded rather than imputing zero halogen content.
3. Audit catalytic mass balances (`isolated_product_mmol + recovered_substrate_mmol + byproduct_mmol` vs. `substrate_mmol`), flag discrepancies (`OC04`), and compute $\text{TON}$ and $\text{TOF}$.

## 2. Dataset and Data Dictionary

Download [spectroscopy-catalysis-traces.csv](/api/v1/courses/organic-chemistry-2/resources/labs/spectroscopy-catalysis-traces.csv) and work on a preserved copy. Confirm there are **6** unique rows (`OC01`–`OC06`) and **18** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_compound` | string | Synthetic record and compound identifiers (`SynthKetone-A1..SynthEnone-F6`) |
| `data_status` | string | Must remain `synthetic-original` |
| `c_atoms`, `h_atoms`, `n_atoms`, `o_atoms`, `halogen_atoms` | count | Elemental formula counts for $\text{C}_c\text{H}_h\text{N}_n\text{O}_o\text{X}_x$ |
| `ms_m_plus_1_pct`, `ms_m_plus_2_pct` | $\%$ of $M$ | Synthetic MS isotopic peak intensities; blank in `OC05` means unrecorded |
| `ir_c_o_cm_inv` | $\text{cm}^{-1}$ | Synthetic IR carbonyl stretching wavenumber |
| `substrate_mmol`, `cat_mol_pct` | $\text{mmol}$, $\text{mol}\%$ | Initial substrate loading and catalyst mole percentage ($x_{\text{cat}} = \text{cat\_mol\_pct}/100$) |
| `isolated_product_mmol`, `recovered_substrate_mmol`, `byproduct_mmol` | $\text{mmol}$ | Product, unreacted substrate, and characterized byproduct molar inventories |
| `reaction_time_h` | $\text{h}$ | Nominal synthetic reaction duration for $\text{TOF}$ calculation |
| `evidence_status` | string | `complete`, `mass-balance-discrepancy`, or `ms-m2-channel-unrecorded` |

## 3. Governing Equations

1. **Degree of Unsaturation (DBE):**
   $$\text{DBE} = c + 1 - \frac{h}{2} - \frac{x}{2} + \frac{n}{2}.$$
2. **MS Carbon Check ($M+1$):**
   $$n_{C,\text{est}} = \frac{\text{ms\_m\_plus\_1\_pct}}{1.10}.$$
3. **Mass-Balance Closure & Unrecovered Deficit:**
   $$n_{\text{accounted}} = n_{\text{prod}} + n_{\text{rec}} + n_{\text{byprod}}, \qquad \Delta n_{\text{unrec}} = n_{\text{sub},0} - n_{\text{accounted}}.$$
4. **Catalyst Loading, Yield, TON & TOF:**
   $$n_{\text{cat}} = n_{\text{sub},0} \cdot \frac{\text{cat\_mol\_pct}}{100}, \qquad \text{TON} = \frac{n_{\text{prod}}}{n_{\text{cat}}}, \qquad \text{TOF} = \frac{\text{TON}}{t_{\text{reaction}}}.$$

## 4. Worked Reconciliation of Record `OC01`

For `OC01` (`SynthKetone-A1`, $\text{C}_8\text{H}_{10}\text{O}$):
- **DBE & MS:** $\text{DBE} = 8 + 1 - 10/2 = 4.0$ (consistent with an aromatic ring or conjugated enone/ring). Predicted $M+1 = 8 \times 1.10\% = 8.80\%$ (matches `ms_m_plus_1_pct = 8.80`), and low $M+2 = 0.25\%$ confirms zero $\text{Cl}/\text{Br}$ (`halogen_atoms = 0`).
- **Mass Balance:** $n_{\text{accounted}} = 8.40 + 1.10 + 0.50 = 10.00\text{ mmol} = n_{\text{sub},0}$ ($\Delta n_{\text{unrec}} = 0.00\text{ mmol}$, closed balance).
- **Catalysis:** $n_{\text{cat}} = 10.0 \times (1.0 / 100) = 0.100\text{ mmol}$. Thus $\text{TON} = 8.40 / 0.100 = 84.0$, and $\text{TOF} = 84.0 / 4.0\text{ h} = 21.0\text{ h}^{-1}$ ($84.0\%$ isolated yield).

## 5. Analysis Sequence and Self-Check

1. Recompute $\text{DBE}$ and $n_{C,\text{est}}$ across `OC01`–`OC06`. Inspect `OC02` ($M+2 = 97.30\%$, $1$ Br) vs. `OC03` ($M+2 = 32.00\%$, $1$ Cl), and confirm why `OC05` must remain flagged as `ms-m2-channel-unrecorded` rather than assuming zero halogens from a blank cell.
2. Audit molar mass balances for all six rows and identify why `OC04` (`SynthLactone-D4`) fails closure ($6.10 + 1.40 + 0.70 = 8.20\text{ mmol}$ vs. $10.00\text{ mmol}$ initial substrate, leaving $1.80\text{ mmol}$ unrecovered mass—such as volatile loss, oligomeric tar, or misweighed aliquot).
3. Compute $\text{TON}$ and $\text{TOF}$ across all six rows and complete the formative checks in **Practice gradebook** (`Virtual lab: coupled spectroscopy & catalytic-yield mass-balance reconciliation`).

## 6. Limits and Provenance

All spectral envelopes and molar recoveries are synthetic teaching numbers with zero experimental noise, zero baseline drift, and zero wet-lab workup instructions. Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [OpenStax 13.1](https://openstax.org/books/organic-chemistry/pages/13-1-nuclear-magnetic-resonance-spectroscopy). Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
