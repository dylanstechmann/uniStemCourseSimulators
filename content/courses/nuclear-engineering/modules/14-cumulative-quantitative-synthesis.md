# Cumulative Quantitative Synthesis: Multi-Physics Physical Limits in a Synthetic Core–Shield System

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. End-to-End Conservation Chain from Nucleus to Ex-Core Shield

Quantitative nuclear engineering links phenomena spanning fifteen orders of magnitude in space and time—from femtometer nuclear binding forces and sub-microsecond prompt neutron lifetimes to multi-meter shielding slabs and multi-year structural dpa accumulation. Reviewing the complete conservation chain reveals how parameters measured or stipulated in one module propagate deterministically into downstream constraints:

1. **Microscopic nuclear physics to macroscopic neutronics:** Reaction $Q$-values and nuclear cross sections $\sigma_x(E)$ combined with nuclide number densities $N_i$ set macroscopic cross sections $\Sigma_x$, mean free path $\lambda = 1/\Sigma_t$, moderation decrement $\bar{\xi}$, and diffusion length $L = \sqrt{D / \Sigma_a}$.
2. **Spatial balance to criticality and kinetics:** Material composition ($k_\infty$, $M^2$) and finite geometry ($B_g^2$, reflector savings $\delta$) determine steady criticality $k_{\text{eff}}$. Any perturbation $\Delta k$ enters point kinetics as reactivity $\rho = (k_{\text{eff}} - 1)/k_{\text{eff}}$, normalized against delayed fraction $\beta_{\text{eff}}$ to govern prompt jumps and asymptotic inhour periods $T = 1/\omega_0$.
3. **Power history to poisoning, decay heat, and burnup:** Steady flux $\phi_0$ sets equilibrium ${}^{135}\text{Xe}$ reactivity worth and burnup depletion rate ($BU = P_{\text{th}} T_{\text{eff}} / M_{\text{HM},0}$), while shutdown transitions trigger post-shutdown xenon peaking and Way–Wigner decay heat $P_d(t_s, T_0)$ requiring cumulative cooling energy budgets.
4. **Flux and power to thermal conduction, shielding, and dpa:** Linear heat generation rate $q'(z)$ drives radial conduction drops $\Delta T_{\text{film}} + \Delta T_{\text{clad}} + \Delta T_{\text{gap}} + \Delta T_{\text{fuel}}$, while leakage radiation requires broad-beam shielding $B(\mu x)e^{-\mu x}$ and bounds fast-neutron structural damage $\text{dpa} = \bar{\sigma}_D \Phi_{\text{fast}}$.

## 2. Checking Dimensional Consistency and Limiting Scaling Across Modules

Before trusting any multi-module calculation, verify three diagnostic sanity checks:
- **Zero-leakage and infinite-medium limits:** As core radius $R \to \infty$, $B_g^2 \to 0$, $P_{\text{FNL}} \to 1$, $P_{\text{TNL}} \to 1$, and $k_{\text{eff}} \to k_\infty$. Similarly, as shield thickness $x \to 0$, $B(0) \to 1$ and $T_\gamma \to 1$.
- **Prompt-critical singularity check:** As $\rho \to \beta_{\text{eff}}$ ($\rho_{\$} \to \$1.00$), the prompt-jump approximation $n_0 / (1 - \rho_{\$})$ diverges—signaling that the $\Lambda \omega$ inertial term in the full inhour equation can no longer be neglected.
- **Flux-saturation vs. linear regimes:** Equilibrium ${}^{135}\text{Xe}$ scales linearly with $\phi_0$ when $\sigma_{a,X}\phi_0 \ll \lambda_X$ ($\phi_0 \ll 8 \times 10^{12}\text{ cm}^{-2}\cdot\text{s}^{-1}$), whereas ${}^{149}\text{Sm}$ equilibrium is flux-independent for any $\phi_0 > 0$. By contrast, NRT-dpa accumulates linearly with $\phi_{\text{fast}} t$ without saturation.

## 3. Worked Example: Integrated Synthetic Core–Shield Audit

