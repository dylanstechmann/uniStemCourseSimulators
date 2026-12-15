# Passage Traceability Ledgers, Multi-Table Lot Joins, and Contaminant Attribution Odds

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no quality-system audit certification or regulatory compliance instruction.

## 1. Directed Acyclic Cell-Bank Lineages and PDL Conservation

Reproducible stem-cell experimentation depends on tracking biological provenance across Master Cell Bank (MCB) stocks, derivative Working Cell Bank (WCB) vials, and experimental passage vessels as a **directed acyclic graph (DAG)**. Each node preserves a unique identifier, single immediate parent ID, event type (thaw, passage, freeze, or termination), timestamp, operator, and linked reagent batches.

Cumulative Population Doubling Level obeys path-wise conservation along every lineage branch:

$$\text{PDL}_k = \text{PDL}_0 + \sum_{j=1}^{k} \log_2\!\left(\frac{N_{f,j}}{N_{0,j}}\right), \qquad N_{0,j+1} = \frac{N_{f,j}}{S_j}.$$

Cycles (a WCB recorded as ancestor of its own MCB), recycled vessel IDs, or missing terminated branches break reconciliation. Importantly, even an aborted passage must remain flagged in the ledger so downstream gaps are explainable.

## 2. Multi-Table Joins and Quantitative Lot Attribution

When an unexpected contamination phenotype or differentiation failure appears across multiple vessels, guessing a cause from memory introduces availability bias. Instead, relational joins across three normalized tables—**Vessel Observations**, **Preparation/Matrix Events**, and **Received Material Lots**—assemble a $2 \times 2$ exposure contingency table for each suspect reagent lot:

| Exposure status | Event positive ($+$) | Event negative ($-$) | Attack rate |
| --- | ---: | ---: | --- |
| Exposed to Lot $X$ | $a$ | $b$ | $\text{AR}_{+} = a/(a+b)$ |
| Unexposed to Lot $X$ | $c$ | $d$ | $\text{AR}_{-} = c/(c+d)$ |

From these counts, investigative leads are ranked using relative risk ($\text{RR}$) and odds ratio ($\text{OR}$):

$$\text{RR} = \frac{a/(a+b)}{c/(c+d)}, \qquad \text{OR} = \frac{a\,d}{b\,c}.$$

A high $\text{RR}$ or $\text{OR}$ prioritizes a lot for quarantine and direct microbiological or chemical testing, yet **correlation in a join table is not causal proof**—confounding by operator, incubator shelf, or preparation timestamp must be checked simultaneously.

## 3. ALCOA+ Discrepancy Preservation

Record integrity rests on Attributable, Legible, Contemporaneous, Original, and Accurate (ALCOA) entries. If a calculation error is discovered later (for example, an operator wrote $\text{PDL} = 18.5$ instead of $19.5$ from raw counts), the corrected entry must preserve the original raw cell counts, old value, correction timestamp, actor, and reason. Overwriting historical records silently destroys the discrepancy trail needed to spot systematic counting or split-ratio errors.

## 4. Worked Example: Lineage PDL and Lot Contingency Table

1. **Cumulative PDL:** A WCB vial thawed at $\text{PDL}_0 = 14.5$ undergoes two passages with $N_{f,1}/N_{0,1} = 4.0$ and $N_{f,2}/N_{0,2} = 8.0$: $\text{PDL}_2 = 14.5 + \log_2(4.0) + \log_2(8.0) = 19.5$. Harvesting $3.20 \times 10^6$ cells at a $1:8$ split seeds $N_{0,3} = 0.40 \times 10^6$ cells.
2. **Lot join ranking:** Matrix lot `MX-14` was used in $10$ vessels ($9$ positive, $1$ negative), whereas alternative lot `MX-15` had $10$ vessels ($1$ positive, $9$ negative). Thus $\text{AR}_+ = 90.0\%$, $\text{AR}_- = 10.0\%$, $\text{RR} = 0.90/0.10 = 9.0$, and $\text{OR} = (9 \times 9)/(1 \times 1) = 81.0$.

## 5. Model Assumptions and Scope Boundaries

Small-sample contingency tables carry wide confidence intervals and can be confounded by shared handling sessions or incubator cross-contamination. Regulatory GMP/GLP/21 CFR Part 11 quality-system procedures are explicitly out of scope.
