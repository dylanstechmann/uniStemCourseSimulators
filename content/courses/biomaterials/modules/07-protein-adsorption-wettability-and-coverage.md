# Protein adsorption: wettability, coverage and the layer that cells actually meet

Within seconds of contact with blood, serum or culture medium, a material is coated with proteins. Cells then never meet the bare material; they meet this adsorbed layer, and which proteins it holds, how many, in what orientation and how tightly bound depend on both the surface and the fluid. This lesson quantifies three things with simple models: how wettability relates to the work of adhesion, how much protein a surface can hold, and how fast protein arrives. It then states what the models leave out. All values are synthetic and illustrative, of a plausible order of magnitude but not measurements of any real material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Use Young's equation and the work of adhesion to compare the wettability of surfaces.
2. Apply the Langmuir isotherm and a molecular footprint to compute coverage, the concentration for a target coverage and the monolayer capacity.
3. Estimate diffusion-limited protein arrival and evaluate what a measurement of adsorbed protein does and does not show.

## Wettability and the work of adhesion

A drop of water on a surface makes a contact angle $\theta$ that balances three surface tensions, as in Young's equation:

$$\cos\theta = \frac{\gamma_{sv} - \gamma_{sl}}{\gamma_{lv}}$$

where $\gamma_{sv}$ is the solid–vapor, $\gamma_{sl}$ the solid–liquid and $\gamma_{lv}$ the liquid–vapor tension. With synthetic values $\gamma_{sv} = 35$, $\gamma_{sl} = 10$ and $\gamma_{lv} = 72\text{ mN/m}$, $\cos\theta = 0.347$ and θ = **69.7°**. The work of adhesion between water and the surface is:

$$W_a = \gamma_{lv}(1 + \cos\theta)$$

For $\theta = 65^\circ$ this is $72 \times (1 + 0.4226) =$ **102.4 mN/m**, and for a more hydrophobic surface with $\theta = 110^\circ$ it is 47.4 mN/m. A larger contact angle means water adheres less strongly. Hydrophobic surfaces tend to adsorb more protein and to hold it more tightly, because proteins expose hydrophobic patches that are driven out of water, but contact angle is only a screening measure: charge, roughness, chemistry and the particular protein all contribute, and two surfaces with equal angles can behave differently.

## How much protein: Langmuir derivation, RSA jamming limit, and capacity

Consider reversible adsorption of a single protein species from bulk concentration $c$ onto equivalent, non-interacting sites with fractional occupancy $\theta = \Gamma / \Gamma_{\max}$. Setting the net adsorption flux $d\theta / dt = k_{\text{on}} c (1 - \theta) - k_{\text{off}} \theta = 0$ and defining the affinity constant $K = k_{\text{on}}/k_{\text{off}} = 1/K_d$ (linked to adsorption free energy via $\Delta G^\circ_{\text{ads}} = -RT \ln K$) yields the **Langmuir monolayer adsorption isotherm**:

$$\Gamma(c) = \Gamma_{\max} \frac{K c}{1 + K c} = \Gamma_{\max} \frac{c}{K_d + c}$$

with $\Gamma_{\max}$ the monolayer capacity and $K_d = 1/K$ the concentration at half coverage. **Synthetic values:** $\Gamma_{\max} = 3.0\text{ mg/m}^2$ and $K_d = 0.05\text{ mg/mL}$ ($K = 20\text{ mL/mg}$). At $c = 0.2\text{ mg/mL}$, coverage is $c/(K_d + c) = 0.80$ and Γ = 2.4 mg/m². Raising $c$ to $1.0\text{ mg/mL}$ increases coverage only to $0.95$, because the isotherm saturates: reaching $90\%$ coverage needs $c = 9 K_d =$ **0.45 mg/mL**.

The geometric upper bound on monolayer capacity comes from molecular size. A molecule of molar mass $M$ that occupies a footprint $A$ gives continuous-coverage packing $\Gamma_{\max} = M / (N_A A)$. For a $66\text{ kDa}$ protein ($66\text{ kg/mol}$) lying side-on with $A = 50\text{ nm}^2$, $\Gamma_{\max} = 66 / (6.022 \times 10^{23} \times 50 \times 10^{-18}) =$ **2.19 mg/m²**; standing end-on with $A = 20\text{ nm}^2$ it could hold 5.48 mg/m². Orientation changes both the mass held and which parts of the protein, including cell-binding sites, face the solution.

