# Passage Traceability Ledgers, Multi-Table Lot Joins, and Contaminant Attribution Odds

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative instructional reading using synthetic pedagogical models; provides no wet-lab culture recipe, bench SOP, GMP/GLP quality-system certification, 21 CFR Part 11 validation, or clinical cell-bank release procedure.

## 1. Conceptual Overview: Provenance Graphs and Quantitative Root-Cause Triage

Long-term human pluripotent stem-cell (hPSC) work generates branching trees of flasks, plates, and cryovials derived from Master Cell Bank (MCB) and Working Cell Bank (WCB) stocks, fed across months by overlapping batches of basal media, recombinant matrices, and dissociation reagents. When an unexpected contamination cluster, spontaneous differentiation surge, or growth slowdown emerges across several vessels, informal troubleshooting from memory falls prey to availability bias.

Replacing ad hoc notebooks with formal relational provenance tables turns troubleshooting into deterministic audit math. This reading derives from first principles (1) directed acyclic graph (DAG) invariants and path-wise cumulative PDL conservation, (2) relational multi-table joins generating $2 \times 2$ reagent-lot contingency tables, (3) exact algebraic divergence between Relative Risk ($\text{RR}$) and Odds Ratio ($\text{OR}$), (4) Woolf log-odds confidence intervals and attributable risk fractions, and (5) ALCOA+ append-only discrepancy preservation.

## 2. First-Principles Derivation: Lineage DAG Conservation and Reconciliation Residuals

Model every cell-bank cryovial, passaged vessel, and terminated dish as a node $u$ in a directed graph $G = (V, E)$, where a directed edge $(u \to v)$ records biological transfer (thaw, subculture split, or cryopreservation freeze). Valid biological provenance enforces three strict **directed acyclic graph (DAG)** invariants:
1. **Unique immutable identifiers:** Every vessel or cryovial receives a globally unique node ID that is never recycled after disposal.
2. **Strict temporal topological ordering:** Every directed edge $(u \to v)$ satisfies $t(u) < t(v)$, making directed cycles mathematically impossible (a WCB vial can never appear as an ancestor of its own parent MCB).
3. **Branch completeness:** Aborted, contaminated, or discarded passages remain archived as terminal leaf nodes rather than deleted, preserving the denominator needed for outbreak attribution.

Along any valid lineage path $u_0 \to u_1 \to \cdots \to u_k$ originating from a characterized stock at $\text{PDL}_0$, cumulative **Population Doubling Level** and cell-mass transfers obey exact path-wise conservation:

$$\text{PDL}_k = \text{PDL}_0 + \sum_{j=1}^{k} \log_2\!\left(\frac{N_{f,j}}{N_{0,j}}\right), \qquad N_{0,j+1} = \frac{N_{f,j}}{S_j},$$

where $N_{0,j}$ and $N_{f,j}$ are viable seeded and harvested counts in passage $j$, and $S_j$ is the volumetric split ratio into child vessel $j + 1$. Comparing a manually logged $\text{PDL}_{j,\text{logged}}$ against the recursive prediction defines the **audit reconciliation residual**:

$$\varepsilon_j = \text{PDL}_{j,\text{logged}} - \left[\text{PDL}_{j-1} + \log_2\!\left(\frac{N_{f,j}}{N_{0,j}}\right)\right].$$

A non-zero residual $|\varepsilon_j| > 0$ immediately flags an arithmetic mistake, omitted passage node, or unrecorded attachment correction without erasing the raw counts that expose it.

## 3. First-Principles Derivation: Multi-Table Lot Joins, RR vs. OR Divergence, and Woolf Uncertainty

### 3.1 Normalized Schema and $2 \times 2$ Exposure Assembly

To screen candidate reagent defects systematically, join three normalized relational tables on their foreign keys:
- **Vessel Observations** (`vessel_id`, `parent_id`, `event_outcome`, `operator_id`, `incubator_shelf`, `timestamp`),
- **Preparation / Feeding Events** (`prep_id`, `vessel_id`, `lot_id`, `prep_timestamp`),
- **Received Material Lots** (`lot_id`, `reagent_type`, `vendor_batch`, `receipt_date`).

For any suspect material lot $X$ compared against alternative control lot(s) within the same time window, aggregating unique vessel outcomes produces a $2 \times 2$ contingency table:

| Exposure status | Outcome positive ($+$) | Outcome negative ($-$) | Row total | Attack rate |
| --- | ---: | ---: | ---: | --- |
| Exposed to Lot $X$ | $a$ | $b$ | $a + b$ | $\text{AR}_+ = a / (a + b)$ |
| Unexposed to Lot $X$ | $c$ | $d$ | $c + d$ | $\text{AR}_- = c / (c + d)$ |

### 3.2 Exact Algebraic Link Between Relative Risk and Odds Ratio

