# Quantitative electrochemistry and corrosion kinetics

**Status:** Original reading in partial Materials Science 0.2.0; unreviewed and formative-only. All potentials, corrosion currents, molar masses and exposure geometries are synthetic fictional models. They are not real corrosion-compatibility guarantees, electrochemical test procedures or material approvals.

## Half-cell thermodynamics and the Nernst equation

Lesson 5 introduced corrosion qualitatively through galvanic series, conditional passivity and localized pitting or crevice geometry. Quantifying driving force versus actual metal-loss rate requires separating **thermodynamics** (whether dissolution is energetically favored) from **kinetics** (how fast anodic oxidation proceeds).

Every electrochemical corrosion process couples an anodic metal-oxidation half-reaction ($\text{M} \to \text{M}^{z+} + z e^-$) with at least one cathodic reduction half-reaction (such as $\text{O}_2 + 2\text{H}_2\text{O} + 4e^- \to 4\text{OH}^-$ or $2\text{H}^+ + 2e^- \to \text{H}_2$). Using standard reduction potentials $E^\circ$ under unit-activity standard conditions, the standard cell electromotive force is:

$$E_{\text{cell}}^\circ = E_{\text{cathode}}^\circ - E_{\text{anode}}^\circ$$

Positive $E_{\text{cell}}^\circ$ corresponds to negative standard reaction free energy ($\Delta G^\circ = -n F E_{\text{cell}}^\circ < 0$), where $F = 96{,}485\text{ C/mol}$ is Faraday's constant. Notice that half-cell reduction potentials are intensive: doubling the stoichiometric coefficients of a half-reaction does **not** double $E^\circ$, and subtracting $E_{\text{anode}}^\circ$ directly avoids double-flipping signs.

When dissolved ion activities deviate from unity, the Nernst equation adjusts the half-cell reduction potential. For the $\text{M}^{z+} + z e^- \rightleftharpoons \text{M}(s)$ reduction half-cell with pure solid activity $a_{\text{M}} = 1$:

$$E = E^\circ - \frac{RT}{zF} \ln\!\left(\frac{1}{a_{\text{M}^{z+}}}\right) = E^\circ + \frac{RT}{zF}\ln(a_{\text{M}^{z+}}) = E^\circ + \frac{0.05916\text{ V}}{z}\log_{10}(a_{\text{M}^{z+}}) \quad (\text{at } 298.15\text{ K})$$

For a fictional divalent metal half-cell ($z = 2$) with $E^\circ = -0.400\text{ V}$ and stipulated dilute ion activity $a_{\text{M}^{2+}} = 0.010$ at $298.15\text{ K}$, $\log_{10}(0.010) = -2$, so:

$$E = -0.400 + \frac{0.05916}{2}(-2) = -0.400 - 0.05916 = \mathbf{-0.45916\text{ V}}$$

Diluting the dissolved metal ion shifts the equilibrium potential more negative, slightly increasing the thermodynamic tendency for metal oxidation.

## Faraday's law and mixed-potential corrosion kinetics

Thermodynamic EMF tells us the direction of spontaneous change, not its speed. An alloy with large positive $E_{\text{cell}}$ can corrode negligibly if a kinetic barrier or passive oxide film restricts the corrosion current $I_{\text{corr}}$. Under steady corrosion in an electrically isolated specimen, total anodic oxidation current must balance total cathodic reduction current ($I_a = I_c = I_{\text{corr}}$) at a mixed corrosion potential $E_{\text{corr}}$.

Faraday's law converts steady corrosion current $I_{\text{corr}}$ (in amperes, $\text{C/s}$) into mass-loss rate $\dot{m}$ and cumulative mass loss $\Delta m$ over elapsed time $t$ for uniform single-element dissolution of molar mass $M$ and valence $z$:

$$\Delta m = \frac{M I_{\text{corr}} t}{z F}$$

For a fictional divalent alloy ($M = 56.0\text{ g/mol}$, $z = 2$) experiencing a uniform model corrosion current $I_{\text{corr}} = 0.010\text{ A}$ over $t = 86{,}400\text{ s}$ (one day), total charge passed is $864\text{ C}$, corresponding to $864 / (2 \times 96{,}485) = 4.47738 \times 10^{-3}\text{ mol}$ oxidized and mass loss:

$$\Delta m = \frac{56.0 \times 0.010 \times 86{,}400}{2 \times 96{,}485} = \mathbf{0.250733\dots\text{ g}}$$

Dividing $\dot{m}$ by density $\rho$ and exposed anodic area $A_a$ yields the uniform thickness penetration rate $\dot{h} = M i_{\text{corr}} / (\rho z F)$, where $i_{\text{corr}} = I_{\text{corr}} / A_a$ is the anodic current density.

## Tafel polarization, area ratio and conditional passivity

Near equilibrium, activation-controlled electrode overpotential $\eta = E - E_{\text{eq}}$ shifts exponentially with current density, producing the linear Tafel approximation $\eta = \pm \beta \log_{10}(i / i_0)$ away from $\eta = 0$, where $i_0$ is exchange current density and $\beta$ is the Tafel slope. If cathodic kinetics are diffusion-limited (such as oxygen transport through a stagnant boundary layer), total cathodic current scales with cathode area $A_c$: $I_c = i_{L,c} A_c$.

In a bimetallic **galvanic couple**, charge conservation forces total anodic current $I_a$ to match total cathodic current $I_c$:

$$i_a A_a = i_c A_c \implies i_a = i_c \left(\frac{A_c}{A_a}\right)$$

An unfavorable area ratio—a small active anode coupled to a large noble cathode—concentrates the entire cathodic reduction demand onto the small anode. For example, if a fictional cathode of area $A_c = 0.040\text{ m}^2$ supports $I_c = 2.0 \times 10^{-3}\text{ A}$ ($i_c = 0.050\text{ A/m}^2$) coupled to a small anode of area $A_a = 4.0 \times 10^{-4}\text{ m}^2$ ($A_c / A_a = 100$), the average anodic current density jumps to $i_a = 2.0 \times 10^{-3} / (4.0 \times 10^{-4}) = \mathbf{5.0\text{ A/m}^2}$, accelerating local penetration one hundredfold.

Passivating alloys exhibit a wide potential window where a thin oxide film limits passive current density to a tiny value, until potential reaches a breakdown or pitting threshold $E_{\text{pit}}$. Whenever oxidizers or galvanic coupling push $E_{\text{corr}} \ge E_{\text{pit}}$, localized breakdown initiates rapid pitting inside tiny active pits—yet another extreme small-anode / large-cathode geometry.

## Evidence boundaries and non-operational scope

Uniform Faraday mass-loss equations underpredict failure whenever attack localizes to pits, crevices, grain boundaries or stress-corrosion cracks. Real electrochemical polarization depends on solution pH, chloride concentration, dissolved oxygen, flow velocity and temperature; no electrochemical instrument operating procedure, potential scan setting, standard-specific compliance or real service-life prediction is supplied here.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) provide link-only comparator scope for electrochemistry and thermodynamics. All calculations use synthetic fictional parameters only.
