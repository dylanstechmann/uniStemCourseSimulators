# Module 14: Cumulative Failure & Evidence Audit — Batch Heterogeneity, Corona Masking & Non-Clinical Limits

**Scope notice:** This module audits synthetic failure cascades, metrological bias, and experimental identifiability limits. It explicitly excludes clinical trial design, human dosing, therapeutic efficacy claims, FDA/EMA regulatory compliance, GMP release criteria, and commercialization.

## Learning objectives

1. Quantify how modest upstream metrology defects (aggregation tails, sparse PEG patches, unwashed burst drug) compound multiplicatively with downstream biological bottlenecks to collapse $Y_{\text{net}}$.
2. Formulate a formal falsification and identifiability audit distinguishing batch-level metrology bias, missing-channel censoring, and confounded biological readout attribution, supported by first-order log-variance sensitivity decomposition.
3. Enforce strict evidence boundaries separating mathematically verified model arithmetic from unmeasured experimental assumptions and out-of-scope clinical/regulatory claims.

## Compounding failure cascades in nanomedicine

Nanocarrier programs rarely fail because a single textbook formula is algebraically wrong; they fail because several modest deviations—each appearing acceptable when inspected in isolation—compound multiplicatively across serial stages while bulk characterization metrics mask tail populations.

Consider a synthetic carrier batch whose nominal target specification sets $d_Z = 80\text{ nm}$, $\text{PDI} \le 0.10$, brush ratio $D/R_F = 0.45$, burst $f_{\text{burst}} \le 0.10$, circulation survival $f_{\text{circ}} = 0.60$, extravasation $f_{\text{extr}} = 0.50$, ligand exposure $f_{\text{exposed}} = 0.85$, and escape yield $Y_{\text{esc}} = 0.25$. Its nominal serial cytosolic yield is:

$$Y_{\text{net,nom}} = (1 - 0.10)(0.60)(0.50)(0.85)(0.25) = 0.05738\ (5.74\%).$$

Now suppose four plausible lot-level defects co-occur:
1. **Aggregation tail ($f_{\text{circ}}: 0.60 \to 0.42$):** A $0.2\%$ number fraction of $300\text{ nm}$ aggregates raises $\text{PDI}$ to $0.38$ and diverts $30\%$ of payload mass into rapidly MPS-cleared particles.
2. **Incomplete PEG brush and Vroman corona ($f_{\text{exposed}}: 0.85 \to 0.35$):** Local mushroom-regime defects admit hard-corona proteins that sterically bury targeting ligands.
3. **Unwashed surface drug ($f_{\text{burst}}: 0.10 \to 0.35$):** Residual surface-adsorbed payload dumps prematurely upon dilution, leaving only $65\%$ carrier-bound.
4. **Endosomal $\text{p}K_a$ mismatch ($Y_{\text{esc}}: 0.25 \to 0.08$):** Acidification fails to trigger efficient $H_{\text{II}}$ membrane disruption before lysosomal maturation.

With $f_{\text{extr}} = 0.50$ unchanged, actual net yield collapses to:

$$Y_{\text{net,deg}} = (1 - 0.35)(0.42)(0.50)(0.35)(0.08) = 0.003822\ (0.382\%).$$

The **collapse factor** is $Y_{\text{net,nom}} / Y_{\text{net,deg}} = 5.738 / 0.3822 = 15.0\times$! Yet a bulk UV–vis drug assay might still report $\text{EE} = 80\%$, and flow cytometry might still measure bright intracellular endosomal fluorescence—hiding a $15$-fold loss of functional cytosolic payload.

## First-Principles Derivation

### Falsification, identifiability, and log-variance uncertainty attribution

When an engineering audit confronts a degraded delivery yield $Y_{\text{net}} = \prod_{i=1}^{5} \phi_i$ (where $\phi_1 = 1 - f_{\text{burst}}$, $\phi_2 = f_{\text{circ}}$, $\phi_3 = f_{\text{extr}}$, $\phi_4 = f_{\text{exposed}}$, $\phi_5 = Y_{\text{esc}}$), a single downstream measurement of $Y_{\text{net}}$ is **structurally non-identifiable**: infinitely many factor tuples $(\phi_1, \dots, \phi_5)$ multiply to the exact same scalar product. Breaking this degeneracy requires separating three mathematically distinct failure and bias classes, each paired with a targeted **falsification test**:

