# Expression Kinetics, Specific Productivity ($q_p$), and Integrated Viable Cell Density (IVCD)

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or operational wet-lab claims.

## 1. Viable Cell Growth Phases and Specific Rate Normalization

Upstream biomanufacturing begins with quantitatively relating recombinant protein formation to the metabolically active biomass inside a bioreactor. If $X_v(t)$ denotes viable cell density (commonly in $10^6\text{ cells/mL}$, numerically identical to $10^9\text{ cells/L}$) and $P(t)$ denotes extracellular product titer in $\text{g/L}$, the net specific growth rate $\mu(t)$ during exponential expansion with negligible death is:

$$\frac{dX_v}{dt} = \mu\,X_v \implies X_v(t) = X_{v,0}\,e^{\mu t}, \qquad t_d = \frac{\ln(2)}{\mu}.$$

Here $t_d$ is the culture doubling time. Because mammalian host lines (such as CHO-derived production lineages) transition through lag, exponential growth, stationary peak viable cell density, and late-stage decline, instantaneous volumetric productivity $r_P(t) = dP/dt$ varies continuously. Normalizing volumetric rate by viable cell density isolates the cell-specific productivity $q_p(t)$:

$$q_p(t) = \frac{1}{X_v(t)}\frac{dP}{dt}.$$

Using consistent biological units, $1\text{ pg}/(\text{cell}\cdot\text{h}) = 10^{-12}\text{ g}/(\text{cell}\cdot\text{h}) = 10^{-3}\text{ g}/(10^9\text{ cells}\cdot\text{h}) = 1\text{ mg}/(10^9\text{ cells}\cdot\text{h})$. Expressing $X_v$ in $10^6\text{ cells/mL}$ ($10^9\text{ cells/L}$) introduces a clean $10^{-3}$ conversion factor when titer is expressed in $\text{g/L}$.

## 2. Integrated Viable Cell Density (IVCD) and Trapezoidal Integration

In constant-volume batch operation, integrating $dP/dt = q_p(t) X_v(t)$ from $t = 0$ to harvest $t_f$ with approximately constant mean $q_p$ yields:

$$P(t_f) - P(0) = \int_0^{t_f} q_p(t)\,X_v(t)\,dt \approx 10^{-3}\,\bar{q}_p\,\text{IVCD}(t_f),$$

where $\text{IVCD}(t_f) = \int_0^{t_f} X_v(t)\,dt$ has units $10^6\text{ cells}\cdot\text{h/mL}$ (or $10^6\text{ cells}\cdot\text{d/mL}$ when integrated in days). When discrete offline samples $(t_k, X_{v,k})$ are collected at sampling intervals $\Delta t_k = t_k - t_{k-1}$, numerical quadrature via the composite trapezoidal rule provides an unbiased piecewise-linear estimate:

$$\text{IVCD} \approx \sum_{k=1}^{m} \frac{X_{v,k-1} + X_{v,k}}{2}\,(t_k - t_{k-1}).$$

Notice a fundamental bioprocess insight: even after net cell division ceases ($\mu \approx 0$ in stationary phase), viable cells remain active secretors, so $\text{IVCD}$ continues to climb linearly with $X_{v,\max}\Delta t$. Extending stationary longevity often contributes more than half of final harvest titer.

## 3. Specific Substrate Uptake and Metabolic Stoichiometry

Analogously, specific substrate consumption $q_S$ (e.g., glucose or glutamine) and apparent product-on-substrate yield $Y_{P/S}$ link carbon/energy supply to synthesis:

$$q_S = \frac{10^3\,\Delta S}{\text{IVCD}}, \qquad Y_{P/S} = \frac{\Delta P}{\Delta S} = \frac{q_p}{q_S}.$$

During high-glycolytic growth, cells excrete lactate, lowering $Y_{P/S}$; during late stationary culture, many engineered lines undergo a metabolic shift toward lactate consumption, stabilizing pH and boosting carbon conversion efficiency.

## 4. Worked Example: Synthetic Batch Trajectory

Consider a synthetic constant-volume batch run sampled every $24\text{ h}$ over $96\text{ h}$ with viable cell densities $X_v = [0.60, 2.40, 7.20, 14.40, 12.60]\times 10^6\text{ cells/mL}$ and mean specific productivity $\bar{q}_p = 1.10\text{ pg}/(\text{cell}\cdot\text{h})$ starting from $P(0) = 0$:

1. **Exponential doubling check ($0\text{ to }24\text{ h}$):** $\mu = \frac{\ln(2.40/0.60)}{24} = \frac{\ln(4)}{24} = 0.05776\text{ h}^{-1}$, corresponding to $t_d = \frac{\ln(2)}{0.05776} = 12.00\text{ h}$.
2. **Trapezoidal IVCD:**
   $$\text{IVCD} = 24\left(\frac{0.60+2.40}{2} + \frac{2.40+7.20}{2} + \frac{7.20+14.40}{2} + \frac{14.40+12.60}{2}\right) = 24(1.50 + 4.80 + 10.80 + 13.50) = 734.4\times 10^6\text{ cells}\cdot\text{h/mL}.$$
3. **Final product titer:** $\Delta P = 10^{-3} \times 1.10 \times 734.4 = 0.8078\text{ g/L}$.
4. **Specific glucose uptake:** If $\Delta S = 11.0\text{ g/L}$ glucose is consumed, $q_S = \frac{10^3 \times 11.0}{734.4} = 14.98\text{ pg}/(\text{cell}\cdot\text{h})$ and $Y_{P/S} = 0.8078/11.0 = 0.07344\text{ g/g}$.

## 5. Model Assumptions and Scope Boundaries

Trapezoidal IVCD assumes negligible sample-removal volume distortion and constant mean $q_p$ across phases; in reality, cell-specific productivity can vary with temperature shifts, osmolality, and nutrient depletion. All cell-line trajectories and productivity figures here are synthetic pedagogical models, with no clinical efficacy, wet-lab inoculation protocols, or regulatory approval claims.