The exposed and unexposed attack rates define the **Relative Risk** ($\text{RR}$) and **Attributable Fraction Among Exposed** ($\text{AF}_e$):

$$\text{RR} = \frac{\text{AR}_+}{\text{AR}_-} = \frac{a/(a + b)}{c/(c + d)}, \qquad \text{AF}_e = \frac{\text{AR}_+ - \text{AR}_-}{\text{AR}_+} = \frac{\text{RR} - 1}{\text{RR}}.$$

Separately, converting each attack probability into event odds, $\text{Odds}_+ = \frac{\text{AR}_+}{1 - \text{AR}_+} = \frac{a}{b}$ and $\text{Odds}_- = \frac{\text{AR}_-}{1 - \text{AR}_-} = \frac{c}{d}$, gives the **Odds Ratio** ($\text{OR}$):

$$\text{OR} = \frac{\text{Odds}_+}{\text{Odds}_-} = \frac{a \, d}{b \, c}.$$

Dividing $\text{OR}$ by $\text{RR}$ derives the exact algebraic identity relating the two measures:

$$\text{OR} = \frac{\text{AR}_+ / (1 - \text{AR}_+)}{\text{AR}_- / (1 - \text{AR}_-)} = \text{RR} \, \left(\frac{1 - \text{AR}_-}{1 - \text{AR}_+}\right).$$

This identity resolves a frequent analytical misconception: $\text{OR} \approx \text{RR}$ **only under the rare-outcome limit** ($\text{AR}_+, \text{AR}_- \ll 1$, so $(1 - \text{AR}_-)/(1 - \text{AR}_+) \approx 1$). Whenever a lot defect causes high failure rates ($\text{AR}_+ \to 1$), $(1 - \text{AR}_+)$ shrinks dramatically and $\text{OR}$ amplifies far beyond $\text{RR}$—for instance, $\text{AR}_+ = 90\%$ vs. $\text{AR}_- = 10\%$ produces $\text{RR} = 9.0$ yet $\text{OR} = 9.0 \times (0.90 / 0.10) = 81.0$!

### 3.3 Woolf Log-Odds Variance and Confidence Bounds

Small laboratory cohorts ($10\text{–}40$ vessels) exhibit substantial sampling fluctuation in $\text{OR}$. Modeling independent binomial counts in each exposure row ($a \sim \text{Binomial}(n_+, p_+)$ and $c \sim \text{Binomial}(n_-, p_-)$) and applying the delta method to $\ln(\text{Odds}_+) = \ln(a) - \ln(b)$ yields variance

$$\text{Var}\!\left(\ln \frac{a}{b}\right) \approx \left(\frac{1}{p_+} + \frac{1}{1 - p_+}\right)^2 \frac{p_+(1 - p_+)}{n_+} = \frac{1}{n_+ p_+(1 - p_+)} = \frac{1}{a} + \frac{1}{b}.$$

Adding the independent variance from the unexposed row produces **Woolf's standard error** for $\ln(\text{OR})$ and its asymptotic $95\%$ confidence interval ($z = 1.96$):

$$\text{SE}(\ln \text{OR}) = \sqrt{\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{d}}, \qquad \text{CI}_{95\%}(\text{OR}) = \exp\!\Big(\ln(\text{OR}) \pm 1.96\,\text{SE}(\ln \text{OR})\Big).$$

Whenever the lower confidence bound $\text{OR}_{\text{LCL}} > 1$, the observed lot association rises above pure small-sample binomial chance, justifying immediate quarantine and orthogonal analytical testing of the suspect reagent batch.

## 4. First-Principles Record Integrity: ALCOA+ Discrepancy Preservation

Statistical traceability breaks down if raw observations are altered retroactively. **ALCOA** principles require every laboratory record to be **Attributable** (named actor), **Legible**, **Contemporaneous** (logged at time of action), **Original** (raw counts preserved before derived calculations), and **Accurate** (reconcilable). Under append-only correction rules, discovering an arithmetic error—such as logging $\text{PDL} = 18.5$ when raw cell counts imply $19.5$—creates a new signed amendment referencing the original record, timestamp, and reason rather than silently overwriting the mistaken cell. Retaining the discrepancy preserves diagnostic visibility into recurring calculation or pipetting faults.

## 5. Quantitative Scaling and Regime Comparison

The table below compares five synthetic $2 \times 2$ lot-join outcomes to illustrate how $\text{OR}$ diverges from $\text{RR}$ at high attack rates and how sample size controls Woolf uncertainty.

