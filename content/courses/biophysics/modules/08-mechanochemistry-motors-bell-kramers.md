# Mechanochemistry & Molecular Motors: Kramers Escape, Bell Unbinding & Brownian Ratchets

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Kramers Barrier Crossing and Bell Force-Accelerated Unbinding

Macromolecular ligand dissociation, protein unfolding, and focal-adhesion bond rupture occur by thermally activated escape over a free-energy barrier $\Delta G^\ddagger$ in an overdamped viscous solvent. In Kramers' reaction-rate theory, the zero-force escape rate scales as:

$$k_0 = k_a \exp\!\left(-\frac{\Delta G^\ddagger}{k_B T}\right),$$

where the prefactor $k_a \propto \frac{\omega_0 \omega_b}{2\pi \gamma}$ depends inversely on viscous friction $\gamma$ and on the curvatures $\omega_0, \omega_b$ of the bound well and barrier top.

When an external tensile force $F$ pulls along the reaction coordinate toward a sharp transition state located at distance $x^\ddagger$ from the bound minimum, mechanical work lowers the effective barrier by $F x^\ddagger$ ($\Delta G^\ddagger(F) \approx \Delta G^\ddagger(0) - F x^\ddagger$). This yields **Bell's slip-bond law** (1978):

$$k_{\text{off}}(F) = k_0 \exp\!\left(\frac{F x^\ddagger}{k_B T}\right) = k_0 \exp\!\left(\frac{F}{F_b}\right), \qquad F_b \equiv \frac{k_B T}{x^\ddagger},$$

with mean bond lifetime $\tau(F) = 1 / k_{\text{off}}(F)$. Here $F_b$ is the characteristic thermal force scale: applying force $F = F_b \ln 2 \approx 0.693\, F_b$ halves the mean bond lifetime, whereas $F = F_b$ accelerates unbinding by a factor of $e \approx 2.718$. Conversely, some adhesion complexes exhibit *catch-bond* behavior at low forces ($dk_{\text{off}}/dF < 0$ before reverting to slip at high $F$), requiring at least a two-pathway or allosteric barrier model rather than single-barrier Bell scaling.

## 2. Molecular Motors, Stall Force, and Thermodynamic Efficiency

Cytoskeletal motors (kinesin, myosin, dynein) and rotary ATP synthases convert chemical free energy $\Delta \mu_{\text{ATP}}$ into directed mechanical work $F_{\text{load}} \delta$ per discrete step $\delta$ while operating in the overdamped Brownian regime ($Re \ll 1$). Unlike macroscopic engines, molecular motors do not coast on inertia; instead, asymmetric chemical gating rectifies thermal diffusion (**Brownian ratchet** / power-stroke mechanochemical cycles).

Consider a tightly coupled 1-to-1 motor consuming one ATP per forward step $\delta$ against a constant opposing load $F > 0$. By the second law of thermodynamics, net forward motion is impossible once mechanical work per step exceeds chemical free energy input:

$$F_{\text{stall}} \le \frac{\Delta \mu_{\text{ATP}}}{\delta}.$$

Under typical physiological conditions ($\Delta \mu_{\text{ATP}} \approx 80\text{–}100\text{ pN}\cdot\text{nm} \approx 20\text{–}24\,k_B T$ per molecule), a kinesin dimer taking $\delta = 8.0\text{ nm}$ steps has an ideal tight-coupling upper bound $F_{\max} = 100 / 8.0 = 12.5\text{ pN}$; observed stall forces around $6\text{–}7\text{ pN}$ reflect incomplete mechanical-to-chemical efficiency ($\eta = \frac{F_{\text{load}} \delta}{\Delta \mu_{\text{ATP}}} \approx 50\%$) or futile ATP hydrolysis slippage.

In a simple reversible two-state stepping cycle with forward rate $k_+(F) = k_+^0 e^{-F \delta_+ / (k_B T)}$ and backward rate $k_-(F) = k_-^0 e^{+F \delta_- / (k_B T)}$ ($\delta_+ + \delta_- = \delta$), stall occurs where forward and backward fluxes balance ($k_+(F_{\text{stall}}) = k_-(F_{\text{stall}})$):

$$F_{\text{stall}} = \frac{k_B T}{\delta} \ln\!\left(\frac{k_+^0}{k_-^0}\right), \qquad v(F) = \delta \left[k_+(F) - k_-(F)\right].$$

Notice that the stall force is purely thermodynamic ($k_+^0 / k_-^0 = e^{\Delta \mu_{\text{eff}} / k_B T}$), whereas the unloaded velocity $v(0) = \delta(k_+^0 - k_-^0)$ is kinetic!

## 3. Worked Example: Synthetic Bell Rupture & Motor Stall Balance

Suppose a synthetic tether bond `SynthBond-8` follows Bell's law with $k_0 = 0.040\text{ s}^{-1}$ and $x^\ddagger = 0.70\text{ nm}$ at $T = 298.0\text{ K}$ ($k_B T = 4.114\text{ pN}\cdot\text{nm}$).

1. **Thermal force scale:** $F_b = \frac{4.114}{0.70} = 5.877\text{ pN}$.
2. **Unbinding rate and lifetime at $F = 11.754\text{ pN}$ ($F/F_b = 2.00$):**
   $$k_{\text{off}} = 0.040\, e^{2.00} = 0.040 \times 7.3891 = 0.2956\text{ s}^{-1}, \qquad \tau = \frac{1}{0.2956} = 3.383\text{ s}.$$
3. **Synthetic motor stall and efficiency:** A separate synthetic motor `SynthMotor-8` steps $\delta = 8.0\text{ nm}$ using $\Delta \mu_{\text{ATP}} = 88.0\text{ pN}\cdot\text{nm}$ per cycle with zero-load forward/backward ratio $k_+^0 / k_-^0 = 5.0 \times 10^4$ ($k_B T / \delta = 0.51425\text{ pN}$):
   $$F_{\text{stall}} = 0.51425 \ln(5.0 \times 10^4) = 0.51425 \times 10.8198 = 5.564\text{ pN}.$$
   Its stall-point mechanochemical efficiency relative to $\Delta \mu_{\text{ATP}}$ is $\eta_{\text{stall}} = \frac{5.564 \times 8.0}{88.0} = 0.5058$ (50.6%).

## 4. Model Assumptions and Boundaries

Bell's equation assumes a force-independent transition-state position $x^\ddagger$ and an infinitely steep barrier; compliant harmonic wells (Dudko–Hummer–Szabo theory) introduce curvature corrections at high loading forces. Motor stall ratios assume tight coupling with negligible ATP synthesis reversal or off-pathway detachment. All parameters are synthetic teaching models with no clinical or wet-lab protocol claims.
