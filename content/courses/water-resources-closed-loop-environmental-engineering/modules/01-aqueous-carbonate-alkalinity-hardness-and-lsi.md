# Aqueous Carbonate Chemistry, Alkalinity, Hardness & Langelier Saturation Index (LSI)

## Learning aims

Every engineered water utility—whether a municipal softening plant, a brackish reverse-osmosis desalination skid, a closed-loop laboratory cooling circuit, or a recirculating greywater reclamation unit—operates inside an aqueous electrolyte controlled by the dissolved inorganic carbonate system. When dissolved calcium and bicarbonate ions exceed the thermodynamic solubility product of calcium carbonate ($\mathrm{CaCO_3}$), mineral scale precipitates onto heat-exchanger surfaces, distribution valves, and reverse-osmosis membranes, driving hydraulic pressure loss and irreversible fouling. Conversely, strongly undersaturated water dissolves cement mortar linings and accelerates metallic pipe corrosion. This module develops first-principles aqueous carbonate equilibrium speciation ($\alpha_0, \alpha_1, \alpha_2$), links total alkalinity to calcium and magnesium hardness partitioning (carbonate versus non-carbonate hardness), derives the activity-corrected Langelier Saturation Index ($\mathrm{LSI}$) from Debye-Hückel ion-activity theory, and quantifies how high-recovery reverse-osmosis brine concentration pushes initially stable feedwater deep into calcite supersaturation.

## Carbonate speciation, alkalinity, and hardness bookkeeping

Dissolved inorganic carbon ($C_T$) partitions among three aqueous species—dissolved carbon dioxide / carbonic acid ($\mathrm{H_2CO_3^*}$), bicarbonate ion ($\mathrm{HCO_3^-}$), and carbonate ion ($\mathrm{CO_3^{2-}}$)—governed at $25\ ^\circ\mathrm{C}$ by two stepwise acid dissociation constants:

$$
K_{a1} = \frac{\{\mathrm{H}^+\}\,\{\mathrm{HCO}_3^-\}}{\{\mathrm{H}_2\mathrm{CO}_3^*\}} = 10^{-6.35}, \qquad K_{a2} = \frac{\{\mathrm{H}^+\}\,\{\mathrm{CO}_3^{2-}\}}{\{\mathrm{HCO}_3^-\}} = 10^{-10.33}.
$$

Writing $C_T = [\mathrm{H_2CO_3^*}] + [\mathrm{HCO_3^-}] + [\mathrm{CO_3^{2-}}]$ and neglecting minor activity-ratio shifts in the ionization fractions, the dimensionless mole fractions $\alpha_0 = [\mathrm{H_2CO_3^*}]/C_T$, $\alpha_1 = [\mathrm{HCO_3^-}]/C_T$, and $\alpha_2 = [\mathrm{CO_3^{2-}}]/C_T$ depend solely on hydrogen-ion concentration $[\mathrm{H}^+] = 10^{-\mathrm{pH}}$:

$$
\alpha_0 = \frac{[\mathrm{H}^+]^2}{D}, \qquad \alpha_1 = \frac{K_{a1}[\mathrm{H}^+]}{D}, \qquad \alpha_2 = \frac{K_{a1}K_{a2}}{D}, \qquad D = [\mathrm{H}^+]^2 + K_{a1}[\mathrm{H}^+] + K_{a1}K_{a2}.
$$

Across typical natural and engineered water pH values ($6.5$ to $8.5$), bicarbonate overwhelmingly dominates dissolved inorganic carbon ($\alpha_1 > 0.58$ at $\mathrm{pH} = 6.5$ and peaks near $\alpha_1 \approx 0.98$ at $\mathrm{pH} = 8.34$, the midpoint $(pK_{a1} + pK_{a2})/2$). Carbonate ion $\mathrm{CO_3^{2-}}$ represents less than $1\%$ of $C_T$ at $\mathrm{pH} = 8.0$, yet even micromolar carbonate concentrations control calcite precipitation because the calcite solubility product is exceedingly small ($K_{sp} = 10^{-8.48}$ at $25\ ^\circ\mathrm{C}$).

**Total alkalinity** ($\mathrm{Alk}$) quantifies the acid-neutralizing capacity of water titrated down to the carbonic-acid equivalence endpoint ($\mathrm{pH} \approx 4.5$). From charge conservation across the carbonate-water proton balance,