Consider a fictional cylindrical core–shield assembly with $k_\infty = 1.240$, $M^2 = 64.0\text{ cm}^2$, geometric buckling $B_g^2 = 3.20 \times 10^{-3}\text{ cm}^{-2}$, delayed fraction $\beta_{\text{eff}} = 0.00650$, one-group $\bar{\lambda} = 0.0800\text{ s}^{-1}$, steady thermal power $P_0 = 200\text{ MW}$, heavy-metal mass $M_{\text{HM},0} = 20.0\text{ tHM}$, operating duration $T_0 = 250\text{ d} = 2.16 \times 10^7\text{ s}$, midplane pin linear heat rate $q'_{\text{max}} = 24.0\text{ kW/m}$, fuel conductivity $k_f = 3.00\text{ W/(m}\cdot\text{K)}$, and gamma shield $\mu = 0.450\text{ cm}^{-1}$, $x_{\text{sh}} = 18.0\text{ cm}$ with linear buildup $B(\mu x) = 1 + 0.80\,\mu x$:

1. **Criticality and reactivity:**
   $$k_{\text{eff}} = \frac{1.240}{1 + 64.0 \times 3.20 \times 10^{-3}} = \frac{1.240}{1.2048} = 1.02922,$$
   $$\rho = \frac{1.02922 - 1}{1.02922} = 0.02839 = 2839\text{ pcm} = \$4.367.$$
   (An uncompensated bare step of $+\$4.37$ would be far above prompt critical; in a steady model, negative temperature feedback and equilibrium xenon/control poisons compensate excess $k_{\text{eff}}$ back to $1.000$.)
2. **Fuel burnup over $250\text{ d}$:**
   $$BU = \frac{200 \times 250}{20.0} = 2500\text{ MWd/tHM} = 2.50\text{ GWd/tHM}.$$
3. **Way–Wigner decay power at $t_s = 1000\text{ s}$:**
   $$P_d = 200 \times 0.0622\left[1000^{-0.2} - (1000 + 2.16 \times 10^7)^{-0.2}\right] = 12.44(0.25119 - 0.03414) = 2.700\text{ MW}.$$
4. **Fuel radial conduction drop and broad-beam shield transmission:**
   $$\Delta T_{\text{fuel}} = \frac{24{,}000}{4\pi(3.00)} = 636.6\text{ K}, \qquad \mu x = 0.450 \times 18.0 = 8.10,$$
   $$T_\gamma = (1 + 0.80 \times 8.10)\,e^{-8.10} = 7.48 \times 3.035 \times 10^{-4} = 2.270 \times 10^{-3}.$$

## 4. Model Assumptions and Scope Boundaries

Every equation in this synthesis applies first-principles deterministic lumped or one-dimensional approximations to synthetic parameter sets. Coupled 3D spatial flux redistribution, isotopic depletion matrices, two-phase boiling heat transfer, and Monte Carlo variance-reduction shielding lie outside these simplified analytical equations. No real reactor facility, licensing safety margin, or operational procedure is represented or endorsed.


## 5. Cross-Module Ledger and Uncertainty Propagation

A cumulative calculation is only as trustworthy as the ledger that connects its modules. The criticality chain begins with $k_\infty$ and $M^2$, which are themselves collapsed quantities derived from cross sections, number densities, and spectrum. The burnup chain begins with thermal power and heavy-metal mass, not with the neutron flux that produced the power. The decay-heat chain begins with an irradiation time and a cooling time, not with the burnup alone. The conduction chain begins with a linear heat rate and a set of thermal resistances, not with the average core power divided by an assumed pin count. Writing these beginnings explicitly prevents a downstream number from being used as though it were a direct measurement.

The units form a second ledger. The criticality calculation uses $M^2$ in cm$^2$ and $B_g^2$ in cm$^{-2}$, so the product is dimensionless. The burnup calculation uses MWd divided by tHM, which is numerically 1000 times the value in GWd/tHM; equivalently, MWd/tHM divided by 1000 gives GWd/tHM. The denominator convention must be stated. The decay-heat screen uses seconds in both time arguments because the exponent is empirical and not dimensionless in the usual sense. The conduction screen uses watts per metre and kelvin per watt-metre, so the result is kelvin. The shield screen uses a linear attenuation coefficient in cm$^{-1}$ and a thickness in cm, so the exponent is dimensionless. A unit error in any one of these chains usually survives the arithmetic and appears only as an implausible magnitude.

