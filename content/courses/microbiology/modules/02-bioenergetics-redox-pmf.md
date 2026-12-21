# Microbial Bioenergetics, Redox Thermodynamics, and Proton-Motive Force

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Electron-Tower Coupling and Standard Transformed Free Energy

Microbial metabolism harvests chemical work by transferring electrons from a lower-potential electron donor half-reaction to a higher-potential electron acceptor half-reaction along a membrane-bound electron transport chain (ETC) or via soluble substrate-level phosphorylation. At the biochemical standard state ($\text{pH } 7.0$, $1\text{ M}$ solute activities, $1\text{ bar}$ gas partial pressures, $T = 298.15\text{ K}$), the standard transformed reduction potential $E'^\circ$ quantifies the tendency of an oxidized species to accept electrons. Coupling a donor couple ($D_{\text{ox}}/D_{\text{red}}$) to an acceptor couple ($A_{\text{ox}}/A_{\text{red}}$) yields the standard transformed cell potential difference:

$$\Delta E'^\circ = E'^\circ_{\text{acceptor}} - E'^\circ_{\text{donor}}.$$

When $n$ moles of electrons transfer per mole of balanced reaction, the standard transformed Gibbs free energy change is:

$$\Delta G'^\circ = -n\,F\,\Delta E'^\circ,$$

where $F = 96.485\text{ kJ}/(\text{V}\cdot\text{mol})$ is the Faraday constant. A positive $\Delta E'^\circ$ produces $\Delta G'^\circ < 0$, signifying spontaneous exergonic electron flow. However, microorganisms virtually never live at $1\text{ M}$ reactant concentrations or $1\text{ bar}$ dissolved gases. Under non-standard cellular or environmental conditions with reaction quotient $Q$, the actual Gibbs free energy shifts according to:

$$\Delta G' = \Delta G'^\circ + R\,T\,\ln Q, \qquad R = 8.31446 \times 10^{-3}\text{ kJ}/(\text{mol}\cdot\text{K}).$$

Because anaerobic microbial guilds frequently operate close to thermodynamic equilibrium—for instance in syntrophic propionate oxidation, acetogenesis, or methanogenesis—removing a trace product such as dissolved $\text{H}_2$ across four to five orders of magnitude shifts $RT\ln Q$ by tens of kilojoules per mole, turning an endergonic standard reaction ($\Delta G'^\circ > 0$) into a viable energy-conserving pathway ($\Delta G' < 0$).

## 2. First-Principles Derivation: Nernst Redox Shifts, Proton-Motive Force, and Coupling Stoichiometry

### 2.1 Deriving the Nernst Shift from Chemical Potentials

Consider a general balanced redox reaction transferring $n$ electrons at constant $T$, pressure, and buffered $\text{pH } 7.0$:

$$\nu_1 D_{\text{red}} + \nu_2 A_{\text{ox}} \rightleftharpoons \nu_1 D_{\text{ox}} + \nu_2 A_{\text{red}}.$$

Each species $i$ has transformed chemical potential $\mu'_i = \mu'^\circ_i + R T \ln a_i$, where $a_i$ is dimensionless activity (approximated by molarity relative to $1\text{ M}$ or partial pressure relative to $1\text{ bar}$). Summing stoichiometric chemical potentials yields:

$$\Delta G' = \sum_i \nu_i \mu'_i = \Delta G'^\circ + R T \ln Q, \qquad Q = \frac{a_{D,\text{ox}}^{\nu_1}\,a_{A,\text{red}}^{\nu_2}}{a_{D,\text{red}}^{\nu_1}\,a_{A,\text{ox}}^{\nu_2}}.$$

Because reversible non-expansion electrical work performed by moving charge $-n F$ across cell electromotive force $\Delta E'$ satisfies $\Delta G' = -n F \Delta E'$, dividing both sides by $-n F$ yields the Nernst equation for the coupled cell and its individual half-reactions:

$$\Delta E' = \Delta E'^\circ - \frac{R T}{n F}\,\ln Q, \qquad E'_{\text{half}} = E'^\circ_{\text{half}} - \frac{R T}{n F}\,\ln\!\left(\frac{a_{\text{red}}}{a_{\text{ox}}}\right).$$