$$
\mathrm{Alk}\ (\mathrm{eq/L}) = [\mathrm{HCO_3^-}] + 2[\mathrm{CO_3^{2-}}] + [\mathrm{OH^-}] - [\mathrm{H^+}].
$$

Environmental engineers report both alkalinity and hardness on a common mass-equivalent basis of $\mathrm{mg/L\ as\ CaCO_3}$ so that chemical dosages and ion balances add directly without switching molecular weights. Because $\mathrm{CaCO_3}$ has molar mass $M_{\mathrm{CaCO_3}} = 100.09\ \mathrm{g/mol}$ and carries $2$ equivalents of ionic charge per mole ($z = 2$), its equivalent weight is $EW_{\mathrm{CaCO_3}} = 50.045\ \mathrm{g/eq} = 50.045\ \mathrm{mg/meq}$. Converting alkalinity from $\mathrm{meq/L}$ to $\mathrm{mg/L\ as\ CaCO_3}$ therefore multiplies directly by $50.045$:

$$
\mathrm{Alk}_{\mathrm{CaCO_3}}\ (\mathrm{mg/L}) = 50.045\,\mathrm{Alk}\ (\mathrm{meq/L}).
$$

**Total hardness** ($\mathrm{TH}$) represents the sum of polyvalent metallic cations—dominated in terrestrial waters by calcium ($\mathrm{Ca^{2+}}$, $M_{\mathrm{Ca}} = 40.08\ \mathrm{g/mol}$) and magnesium ($\mathrm{Mg^{2+}}$, $M_{\mathrm{Mg}} = 24.305\ \mathrm{g/mol}$). Because each divalent cation contributes $2\ \mathrm{meq}$ per $\mathrm{mmol}$, converting molar concentrations (in $\mathrm{mmol/L}$) to $\mathrm{mg/L\ as\ CaCO_3}$ simply multiplies by $M_{\mathrm{CaCO_3}} = 100.09$:

$$
\mathrm{TH}\ (\mathrm{mg/L\ as\ CaCO_3}) = \left(\frac{C_{\mathrm{Ca}}}{M_{\mathrm{Ca}}} + \frac{C_{\mathrm{Mg}}}{M_{\mathrm{Mg}}}\right) M_{\mathrm{CaCO_3}},
$$

where $C_{\mathrm{Ca}}$ and $C_{\mathrm{Mg}}$ are dissolved cation mass concentrations in $\mathrm{mg/L}$. Comparing total hardness against total alkalinity separates hardness into two operational fractions:
- **Carbonate hardness ($\mathrm{CH}$):** the portion of hardness paired chemically with bicarbonate and carbonate anions, $\mathrm{CH} = \min(\mathrm{TH},\,\mathrm{Alk}_{\mathrm{CaCO_3}})$. Heating or raising pH precipitates carbonate hardness readily as temporary scale.
- **Non-carbonate hardness ($\mathrm{NCH}$):** the excess divalent cations paired with chloride, sulfate, or nitrate, $\mathrm{NCH} = \max(0,\,\mathrm{TH} - \mathrm{Alk}_{\mathrm{CaCO_3}})$. Lime softening alone cannot remove non-carbonate hardness without adding soda ash ($\mathrm{Na_2CO_3}$).

## Derivation: thermodynamic Langelier Saturation Index and RO brine concentration shift

Calcite dissolution and precipitation follow the heterogeneous equilibrium $\mathrm{CaCO_3}(s) \rightleftharpoons \mathrm{Ca^{2+}} + \mathrm{CO_3^{2-}}$ with thermodynamic solubility product

$$
K_{sp} = \{\mathrm{Ca^{2+}}\}\,\{\mathrm{CO_3^{2-}}\} = \gamma_{\mathrm{Ca}}[\mathrm{Ca^{2+}}]\,\gamma_{\mathrm{CO_3}}[\mathrm{CO_3^{2-}}] = 10^{-8.48} \quad (25\ ^\circ\mathrm{C}).
$$

