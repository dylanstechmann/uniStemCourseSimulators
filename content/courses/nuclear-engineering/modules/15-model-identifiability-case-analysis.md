# Case Analysis: Model Discrimination and Parameter Identifiability in Synthetic Nuclear Systems

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Non-Uniqueness and Degeneracy in Lumped Nuclear Models

A central lesson of engineering physics is that matching a single macroscopic observable does not uniquely identify microscopic physical parameters. Across neutronics, kinetics, thermal conduction, and radiation shielding, structurally distinct combinations of underlying parameters can produce identical scalar outputs over a limited measurement window:

1. **Criticality buckling degeneracy ($k_\infty$ vs. $M^2$):** In modified one-group theory, $k_{\text{eff}} = k_\infty / (1 + M^2 B_g^2)$. For a single core geometry of fixed $B_g^2$, increasing $k_\infty$ while simultaneously increasing migration area $M^2$ can leave $k_{\text{eff}}$ completely unchanged! Separating $k_\infty$ from $M^2$ requires perturbing $B_g^2$ across *multiple* core sizes or reflector configurations (plotting $1/k_{\text{eff}}$ vs. $B_g^2$ or measuring fast-to-thermal flux ratios).
2. **Inhour asymptotic period vs. $\beta_{\text{eff}} / \bar{\lambda}$ degeneracy:** For small positive reactivity ($\rho_0 \ll \beta_{\text{eff}}$), the asymptotic reactor period $T \approx \frac{\beta_{\text{eff}}}{\bar{\lambda}\,\rho_0}$ depends only on the ratio $\rho_0 / (\beta_{\text{eff}} / \bar{\lambda})$ and is nearly insensitive to prompt generation time $\Lambda$. Measuring the immediate prompt-jump ratio $n(0^+)/n_0 = 1/(1 - \rho/\beta_{\text{eff}})$ isolates $\rho_{\$}=\rho/\beta_{\text{eff}}$. Combining that ratio with the small-reactivity asymptotic period $T\approx\beta_{\text{eff}}/(\bar\lambda\rho)$ determines $\bar\lambda$ and $\rho/\beta_{\text{eff}}$, but it still does not separately identify $\rho$ and $\beta_{\text{eff}}$; an independent delayed-fraction calibration or absolute reactivity measurement is required for that split.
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
2. **Breaking degeneracy by increasing test buckling ($B_g^2 = 5.00 \times 10^{-3}\text{ cm}^{-2}$, a 67% increase and therefore a smaller test core):**
   - Model C1 predicts $k_{\text{eff}} = 1.180 / (1 + 60.0 \times 5.00 \times 10^{-3}) = 1.180 / 1.300 = 0.9077$.
   - Model C2 predicts $k_{\text{eff}} = 1.240 / (1 + 80.0 \times 5.00 \times 10^{-3}) = 1.240 / 1.400 = 0.8857$.
   The $1.67\times$ larger buckling separates C1 and C2 by $\Delta k=0.02198$ and by $\Delta\rho=1/k_{\text{C2}}-1/k_{\text{C1}}=0.027337$, or $2733.7\text{ pcm}$ ($\approx2734\text{ pcm}$), because C2's larger migration area $M^2$ suffers the steeper non-leakage penalty.

Similarly, if two pin models yield the exact same radial drop $\Delta T_{\text{total}} = 600\text{ K}$ at $q' = 20.0\text{ kW/m}$, varying $q'$ linearly checks constant-property linearity, while comparing two pellet radii ($R_f = 4.0\text{ mm}$ vs. $6.0\text{ mm}$) separates $R_f$-dependent gap drop from $R_f$-independent fuel conduction drop.

## 4. Scope Exclusions and Honest Limits

This case analysis addresses mathematical model discrimination and parameter identifiability across idealized synthetic equations. It makes no operational reactor recommendations, safety-case justifications, NRC/regulatory licensing claims, enrichment assessments, or human radiation dose evaluations. All numerical figures are constructed solely for quantitative analytical reasoning.


## 5. Regression View of the Buckling Degeneracy

The criticality relation can be rearranged into a linear form:

$$\frac{1}{k_{\rm eff}}=\frac{1}{k_\infty}+\frac{M^2}{k_\infty}B_g^2.$$

A plot of $1/k_{\rm eff}$ against $B_g^2$ therefore has intercept $1/k_\infty$ and slope $M^2/k_\infty$. A single buckling point gives one value of $1/k_{\rm eff}$ but cannot separate the intercept from the slope. Two points determine a line only when their bucklings differ; if the two bucklings are nearly equal, the slope is ill-conditioned and a small measurement error in $k_{\rm eff}$ produces a large error in $M^2$. The model discrimination problem is therefore also an experimental-design problem: the useful perturbation is the one that maximizes the change in $B_g^2$ while keeping the one-group assumptions credible.

