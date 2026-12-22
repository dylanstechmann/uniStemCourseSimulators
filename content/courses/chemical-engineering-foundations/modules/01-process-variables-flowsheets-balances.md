# Process variables, flowsheets, units and material balances

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional species $A$, $B$, and $S$ with no plant design, equipment rating, or operating claims.

## 1. Process Representation: BFD, PFD, and Stream Tables

A chemical engineering model starts with an explicit control-volume boundary, clearly typed variables crossing that boundary, and stated validity conditions. Every process stream carries a stable identifier, a mass or molar flow basis, component conventions, intensive state variables ($T$, $P$, phase), and an evidence status distinguishing specified, measured, calculated, and unknown entries.

Two conceptual diagram levels precede detailed mechanical design:
- **Block Flow Diagram (BFD):** organizes major process functions (such as feed preparation $\to$ reaction $\to$ separation $\to$ recycle) with overall stream transfers for early flowsheet audits.
- **Process Flow Diagram (PFD):** defines unit operations (mixers, splitters, reactors, separators, exchangers) and numbered streams indexed to a **stream table**. Neither a BFD nor a PFD constitutes a fabrication drawing, piping specification, or safety approval.

Three bookkeeping rules eliminate ambiguity: (1) **explicit loop topology**, distinguishing recycle (returning recovered material upstream), **bypass** (routing a fraction around a unit before downstream recombination), and **purge** (bleeding a fraction out of a loop across the overall system boundary); (2) **basis closure**, ensuring stream fractions sum to unity ($\sum_i w_{i,k} = 1$ or $\sum_i x_{i,k} = 1$) and component flows sum to total flow on the same basis; and (3) **missing-evidence preservation**, keeping blank fields unknown rather than substituting zero.

Dimensional consistency is a mandatory physical invariance check. Every additive term must share fundamental dimensions ($M$, $L$, $t$, $\Theta$, $N$). For example, a synthetic stream $\dot{m} = 2.5\text{ kg/s}$ converts cleanly via
$$\dot{m} = 2.5\ \frac{\text{kg}}{\text{s}} \times \frac{3600\text{ s}}{1\text{ h}} = 9000\text{ kg/h},$$
leaving the physical flow unchanged while harmonizing stream-table time units.

## 2. First-Principles Derivation

### A. Control-Volume Conservation Law and Steady Reduction

Let a fixed macroscopic control volume $\Omega$ with boundary surface $\partial\Omega$ contain a continuous multicomponent mixture of species $i \in \{1, \dots, C\}$ with mass concentrations $\rho_i(\mathbf{x}, t)$. Applying Reynolds' transport conservation statement to species $i$ balances the rate of mass accumulation inside $\Omega$ against net convective and diffusive mass flux across $\partial\Omega$ plus volumetric chemical generation $\dot{r}_{m,i}$:

$$\frac{\mathrm{d}}{\mathrm{d}t}\int_{\Omega} \rho_i\,\mathrm{d}V + \oint_{\partial\Omega} \rho_i\,(\mathbf{v}_i \cdot \mathbf{n})\,\mathrm{d}A = \int_{\Omega} \dot{r}_{m,i}\,\mathrm{d}V.$$

For a process unit crossed by $N_{\text{in}}$ well-defined inlet streams and $N_{\text{out}}$ well-defined outlet streams (with negligible diffusive flux at inlet/outlet ports relative to bulk advection), the surface integral decomposes into discrete stream mass flows $\dot{m}_{i,k} = w_{i,k}\,\dot{m}_k$:

$$\frac{\mathrm{d}M_i}{\mathrm{d}t} = \sum_{k \in \text{in}} \dot{m}_{i,k} - \sum_{k \in \text{out}} \dot{m}_{i,k} + \dot{G}_i - \dot{C}_i,$$

where $M_i = \int_{\Omega} \rho_i\,\mathrm{d}V$ is holdup of species $i$, and $\dot{G}_i - \dot{C}_i = \int_{\Omega} \dot{r}_{m,i}\,\mathrm{d}V$ separates net species formation from consumption. Under **steady-state, nonreactive** conditions ($\mathrm{d}M_i/\mathrm{d}t = 0$ and $\dot{G}_i = \dot{C}_i = 0$), every species balance reduces to linear flux conservation:

$$\sum_{k \in \text{in}} w_{i,k}\,\dot{m}_k = \sum_{k \in \text{out}} w_{i,k}\,\dot{m}_k, \qquad i = 1, 2, \dots, C.$$

Summing over all $C$ species and applying the normalization identity $\sum_{i=1}^{C} w_{i,k} = 1$ yields the **total mass balance**:

$$\sum_{k \in \text{in}} \dot{m}_k = \sum_{k \in \text{out}} \dot{m}_k.$$

