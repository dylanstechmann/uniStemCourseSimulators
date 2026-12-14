# Central and Peripheral Tolerance, Regulatory Checkpoints, and Bistable Thresholds

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Layered Checkpoints Preventing Self-Reactivity

Random V(D)J recombination inevitably generates receptors capable of recognizing self-antigens. Rather than relying on any single perfect filter, immunity enforces layered central and peripheral tolerance:
- **Central tolerance:** In the thymus (T cells) and bone marrow (B cells), strongly self-reactive clones undergo **clonal deletion** (apoptosis), **receptor editing** (secondary light-chain $V$-$J$ rearrangement in B cells), or diversion into natural **Foxp3+ regulatory T cells (nTregs)**.
- **Peripheral tolerance:** Escaped low-to-moderate-affinity autoreactive lymphocytes are restrained by **anergy** (TCR Signal 1 without CD28 Signal 2), inhibitory checkpoint receptors (**CTLA-4**, **PD-1** recruiting SHP-2 phosphatases), metabolic depletion of IL-2 by CD25$^{\text{high}}$ Tregs, and suppressive cytokines (IL-10, TGF-$\beta$).

Because autoreactive clones persist at nonzero frequencies even in healthy hosts, tolerance is fundamentally a **dynamical steady state** rather than the absolute physical absence of self-reactive lymphocytes.

## 2. Bistable Autoimmune vs. Tolerant Threshold Model

Autocrine IL-2 / inflammatory cytokine feedback among activated autoreactive T cells $A$ competes directly against basal turnover $\gamma_A$ and Treg-mediated suppression $k_{\text{Treg}} R$. A minimal 1D bistable ODE captures this transition:

$$\frac{dA}{dt} = r_{\text{act}} \frac{A^2}{A^2 + K_A^2} + S_{\text{Ag}} - (\gamma_A + k_{\text{Treg}} R) A,$$

where $r_{\text{act}}$ is maximal self-amplification rate, $K_A$ is the half-activation clone density, $S_{\text{Ag}}$ is basal self-antigen leak, and $\gamma_{\text{eff}} = \gamma_A + k_{\text{Treg}} R$ is total effective suppression rate.

When $S_{\text{Ag}}$ is small and $\gamma_{\text{eff}} < r_{\text{act}} / (2 K_A)$ (specifically, when the quadratic roots of the production-vs-loss balance exist and are positive), the system possesses **two stable steady states** separated by an unstable threshold **separatrix** $A_{\text{crit}}$:
- **Low (tolerant) steady state ($A_{\text{low}}$):** Below $A_{\text{crit}}$, Treg suppression clears transient perturbations back to homeostatic quiescence.
- **High (autoreactive) steady state ($A_{\text{high}}$):** If an acute infection, bystander inflammation, or checkpoint loss pushes $A > A_{\text{crit}}$—or reduces $R$ so the separatrix collapses via a saddle-node bifurcation—autoamplification locks the system into sustained self-reactivity even after the transient trigger resolves.

In the special clean case $S_{\text{Ag}} = 0$, nonzero steady states satisfy:

$$\gamma_{\text{eff}} (A^2 + K_A^2) = r_{\text{act}} A \implies \gamma_{\text{eff}} A^2 - r_{\text{act}} A + \gamma_{\text{eff}} K_A^2 = 0,$$

yielding real roots whenever $r_{\text{act}} > 2 \gamma_{\text{eff}} K_A$:

$$A_{\pm} = \frac{r_{\text{act}} \pm \sqrt{r_{\text{act}}^2 - 4 \gamma_{\text{eff}}^2 K_A^2}}{2 \gamma_{\text{eff}}},$$

where $A_- = A_{\text{crit}}$ is the unstable separatrix and $A_+ = A_{\text{high}}$ is the stable activated state!

## 3. Hypersensitivity Scaling: Crosslinking vs. Immune-Complex Thresholds

Dysregulated effector responses are classically grouped into four hypersensitivity mechanisms: Type I (IgE-Fc$\varepsilon$RI crosslinking on mast cells/basophils), Type II (cell-surface IgG/IgM opsonization and complement/ADCC), Type III (soluble IgG-antigen immune complexes depositing in vascular beds), and Type IV (delayed T-cell/macrophage activation). Quantitatively, Type I degranulation requires multivalent allergen bridging at least two Fc$\varepsilon$RI-bound IgE molecules: maximal crosslinking occurs near equimolar allergen-to-IgE binding-site stoichiometry, while large allergen excess shifts receptors to monovalent occupancy and suppresses bridging (a classic bell-shaped dose-response curve).

## 4. Worked Example: Synthetic Tolerance Separatrix `SynthTol-11`

Evaluate the $S_{\text{Ag}} = 0$ bistable tolerance model `SynthTol-11` with $r_{\text{act}} = 10.0\text{ units/day}$, $K_A = 4.0\text{ units}$, basal decay $\gamma_A = 0.40\text{ day}^{-1}$, Treg suppression $k_{\text{Treg}} = 0.060\text{ (unit}\cdot\text{day)}^{-1}$, and Treg density $R = 10.0\text{ units}$.

1. **Effective clearance rate:**
   $$\gamma_{\text{eff}} = 0.40 + 0.060 \times 10.0 = 1.00\text{ day}^{-1}.$$
2. **Bistability condition check:** Compare $r_{\text{act}} = 10.0$ against $2 \gamma_{\text{eff}} K_A = 2(1.00)(4.0) = 8.0$. Since $10.0 > 8.0$, three fixed points exist ($0$, $A_{\text{crit}}$, $A_{\text{high}}$).
3. **Separatrix and activated steady states:**
   $$A_{\pm} = \frac{10.0 \pm \sqrt{100.0 - 4(1.00)^2(16.0)}}{2(1.00)} = \frac{10.0 \pm \sqrt{36.0}}{2.0} = \frac{10.0 \pm 6.0}{2.0}.$$
   Thus the unstable separatrix is $A_{\text{crit}} = 2.00\text{ units}$ and the high autoreactive state is $A_{\text{high}} = 8.00\text{ units}$.
4. **Effect of Treg depletion:** If Treg density falls from $R = 10.0$ to $R = 5.0$, then $\gamma_{\text{eff}} = 0.40 + 0.30 = 0.70\text{ day}^{-1}$, lowering the separatrix to:
   $$A_{\text{crit}} = \frac{10.0 - \sqrt{100.0 - 4(0.49)(16.0)}}{1.40} = \frac{10.0 - 8.285}{1.40} = 1.225\text{ units},$$
   making the tolerant state far more fragile to small perturbations.

## 5. Model Assumptions and Non-Operational Boundaries

Single-ODE tolerance models aggregate heterogeneous self-antigens, Treg antigen specificity, and lymphoid spatial compartmentalization into lumped scalars. All quantities (`SynthTol-11`) are synthetic educational constructs; this reading provides no autoimmune disease diagnosis, clinical immunotherapy dosing, allergy testing protocols, or medical advice.
