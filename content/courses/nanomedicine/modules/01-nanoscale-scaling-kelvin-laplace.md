# Module 1: Nanoscale Scaling Laws — Surface-to-Volume Ratio, Kelvin Solubility & Laplace Pressure

**Scope notice:** This module uses synthetic model parameters to teach continuum nanoscale thermodynamics. It does not supply formulation recipes, synthesis protocols, clinical trial designs, human dosing regimens, GMP release criteria, or regulatory guidance.

## Learning objectives

1. Quantify how surface-area-to-volume ratio and specific surface area scale inversely with particle radius for spherical and non-spherical carriers.
2. Apply the Kelvin (Ostwald–Freundlich) equation to calculate curvature-enhanced equilibrium solubility and identify the regime where Ostwald ripening destabilizes polydisperse suspensions.
3. Calculate Young–Laplace internal overpressure across curved interfaces and evaluate its mechanical impact on droplet and vesicle stability.

## Why geometry dominates at the nanoscale

Shrinking a carrier from a millimeter pellet to a $50\text{ nm}$ nanoparticle does not merely reduce total mass; it reorganizes the energetic balance between bulk cohesive free energy and interfacial excess free energy. For a sphere of radius $R$, the surface area is $A = 4\pi R^2$ and the volume is $V = \frac{4}{3}\pi R^3$, yielding the geometric surface-to-volume ratio:

$$\frac{A}{V} = \frac{4\pi R^2}{\frac{4}{3}\pi R^3} = \frac{3}{R}.$$

For a carrier of uniform mass density $\rho$ (in $\text{kg/m}^3$), the specific surface area per unit mass is:

$$S_m = \frac{A}{\rho V} = \frac{3}{\rho R}.$$

Reducing particle radius by a factor of $100$ (for example, from $R = 5\text{ }\mu\text{m}$ to $R = 50\text{ nm}$) increases both $A/V$ and $S_m$ by a factor of $100$. For a synthetic lipid or polymeric sphere with $\rho = 1000\text{ kg/m}^3$ and $R = 50\text{ nm} = 5.0 \times 10^{-8}\text{ m}$:

$$S_m = \frac{3}{(1000\text{ kg/m}^3)(5.0 \times 10^{-8}\text{ m})} = 6.0 \times 10^4\text{ m}^2/\text{kg} = 60.0\text{ m}^2/\text{g}.$$

Every gram of nanocarrier therefore exposes tens to hundreds of square meters of active interface to solvent, ions, surfactants, and plasma macromolecules. Interfacial processes—electrolyte screening, polymer grafting, protein adsorption, and surfactant exchange—transition from negligible boundary corrections at the macroscale to governing thermodynamic terms at the nanoscale.

An equally revealing metric is the fractional volume occupied by an outer interfacial molecular shell of thickness $\delta$. Exactly, for a sphere of radius $R > \delta$:

$$f_{\text{shell}} = \frac{V(R) - V(R - \delta)}{V(R)} = 1 - \left(1 - \frac{\delta}{R}\right)^3 = \frac{3\delta}{R} - \frac{3\delta^2}{R^2} + \frac{\delta^3}{R^3}.$$

In the thin-shell limit ($\delta \ll R$), the first-order term dominates: $f_{\text{shell}} \approx 3\delta / R$. With a single molecular layer of $\delta = 0.50\text{ nm}$, a $R = 5\text{ nm}$ ($10\text{ nm}$ diameter) particle places $27.1\%$ of its volume in the interfacial shell (thin-shell estimate $30.0\%$), whereas a $R = 500\text{ nm}$ particle places only $0.30\%$ at the surface. For non-spherical carriers such as high-aspect-ratio cylinders of radius $r$ and length $L \gg r$, $A/V \approx 2/r$ is controlled by the smallest dimension rather than the mean hydrodynamic diameter—a critical distinction when analyzing nanorods or worm-like micelles.

## First-Principles Derivation

### Curvature chemical potential, Young–Laplace pressure, and Kelvin–Gibbs–Thomson solubility

Consider an isotropic condensed phase (droplet or amorphous/crystalline nanoparticle) of radius $R$, molar volume $V_m$, and interfacial free energy per unit area $\gamma$ suspended in an infinite continuous phase at constant temperature $T$ and external pressure $P_{\text{out}}$. Transferring an infinitesimal number of moles $dn$ from the continuous phase into the spherical particle increases its volume by $dV = V_m\,dn$. Differentiating $V = \frac{4}{3}\pi R^3$ and $A = 4\pi R^2$ with respect to $R$ gives $dV = 4\pi R^2\,dR$ and $dA = 8\pi R\,dR$, so the differential surface area per unit volume added is:

$$\frac{dA}{dV} = \frac{8\pi R\,dR}{4\pi R^2\,dR} = \frac{2}{R}.$$

The reversible Helmholtz or Gibbs work required to expand the curved interface against interfacial tension $\gamma$ is $\gamma\,dA = \frac{2\gamma}{R}\,dV$. At mechanical equilibrium across a fluid–fluid interface, this interfacial work must be balanced by an internal hydrostatic pressure jump $\Delta P = P_{\text{in}} - P_{\text{out}}$ doing pressure-volume work $\Delta P\,dV$:

