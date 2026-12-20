# Central and Peripheral Tolerance, Regulatory Checkpoints, and Bistable Thresholds

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Layered Checkpoints Preventing Self-Reactivity

Random V(D)J recombination inevitably generates self-reactive antigen receptors. Immunity therefore enforces layered central and peripheral tolerance:
- **Central tolerance:** In the thymus (T cells) and bone marrow (B cells), strongly self-reactive clones undergo **clonal deletion**, **receptor editing** (secondary light-chain $V\text{–}J$ rearrangement in B cells), or diversion into natural **Foxp3+ regulatory T cells (nTregs)**.
- **Peripheral tolerance:** Escaped low-to-moderate-affinity autoreactive clones are held quiescent by **anergy** (Signal 1 without CD28 Signal 2), inhibitory checkpoints (**CTLA-4**, **PD-1** recruiting SHP-2), high-affinity IL-2 consumption by CD25$^{\text{high}}$ Tregs, and suppressive cytokines (IL-10, TGF-$\beta$).

Because autoreactive lymphocytes persist at measurable frequencies even in healthy hosts, tolerance is fundamentally a **dynamical steady state** rather than complete physical elimination of self-specific clones.

## 2. Bistable Autoimmune vs. Tolerant Threshold Model

Autocrine IL-2 and inflammatory cytokine feedback among activated autoreactive effector T cells $A$ competes against basal decay $\gamma_A$ and Treg suppression $k_{\text{Treg}} R$:

$$\frac{dA}{dt} = r_{\text{act}} \frac{A^2}{A^2 + K_A^2} + S_{\text{Ag}} - \left(\gamma_A + k_{\text{Treg}} R\right) A,$$

where $r_{\text{act}}$ is maximal self-amplification rate, $K_A$ is half-activation clone density, $S_{\text{Ag}}$ is basal self-antigen/precursor leak, and $\gamma_{\text{eff}} = \gamma_A + k_{\text{Treg}} R$ is effective suppression rate. At $S_{\text{Ag}} = 0$, nonzero steady states satisfy $\gamma_{\text{eff}} A^2 - r_{\text{act}} A + \gamma_{\text{eff}} K_A^2 = 0$, admitting two positive roots whenever $r_{\text{act}} > 2 \gamma_{\text{eff}} K_A$:

$$A_{\pm} = \frac{r_{\text{act}} \pm \sqrt{r_{\text{act}}^2 - 4 \gamma_{\text{eff}}^2 K_A^2}}{2 \gamma_{\text{eff}}},$$

where $A_- = A_{\text{crit}}$ is the unstable **separatrix** and $A_+ = A_{\text{high}}$ is the stable self-reactive attractor.

## 3. Hypersensitivity Scaling: Crosslinking vs. Immune-Complex Thresholds

Dysregulated effector responses span four classical mechanisms: Type I (IgE–Fc$\varepsilon$RI mast-cell crosslinking), Type II (cell-surface IgG/IgM opsonization and complement/ADCC), Type III (soluble IgG-antigen immune complexes), and Type IV (delayed T-cell/macrophage activation). Type I mast-cell degranulation requires multivalent allergen bridging of at least two Fc$\varepsilon$RI-bound IgEs, generating a bell-shaped crosslinking curve that peaks near equimolar stoichiometry and falls at high monovalent allergen excess.

## 4. First-Principles Derivation: Teff–Treg Bistable Tolerance, Quasi-Potential Separatrix, and Central-Peripheral Synergy

### 4.1 Coupled Teff–Treg Tolerance ODE and Time-Scale Reduction

Consider an explicit 2D peripheral-tolerance network coupling autoreactive effector T cells $A(t)$ with antigen-responsive Foxp3+ regulatory T cells $R(t)$ supported by homeostatic thymic input $\sigma_R$, IL-2-driven paracrine Treg expansion $c_{RA} A$, and Treg turnover $\gamma_R$:

$$\frac{dA}{dt} = r_{\text{act}} \frac{A^2}{A^2 + K_A^2} + S_{\text{Ag}} - \left(\gamma_A + k_{\text{Treg}} R\right) A, \qquad \frac{dR}{dt} = \sigma_R + c_{RA} A - \gamma_R R.$$

In two contrasting physiological limits, this coupled system yields transparent stability criteria:
1. **Homeostatic/slow-Treg limit ($c_{RA} A \ll \sigma_R$ or acute perturbation faster than Treg proliferation):** Treg density stays near baseline $R \approx R_0 = \sigma_R/\gamma_R$, reducing dynamics to the exact 1D bistable system $\dot{A} = f(A)$ with $\gamma_{\text{eff}} = \gamma_A + k_{\text{Treg}} R_0$.
2. **Adaptive Treg negative feedback ($c_{RA} > 0$):** At steady state $R^* = R_0 + (c_{RA}/\gamma_R) A$, substituting into $\dot{A} = 0$ adds a quadratic damping term $-k_{\text{Treg}}(c_{RA}/\gamma_R) A^2$ that curbs $A_{\text{high}}$ and can introduce damped Teff–Treg flare-remission oscillations when Treg recruitment lags behind rapid effector bursts.

