# Cladding Corrosion, Oxidation Kinetics, and Hydrogen Pickup Embrittlement

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Zirconium-Alloy Cladding Corrosion and Hydrogen Degradation

Zirconium alloys (such as Zircaloy-2, Zircaloy-4, and Nb-bearing alloys) serve as primary water-reactor fuel cladding because of their exceptionally low thermal-neutron absorption cross section ($\sigma_a \approx 0.185\text{ b}$), strong mechanical properties, and formation of an adherent zirconia ($\text{ZrO}_2$) surface film. In hot water or high-temperature steam, zirconium oxidizes exothermically:

$$\text{Zr} + 2\text{H}_2\text{O} \longrightarrow \text{ZrO}_2 + 2\text{H}_2 + \Delta H_{\text{rxn}} \qquad (\Delta H_{\text{rxn}} \approx 586\text{ kJ/mol Zr}).$$

This single reaction triggers three coupled cladding-integrity threats: (i) **wall-thinning** as load-bearing metal converts into brittle ceramic oxide, (ii) **exothermic heat and $\text{H}_2$ gas generation** during high-temperature steam excursions, and (iii) **hydrogen pickup embrittlement** as a fraction $f_H$ of liberated hydrogen diffuses into the metal and precipitates as brittle $\delta$-hydride ($\text{ZrH}_{1.66}$) platelets.

At normal operating coolant temperatures ($570\text{–}630\text{ K}$), dense tetragonal/monoclinic oxide grows protectively via **pre-transition cubic kinetics** ($\delta_{\text{ox}}^3 = k_c t$) until internal compressive stresses crack the film at transition thickness $\delta_{\text{tr}} \approx 2\text{–}3\,\mu\text{m}$, initiating repeated cycles whose envelope behaves as **post-transition linear growth**. At elevated transient steam temperatures ($T \gtrsim 1000\text{ K}$), solid-state oxygen-ion diffusion through the thickening $\text{ZrO}_2$ scale dominates and obeys Wagner parabolic Arrhenius kinetics.

## 2. First-Principles Derivation

### 2.1 Wagner Parabolic Oxidation Diffusion Kinetics and Non-Isothermal Integral

Consider planar oxygen-vacancy diffusion across a dense, adherent $\text{ZrO}_2$ oxide scale of instantaneous thickness $\delta_{\text{ox}}(t)$ separating steam (at $x = 0$, high oxygen chemical potential $C_{\text{O,surf}}$) from the oxide–metal interface (at $x = \delta_{\text{ox}}$, low equilibrium concentration $C_{\text{O,int}}$). Under quasi-steady Fickian diffusion ($\partial C_{\text{O}} / \partial t \approx 0$ inside the growing scale), the oxygen flux reaching the metal front is inversely proportional to current scale thickness:

$$J_{\text{O}} = D_{\text{O}}(T)\,\frac{C_{\text{O,surf}} - C_{\text{O,int}}}{\delta_{\text{ox}}(t)} = D_{\text{O}}(T)\,\frac{\Delta C_{\text{O}}}{\delta_{\text{ox}}(t)}.$$

Mass conservation at the advancing oxide–metal boundary requires $C_{\text{O,ox}}\,\frac{d\delta_{\text{ox}}}{dt} = J_{\text{O}}$, where $C_{\text{O,ox}}$ is the stoichiometric molar density of oxygen in $\text{ZrO}_2$. Separating variables yields **Wagner's parabolic rate law**:

$$\delta_{\text{ox}}\frac{d\delta_{\text{ox}}}{dt} = \frac{D_{\text{O}}(T)\,\Delta C_{\text{O}}}{C_{\text{O,ox}}} \equiv \frac{1}{2}\,k_p(T) \implies \frac{d(\delta_{\text{ox}}^2)}{dt} = k_p(T).$$

Because solid-state oxygen-ion hopping is thermally activated, the parabolic rate constant obeys an Arrhenius law $k_p(T) = K_{\delta,0}\,\exp\!\left(-\frac{Q_{\text{ox}}}{R T}\right)$ ($\mu\text{m}^2/\text{s}$), with $R = 8.31446\text{ J/(mol}\cdot\text{K)}$. Integrating from $\delta_{\text{ox}}(0) = 0$ gives isothermal parabolic growth and its exact **non-isothermal transient integral**:

$$\delta_{\text{ox}}(t) = \sqrt{k_p(T)\,t} = \sqrt{K_{\delta,0}\,\exp\!\left(-\frac{Q_{\text{ox}}}{R T}\right)\,t}, \qquad \delta_{\text{ox}}^2(t) = \int_0^t k_p\!\left(T(t')\right)\,dt'.$$

Across high-temperature steam literature, **Cathcart–Pawel** provides a best-estimate kinetics fit ($Q_{\text{ox}} \approx 1.50 \times 10^5\text{ J/mol}$ for oxide thickness), whereas the older **Baker–Just** correlation uses a higher activation energy ($Q_{\text{ox}} \approx 1.90 \times 10^5\text{ J/mol}$) and larger prefactor, producing substantially more conservative oxidation predictions above $1300\text{ K}$.

### 2.2 Pilling–Bedworth Ratio and Equivalent Cladding Reacted (ECR)

Converting oxide scale thickness $\delta_{\text{ox}}$ back into consumed metallic zirconium thickness $\delta_{\text{metal,cons}}$ relies on the **Pilling–Bedworth ratio** $R_{\text{PB}}$, defined as the molar volume ratio of oxide formed to metal consumed:

$$R_{\text{PB}} = \frac{M_{\text{ZrO}_2} / \rho_{\text{ZrO}_2}}{M_{\text{Zr}} / \rho_{\text{Zr}}} \approx \frac{123.22 / 5.68}{91.22 / 6.52} = \frac{21.69}{13.99} \approx 1.56.$$

Because $R_{\text{PB}} = 1.56 > 1$, every micron of metallic zirconium oxidized expands into $1.56\,\mu\text{m}$ of $\text{ZrO}_2$ (placing the protective scale under compressive stress), so $\delta_{\text{metal,cons}} = \delta_{\text{ox}} / R_{\text{PB}}$. For cladding of original metallic wall thickness $t_{\text{clad}}$, the **Equivalent Cladding Reacted (ECR)** expresses the percentage of total wall metal converted to stoichiometric oxide—either **single-sided** (intact outer surface only) or **double-sided** (after cladding rupture admits steam to the inner wall):

$$\text{ECR}_1(\%) = \frac{\delta_{\text{ox}}}{R_{\text{PB}}\,t_{\text{clad}}} \times 100\%, \qquad \text{ECR}_2(\%) = \frac{2\,\delta_{\text{ox}}}{R_{\text{PB}}\,t_{\text{clad}}} \times 100\%.$$

### 2.3 Hydrogen Pickup Balance, Terminal Solid Solubility (TSS), and Radial Reorientation

From reaction stoichiometry ($\text{Zr} + 2\text{H}_2\text{O} \to \text{ZrO}_2 + 2\text{H}_2$), every mole of oxidized zirconium ($M_{\text{Zr}} = 91.22\text{ g/mol}$) generates $2$ moles of $\text{H}_2$ ($4.032\text{ g}$). If hydrogen pickup fraction $f_H$ (typically $0.05\text{–}0.20$ depending on alloy chemistry) enters the remaining metallic wall of thickness $t_{\text{clad}}$, mass balance yields the bulk cladding hydrogen concentration gain in weight parts per million (wppm):

$$\Delta C_H \approx f_H\,\frac{2 M_{\text{H}_2}}{M_{\text{Zr}}}\,\frac{\delta_{\text{ox}}}{R_{\text{PB}}\,t_{\text{clad}}} \times 10^6 \approx 2.83 \times 10^4\,f_H\,\frac{\delta_{\text{ox}}}{t_{\text{clad}}} \quad [\text{wppm}].$$

Dissolved interstitial hydrogen remains in ductile $\alpha$-Zr solid solution only up to the Arrhenius **Terminal Solid Solubility (TSS)** limit:

$$C_{\text{TSS}}(T) = C_0\,\exp\!\left(-\frac{Q_H}{R T}\right) \quad [\text{wppm}].$$

Whenever total hydrogen content $C_H > C_{\text{TSS}}(T)$, the excess $C_{\text{hyd}} = \max[0, C_H - C_{\text{TSS}}(T)]$ precipitates as brittle $\delta$-$\text{ZrH}_{1.66}$ platelets. Because $\delta$-hydride has a $17\%$ larger specific volume than $\alpha$-Zr, precipitation must overcome elastic–plastic accommodation strain energy whereas dissolution does not—creating a measurable **TSSP vs. TSSD hysteresis** ($C_{\text{TSSP}}(T) > C_{\text{TSSD}}(T)$ during cooling vs. heating). Under normal cold-pilgered tube textures, platelets align **circumferentially** (parallel to hoop stress $\sigma_\theta$), leaving acceptable hoop ductility. However, if fuel rods cool from elevated temperature while internal fission-gas pressure holds hoop tensile stress above a threshold ($\sigma_\theta > \sigma_{\text{th}} \approx 80\text{–}120\text{ MPa}$), strain-energy minimization realigns precipitating platelets into **radial hydrides** perpendicular to hoop tension, creating continuous cleavage planes that severely embrittle the cladding upon cooldown.

## 3. Quantitative Scaling and Regime Comparison

| Cladding Degradation Regime | Temperature Window | Kinetic Rate Law | Governing Mechanism | Mechanical Failure Risk |
| --- | --- | --- | --- | --- |
| Pre-transition waterside corrosion | $570\text{–}630\text{ K}$ | Cubic ($\delta_{\text{ox}}^3 = k_c t$) | Dense protective barrier oxide | Negligible thinning; slow $\text{H}_2$ pickup |
| Post-transition waterside corrosion | $570\text{–}630\text{ K}$ | Cyclic linear ($\delta_{\text{ox}} \propto k_l t$) | Stress-induced cracking at $\delta_{\text{tr}} \approx 2\text{–}3\,\mu\text{m}$ | Cumulative hydride buildup over burnup |
| High-T parabolic steam (Cathcart–Pawel) | $1000\text{–}1700\text{ K}$ | Parabolic ($\delta_{\text{ox}}^2 = k_p(T) t$) | Solid-state $\text{O}^{2-}$ vacancy diffusion | Rapid ECR wall loss & $\alpha\text{-Zr(O)}$ brittleness |
| Breakaway steam oxidation | $1050\text{–}1300\text{ K}$ (long hold) | Accelerates parabolic $\to$ linear | Tetragonal-to-monoclinic scale spallation | Runaway hydrogen pickup & loss of ductility |
| Hydride precipitation / reorientation | Cooldown ($650 \to 350\text{ K}$) | $C_{\text{hyd}} = \max[0, C_H - C_{\text{TSS}}(T)]$ | Stress-biased radial $\delta$-$\text{ZrH}_{1.66}$ growth | Low-energy radial cleavage under hoop load |

## 4. Worked Example: Synthetic Parabolic Oxide, ECR, and Hydride Precipitation

Suppose a synthetic zirconium cladding wall of thickness $t_{\text{clad}} = 570\,\mu\text{m}$ undergoes isothermal high-temperature steam exposure at $T = 1273.0\text{ K}$ for $t = 600.0\text{ s}$ with $K_{\delta,0} = 1.60 \times 10^7\,\mu\text{m}^2/\text{s}$ and $Q_{\text{ox}} = 1.45 \times 10^5\text{ J/mol}$ ($R = 8.31446\text{ J/(mol}\cdot\text{K)}$):

1. **Parabolic oxide thickness and single-sided ECR ($R_{\text{PB}} = 1.56$):**
   $$\delta_{\text{ox}}^2 = (1.60 \times 10^7)\,\exp\!\left(-\frac{1.45 \times 10^5}{8.31446 \times 1273.0}\right)(600.0) = (1.60 \times 10^7)(1.1235 \times 10^{-6})(600.0) = 1.0786 \times 10^4\,\mu\text{m}^2,$$
   $$\delta_{\text{ox}} = 103.85\,\mu\text{m}, \qquad \delta_{\text{metal,cons}} = \frac{103.85}{1.56} = 66.57\,\mu\text{m}, \qquad \text{ECR}_1 = \frac{66.57}{570} \times 100\% = 11.68\%.$$
   If clad rupture exposed both inner and outer walls identically, $\text{ECR}_2 = 2 \times 11.68\% = 23.36\%$.
2. **Hydride precipitation at $T = 573.0\text{ K}$:** With $C_0 = 1.20 \times 10^5\text{ wppm}$, $Q_H = 3.50 \times 10^4\text{ J/mol}$, and total $C_H = 260.0\text{ wppm}$:
   $$C_{\text{TSS}}(573.0\text{ K}) = (1.20 \times 10^5)\,\exp\!\left(-\frac{3.50 \times 10^4}{8.31446 \times 573.0}\right) = 77.26\text{ wppm},$$
   leaving $260.0 - 77.26 = 182.74\text{ wppm}$ precipitated as zirconium hydrides.

## 5. Model Breakdown and Engineering Confounders

- **Oxygen diffusion into underlying $\alpha\text{-Zr(O)}$ and prior-$\beta$ metal:** Computing ECR solely from $\delta_{\text{ox}}$ ignores dissolved interstitial oxygen diffusing ahead of the oxide into the metal. Oxygen-stabilized $\alpha\text{-Zr(O)}$ is completely brittle, and oxygen exceeding $\sim 0.9\text{ wt\%}$ inside the central prior-$\beta$ layer destroys residual ductility even below nominal ECR thresholds.
- **Exothermic autocatalytic oxidation runaway:** Because steam oxidation releases $586\text{ kJ/mol Zr}$ at a rate proportional to $\frac{d\delta_{\text{ox}}}{dt} \propto \frac{k_p(T)}{2\delta_{\text{ox}}}$, raising cladding temperature accelerates oxidation exponentially, which dumps more chemical heat into the cladding—driving thermal runaway above $\sim 1450\text{ K}$ unless steam supply starves or cooling restores heat removal.
- **Breakaway oxidation and hydride thermal ratcheting:** Prolonged high-temperature holds destabilize protective tetragonal $\text{ZrO}_2$ into cracked monoclinic scale, abruptly restoring rapid linear oxidation and massive hydrogen absorption; meanwhile, TSSD/TSSP hysteresis causes hydride populations to ratchet radially under repeated thermal cycles.
- **High-burnup hydrogen embrittlement synergy:** Pre-existing waterside hydrogen pickup shifts the $\alpha/\beta$ phase transformation temperature downward, accelerating oxygen diffusion into the prior-$\beta$ core during transients and sharply lowering allowable ECR with increasing burnup.

Single-sided parabolic scaling omits oxygen diffusion into $\alpha\text{-Zr(O)}$, exothermic self-heating, and ballooning rupture. All parameters are synthetic teaching numbers unrelated to NRC ECCS regulatory criteria or fuel qualification.
