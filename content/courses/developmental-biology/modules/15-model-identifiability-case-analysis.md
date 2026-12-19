# Case Analysis: Distinguishing SDD Gradients, Turing Wavelengths, and Clock–Wavefront Degeneracies

**Course:** Developmental Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, or wet-lab claims.

## 1. Scalar Observation Degeneracies in Developmental Models

In experimental developmental biology, matching a single spatial measurement—such as one boundary coordinate $x_\theta$, one somite width $S$, or one periodic stripe spacing $\Lambda$—almost never uniquely identifies the underlying physical parameters or even the patterning mechanism! Consider three classic **parameter non-identifiabilities**:

1. **SDD Diffusivity–Clearance–Amplitude Degeneracy:** A single boundary coordinate $x_\theta = \sqrt{D/k}\ln(C_0/\theta)$ cannot separate $(D, k)$ individually (any proportional rescaling $D \to \alpha D$, $k \to \alpha k$ leaves $\lambda = \sqrt{D/k}$ invariant!), nor can a single boundary coordinate separate longer $\lambda$ from higher source amplitude $C_0$.
2. **Turing vs. Pre-Patterned Morphogen Stripe Ambiguity:** Observing regularly spaced stripes of period $\Lambda$ on a tissue patch cannot distinguish an autonomous Turing activator–inhibitor instability from a downstream periodic cis-regulatory readout of a monotonic gradient (e.g., *Drosophila* pair-rule stripes driven by non-Turing gap-gene combinations).
3. **Somitogenesis Clock–Wavefront Product Degeneracy:** Measuring only final somite length $S = v_{\text{wf}} T_{\text{clk}} = 200\ \mu\text{m}$ leaves $v_{\text{wf}}$ and $T_{\text{clk}}$ completely confounded along the hyperbola $v_{\text{wf}} T_{\text{clk}} = 200\ \mu\text{m}$: a fast clock with a fast wavefront yields the exact same somite length as a slow clock with a slow wavefront!

## 2. Orthogonal Perturbations That Break Identifiability Loops

Resolving each degeneracy requires **orthogonal perturbations** that probe distinct functional combinations:
- **Separating $D$ from $k$ in SDD gradients:** Steady-state spatial decay measures $\lambda = \sqrt{D/k}$, whereas **FRAP (fluorescence recovery after photobleaching)** or transient ligand pulse-chase measures $D$ directly via $\tau_{\text{diff}} \sim w^2 / D$, uniquely pinning $k = D / \lambda^2$. Alternatively, measuring the boundary shift $\Delta x_\theta = \lambda \ln(C_0'/C_0)$ under a known twofold overexpression of $C_0$ isolates $\lambda$ independently of $\theta$.
- **Separating Turing self-organization from hierarchical pre-patterning:** Changing tissue domain width $L$ or splitting the tissue into sub-fragments tests whether new stripes/spots insert spontaneously at fixed intrinsic wavelength $\Lambda_T$ (Turing) or remain locked to external boundary coordinates (morphogen hierarchy).
- **Separating $v_{\text{wf}}$ from $T_{\text{clk}}$:** Counting somite budding rate $dN_{\text{som}}/dt = 1 / T_{\text{clk}}$ directly measures $T_{\text{clk}}$ in time, breaking the $S = v_{\text{wf}} T_{\text{clk}}$ hyperbola and recovering $v_{\text{wf}} = S / T_{\text{clk}}$.

## 3. Worked Example: Synthetic Degenerate Models `Model-M1` vs. `Model-M2`

Two synthetic morphogen models yield the **exact same** boundary coordinate $x_\theta = 138.63\ \mu\text{m}$ at source $C_0 = 80.0\text{ nM}$ and threshold $\theta = 10.0\text{ nM}$ ($\ln(8) = 2.07944$, so $\lambda = 138.63 / 2.07944 = 66.667\ \mu\text{m}$):
- **`Model-M1` (Fast diffusion, fast clearance):** $D = 40.0\ \mu\text{m}^2/\text{s}$, $k = 0.00900\text{ s}^{-1} \implies \lambda = \sqrt{40.0/0.00900} = 66.667\ \mu\text{m}$.
- **`Model-M2` (Slow diffusion, slow clearance):** $D = 10.0\ \mu\text{m}^2/\text{s}$, $k = 0.00225\text{ s}^{-1} \implies \lambda = \sqrt{10.0/0.00225} = 66.667\ \mu\text{m}$.

Both produce identical steady-state profiles $C(x) = 80.0\,e^{-x/66.667}$! However, a transient photobleaching recovery probe over spot radius $w = 20.0\ \mu\text{m}$ scales as $\tau_{\text{FRAP}} = w^2 / (4 D)$, yielding $\tau_1 = 400 / 160 = 2.50\text{ s}$ for `Model-M1` vs. $\tau_2 = 400 / 40 = 10.00\text{ s}$ for `Model-M2`—a $4.00\times$ temporal separation that cleanly breaks the steady-state $(D, k)$ degeneracy.

## 4. Model Assumptions and Scope Boundaries

Identifiability checks assume idealized parameter constancy across perturbations and neglect feedback loops that co-regulate $D$ and $k$ (such as receptor-mediated internalization coupled to extracellular HSPG binding). All models and numbers are synthetic pedagogical constructs with no clinical diagnostics, human embryo testing, or regulatory claims.