**1. Batch-level metrology bias (estimator distortion):** Occurs when a summary statistic systematically misrepresents the physical population. For example, DLS intensity-weighted $d_Z$ and $\text{PDI}$ respond to $N_i d_i^6$ (Module 12), whereas payload mass scales with $N_i d_i^3$ and particle number scales with $N_i$. Similarly, reporting $\text{EE} = m_{\text{encap}}/m_{\text{feed}}$ when $\text{MBR} = (m_{\text{encap}} + m_{\text{free}})/m_{\text{feed}} \ll 100\%$ leaves an unmeasured mass sink $m_{\text{loss}}$ that could reflect degraded cargo or filter retention.
- *Falsification criterion:* Require $\text{MBR}$ closure within $95\text{–}105\%$ and cross-check $d_Z$ against an orthogonal non-$d^6$-weighted size distribution whenever $\text{PDI} > 0.15$ or bimodal tails are suspected.

**2. Missing-channel censoring (informative missingness):** Occurs when a failed or out-of-range instrument reading (such as an unvalidated electrophoresis cell returning a blank $\zeta$ field) is silently imputed—especially zero-filled as `0.0 mV`—or dropped without propagating bounds. Coercing missing $\zeta$ to `0.0 mV` invents a zero-charge physical claim (implying complete loss of electrostatic repulsion, $V_{\text{elec}} = 0$) and corrupts cohort averages.
- *Falsification criterion:* Enforce explicit missingness flags (`unknown` / `unvalidated`) and propagate worst-case interval bounds rather than point imputation.

**3. Confounded biological readout attribution (surrogate collapse):** Occurs when an upstream proxy is equated with a downstream stage—for instance, equating protein-free PBS receptor binding ($f_{\text{exposed,buffer}} \approx 1$) with serum exposure ($f_{\text{exposed,serum}}$), or equating total cellular dye fluorescence (which sums intact endosomal puncta plus escaped cytosolic cargo, $I_{\text{cell}} \propto C_{\text{endo}} + C_{\text{cyto}}$) with functional cytosolic bioavailability ($Y_{\text{esc}} = C_{\text{cyto}} / C_0$). Because $Y_{\text{esc}}$ is often $1\text{–}5\%$, over $95\%$ of total cell fluorescence can arise from trapped, non-functional endosomal cargo!
- *Falsification criterion:* Require orthogonal stage-isolating controls (serum-incubated competitive binding assays plus scrambled-ligand controls for $f_{\text{exposed}}$; functional cytosolic translation/activity reporters or split-reporter complementation assays for $Y_{\text{esc}}$).

### First-order log-variance propagation across serial stages

To rank which unmeasured parameter dominates uncertainty in $Y_{\text{net}}$, take differentials of $\ln Y_{\text{net}} = \sum_{i=1}^{5} \ln \phi_i$:

$$\frac{dY_{\text{net}}}{Y_{\text{net}}} = \sum_{i = 1}^{5} \frac{d\phi_i}{\phi_i} = -\frac{df_{\text{burst}}}{1 - f_{\text{burst}}} + \frac{df_{\text{circ}}}{f_{\text{circ}}} + \frac{df_{\text{extr}}}{f_{\text{extr}}} + \frac{df_{\text{exposed}}}{f_{\text{exposed}}} + \frac{dY_{\text{esc}}}{Y_{\text{esc}}}.$$

Assuming independent stage fractional uncertainties $\delta_i \equiv \sigma_{\phi_i} / \mu_{\phi_i}$ (with retention-stage uncertainty $\delta_1 = \sigma_{f_{\text{burst}}} / (1 - f_{\text{burst}})$), first-order error propagation yields the total relative variance and fractional variance share $S_k$ attributable to stage $k$:

$$\left(\frac{\sigma_{Y_{\text{net}}}}{Y_{\text{net}}}\right)^2 = \sum_{i = 1}^{5} \delta_i^2, \qquad S_k \equiv \frac{\delta_k^2}{\sum_{i = 1}^{5} \delta_i^2}.$$

Because variances add as **squares**, a single poorly constrained biological parameter with $\delta_5 = 0.40$ ($\delta_5^2 = 0.160$) contributes $25\times$ more uncertainty variance than a well-measured physical parameter with $\delta_1 = 0.08$ ($\delta_1^2 = 0.0064$). Spending engineering effort tightening $\delta_1$ from $8\%$ to $2\%$ barely changes overall confidence if corona masking ($\delta_4 = 0.35$) and endosomal escape ($\delta_5 = 0.40$) remain unmeasured—together those two stages account for $\frac{0.1225 + 0.1600}{0.3514} = 80.4\%$ of total log-variance!

