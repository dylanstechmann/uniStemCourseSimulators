# Site Grading, Cut-Fill Earthwork Balancing, and Stormwater Runoff

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no municipal grading-permit or FEMA floodplain approval.

## 1. Cut-Fill Earthwork Accounting Across Soil States

Excavation and embankment mass-balance calculations must distinguish three volumetric soil states: undisturbed in-situ **bank** volume ($V_{\text{bank}}$), disturbed excavated **loose** volume ($V_{\text{loose}}$), and engineered **compacted** fill ($V_{\text{comp}}$). Because heavy compaction densifies disturbed earthwork below its natural bank void ratio, bank-to-compacted shrinkage factor $s_{\text{shrink}} = V_{\text{comp}} / V_{\text{bank}}$ is typically $0.85$–$0.95$. When comparing total cut against structural pad fill demand, both quantities must share a common volume basis:

$$V_{\text{comp,avail}} = s_{\text{shrink}}\,V_{\text{bank,cut}}, \qquad V_{\text{bank,req}} = \frac{V_{\text{comp,fill}}}{s_{\text{shrink}}}.$$

If available compacted cut falls short of compacted fill demand, the site incurs a borrow import deficit; excess compacted cut represents spoil waste haul-off.

## 2. Composite Rational Peak Runoff

For small engineered catchments (typically $< 80\text{ ha}$) with rapid overland sheet flow, the Rational equation relates peak stormwater discharge $Q_p$ to composite runoff coefficient $C_{\text{comp}}$, design rainfall intensity $i$ at storm duration equal to catchment time of concentration $t_c$, and total drainage area $A$:

$$C_{\text{comp}} = \frac{\sum_{j} C_j A_j}{\sum_{j} A_j}, \qquad Q_p = \frac{C_{\text{comp}}\,i_{\text{mm/h}}\,A_{\text{ha}}}{360}\quad [\text{m}^3/\text{s}].$$

The exact denominator $360$ arises directly from SI unit conversion: $(10^{-3}\text{ m/mm} \times 10^4\text{ m}^2/\text{ha}) / (3600\text{ s/h}) = 1/360$. Selecting rainfall duration $t_d = t_c$ maximizes peak discharge because the entire catchment contributes simultaneously at the highest sustainable intensity $i(t_c)$.

## 3. SCS Curve Number Runoff Volume

Whereas the Rational method estimates peak discharge rate $Q_p$, the Soil Conservation Service (SCS / NRCS) Curve Number method computes cumulative direct storm runoff depth $Q_d$ and runoff volume $V_r$ from 24-hour rainfall depth $P$ and land-cover/soil hydrologic index $\text{CN} \in (0, 100]$. In millimeter units:

$$S = \frac{25{,}400}{\text{CN}} - 254\text{ [mm]}, \qquad I_a = 0.2\,S, \qquad Q_d = \begin{cases} 0, & P \le I_a, \\[4pt] \dfrac{(P - I_a)^2}{P - I_a + S}, & P > I_a, \end{cases} \qquad V_r = \frac{Q_d}{1000}\,A_{\text{m}^2}.$$

Raising $\text{CN}$ toward $100$ (completely impervious pavement) drives potential maximum retention $S \to 0$ and initial abstraction $I_a \to 0$, converting $100\%$ of rainfall $P$ into direct runoff $Q_d \to P$.

## 4. Worked Example: Site Pad Grading, Rational Peak, and SCS Volume

1. **Grading borrow:** Constructing a $18{,}000\text{ m}^3$ compacted structural pad with $s_{\text{shrink}} = 0.90$ requires $V_{\text{bank}} = 18{,}000 / 0.90 = 20{,}000\text{ m}^3$ of bank excavation.
2. **Rational peak:** A $4.50\text{ ha}$ site containing $1.40\text{ ha}$ pavement ($C = 0.85$), $2.20\text{ ha}$ turf ($C = 0.35$), and $0.90\text{ ha}$ gravel ($C = 0.65$) has $\sum C_j A_j = 1.190 + 0.770 + 0.585 = 2.545\text{ ha}$. Under $i = 90.0\text{ mm/h}$, $Q_p = 2.545(90.0)/360 = 0.6363\text{ m}^3/\text{s}$.
3. **SCS runoff volume:** With $\text{CN} = 80.0$ and $P = 110.0\text{ mm}$, $S = 25{,}400/80 - 254 = 63.50\text{ mm}$, $I_a = 12.70\text{ mm}$, $Q_d = (110.0 - 12.70)^2 / (110.0 - 12.70 + 63.50) = 58.85\text{ mm}$, and $V_r = 0.05885 \times 45{,}000 = 2648.3\text{ m}^3$.

## 5. Model Assumptions and Scope Boundaries

Rational hydrology assumes spatially uniform rainfall over $t_c$ and negligible floodplain storage, while SCS $\text{CN}$ abstracts antecedent moisture into $I_a = 0.2 S$. All site figures are synthetic teaching scenarios with no municipal permit or floodplain certification authority.
