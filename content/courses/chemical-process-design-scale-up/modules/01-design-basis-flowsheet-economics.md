**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Design basis, flowsheets, integration and decision economics

## Learning objectives

- Translate requirements and role accountabilities into a controlled design basis, BFD/PFD and stream-table evidence chain.
- Derive and recompute bounded flowsheet mass-energy closure, heat-integration, discounted cash-flow (NPV and capital recovery factor) and lifecycle accounting scenarios while preserving convergence and equipment-rating boundaries.
- Compare multiobjective alternatives using constraints-first screening, Pareto dominance and explicit uncertainty without allowing a preferred score to erase a missing requirement or unresolved review.

## 1. Start with a controlled design basis, not a drawing

A design basis states the engineering question before a flowsheet supplies an answer. For the fictional generic process here, it names the product-service function, mass-accounting stream definitions, operating envelope categories (without plant targets), required evidence, lifecycle boundaries and decision owners, separating fixed requirements from preferences and assumptions. Process engineering owns model coherence; operations reviews operability; mechanical and materials reviewers own containment and compatibility; instrumentation and control reviewers own measurement and actuation claims; safety, quality and regulatory reviewers retain independent challenge and disposition roles. A project manager coordinates interfaces but cannot absorb technical sign-off accountabilities.

Requirements demand falsifiable acceptance evidence rather than adjectives: "robust" becomes declared disturbance amplitudes and recovery criteria; "scaleable" becomes governing phenomena inside a stated similarity regime; "low emissions" becomes an auditable system boundary, functional unit and emission-factor table. Whenever a required input, physical property or named reviewer is absent, its status is **unresolved**—never zero, pass or silently waived. Every design-basis revision is a controlled record tying technical rationale to downstream artifacts and mandatory human re-review.

## 2. BFD, PFD and stream tables answer distinct questions

A block flow diagram (BFD) partitions the synthetic route into feed preparation, reaction, separation, recycle and utility envelopes, establishing scope and mass-accounting ownership while suppressing internals. A process flow diagram (PFD) adds generic equipment tags, stream identifiers, major connectivity and design-basis state categories. Neither is a fabrication drawing, containment design, controller configuration or safe-work procedure. A stream table shares PFD stream IDs and records the accounting basis, total and component flows, thermodynamic model references, data provenance and uncertainty bands. Generic species $\mathrm{A}$, $\mathrm{B}$ and $\mathrm{S}$ are pure accounting labels, never real substances with inferred properties.

Traceability operates bidirectionally between stream rows, diagram connections and governing equations. A converged flowsheet simulator report does not repair inconsistent tags, unclosed recycle tears or extrapolated property models. Missing fields stay blank or "unknown" and trigger an evidence gap rather than zero-filling. Equipment datasheets lock to the cited stream-table revision so basis changes trigger formal impact review instead of isolated manual edits.

## 3. First-principles derivations: closure, heat bounds, NPV and capital recovery

### 3.1 Steady-state conservation, recycle tear residuals and rating boundaries

For any steady-state control volume enclosing unit $k$ (or the overall process envelope) without nuclear transformation, species mass conservation over component $i$ requires exact balance between inlet streams $\mathcal{I}_k$, outlet streams $\mathcal{O}_k$, and net stoichiometric reaction generation $r_{i,k}$:

$$\sum_{s \in \mathcal{I}_k} \dot{m}_{i,s} - \sum_{s \in \mathcal{O}_k} \dot{m}_{i,s} + M_i \sum_{j} \nu_{ij}\, \xi_{j,k} = \varepsilon_{i,k},$$

where $\nu_{ij}$ is the stoichiometric coefficient of species $i$ in reaction $j$, $\xi_{j,k}$ is the molar extent rate, and $\varepsilon_{i,k}$ is the numerical mass-balance residual. Summing across all species enforces total mass conservation $\sum_i M_i \nu_{ij} = 0$, giving the global closure diagnostic:

$$\delta_{\text{mass}} = \frac{\left|\sum_{s \in \mathcal{I}} \dot{m}_s - \sum_{s \in \mathcal{O}} \dot{m}_s\right|}{\sum_{s \in \mathcal{I}} \dot{m}_s}.$$