Because routine water analyses measure bicarbonate alkalinity rather than trace carbonate ion directly, substitute the second carbonate equilibrium $\{\mathrm{CO_3^{2-}}\} = K_{a2}\,\{\mathrm{HCO_3^-}\} / \{\mathrm{H^+}\}$ into the calcite solubility product at saturation (where $\{\mathrm{H^+}\} = \{\mathrm{H^+}\}_s = 10^{-\mathrm{pH}_s}$):

$$
K_{sp} = \gamma_{\mathrm{Ca}}[\mathrm{Ca^{2+}}] \cdot \frac{K_{a2}\,\gamma_{\mathrm{HCO_3}}[\mathrm{HCO_3^-}]}{\{\mathrm{H^+}\}_s}.
$$

Solving explicitly for the equilibrium saturation hydrogen-ion activity $\{\mathrm{H^+}\}_s$ yields

$$
\{\mathrm{H^+}\}_s = \frac{K_{a2}}{K_{sp}}\,\gamma_{\mathrm{Ca}}\,\gamma_{\mathrm{HCO_3}}\,[\mathrm{Ca^{2+}}]\,[\mathrm{HCO_3^-}].
$$

Taking $-\log_{10}$ of both sides defines the **calcite saturation pH** ($\mathrm{pH}_s$) in exact thermodynamic form:

$$
\mathrm{pH}_s = (pK_{a2} - pK_{sp}) - \log_{10}[\mathrm{Ca^{2+}}] - \log_{10}[\mathrm{HCO_3^-}] - \log_{10}(\gamma_{\mathrm{Ca}}\,\gamma_{\mathrm{HCO_3}}).
$$

At $25\ ^\circ\mathrm{C}$, $pK_{a2} - pK_{sp} = 10.33 - 8.48 = 1.85$. To evaluate the ion-activity correction in moderate-salinity waters ($I \le 0.1\ \mathrm{M}$, where ionic strength $I = \frac{1}{2}\sum_j c_j z_j^2$), apply the Güntelberg / extended Debye-Hückel approximation $\log_{10}\gamma_z = -A_{\mathrm{DH}} z^2 \frac{\sqrt{I}}{1 + \sqrt{I}}$ with $A_{\mathrm{DH}} = 0.509$ at $25\ ^\circ\mathrm{C}$. Summing squared ion charges $z_{\mathrm{Ca}}^2 + z_{\mathrm{HCO_3}}^2 = 2^2 + (-1)^2 = 5$ gives the activity shift $\Delta_{\mathrm{IS}}$:

$$
\Delta_{\mathrm{IS}} = -\log_{10}(\gamma_{\mathrm{Ca}}\,\gamma_{\mathrm{HCO_3}}) = 5\,A_{\mathrm{DH}}\,\frac{\sqrt{I}}{1 + \sqrt{I}} = 2.545\,\frac{\sqrt{I}}{1 + \sqrt{I}}.
$$

Notice the physical sign of $\Delta_{\mathrm{IS}}$: increasing dissolved inert background salt (ionic strength $I$) lowers individual ion activity coefficients $\gamma_z < 1$ through electrostatic Debye screening, making calcite *slightly more soluble* and raising $\mathrm{pH}_s$ modestly. Putting all terms together defines the **Langelier Saturation Index ($\mathrm{LSI}$)**:

$$
\mathrm{LSI} = \mathrm{pH} - \mathrm{pH}_s = \mathrm{pH} - \left(1.85 - \log_{10}[\mathrm{Ca^{2+}}] - \log_{10}[\mathrm{HCO_3^-}] + 2.545\,\frac{\sqrt{I}}{1 + \sqrt{I}}\right).
$$

Interpretation follows directly from the saturation ratio $\Omega = \{\mathrm{Ca^{2+}}\}\{\mathrm{CO_3^{2-}}\}/K_{sp} = 10^{\mathrm{LSI}}$:
- $\mathrm{LSI} > 0$ ($\Omega > 1$): water is **supersaturated** with respect to calcite and possesses a thermodynamic driving force to precipitate mineral scale.
- $\mathrm{LSI} = 0$ ($\Omega = 1$): water is at thermodynamic calcite equilibrium.
- $\mathrm{LSI} < 0$ ($\Omega < 1$): water is **undersaturated** and can dissolve existing calcite scale (and expose unlined metallic or concrete conduits to aggressive corrosion).