| Synthetic join scenario | $(a, b, c, d)$ | $\text{AR}_+$ | $\text{AR}_-$ | $\text{RR}$ | $\text{OR}$ | $\text{SE}(\ln \text{OR})$ | $95\%$ CI for $\text{OR}$ | Triage interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rare background drift | $(2, 38, 1, 99)$ | $5.0\%$ | $1.0\%$ | $5.00$ | $5.21$ | $1.240$ | $[0.46,\,59.1]$ | $\text{OR} \approx \text{RR}$, but CI crosses $1$ (underpowered) |
| Moderate lot elevation | $(8, 12, 2, 18)$ | $40.0\%$ | $10.0\%$ | $4.00$ | $6.00$ | $0.874$ | $[1.08,\,33.3]$ | Statistically separated; investigate & stratify |
| Strong matrix-lot failure | $(12, 4, 2, 14)$ | $75.0\%$ | $12.5\%$ | $6.00$ | $21.0$ | $0.951$ | $[3.25,\,135.4]$ | High priority quarantine; verify confounders |
| Acute high-rate failure | $(9, 1, 1, 9)$ | $90.0\%$ | $10.0\%$ | $9.00$ | $81.0$ | $1.491$ | $[4.36,\,1505]$ | Extreme $\text{OR} / \text{RR} = 9\times$ amplification |
| Unassociated control lot | $(4, 16, 4, 16)$ | $20.0\%$ | $20.0\%$ | $1.00$ | $1.00$ | $0.791$ | $[0.21,\,4.71]$ | Null signal; search alternative lots or incubators |

Notice that even a $5\times$ apparent risk elevation in the rare-event row ($2/40$ vs. $1/100$) fails to exclude $\text{OR} = 1.0$, highlighting why raw point estimates without uncertainty bounds mislead root-cause investigations.

## 6. Worked Example: Lineage PDL Conservation and Lot-Join Confidence Bound

1. **Cumulative PDL and split balance:** A WCB stock thawed at $\text{PDL}_0 = 14.5$ undergoes two consecutive passages with expansion ratios $N_{f,1}/N_{0,1} = 4.0$ ($\Delta\text{PDL}_1 = 2.0$) and $N_{f,2}/N_{0,2} = 8.0$ ($\Delta\text{PDL}_2 = 3.0$), conserving $\text{PDL}_2 = 14.5 + 2.0 + 3.0 = 19.5$. Splitting a harvest of $N_{f,2} = 3.20 \times 10^6$ cells at $S = 8.0$ seeds $N_{0,3} = 3.20 \times 10^6 / 8.0 = 0.40 \times 10^6$ cells.
2. **Baseline lot join:** Matrix lot `MX-14` yields $a = 9$ positive and $b = 1$ negative vessels ($\text{AR}_+ = 90.0\%$), whereas control lot `MX-15` yields $c = 1$ positive and $d = 9$ negative vessels ($\text{AR}_- = 10.0\%$). Thus $\text{RR} = 0.90 / 0.10 = 9.0$ and $\text{OR} = (9 \times 9) / (1 \times 1) = 81.0$.
3. **Woolf $95\%$ lower confidence bound:** In a $32$-vessel audit with $a = 12, b = 4, c = 2, d = 14$, $\text{OR} = (12 \times 14)/(4 \times 2) = 21.0$, $\ln(\text{OR}) = 3.0445$, and $\text{SE}(\ln\text{OR}) = \sqrt{1/12 + 1/4 + 1/2 + 1/14} = \sqrt{0.9048} = 0.9512$. Using $z = 1.96$, the lower confidence bound is $\text{OR}_{\text{LCL}} = \exp(3.0445 - 1.96 \times 0.9512) = \exp(1.1802) = 3.255 > 1$.

## 7. Model Breakdown and Experimental Confounders

Relational join tables identify statistical associations rapidly, yet carry severe causal pitfalls:
- **Confounding and Simpson's paradox:** If Operator A used Lot `MX-14` exclusively on Incubator Shelf 2 while Operator B used Lot `MX-15` on Shelf 1, the lot column is perfectly collinear with operator and shelf; stratified Mantel–Haenszel analysis or cross-exposure testing is required before blaming the reagent lot.
- **Zero-cell singularities:** Whenever any cell ($b = 0$ or $c = 0$) equals zero, $\text{OR}$ and $\text{SE}(\ln\text{OR})$ diverge to infinity, requiring Haldane–Anscombe $+0.5$ continuity adjustment or Fisher's exact test.
- **Survival/selection bias from deleted failures:** Discarding contaminated plates without logging them collapses $a$ and $c$, erasing outbreak signals from historical ledgers.
- **Non-independence across sibling flasks:** Multiple flasks split simultaneously from one contaminated parent vessel are biologically correlated rather than independent trials; treating $10$ sibling wells as $10$ independent events artificially shrinks $\text{SE}(\ln\text{OR})$.
- **Scope boundary:** All ledger schemas, attack rates, and lot IDs are synthetic instructional abstractions. Nothing in this reading constitutes a wet-lab SOP, GMP/GLP quality-management system, 21 CFR Part 11 software compliance guide, or clinical cell-bank release procedure.