Flowsheet convergence is strictly a numerical property of declared equations, tear-stream initialization and solver tolerances ($\|\mathbf{x}^{(m+1)} - \mathbf{x}^{(m)}\|_\infty < \tau_{\text{tol}}$). A recycle loop can converge to a nonphysical root (negative trace mole fractions, violated phase stability or infeasible heat crossover) or an unstable branch. Independent hand balances verify algebraic consistency, whereas physical validation requires experimental comparison.

An equipment rating boundary separates model duties from qualified equipment specifications. Even when heat integration uses declared source and sink enthalpies, the First Law supplies only an upper accounting bound. Given hot capacity $\dot{Q}_H = C_H f_H$ and cold demand $\dot{Q}_C = C_C f_C$, maximum recoverable transfer without violating global energy conservation is:

$$\dot{Q}_{\text{rec,bound}} = \min(\dot{Q}_H,\,\dot{Q}_C) = \min(C_H f_H,\, C_C f_C).$$

For the baseline with hot terms $120\text{ kW}$ and factor $4$ ($\dot{Q}_H = 480\text{ kW}$) against cold terms $90\text{ kW}$ and factor $5$ ($\dot{Q}_C = 450\text{ kW}$), $\dot{Q}_{\text{rec,bound}} = \min(480, 450) = 450\text{ kW}$. This scalar bound checks only First-Law balance; it cannot establish Second-Law $\Delta T_{\min}$ pinch feasibility (Module 10), exchanger area, hydraulics or fouling margins. Heat-water integration likewise reconciles thermal duties, water quality and storage rather than chasing maximum recovery blindly.

### 3.2 Discounted cash flow, NPV and the capital recovery factor

Early screening comparisons declare whether capital $C_0$ is a synthetic allowance, a factored estimate or a vendor quote; throughout this survey it is strictly a synthetic allowance. Under discrete end-of-year compounding at declared discount rate $i > 0$ over project horizon $n$ years with uniform annual net cash flow $A$, the Net Present Value is a finite geometric series:

$$\text{NPV} = -C_0 + \sum_{k=1}^{n} \frac{A}{(1 + i)^k}.$$

Factoring out $A/(1+i)$ and applying the finite geometric sum identity $\sum_{m=0}^{n-1} r^m = (1 - r^n)/(1 - r)$ with $r = (1+i)^{-1}$ yields:

$$\sum_{k=1}^{n} \frac{1}{(1+i)^k} = \frac{1}{1+i}\cdot\frac{1 - (1+i)^{-n}}{1 - (1+i)^{-1}} = \frac{1 - (1+i)^{-n}}{i},$$

and therefore the closed-form screening NPV equation:

$$\text{NPV} = -C_0 + A\,\frac{1 - (1+i)^{-n}}{i}.$$

Evaluating the baseline synthetic inputs ($C_0 = 1000$ cost units, $A = 300$ cost units/yr, $i = 0.08$, $n = 4$ years) gives $\text{NPV} = -1000 + 300\,[1 - (1.08)^{-4}]/0.08 = -6.36194799$ cost units. Setting $\text{NPV} = 0$ isolates the exact **Capital Recovery Factor** $\text{CRF}(i, n)$ and break-even annual cash flow (Equivalent Annual Cost) $A_{\text{be}}$:

$$\text{CRF}(i, n) = \frac{i}{1 - (1 + i)^{-n}} = \frac{i(1 + i)^n}{(1 + i)^n - 1}, \qquad A_{\text{be}} = C_0 \cdot \text{CRF}(i, n).$$

For the baseline ($C_0 = 1000$, $i = 0.08$, $n = 4$), $\text{CRF}(0.08, 4) = 0.30192\text{ yr}^{-1}$, so $A_{\text{be}} = 301.921$ cost units/yr—exceeding the straight-line undiscounted average $C_0/n = 250$ cost units/yr by $20.8\%$ solely due to discounting. Because taxes, depreciation schedules, working capital, construction S-curves, salvage value and correlated price escalation are excluded, this arithmetic is never a business case or investment commitment.

