# Cryopreservation Boyle–van 't Hoff Osmotic Limits, Two-Factor Cooling, and Post-Thaw Recovery

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no clinical cell-banking specification or validated GMP cryopreservation procedure.

## 1. Boyle–van 't Hoff Equilibrium Osmotic Shrinkage

During cryoprotectant addition and extracellular ice formation, extracellular osmolality $\Pi$ rises sharply above isotonic baseline $\Pi_0 \approx 300\text{ mOsm/kg}$. Treating the plasma membrane as permeable to water and modeling intracellular solids and bound water as an osmotically inactive volume fraction $v_b = V_b / V_0$, osmotic equilibrium predicts the normalized cell volume $V/V_0$:

$$\frac{V}{V_0} = v_b + (1 - v_b)\frac{\Pi_0}{\Pi}.$$

Cells rupture or suffer irreversible membrane folding if hypertonic shrinkage forces $V/V_0$ below a critical minimum tolerance $V_{\min}/V_0 > v_b$. Inverting the Boyle–van 't Hoff equation identifies the maximum tolerable non-permeating hypertonic osmolality:

$$\Pi_{\max} = \Pi_0\,\frac{1 - v_b}{(V_{\min}/V_0) - v_b}.$$

Permeating cryoprotectants such as DMSO mitigate extreme equilibrium shrinkage by entering the cell over time, though transient osmotic contraction still occurs whenever membrane water permeability $L_p$ exceeds solute permeability $P_s$.

## 2. Mazur Two-Factor Freezing Survival Envelope

Controlled-rate cooling balances two competing physical injury mechanisms described conceptually by Mazur's two-factor hypothesis:
- **Too slow ($B \to 0$):** Extracellular ice grows while intracellular water exits slowly enough to remain near osmotic equilibrium, exposing cells for prolonged periods to concentrated salts and severe dehydration (**solution-effect injury**).
- **Too fast ($B \to \infty$):** Intracellular water cannot exit across the plasma membrane fast enough to match freezing-point depression, causing supercooling and lethal **intracellular ice formation (IIF)**.

A compact analytical teaching envelope capturing both branches writes post-thaw survival fraction $S(B)$ as a function of cooling rate $B$ ($^\circ\text{C/min}$):

$$S(B) = \exp\!\left(-\frac{\alpha}{B} - \beta\,B\right),$$

where $\alpha$ ($^\circ\text{C/min}$) scales slow-cool solution injury and $\beta$ ($\text{min}/^\circ\text{C}$) scales rapid-cool IIF sensitivity. Setting $\frac{d\ln S}{dB} = \frac{\alpha}{B^2} - \beta = 0$ locates the unique optimal cooling rate and maximum survival:

$$B^* = \sqrt{\frac{\alpha}{\beta}}, \qquad S_{\max} = \exp\!\left(-2\sqrt{\alpha\,\beta}\right).$$

## 3. Post-Thaw Viable Recovery and Stepwise Wash Dilution

Upon rapid thawing, residual DMSO must be diluted rapidly enough to limit room-temperature toxicity yet gently enough to avoid hypotonic swelling lysis. Across $n$ sequential dilution steps each of factor $D_{\text{step}}$, residual cryoprotectant concentration decays geometrically:

$$C_n = \frac{C_0}{D_{\text{step}}^n}.$$

True post-thaw recovery should report viable recovered cells relative to total viable cells originally frozen ($R_{\text{thaw}} = N_{\text{viable,post}}/N_{\text{frozen}}$) rather than immediate dye-exclusion percentage alone, because membrane-compromised cells may appear transiently intact immediately after thaw before dying over the next $24\text{ h}$.

## 4. Worked Example: Osmotic Limit and Optimal Cooling Rate

1. **Boyle–van 't Hoff shrinkage:** With $v_b = 0.25$, $\Pi_0 = 300\text{ mOsm/kg}$, and $\Pi = 1200\text{ mOsm/kg}$, $V/V_0 = 0.25 + 0.75(0.25) = 0.4375$. The critical bound $V_{\min}/V_0 = 0.40$ occurs at $\Pi_{\max} = 300(0.75)/(0.40 - 0.25) = 1500\text{ mOsm/kg}$.
2. **Two-factor optimum:** With $\alpha = 0.18\text{ }^\circ\text{C/min}$ and $\beta = 0.080\text{ min}/^\circ\text{C}$, $B^* = \sqrt{0.18/0.080} = 1.50\text{ }^\circ\text{C/min}$ and $S_{\max} = e^{-2\sqrt{0.0144}} = e^{-0.24} = 78.66\%$.

## 5. Model Assumptions and Scope Boundaries

Boyle–van 't Hoff assumes ideal non-electrolyte osmotic equilibrium with zero solute permeability, whereas two-parameter coupled Kedem–Katchalsky ODEs are needed for transient permeating-solute loading. The exponential cooling envelope is a synthetic pedagogical function rather than a universal biological law.
