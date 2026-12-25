# Butler-Volmer Electrode Kinetics, Exchange Current Density & Tafel Overpotential

## Learning aims

Thermodynamics tells us the reversible open-circuit voltage of an electrochemical cell at zero current, yet the moment a load draws current or a charger pushes current inward, terminal voltage departs from equilibrium. The energy penalty needed to drive electron transfer across the electrode-electrolyte double layer at a finite rate is the activation (or surface) overpotential $\eta_s$. This lesson derives the Butler-Volmer kinetic rate law from transition-state theory, extracts its low-overpotential linear charge-transfer resistance $R_{\mathrm{ct}}$ and high-overpotential logarithmic Tafel asymptote, connects exchange current density $i_0$ to electrocatalysis, and formulates the linearized cell terminal-voltage model used in fast battery-pack circuit simulations.

## Transition-state theory at electrified interfaces

Consider a single-step outer-sphere redox reaction $\mathrm{O} + \mathrm{e}^- \rightleftharpoons \mathrm{R}$ occurring at an electrode immersed in electrolyte. When the electrode potential $E$ shifts away from equilibrium $E_{\mathrm{eq}}$ by the activation overpotential $\eta = E - E_{\mathrm{eq}}$, the free energy of the reacting electrons shifts linearly by $-F \eta$ (taking anodic oxidation currents $i > 0$ at $\eta > 0$ and cathodic reduction currents $i < 0$ at $\eta < 0$).

In activated-complex (transition-state) kinetics, only a fraction $\alpha_a$ of the interfacial electrical energy lowers the anodic activation barrier $\Delta G^\ddagger_a$, while the complementary fraction $\alpha_c$ raises the cathodic activation barrier $\Delta G^\ddagger_c$:

$$
\Delta G^\ddagger_a(\eta) = \Delta G^\ddagger_{a,\mathrm{eq}} - \alpha_a F \eta, \qquad \Delta G^\ddagger_c(\eta) = \Delta G^\ddagger_{c,\mathrm{eq}} + \alpha_c F \eta.
$$

For an elementary single-electron step, the symmetry factor satisfies $\alpha_a + \alpha_c = 1$ (frequently symmetric with $\alpha_a = \alpha_c = 0.50$). At equilibrium ($\eta = 0$), forward anodic oxidation and reverse cathodic reduction proceed continuously at equal and opposite rates whose common magnitude defines the **exchange current density** $i_0$ ($\mathrm{A/m^2}$ or $\mathrm{mA/cm^2}$). A high $i_0$ (for example, hydrogen oxidation on platinum, $i_0 \sim 10^{-3}\ \mathrm{A/cm^2}$) signifies a facile electrocatalyst requiring minimal overpotential, whereas a low $i_0$ (such as oxygen reduction on platinum or hydrogen evolution on lead, $i_0 \sim 10^{-9}\text{–}10^{-11}\ \mathrm{A/cm^2}$) imposes hundreds of millivolts of unavoidable kinetic loss.

## Derivation: Butler-Volmer equation and its linear and Tafel asymptotes

Writing forward and backward rates using Arrhenius exponential factors multiplied by $F$ and factoring out the equilibrium exchange current density $i_0$ yields the **Butler-Volmer equation** (assuming surface concentrations equal bulk concentrations, i.e., negligible mass-transport depletion):

$$
i = i_0 \left[ \exp\!\left(\frac{\alpha_a F \eta}{R T}\right) - \exp\!\left(-\frac{\alpha_c F \eta}{R T}\right) \right].
$$

For symmetric kinetics ($\alpha_a = \alpha_c = 0.50$), the difference of exponentials collapses cleanly into a hyperbolic sine that can be inverted explicitly for overpotential as a function of current density:

$$
i = 2 i_0 \sinh\!\left(\frac{F \eta}{2 R T}\right) \implies \eta = \frac{2 R T}{F} \operatorname{arsinh}\!\left(\frac{i}{2 i_0}\right).
$$

Two limiting regimes govern almost all practical diagnostics and lumped equivalent-circuit models:

### 1. Low-overpotential linear regime ($|\eta| \ll R T / F \approx 25.7\ \mathrm{mV}$ at $298.15\ \mathrm{K}$)

Expanding both exponentials to first order ($\exp(x) \approx 1 + x$ for $|x| \ll 1$) yields linear Ohm-like kinetics:

$$
i \approx i_0 \left[ \left(1 + \frac{\alpha_a F \eta}{R T}\right) - \left(1 - \frac{\alpha_c F \eta}{R T}\right) \right] = i_0 \frac{(\alpha_a + \alpha_c) F}{R T} \eta.
$$

Defining the area-specific **charge-transfer resistance** $R_{\mathrm{ct}} = (\partial \eta / \partial i)_{\eta = 0}$ gives

$$
R_{\mathrm{ct}} = \frac{R T}{(\alpha_a + \alpha_c) F i_0}.
$$

When $\alpha_a + \alpha_c = 1$, $R_{\mathrm{ct}} = R T / (F i_0)$. Measuring $R_{\mathrm{ct}}$ by small-signal impedance spectroscopy (Module 5) therefore provides a direct, non-destructive probe of the exchange current density $i_0 = R T / (F R_{\mathrm{ct}})$.

### 2. High-overpotential Tafel regime ($\eta \gg R T / F$, typically $\eta \gtrsim 100\ \mathrm{mV}$)

For large positive overpotential ($\alpha_a F \eta / (R T) \gg 1$), the cathodic reverse exponential becomes negligible ($< 1\%$ of the forward term once $\eta > 118\ \mathrm{mV}$ at $298.15\ \mathrm{K}$ for $\alpha_a = \alpha_c = 0.50$), leaving the unidirectional **Tafel law**:

$$
i \approx i_0 \exp\!\left(\frac{\alpha_a F \eta}{R T}\right) \implies \eta = \frac{R T}{\alpha_a F} \ln\!\left(\frac{i}{i_0}\right) = b_a \log_{10}\!\left(\frac{i}{i_0}\right),
$$

where the anodic **Tafel slope** is

$$
b_a = \frac{2.30259\,R T}{\alpha_a F}.
$$

At $T = 298.15\ \mathrm{K}$ and $\alpha_a = 0.50$, $b_a = 0.11832\ \mathrm{V/dec}$ ($118.3\ \mathrm{mV}$ per decade of current density). Plotting $\eta$ versus $\log_{10} i$ yields a straight line whose slope reveals $\alpha_a$ (and mechanistic rate-determining steps in multi-electron reactions such as OER/ORR) and whose intercept at $\eta = 0$ recovers $\log_{10} i_0$.

### 3. Linearized cell terminal voltage

When a full battery cell operates at moderate current density where activation losses remain near the linear regime alongside ohmic electrolyte and contact resistance $R_s$, the discharge terminal voltage $V$ simplifies to a linear affine drop below open-circuit potential $E_{\mathrm{oc}}$:

$$
V(I) = E_{\mathrm{oc}} - I (R_s + R_{\mathrm{ct}}),
$$

where $I > 0$ denotes discharge current and $R_{\mathrm{tot}} = R_s + R_{\mathrm{ct}}$ is the combined low-frequency ohmic-plus-kinetic cell resistance (in $\Omega$). During charging ($I_{\mathrm{chg}} > 0$ into the cell), the sign reverses to $V_{\mathrm{chg}} = E_{\mathrm{oc}} + I_{\mathrm{chg}}(R_s + R_{\mathrm{ct}})$, creating the round-trip voltage gap analyzed in Module 7.

## Fully worked example

Consider a synthetic planar electrochemical test electrode at $T = 298.15\ \mathrm{K}$ with symmetric transfer coefficients $\alpha_a = \alpha_c = 0.50$ and exchange current density $i_0 = 2.00\ \mathrm{mA/cm^2} = 20.0\ \mathrm{A/m^2}$.