Uncertainty propagation should follow the same graph. If $k_\infty$ has a relative standard uncertainty of 1% and $M^2B_g^2$ has a relative uncertainty of 5%, the relative uncertainty in $1+M^2B_g^2$ is not simply 5%; it is weighted by the share of the denominator. For the example, $M^2B_g^2=0.2048$ and $1+M^2B_g^2=1.2048$, so the leakage term is about 17% of the denominator. A 5% uncertainty in that term contributes roughly $0.05\times0.17=0.85\%$ to the denominator, which combines in quadrature with the 1% numerator uncertainty. The resulting $k_{\rm eff}$ uncertainty is about 1.3%, not 5%. That kind of cancellation is useful, but it must be shown rather than assumed.

The burnup number has a different uncertainty structure. Power calibration, operating time, and heavy-metal mass enter multiplicatively, so their relative uncertainties add in quadrature. A 2% power uncertainty and a 1% mass uncertainty give about 2.2% burnup uncertainty if the time is exact. The decay-heat screen adds the uncertainty of the fitted coefficient and the sensitivity to the irradiation history. The conduction screen adds the uncertainty of the linear heat rate, the gap conductance, and the fuel conductivity. These are not interchangeable percentages, and a single "overall uncertainty" would hide the dominant term.

A reviewer can therefore ask a sharper question than "is the answer right?" The question is whether the dominant uncertainty in each downstream metric has been identified. If the criticality margin is dominated by leakage, the review should focus on the buckling and migration-area inputs. If the burnup is dominated by power calibration, the review should focus on the power measurement. If the centerline temperature is dominated by gap conductance, the review should focus on the gap model. The cumulative calculation is valuable precisely because it makes those dependencies visible.

## 6. Limit Checks and a Worked Reconciliation

The limiting checks in the main text can be turned into numerical assertions. At $B_g^2=0$, the example gives $k_{\rm eff}=1.240$, so the reaction of the model to a vanishing buckling is consistent with the definition of $k_\infty$. At $x_{\rm sh}=0$, the buildup factor is one and the transmission is one, so the shield model reduces to no shield. At $M^2=0$, the leakage denominator is one and the core is infinite-medium; the same limit should hold in any corrected calculation. At $P_0=0$, the burnup and decay-heat terms vanish while the criticality calculation remains a property of the material and geometry. These checks do not prove the model is right, but they catch sign errors and missing terms.

A useful reconciliation is to compute the same physical quantity through two routes. The burnup can be computed from power and time, and independently from the declared heavy-metal mass and the target burnup. For the example, 200 MW for 250 days gives 50,000 MWd; dividing by 20 tHM gives 2,500 MWd/tHM. If a second route starts from 2.5 GWd/tHM and 20 tHM, it must recover 50,000 MWd before converting units. Agreement to the displayed precision is evidence that the denominator convention is consistent. Disagreement by a factor of 1,000 is the signature of a kilograms-versus-tonnes error, which is exactly the kind of mistake that a cumulative ledger is meant to expose.

The same idea applies to the shield. The optical depth is $\mu x=8.10$. The uncollided transmission is $e^{-8.10}=3.035\times10^{-4}$. The linear buildup factor is $1+0.80(8.10)=7.48$, so the broad-beam transmission is $7.48\times3.035\times10^{-4}=2.270\times10^{-3}$. If a reviewer reports only the uncollided value, it understates the broad-beam transmission by a factor of 7.48 and is non-conservative for a transmission bound; it is not the same model. The memo should state which transmission is being used and why.

## 7. Scope and Evidence Boundary

The synthesis uses deterministic lumped or one-dimensional equations with synthetic constants. It does not resolve three-dimensional flux redistribution, isotopic depletion chains, two-phase boiling, or Monte Carlo transport. It also does not establish a licensing safety margin, a facility operating procedure, or a qualification of any real component. The numerical checks are internally consistent by construction; they are not experimental validation. The appropriate conclusion is that the synthetic ledger closes under its stated assumptions, not that a real system would behave the same way.
