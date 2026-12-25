# Granular-Media Filtration: Carman-Kozeny Clean-Bed Headloss, Cake Buildup & Backwash Balance

## Learning aims

Even a well-designed clarifier leaves residual fine turbidity ($1\text{ to }5\ \mathrm{NTU}$), fragile micro-flocs, and microbial cysts suspended in its overflow. Deep-bed granular-media filtration—passing clarified water downward through a packed bed of graded silica sand or dual-media anthracite-over-sand—polishes turbidity below $0.3\ \mathrm{NTU}$ to protect downstream UV-C disinfection and reverse-osmosis membranes from rapid particulate fouling. Unlike surface sieving screens, rapid granular filters capture particles far smaller than the intergranular pore throats via deep-bed interception, sedimentation, and Brownian diffusion onto collector grains. As trapped solids accumulate inside the pore network, bed porosity shrinks and hydraulic headloss climbs until either terminal headloss or turbidity breakthrough terminates the filter run, triggering an upward hydraulic **backwash** that fluidizes the grains and flushes accumulated deposits. This module derives the Carman-Kozeny clean-bed headloss equation, minimum fluidization headloss and bed expansion during backwash, filter-run cake buildup bounds, and net water production efficiency.

## Packed-bed hydraulics and deep-bed filtration physics

A granular filter bed of cross-sectional plan area $A_{\mathrm{bed}}$ ($\mathrm{m^2}$) and static depth $L$ ($\mathrm{m}$) is packed with grains of characteristic diameter $d_g$ ($\mathrm{m}$), shape factor (sphericity) $\psi \in (0, 1]$ (where $\psi = 1$ for perfect spheres and $\psi \approx 0.75\text{ to }0.85$ for angular filter sand), and clean-bed void fraction (porosity) $\varepsilon = V_{\mathrm{void}} / V_{\mathrm{bed}}$ (typically $0.40\text{ to }0.45$ for uniform sand). Engineers characterize throughput by the **superficial (approach) filtration velocity** (also called hydraulic loading rate):

$$
v_f = \frac{Q}{A_{\mathrm{bed}}}.
$$

Because water actually flows only through the open pore fraction $\varepsilon$, the average interstitial pore velocity is higher: $v_{\mathrm{pore}} = v_f / \varepsilon$. Rapid sand filters commonly operate at $v_f = 5\text{ to }15\ \mathrm{m/h}$ ($1.4\text{ to }4.2\ \mathrm{mm/s}$), maintaining low bed Reynolds numbers

$$
Re_{\mathrm{bed}} = \frac{\rho_w\,v_f\,d_g}{\mu\,(1 - \varepsilon)} < 10
$$

so viscous laminar shear dominates flow through the tortuous micro-channels. As depth filtration captures suspended solids across run time $t$, specific deposit $\sigma$ (volume of deposited solids per unit bulk bed volume) decreases local porosity to $\varepsilon(t) = \varepsilon_0 - \sigma$, causing headloss to climb sharply because clean-bed headloss depends steeply on $(1 - \varepsilon)^2 / \varepsilon^3$.

## Derivation: Carman-Kozeny clean-bed headloss, fluidization, expansion, and backwash balance

### 1. Carman-Kozeny clean-bed headloss equation

Model the tortuous void network inside a packed bed as a bundle of irregular laminar conduits having hydraulic radius $R_h = \frac{\text{void volume}}{\text{wetted grain surface area}}$. For a bed of bulk volume $V_{\mathrm{bed}}$, void volume is $\varepsilon V_{\mathrm{bed}}$ and solid grain volume is $(1 - \varepsilon) V_{\mathrm{bed}}$. Let $a_v$ ($\mathrm{m^{-1}}$) denote the specific surface area per unit solid grain volume; for spheres of diameter $d_g$, $a_v = (\pi d_g^2)/(\frac{\pi}{6} d_g^3) = 6/d_g$, and for irregular grains of sphericity $\psi$, $a_v = 6 / (\psi d_g)$. Therefore total grain surface area is $(1 - \varepsilon) a_v V_{\mathrm{bed}}$, giving hydraulic radius

$$
R_h = \frac{\varepsilon}{(1 - \varepsilon)\,a_v} = \frac{\varepsilon\,\psi\,d_g}{6\,(1 - \varepsilon)}.
$$

In laminar flow through non-circular tortuous channels of effective length $L_e = \tau_t L$ and interstitial velocity $v_{\mathrm{pore}} = v_f / \varepsilon$, the Hagen-Poiseuille pressure gradient scales as $\Delta P / L = k_K\,\mu\,v_{\mathrm{pore}} / R_h^2$, where the empirical Kozeny constant $k_K \approx 5.0$ absorbs both channel geometry and tortuosity ($\tau_t^2$). Substituting $v_{\mathrm{pore}} = v_f/\varepsilon$ and $R_h = \frac{\varepsilon \psi d_g}{6(1-\varepsilon)}$ yields $36 \times 5.0 = 180$ in the numerator, and dividing $\Delta P$ by $\rho_w g$ gives the **Carman-Kozeny clean-bed headloss** $h_{L,0}$ (in meters of water column):

