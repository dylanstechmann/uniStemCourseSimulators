# Cyclic Adsorption: PSA/TSA Cycles, Cyclic Steady State, Purge/Repressurization Balances & Working-Capacity Recovery

## Learning aims

Fixed-bed breakthrough analysis in Module 11 treats a single adsorption step running until the mass-transfer zone exits the bed. Real adsorptive gas and solvent-purification units rarely throw the spent bed away: they switch valves, depressurize, sweep with a purge gas, and repressurize for the next cycle. This module develops the cyclic mass and mole balances for **pressure-swing adsorption (PSA)** and **temperature-swing adsorption (TSA)** teaching models, defines **cyclic steady state (CSS)** and **working capacity** as distinct from equilibrium capacity, quantifies the purge and repressurization gas inventories that reduce net product recovery, and illustrates why working capacity and product recovery trade off against purge ratio, pressure ratio, and cycle time. All numerical examples use benign synthetic surrogate mixtures and synthetic teaching parameters only.

## Cyclic adsorption architecture and the cyclic steady state

A cyclic adsorber alternates between at least two half-cycles: an adsorption (feed) step during which the target solute loads onto the adsorbent while a purified stream leaves, and a regeneration step during which the loaded bed is returned close to its starting state. In a PSA cycle the swing is driven by pressure: feed enters at high pressure $p_H$, then the bed is depressurized (blowdown) to $p_L$, purged at low pressure, and repressurized with part of the purified product. In a TSA cycle the swing is driven by temperature: adsorption occurs near ambient temperature while regeneration uses a heated purge or internal heating step, followed by cooling back to the feed temperature. Vacuum-swing and pressure-temperature hybrid cycles are bounded variants of the same bookkeeping.

The central conceptual distinction is between **equilibrium capacity** and **working capacity**. Let $q_F$ be the adsorbate loading on the solid at the end of the adsorption step, evaluated at the feed partial pressure $p_F$ and adsorption temperature $T_{\mathrm{ads}}$, and let $q_P$ be the residual loading after the regeneration step at purge partial pressure $p_P$ and regeneration temperature $T_{\mathrm{reg}}$. A cycle that never completely regenerates the solid cannot reuse the entire equilibrium capacity, so the useful cyclic uptake is the difference

$$
q_{\mathrm{wc}} = q_F - q_P \qquad \left(\mathrm{mol\ adsorbate/kg\ solid}\right).
$$

For a Langmuir teaching isotherm $q(p,T) = q_m K(T) p / [1 + K(T) p]$, the working capacity is therefore

$$
q_{\mathrm{wc}} = q_m \left[\frac{K_F p_F}{1 + K_F p_F} - \frac{K_P p_P}{1 + K_P p_P}\right],
$$

where $K_F$ and $K_P$ are the Langmuir constants at the two operating states. Increasing the pressure ratio $p_H/p_L$ in PSA or the temperature ratio in TSA widens the gap between $q_F$ and $q_P$, but it also changes valve work, purge demand, and cycle duration.

### Cyclic steady state

At **cyclic steady state (CSS)** the complete state of the adsorbent, the gas holdup in the bed voids, and the wall temperature repeat exactly from the start of one cycle to the start of the next. If $n_{\mathrm{void},H}$ is the molar gas inventory in the bed free volume at the end of feed and $n_{\mathrm{void},L}$ is the inventory at the end of low-pressure purge, CSS requires that the cycle-to-cycle inventory change vanish. For an isothermal ideal-gas void volume $V_{\mathrm{void}}$,

$$
n_{\mathrm{void},H} = \frac{p_H V_{\mathrm{void}}}{R_g T}, \qquad n_{\mathrm{void},L} = \frac{p_L V_{\mathrm{void}}}{R_g T}, \qquad \Delta n_{\mathrm{rep}} = \frac{(p_H - p_L) V_{\mathrm{void}}}{R_g T}.
$$

The quantity $\Delta n_{\mathrm{rep}}$ is the external gas that must be supplied during repressurization to refill the void space from $p_L$ to $p_H$. During blowdown, an equal number of gas moles leaves with the waste stream (neglecting adsorbate desorption into that small void inventory for a first balance). In TSA cycles the corresponding term is the sensible heat retained by the vessel and solid matrix; a short heating or cooling step can leave the bed at the wrong temperature and break CSS even when the loading balance closes.

## Derivation: working-capacity sizing, purge balance, and product recovery

### 1. Adsorbent inventory and feed-step duration

Let $m_{\mathrm{ads}}$ be the total mass of adsorbent in the bed. The moles of adsorbate captured per cycle at CSS are

$$
n_{\mathrm{cap}} = m_{\mathrm{ads}}\, q_{\mathrm{wc}}.
$$

If the feed molar flow is $F_F$ with adsorbate mole fraction $y_F$, the adsorbate entering per unit time is $F_F y_F$. When the feed step captures $n_{\mathrm{cap}}$ moles and the cycle time booked to adsorption is $t_{\mathrm{ads}}$, the exact cyclic mole balance on the adsorbate is