## Three-tier evidence classification boundary

Every quantitative nanomedicine dossier audit must explicitly partition claims into three non-overlapping categories:
1. **Mathematically verified within the stated model:** Checking algebraic closure such as $\text{AUC} = A/\alpha + B/\beta$, $D = \sigma^{-1/2}$ versus $R_F$, Renkin–Pappenheimer $D_{\text{eff}}/D_0$ for $\lambda < 1$, and $\text{MBR}$ recovery.
2. **Model-sensitive and empirically unmeasured:** Inferring serum $f_{\text{exposed}}$ from buffer-only binding, claiming cytosolic delivery from bulk cellular uptake fluorescence, or extrapolating Higuchi kinetics beyond $F = 0.60$.
3. **Strictly out-of-scope:** Any extrapolation from synthetic preclinical models to human dosing, Phase I–III clinical trial design, FDA/EMA regulatory approval pathways, GMP manufacturing release limits, or commercialization.

## Quantitative Scaling & Design Trade-Off Table

Audit taxonomy linking failure class, mathematical signature, variance impact, and falsification requirement in synthetic dossiers.

| Audit Failure Class | Concrete Synthetic Example | Mathematical Distortion / Bias | Log-Variance or Yield Impact | Required Falsification Check |
| --- | --- | --- | --- | --- |
| Batch-level metrology bias | $0.1\%$ $300\text{ nm}$ aggregate in $60\text{ nm}$ batch; $\text{MBR} = 75\%$ | Rayleigh $I \propto d^6$ inflates $d_Z$ $4\times$; $25\%$ unrecovered mass $m_{\text{loss}}$ | Masks MPS-cleared tail and biases apparent $\text{D/L}$ and $\text{EE}$ | Orthogonal non-$d^6$ sizing + strict $\text{MBR} \in [95\%, 105\%]$ closure |
| Missing-channel censoring | Unvalidated electrophoresis cell coerced to $\zeta = 0.0\text{ mV}$ | Fabricates $\psi_0 = 0 \implies V_{\text{elec}} = 0$ in DLVO barrier | Corrupts cohort averages and false-fails charge screens | Preserve explicit `unknown` tag; propagate interval bounds |
| Model-domain violation | Higuchi $k_H t^{1/2}$ fitted to $F = 0.92$; $\text{AUC} = \frac{A+B}{\alpha+\beta}$ | Violates semi-infinite boundary ($F \le 0.60$) and linear integration | Underestimates terminal exposure $3\times$ in Lot `NM-FAIL-09` | Restrict Higuchi/KP to $F_{\text{matrix}} \le 0.60$; integrate $A/\alpha + B/\beta$ |
| Confounded readout attribution | PBS buffer binding for $f_{\text{exposed}}$; bulk fluorescence for $Y_{\text{esc}}$ | Conflates $C_{\text{endo}} + C_{\text{cyto}}$ with $C_{\text{cyto}}$ alone | Contributes $>80\%$ of total log-variance when $\delta_4 = 0.35, \delta_5 = 0.40$ | Serum-corona competitive control + functional cytosolic reporter |
| Scope-boundary breach | Scaling synthetic preclinical $\text{AUC}$ to human Phase I dose | Invalid cross-species and non-clinical extrapolation | Invalidates dossier governance regardless of arithmetic accuracy | Hard rejection of human dosing, clinical, regulatory, and GMP claims |

## Common mistakes

- Blaming a $15$-fold net delivery collapse on a single defect when four moderate multiplicative shifts acted concurrently.
- Treating low-salt, protein-free colloidal stability or buffer-only receptor binding as falsification evidence against Vroman corona masking in serum.
- Zero-filling or silently dropping unvalidated metrology cells instead of flagging missing channels explicitly as `unknown`.
- Spending resources over-optimizing a tightly constrained upstream stage ($\delta_1 = 0.08$) while unmeasured corona and escape stages carry $>80\%$ of total log-variance.

## Comparator link

Compare systems failure auditing and biomaterials-tissue evidence limits with [MIT OCW 20.380J](https://ocw.mit.edu/courses/20-380j-biological-engineering-design-spring-2010/pages/syllabus/) and [MIT OCW 20.441J](https://ocw.mit.edu/courses/20-441j-biomaterials-tissue-interactions-fall-2009/pages/syllabus/).
