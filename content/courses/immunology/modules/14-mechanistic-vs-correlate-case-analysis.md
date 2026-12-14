# Cumulative Synthesis and Case Analysis: Mechanistic Parameters vs. Empirical Correlates

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Why High-Throughput Immune Readouts Can Confound Underlying Mechanisms

Quantitative immunologists routinely encounter situations where a single macroscopic assay readout—such as an endpoint ELISA titer, an equilibrium $K_d$, an uncompensated flow dot-plot, or a bulk correlation between antibody level and pathogen decay—cannot uniquely distinguish competing physical mechanisms. Across the 14 weeks of this course, four recurring identifiability pitfalls stand out:

1. **Monovalent affinity vs. multivalent avidity confounding:** On a densely coated ELISA plate or viral array ($C_{\text{eff}} \gg K_{d,1}$), two antibodies with different monovalent $K_{d,1}$ and $C_{\text{eff}}$ can produce identical apparent $K_{d,\text{eff}} = K_{d,1}^2 / C_{\text{eff}}$. For example, an antibody with $K_{d,1} = 10.0\text{ nM}$ at $C_{\text{eff}} = 500\text{ nM}$ yields $K_{d,\text{eff}} = 0.1961\text{ nM}$ (exact formula $K_{d,1}/(1 + C_{\text{eff}}/K_{d,1})$), whereas a weaker Fab with $K_{d,1} = 20.0\text{ nM}$ on an ultra-dense $C_{\text{eff}} = 2020\text{ nM}$ array yields the *exact same* $K_{d,\text{eff}} = 0.1961\text{ nM}$! Measuring binding on a single high-density plate cannot separate intrinsic Fab affinity from epitope-density avidity.
2. **Kinetic proofreading vs. receptor occupancy degeneracy:** As established in Week 7, equilibrium $K_d$ cannot predict T-cell activation when a fast-on/fast-off ligand and a slow-on/slow-off ligand share the same ratio $k_{\text{off}} / k_{\text{on}}$: the slow-$k_{\text{off}}$ ligand completes $N$ proofreading steps with far higher probability $\Phi_N = [k_p/(k_p + k_{\text{off}})]^N$.
3. **Spillover-induced false double-positive populations in flow cytometry:** Leaving $\mathbf{M} \ne \mathbf{I}$ uncompensated causes a bright single-positive marker ($x_1 = 2000\text{ AU}, x_2 = 0$) to appear at $y_2 = s_{12} x_1 = 500\text{ AU}$—mimicking a dual-positive cell subset unless $\mathbf{M}^{-1}\mathbf{y}$ is applied and fluorescence-minus-one (FMO) spread bounds are tracked.
4. **Empirical correlate vs. causal effector clearance:** In within-host ODE dynamics, a rising non-neutralizing antibody titer can correlate strongly over time with declining pathogen load simply because both are driven by expanding CD8+ CTL clearance $k_E E > M_{\text{inf}} - \delta$. Mistaking a passive correlate for the causal clearance term mispredicts what happens when either compartment is selectively perturbed.

## 2. Breaking Parameter Degeneracies with Orthogonal Perturbations

How does a quantitative modeler break these degeneracies cleanly?
- **To separate monovalent affinity from multivalent avidity:** Repeat binding measurements using **monovalent Fab fragments** (eliminating bivalent bridging so $K_{d,\text{eff}} \equiv K_{d,1}$) or systematically titrate surface **epitope spacing** (varying $C_{\text{eff}}$ across low- and high-density regimes).
- **To separate fast-off vs. slow-off ligands of equal $K_d$:** Measure real-time **dissociation kinetics** ($k_{\text{off}}$ via SPR washout or single-molecule dwell distributions) rather than endpoint equilibrium alone.
- **To separate spillover spread from true co-expression:** Apply full compensation $\mathbf{x}_{\text{comp}} = \mathbf{M}^{-1}\mathbf{y}$ and benchmark gating thresholds using **fluorescence-minus-one (FMO)** controls that retain the exact spreading variance $(\sigma_1^2 + s_{21}^2 \sigma_2^2)/\Delta^2$ without biological signal in the gated channel.
- **To separate causal effector mechanisms from passive correlates:** Test perturbation sensitivity in the ODE system—specifically measuring whether altering $E$ shifts $R_{\text{eff}} = M_{\text{inf}}/(\delta + k_E E)$ across the threshold $R_{\text{eff}} = 1$ while holding passive biomarkers constant.

## 3. Worked Synthesis Case: Synthetic Construct Pair `SynthCase-14A` and `SynthCase-14B`

Compare two synthetic antibodies `SynthCase-14A` ($K_{d,1} = 10.0\text{ nM}$, $C_{\text{eff}} = 500\text{ nM}$) and `SynthCase-14B` ($K_{d,1} = 25.0\text{ nM}$, $C_{\text{eff}} = 3162.5\text{ nM}$).

1. **Identical high-density apparent $K_{d,\text{eff}}$:**
   $$K_{d,\text{eff}}(A) = \frac{10.0}{1 + 500 / 10.0} = \frac{10.0}{51.0} = 0.1961\text{ nM}, \qquad K_{d,\text{eff}}(B) = \frac{25.0}{1 + 3162.5 / 25.0} = \frac{25.0}{127.5} = 0.1961\text{ nM}.$$
   A single dense-antigen binding assay measures $0.1961\text{ nM}$ for both and cannot distinguish them!
2. **Sparsely coated perturbation ($C_{\text{eff}} \to 25.0\text{ nM}$):** Now $K_{d,\text{eff}}(A) = 10.0 / (1 + 2.50) = 2.857\text{ nM}$, whereas $K_{d,\text{eff}}(B) = 25.0 / (1 + 1.00) = 12.50\text{ nM}$—exposing a $4.375$-fold intrinsic affinity gap.
3. **Within-host neutralization coupling:** If `SynthCase-14A` reduces $M_{\text{inf}}$ from $3.00\text{ day}^{-1}$ to $1.80\text{ day}^{-1}$ while $\delta = 0.40\text{ day}^{-1}$ and $k_E = 0.050\text{ (cell}\cdot\text{day)}^{-1}$, the required cellular effector threshold drops from $(3.00 - 0.40)/0.050 = 52.0$ cells down to $(1.80 - 0.40)/0.050 = 28.0$ cells.
4. **Spillover check:** If an uncompensated cytometry gate flags $y_2 > 300\text{ AU}$ as positive when $x_1 = 1500\text{ AU}, x_2 = 0$, and $s_{12} = 0.25$, raw $y_2 = 0.25 \times 1500 = 375\text{ AU}$ triggers a false positive until $\mathbf{M}^{-1}\mathbf{y}$ restores $x_2 = 0\text{ AU}$.

## 4. Model Assumptions and Non-Operational Boundaries

Identifiability bounds derived here apply to simplified linear/Langmuir/ODE models with known stoichiometry and noise-free parameters. All constructs (`SynthCase-14A/B`) are synthetic educational models; this case analysis provides no clinical correlate-of-protection certification, patient diagnostic thresholds, vaccine trial design, human dosing, or FDA/EMA regulatory guidance.
