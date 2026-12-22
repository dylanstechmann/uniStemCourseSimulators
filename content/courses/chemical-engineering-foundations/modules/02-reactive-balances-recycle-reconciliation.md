# Multistream and reactive balances, recycle and reconciliation

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional species $A$, $B$, $S$, and inert $I$ with no plant design, operating target, or safety approval claims.

## 1. Reactive Flowsheets, Topology, and Performance Denominators

Multistream reactive flowsheets combine stoichiometry with flowsheet connectivity: fresh feed mixes with recycle, bypass diverts part of a stream around a unit, reactors transform species, separators partition effluent, and purge bleeds circulating inventory out of the overall boundary. Each topological feature changes which streams cross a chosen control volume and which denominator governs a performance metric.

Three reactive ratios must never share an unstated denominator:
- **Conversion ($X_A$):** fraction of entering limiting reactant $A$ consumed. In a loop flowsheet, **single-pass conversion** $X_{\text{sp}}$ uses reactor-inlet $A$ as its denominator, whereas **overall conversion** $X_{\text{ov}}$ uses fresh-feed $A$ entering the overall boundary.
- **Selectivity ($S_{B/A}$):** fraction of consumed $A$ converted into desired species $B$ under a declared stoichiometric accounting rule (or ratio of desired $B$ formed to undesired $S$ formed when specified as $S_{B/S}$).
- **Yield ($Y_{B/A}$):** desired $B$ formed divided by $A$ fed (on fresh-feed or reactor-inlet basis as explicitly declared).

For a single steady reactor with $80\text{ kg/h}$ of $A$ fed and $20\text{ kg/h}$ of $A$ leaving unreacted, $60\text{ kg/h}$ reacts, giving $X_A = (80 - 20)/80 \times 100 = 75\%$ (while $25\%$ is the unreacted fraction, never conversion). Under a declared one-to-one synthetic mass accounting producing $36\text{ kg/h}$ $B$ and $24\text{ kg/h}$ $S$, selectivity on $A$ reacted is $36/60 \times 100 = 60\%$ and yield on $A$ fed is $36/80 \times 100 = 45\%$. Notice that $Y_{B/A} = X_A S_{B/A} = 0.75 \times 0.60 = 0.45$ only when both ratios share the same basis and stoichiometry.

## 2. First-Principles Derivation

### A. Extent-of-Reaction Matrix Formulation and Rank Independence

For a network of $R$ chemical reactions involving $C$ species with stoichiometric matrix $\boldsymbol{\nu} \in \mathbb{R}^{C \times R}$ (where $\nu_{ir} < 0$ for reactants and $\nu_{ir} > 0$ for products), the steady molar outlet flow vector $\dot{\mathbf{n}}_{\text{out}}$ relates to reactor-inlet flow $\dot{\mathbf{n}}_{\text{in}}$ via the molar extent-of-reaction vector $\dot{\boldsymbol{\xi}} \in \mathbb{R}^{R}$:

$$\dot{n}_{i,\text{out}} = \dot{n}_{i,\text{in}} + \sum_{r=1}^{R} \nu_{ir}\,\dot{\xi}_r, \qquad \text{or} \qquad \dot{\mathbf{n}}_{\text{out}} = \dot{\mathbf{n}}_{\text{in}} + \boldsymbol{\nu}\,\dot{\boldsymbol{\xi}}.$$

The number of genuinely independent chemical pathways equals $R_{\text{ind}} = \operatorname{rank}(\boldsymbol{\nu})$. Appending a reaction row that is a linear combination of existing columns adds a redundant extent variable without changing the reachable outlet composition space. On a molar basis, total outlet molar flow shifts whenever $\Delta \nu_r = \sum_{i=1}^{C} \nu_{ir} \ne 0$:

$$\dot{n}_{\text{tot,out}} = \dot{n}_{\text{tot,in}} + \sum_{r=1}^{R} \left(\sum_{i=1}^{C} \nu_{ir}\right)\dot{\xi}_r,$$