Now trace what happens when this water enters a reverse-osmosis membrane operating at fractional recovery $Y$ with high salt rejection (Module 5). Pure water leaves as permeate, concentrating all rejected ions in the brine stream by the concentration factor $\mathrm{CF} = 1/(1 - Y)$. Both $[\mathrm{Ca^{2+}}]$ and $[\mathrm{HCO_3^-}]$ multiply by $\mathrm{CF}$, while ionic strength $I$ also rises by approximately $\mathrm{CF}$:

$$
\mathrm{pH}_{s,\mathrm{brine}} - \mathrm{pH}_{s,\mathrm{feed}} = -2\log_{10}(\mathrm{CF}) + \left(\Delta_{\mathrm{IS,brine}} - \Delta_{\mathrm{IS,feed}}\right).
$$

Because $-2\log_{10}(\mathrm{CF})$ grows rapidly negative while the ionic-strength shielding term grows much more slowly, $\mathrm{pH}_{s,\mathrm{brine}}$ plunges sharply—often by more than $1.0\ \mathrm{pH}$ unit at $Y = 75\%$ ($\mathrm{CF} = 4.0$). Consequently, feedwater that looks harmless in the raw supply tank can scale the tail-end RO membrane elements rapidly unless engineers dose mineral acid to reduce feed pH, apply ion-exchange softening ahead of the membrane, or dose kinetic crystal-growth antiscalants.

## Fully worked example

Analyze a synthetic groundwater laboratory utility feed at $25\ ^\circ\mathrm{C}$ with measured $\mathrm{pH} = 7.85$, dissolved calcium $C_{\mathrm{Ca}} = 80.16\ \mathrm{mg/L}$, dissolved magnesium $C_{\mathrm{Mg}} = 24.305\ \mathrm{mg/L}$, bicarbonate concentration $[\mathrm{HCO_3^-}] = 3.00\ \mathrm{mmol/L}$ ($3.00 \times 10^{-3}\ \mathrm{M}$, negligible $\mathrm{CO_3^{2-}}$ and $\mathrm{OH^-}$ contribution to alkalinity), and ionic strength $I = 0.010\ \mathrm{M}$.

1. **Molar hardness and hardness partitioning (as $\mathrm{CaCO_3}$):**
   - $[\mathrm{Ca^{2+}}] = 80.16 / 40.08 = 2.000\ \mathrm{mmol/L}$ ($2.00 \times 10^{-3}\ \mathrm{M}$).
   - $[\mathrm{Mg^{2+}}] = 24.305 / 24.305 = 1.000\ \mathrm{mmol/L}$ ($1.00 \times 10^{-3}\ \mathrm{M}$).
   - Total hardness:
     $$
     \mathrm{TH} = (2.000 + 1.000) \times 100.09 = 300.27\ \mathrm{mg/L\ as\ CaCO_3}.
     $$
   - Total alkalinity: $\mathrm{Alk} \approx 3.00\ \mathrm{meq/L} \implies \mathrm{Alk}_{\mathrm{CaCO_3}} = 3.00 \times 50.045 = 150.135\ \mathrm{mg/L\ as\ CaCO_3}$.
   - Partitioning: $\mathrm{CH} = \min(300.27,\,150.14) = 150.14\ \mathrm{mg/L\ as\ CaCO_3}$ and $\mathrm{NCH} = 300.27 - 150.14 = 150.14\ \mathrm{mg/L\ as\ CaCO_3}$ (exactly $50\%$ carbonate hardness and $50\%$ non-carbonate hardness).

2. **Carbonate ionization fractions at $\mathrm{pH} = 7.85$:**
   With $[\mathrm{H}^+] = 10^{-7.85} = 1.4125 \times 10^{-8}\ \mathrm{M}$, $K_{a1} = 4.4668 \times 10^{-7}\ \mathrm{M}$, and $K_{a2} = 4.6774 \times 10^{-11}\ \mathrm{M}$:
   $$
   D = (1.4125 \times 10^{-8})^2 + (4.4668 \times 10^{-7})(1.4125 \times 10^{-8}) + (4.4668 \times 10^{-7})(4.6774 \times 10^{-11}) = 6.530 \times 10^{-15}.
   $$
   Hence $\alpha_0 = 0.0306$ ($3.06\%\ \mathrm{H_2CO_3^*}$), $\alpha_1 = 0.9662$ ($96.62\%\ \mathrm{HCO_3^-}$), and $\alpha_2 = 0.00320$ ($0.32\%\ \mathrm{CO_3^{2-}}$), confirming bicarbonate dominance.

