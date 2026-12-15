# Case Analysis: Model Discrimination and Parameter Identifiability in Synthetic Nuclear Systems

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Non-Uniqueness and Degeneracy in Lumped Nuclear Models

A central lesson of engineering physics is that matching a single macroscopic observable does not uniquely identify microscopic physical parameters. Across neutronics, kinetics, thermal conduction, and radiation shielding, structurally distinct combinations of underlying parameters can produce identical scalar outputs over a limited measurement window:

1. **Criticality buckling degeneracy ($k_\infty$ vs. $M^2$):** In modified one-group theory, $k_{\text{eff}} = k_\infty / (1 + M^2 B_g^2)$. For a single core geometry of fixed $B_g^2$, increasing $k_\infty$ while simultaneously increasing migration area $M^2$ can leave $k_{\text{eff}}$ completely unchanged! Separating $k_\infty$ from $M^2$ requires perturbing $B_g^2$ across *multiple* core sizes or reflector configurations (plotting $1/k_{\text{eff}}$ vs. $B_g^2$ or measuring fast-to-thermal flux ratios).
2. **Inhour asymptotic period vs. $\beta_{\text{eff}} / \bar{\lambda}$ degeneracy:** For small positive reactivity ($\rho_0 \ll \beta_{\text{eff}}$), the asymptotic reactor period $T \approx \frac{\beta_{\text{eff}}}{\bar{\lambda}\,\rho_0}$ depends only on the ratio $\rho_0 / (\beta_{\text{eff}} / \bar{\lambda})$ and is nearly insensitive to prompt generation time $\Lambda$. Measuring *both* the immediate prompt-jump ratio $n(0^+)/n_0 = 1/(1 - \rho/\beta_{\text{eff}})$ (which directly isolates $\rho_{\$}$) *and* the asymptotic period (or pulsed-neutron decay $\alpha = (\beta_{\text{eff}} - \rho)/\Lambda$ at subcriticality) breaks the degeneracy between reactivity magnitude, delayed fraction, and generation time.
3. **Fuel-pin total thermal resistance degeneracy:** Measuring only fuel centerline temperature $T_{\text{max}}$ and coolant temperature $T_c$ at one power level determines the sum $\mathcal{R}_{\text{pin}} = \mathcal{R}_{\text{film}} + \mathcal{R}_{\text{clad}} + \mathcal{R}_{\text{gap}} + \mathcal{R}_{\text{fuel}}$, leaving gap conductance $h_g$ and fuel conductivity $k_f$ confounded. Varying pellet radius $R_f$ (since $\Delta T_{\text{gap}} \propto 1/R_f$ whereas $\Delta T_{\text{fuel}} = q'/(4\pi k_f)$ is independent of $R_f$) or varying coolant flow rate (which perturbs only $\mathcal{R}_{\text{film}}$) isolates individual thermal resistances.
4. **Uncollided attenuation vs. buildup degeneracy:** A single broad-beam detector reading behind one slab thickness $x$ yields $T_\gamma = B(\mu x) e^{-\mu x}$, which cannot separately identify $\mu$ and buildup parameters without multi-thickness measurements or energy-resolved spectroscopy separating unscattered photopeak photons from Compton-scattered continuum photons.

## 2. Diagnostic Signatures of Modeling Artifacts vs. Physical Behavior

When reconciling synthetic datasets (such as `labs/kinetics-shielding-traces.csv`), inspect orthogonal consistency checks before adjusting model parameters:
- **Inhour vs. prompt-jump consistency:** If a synthetic trace reports a prompt-jump amplitude $n(0^+)/n_0$ that implies $\rho_{\$} = \$0.25$ while its reported asymptotic period $T$ corresponds to $\rho_{\$} = \$0.10$ under the stated $(\beta_{\text{eff}}, \bar{\lambda})$, either spatial higher-harmonic contamination is distorting the local detector, reactivity is drifting due to rapid feedback, or an unmodeled delayed-neutron group weighting mismatch is present.
- **Missing or blank channels:** When a detector channel (such as gamma transmission behind a shield) is blank, treating the missing field as zero transmission falsely implies infinite attenuation; missing channels must remain explicitly flagged as unrecorded.
- **Correlated multi-parameter sweeps:** Rows sharing identical base composition or sequential power steps are non-independent model realizations, not statistically independent replicate experiments.

## 3. Worked Example: Breaking Two Parameter Degeneracies

Suppose two competing synthetic core models predict the exact same bare critical geometric buckling $B_g^2 = 3.00 \times 10^{-3}\text{ cm}^{-2}$ ($k_{\text{eff}} = 1.000$):
- **Model C1:** $k_\infty = 1.180$, $M^2 = 60.0\text{ cm}^2$.
- **Model C2:** $k_\infty = 1.240$, $M^2 = 80.0\text{ cm}^2$.

1. **Bare criticality degeneracy check:**
   - Model C1: $B_m^2 = (1.180 - 1)/60.0 = 3.00 \times 10^{-3}\text{ cm}^{-2}$, giving $k_{\text{eff}} = 1.180 / (1 + 0.180) = 1.000$.
   - Model C2: $B_m^2 = (1.240 - 1)/80.0 = 3.00 \times 10^{-3}\text{ cm}^{-2}$, giving $k_{\text{eff}} = 1.240 / (1 + 0.240) = 1.000$.
   At $B_g^2 = 3.00 \times 10^{-3}\text{ cm}^{-2}$, C1 and C2 are mathematically indistinguishable!
2. **Breaking degeneracy via a smaller test buckling ($B_g^2 = 5.00 \times 10^{-3}\text{ cm}^{-2}$):**
   - Model C1 predicts $k_{\text{eff}} = 1.180 / (1 + 60.0 \times 5.00 \times 10^{-3}) = 1.180 / 1.300 = 0.9077$.
   - Model C2 predicts $k_{\text{eff}} = 1.240 / (1 + 80.0 \times 5.00 \times 10^{-3}) = 1.240 / 1.400 = 0.8857$.
   Doubling leakage separates C1 and C2 by $\Delta k = 0.0220$ ($2200\text{ pcm}$) because C2's larger migration area $M^2$ suffers steeper non-leakage penalty.

Similarly, if two pin models yield the exact same radial drop $\Delta T_{\text{total}} = 600\text{ K}$ at $q' = 20.0\text{ kW/m}$, varying $q'$ linearly checks constant-property linearity, while comparing two pellet radii ($R_f = 4.0\text{ mm}$ vs. $6.0\text{ mm}$) separates $R_f$-dependent gap drop from $R_f$-independent fuel conduction drop.

## 4. Scope Exclusions and Honest Limits

This case analysis addresses mathematical model discrimination and parameter identifiability across idealized synthetic equations. It makes no operational reactor recommendations, safety-case justifications, NRC/regulatory licensing claims, enrichment assessments, or human radiation dose evaluations. All numerical figures are constructed solely for quantitative analytical reasoning.