whereas total mass conservation requires $\mathbf{m}_{\text{mol}}^{\mathsf{T}} \boldsymbol{\nu} = \mathbf{0}^{\mathsf{T}}$ (with molar-mass vector $\mathbf{m}_{\text{mol}}$), preserving $\dot{m}_{\text{tot,out}} = \dot{m}_{\text{tot,in}}$ identically.

### B. Exact Recycle-with-Purge Overall Conversion and Inert Divergence

Consider a steady reactive recycle loop with:
1. Fresh feed containing reactant flow $\dot{n}_{A,0}$ and non-reacting inert flow $\dot{n}_{I,0}$.
2. Mixing point combining fresh feed with recycle stream $R$ to produce reactor feed $\dot{n}_{A,\text{in}}$ and $\dot{n}_{I,\text{in}}$.
3. Reactor achieving fixed single-pass conversion $X_{\text{sp}} \in (0, 1)$ of $A$ into product $B$, leaving unreacted $A$ flow $(1 - X_{\text{sp}})\,\dot{n}_{A,\text{in}}$ and unchanged inert flow $\dot{n}_{I,\text{in}}$.
4. Ideal separator sending all $B$ to product and routing all unreacted $A$ and inert $I$ to a loop splitter.
5. Splitter sending fraction $\phi \in (0, 1]$ of that overhead stream to **purge** and fraction $(1 - \phi)$ back to **recycle**.

Writing the steady balance for reactant $A$ around the mixing point:

$$\dot{n}_{A,\text{in}} = \dot{n}_{A,0} + (1 - \phi)(1 - X_{\text{sp}})\,\dot{n}_{A,\text{in}}.$$

Collecting $\dot{n}_{A,\text{in}}$ terms yields the **recycle amplification factor** $\Gamma_A$:

$$\dot{n}_{A,\text{in}} = \frac{\dot{n}_{A,0}}{1 - (1 - \phi)(1 - X_{\text{sp}})} = \frac{\dot{n}_{A,0}}{X_{\text{sp}} + \phi(1 - X_{\text{sp}})}.$$

Because total $A$ reacted in the steady loop equals $X_{\text{sp}}\,\dot{n}_{A,\text{in}}$, dividing by fresh feed $\dot{n}_{A,0}$ proves the exact **overall conversion law**:

$$X_{\text{ov}} = \frac{X_{\text{sp}}\,\dot{n}_{A,\text{in}}}{\dot{n}_{A,0}} = \frac{X_{\text{sp}}}{X_{\text{sp}} + \phi(1 - X_{\text{sp}})}, \qquad \text{with purge loss } 1 - X_{\text{ov}} = \frac{\phi(1 - X_{\text{sp}})}{X_{\text{sp}} + \phi(1 - X_{\text{sp}})}.$$

Two limiting cases verify physical structure immediately: when $\phi = 1$ (no recycle), $X_{\text{ov}} = X_{\text{sp}}$; when $\phi \to 0$ (zero purge with pure feed), $X_{\text{ov}} \to 1$.

Now write the steady balance for non-reacting inert $I$ around the overall boundary and the splitter:

$$\dot{n}_{I,\text{purge}} = \dot{n}_{I,0} = \phi\,\dot{n}_{I,\text{loop}} \implies \dot{n}_{I,\text{loop}} = \frac{\dot{n}_{I,0}}{\phi}, \qquad \dot{n}_{I,\text{rec}} = \frac{1 - \phi}{\phi}\,\dot{n}_{I,0}.$$

As purge fraction $\phi \to 0$ with any nonzero inert feed $\dot{n}_{I,0} > 0$, circulating inert flow diverges hyperbolically ($\dot{n}_{I,\text{loop}} \propto \phi^{-1} \to \infty$), proving why an inert-bearing recycle loop has **no steady-state solution** without a purge or inert-removal exit.

### C. Deterministic Constrained Least-Squares Data Reconciliation