Evaluating the thermal voltage factor at $T = 298.15\text{ K}$ gives $R T = 2.47896\text{ kJ/mol}$ and $\ln(10)\,R T = 5.7080\text{ kJ/mol}$. Therefore, every tenfold decrease in reaction quotient $Q$ makes $\Delta G'$ more negative by $5.708\text{ kJ/mol}$ (and raises a $2e^-$ cell potential by $29.58\text{ mV}$). In a reaction releasing $\nu$ moles of $\text{H}_2$, lowering $p_{\text{H}_2}$ from $1\text{ bar}$ to $10^{-4}\text{ bar}$ shifts $RT\ln Q$ by $-4\nu \times 5.708 = -22.83\,\nu\text{ kJ/mol}$.

### 2.2 Electrochemical Derivation of Proton-Motive Force ($\Delta p$)

Respiration and phototrophy conserve redox energy across the cytoplasmic membrane by coupling exergonic electron transport to outward proton (or $\text{Na}^+$) translocation. Consider transporting $1\text{ mol}$ of protons ($\text{H}^+$, charge $z = +1$) **inward** from the periplasm/exterior ($\text{out}$) to the cytoplasm ($\text{in}$). The electrochemical potential of protons in compartment $j$ is $\tilde{\mu}_{\text{H}^+,j} = \mu^\circ_{\text{H}^+} + R T \ln[\text{H}^+]_j + z F \psi_j$. Taking the inward difference $\Delta \tilde{\mu}_{\text{H}^+} = \tilde{\mu}_{\text{H}^+,\text{in}} - \tilde{\mu}_{\text{H}^+,\text{out}}$ gives:

$$\Delta \tilde{\mu}_{\text{H}^+} = F(\psi_{\text{in}} - \psi_{\text{out}}) + R T \ln\!\left(\frac{[\text{H}^+]_{\text{in}}}{[\text{H}^+]_{\text{out}}}\right).$$

Using $\ln(x) = \ln(10)\,\log_{10}(x)$ and the definition $\text{pH} = -\log_{10}[\text{H}^+]$, observe that:

$$\log_{10}\!\left(\frac{[\text{H}^+]_{\text{in}}}{[\text{H}^+]_{\text{out}}}\right) = -\text{pH}_{\text{in}} + \text{pH}_{\text{out}} = -\Delta\text{pH}, \qquad \Delta\text{pH} \equiv \text{pH}_{\text{in}} - \text{pH}_{\text{out}}.$$

Substituting $\Delta \psi \equiv \psi_{\text{in}} - \psi_{\text{out}}$ and dividing by the Faraday constant $F$ converts molar free energy ($\text{kJ/mol}$) into voltage units ($\text{V}$ or $\text{mV}$), defining the **proton-motive force** $\Delta p$:

$$\Delta p \equiv \frac{\Delta \tilde{\mu}_{\text{H}^+}}{F} = \Delta \psi - \frac{\ln(10)\,R\,T}{F}\,\Delta\text{pH}.$$

At $T = 298.15\text{ K}$, $\frac{\ln(10)\,R\,T}{F} = 0.059159\text{ V} = 59.159\text{ mV}$. In a respiring neutrophile with cytoplasm electrically negative inside ($\Delta \psi < 0$, typically $-100\text{ to }-180\text{ mV}$) and more alkaline inside than outside ($\text{pH}_{\text{in}} > \text{pH}_{\text{out}} \implies \Delta\text{pH} > 0$), both terms are negative, yielding a strongly negative $\Delta p$ (typically $-150\text{ to }-220\text{ mV}$) and negative $\Delta \tilde{\mu}_{\text{H}^+} = F \Delta p$ that drives spontaneous inward proton flux through $\text{F}_1\text{F}_0$-ATP synthase.

### 2.3 Minimum $\text{H}^+$/ATP Coupling Stoichiometry and Reverse Electron Flow

