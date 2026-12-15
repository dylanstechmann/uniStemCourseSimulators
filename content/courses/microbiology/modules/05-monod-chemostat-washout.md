# Monod Substrate-Limited Growth, Maintenance Energy, and Chemostat Washout

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Monod Saturation Kinetics and Pirt Maintenance Partitioning

When a single essential nutrient of concentration $S$ ($\text{g/L}$) limits microbial growth rate, Monod's empirical hyperbolic model relates specific growth rate $\mu$ to $S$:

$$\mu(S) = \mu_{\max}\,\frac{S}{K_s + S},$$

where $\mu_{\max}$ ($\text{h}^{-1}$) is the asymptotic maximum growth rate and $K_s$ ($\text{g/L}$) is the half-saturation substrate concentration at which $\mu = \mu_{\max}/2$. Although structurally identical to Michaelis-Menten enzyme kinetics, $K_s$ is a whole-cell phenomenological parameter reflecting coupled membrane transport, intracellular regulation, and ribosome allocation rather than a single enzyme dissociation constant.

Substrate consumption supports both net biomass synthesis and non-growth maintenance functions (osmotic homeostasis, macromolecular turnover, motility). Pirt's linear maintenance equation partitions specific substrate uptake rate $q_S$ ($\text{g substrate}/(\text{g biomass}\cdot\text{h})$) into growth-associated and maintenance terms:

$$q_S = \frac{\mu}{Y_{X/S}^{\text{true}}} + m_S, \qquad \frac{1}{Y_{X/S}^{\text{obs}}} = \frac{1}{Y_{X/S}^{\text{true}}} + \frac{m_S}{\mu}.$$

Consequently, observed yield $Y_{X/S}^{\text{obs}}$ drops at very slow growth rates because maintenance $m_S$ consumes a larger share of incoming carbon and ATP.

## 2. Continuous Chemostat Mass Balances and Steady-State Solution

In an ideally mixed continuous stirred-tank chemostat of liquid volume $V$ fed sterile medium at volumetric flow rate $F$ containing inlet limiting substrate $S_{\text{in}}$, define the dilution rate $D = F / V$ ($\text{h}^{-1}$, inverse mean residence time). With sterile feed ($X_{\text{in}} = 0$), transient mass balances on biomass $X$ and substrate $S$ read:

$$\frac{dX}{dt} = (\mu(S) - D)\,X, \qquad \frac{dS}{dt} = D\,(S_{\text{in}} - S) - \frac{\mu(S)}{Y_{X/S}^{\text{obs}}}\,X.$$

At any non-trivial steady state ($X^* > 0$, $dX/dt = 0$), the specific growth rate locks automatically onto the operator-chosen dilution rate:

$$\mu(S^*) = D.$$

Solving the Monod relation for $S^*$ whenever $D < D_c$ gives:

$$S^* = \frac{K_s\,D}{\mu_{\max} - D}, \qquad X^* = Y_{X/S}^{\text{obs}}\,(S_{\text{in}} - S^*).$$

Notice a fundamental property of the chemostat: effluent substrate $S^*$ depends solely on $(K_s, \mu_{\max}, D)$ and is completely independent of inlet feed concentration $S_{\text{in}}$, whereas biomass $X^*$ scales linearly with $(S_{\text{in}} - S^*)$.

## 3. Critical Washout Dilution Rate and Peak Biomass Productivity

If $D$ rises until $S^*$ reaches $S_{\text{in}}$, cells cannot divide faster than hydraulic flushing and wash out ($X^* \to 0$). Setting $S^* = S_{\text{in}}$ yields the critical washout dilution rate $D_c$:

$$D_c = \mu_{\max}\,\frac{S_{\text{in}}}{K_s + S_{\text{in}}} < \mu_{\max}.$$

Volumetric biomass productivity $P_X = D\,X^*$ ($\text{g}/(\text{L}\cdot\text{h})$) rises linearly with $D$ at low dilution rates, peaks near $D_{\text{opt}} = \mu_{\max}\!\left(1 - \sqrt{K_s / (K_s + S_{\text{in}})}\right)$, and collapses sharply to zero at $D_c$. Operating too close to $D_c$ leaves little safety margin against small feed-pump fluctuations or temperature shifts.

## 4. Worked Example: Chemostat Steady State and Washout Margin

Consider a synthetic chemostat with $\mu_{\max} = 0.800\text{ h}^{-1}$, $K_s = 0.100\text{ g/L}$, $S_{\text{in}} = 10.0\text{ g/L}$, and $Y_{X/S}^{\text{obs}} = 0.460\text{ g/g}$ operated at $D = 0.500\text{ h}^{-1}$:

1. **Effluent substrate:** $S^* = \frac{0.100 \times 0.500}{0.800 - 0.500} = \frac{0.050}{0.300} = 0.1667\text{ g/L}$.
2. **Biomass and productivity:** $X^* = 0.460 \times (10.0 - 0.1667) = 4.523\text{ g/L}$, and $P_X = 0.500 \times 4.523 = 2.262\text{ g/(L}\cdot\text{h)}$.
3. **Washout ceiling:** $D_c = 0.800 \times \frac{10.0}{10.10} = 0.7921\text{ h}^{-1}$, giving an operating washout ratio $D / D_c = 0.631$.

## 5. Model Assumptions and Scope Boundaries

Ideal chemostat equations assume perfect mixing, zero wall attachment or biofilm sloughing, negligible cell death, and single-nutrient limitation. All parameters are synthetic pedagogical numbers; industrial bioprocess licensing, GMP bioreactor validation, and physical culture operation are outside course scope.