### 4.2 Local Stability, Saddle-Node Threshold, and Exact Quasi-Potential Escape Barrier

Evaluate the 1D linearized stability derivative $f'(A)$ for $S_{\text{Ag}} = 0$:

$$f'(A) = \frac{2 r_{\text{act}} K_A^2 A}{(A^2 + K_A^2)^2} - \gamma_{\text{eff}}.$$

At either nonzero root $A_\pm$, the fixed-point identity $A_\pm^2 + K_A^2 = (r_{\text{act}}/\gamma_{\text{eff}}) A_\pm$ simplifies $f'(A_\pm)$ algebraically to:

$$f'(A_\pm) = \gamma_{\text{eff}} \left(\frac{2 K_A^2}{A_\pm^2 + K_A^2} - 1\right) = \gamma_{\text{eff}} \left(\frac{K_A^2 - A_\pm^2}{A_\pm^2 + K_A^2}\right).$$

Because $A_- A_+ = K_A^2$ by Vieta's theorem, the roots straddle $K_A$ strictly ($0 < A_- < K_A < A_+$ whenever $r_{\text{act}} > 2\gamma_{\text{eff}} K_A$). Consequently, $f'(A_-) > 0$ (proving $A_{\text{crit}} = A_-$ is strictly an **unstable separatrix**) while $f'(A_+) < 0$ (proving $A_{\text{high}} = A_+$ is **asymptotically stable**), alongside the stable tolerant origin $f'(0) = -\gamma_{\text{eff}} < 0$. The two roots collide and annihilate in an upper **saddle-node bifurcation** precisely when $A_- = A_+ = K_A$, defining the unconditional-tolerance Treg density:

$$\gamma_{\text{eff,SN}} = \frac{r_{\text{act}}}{2 K_A} \implies R_{\text{SN}} = \frac{r_{\text{act}}/(2 K_A) - \gamma_A}{k_{\text{Treg}}}.$$

To quantify resilience of the tolerant basin against stochastic inflammatory fluctuations, integrate the exact 1D **quasi-potential** $U(A) = -\int_0^A f(u)\,du$ (where $\dot{A} = -dU/dA$) using $\frac{u^2}{u^2 + K_A^2} = 1 - \frac{K_A^2}{u^2 + K_A^2}$:

$$U(A) = \int_0^A \left(\gamma_{\text{eff}} u - r_{\text{act}} + \frac{r_{\text{act}} K_A^2}{u^2 + K_A^2}\right) du = \frac{1}{2}\gamma_{\text{eff}} A^2 - r_{\text{act}} A + r_{\text{act}} K_A \arctan\!\left(\frac{A}{K_A}\right).$$

Because $U(0) = 0$ and $U'(A) = -f(A) > 0$ on $(0, A_{\text{crit}})$, the exact **potential barrier height** protecting tolerance is $\Delta U = U(A_{\text{crit}}) > 0$. Under additive immune noise of variance $D_{\text{noise}}$, Kramers escape theory predicts mean waiting time to spontaneous tolerance breakdown scales exponentially as $\tau_{\text{escape}} \propto \exp(\Delta U / D_{\text{noise}})$—so modest Treg loss shrinks both $A_{\text{crit}}$ and $\Delta U$ nonlinearly, sharply accelerating escape probability.

### 4.3 Central and Peripheral Deletion Synergy

Now restore nonzero basal self-antigen / autoreactive-precursor leak $S_{\text{Ag}} > 0$ controlled by thymic central deletion. Raising $S_{\text{Ag}}$ lifts the curve $f(A)$ uniformly upward, moving the low tolerant state $A_{\text{low}}$ rightward toward $A_{\text{crit}}$ until they collide in a *lower* saddle-node bifurcation at the critical leak rate:

$$S_{\text{Ag,crit}} = \max_{0 < A < A_{\text{crit}}} \left(\gamma_{\text{eff}} A - \frac{r_{\text{act}} A^2}{A^2 + K_A^2}\right).$$

Whenever $S_{\text{Ag}} > S_{\text{Ag,crit}}$, the tolerant basin vanishes completely and autoimmune expansion becomes deterministic even from $A(0) = 0$. Central tolerance (AIRE-driven thymic deletion) suppresses $S_{\text{Ag}}$ by orders of magnitude well below $S_{\text{Ag,crit}}$, whereas peripheral Tregs maintain high $\gamma_{\text{eff}}$ to keep both $S_{\text{Ag,crit}}$ and $\Delta U$ large. Losing either layer alone can leave the system marginally intact, whereas impairing both simultaneously collapses the safety margin across the saddle-node boundary.

