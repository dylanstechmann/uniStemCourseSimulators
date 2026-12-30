# Integrative Systems Pharmacology Design Audit (Synthetic Dossier)

## Learning aims

Individual pharmacokinetic and pharmacodynamic equations rarely decide the viability of a synthetic lead compound in isolation. A molecule can display exquisite low hepatic clearance and $83\%$ oral first-pass survival yet fail catastrophically because $90\%$ of its elimination flows through one inhibitable CYP isoform; another can achieve $80\%$ target occupancy and low DDI fragility yet fail an off-target unbound safety-margin gate by a factor of nearly four. Real systems pharmacology integrates **every scale simultaneously**—from microsomal $CL_{\mathrm{int},u}$ and well-stirred organ extraction through protein binding, multi-organ PBPK timescales, CYP/UGT inhibition fragility, dynamic PK/PD hysteresis, and unbound safety margins—using **independent per-gate pass/fail triage** rather than one misleading composite average.

This capstone module synthesizes Modules 1–15 by executing a complete four-gate computational exposure–response audit over the four synthetic candidates in `labs/adme-tox-dossier-synthetic.csv` (`Compound_X14`, `Probe_L08`, `Analogue_K22`, and `Candidate_D40`), demonstrating why **unbound concentration $C_u(t)$** serves as the single thermodynamic currency uniting all ADME/PK/PD equations, linking short PK half-lives to slow indirect-response biomarker turnover, diagnosing a multi-flaw integrative Case Studio scenario (`Analogue Z-99`), and enforcing explicit non-clinical, non-regulatory teaching-model boundaries.

All compounds (`Compound_X14`, `Probe_L08`, `Analogue_K22`, `Candidate_D40`, `Analogue Z-99`), dossier CSV rows, and design gates are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero human clinical dosing schedules, zero medical or prescribing advice, zero FDA/EMA IND/NDA regulatory pathways, zero commercialization claims, and zero academic credentialing claims.

## Unbound concentration $C_u(t)$ as the unifying systems currency

Step back across the entire 16-module curriculum and inspect the common physical state variable driving every single transport, metabolic, interaction, and pharmacodynamic mechanism:

- **In vitro microsomal/hepatocyte IVIVE (Module 15):** Unbound incubation concentration drives true $CL_{\mathrm{int},u} = k_{\mathrm{dep}} / (C_{\mathrm{mic}} f_{u,\mathrm{inc}})$.
- **Hepatic & renal organ clearance (Modules 7–8):** Unbound blood fraction multiplies $CL_{\mathrm{int}}$ in the well-stirred equation ($CL_H = Q_H f_{u,b} CL_{\mathrm{int}} / (Q_H + f_{u,b} CL_{\mathrm{int}})$) and drives passive glomerular filtration ($CL_{\mathrm{filt}} = f_u\,\mathrm{GFR}$).
- **Protein binding & PBPK tissue distribution (Modules 9–10):** Passive equilibrium equates unbound tissue and plasma pools ($K_{p,uu} = 1$), transmembrane flux responds strictly to unbound gradients $J = PS(f_{u,v} C_v - f_{u,c} C_c)$, and steady-state low-extraction unbound exposure $C_{u,ss} = R_0 / CL_{\mathrm{int}}$ stays invariant to plasma protein displacement!
- **Enzyme inhibition DDIs (Module 11):** Perpetrator inhibition potency enters static and dynamic DDI models strictly through unbound liver-inlet concentration ratio $[I]_u / K_i$ (or $k_{\mathrm{obs}}([I]_u)$).
- **Direct & indirect pharmacodynamics plus off-target margins (Modules 12–13, 15):** Both target receptor occupancy $\theta = C_u / (\mathrm{EC}_{50} + C_u)$ and off-target safety margin $\mathrm{IC}_{50,\mathrm{off}} / C_{\max,u}$ depend strictly on unbound concentration at the site of action.

Whenever an analyst mixes total plasma concentration with unbound potency or forgets $f_{u,\mathrm{inc}}$ or $R_B$, dimensional and thermodynamic consistency breaks across every downstream equation!

## Derivation: four-gate synthetic dossier audit & coupled PK/PD timescale linkage

### 1. Independent four-gate computational screening rules

Evaluate every row in `labs/adme-tox-dossier-synthetic.csv` independently against four simultaneous synthetic teaching gates (nominal hepatic blood flow $Q_H = 90.0\ \mathrm{L/h}$):

1. **Gate 1 — Hepatic first-pass survival ($F_H \ge 40.0\%$):**
   $$
   CL_H = \frac{Q_H\,f_u\,CL_{\mathrm{int}}}{Q_H + f_u\,CL_{\mathrm{int}}}, \qquad F_H = 1 - \frac{CL_H}{Q_H} = \frac{Q_H}{Q_H + f_u\,CL_{\mathrm{int}}} \ge 0.400.
   $$
   Alongside clearance, compute systemic elimination half-life $t_{1/2} = (\ln 2) V_d / CL_H$.