In a reactive system, atomic mass conservation still forces $\sum_{i=1}^{C} (\dot{G}_i - \dot{C}_i) = 0$ on a mass basis, so steady total mass is conserved even though individual species mass flows and total molar flow $\sum_k \dot{n}_k$ need not be conserved when reaction stoichiometry changes mole count.

### B. Linear Independence and Matrix-Rank Degrees-of-Freedom Theorem

Because the total mass balance is the exact linear sum of all $C$ species balances, writing all $C + 1$ equations produces a rank-deficient linear system. Representing all independent stream variables as a vector $\mathbf{u} \in \mathbb{R}^{N_{\text{vars}}}$ and stacking all linear material balances plus auxiliary specifications (such as split ratios or composition relations) into $\mathbf{M}\mathbf{u} = \mathbf{b}$, the true **degrees of freedom** equal

$$N_{\text{DOF}} = N_{\text{vars}} - \operatorname{rank}(\mathbf{M}) - N_{\text{spec,indep}}.$$

For a single nonreactive unit with $C$ components, $\operatorname{rank}(\mathbf{M}_{\text{bal}}) = C$: one may pick any $C$ component balances, or the total balance plus any $C - 1$ component balances, but never all $C + 1$ simultaneously as independent constraints. For example, a bounded synthetic model with $N_{\text{vars}} = 3$ unknown stream variables and $\operatorname{rank}(\mathbf{M}_{\text{bal}}) = 2$ independent material balances leaves

$$N_{\text{DOF}} = 3 - 2 = 1,$$

requiring exactly one additional independent specification before a unique solution exists. Repeating the total balance in different units (e.g., $\text{kg/s}$ and $\text{kg/h}$) scales a row of $\mathbf{M}$ without increasing $\operatorname{rank}(\mathbf{M})$.

### C. Two-Stream Blending Lever Rule and Mass–Mole Basis Conversion

Consider a steady nonreactive mixer combining feed 1 ($\dot{m}_1$, $w_{A,1}$) and feed 2 ($\dot{m}_2$, $w_{A,2}$) into outlet stream 3 ($\dot{m}_3$, target mass fraction $w_A^*$). Writing the two independent balances (total mass and component $A$):

$$\dot{m}_1 + \dot{m}_2 = \dot{m}_3, \qquad w_{A,1}\,\dot{m}_1 + w_{A,2}\,\dot{m}_2 = w_A^*\,\dot{m}_3.$$

Eliminating $\dot{m}_2 = \dot{m}_3 - \dot{m}_1$ gives $(w_{A,1} - w_{A,2})\,\dot{m}_1 = (w_A^* - w_{A,2})\,\dot{m}_3$. Provided $w_{A,1} \ne w_{A,2}$, solving yields the exact **two-stream lever rule**:

$$\dot{m}_1 = \dot{m}_3\,\frac{w_A^* - w_{A,2}}{w_{A,1} - w_{A,2}}, \qquad \dot{m}_2 = \dot{m}_3\,\frac{w_{A,1} - w_A^*}{w_{A,1} - w_{A,2}}, \qquad \frac{\dot{m}_1}{\dot{m}_2} = \frac{w_A^* - w_{A,2}}{w_{A,1} - w_A^*}.$$

Physical nonnegativity ($\dot{m}_1 \ge 0$, $\dot{m}_2 \ge 0$) enforces the convex hull bound $\min(w_{A,1}, w_{A,2}) \le w_A^* \le \max(w_{A,1}, w_{A,2})$: a nonreactive mixer can interpolate between feed compositions but can never produce a concentration outside its feed bracket.

When a model mixes mass and molar declarations with declared synthetic molar masses $M_i$, exact basis transformation uses the mixture mean molar mass $\bar{M}$:

$$w_i = \frac{x_i M_i}{\sum_{j=1}^{C} x_j M_j} = \frac{x_i M_i}{\bar{M}}, \qquad x_i = \frac{w_i / M_i}{\sum_{j=1}^{C} w_j / M_j}, \qquad \bar{M} = \sum_{j=1}^{C} x_j M_j = \left(\sum_{j=1}^{C} \frac{w_j}{M_j}\right)^{-1}.$$

Notice that $\bar{M}$ is a mole-weighted arithmetic mean of $M_j$ and equivalently a mass-weighted harmonic mean of $M_j$.

## 3. Quantitative Scaling and Regime Comparison

