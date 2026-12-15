# $\text{CO}_2$–Bicarbonate Henderson–Hasselbalch Buffering and Solution Osmolality

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no clinical formulation or diagnostic reference.

## 1. Henry's Law Equilibrium in Humidified Incubators

Most mammalian and human pluripotent stem-cell media rely on an open $\text{CO}_2/\text{HCO}_3^-$ buffer system rather than a closed fixed-total-carbonic-acid buffer. Inside a humidified $37\text{ }^\circ\text{C}$ incubator at total barometric pressure $P_{\text{atm}}$, saturated water vapor exerts $P_{\text{H}_2\text{O}} \approx 47.1\text{ mmHg}$ ($0.0620\text{ atm}$). Consequently, a dry gas setpoint of fraction $f_{\text{CO}_2}$ (such as $0.050$ for $5\%\text{ CO}_2$) yields an effective partial pressure

$$p_{\text{CO}_2} = f_{\text{CO}_2}\,(P_{\text{atm}} - P_{\text{H}_2\text{O}}).$$

At $P_{\text{atm}} = 1.000\text{ atm}$, $5.0\%\text{ CO}_2$ corresponds to $p_{\text{CO}_2} = 0.050(1 - 0.0620) = 0.0469\text{ atm}$. Henry's law connects gas partial pressure to dissolved molecular $\text{CO}_2$ (plus minor $\text{H}_2\text{CO}_3$):

$$[\text{CO}_2(\text{aq})] = K_H\,p_{\text{CO}_2},$$

where $K_H \approx 30.0\text{ mM/atm}$ at $37\text{ }^\circ\text{C}$. Notice that at high altitude where $P_{\text{atm}}$ is reduced, the same $5\%$ gas fraction yields lower $p_{\text{CO}_2}$ unless $f_{\text{CO}_2}$ is adjusted upward.

## 2. Henderson–Hasselbalch Buffering and Door-Opening Drift

Treating dissolved $\text{CO}_2(\text{aq})$ as the conjugate acid with apparent dissociation constant $\text{p}K_a' = 6.10$ at $37\text{ }^\circ\text{C}$ gives the open-system Henderson–Hasselbalch equation:

$$\text{pH} = \text{p}K_a' + \log_{10}\!\left(\frac{[\text{HCO}_3^-]}{K_H\,p_{\text{CO}_2}}\right).$$

Because $[\text{HCO}_3^-]$ stays nearly constant during short atmospheric perturbations while $p_{\text{CO}_2}$ equilibrates across shallow medium layers, a drop from $p_{\text{CO}_2,1}$ to $p_{\text{CO}_2,2}$ shifts equilibrium $\text{pH}$ by

$$\Delta\text{pH} = \log_{10}\!\left(\frac{p_{\text{CO}_2,1}}{p_{\text{CO}_2,2}}\right).$$

When a dish is brought onto a bench ($p_{\text{CO}_2} \approx 4 \times 10^{-4}\text{ atm}$), equilibrium $\text{pH}$ drives rapidly alkaline unless non-volatile zwitterionic buffers (such as HEPES) provide supplemental closed-system buffering capacity during handling.

## 3. Solution Osmolality and Additive Spikes

Cell volume stability depends on extracellular effective osmolality $\Pi_{\text{osm}}$ (in $\text{mOsm/kg}$ or $\text{mOsm/L}$ dilute approximation). For solutes of molar concentration $M_k$ and van 't Hoff dissociation factor $i_k$ (or osmotic coefficient $\phi_k\nu_k$), ideal osmolarity sums over all species:

$$\Pi_{\text{osm}} = \sum_k i_k\,M_k.$$

Standard basal media maintain roughly $280\text{–}310\text{ mOsm/kg}$ (for example, $120\text{ mM NaCl}$ with $i \approx 1.86$ contributes $\sim 223\text{ mOsm/kg}$, supplemented by bicarbonate, amino acids, and glucose). By contrast, adding $10\%\text{ v/v}$ dimethyl sulfoxide (DMSO, density $\rho = 1.10\text{ g/mL}$, $M_w = 78.13\text{ g/mol}$, non-dissociating $i = 1$) injects $(110\text{ g/L}) / (78.13\text{ g/mol}) \approx 1.408\text{ M} = 1408\text{ mOsm/L}$ on top of basal salts—driving severe transient osmotic water efflux unless added or washed gradually.

## 4. Worked Example: Buffer Setpoint and Osmotic Calculation

1. **Equilibrium pH:** With $[\text{HCO}_3^-] = 26.0\text{ mM}$, $p_{\text{CO}_2} = 0.0469\text{ atm}$, $K_H = 30.0\text{ mM/atm}$, and $\text{p}K_a' = 6.10$, $[\text{CO}_2(\text{aq})] = 1.407\text{ mM}$ and $\text{pH} = 6.10 + \log_{10}(26.0/1.407) = 7.367$.
2. **Bicarbonate requirement:** Targeting $\text{pH} = 7.40$ at $p_{\text{CO}_2} = 0.0500\text{ atm}$ requires $[\text{HCO}_3^-] = 30.0 \times 0.0500 \times 10^{7.40 - 6.10} = 29.93\text{ mM}$.
3. **Door-opening shift:** Dropping $p_{\text{CO}_2}$ from $0.0500\text{ atm}$ to $0.0100\text{ atm}$ increases equilibrium $\text{pH}$ by $\log_{10}(5) = +0.699$ units.

## 5. Model Assumptions and Scope Boundaries

Ideal Henderson–Hasselbalch and van 't Hoff expressions neglect ionic strength activity coefficients, protein/lactate metabolic acidification over multi-day feeds, and non-ideal concentrated cryoprotectant osmolality virial terms. Content is strictly pedagogical.