Synthesizing $1\text{ mol ATP}$ from $\text{ADP}$ and $\text{P}_i$ inside a growing microbe requires the cellular phosphorylation potential $\Delta G'_{\text{ATP}} = \Delta G'^\circ_{\text{ATP}} + R T \ln([\text{ATP}]/([\text{ADP}][\text{P}_i])) \approx +45\text{ to }+55\text{ kJ/mol}$ (substantially higher than the $+30.5\text{ kJ/mol}$ standard value because healthy cells keep $[\text{ATP}]/[\text{ADP}] \gg 1$). For $n_{\text{H}^+}$ inward protons to drive $1\text{ ATP}$ synthesis spontaneously, the coupled free-energy sum must satisfy $n_{\text{H}^+} F \Delta p + \Delta G'_{\text{ATP}} \le 0$:

$$n_{\text{H}^+,\min} = \frac{\Delta G'_{\text{ATP}}}{F\,|\Delta p|}.$$

At $|\Delta p| = 0.180\text{ V}$ ($F|\Delta p| = 17.37\text{ kJ/mol H}^+$) and $\Delta G'_{\text{ATP}} = 50.0\text{ kJ/mol}$, thermodynamic feasibility demands $n_{\text{H}^+,\min} = 50.0 / 17.37 = 2.88\text{ H}^+/\text{ATP}$. Structurally, rotary $\text{F}_1\text{F}_0$-ATP synthase makes $3\text{ ATP}$ per $360^\circ$ rotation of a c-ring containing $c = 8\text{ to }15$ ion-binding subunits, yielding $c/3 \approx 2.7\text{–}5.0\text{ H}^+/\text{ATP}$ (plus $1\text{ H}^+$ if inorganic phosphate import requires proton symport). Organisms living in low-$\Delta p$ environments—such as alkaliphiles or anoxic syntrophs—frequently possess larger c-rings ($c = 13\text{–}15$) to gather enough energy per ATP despite modest membrane voltage.

Overall, the thermodynamic ceiling on ATP yield from any redox reaction is $|\Delta G'| / \Delta G'_{\text{ATP}}$, whereas the minimum energy quantum needed to pump a single proton against $|\Delta p| \approx 160\text{–}200\text{ mV}$ is roughly $15\text{–}20\text{ kJ/mol}$ (about one-third of an ATP). Conversely, chemolithotrophs oxidizing high-potential inorganic donors (such as $\text{NO}_2^-/\text{NO}_3^-$ at $+0.43\text{ V}$ or $\text{Fe}^{2+}/\text{Fe}^{3+}$ at $+0.77\text{ V}$ at low pH) cannot reduce $\text{NAD}^+/\text{NADH}$ ($-0.320\text{ V}$) downhill: they must spend $\Delta p$ by running Complex I backward (**reverse electron flow**), paying a steep energetic surcharge that keeps lithoautotrophic biomass yields far below organoheterotrophic yields.

## 3. Aerobic Respiration, Anaerobic Respiration, and Chemolithotrophy

Microorganisms span four metabolic axes defined by energy source (phototroph vs. chemotroph), electron donor (lithotroph vs. organotroph), terminal electron acceptor, and carbon source (autotrophy vs. heterotrophy):

- **Aerobic organoheterotrophy:** High-potential $\text{O}_2/\text{H}_2\text{O}$ ($E'^\circ = +0.816\text{ V}$) maximizes $\Delta E'^\circ$ relative to $\text{NAD}^+/\text{NADH}$ ($-0.320\text{ V}$), releasing $\Delta G'^\circ = -219.2\text{ kJ/mol}$ per $2e^-$ and supporting up to $10\text{ H}^+$ translocated per NADH via Complex I, III, and IV homologs.
- **Anaerobic respiration:** Terminal reductases use alternative inorganic or organic acceptors—$\text{NO}_3^-/\text{NO}_2^-$ ($+0.420\text{ V}$), fumarate/succinate ($+0.031\text{ V}$), $\text{SO}_4^{2-}/\text{HS}^-$ ($-0.217\text{ V}$), or $\text{CO}_2/\text{CH}_4$ ($-0.244\text{ V}$)—yielding progressively smaller $|\Delta G'^\circ|$ and fewer proton-pumping coupling sites per electron pair.
- **Chemolithoautotrophy:** Inorganic donors ($\text{H}_2, \text{NH}_4^+, \text{NO}_2^-, \text{H}_2\text{S}, \text{Fe}^{2+}$) drive respiratory chains while carbon fixation (Calvin–Benson–Bassham, reverse TCA, or Wood–Ljungdahl pathways) consumes both ATP and reduced $\text{NAD(P)H}$ generated directly (from low-potential $\text{H}_2$) or via PMF-driven reverse electron transport.

## 4. Quantitative Scaling and Regime Comparison

The table contrasts standard $2e^-$ redox energetics at $298.15\text{ K}$ ($\text{pH } 7.0$) alongside physiological PMF partitioning strategies across extreme pH niches:

| Metabolic Couple or Physiological Regime | $n$ ($e^-$) or Membrane State | $\Delta E'^\circ$ ($\text{V}$) or $\Delta\psi$ ($\text{mV}$) | $\Delta G'^\circ$ ($\text{kJ/mol}$) or $-59.16\,\Delta\text{pH}$ ($\text{mV}$) | Thermodynamic Ceiling or Total $\Delta p$ |
| --- | --- | ---: | ---: | --- |
| Aerobic $\text{NADH} \to \text{O}_2$ | $n = 2$ | $+1.136\text{ V}$ | $-219.2\text{ kJ/mol}$ | $\le 4.38\text{ ATP}$ (at $50\text{ kJ/mol}$) |
| Denitrification $\text{NADH} \to \text{NO}_3^-/\text{NO}_2^-$ | $n = 2$ | $+0.740\text{ V}$ | $-142.8\text{ kJ/mol}$ | $\le 2.86\text{ ATP}$ |
| Sulfate reduction $\text{H}_2 \to \text{SO}_4^{2-}/\text{HS}^-$ | $n = 8$ ($4\text{ H}_2$) | $+0.197\text{ V}$ | $-152.1\text{ kJ/mol}$ ($-38.0\text{ per } 2e^-$) | $\le 0.76\text{ ATP}$ per $\text{H}_2$ (after ATP activation) |
| Neutrophile ($\text{pH}_{\text{in}}=7.5, \text{pH}_{\text{out}}=6.5$) | $\Delta\text{pH} = +1.0$ | $\Delta\psi = -120\text{ mV}$ | $-59.2\text{ mV}$ | $\Delta p = -179.2\text{ mV}$ |
| Acidophile ($\text{pH}_{\text{in}}=6.5, \text{pH}_{\text{out}}=2.0$) | $\Delta\text{pH} = +4.5$ | $\Delta\psi = +70\text{ mV}$ (inverted) | $-266.2\text{ mV}$ | $\Delta p = -196.2\text{ mV}$ |
| Alkaliphile ($\text{pH}_{\text{in}}=8.5, \text{pH}_{\text{out}}=10.5$) | $\Delta\text{pH} = -2.0$ (adverse) | $\Delta\psi = -200\text{ mV}$ | $+118.3\text{ mV}$ | $\Delta p = -81.7\text{ mV}$ (often uses $\Delta\tilde{\mu}_{\text{Na}^+}$) |

Notice how extreme acidophiles deliberately invert $\Delta\psi$ (positive inside via $\text{K}^+$ influx) to prevent massive $\Delta\text{pH}$ from over-acidifying the cytoplasm, whereas alkaliphiles suffer a severe reverse $\Delta\text{pH}$ penalty ($+118\text{ mV}$) and therefore couple membrane transport and ATP synthesis to sodium-motive force or localized surface-proton transfer.

## 5. Worked Example: Denitrification Coupling, Nernst Shift, and Membrane Proton-Motive Force

Consider a synthetic facultative anaerobe transferring $n = 2$ electrons from $\text{succinate/fumarate}$ ($E'^\circ = +0.031\text{ V}$) to $\text{NO}_3^-/\text{NO}_2^-$ ($E'^\circ = +0.420\text{ V}$) at $298.15\text{ K}$:

1. **Standard redox potential and $\Delta G'^\circ$:**
   $$\Delta E'^\circ = 0.420 - 0.031 = +0.389\text{ V}, \qquad \Delta G'^\circ = -2(96.485)(0.389) = -75.07\text{ kJ/mol}.$$
2. **Thermodynamic ATP ceiling:** At $\Delta G'_{\text{ATP}} = +50.0\text{ kJ/mol}$, at most $75.07 / 50.0 = 1.50\text{ mol ATP}$ can be conserved per mole of succinate oxidized to fumarate.
3. **Non-standard Nernst check:** If cellular metabolite ratios yield $Q = 1.00 \times 10^{-2}$ (two decades toward products), the actual free energy becomes:
   $$\Delta G' = -75.065 + (8.31446 \times 10^{-3})(298.15)\ln(1.00 \times 10^{-2}) = -75.065 - 11.416 = -86.48\text{ kJ/mol}.$$
4. **Proton-motive force and minimum $\text{H}^+/\text{ATP}$:** If the cytoplasmic membrane maintains $\Delta\psi = -125.0\text{ mV}$, $\text{pH}_{\text{in}} = 7.50$, and external $\text{pH}_{\text{out}} = 6.00$ ($\Delta\text{pH} = +1.50$):
   $$\Delta p = -125.0 - 59.159(1.50) = -213.7\text{ mV}.$$
   The molar proton driving force is $F|\Delta p| = 96.485 \times 0.2137 = 20.62\text{ kJ/mol H}^+$, requiring at least $50.0 / 20.62 = 2.42\text{ H}^+/\text{ATP}$.

## 6. Model Breakdown and Experimental Confounders

Standard bioenergetic calculations diverge from observed cellular yields whenever five key idealizations fail:

- **Temperature scaling and ionic activity:** Standard tables apply strictly at $298.15\text{ K}$ and unit activities. In a hyperthermophile at $353.15\text{ K}$ ($80\,^\circ\text{C}$), the pH-voltage slope rises from $59.16\text{ mV/pH}$ to $70.07\text{ mV/pH}$, and reaction enthalpies shift $E'^\circ(T)$ via the Gibbs–Helmholtz relation. High-salinity brines ($I > 0.5\text{ M}$) also shift activity coefficients $\gamma_i$ away from unity for multivalent ions such as $\text{SO}_4^{2-}$ and $\text{Fe}^{3+}$.
- **Proton leak, uncouplers, and respiratory slip:** Lipid bilayers exhibit finite passive proton conductance that increases exponentially with temperature and membrane voltage; weak-acid protonophores (such as DNP or CCCP) collapse $\Delta p$ by shuttling $\text{H}^+$ back into the cytoplasm without generating ATP. In addition, respiratory complexes and ATP synthase experience kinetic "slip" at high $\Delta p$, lowering real $\text{P/O}$ ratios well below $|\Delta G'|/\Delta G'_{\text{ATP}}$.
- **Branched respiratory chains:** Many bacteria express alternative low-efficiency terminal oxidases (for example cytochrome *bd* instead of cytochrome *bo*3) or non-proton-pumping NADH dehydrogenases (NDH-2) that sacrifice $\text{H}^+/e^-$ yield to maximize electron flux rate or survive oxygen/nitric-oxide stress—trading thermodynamic efficiency for kinetic power.
- **Kinetic bottlenecks vs. thermodynamic favorability:** A large negative $\Delta G'$ guarantees thermodynamic feasibility, not rapid catalysis; activation barriers (such as breaking the $\text{N}\equiv\text{N}$ triple bond or activating sulfate via ATP sulfurylase) impose mandatory ATP investments that shrink net yield.
- **Experimental probe artifacts:** Measuring $\Delta\psi$ with lipophilic cations ($\text{TPP}^+$) or fluorescent dyes suffers from nonspecific membrane binding and multidrug-efflux extrusion, while weak-acid $\Delta\text{pH}$ probes are confounded by Donnan surface potentials at the outer envelope.

## 7. Scope Boundaries

All redox pairs, membrane voltages, and ATP ceilings above are mechanistic synthetic teaching models. Wet-lab anaerobic culturing of pathogenic strains, clinical metabolic or mitochondrial diagnostics, pharmacological uncoupler dosing, and regulatory laboratory testing are strictly excluded from this course.