$$\Delta P\,dV = \gamma\,dA \implies \Delta P = P_{\text{in}} - P_{\text{out}} = \frac{2\gamma}{R}.$$

This is the **Young–Laplace equation** for a spherical interface (for a general curved surface with principal radii of curvature $R_1$ and $R_2$, $\Delta P = \gamma\left(\frac{1}{R_1} + \frac{1}{R_2}\right)$).

Now evaluate the chemical potential $\mu(R)$ of solute molecules inside the curved particle relative to a planar bulk phase ($R \to \infty$, chemical potential $\mu_\infty$). Adding $dn$ moles at constant $T$ and $P_{\text{out}}$ changes the total interfacial free energy by $dG_{\text{surf}} = \gamma\,dA = \frac{2\gamma}{R}\,dV = \frac{2\gamma V_m}{R}\,dn$, assuming the condensed phase is incompressible ($V_m$ independent of pressure) and $\gamma$ is independent of $R$ (neglecting Tolman-length curvature corrections valid when $R \gg 1\text{ nm}$). Therefore, the excess chemical potential per mole due to convex curvature is:

$$\Delta\mu(R) = \mu(R) - \mu_\infty = \left(\frac{\partial G_{\text{surf}}}{\partial n}\right)_{T, P_{\text{out}}} = \frac{2\gamma V_m}{R} = V_m\,\Delta P.$$

For an ideal dilute solution surrounding the nanoparticle, chemical potential in the continuous phase obeys $\mu_{\text{sol}}(C) = \mu^\circ(T, P_{\text{out}}) + R_{\text{gas}} T \ln(C / C^\circ)$, where $R_{\text{gas}} = 8.314\text{ J/(mol}\cdot\text{K)}$. At solid–liquid or droplet–solvent phase equilibrium, $\mu_{\text{sol}}(C(R)) = \mu(R)$ for the curved sphere and $\mu_{\text{sol}}(C_\infty) = \mu_\infty$ for a planar slab. Subtracting these two equilibrium identities eliminates the reference state $\mu^\circ$:

$$R_{\text{gas}} T \ln\!\left(\frac{C(R)}{C_\infty}\right) = \mu(R) - \mu_\infty = \frac{2\gamma V_m}{R}.$$

Exponentiating yields the **Kelvin (Ostwald–Freundlich / Gibbs–Thomson) equation**:

$$\frac{C(R)}{C_\infty} = \exp\!\left(\frac{2\gamma V_m}{R_{\text{gas}} T R}\right) = \exp\!\left(\frac{L_K}{R}\right), \qquad L_K \equiv \frac{2\gamma V_m}{R_{\text{gas}} T}.$$

Here $L_K$ is the characteristic **Kelvin length scale** (with units of meters or nanometers). When $R \gg L_K$, the linearized Gibbs–Thomson approximation $C(R) \approx C_\infty (1 + L_K/R)$ holds; when $R$ approaches a few multiples of $L_K$, exponential curvature enhancement becomes steep.

### Consequence: Ostwald ripening and LSW kinetics

In any polydisperse suspension containing radii spanning $[R_{\text{small}}, R_{\text{large}}]$, the continuous-phase bulk concentration $C_{\text{bulk}}$ lies between $C(R_{\text{large}})$ and $C(R_{\text{small}})$. Consequently, $C(R_{\text{small}}) > C_{\text{bulk}} > C(R_{\text{large}})$, establishing a steady diffusive mass flux $J \propto D_{\text{sol}} [C(R) - C_{\text{bulk}}]/R$ from small particles into solution and from solution onto large particles. Small particles shrink and vanish while large particles coarsen—**Ostwald ripening**. Under diffusion-controlled **Lifshitz–Slyozov–Wagner (LSW)** theory (dilute limit, spherical particles, linearized Gibbs–Thomson driving force), the mean particle radius cubed grows linearly with time:

$$\bar{R}^3(t) - \bar{R}^3(0) = K_{\text{LSW}} t, \qquad K_{\text{LSW}} = \frac{8 D_{\text{sol}} \gamma V_m^2 C_\infty}{9 R_{\text{gas}} T}.$$

Notice how $K_{\text{LSW}}$ depends linearly on bulk solubility $C_\infty$, solute diffusivity $D_{\text{sol}}$, and interfacial tension $\gamma$. Lowering $\gamma$ with amphiphilic stabilizers or minimizing continuous-phase solubility $C_\infty$ slows coarsening without altering bulk temperature.

## Worked numerical checks

**1. Kelvin length and solubility ratio:** Consider a synthetic poorly soluble organic nanocrystal with planar solubility $C_\infty = 0.020\text{ mol/m}^3$, interfacial tension $\gamma = 0.030\text{ J/m}^2$, molar volume $V_m = 2.0 \times 10^{-4}\text{ m}^3/\text{mol}$, and $T = 310\text{ K}$. First compute the Kelvin length:

$$L_K = \frac{2(0.030\text{ J/m}^2)(2.0 \times 10^{-4}\text{ m}^3/\text{mol})}{(8.314\text{ J/(mol}\cdot\text{K)})(310\text{ K})} = 4.656 \times 10^{-9}\text{ m} = 4.656\text{ nm}.$$

At $R = 25\text{ nm}$, $C(25\text{ nm})/C_\infty = \exp(4.656/25) = \exp(0.1862) = 1.205$ (a $20.5\%$ solubility increase). At $R = 250\text{ nm}$, $C(250\text{ nm})/C_\infty = \exp(0.01862) = 1.019$ (less than $2\%$). In a bimodal suspension containing $15\text{ nm}$ and $150\text{ nm}$ crystals, the interfacial concentration difference driving ripening is $\Delta C = C(15\text{ nm}) - C(150\text{ nm}) = 0.020\,[\exp(4.656/15) - \exp(4.656/150)] = 6.65 \times 10^{-3}\text{ mol/m}^3 = 6.65\text{ mmol/m}^3$.

**2. Young–Laplace internal overpressure:** For a synthetic nanoemulsion droplet with $\gamma = 0.020\text{ N/m}$ and $R = 40\text{ nm} = 4.0 \times 10^{-8}\text{ m}$:

$$\Delta P = \frac{2(0.020\text{ N/m})}{4.0 \times 10^{-8}\text{ m}} = 1.00 \times 10^6\text{ Pa} = 1.00\text{ MPa}\ (\approx 10\text{ bar}).$$

By contrast, a $40\text{ }\mu\text{m}$ emulsion droplet experiences only $\Delta P = 1.00\text{ kPa}$. Megapascal internal overpressures shift liquid–liquid partition equilibria, accelerate droplet coalescence or ripening unless surfactant films reduce $\gamma$, and impose mechanical hoop stress on vesicular membranes.

## Quantitative Scaling & Design Trade-Off Table

The table below evaluates spherical nanoscale scaling across five radii for a synthetic model phase ($\rho = 1000\text{ kg/m}^3$, $\gamma = 0.030\text{ J/m}^2$, $V_m = 2.0 \times 10^{-4}\text{ m}^3/\text{mol}$, $T = 310\text{ K}$, $L_K = 4.656\text{ nm}$, interfacial shell thickness $\delta = 0.50\text{ nm}$).

| Radius $R$ (nm) | $A/V = 3/R$ ($\text{m}^{-1}$) | Specific Area $S_m$ ($\text{m}^2/\text{g}$) | Exact Shell Fraction $f_{\text{shell}}$ (%) | Young–Laplace $\Delta P = 2\gamma/R$ (MPa) | Kelvin Ratio $C(R)/C_\infty$ | Dominant Thermodynamic Trade-Off |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 5 | $6.00 \times 10^8$ | 600.0 | 27.10 | 12.00 | 2.538 | Extreme interfacial fraction and rapid dissolution/ripening; approaches continuum breakdown |
| 25 | $1.20 \times 10^8$ | 120.0 | 5.88 | 2.40 | 1.205 | Strong curvature solubility boost ($+20.5\%$); requires surfactant or kinetic stabilization |
| 50 | $6.00 \times 10^7$ | 60.0 | 2.97 | 1.20 | 1.098 | Moderate curvature shift ($+9.8\%$); balanced surface area vs. core payload volume |
| 150 | $2.00 \times 10^7$ | 20.0 | 1.00 | 0.40 | 1.032 | Weak Kelvin driving force ($+3.2\%$); low ripening risk, higher downstream ECM hindrance |
| 500 | $6.00 \times 10^6$ | 6.0 | 0.30 | 0.12 | 1.009 | Near-planar bulk thermodynamics; negligible curvature solubility enhancement |

## Common mistakes

- Substituting particle diameter $d = 2R$ instead of radius $R$ into $A/V = 3/R$, $\Delta P = 2\gamma/R$, or the Kelvin exponent $\frac{2\gamma V_m}{R_{\text{gas}} T R}$, introducing a factor-of-$2$ error in every metric.
- Mixing inconsistent units in the Kelvin exponent (such as $\text{cm}^3/\text{mol}$ with $\text{J/m}^2$ and $\text{nm}$) rather than converting all lengths to meters so that $L_K / R$ is strictly dimensionless.
- Treating Kelvin solubility elevation as a permanent kinetic advantage in polydisperse suspensions rather than recognizing the resulting Ostwald ripening drift ($\bar{R}^3 \propto t$) toward coarser sizes.
- Extrapolating continuum interfacial tension $\gamma$ below $R \approx 1\text{–}2\text{ nm}$, where molecular granularity, Tolman curvature dependence, and discrete solvation shells invalidate smooth continuum assumptions.

## Comparator link

For broader nanomechanical surface-energy context, see the link-only comparator [MIT OCW 3.052 — Nanomechanics of Materials and Biomaterials](https://ocw.mit.edu/courses/3-052-nanomechanics-of-materials-and-biomaterials-spring-2007/pages/syllabus/).