When redundant synthetic stream measurements $\mathbf{m}_{\text{meas}}$ fail to satisfy linear conservation constraints $\mathbf{A}\mathbf{m} = \mathbf{0}$ (leaving nonzero balance imbalance $\mathbf{e} = \mathbf{A}\mathbf{m}_{\text{meas}}$), deterministic data reconciliation seeks reconciled flows $\hat{\mathbf{m}}$ minimizing weighted squared adjustments subject to exact conservation:

$$\min_{\hat{\mathbf{m}}}\ \frac{1}{2}(\hat{\mathbf{m}} - \mathbf{m}_{\text{meas}})^{\mathsf{T}}\mathbf{W}(\hat{\mathbf{m}} - \mathbf{m}_{\text{meas}}) \qquad \text{subject to} \qquad \mathbf{A}\hat{\mathbf{m}} = \mathbf{0},$$

where $\mathbf{W}$ is a declared symmetric positive-definite weight matrix. Forming the Lagrangian $\mathcal{L}(\hat{\mathbf{m}}, \boldsymbol{\lambda}) = \frac{1}{2}(\hat{\mathbf{m}} - \mathbf{m}_{\text{meas}})^{\mathsf{T}}\mathbf{W}(\hat{\mathbf{m}} - \mathbf{m}_{\text{meas}}) + \boldsymbol{\lambda}^{\mathsf{T}}\mathbf{A}\hat{\mathbf{m}}$ and setting $\nabla_{\hat{\mathbf{m}}}\mathcal{L} = \mathbf{0}$ yields $\hat{\mathbf{m}} = \mathbf{m}_{\text{meas}} - \mathbf{W}^{-1}\mathbf{A}^{\mathsf{T}}\boldsymbol{\lambda}$. Enforcing $\mathbf{A}\hat{\mathbf{m}} = \mathbf{0}$ eliminates $\boldsymbol{\lambda}$ to give the closed-form projection:

$$\hat{\mathbf{m}} = \left[\mathbf{I} - \mathbf{W}^{-1}\mathbf{A}^{\mathsf{T}}\left(\mathbf{A}\mathbf{W}^{-1}\mathbf{A}^{\mathsf{T}}\right)^{-1}\mathbf{A}\right]\mathbf{m}_{\text{meas}}, \qquad \mathbf{r} = \mathbf{m}_{\text{meas}} - \hat{\mathbf{m}}.$$

This derivation clarifies an essential audit boundary: reconciled values $\hat{\mathbf{m}}$ depend on the assumed weight matrix $\mathbf{W}$, always preserve separate columns from raw measurements $\mathbf{m}_{\text{meas}}$, and share correlated balance constraints across every stream in a scenario.

## 3. Quantitative Scaling and Regime Comparison

| Loop / Audit Regime | Controlling Dimensionless Parameter | Analytic Scaling Law | Physical Trade-Off | Primary Modeling Failure Mode |
| --- | --- | --- | --- | --- |
| Once-through ($\phi = 1$) | Single-pass $X_{\text{sp}}$ | $X_{\text{ov}} = X_{\text{sp}}$; no recycle load | Simple loop; high unreacted $A$ loss | Confusing unreacted fraction $1 - X_{\text{sp}}$ with conversion |
| Low-purge high-recycle ($\phi \ll X_{\text{sp}}$) | $\phi / X_{\text{sp}} \ll 1$ | $X_{\text{ov}} \approx 1 - \phi\frac{1 - X_{\text{sp}}}{X_{\text{sp}}}$; $\dot{n}_{I,\text{loop}} = \dot{n}_{I,0}/\phi$ | High reactant recovery vs exploding inert holdup | Omitting inert balance when $\phi \to 0$ (no steady state) |
| Low single-pass loop ($X_{\text{sp}} \ll \phi$) | $X_{\text{sp}} / \phi \ll 1$ | $X_{\text{ov}} \approx X_{\text{sp}} / \phi$ | Moderate inert level; large $A$ purge loss | Double-counting recycle across overall system boundary |
| Bypass around unit | Bypass split $f_{\text{by}} \in (0, 1)$ | $w_{\text{out}} = f_{\text{by}} w_{\text{in}} + (1 - f_{\text{by}}) w_{\text{unit}}$ | Modulates outlet composition without changing unit feed state | Confusing bypass recombination with purge exit |
| Deterministic reconciliation | Redundancy $r = \operatorname{rank}(\mathbf{A})$ | $\mathbf{r} = \mathbf{m}_{\text{meas}} - \hat{\mathbf{m}}$; $\mathbf{A}\hat{\mathbf{m}} = \mathbf{0}$ | Enforces exact closure across scenario | Treating correlated scenario rows as independent replicates |

