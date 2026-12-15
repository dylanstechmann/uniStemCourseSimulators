# Case Analysis: Model Discrimination, Assay Artifacts, and Parameter Identifiability in Synthetic Medicinal Chemistry

**Course:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Non-Uniqueness and Degeneracy in Biochemical and ADME Models

Matching a single scalar assay readout rarely identifies underlying molecular parameters uniquely. Across enzymology, covalent kinetics, and ADME assays, distinct physical mechanisms yield identical apparent numbers at a single experimental setting:

1. **Morrison tight-binding vs. classical weak-binding degeneracy:** At a single enzyme concentration $[E]_T = 40.0\text{ nM}$, a tight-binding ligand with $K_i^{\text{app}} = 5.0\text{ nM}$ yields $\text{IC}_{50} = K_i^{\text{app}} + [E]_T/2 = 25.0\text{ nM}$, which is numerically identical to a classical non-depleted inhibitor with $K_i^{\text{app}} = 25.0\text{ nM}$ and negligible $[E]_T$. Diluting $[E]_T$ tenfold ($40.0 \to 4.0\text{ nM}$) separates them: the classical $\text{IC}_{50}$ stays at $25.0\text{ nM}$ whereas the tight-binder $\text{IC}_{50}$ drops to $7.0\text{ nM}$!
2. **Competitive vs. uncompetitive Cheng–Prusoff degeneracy:** At $[S] = K_m$, a competitive binder with $K_i = 10.0\text{ nM}$ gives $\text{IC}_{50} = 10.0(1 + 1) = 20.0\text{ nM}$, identical to an uncompetitive binder with $K_i' = 10.0\text{ nM}$ giving $\text{IC}_{50} = 10.0(1 + K_m/[S]) = 20.0\text{ nM}$! Raising substrate to $[S] = 5\,K_m$ forces competitive $\text{IC}_{50}$ up to $60.0\text{ nM}$ while driving uncompetitive $\text{IC}_{50}$ down to $12.0\text{ nM}$.
3. **Microsomal $CL_{\text{int}}$ vs. $f_{u,\text{inc}}$ degeneracy:** Measuring apparent $t_{1/2}$ at a single microsomal protein concentration $C_{\text{prot}}$ confounds genuine CYP turnover with nonspecific lipid partitioning. Varying $C_{\text{prot}}$ (or measuring $f_{u,\text{inc}}$ by equilibrium dialysis) breaks the degeneracy because true unbound clearance $CL_{\text{int,u}}$ stays invariant across $C_{\text{prot}}$ once $f_{u,\text{inc}}$ is corrected.
4. **Slow-binding reversible vs. irreversible covalent inhibition:** Both suppress activity progressively over pre-incubation time; rapid **jump dilution** ($100\times$ dilution into excess substrate) recovers activity at rate $k_{\text{off}}$ for reversible binders while irreversible covalent adducts remain permanently inactivated.

## 2. Diagnostic Signatures in Trace Reconciliation

When auditing synthetic tables such as `labs/sar-adme-traces.csv`, enforce three integrity rules:
- **Kinetic consistency checks:** When `recorded_ki_nM` exceeds competitive $\text{IC}_{50}/(1 + [S]/K_m)$, suspect noncompetitive/uncompetitive behavior, slow-onset pre-incubation mismatch, or Morrison $[E]_T$ depletion rather than blindly overwriting the discrepancy.
- **Blank channel preservation:** An unrecorded acceptor concentration (`MC05`) indicates missing experimental evidence rather than zero permeability.
- **Series correlation:** Analogs within the same congeneric scaffold series share systematic core descriptors and cannot be treated as independent observations in variance calculations.

## 3. Worked Example: Breaking Two Assay Degeneracies

Consider two hypotheses matching $\text{IC}_{50} = 30.0\text{ nM}$ at $[E]_T = 40.0\text{ nM}$ (with $[S] = K_m$):
- **Hypothesis H1 (tight-binding):** $K_i^{\text{app}} = 10.0\text{ nM}$, so $\text{IC}_{50} = 10.0 + 40.0/2 = 30.0\text{ nM}$.
- **Hypothesis H2 (classical):** $K_i^{\text{app}} = 30.0\text{ nM}$ with negligible enzyme depletion.

Upon diluting enzyme $10\times$ to $[E]_T = 4.0\text{ nM}$:
- **H1 predicts:** $\text{IC}_{50,\text{H1}} = 10.0 + 4.0/2 = 12.0\text{ nM}$.
- **H2 predicts:** $\text{IC}_{50,\text{H2}} = 30.0\text{ nM}$, opening an unambiguous $18.0\text{ nM}$ ($2.50\times$) gap!

Similarly, for a competitive inhibitor ($K_i = 15.0\text{ nM}$) versus an uncompetitive inhibitor ($K_i' = 15.0\text{ nM}$) matched at $[S] = K_m$ ($\text{IC}_{50} = 30.0\text{ nM}$), probing at $[S] = 4\,K_m$ yields $75.0\text{ nM}$ vs. $18.75\text{ nM}$.

## 4. Scope Exclusions and Honest Limits

This case analysis addresses mathematical parameter identifiability and biochemical assay artifact discrimination across idealized synthetic equations. It makes no clinical translation claims, FDA or EMA regulatory submissions, wet-lab synthesis procedures, commercial distribution assessments, or human dosing recommendations.