2. **Gate 2 — Static CYP DDI fragility ($\mathrm{AUCR} \le 2.00\text{-fold}$):**
   $$
   \mathrm{AUCR} = \frac{1}{\dfrac{f_{m,\mathrm{cyp}}}{1 + [I]_u / K_i} + (1 - f_{m,\mathrm{cyp}})} \le 2.00.
   $$
3. **Gate 3 — Target receptor occupancy ($\theta_{\mathrm{target}} \ge 75.0\%$):**
   $$
   \theta_{\mathrm{target}} = \frac{C_{\max,u}}{\mathrm{EC}_{50,\mathrm{target}} + C_{\max,u}} \ge 0.750.
   $$
4. **Gate 4 — Unbound off-target safety margin ($\mathrm{Margin} \ge 30.0\text{-fold}$):**
   $$
   \mathrm{Margin} = \frac{\mathrm{IC}_{50,\mathrm{off}}}{C_{\max,u}} \ge 30.0.
   $$

Why must all four gates remain **independent** pass/fail checks rather than being collapsed into one weighted linear score? Because physical failure modes do not cancel each other: a $99\%$ hepatic survival cannot compensate for an $8\text{-fold}$ off-target safety breach, nor can a $40\text{-fold}$ safety margin cure a $3.57\text{-fold}$ DDI vulnerability caused by $f_{m,\mathrm{cyp}} = 0.90$.

### 2. Coupling fast PK washout to slow indirect-response PD turnover

Suppose `Compound_X14` ($t_{1/2,\mathrm{PK}} = 1.848\ \mathrm{h}$) modulates a downstream physiological biomarker whose endogenous degradation rate is slow ($k_{\mathrm{out}} = 0.0500\ \mathrm{h}^{-1}$, natural turnover half-life $t_{1/2,\mathrm{PD}} = \ln 2 / 0.0500 = 13.86\ \mathrm{h}$). Because the timescale ratio $t_{1/2,\mathrm{PD}} / t_{1/2,\mathrm{PK}} \approx 7.5 \gg 1$, plasma concentration peaks and decays rapidly while the biomarker continues to respond slowly—generating pronounced **counter-clockwise hysteresis** and sustained pharmacodynamic duration well beyond plasma washout! Fitting a direct algebraic Hill $E_{\max}$ model to such coupled dynamics would miss both peak delay and post-washout persistence completely.

## Fully worked example

Audit all four synthetic candidates in `labs/adme-tox-dossier-synthetic.csv` step by step ($Q_H = 90.0\ \mathrm{L/h}$ across all four rows):

1. **`Compound_X14` ($f_u = 0.100$, $CL_{\mathrm{int}} = 300.0\ \mathrm{L/h}$, $V_d = 60.0\ \mathrm{L}$, $f_{m,\mathrm{cyp}} = 0.400$, $[I]_u/K_i = 1.50$, $C_{\max,u} = 40.0\ \mathrm{nM}$, $\mathrm{EC}_{50} = 10.0\ \mathrm{nM}$, $\mathrm{IC}_{50,\mathrm{off}} = 1600\ \mathrm{nM}$):**
   - **Gate 1 (Hepatic PK):** $f_u CL_{\mathrm{int}} = 30.0\ \mathrm{L/h} \implies CL_H = (90.0)(30.0) / 120.0 = 22.50\ \mathrm{L/h}$, $F_H = 90.0 / 120.0 = 75.00\%$ (**PASS** $\ge 40\%$), and $t_{1/2} = (\ln 2)(60.0) / 22.50 = 1.848\ \mathrm{h}$.
   - **Gate 2 (DDI):**
     $$
     \mathrm{AUCR}_{\mathrm{X14}} = \frac{1}{\frac{0.400}{1 + 1.50} + 0.600} = \frac{1}{0.160 + 0.600} = \frac{1}{0.760} = 1.316\text{-fold} \qquad (\text{\textbf{PASS}} \le 2.00).
     $$
   - **Gate 3 (Occupancy):** $\theta = 40.0 / (10.0 + 40.0) = 80.00\%$ (**PASS** $\ge 75\%$).
   - **Gate 4 (Margin):** $\mathrm{Margin} = 1600 / 40.0 = 40.00\text{-fold}$ (**PASS** $\ge 30$).
   - **Verdict:** `Compound_X14` is the **unique all-pass synthetic candidate** clearing all four gates simultaneously!

2. **`Probe_L08` ($f_u = 0.200$, $CL_{\mathrm{int}} = 1800.0\ \mathrm{L/h}$, $f_{m,\mathrm{cyp}} = 0.850$, $[I]_u/K_i = 2.00$, $C_{\max,u} = 30.0\ \mathrm{nM}$, $\mathrm{EC}_{50} = 10.0\ \mathrm{nM}$, $\mathrm{IC}_{50,\mathrm{off}} = 1200\ \mathrm{nM}$):**
   - **Gate 1:** $f_u CL_{\mathrm{int}} = 360.0\ \mathrm{L/h} \implies CL_H = 72.00\ \mathrm{L/h}$, $F_H = 90.0 / 450.0 = 20.00\%$ (**FAIL** $< 40\%$).
   - **Gate 2:** $\mathrm{AUCR}_{\mathrm{L08}} = 1 / (0.850 / 3.00 + 0.150) = 1 / 0.43333 = 2.308\text{-fold}$ (**FAIL** $> 2.00$).
   - **Gates 3–4:** Occupancy $75.0\%$ (**PASS**) and margin $40.0\text{-fold}$ (**PASS**).
   - **Redesign priority:** Block metabolic soft spots to cut $CL_{\mathrm{int}}$ and diversify clearance to bring $f_{m,\mathrm{cyp}} < 0.60$.