$$
F_F\, y_F\, t_{\mathrm{ads}} = n_{\mathrm{cap}} + n_{\mathrm{prod}}\, y_P,
$$

where $n_{\mathrm{prod}}$ is the total purified product stream collected during the adsorption step and $y_P$ is its residual adsorbate mole fraction. The second term is the adsorbate slip that limits removal efficiency. In many dilute-purification teaching examples $n_{\mathrm{prod}} y_P$ is small compared with $n_{\mathrm{cap}}$, so the approximate sizing expression $t_{\mathrm{ads}} \approx n_{\mathrm{cap}}/(F_F y_F)$ is used; the worked example below keeps the full balance so that closure is exact.

### 2. Overall component balance and product recovery

Consider a binary benign surrogate mixture of adsorbate $A$ and carrier $B$ over one complete CSS cycle. The feed stream is $n_F$ with adsorbate fraction $y_F$. The net purified product stream is $n_P$ with adsorbate fraction $y_P$, and the combined blowdown, purge, and evacuation waste stream is $n_W$ with adsorbate fraction $y_W$. Total and component balances require

$$
n_F = n_P + n_W, \qquad n_F y_F = n_P y_P + n_W y_W, \qquad n_F(1-y_F) = n_P(1-y_P) + n_W(1-y_W).
$$

Only two of these three equations are independent because the mole fractions sum to one. Carrier-gas product recovery and product purity are then

$$
S_B = \frac{n_P(1-y_P)}{n_F(1-y_F)}, \qquad \mathrm{purity}_B = 1 - y_P,
$$

and the adsorbate-removal fraction from the product is $1 - n_P y_P/(n_F y_F) = n_W y_W/(n_F y_F)$. Notice that the adsorbate captured by the bed, $n_F y_F - n_P y_P$, must equal the net change in bed loading over a cycle at CSS, which is precisely $m_{\mathrm{ads}} q_{\mathrm{wc}}$. If the measured stream closure gives a different answer, either the cycle is not at CSS, the void inventory changed net over the cycle, or a leak or valve bypass is present.

### 3. Purge-to-feed ratio and repressurization penalty

Suppose a portion of the purified carrier gas is diverted as purge gas with mole flow $n_{\mathrm{purge}}$ per cycle. The **purge-to-feed ratio** is

$$
\gamma_{\mathrm{purge}} = \frac{n_{\mathrm{purge}}}{n_F}.
$$

Purge gas sweeps desorbed adsorbate out of the bed at low pressure (PSA) or elevated temperature (TSA), so it enters the waste stream and is not delivered as net product. Raising $\gamma_{\mathrm{purge}}$ lowers the residual loading $q_P$, which increases working capacity $q_{\mathrm{wc}}$ and reduces required adsorbent mass for a fixed feed, but it also lowers net product recovery because more carrier is lost to the waste stream. This is the cyclic-adsorption analogue of the reflux-versus-product trade-off in distillation: the optimum purge ratio occurs where the marginal reduction in bed size no longer pays for the lost product and recompression work.

Repressurization gas is a separate inventory penalty. In a PSA teaching model, $\Delta n_{\mathrm{rep}}$ moles of product-quality gas are needed per cycle to refill the void volume from $p_L$ to $p_H$. The fractional repressurization loss relative to the purified product stream is $\Delta n_{\mathrm{rep}}/n_P$. Keeping the void volume small by using shallow beds or small void fraction reduces this penalty, but shallow beds amplify mass-transfer-zone breakthrough losses and increase valve switching frequency.

### 4. TSA contrast and cycle scheduling

In TSA, the working capacity gain comes from a temperature-dependent adsorption constant $K(T)$. For exothermic adsorption, raising temperature lowers $K$ and therefore lowers $q_P$, but the time required to heat and cool the bed with a solid heat capacity $C_{p,s}$ and heat-transfer coefficient limits cycle speed. A representative TSA working capacity uses the same Langmuir difference evaluated at $T_{\mathrm{ads}}$ and $T_{\mathrm{reg}}$. The cycle-average adsorbate capture rate per unit adsorbent mass is

$$
\bar{r}_A = \frac{q_{\mathrm{wc}}}{t_{\mathrm{ads}} + t_{\mathrm{blow}} + t_{\mathrm{purge}} + t_{\mathrm{rep}}},
$$

which makes clear why a large working capacity in a very slow TSA cycle can deliver lower productivity than a moderate PSA working capacity in a fast cycle.

## Fully worked example

A synthetic PSA unit separates a benign surrogate gas mixture in a 25.0 kg adsorbent bed. The adsorption step loads the solid to $q_F = 2.40\ \mathrm{mol/kg}$ and regeneration leaves $q_P = 0.400\ \mathrm{mol/kg}$. Feed enters at $F_F = 0.0500\ \mathrm{mol/s}$ with adsorbate mole fraction $y_F = 0.110$, and each adsorption step processes $n_F = 500.0\ \mathrm{mol}$ of feed over $t_{\mathrm{ads}} = 10{,}000\ \mathrm{s}$.

