# Quantitative electrochemistry and corrosion kinetics

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All potentials, corrosion currents, Tafel slopes, polarization resistances, molar masses and exposure geometries are synthetic fictional models. They provide no real corrosion-compatibility guarantee, electrochemical test procedure, standard-specific compliance or material approval.

## 1. Separating corrosion thermodynamics from kinetics

Lesson 5 introduced galvanic coupling, conditional passivity, pitting, and crevice corrosion qualitatively. Quantifying electrochemical degradation requires maintaining an unbreakable separation between **thermodynamics** (whether metal oxidation lowers Gibbs free energy under a given potential and solution chemistry) and **kinetics** (how rapidly anodic dissolution actually proceeds per unit time and area).

Every aqueous corrosion cell couples an **anodic** oxidation half-reaction ($\text{M} \to \text{M}^{z+} + z e^-$) with at least one **cathodic** reduction half-reaction (such as dissolved oxygen reduction $\text{O}_2 + 2\text{H}_2\text{O} + 4e^- \to 4\text{OH}^-$ in neutral/alkaline solutions, or hydrogen evolution $2\text{H}^+ + 2e^- \to \text{H}_2$ in acids). Linking electrical work to Gibbs free energy via $\Delta G = -n F E_{\text{cell}}$ (where Faraday's constant is $F = 96{,}485\text{ C/mol}$) gives the standard cell electromotive force from standard reduction potentials $E^\circ$:

$$E_{\text{cell}}^\circ = E_{\text{cathode}}^\circ - E_{\text{anode}}^\circ, \qquad \Delta G^\circ = -n F E_{\text{cell}}^\circ$$

Positive $E_{\text{cell}}^\circ$ signifies $\Delta G^\circ < 0$ (thermodynamic tendency for spontaneous oxidation of the anode). Because potential is energy per unit charge ($\text{J/C}$), $E^\circ$ is strictly **intensive**: multiplying stoichiometric coefficients of a half-reaction never multiplies $E^\circ$, and using $E_{\text{cathode}}^\circ - E_{\text{anode}}^\circ$ directly avoids double-inverting reduction-table signs.

## 2. First-principles derivations: Nernst, Pourbaix boundaries, Butler–Volmer, and Faraday kinetics

### A. Nernst equation and Pourbaix ($E$–$\text{pH}$) stability slopes

Substituting the reaction isotherm $\Delta G = \Delta G^\circ + R T \ln Q$ into $\Delta G = -z F E$ derives the **Nernst equation** for any half-cell at non-unit activities. For metal reduction $\text{M}^{z+} + z e^- \rightleftharpoons \text{M}(s)$ with pure solid activity $a_{\text{M}} = 1$, $Q = 1 / a_{\text{M}^{z+}}$, yielding:

$$E = E^\circ - \frac{R T}{z F}\ln\!\left(\frac{1}{a_{\text{M}^{z+}}}\right) = E^\circ + \frac{R T}{z F}\ln(a_{\text{M}^{z+}}) = E^\circ + \frac{0.05916\text{ V}}{z}\log_{10}(a_{\text{M}^{z+}}) \quad (\text{at } 298.15\text{ K})$$

For a fictional divalent half-cell ($z = 2$, $E^\circ = -0.400\text{ V}$) at dilute ion activity $a_{\text{M}^{2+}} = 0.010$ ($\log_{10} 0.010 = -2$) at $298.15\text{ K}$:

$$E = -0.400 + \frac{0.05916}{2}(-2) = \mathbf{-0.45916\text{ V}}$$

Diluting metal ions shifts the equilibrium potential more negative, slightly increasing the driving force for dissolution.

**Pourbaix ($E$–$\text{pH}$) diagrams** plot thermodynamic domains of **immunity** (metal $\text{M}$ stable), **corrosion** (dissolved ions $\text{M}^{z+}$ or oxyanions stable, typically at $a = 10^{-6}$), and **passivation** (solid oxide/hydroxide $\text{MO}_x$ stable). For an oxide-forming reaction involving equal numbers of protons and electrons, $\text{M} + x\text{H}_2\text{O} \rightleftharpoons \text{MO}_x + 2x\text{H}^+ + 2x e^-$, applying the Nernst equation at $298.15\text{ K}$ with $\text{pH} \equiv -\log_{10} a_{\text{H}^+}$ derives the exact universal Nernstian slope of $-59.16\text{ mV/pH}$:

$$E = E^\circ + \frac{0.05916}{2x}\log_{10}\!\left(a_{\text{H}^+}^{2x}\right) = E^\circ - 0.05916\,\text{pH} \implies \frac{\mathrm{d}E}{\mathrm{d(\text{pH})}} = -0.05916\text{ V/pH}$$

The same $-0.05916\text{ V/pH}$ slope governs the two water-stability boundaries on every Pourbaix diagram: hydrogen evolution ($E_{\text{H}_2} = 0 - 0.05916\,\text{pH}$ at $1\text{ atm}$) and oxygen reduction ($E_{\text{O}_2} = 1.229 - 0.05916\,\text{pH}$ at $1\text{ atm}$). Pure chemical dissolution boundaries without electron transfer are vertical lines (fixed pH), while metal/ion boundaries without $\text{H}^+$ are horizontal lines (fixed $E$). Crucially, a Pourbaix "passivation" field tells only that an oxide is thermodynamically favored—never whether that oxide is dense, adherent, or protective!

### B. Butler–Volmer kinetics, Tafel slopes, and Stern–Geary polarization resistance

Under activation-controlled charge transfer at overpotential $\eta \equiv E - E_{\text{eq}}$, forward and reverse activation barriers shift linearly with $\eta$ by transfer coefficients $\alpha_a$ and $\alpha_c$ ($\alpha_a + \alpha_c = 1$), producing the **Butler–Volmer equation**:

$$i = i_0\left[\exp\!\left(\frac{\alpha_a z F \eta}{R T}\right) - \exp\!\left(-\frac{\alpha_c z F \eta}{R T}\right)\right]$$

where $i_0$ is the equilibrium exchange current density. Two asymptotic limits govern quantitative corrosion diagnostics:
1. **High-overpotential Tafel limit ($|\eta| \gtrsim 50\text{ mV}$):** One exponential dominates, giving linear semi-logarithmic **Tafel polarization**:
   $$\eta_a = \beta_a \log_{10}\!\left(\frac{i}{i_0}\right), \qquad \beta_a = \frac{\ln(10)\,R T}{\alpha_a z F}, \qquad \eta_c = -\beta_c \log_{10}\!\left(\frac{|i|}{i_0}\right)$$
2. **Mixed-potential linear polarization limit (near $E_{\text{corr}}$, $|\Delta E| \lesssim 10\text{ mV}$):** Combining anodic and cathodic Tafel branches around the freely corroding state ($I_a = I_c = I_{\text{corr}}$ at $E_{\text{corr}}$) gives $i_{\text{net}}(\Delta E) = i_{\text{corr}}\left[\exp\!\left(\frac{\ln(10)\,\Delta E}{\beta_a}\right) - \exp\!\left(-\frac{\ln(10)\,\Delta E}{\beta_c}\right)\right]$. Differentiating at $\Delta E = 0$ defines the **polarization resistance** $R_p \equiv (\mathrm{d}E / \mathrm{d}i)_{E_{\text{corr}}}$ and proves the **Stern–Geary equation**:
   $$R_p^{-1} = \left.\frac{\mathrm{d}i_{\text{net}}}{\mathrm{d}E}\right|_{E_{\text{corr}}} = i_{\text{corr}}\ln(10)\left(\frac{1}{\beta_a} + \frac{1}{\beta_c}\right) \implies i_{\text{corr}} = \frac{\beta_a \beta_c}{\ln(10)\,(\beta_a + \beta_c)\,R_p}$$

For a fictional corroding alloy with $\beta_a = 0.060\text{ V/decade}$, $\beta_c = 0.120\text{ V/decade}$, and $R_p = 0.50\text{ }\Omega\cdot\text{m}^2$, the Stern–Geary constant is $B = (0.060 \times 0.120)/[\ln(10)(0.180)] = 0.040/\ln(10) \approx 0.017372\text{ V}$, yielding:

$$i_{\text{corr}} = \frac{0.017372}{0.50} \approx \mathbf{0.03474\text{ A/m}^2}$$

### C. Faraday's law, galvanic area ratio, and thermal-oxidation Pilling–Bedworth bound

By charge conservation, passing steady anodic current $I_{\text{corr}}$ for duration $t$ oxidizes $I_{\text{corr}} t / (z F)$ moles of uniform single-element metal of molar mass $M$ and density $\rho$, yielding **Faraday mass loss** $\Delta m$ and uniform thickness penetration rate $\dot{h}$:

$$\Delta m = \frac{M I_{\text{corr}} t}{z F}, \qquad \dot{h} = \frac{M i_{\text{corr}}}{\rho z F}$$

For fictional inputs $M = 56.0\text{ g/mol}$, $z = 2$, $I_{\text{corr}} = 0.010\text{ A}$, and $t = 86{,}400\text{ s}$ (one day), total charge is $864\text{ C}$ and mass loss is:

$$\Delta m = \frac{56.0 \times 0.010 \times 86{,}400}{2 \times 96{,}485} = \mathbf{0.250733\dots\text{ g}}$$

In a **galvanic couple** of anodic area $A_a$ and cathodic area $A_c$, total anodic current must match total cathodic current ($I_a = I_c$), amplifying anodic current density whenever a small anode feeds a large cathode:

$$i_a A_a = i_c A_c \implies i_a = i_c\left(\frac{A_c}{A_a}\right)$$

If a fictional cathode of area $A_c = 0.040\text{ m}^2$ supports $I_c = 2.0 \times 10^{-3}\text{ A}$ ($i_c = 0.050\text{ A/m}^2$) coupled to an anode of area $A_a = 4.0 \times 10^{-4}\text{ m}^2$ ($A_c / A_a = 100$), anodic density spikes to $i_a = 2.0 \times 10^{-3} / (4.0 \times 10^{-4}) = \mathbf{5.0\text{ A/m}^2}$.

For high-temperature dry oxidation films, a simple geometric continuity index is the **Pilling–Bedworth ratio** $\text{PBR} = \frac{V_{\text{oxide}}}{n V_{\text{metal}}} = \frac{M_{\text{ox}}\rho_m}{n M_m \rho_{\text{ox}}}$: scales with $\text{PBR} < 1$ tend to be porous and non-protective, $1 \le \text{PBR} \lesssim 2$ often form compact compressive layers, and $\text{PBR} > 2$ risk compressive spallation, though growth kinetics and creep still intervene.

## 3. Quantitative electrochemistry and corrosion-kinetics regime comparison

| Electrochemical regime | Governing equation | Rate-controlling mechanism | Primary sensitivity | Key failure or breakdown limit |
| --- | --- | --- | --- | --- |
| Equilibrium Pourbaix map | $E = E^\circ - 0.05916\,\text{pH}$ (equal $\text{H}^+/e^-$) | Thermodynamic stability only | $E$, pH, ion activity $a_{\text{M}^{z+}}$ | Predicts zero kinetic rates; oxide may be porous |
| Activation-controlled uniform | $i_{\text{corr}} = \frac{\beta_a \beta_c}{\ln(10)(\beta_a+\beta_c) R_p}$ | Charge-transfer Tafel barrier | $i_0$, $\beta_a$, $\beta_c$, temperature | Fails if IR drop or concentration polarization dominates |
| Diffusion-limited cathodic | $i_c = i_{L,c} = z F D_{\text{O}_2} C_{\text{O}_2} / \delta_{\text{bl}}$ | $\text{O}_2$ mass transfer across boundary layer | Flow velocity, $\text{O}_2$ solubility | Coupling small $A_a$ to large $A_c$ multiplies $i_a$ by $A_c/A_a$ |
| Passive–transpassive / pitting | $i_{\text{pass}} \ll i_{\text{crit}}$ for $E_{\text{pp}} < E < E_{\text{pit}}$ | Thin barrier oxide film stability | $\text{Cl}^-$, oxidizers, occluded crevices | Exceeding $E_{\text{pit}}$ triggers rapid local pit penetration |

## 4. Failure modes, confounders, and non-operational evidence boundaries

1. **Uniform Faraday penetration underpredicts localized attack:** Calculating $\dot{h} = M i_{\text{corr}}/(\rho z F)$ over total surface area masks intense local perforation whenever passive films break down at $E_{\text{corr}} \ge E_{\text{pit}}$ (pitting) or inside occluded joints/deposits (crevice corrosion), where tiny active pits serve as extreme small-anode / large-cathode sites.
2. **Uncompensated solution resistance and non-Tafel distortions:** Applying Stern–Geary blindly without correcting ohmic electrolyte resistance $I R_s$, or when cathodic reduction is purely diffusion-limited ($\beta_c \to \infty$, reducing $B$ to $\beta_a / \ln 10$), biases inferred $i_{\text{corr}}$.
3. **Pourbaix diagram environmental blind spots:** Standard pure-water $298.15\text{ K}$ Pourbaix maps omit aggressive complexing ions (such as chloride, sulfide, or ammonia), alloy multi-element films, flow erosion, and temperature shifts.
4. **Strict non-operational boundaries:** Missing polarization sweeps, $E_{\text{pit}}$ measurements, or local electrolyte chemistry remain unknown. No instrument operating procedure, potentiostat scan rate, standard-specific compliance, corrosion-compatibility guarantee, or real service-life prediction is supplied here.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) serve as link-only scope comparators; all calculations use synthetic fictional parameters only.
