# Pourbaix E–pH Diagrams, Aqueous Stability Windows & Corrosion Margins

## Learning aims

Knowing a standard electrode potential at $\mathrm{pH} = 0$ is rarely sufficient to predict whether a metal current collector will survive inside an electrolyte, whether an aqueous battery will violently evolve hydrogen and oxygen gas, or whether an oxide crust will passivate an exposed alloy. Because protons ($\mathrm{H}^+$) and hydroxide ions ($\mathrm{OH}^-$) participate directly in water splitting, metal hydrolysis, and oxide formation, equilibrium phase stability depends simultaneously on electrode potential $E$ and solution acidity $\mathrm{pH}$. Pourbaix diagrams map these thermodynamic stability regions in the $(E, \mathrm{pH})$ plane. This lesson derives the exact geometry of Pourbaix phase boundaries, establishes the $1.229\ \mathrm{V}$ aqueous thermodynamic window, distinguishes corrosion immunity from kinetic passivation, and quantifies mixed-potential corrosion margins.

## The aqueous thermodynamic stability window

Water can undergo both cathodic reduction to hydrogen gas (hydrogen evolution reaction, HER) and anodic oxidation to oxygen gas (oxygen evolution reaction, OER). Writing both half-reactions as reductions in acidic form at $298.15\ \mathrm{K}$ and unit gas partial pressures ($p_{\mathrm{H_2}} = p_{\mathrm{O_2}} = 1\ \mathrm{bar}$):

$$
2\mathrm{H}^+ + 2\mathrm{e}^- \rightleftharpoons \mathrm{H_2(g)}, \qquad E^\circ_{\mathrm{HER}} = 0.000\ \mathrm{V\ vs.\ SHE},
$$

$$
\mathrm{O_2(g)} + 4\mathrm{H}^+ + 4\mathrm{e}^- \rightleftharpoons 2\mathrm{H_2O(l)}, \qquad E^\circ_{\mathrm{OER}} = +1.229\ \mathrm{V\ vs.\ SHE}.
$$

Applying the Nernst equation with $\mathrm{pH} = -\log_{10} a_{\mathrm{H}^+}$ shifts both boundaries downward by exactly $59.16\ \mathrm{mV}$ per pH unit at $298.15\ \mathrm{K}$:

$$
E_{\mathrm{HER}}(\mathrm{pH}) = 0.000 - 0.05916\,\mathrm{pH}, \qquad E_{\mathrm{OER}}(\mathrm{pH}) = 1.229 - 0.05916\,\mathrm{pH}.
$$

Because both lines share the exact slope $-59.16\ \mathrm{mV/pH}$, the vertical thermodynamic stability window of liquid water remains strictly $E_{\mathrm{OER}} - E_{\mathrm{HER}} = 1.229\ \mathrm{V}$ at every pH! At neutral $\mathrm{pH} = 7.0$, water is thermodynamically stable only between $-0.414\ \mathrm{V}$ and $+0.815\ \mathrm{V}$ vs. SHE. Any aqueous battery whose cell voltage exceeds $1.229\ \mathrm{V}$—such as a $2.0\ \mathrm{V}$ lead-acid cell or a $1.4\ \mathrm{V}$ vanadium redox flow cell—operates outside thermodynamic water stability and survives only because sluggish HER/OER kinetics on high-overpotential electrodes (lead, carbon felt) delay gas evolution. By contrast, a $3.2\text{–}4.2\ \mathrm{V}$ lithium-ion cell sits nearly $3\ \mathrm{V}$ below the HER boundary at its lithiated graphite anode ($-3.0\ \mathrm{V}$ vs. SHE), making aqueous electrolytes thermodynamically untenable without extraordinary salt-in-water kinetic barriers and forcing conventional Li-ion packs to rely on aprotic carbonate solvents plus a passivating solid-electrolyte interphase (SEI).

## Derivation: geometry of Pourbaix equilibrium boundaries

Every boundary line on a Pourbaix diagram corresponds to a general redox or acid-base reaction written in reduction form between an oxidized species $\mathrm{Ox}$ and a reduced species $\mathrm{Red}$ involving $m$ protons and $n$ electrons:

$$
\mathrm{Ox} + m\mathrm{H}^+ + n\mathrm{e}^- \rightleftharpoons \mathrm{Red} + w\mathrm{H_2O}.
$$

Applying the Nernst equation at $T = 298.15\ \mathrm{K}$ separates the potential dependence into an activity term and a linear pH slope:

$$
E = E^\circ - \frac{0.05916}{n}\log_{10}\!\left(\frac{a_{\mathrm{Red}}}{a_{\mathrm{Ox}}}\right) - \frac{m}{n}(0.05916)\,\mathrm{pH}.
$$

This single governing equation classifies every possible Pourbaix boundary into exactly three geometric families:

1. **Horizontal lines ($m = 0, n \ne 0$):** Pure electron-transfer equilibria with no protons or hydroxides (for example, $\mathrm{Fe}^{2+} + 2\mathrm{e}^- \rightleftharpoons \mathrm{Fe(s)}$ or $\mathrm{Fe}^{3+} + \mathrm{e}^- \rightleftharpoons \mathrm{Fe}^{2+}$). Their equilibrium potential depends on dissolved ion activity—by corrosion convention, boundaries between a solid metal and its dissolved ion are plotted at a small reference activity $a_{\mathrm{ion}} = 1.0 \times 10^{-6}$, representing negligible dissolution—but is completely independent of $\mathrm{pH}$ ($\partial E/\partial \mathrm{pH} = 0$).
2. **Vertical lines ($n = 0, m \ne 0$):** Pure chemical acid-base, hydrolysis, or precipitation equilibria involving zero electron transfer (for example, $2\mathrm{Fe}^{3+} + 3\mathrm{H_2O} \rightleftharpoons \mathrm{Fe_2O_3(s)} + 6\mathrm{H}^+$). Setting $\Delta_r G = 0$ yields a fixed critical $\mathrm{pH}$ independent of electrode potential:
   $$
   \mathrm{pH}_{\mathrm{crit}} = \frac{1}{m}\left(\log_{10} K_{\mathrm{eq}} - \log_{10}\frac{a_{\mathrm{prod}}}{a_{\mathrm{react}}}\right).
   $$
3. **Sloped lines ($m \ne 0, n \ne 0$):** Coupled proton-electron transfers such as metal oxide/hydroxide reductions or water splitting. Their slope in the $(E, \mathrm{pH})$ plane equals strictly
   $$
   \frac{\partial E}{\partial \mathrm{pH}} = -\frac{m}{n}(0.05916\ \mathrm{V/pH}) = -\frac{m}{n}(59.16\ \mathrm{mV/pH}).
   $$
   When $m = n$ (as in HER, OER, or $\mathrm{Fe_2O_3} + 6\mathrm{H}^+ + 2\mathrm{e}^-$? Wait: check $m/n$ carefully! For $\mathrm{Fe_2O_3} + 6\mathrm{H}^+ + 2\mathrm{e}^- \rightleftharpoons 2\mathrm{Fe}^{2+} + 3\mathrm{H_2O}$, $m = 6$ and $n = 2$, so $m/n = 3$ and the slope is a steep $-177.5\ \mathrm{mV/pH}$!). Checking $m/n$ immediately tells an engineer how aggressively a change in local interfacial pH destabilizes an oxide film.

## Immunity, corrosion, passivation, and mixed-potential margins

Pourbaix diagrams partition metal behavior into three qualitative thermodynamic domains:

- **Immunity:** The bare solid metal is the thermodynamically stable phase ($E < E_{\mathrm{M/M^{z+}}}$ at $a_{\mathrm{M^{z+}}} = 10^{-6}$). Corrosion cannot occur spontaneously because anodic metal dissolution has $\Delta_r G > 0$. Cathodic protection systems hold pipelines, tanks, and marine hulls inside the immunity domain using sacrificial zinc/magnesium anodes or impressed DC currents.
- **Corrosion:** Soluble ionic species ($\mathrm{M}^{z+}$ in acid, or oxyanions like $\mathrm{AlO_2^-}$ and $\mathrm{HFeO_2^-}$ in strong alkali) are thermodynamically favored. Whenever an available cathodic depolarizer (protons or dissolved $\mathrm{O_2}$) has an equilibrium potential above $E_{\mathrm{M/M^{z+}}}$, spontaneous dissolution occurs with thermodynamic driving force $\Delta E_{\mathrm{corr}} = E_{\mathrm{cathode}} - E_{\mathrm{anode}} > 0$.
- **Passivation:** A solid oxide or hydroxide film (such as $\mathrm{Fe_2O_3}$, $\mathrm{Cr_2O_3}$, or $\mathrm{Al_2O_3}$) is the stable thermodynamic phase. Crucially, thermodynamics predicts only that the oxide *can* form—not whether it adheres densely without cracking or dissolves locally under chloride pitting!

Inside the corrosion domain, an isolated metal reaches a steady mixed corrosion potential $E_{\mathrm{corr}}$ where the total anodic metal-dissolution current equals the total cathodic reduction current ($I_a = |I_c| = I_{\mathrm{corr}}$). On an Evans log-current versus potential diagram, plotting anodic and cathodic Tafel branches shows how lowering cathodic exchange current density or shifting $E$ closer to the immunity line exponentially suppresses the Faradaic corrosion rate (thickness loss rate $r_{\mathrm{corr}} = i_{\mathrm{corr}} M / (n F \rho)$).

## Fully worked example

Evaluate the aqueous iron corrosion stability boundaries at $T = 298.15\ \mathrm{K}$ using standard reference activity $a_{\mathrm{Fe}^{2+}} = 1.0 \times 10^{-6}$ for the metallic-dissolution threshold.

1. **Water stability boundaries at neutral $\mathrm{pH} = 7.00$:**
   $$
   E_{\mathrm{HER}}(7.00) = 0.000 - 0.05916(7.00) = -0.4141\ \mathrm{V\ vs.\ SHE},
   $$
   $$
   E_{\mathrm{OER}}(7.00) = 1.229 - 0.05916(7.00) = +0.8149\ \mathrm{V\ vs.\ SHE}.
   $$
   The water window width is $0.8149 - (-0.4141) = 1.229\ \mathrm{V}$.

