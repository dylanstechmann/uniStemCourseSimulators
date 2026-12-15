# Microbial Bioenergetics, Redox Thermodynamics, and Proton-Motive Force

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Electron-Tower Coupling and Standard Transformed Free Energy

Microbial metabolism harvests chemical work by transferring electrons from a lower-potential electron donor half-reaction to a higher-potential electron acceptor half-reaction along an electron transport chain or via substrate-level phosphorylation. At biochemical standard state ($\text{pH } 7.0$, $1\text{ M}$ solutes, $1\text{ bar}$ gases, $T = 298.15\text{ K}$), the standard transformed reduction potential $E'^\circ$ quantifies electron affinity. Coupling a donor couple ($D_{\text{ox}}/D_{\text{red}}$) to an acceptor couple ($A_{\text{ox}}/A_{\text{red}}$) yields the cell potential difference:

$$\Delta E'^\circ = E'^\circ_{\text{acceptor}} - E'^\circ_{\text{donor}}.$$

When $n$ moles of electrons transfer per mole of reaction, the standard transformed Gibbs free energy change is:

$$\Delta G'^\circ = -n\,F\,\Delta E'^\circ,$$

where $F = 96.485\text{ kJ}/(\text{V}\cdot\text{mol})$ is the Faraday constant. A positive $\Delta E'^\circ$ yields $\Delta G'^\circ < 0$ (exergonic electron transfer). Under non-standard cellular concentrations (reaction quotient $Q$), the actual Gibbs free energy shifts according to:

$$\Delta G' = \Delta G'^\circ + R\,T\,\ln Q, \qquad R = 8.31446 \times 10^{-3}\text{ kJ}/(\text{mol}\cdot\text{K}).$$

Because microbial ecosystems often operate near thermodynamic equilibrium—for example in syntrophic propionate oxidation or methanogenesis—shifting product partial pressure ($p_{\text{H}_2}$) by several orders of magnitude changes $RT\ln Q$ enough to flip an otherwise unfavorable pathway into negative $\Delta G'$.

## 2. Chemiosmotic Proton-Motive Force and ATP Yield Bounds

Respiration and photosynthesis conserve free energy across the cytoplasmic membrane by translocating protons (or sodium ions) outward, establishing an electrochemical proton gradient called the proton-motive force $\Delta p$:

$$\Delta p = \Delta \psi - \frac{2.303\,R\,T}{F}\,\Delta\text{pH}, \qquad \Delta\text{pH} = \text{pH}_{\text{in}} - \text{pH}_{\text{out}},$$

where $\Delta \psi = \psi_{\text{in}} - \psi_{\text{out}}$ is the transmembrane electrical potential (typically negative inside, $-100\text{ to }-180\text{ mV}$, for neutrophiles) and $2.303\,RT/F = 59.16\text{ mV}$ at $298.15\text{ K}$. An alkaline cytoplasm ($\text{pH}_{\text{in}} > \text{pH}_{\text{out}}$) makes $\Delta\text{pH} > 0$, reinforcing a negative $\Delta p$ that drives inward proton flow through $\text{F}_1\text{F}_0$-ATP synthase.

With cellular phosphorylation potential $\Delta G'_{\text{ATP}} \approx +45\text{ to }+55\text{ kJ/mol}$ and an $\text{F}_0$ c-ring stoichiometry of $3\text{–}4\text{ H}^+$ per ATP synthesized, the upper thermodynamic limit on ATP yield from a redox reaction is $|\Delta G'| / \Delta G'_{\text{ATP}}$, though real biochemical coupling losses reduce observed yields below this ceiling.

## 3. Aerobic Respiration, Anaerobic Respiration, and Chemolithotrophy

Microorganisms classify by energy source (phototroph vs. chemotroph), electron donor (lithotroph vs. organotroph), and carbon source (autotrophy vs. heterotrophy):
- **Aerobic organoheterotrophy:** High-potential $\text{O}_2/\text{H}_2\text{O}$ ($E'^\circ = +0.816\text{ V}$) maximizes $\Delta E'^\circ$ relative to $\text{NAD}^+/\text{NADH}$ ($-0.320\text{ V}$).
- **Anaerobic respiration:** Terminal oxidases/reductases use alternative inorganic acceptors—such as $\text{NO}_3^-/\text{NO}_2^-$ ($+0.420\text{ V}$), $\text{Fe}^{3+}/\text{Fe}^{2+}$, $\text{SO}_4^{2-}/\text{HS}^-$ ($-0.217\text{ V}$), or $\text{CO}_2/\text{CH}_4$ ($-0.244\text{ V}$)—producing progressively smaller $|\Delta G'^\circ|$ and lower biomass yields per mole of donor oxidized.
- **Chemolithoautotrophy:** Inorganic donors ($\text{H}_2$, $\text{NH}_4^+$, $\text{NO}_2^-$, $\text{H}_2\text{S}$, $\text{Fe}^{2+}$) supply electrons; when donor potential exceeds that of $\text{NAD(P)}^+$, cells expend proton-motive force via reverse electron flow to generate $\text{NAD(P)H}$ for carbon fixation.

## 4. Worked Example: Denitrification Coupling and Membrane Proton-Motive Force

Consider a synthetic facultative anaerobe transferring $n = 2$ electrons from $\text{succinate/fumarate}$ ($E'^\circ = +0.031\text{ V}$) to $\text{NO}_3^-/\text{NO}_2^-$ ($E'^\circ = +0.420\text{ V}$) at $298.15\text{ K}$:

1. **Redox potential and $\Delta G'^\circ$:**
   $$\Delta E'^\circ = 0.420 - 0.031 = +0.389\text{ V}, \qquad \Delta G'^\circ = -2(96.485)(0.389) = -75.07\text{ kJ/mol}.$$
2. **Thermodynamic ATP ceiling:** At $\Delta G'_{\text{ATP}} = +50.0\text{ kJ/mol}$, at most $75.07 / 50.0 = 1.50\text{ mol ATP}$ can be conserved per mole of succinate oxidized to fumarate.
3. **Proton-motive force:** If the cytoplasmic membrane maintains $\Delta\psi = -125.0\text{ mV}$, $\text{pH}_{\text{in}} = 7.50$, and external $\text{pH}_{\text{out}} = 6.00$ ($\Delta\text{pH} = +1.50$):
   $$\Delta p = -125.0 - 59.159(1.50) = -213.7\text{ mV}.$$

## 5. Model Assumptions and Scope Boundaries

Standard transformed potentials assume unit activities at $\text{pH } 7.0$ and $298.15\text{ K}$ and neglect membrane proton leakage or slip inside ATP synthase. All redox pairs above are mechanistic teaching models; wet-lab cultivation of pathogenic anaerobes, clinical metabolic profiling, and therapeutic intervention are outside course scope.