1. **Working capacity and adsorbate captured per cycle:**
   $$
   q_{\mathrm{wc}} = q_F - q_P = 2.40 - 0.400 = 2.00\ \mathrm{mol/kg},
   $$
   $$
   n_{\mathrm{cap}} = m_{\mathrm{ads}} q_{\mathrm{wc}} = 25.0 \times 2.00 = 50.0\ \mathrm{mol\ per\ cycle}.
   $$
   Feed contains $n_F y_F = 500.0 \times 0.110 = 55.0\ \mathrm{mol}$ of adsorbate, so the target capture corresponds to $50.0/55.0 = 90.91\%$ removal if the product carries the remaining $5.0\ \mathrm{mol}$.

2. **Cyclic mass-balance closure:** Take the net purified product stream as $n_P = 430.0\ \mathrm{mol}$ with adsorbate fraction $y_P = 5.0/430.0 = 0.01163$. Then the product carries $5.0\ \mathrm{mol}$ of adsorbate and $425.0\ \mathrm{mol}$ of carrier. The waste stream contains the rest:
   $$
   n_W = 500.0 - 430.0 = 70.0\ \mathrm{mol},
   $$
   $$
   y_W = \frac{55.0 - 5.0}{70.0} = \frac{50.0}{70.0} = 0.7143.
   $$
   Check the carrier balance: $430.0 \times (1 - 5.0/430.0) = 425.0\ \mathrm{mol}$ of carrier in product, and $70.0 \times (1 - 0.7143) = 20.0\ \mathrm{mol}$ in waste; $425.0 + 20.0 = 445.0\ \mathrm{mol}$ equals the feed carrier $500.0 \times 0.890 = 445.0\ \mathrm{mol}$. The captured $50.0\ \mathrm{mol}$ matches the working capacity exactly, so the bed and streams close at CSS.

3. **Product recovery, purity, and purge ratio:** With $20.0\ \mathrm{mol}$ of carrier supplied as purge gas per cycle,
   $$
   S_B = \frac{425.0}{445.0} = 0.9551 \quad (95.51\%),
   $$
   $$
   \mathrm{purity}_B = \frac{425.0}{430.0} = 0.9884 \quad (98.84\%),
   $$
   $$
   \gamma_{\mathrm{purge}} = \frac{20.0}{500.0} = 0.0400 \quad (4.00\%).
   $$
   Raising the purge ratio would lower $q_P$ and shrink the required bed, but it would also divert more carrier into the $70.0\ \mathrm{mol}$ waste stream and lower $S_B$.

4. **Void-gas blowdown and repressurization:** The bed free volume is $V_{\mathrm{void}} = 0.0500\ \mathrm{m^3}$ at $T = 300.0\ \mathrm{K}$ with $R_g = 8.3145\ \mathrm{J/(mol\cdot K)}$, swinging between $p_H = 120.0\ \mathrm{kPa}$ and $p_L = 15.0\ \mathrm{kPa}$. The ideal-gas inventories are
   $$
   n_{\mathrm{void},H} = \frac{120000 \times 0.0500}{8.3145 \times 300.0} = 2.405\ \mathrm{mol},
   $$
   $$
   n_{\mathrm{void},L} = \frac{15000 \times 0.0500}{8.3145 \times 300.0} = 0.3007\ \mathrm{mol},
   $$
   $$
   \Delta n_{\mathrm{rep}} = 2.405 - 0.3007 = 2.105\ \mathrm{mol\ per\ cycle}.
   $$
   This repressurization gas is only $2.105/430.0 = 0.490\%$ of the purified product stream, and the blowdown gas leaving the bed is the same $2.105\ \mathrm{mol}$ per cycle. Adding a $120\ \mathrm{s}$ blowdown, $480\ \mathrm{s}$ purge, and $120\ \mathrm{s}$ repressurization to the $10{,}000\ \mathrm{s}$ adsorption step gives a $10{,}720\ \mathrm{s}$ total cycle and a cycle-average adsorbate capture rate of $50.0/(25.0 \times 10720) = 0.0001866\ \mathrm{mol/(kg\cdot s)}$.

## Regimes, assumptions, and non-operational scope boundaries

The algebra above assumes ideal gas behavior in the void volume, isothermal PSA operation, complete valve switching without leakage, and a single lumped adsorbent loading that follows an equilibrium isotherm at the end of each step. Real cyclic adsorbers exhibit axial loading gradients, heat release during adsorption, incomplete purge sweep, valve dead volumes, and slow diffusion into deep pores; a single uniform loading state is an instructional simplification rather than a design model. In TSA, heat transfer, wall thermal inertia, and condensable purge gas behavior add further lag that can prevent CSS within short cycles. Multi-component mixtures introduce competitive adsorption and roll-up, so binary component balances must be replaced by multicomponent equilibrium and rate models.

This personal hobby and learning open-source STEM module uses strictly benign synthetic surrogate species and synthetic parameters (`synthetic-original`, `unreviewed`, `formative-only`). It contains no hazardous, energetic, toxic, or regulated chemical synthesis procedures and provides no real-plant operating recipe, pressure-vessel ASME approval, relief-valve or rupture-disk sizing, Process Safety Management clearance, Professional Engineer stamp, academic credit, or HR credentialing.