### 3.3 Boundary-explicit lifecycle inventory accounting

Lifecycle emissions accounting sums stage inventories $q_m$ weighted by declared emission factors $e_m$ plus any stipulated end-of-life credit $E_{\text{credit}}$ defined over a shared functional unit:

$$E_{\text{total}} = \sum_{m \in \text{stages}} q_m e_m + E_{\text{credit}}.$$

For $120$ upstream units at $8$ emission units each, $300$ use-phase units at $0.5$ each and a stipulated credit $E_{\text{credit}} = -40$, $E_{\text{total}} = 120(8) + 300(0.5) - 40 = 1070$ emission units. The credit is an accounting hypothesis contingent on verified recovery infrastructure, never measured abatement. Comparing alternatives evaluated under unequal system boundaries invalidates ranking.

## 4. Quantitative comparison: screening models, sensitivities and gate boundaries

| Screening Dimension | Governing Relation | Baseline Synthetic Output | Sensitivity / Breakdown Mode | Gate & Boundary Status |
| --- | --- | --- | --- | --- |
| Global heat bound | $\min(C_H f_H,\, C_C f_C)$ | $450\text{ kW}$ ($\min(480, 450)$) | Ignores Second-Law $\Delta T_{\min}$ crossover and phase latent plateaus | Accounting ceiling only; no exchanger rating |
| Discounted NPV | $-C_0 + A[1 - (1+i)^{-n}]/i$ | $-6.362$ cost units ($i=0.08, n=4$) | Positive NPV at $i=0.07$ flips negative at $i=0.08$; OAT hides covariance | Scenario arithmetic only; not investment approval |
| Break-even annual cash | $A_{\text{be}} = C_0 \cdot \text{CRF}(i, n)$ | $301.921$ cost units/yr vs $250$ undiscounted | Undiscounted payback understates capital charge by $20.8\%$ here | Screening hurdle rate only; excludes tax/WACC |
| Lifecycle inventory | $\sum q_m e_m + E_{\text{credit}}$ | $1070$ emission units (with $-40$ credit) | Omitting credit shifts total to $1110$; missing upstream stage is NOT zero | Valid only for matched functional unit & boundary |
| Multiobjective ranking | Hard gates first, then Pareto front | Eligible set pruned before scoring | Weighted linear sum can mask a fatal safety or compatibility gap | Missing gate evidence forces **HOLD** regardless of score |

## 5. Multiobjective review, engineering failure modes and model limits

Cost, emissions, generic water use, safety evidence, operability and technical maturity are incommensurable. **Hard constraints screen first:** any candidate with attractive NPV but missing compatibility, inspection or safety evidence stays on **HOLD** outside preference ranking. Within the gate-eligible set, Pareto dominance is most transparent: option $X$ dominates option $Y$ only when $X$ is no worse on every criterion and strictly better on at least one. Whenever scalar weights are tested, report rank-reversal thresholds and joint input correlations rather than treating a deterministic NPV fan as a probability distribution.

Four engineering failure modes recur: (1) mistaking a converged PFD or tear stream for physical validation or duty approval; (2) extrapolating zero-correlation deterministic NPVs across multi-year cycles; (3) equating First-Law enthalpy sums with Second-Law temperature feasibility; and (4) replacing missing lifecycle or compatibility evidence with zero. The owner's `habitat-resource-sandbox` and `rural-florida-agriculture` repositories are link-only personal hobby references for resource-ledger and governance patterns with no code, data or chemical-process evidence imported.

## Scope and sources

The official MIT 10.490 Fall 2006 and 10.491 Spring 2006 pages are link-only comparators for design projects, simulation, economics, safety and team review. The requested 10.490 Fall 2005 page returned HTTP 404 and is not cited as an existing edition. NIST/SEMATECH is a link-only monitoring reference used later. No source prose, figure, table, problem, dataset, code or operating instruction is imported. Arithmetic closure is not proof of safe or feasible operation; real design requires named qualified engineering, operations, safety, quality and regulatory review against current authoritative standards.