## 5. Worked Example: Synthetic Tolerance Separatrix `SynthTol-11`

Evaluate $S_{\text{Ag}} = 0$ bistable tolerance model `SynthTol-11` with $r_{\text{act}} = 10.0\text{ units/day}$, $K_A = 4.0\text{ units}$, $\gamma_A = 0.40\text{ day}^{-1}$, $k_{\text{Treg}} = 0.060\text{ (unit}\cdot\text{day)}^{-1}$, and $R = 10.0\text{ units}$.

1. **Effective suppression and bistability check:** $\gamma_{\text{eff}} = 0.40 + 0.060(10.0) = 1.00\text{ day}^{-1}$, and $r_{\text{act}} = 10.0 > 2\gamma_{\text{eff}} K_A = 8.0$, confirming bistability.
2. **Separatrix, activated root, and stability eigenvalues:** $A_\pm = (10.0 \pm \sqrt{100.0 - 64.0})/2.0$, giving $A_{\text{crit}} = 2.00\text{ units}$ ($f'(2.00) = +0.600\text{ day}^{-1}$, unstable) and $A_{\text{high}} = 8.00\text{ units}$ ($f'(8.00) = -0.600\text{ day}^{-1}$, stable). Note $A_- A_+ = 16.0 = K_A^2$.
3. **Quasi-potential barrier height:** At $A_{\text{crit}} = 2.00$,
   $$\Delta U = \frac{1}{2}(1.00)(4.0) - 10.0(2.0) + 40.0 \arctan(0.500) = 2.00 - 20.00 + 18.55 = 0.546\text{ units}^2/\text{day}.$$
4. **Treg depletion sensitivity:** Halving Tregs to $R = 5.0$ lowers $\gamma_{\text{eff}}$ to $0.70\text{ day}^{-1}$ and drops $A_{\text{crit}}$ to $(10.0 - 8.285)/1.40 = 1.225\text{ units}$, shrinking $\Delta U$ more than threefold to $0.145\text{ units}^2/\text{day}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Tolerance Dynamical Regime | Dimensionless / Bifurcation Condition | Fixed Points & Barrier | Immunological Interpretation |
| --- | --- | --- | --- |
| Unconditional monostable tolerance | $\gamma_{\text{eff}} > r_{\text{act}}/(2K_A)$ ($R > R_{\text{SN}}$) | Unique low state $A_{\text{low}}$ | Even large bystander bursts decay back to quiescence |
| Resilient bistable tolerance | $\gamma_{\text{eff}} < r_{\text{act}}/(2K_A)$, $S_{\text{Ag}} \ll S_{\text{Ag,crit}}$ | Large $A_{\text{crit}}$ and $\Delta U$ | Homeostatic quiescence tolerates minor daily perturbations |
| Fragile Treg-depleted regime | $R \ll R_{\text{SN}}$ (small $\gamma_{\text{eff}}$) | Small $A_{\text{crit}}$, collapsed $\Delta U$ | Transient infections easily push $A$ across the separatrix |
| Central-deletion breakdown | $S_{\text{Ag}} > S_{\text{Ag,crit}}$ | Tolerant basin disappears | Deterministic escape into sustained self-reactivity |
| Adaptive Treg overshoot | Large $c_{RA}$ with delay | Complex eigenvalues around $A_{\text{high}}$ | Relapsing-remitting Teff–Treg cycles |

## 7. Model Breakdown & Experimental Confounders

Scalar bistable tolerance ODEs break down under four practical confounders:
1. **Epitope spreading and multi-clone antigen diversity:** Tissue damage during an autoreactive flare releases sequestered intracellular antigens, recruiting new autoreactive specificities and raising $S_{\text{Ag}}$ and $r_{\text{act}}$ dynamically rather than holding them constant.
2. **Spatial segregation in tertiary lymphoid structures:** Autoreactive Teff–Treg competition occurs inside localized target organs where Treg-to-Teff ratios can deviate dramatically from peripheral-blood measurements.
3. **Checkpoint-receptor heterogeneity and exhaustion:** Chronic self-antigen stimulation upregulates PD-1, LAG-3, and anergy transcriptional programs that progressively lower effective $r_{\text{act}}$ over weeks, creating a third exhausted low-function state absent from a two-state Hill model.
4. **Non-operational scope boundaries:** All quantities (`SynthTol-11`) are synthetic educational constructs; this reading provides no autoimmune disease diagnosis, clinical immunotherapy dosing, allergy testing protocols, or medical advice.