**Random Sequential Adsorption (RSA) steric jamming limit.** Real globular proteins often adsorb quasi-irreversibly without diffusing laterally to rearrange into an ordered lattice. When hard disks arrive randomly and cannot overlap or slide, excluded-area gaps smaller than one molecular diameter remain permanently unfilled, causing coverage to jam at the universal **RSA steric limit**:

$$\theta_{\text{jam}} \approx 0.547 \quad (54.7\%), \qquad \Gamma_{\text{RSA}} = \theta_{\text{jam}}\,\frac{M}{N_A A_{\text{disk}}}$$

Compare this with close-packed hexagonal circles ($\theta_{\text{HCP}} = \pi / (2\sqrt{3}) \approx 0.907$): for our $66\text{ kDa}$ hard-disk protein ($M/(N_A A) = 2.19\text{ mg/m}^2$), irreversible RSA jams at $\Gamma_{\text{RSA}} \approx 1.20\text{ mg/m}^2$ versus $1.99\text{ mg/m}^2$ for hexagonal close packing—meaning measured sub-monolayer mass can reflect geometric jamming rather than low affinity.

## How fast: diffusion-limited arrival and Vroman competitive exchange

For a surface that captures every protein that reaches it from a still solution of concentration $C$, integrating the Cottrell/Ward–Tordai semi-infinite diffusive flux $J(t) = C\sqrt{D/(\pi t)}$ over $[0, t]$ yields:

$$\Gamma(t) = 2 C \sqrt{\frac{D t}{\pi}}$$

With $D = 60\text{ }\mu\text{m}^2/\text{s}$ and $C = 0.2\text{ mg/mL}$, Γ(1 s) = **1.75 mg/m²**, which is already 58% of the capacity above, and half of the capacity ($1.5\text{ mg/m}^2$) is reached after $t = \pi (\Gamma / 2C)^2 / D =$ **0.74 s**. Transport to the surface is therefore rarely the slow step for a concentrated solution: within seconds the surface is crowded, and what happens next is rearrangement and exchange.

In a mixture, each protein arrives at a rate proportional to $C\sqrt{D}$. Using illustrative plasma-like values, albumin at $40\text{ mg/mL}$ with $D = 61\text{ }\mu\text{m}^2/\text{s}$ arrives $(40/3) \times \sqrt{61/20} =$ **23.3 times** faster than fibrinogen at $3\text{ mg/mL}$ with $D = 20\text{ }\mu\text{m}^2/\text{s}$. Yet proteins with higher affinity can displace the early arrivers over time (the **Vroman effect**), so the composition of the layer at one second differs from that at one hour.

**Competitive two-species Vroman energetics.** Extending the Langmuir site balance to two competing species ($1$ = abundant, fast arriver; $2$ = scarcer, higher-affinity displacer) sharing free site fraction $\theta_0 = 1 - \theta_1 - \theta_2$ gives equilibrium coverages:

$$\theta_1 = \frac{K_1 c_1}{1 + K_1 c_1 + K_2 c_2}, \qquad \theta_2 = \frac{K_2 c_2}{1 + K_1 c_1 + K_2 c_2}, \qquad \frac{\theta_2}{\theta_1} = \frac{K_2 c_2}{K_1 c_1} = \frac{c_2}{c_1}\exp\!\left(-\frac{\Delta\Delta G^\circ_{\text{ads}}}{RT}\right)$$

where $\Delta\Delta G^\circ_{\text{ads}} = \Delta G^\circ_2 - \Delta G^\circ_1 = -RT\ln(K_2/K_1)$ is the binding free-energy advantage of species 2. For synthetic values $c_1 = 40.0\text{ mg/mL}$, $K_1 = 0.20\text{ mL/mg}$ ($K_1 c_1 = 8.0$) competing with $c_2 = 2.50\text{ mg/mL}$, $K_2 = 12.0\text{ mL/mg}$ ($K_2 c_2 = 30.0$, corresponding to $\Delta\Delta G^\circ_{\text{ads}} = -10.55\text{ kJ/mol}$ at $310\text{ K}$), species 1 arrives first by mass action, yet equilibrium shifts to $\theta_2 = 30/39 = 0.769$ versus $\theta_1 = 8/39 = 0.205$.