2. **Iron immunity threshold ($\mathrm{Fe}^{2+} + 2\mathrm{e}^- \rightleftharpoons \mathrm{Fe(s)}$, $E^\circ = -0.440\ \mathrm{V}$):** With $n = 2$, $m = 0$, and $a_{\mathrm{Fe}^{2+}} = 1.0 \times 10^{-6}$,
   $$
   E_{\mathrm{Fe/Fe^{2+}}} = -0.440 - \frac{0.05916}{2}\log_{10}\!\left(\frac{1}{1.0 \times 10^{-6}}\right) = -0.440 - 0.1775 = -0.6175\ \mathrm{V\ vs.\ SHE}.
   $$
   This boundary is strictly horizontal across acidic and neutral pH.

3. **Thermodynamic corrosion margins at $\mathrm{pH} = 7.00$:**
   - In **deaerated** neutral water (HER as cathodic partner): $\Delta E_{\mathrm{HER}} = E_{\mathrm{HER}} - E_{\mathrm{Fe/Fe^{2+}}} = -0.4141 - (-0.6175) = +0.2034\ \mathrm{V} > 0$. Bare iron is thermodynamically unstable and corrodes slowly with hydrogen evolution.
   - In **aerated** neutral water (dissolved $\mathrm{O_2}$ reduction): $\Delta E_{\mathrm{OER}} = +0.8149 - (-0.6175) = +1.4324\ \mathrm{V} \gg 0$. Dissolved oxygen supplies more than seven times the thermodynamic driving voltage of deaerated water.
   - Polarizing the iron surface cathodically to $-0.700\ \mathrm{V}$ vs. SHE places it $82.5\ \mathrm{mV}$ below $-0.6175\ \mathrm{V}$, achieving thermodynamic immunity (though at $-0.700\ \mathrm{V}$, hydrogen evolution is $286\ \mathrm{mV}$ thermodynamically favored and must be monitored for hydrogen embrittlement in high-strength steels).

4. **Hematite reductive-dissolution Pourbaix slope:** For $\mathrm{Fe_2O_3(s)} + 6\mathrm{H}^+ + 2\mathrm{e}^- \rightleftharpoons 2\mathrm{Fe}^{2+} + 3\mathrm{H_2O}$ ($E^\circ = +0.728\ \mathrm{V}$, $m = 6$, $n = 2$), the boundary slope is
   $$
   \frac{\partial E}{\partial \mathrm{pH}} = -\frac{6}{2}(59.16\ \mathrm{mV/pH}) = -177.5\ \mathrm{mV/pH}.
   $$
   At $a_{\mathrm{Fe}^{2+}} = 1.0 \times 10^{-6}$, the activity term adds $-\frac{0.05916}{2}\log_{10}((1.0 \times 10^{-6})^2) = +0.3550\ \mathrm{V}$, giving $E = 1.083 - 0.1775\,\mathrm{pH}$. Increasing pH by just $2$ units lowers the passivation boundary by $355\ \mathrm{mV}$, expanding the protective $\mathrm{Fe_2O_3}$ field.

5. **Faradaic corrosion-rate conversion:** Suppose a synthetic carbon-steel battery enclosure bracket suffers a uniform synthetic corrosion current density $i_{\mathrm{corr}} = 10.0\ \mu\mathrm{A/cm^2} = 0.100\ \mathrm{A/m^2}$ ($\mathrm{Fe} \rightarrow \mathrm{Fe}^{2+} + 2\mathrm{e}^-$, $M = 55.845\ \mathrm{g/mol}$, $\rho = 7870\ \mathrm{kg/m^3}$). The uniform penetration rate is
   $$
   r_{\mathrm{corr}} = \frac{i_{\mathrm{corr}} M}{n F \rho} = \frac{0.100 \times 0.055845}{2 \times 96{,}485.33 \times 7870} = 3.677 \times 10^{-12}\ \mathrm{m/s} = 0.116\ \mathrm{mm/year}.
   $$

## Regimes and model breakdown

Pourbaix diagrams describe equilibrium bulk thermodynamics of pure metals in pure water at $298.15\ \mathrm{K}$—they never report reaction kinetics! A region marked "corrosion" may corrode imperceptibly slowly if anodic exchange current density is tiny, whereas a region marked "passivation" can fail catastrophically via localized pitting or crevice corrosion whenever aggressive anions ($\mathrm{Cl}^-$, $\mathrm{F}^-$ from hydrolyzed $\mathrm{LiPF_6}$) penetrate defects in the oxide film and acidify the confined pit interior far below bulk pH. Alloying additions (such as chromium in stainless steel or aluminum in current-collector foils), elevated operating temperatures, complexing ligands (ammonia, cyanide, carbonate), and non-aqueous battery solvents all shift phase boundaries substantially relative to standard room-temperature aqueous Pourbaix atlases. All corrosion calculations and synthetic metal-electrolyte scenarios in this module are strictly formative educational exercises and do not constitute materials qualification, chemical-handling procedures, or corrosion-protection engineering certifications.