3. **`Analogue_K22` ($f_u = 0.0500$, $CL_{\mathrm{int}} = 360.0\ \mathrm{L/h}$, $f_{m,\mathrm{cyp}} = 0.900$, $[I]_u/K_i = 4.00$, $C_{\max,u} = 50.0\ \mathrm{nM}$, $\mathrm{EC}_{50} = 12.5\ \mathrm{nM}$, $\mathrm{IC}_{50,\mathrm{off}} = 2000\ \mathrm{nM}$):**
   - **Gate 1:** $f_u CL_{\mathrm{int}} = 18.0\ \mathrm{L/h} \implies CL_H = (90.0)(18.0) / 108.0 = 15.00\ \mathrm{L/h}$, $F_H = 83.33\%$ (**PASS**).
   - **Gate 2:**
     $$
     \mathrm{AUCR}_{\mathrm{K22}} = \frac{1}{\frac{0.900}{1 + 4.00} + 0.100} = \frac{1}{0.180 + 0.100} = \frac{1}{0.280} = 3.571\text{-fold} \qquad (\text{\textbf{FAIL}} > 2.00).
     $$
   - **Gates 3–4:** Occupancy $80.0\%$ (**PASS**) and margin $40.0\text{-fold}$ (**PASS**).
   - **Redesign priority:** Despite the best hepatic clearance in the set, extreme single-pathway $f_{m,\mathrm{cyp}} = 0.90$ fails DDI fragility; add parallel non-CYP or renal clearance.

4. **`Candidate_D40` ($f_u = 0.100$, $CL_{\mathrm{int}} = 225.0\ \mathrm{L/h}$, $f_{m,\mathrm{cyp}} = 0.500$, $[I]_u/K_i = 1.00$, $C_{\max,u} = 80.0\ \mathrm{nM}$, $\mathrm{EC}_{50} = 20.0\ \mathrm{nM}$, $\mathrm{IC}_{50,\mathrm{off}} = 640.0\ \mathrm{nM}$):**
   - **Gate 1:** $CL_H = 18.00\ \mathrm{L/h}$, $F_H = 80.00\%$ (**PASS**).
   - **Gate 2:** $\mathrm{AUCR}_{\mathrm{D40}} = 1 / (0.500 / 2.00 + 0.500) = 1.333\text{-fold}$ (**PASS**).
   - **Gate 3:** Occupancy $80.0\%$ (**PASS**).
   - **Gate 4:** Margin $= 640.0 / 80.0 = 8.000\text{-fold}$ (**FAIL** $< 30$).
   - **Redesign priority:** Improve structural selectivity ($\mathrm{IC}_{50,\mathrm{off}} / \mathrm{EC}_{50}$).

## Regimes and model breakdown

Every integrative systems-pharmacology audit must close with an explicit accounting of model idealizations and strict scope boundaries:

- **Static deterministic screens ignore inter-individual population variability:** Real biological cohorts exhibit log-normal variance in CYP expression (genetic poor vs. ultrarapid metabolizers), organ blood flows, and target receptor density; deterministic mean-value passes do not guarantee tail-percentile safety margins.
- **Unmodeled active metabolites, transporters, and time-dependent auto-inhibition:** A synthetic parent compound passing static parent gates can still fail if a circulating active metabolite accumulates slowly, inhibits hepatic OATP uptake, or acts as a mechanism-based CYP inactivator over repeated exposure.
- **Case Studio identifiability check (`Analogue Z-99`):** As exercised in the ungraded Case Studio prompt (`sppk:case`), whenever an oral-only profile shows an unusually long apparent terminal half-life, tight protein binding ($f_u = 0.02$), and a $10\ \mathrm{h}$ delayed biomarker nadir, an analyst must explicitly resolve flip-flop $(k_a, k_e)$ and $(F, CL)$ structural non-identifiability with an IV reference arm, reject chasing lower $f_u$ alone, and separate $k_{e0}$ link lag from $k_{\mathrm{in}}/k_{\mathrm{out}}$ turnover via multi-dose escalation.
- **Strict non-clinical, non-regulatory teaching boundary:** All compounds, CSV datasets, design gates, and Case Studio dossiers in this course package are `synthetic-original` computational teaching models developed for an AI-assisted personal hobby and learning open-source STEM project. They provide **zero** human clinical dosing schedules, **zero** medical or prescribing advice, **zero** FDA/EMA IND/NDA regulatory submission pathways, **zero** commercialization claims, and **zero** academic credit or HR credentialing.