### Quantitative protein-interface model trade-off table

| Adsorption model / regime | Governing relation | Saturation / key ceiling | Governing physical driver | Principal blind spot |
| --- | --- | --- | --- | --- |
| Reversible Langmuir monolayer | $\Gamma = \Gamma_{\max} K c / (1 + K c)$ | $\theta \to 1$ as $Kc \gg 1$ | Equilibrium affinity $K = k_{\text{on}}/k_{\text{off}}$ | Ignores lateral repulsion, unfolding, and irreversibility |
| RSA irreversible hard-disk model | $\Gamma_{\text{RSA}} = 0.547\,M / (N_A A)$ | $\theta_{\text{jam}} \approx 54.7\%$ | Steric exclusion without lateral mobility | Assumes rigid non-deforming disks; ignores post-adsorption spreading |
| Hexagonal close-packed ceiling | $\Gamma_{\text{HCP}} = 0.907\,M / (N_A A)$ | $\theta_{\text{HCP}} \approx 90.7\%$ | Ideal 2D ordered packing | Rarely reached without surface mobility or end-on reorientation |
| Diffusion-limited arrival (Ward–Tordai) | $\Gamma(t) = 2 c \sqrt{Dt/\pi}$ | Valid until $\theta \gtrsim 0.5$ | Bulk supply flux $c\sqrt{D}$ | Assumes zero barrier and stagnant fluid (no convection) |
| Competitive Vroman exchange | $\theta_2/\theta_1 = (K_2 c_2)/(K_1 c_1)$ | Thermodynamic winner dominates at long $t$ | Free-energy advantage $\Delta\Delta G^\circ = -RT\ln(K_2/K_1)$ | Reversible equilibrium ignores kinetic trapping of denatured early proteins |

## What a measurement of adsorbed protein shows

Techniques such as ellipsometry, surface plasmon resonance, quartz crystal microbalance and labeled-protein counting report an amount or a thickness, each with its own assumptions (a quartz crystal microbalance, for example, also senses coupled water). An amount per area does not say whether the protein is folded, which side faces the cells or whether cell-binding sites are accessible, and results in a single-protein buffer do not transfer to serum. Cells respond to the layer that forms in their own medium, so adhesion should be measured under the conditions of use.

## Common mistakes

- Treating the contact angle as a direct measure of how much protein adsorbs.
- Treating a monolayer as a fixed number, when orientation changes the capacity.
- Expecting coverage to rise in proportion to concentration after the isotherm saturates.
- Taking the most abundant protein in solution as the one that stays on the surface.
- Reading adsorbed mass as biological activity.
- Concluding from a single-protein result that the same layer forms in serum.

## Worked example

**Problem.** A synthetic 45 kDa protein has a side-on footprint of 30 nm², K_d = 0.1 mg/mL and D = 80 μm²/s. At C = 0.3 mg/mL, what is the capacity, the equilibrium amount and the diffusion-limited time to reach it?

**Step 1: capacity.** Γ_max = 45/(6.022 × 10²³ × 30 × 10⁻¹⁸) = 2.49 mg/m².

**Step 2: equilibrium amount.** Coverage = 0.3/(0.1 + 0.3) = 0.75, so Γ = 2.49 × 0.75 = 1.87 mg/m².

**Step 3: arrival time.** With Γ = 1.87 mg/m² = 1.87 × 10⁻⁶ kg/m², C = 0.3 mg/mL = 0.3 kg/m³ and D = 80 μm²/s = 8.0 × 10⁻¹¹ m²/s, t = π (Γ / 2C)² / D = π × (1.87 × 10⁻⁶ / 0.6)² / (8.0 × 10⁻¹¹) = 0.38 s.

**Step 4: reading the result.** Transport takes well under a second here, so any slower change in the layer comes from rearrangement or exchange, not from delivery of protein.

## Limits of this lesson

All values are synthetic. The Langmuir model assumes reversible adsorption on identical sites without lateral interaction, while real protein adsorption is often partly irreversible and changes with time; the diffusion-limited formula assumes a perfectly absorbing surface and still solution, and ignores convection, which matters in flow. This lesson says nothing about the response of any real cell or tissue to any real material.