3. **Feedwater saturation pH and Langelier Saturation Index:**
   - $-\log_{10}[\mathrm{Ca^{2+}}] = -\log_{10}(2.00 \times 10^{-3}) = 2.6990$.
   - $-\log_{10}[\mathrm{HCO_3^-}] = -\log_{10}(3.00 \times 10^{-3}) = 2.5229$.
   - Ionic-strength activity correction at $I = 0.010\ \mathrm{M}$ ($\sqrt{I} = 0.100$):
     $$
     \Delta_{\mathrm{IS,feed}} = 2.545 \times \frac{0.100}{1 + 0.100} = 0.2314.
     $$
   - Saturation pH and LSI:
     $$
     \mathrm{pH}_{s,\mathrm{feed}} = 1.85 + 2.6990 + 2.5229 + 0.2314 = 7.303, \qquad \mathrm{LSI}_{\mathrm{feed}} = 7.85 - 7.303 = +0.547.
     $$
   Because $\mathrm{LSI}_{\mathrm{feed}} = +0.547 > 0$ ($\Omega = 10^{0.547} = 3.52$), the feed is moderately supersaturated with calcite even before entering desalination.

4. **Brine scaling escalation at $Y = 75\%$ RO recovery ($\mathrm{CF} = 4.00$):**
   Concentrating $[\mathrm{Ca^{2+}}]$ to $8.00 \times 10^{-3}\ \mathrm{M}$, $[\mathrm{HCO_3^-}]$ to $12.00 \times 10^{-3}\ \mathrm{M}$, and ionic strength to $I = 0.040\ \mathrm{M}$ ($\sqrt{I} = 0.200$, $\Delta_{\mathrm{IS,brine}} = 2.545 \times 0.200/1.200 = 0.4242$) yields
   $$
   \mathrm{pH}_{s,\mathrm{brine}} = 1.85 + 2.0969 + 1.9208 + 0.4242 = 6.292.
   $$
   Even if brine pH remained at $7.85$ (in practice brine pH often rises slightly due to higher alkalinity-to-$\mathrm{CO_2}$ ratio), $\mathrm{LSI}_{\mathrm{brine}} = 7.85 - 6.292 = +1.558$ ($\Omega = 36.1$!), indicating severe calcite scaling risk. Lowering feed pH via acid dosing to $\mathrm{pH} = 6.90$ shifts feed LSI to $-0.403$ (non-scaling) and cuts concentrate LSI from $+1.558$ down to $+0.608$, well within synthetic antiscalant screening bounds.

## Regimes, assumptions, and non-operational scope boundaries

The Debye-Hückel LSI formulation applies accurately to dilute-to-brackish waters ($I \le 0.10\ \mathrm{M}$) at $25\ ^\circ\mathrm{C}$ where calcium carbonate is the sole precipitating solid. Three physical regimes require richer thermodynamic software (such as Pitzer ion-interaction models): (i) **seawater and hypersaline brines** ($I \approx 0.7\ \mathrm{M}$), where specific ion-pairing ($\mathrm{CaSO_4^0}$, $\mathrm{MgCO_3^0}$) alters free calcium and carbonate activities substantially; (ii) **elevated temperatures** in boilers or solar heaters, because calcite exhibits *retrograde solubility* ($pK_{sp}$ rises as temperature rises, lowering $\mathrm{pH}_s$ and worsening scale on hot surfaces); and (iii) **non-carbonate mineral foulants** such as gypsum ($\mathrm{CaSO_4 \cdot 2H_2O}$), barite ($\mathrm{BaSO_4}$), and amorphous silica ($\mathrm{SiO_2}$), which LSI does not measure at all. Finally, $\mathrm{LSI}$ measures *thermodynamic tendency*, not precipitation kinetics or pipe-corrosion rates; negative LSI alone does not predict lead/copper leaching rates without water-specific passivation chemistry. All calculations in this personal hobby and learning open-source STEM module are AI-assisted original synthetic teaching models and confer **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