1. **Charge-transfer resistance and Tafel slope:** With $R T / F = 0.025693\ \mathrm{V}$ and $\alpha_a + \alpha_c = 1.00$,
   $$
   R_{\mathrm{ct}} = \frac{0.025693\ \mathrm{V}}{0.00200\ \mathrm{A/cm^2}} = 12.846\ \Omega\cdot\mathrm{cm^2}.
   $$
   The anodic Tafel slope is
   $$
   b_a = \frac{2.30259 \times 0.025693}{0.50} = 0.11832\ \mathrm{V/dec} = 118.32\ \mathrm{mV/dec}.
   $$

2. **Exact Butler-Volmer versus Tafel and linear approximations at $i = 20.0\ \mathrm{mA/cm^2}$:** Because $i / i_0 = 10.0$, the exact symmetric inverse hyperbolic sine formula gives
   $$
   \eta_{\mathrm{BV}} = 2(0.025693)\,\operatorname{arsinh}\!\left(\frac{20.0}{4.00}\right) = 0.051385\,\operatorname{arsinh}(5.00) = 0.051385(2.31244) = 0.11882\ \mathrm{V} = 118.82\ \mathrm{mV}.
   $$
   The Tafel approximation predicts $\eta_{\mathrm{Tafel}} = 118.32 \log_{10}(10.0) = 118.32\ \mathrm{mV}$—within $0.42\%$ of the exact Butler-Volmer value because the reverse reaction contributes less than $1\%$ at $i = 10\,i_0$. By contrast, extrapolating the linear approximation $i R_{\mathrm{ct}} = (0.020)(12.846) = 256.9\ \mathrm{mV}$ overestimates the overpotential by more than a factor of two!

3. **Linearized cell polarization curve:** Now consider a synthetic lithium-ion cell with $E_{\mathrm{oc}} = 3.600\ \mathrm{V}$, ohmic series resistance $R_s = 0.015\ \Omega$, and lumped charge-transfer resistance $R_{\mathrm{ct}} = 0.025\ \Omega$ ($R_{\mathrm{tot}} = 0.040\ \Omega$). Evaluating $V(I) = E_{\mathrm{oc}} - I(R_s + R_{\mathrm{ct}})$ at discharge currents $I = 5.0, 15.0,$ and $30.0\ \mathrm{A}$ gives:
   - At $I = 5.0\ \mathrm{A}$: $V = 3.600 - 5.0(0.040) = 3.400\ \mathrm{V}$.
   - At $I = 15.0\ \mathrm{A}$: $V = 3.600 - 15.0(0.040) = 3.000\ \mathrm{V}$.
   - At $I = 30.0\ \mathrm{A}$: $V = 3.600 - 30.0(0.040) = 2.400\ \mathrm{V}$.
   Notice the constant slope $\mathrm{d}V/\mathrm{d}I = -0.040\ \Omega$; any upward curvature at low current or downward plunge at high current immediately diagnoses nonlinear Tafel activation or mass-transport exhaustion.

## Regimes and model breakdown

The concentration-independent Butler-Volmer equation assumes that reactant and product concentrations at the electrode surface equal their bulk values ($C_s = C_b$) and that the electrode surface is uniformly accessible. At high current densities approaching the Fickian diffusion limit $i_L$ (Module 4), surface depletion couples mass transport directly into the prefactors of both exponentials, bending the Tafel plot sharply upward into a vertical wall. Inside porous battery electrodes (graphite, LFP, NMC, or carbon felt), spatial gradients in electrolyte potential and solid-phase intercalation concentration cause non-uniform current distribution across the electrode thickness, requiring porous-electrode transmission-line or Doyle-Fuller-Newman continuum models rather than a single planar $i_0$. Furthermore, inner-sphere electrocatalytic reactions involving adsorbed intermediates (HER, OER, ORR) obey multi-step Frumkin/Marcus-Hush-Chidsey kinetics whose apparent transfer coefficients change with surface coverage and potential. All kinetic parameters and cell polarization curves in this module are synthetic-original teaching constructs and do not certify commercial cell performance or safety margins.