| System Regime | Governing Balance / Rank Criterion | Independent Balances | Key Diagnostic or Scaling Law | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Under-specified ($N_{\text{DOF}} > 0$) | $N_{\text{vars}} > \operatorname{rank}(\mathbf{M}) + N_{\text{spec}}$ | At most $C$ per nonreactive unit | Infinitely many solutions along nullspace of $\mathbf{M}$ | Inventing unverified assumptions or forcing blank unknowns to zero |
| Exactly determined ($N_{\text{DOF}} = 0$) | Square nonsingular $\mathbf{M}$ ($\det\mathbf{M} \ne 0$) | $C$ per unit; coupled across loops | Unique algebraic solution $\mathbf{u} = \mathbf{M}^{-1}\mathbf{b}$ | Treating collinear feed compositions ($w_{A,1} = w_{A,2}$) as invertible |
| Over-specified ($N_{\text{DOF}} < 0$) | More equations/measurements than unknowns | Redundancy count $|N_{\text{DOF}}|$ | Residual vector $\mathbf{r} = \mathbf{M}\mathbf{u}_{\text{meas}} - \mathbf{b}$ | Deleting conflicting equations without investigating bias or gross error |
| Steady nonreactive mixing | $\mathrm{d}M_i/\mathrm{d}t = 0$, $\dot{r}_{m,i} = 0$ | $C$ mass or $C$ mole balances | Convex bracket $w_{A,2} \le w_A^* \le w_{A,1}$ | Inverting lever numerator ($w_{A,1} - w_A^*$ vs $w_A^* - w_{A,2}$) |
| Transient / accumulating unit | $\mathrm{d}M_i/\mathrm{d}t \ne 0$, holdup $M_i(t)$ | $C$ coupled ODEs | Characteristic fill time $\tau_{\text{fill}} = M / \dot{m}_{\text{in}}$ | Forcing steady-state closure onto batch or startup inventory shifts |

## 4. Worked Examples

### Example A: Steady Mixer Total and Component Closure

A synthetic steady nonreactive mixer receives two inlets of $40\text{ kg/h}$ and $60\text{ kg/h}$ with no other streams. Total steady mass balance gives

$$\dot{m}_{\text{out}} = 40 + 60 = 100\text{ kg/h}.$$

If the two feeds carry $20\text{ kg/h}$ and $18\text{ kg/h}$ of species $A$, the steady $A$ component balance yields

$$\dot{m}_{A,\text{out}} = 20 + 18 = 38\text{ kg/h}, \qquad w_{A,\text{out}} = \frac{38}{100} = 0.38.$$

The remaining $B$ and $S$ component flows must close independently to $100 - 38 = 62\text{ kg/h}$; total closure alone never excuses a component residual.

### Example B: Two-Stream Lever Feed Split

Suppose a synthetic steady blender must deliver $\dot{m}_3 = 120\text{ kg/h}$ at target mass fraction $w_A^* = 0.45$ by combining feed 1 ($w_{A,1} = 0.70$) and feed 2 ($w_{A,2} = 0.25$). First verify the convex bracket $0.25 < 0.45 < 0.70$ and degrees of freedom ($N_{\text{vars}} = 2$ unknown flows $\dot{m}_1, \dot{m}_2$; $\operatorname{rank} = 2$ balances $\implies N_{\text{DOF}} = 0$). Applying the lever derivation:

$$\dot{m}_1 = 120 \times \frac{0.45 - 0.25}{0.70 - 0.25} = 120 \times \frac{0.20}{0.45} = \frac{160}{3} \approx 53.3333\text{ kg/h},$$

$$\dot{m}_2 = 120 - 53.3333 = \frac{200}{3} \approx 66.6667\text{ kg/h}.$$

Cross-checking component $A$ closure confirms $0.70(160/3) + 0.25(200/3) = (112 + 50)/3 = 54.0\text{ kg/h} = 0.45 \times 120\text{ kg/h}$. Inverting the lever arm gives $66.6667\text{ kg/h}$—which is $\dot{m}_2$, not $\dot{m}_1$, and shifts outlet $w_A$ to $0.50$.

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Steady linear balance models mislead under five engineering confounders:
1. **Dependent-equation inflation:** Counting both total mass and all $C$ species balances (or rescaled units of one balance) falsely drops $N_{\text{DOF}}$ to zero while leaving an undetermined solution family.
2. **Ill-conditioned feed brackets:** As $|w_{A,1} - w_{A,2}| \to 0$, small errors in $w_A^*$ amplify as $|w_{A,1} - w_{A,2}|^{-1}$, yielding unphysical negative flows.
3. **Unmodeled phase splitting:** Treating a two-phase stream as homogeneous violates port composition sampling even when total mass closes.
4. **Hidden accumulation or leaks:** Applying steady balances across startup, fouling, or level drift forces real holdup change into apparent component errors.
5. **Silent zero-filling:** Replacing blank stream-table fields with zero biases component sums; blank means unknown, never zero.

This original reading is part of an explicitly partial university-level survey. It is unreviewed and formative-only. Every process, stream, property and observation is synthetic and fictional; generic labels A, B and S do not identify real chemicals. Worked precision supports reproducible arithmetic, not measurement accuracy. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied. Qualified scientific, engineering, safety and instructional review remains unresolved.