$$
h_{L,0} = \frac{\Delta P}{\rho_w\,g} = \frac{180\,\mu\,(1 - \varepsilon)^2\,L\,v_f}{\rho_w\,g\,\varepsilon^3\,(\psi\,d_g)^2}.
$$

(Note: the full Ergun equation writes $150$ in the laminar viscous term plus an inertial kinetic term $1.75\,\frac{1-\varepsilon}{\varepsilon^3}\frac{L v_f^2}{g \psi d_g}$ for higher $Re_{\mathrm{bed}} > 10$; classical civil-engineering rapid-sand filtration texts retain Carman-Kozeny's $k_{\mathrm{CK}} = 180$ in the laminar clean-bed regime.) Examine the extreme geometric sensitivity of $h_{L,0}$: cutting grain diameter $d_g$ in half quadruples headloss ($4\times$), and reducing porosity $\varepsilon$ by just $10\%$ relative (from $0.42$ to $0.378$) inflates $(1-\varepsilon)^2 / \varepsilon^3$ from $4.54$ to $7.16$—a **$+58\%$ headloss jump**! That steep porosity exponent drives rapid terminal headloss buildup as captured flocs clog the upper $5\text{ to }10\ \mathrm{cm}$ of fine sand.

### 2. Minimum fluidization headloss and backwash bed expansion

When terminal headloss (typically $2.0\text{ to }2.5\ \mathrm{m}$ of water) or turbidity breakthrough is reached, filtration stops and clean treated water is pumped **upward** through the underdrain at backwash velocity $v_{\mathrm{bw}}$ ($30\text{ to }50\ \mathrm{m/h}$). Fluidization begins at the exact moment upward hydraulic drag balances the submerged buoyant weight of the entire granular bed per unit plan area:

$$
\Delta P_{\mathrm{mf}} = (\rho_s - \rho_w)\,g\,(1 - \varepsilon)\,L \implies h_{L,\mathrm{mf}} = \frac{\Delta P_{\mathrm{mf}}}{\rho_w\,g} = L\,(1 - \varepsilon)\,\frac{\rho_s - \rho_w}{\rho_w}.
$$

Look closely at that formula: minimum fluidization headloss $h_{L,\mathrm{mf}}$ is **completely independent of grain size $d_g$, viscosity $\mu$, and backwash flow rate** once fluidized! Beyond incipient fluidization, raising $v_{\mathrm{bw}}$ lifts the grains farther apart, increasing expanded porosity from $\varepsilon$ to $\varepsilon_e$ while headloss stays locked at $h_{L,\mathrm{mf}}$. Conservation of solid grain volume inside the filter box ($(1 - \varepsilon) L = (1 - \varepsilon_e) L_e$) gives the **expanded bed height** $L_e$:

$$
L_e = L\,\frac{1 - \varepsilon}{1 - \varepsilon_e}, \qquad \text{Percent Expansion} = 100\,\frac{L_e - L}{L} = 100\,\frac{\varepsilon_e - \varepsilon}{1 - \varepsilon_e}.
$$

Designers must set washwater troughs safely above $L_e$ (typically $25\%$ to $40\%$ expansion) so fluidized filter media are never washed out of the cell!

### 3. Filter cycle backwash water balance and net production efficiency

Every filter run produces gross filtrate volume per unit bed area $V_{\mathrm{gross}}'' = v_f t_{\mathrm{run}}$ over active run duration $t_{\mathrm{run}}$, then consumes treated water $V_{\mathrm{bw}}'' = v_{\mathrm{bw}} t_{\mathrm{bw}}$ during backwash duration $t_{\mathrm{bw}}$ (typically $10\text{ to }15\ \mathrm{min}$). The **backwash water fraction** $f_{\mathrm{bw}}$ and **net cycle water production efficiency** $\eta_{\mathrm{net}}$ are

$$
f_{\mathrm{bw}} = \frac{v_{\mathrm{bw}}\,t_{\mathrm{bw}}}{v_f\,t_{\mathrm{run}}}, \qquad \eta_{\mathrm{net}} = 1 - f_{\mathrm{bw}}, \qquad Q_{\mathrm{net}} = A_{\mathrm{bed}}\,\frac{v_f\,t_{\mathrm{run}} - v_{\mathrm{bw}}\,t_{\mathrm{bw}}}{t_{\mathrm{run}} + t_{\mathrm{bw}}}.
$$

Well-run rapid granular filters keep $f_{\mathrm{bw}} \le 5\%$ (net yield $\ge 95\%$); if poor upstream coagulation (Modules 2–3) sends high solids onto the filter and collapses $t_{\mathrm{run}}$ from $24\ \mathrm{h}$ down to $4\ \mathrm{h}$, backwash fraction explodes to $25\%$, crippling closed-loop water recovery!

## Fully worked example

Evaluate a synthetic rapid silica-sand granular filter cell ($A_{\mathrm{bed}} = 16.0\ \mathrm{m^2}$, static sand depth $L = 0.75\ \mathrm{m}$, grain diameter $d_g = 0.60\ \mathrm{mm} = 6.00 \times 10^{-4}\ \mathrm{m}$, sphericity $\psi = 0.85$, clean porosity $\varepsilon = 0.42$, quartz grain density $\rho_s = 2650\ \mathrm{kg/m^3}$) treating $20\ ^\circ\mathrm{C}$ water ($\rho_w = 998\ \mathrm{kg/m^3}$, $\mu = 0.00100\ \mathrm{Pa\cdot s}$) at superficial filtration rate $v_f = 9.00\ \mathrm{m/h} = 0.00250\ \mathrm{m/s}$ ($Q = 144.0\ \mathrm{m^3/h}$).

1. **Bed Reynolds number verification:**
   $$
   Re_{\mathrm{bed}} = \frac{998 \times 0.00250 \times 6.00 \times 10^{-4}}{0.00100 \times (1 - 0.42)} = \frac{1.497 \times 10^{-3}}{5.80 \times 10^{-4}} = 2.58 < 10 \quad (\text{laminar Carman-Kozeny valid!}).
   $$

2. **Carman-Kozeny clean-bed headloss ($h_{L,0}$):**
   - Effective shaped grain diameter: $\psi d_g = 0.85 \times 6.00 \times 10^{-4} = 5.10 \times 10^{-4}\ \mathrm{m}$, so $(\psi d_g)^2 = 2.601 \times 10^{-7}\ \mathrm{m^2}$.
   - Porosity factor: $(1 - 0.42)^2 / 0.42^3 = 0.3364 / 0.074088 = 4.5405$.
   - Substituting into Carman-Kozeny:
     $$
     h_{L,0} = \frac{180 \times 0.00100 \times (0.58)^2 \times 0.75 \times 0.00250}{998 \times 9.81 \times (0.42)^3 \times (5.10 \times 10^{-4})^2} = \frac{1.13535 \times 10^{-4}}{1.8866 \times 10^{-4}} = 0.6018\ \mathrm{m}.
     $$
   If accumulated floc deposit reduces effective porosity across the bed from $0.42$ to $0.36$ at constant flow, $(1 - 0.36)^2 / 0.36^3 = 8.779$, driving headloss up by $8.779 / 4.5405 = 1.934\times$ to $1.164\ \mathrm{m}$—and localized top-layer clogging reaches the $2.20\ \mathrm{m}$ terminal trigger well before bulk porosity drops uniformly.

3. **Minimum fluidization headloss and expanded backwash height:**
   - Fluidization headloss:
     $$
     h_{L,\mathrm{mf}} = 0.75 \times (1 - 0.42) \times \frac{2650 - 998}{998} = 0.435 \times 1.6553 = 0.7201\ \mathrm{m}.
     $$
   - Expanding the bed during backwash to target fluidized porosity $\varepsilon_e = 0.58$ yields expanded height
     $$
     L_e = 0.75 \times \frac{1 - 0.42}{1 - 0.58} = 0.75 \times \frac{0.58}{0.42} = 1.0357\ \mathrm{m} \quad (+38.1\%\ \text{expansion}).
     $$

4. **Backwash water fraction and net daily production:**
   Operating for $t_{\mathrm{run}} = 24.0\ \mathrm{h}$ at $v_f = 9.00\ \mathrm{m/h}$ followed by a $t_{\mathrm{bw}} = 15.0\ \mathrm{min}$ ($0.250\ \mathrm{h}$) backwash at $v_{\mathrm{bw}} = 36.0\ \mathrm{m/h}$ gives
   $$
   f_{\mathrm{bw}} = \frac{36.0 \times 0.250}{9.00 \times 24.0} = \frac{9.00}{216.0} = 0.04167 \quad (4.17\%), \qquad \eta_{\mathrm{net}} = 95.83\%.
   $$
   Gross filtrate per cycle is $16.0 \times 216.0 = 3456\ \mathrm{m^3}$, backwash consumes $144.0\ \mathrm{m^3}$, and net time-averaged output over the $24.25\ \mathrm{h}$ cycle is $Q_{\mathrm{net}} = (3456 - 144) / 24.25 = 136.58\ \mathrm{m^3/h}$.

## Regimes, assumptions, and non-operational scope boundaries

The clean-bed Carman-Kozeny model assumes uniform grain size, constant isotropic porosity, and laminar pore flow ($Re_{\mathrm{bed}} < 10$). Real dual-media filters (coarse low-density anthracite coal layered above finer, denser silica sand) intentionally stratify grain sizes from coarse-to-fine in the direction of flow so deeper layers share solids storage, preventing premature surface crusting; summing clean-bed headloss across discrete sieve-size strata ($\sum \Delta h_{L,j}$) captures stratified beds accurately. Furthermore, air-binding (dissolved gas exsolving inside sub-atmospheric negative-head zones when headloss exceeds static submergence) and mudball formation from inadequate air-scour backwash can degrade filtration dramatically outside steady Carman-Kozeny assumptions. All models and parameters in this personal hobby and learning open-source STEM module are AI-assisted original synthetic teaching exercises and confer **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