For the synthetic example, Model C1 has $k_\infty=1.180$ and $M^2=60.0$ cm$^2$, so its intercept is $1/1.180=0.84746$ and its slope is $60.0/1.180=50.847$ cm$^2$. Model C2 has intercept $1/1.240=0.80645$ and slope $80.0/1.240=64.516$ cm$^2$. At $B_g^2=3.00\times10^{-3}$ cm$^{-2}$, both lines pass through $1/k_{\rm eff}=1.000$ by construction. At $B_g^2=5.00\times10^{-3}$ cm$^{-2}$, the predicted values are $0.84746+50.847(0.005)=1.1017$ and $0.80645+64.516(0.005)=1.1290$, giving $k_{\rm eff}=0.9077$ and $0.8857$. The separation is about 0.02198 in $k_{\rm eff}$ and 2,733.7 pcm in reactivity ($\Delta\rho=1/k_{\rm C2}-1/k_{\rm C1}$). The example is deliberately chosen so that the difference is visible above rounding; a real experiment would need to show that the separation exceeds the uncertainty in the reactivity measurement.

The conditioning can be quantified with the two buckling values. The slope estimate is $\Delta(1/k)/\Delta B_g^2$. If the reactivity measurement has an uncertainty of $10^{-4}$ in $1/k$ and the buckling spacing is $2.00\times10^{-3}$ cm$^{-2}$, the slope uncertainty from one pair is $0.05$ cm$^2$, which is small compared with the 13.67 cm$^2$ difference between the models. If the spacing were ten times smaller, the slope uncertainty would be $0.50$ cm$^2$, still smaller but no longer negligible. If the spacing were one hundred times smaller, the slope uncertainty would be $5.0$ cm$^2$, still only about $2.7\sigma$ smaller than the 13.67 cm$^2$ model contrast; the two models would remain separated by about $2.7\sigma$, not indistinguishable, though a larger uncertainty or smaller contrast would merge them. This is a concrete illustration of why a second, well-separated perturbation is worth more than many closely spaced replicates.

## 6. Prompt-Jump and Period Consistency

The small-reactivity inhour relation and the prompt-jump relation constrain different combinations of parameters. For a step reactivity below $\beta_{\rm eff}$, the prompt jump is approximately $n(0^+)/n_0=1/(1-\rho/\beta_{\rm eff})$, which depends on the ratio $\rho/\beta_{\rm eff}$ but not separately on the delayed-neutron decay constant. The asymptotic period for small positive reactivity is approximately $T=\beta_{\rm eff}/(\bar\lambda\rho)$, which depends on the ratio $\beta_{\rm eff}/\bar\lambda$ and on $\rho$. A single period measurement therefore constrains $\beta_{\rm eff}/\bar\lambda$ but not the individual values; a prompt-jump measurement adds the ratio $\rho/\beta_{\rm eff}$. Combining them determines the delayed decay constant $\bar\lambda$ and the dollar reactivity $\rho/\beta_{\text{eff}}$, not $\rho$ and $\beta_{\text{eff}}$ separately. Separating $\rho$ from $\beta_{\text{eff}}$ still requires an independent delayed-fraction calibration or an absolute reactivity measurement.

If a synthetic trace reports a prompt jump corresponding to 0.25 dollars and a period corresponding to 0.10 dollars under the same declared parameters, the two observations are inconsistent within the point-kinetics model. The discrepancy could come from spatial harmonics, a drifting reactivity, a detector with a different spatial response, or a delayed-group weighting that the one-group model does not represent. The correct response is not to average the two dollar values. The correct response is to preserve both observations, state the model that connects them, and identify the additional measurement or model refinement that would resolve the inconsistency.

## 7. Design of Orthogonal Probes

An orthogonal probe is a measurement whose sensitivity vector is not parallel to the existing one. For the pin problem, a change in coolant flow moves the film resistance while leaving the fuel integral nearly unchanged; a change in pellet radius moves the gap resistance while leaving the uniform-generation fuel term unchanged; a change in linear heat rate tests the assumed temperature dependence of conductivity. None of these probes is orthogonal in a strict linear-algebra sense over the full nonlinear model, but each has a different dominant sensitivity. The practical test is whether the probe changes the ratio of the parameters' contributions to the observable by more than the measurement uncertainty.

A similar logic applies to the shield. One thickness gives one transmission value, which is a product of an exponential and a buildup factor. A second thickness gives a second value. If the buildup factor is modeled with one unknown coefficient, two thicknesses can identify the attenuation coefficient and the coefficient. If the buildup factor has additional energy or material dependence, two thicknesses are not enough. The identifiability statement must match the number of unknown parameters, not merely the number of measurements.

## 8. Scope and Evidence Boundary

The examples are mathematical and synthetic. They demonstrate when parameters are structurally non-identifiable and how a perturbation can break a degeneracy. They do not establish a calibration hierarchy, an operational procedure, a licensing basis, or a radiation-protection limit. A real measurement program would also need to characterize detector response, spatial effects, and systematic uncertainties that the synthetic traces omit. The capstone-level lesson is the discipline of stating what the data can and cannot determine.