## 4. Worked Example: Synthetic Recycle-with-Purge Balance

Suppose a synthetic steady reactor loop receives fresh feed $\dot{n}_{A,0} = 100\text{ mol/h}$ plus inert $\dot{n}_{I,0} = 6.0\text{ mol/h}$. The reactor achieves single-pass conversion $X_{\text{sp}} = 0.40$ for $A \to B$, an ideal separator removes all $B$, and the loop splitter purges $\phi = 0.15$ of the unreacted $A$ + inert $I$ overhead while recycling $1 - \phi = 0.85$.

1. **Overall conversion and reactor feed of $A$:**
   $$X_{\text{ov}} = \frac{0.40}{0.40 + 0.15(1 - 0.40)} = \frac{0.40}{0.40 + 0.09} = \frac{0.40}{0.49} \approx 0.816327 \quad (81.6327\%).$$
   $$\dot{n}_{A,\text{in}} = \frac{100}{0.49} \approx 204.0816\text{ mol/h}, \qquad \dot{n}_{B,\text{prod}} = 0.40 \times 204.0816 \approx 81.6327\text{ mol/h}.$$
2. **Purge and recycle split of unreacted $A$:** Unreacted $A$ leaving the reactor is $0.60 \times 204.0816 = 122.4490\text{ mol/h}$. The purge removes $0.15 \times 122.4490 = 18.3673\text{ mol/h}$ (verifying overall $A$ closure: $81.6327 + 18.3673 = 100.0000\text{ mol/h}$), while $0.85 \times 122.4490 = 104.0816\text{ mol/h}$ returns to the mixer (verifying mixer closure: $100 + 104.0816 = 204.0816\text{ mol/h}$).
3. **Circulating inert load:**
   $$\dot{n}_{I,\text{loop}} = \frac{6.0}{0.15} = 40.0\text{ mol/h}, \qquad \dot{n}_{I,\text{rec}} = 40.0 - 6.0 = 34.0\text{ mol/h}.$$
   Notice that dividing $X_{\text{sp}}$ by $1 - \phi$ ($0.40/0.85 = 47.06\%$) is a common algebraic error that confuses single-pass recycle fraction with loop convergence.

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Reactive recycle and reconciliation models break down under five key engineering failure modes:
1. **Unmodeled inert or trace buildup:** Neglecting a low-concentration feed impurity causes a zero-purge flowsheet to appear closed mathematically while diverging physically in the loop.
2. **Denominator mixing across boundaries:** Reporting $B$ formed divided by reactor-inlet $A$ as overall yield—or reporting selectivity on reacted $A$ as yield on fresh feed—misstates raw-material utilization.
3. **Gross-error smearing in least-squares reconciliation:** Because $\mathbf{W}^{-1}\mathbf{A}^{\mathsf{T}}(\mathbf{A}\mathbf{W}^{-1}\mathbf{A}^{\mathsf{T}})^{-1}$ distributes imbalance across all measured streams, a single biased meter corrupts neighboring reconciled values unless gross errors are screened separately.
4. **Correlated-record overclaiming:** Rows sharing scenario closure constraints are correlated records, not independent replicates; pooling them produces invalid uncertainty or significance claims.
5. **Conflating missing measurements with zero:** Unrecorded fields stay blank and unknown even when balance algebra implies a separate reconciled estimate.

This original reading is part of an explicitly partial university-level survey. It is unreviewed and formative-only. Every process, stream, property and observation is synthetic and fictional; generic labels A, B and S do not identify real chemicals. Worked precision supports reproducible arithmetic, not measurement accuracy. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied. Qualified scientific, engineering, safety and instructional review remains unresolved.
