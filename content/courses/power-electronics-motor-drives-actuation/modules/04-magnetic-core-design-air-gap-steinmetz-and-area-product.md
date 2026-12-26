# Magnetic Core Design: Faraday's Law, Saturation, Air-Gap Reluctance, Steinmetz Core Loss & Area Product

## Learning aims

Off-the-shelf power MOSFETs arrive pre-characterized with neat tabular ratings, whereas power inductors and high-frequency isolation transformers almost always determine the volume, mass, temperature limit, and ultimate reliability ceiling of a switched-mode power supply or motor drive. Pick an undersized ferrite core or wind too few turns, and peak flux density $B_{\mathrm{pk}}$ crosses the material's hot saturation knee $B_{\mathrm{sat}}$—collapsing inductance abruptly by an order of magnitude within microseconds and driving switch current straight into overcurrent destruction. Pick an overly high flux swing $\hat{B}$ at $150\ \mathrm{kHz}$, and hysteresis plus eddy-current core losses cook the bobbin from the inside out even when peak flux stays well below saturation.

This module develops first-principles high-frequency magnetic core design from Maxwell's equations to practical core selection: Faraday's law for unipolar inductors and bipolar transformers, peak flux density $B_{\mathrm{pk}}$ and thermal $B_{\mathrm{sat}}$ derating, air-gap reluctance and why magnetic energy physically resides inside the non-magnetic air gap, gap fringing flux, empirical Steinmetz core-loss equations and non-sinusoidal iGSE PWM limits, and the classic core **area product** $A_p = W_a A_e$ sizing law.

## Magnetic circuits, reluctance, and why power inductors need an air gap

In an $N$-turn winding wrapped around a closed magnetic core of effective cross-sectional area $A_e$, effective magnetic path length $l_e$, and relative permeability $\mu_r$ (typically $\mu_r \approx 2000\text{–}3000$ for MnZn power ferrites), Ampère's circuital law relates magnetomotive force $\mathcal{F} = N i$ to magnetic flux $\Phi = B A_e$ through total magnetic reluctance $\mathcal{R}_{\mathrm{tot}}$:

$$
N i = \Phi\,\mathcal{R}_{\mathrm{tot}} = \Phi\left(\mathcal{R}_{\mathrm{core}} + \mathcal{R}_{\mathrm{gap}}\right) = \Phi\left(\frac{l_e}{\mu_0 \mu_r A_e} + \frac{l_g}{\mu_0 A_e}\right),
$$

where $\mu_0 = 4\pi \times 10^{-7}\ \mathrm{T\cdot m/A}$ is free-space permeability and $l_g$ is the length of a non-magnetic air gap cut into the center leg. Pause to compare the two reluctance terms when $l_e = 60\ \mathrm{mm}$, $\mu_r = 2500$, and $l_g = 1.0\ \mathrm{mm}$: the core term scales as $l_e / \mu_r = 0.024\ \mathrm{mm}$, whereas the air gap contributes $l_g = 1.000\ \mathrm{mm}$—over **$40\times$ larger**! Consequently, the air gap dominates total reluctance ($\mathcal{R}_{\mathrm{tot}} \approx \mathcal{R}_{\mathrm{gap}} = l_g / (\mu_0 A_e)$), producing three transformative engineering effects:

1. **Predictable, temperature-stable inductance:** Because $\mu_r$ of ferrite varies wildly ($\pm 25\%\text{–}50\%$) with temperature and flux level while $\mu_0$ is an exact physical constant, a gap-dominated inductor holds tight, linear inductance across operating conditions.
2. **Raised saturation current $I_{\mathrm{sat}}$:** Cutting an air gap does **not** raise the intrinsic saturation flux density $B_{\mathrm{sat}}$ of the ferrite ceramic itself. Instead, by raising total reluctance $\mathcal{R}_{\mathrm{tot}}$, it reduces flux per ampere so a much larger current $I_{\mathrm{sat}} = B_{\mathrm{sat}} A_e \mathcal{R}_{\mathrm{tot}} / N$ can flow before core flux hits $B_{\mathrm{sat}}$.
3. **Magnetic energy storage inside the air gap:** Magnetic field energy density is $u_B = B^2 / (2\mu)$. Because flux density $B = \Phi / A_e$ is nearly continuous across the core-to-gap boundary while $\mu_0 \ll \mu_0 \mu_r$, energy density inside the air gap is $\mu_r$ times higher than inside the ferrite! Almost $100\%$ of an inductor's stored energy $\frac{1}{2} L I^2$ resides physically inside the empty air-gap volume $V_g = A_e l_g$—whereas an ungapped isolation transformer needs minimal stored energy and keeps $l_g = 0$ to maximize magnetizing inductance $L_m$.

## Derivation: Faraday's law, air-gap sizing, Steinmetz core loss, and area product $A_p$

### 1. Peak flux density, bipolar transformer turns, and air-gap length

By Faraday's law of induction, winding terminal voltage equals the time derivative of total flux linkage $\lambda = N \Phi = N A_e B = L i$:

$$
v(t) = N A_e \frac{dB}{dt} = L \frac{di}{dt} \implies B_{\mathrm{pk}} = \frac{L I_{\mathrm{pk}}}{N A_e}.
$$

For a gap-dominated power inductor ($\mathcal{R}_{\mathrm{gap}} \gg \mathcal{R}_{\mathrm{core}}$, neglecting fringing), inductance $L = N^2 / \mathcal{R}_{\mathrm{tot}}$ yields the required air-gap length $l_g$ directly:

$$
L \approx \frac{\mu_0 N^2 A_e}{l_g} \implies l_g \approx \frac{\mu_0 N^2 A_e}{L}.
$$

In a **bipolar square-wave isolation transformer** (such as a full-bridge or LLC stage excited with $\pm V_{\mathrm{in}}$ over half-periods $T_s / 2 = 1 / (2 f_{\mathrm{sw}})$), flux density sweeps symmetrically from $-B_{\max}$ to $+B_{\max}$ ($\Delta B = 2 B_{\max}$) during each half-cycle. Integrating Faraday's law over $T_s / 2$ yields the minimum primary turn count $N_p$:

$$
V_{\mathrm{in}}\left(\frac{T_s}{2}\right) = N_p A_e (2 B_{\max}) \implies N_p = \frac{V_{\mathrm{in}}}{4 f_{\mathrm{sw}} B_{\max} A_e}.
$$

Watch that factor of $4$ carefully! For unipolar converters (like single-switch forward stages where flux resets to zero and sweeps only $\Delta B = B_{\max}$ over $D_{\max} T_s$), Faraday's law gives $N_p = V_{\mathrm{in}} D_{\max} / (f_{\mathrm{sw}} B_{\max} A_e)$—needing up to twice the core area or turns compared with symmetric bipolar excitation.

### 2. Steinmetz core-loss equation and thermal $B_{\mathrm{sat}}$ derating

Alternating magnetic flux dissipates heat inside the core volume $V_e$ through two microscopic mechanisms—magnetic domain-wall hysteresis (scaling roughly linearly with $f$) and circulating bulk eddy currents (scaling with $f^2$ and strongly suppressed in high-resistivity MnZn/NiZn ferrites compared with laminated silicon steel). Under sinusoidal excitation at frequency $f_{\mathrm{sw}}$ and peak AC flux amplitude $\hat{B} = \Delta B / 2$, volumetric core-loss density $P_v$ (typically in $\mathrm{kW/m^3}$) follows the empirical **Steinmetz equation**:

$$
P_v = k_s\,f_{\mathrm{sw}}^{\alpha}\,\hat{B}^{\beta}, \qquad P_{\mathrm{core}} = P_v\,V_e,
$$

where typical high-frequency MnZn power ferrites exhibit $\alpha \approx 1.3\text{–}1.7$ and $\beta \approx 2.4\text{–}2.8$. Notice the steep flux exponent $\beta \approx 2.5$: halving peak AC flux swing $\hat{B}$ slashes core loss by $2^{2.5} = 5.66\times$! In our course's synthetic MnZn ferrite baseline ($\alpha = 1.50$, $\beta = 2.50$, reference $100.0\ \mathrm{kW/m^3}$ at $100\ \mathrm{kHz}$ and $100\ \mathrm{mT}$):

$$
P_v = 100.0\left(\frac{f_{\mathrm{sw}}}{100\ \mathrm{kHz}}\right)^{1.50}\left(\frac{\hat{B}}{100\ \mathrm{mT}}\right)^{2.50}\ \mathrm{kW/m^3}.
$$

Observe one crucial unit shortcut: $1\ \mathrm{cm}^3 = 10^{-6}\ \mathrm{m}^3$ and $1\ \mathrm{kW} = 10^3\ \mathrm{W}$, so multiplying $P_v$ (in $\mathrm{kW/m^3}$) by $V_e$ (in $\mathrm{cm}^3$) and dividing by $1000$ gives $P_{\mathrm{core}}$ directly in watts! Also note that MnZn ferrite saturation flux density drops sharply with temperature (typically from $\sim 480\ \mathrm{mT}$ at $25\ ^\circ\mathrm{C}$ down to $\sim 380\ \mathrm{mT}$ at $100\ ^\circ\mathrm{C}$), so power-inductor designers routinely cap $B_{\mathrm{pk}} \le 300\ \mathrm{mT}$ at worst-case hot peak current.

### 3. Core area-product sizing law ($A_p = W_a A_e$)

How large a magnetic core must you pick from a catalog before you even know the turn count $N$? Combine the two independent physical feasibility inequalities—core flux saturation and winding window copper fit!
- **Saturation constraint:** $N A_e B_{\max} \ge L I_{\mathrm{pk}} \implies A_e \ge L I_{\mathrm{pk}} / (N B_{\max})$.
- **Copper window constraint:** Winding $N$ turns of conductor area $A_w = I_{\mathrm{rms}} / J_{\max}$ into core window area $W_a$ with copper fill/packing factor $K_u$ (typically $0.30\text{–}0.45$ accounting for bobbin wall, enamel insulation, and round-wire voids) requires $K_u W_a \ge N I_{\mathrm{rms}} / J_{\max} \implies W_a \ge N I_{\mathrm{rms}} / (K_u J_{\max})$.

Multiply the two inequalities together—and the unknown turn count $N$ cancels out identically!

$$
A_p \equiv W_a A_e \ge \frac{L\,I_{\mathrm{pk}}\,I_{\mathrm{rms}}}{K_u\,J_{\max}\,B_{\max}}.
$$

Area product $A_p$ carries dimensions of length to the fourth power ($\mathrm{m}^4$, commonly tabulated in $\mathrm{cm}^4$ with $1\ \mathrm{m}^4 = 10^8\ \mathrm{cm}^4$) and links electrical stored-energy rating directly to core physical geometry in one clean inequality.

## Fully worked example

Execute five magnetic core sizing calculations covering saturation, air gap, Steinmetz loss, area product, and Faraday turns:

1. **Inductor peak flux density ($L = 60.0\ \mu\mathrm{H}$, $N = 16$, $A_e = 150.0\ \mathrm{mm}^2$, $I_{\mathrm{pk}} = 12.0\ \mathrm{A}$):**
   $$
   B_{\mathrm{pk}} = \frac{(60.0 \times 10^{-6})(12.0)}{(16)(150.0 \times 10^{-6})} = \frac{7.20 \times 10^{-4}}{2.40 \times 10^{-3}} = 0.3000\ \mathrm{T} = 300.0\ \mathrm{mT}.
   $$
   (For $L = 48.0\ \mu\mathrm{H}$, $N = 16$, $A_e = 120.0\ \mathrm{mm}^2$, $I_{\mathrm{pk}} = 10.0\ \mathrm{A}$, $B_{\mathrm{pk}} = 250.0\ \mathrm{mT}$.)

2. **Air-gap length sizing ($L = 60.0\ \mu\mathrm{H}$, $N = 20$, $A_e = 150.0\ \mathrm{mm}^2$):**
   $$
   l_g \approx \frac{(4\pi \times 10^{-7})(20)^2(150.0 \times 10^{-6})}{60.0 \times 10^{-6}} = \frac{7.5398 \times 10^{-8}}{6.00 \times 10^{-5}} = 1.257 \times 10^{-3}\ \mathrm{m} = 1.257\ \mathrm{mm}.
   $$

3. **Steinmetz ferrite core loss ($f_{\mathrm{sw}} = 160.0\ \mathrm{kHz}$, $\hat{B} = 80.0\ \mathrm{mT}$, $V_e = 12.0\ \mathrm{cm}^3$):**
   $$
   P_v = 100.0\left(\frac{160.0}{100.0}\right)^{1.50}\left(\frac{80.0}{100.0}\right)^{2.50} = 100.0(2.0239)(0.57243) = 115.85\ \mathrm{kW/m^3},
   $$
   $$
   P_{\mathrm{core}} = 115.85 \times \frac{12.0}{1000} = 1.390\ \mathrm{W}.
   $$

4. **Inductor core area product $A_p$ ($L = 80.0\ \mu\mathrm{H}$, $I_{\mathrm{pk}} = 15.0\ \mathrm{A}$, $I_{\mathrm{rms}} = 12.0\ \mathrm{A}$, $K_u = 0.40$, $J_{\max} = 4.00 \times 10^6\ \mathrm{A/m^2}$, $B_{\max} = 0.300\ \mathrm{T}$):**
   $$
   A_p = \frac{(80.0 \times 10^{-6})(15.0)(12.0)}{(0.40)(4.00 \times 10^6)(0.300)} = \frac{0.01440}{4.80 \times 10^5} = 3.00 \times 10^{-8}\ \mathrm{m}^4 = 0.300\ \mathrm{cm}^4.
   $$

5. **Bipolar full-bridge transformer primary turns ($V_{\mathrm{in}} = 400.0\ \mathrm{V}$, $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$, $B_{\max} = 0.200\ \mathrm{T}$, $A_e = 250.0\ \mathrm{mm}^2$):**
   $$
   N_p = \frac{400.0}{4(100{,}000)(0.200)(250.0 \times 10^{-6})} = \frac{400.0}{20.0} = 20.0\ \text{turns}.
   $$

## Regimes and model breakdown

Four physical realities modify these first-principles core sizing rules in real hardware:
- **Air-gap fringing flux:** When gap length $l_g$ becomes noticeable compared with leg width, magnetic field lines bulge outward across the gap edges, increasing effective cross-sectional area (boosting actual $L$ slightly above $\mu_0 N^2 A_e / l_g$) and sweeping intense alternating magnetic fields straight through nearby copper turns, causing intense localized eddy-current heating unless windings are pulled back from the gap or a distributed-gap powder core is chosen.
- **Non-sinusoidal PWM waveforms (iGSE):** Plain Steinmetz assumes pure sinusoidal flux, whereas buck/boost/flyback inductors experience triangular flux ramps with asymmetric duty ratios and DC bias; accurate loss accounting requires the **improved Generalized Steinmetz Equation (iGSE)** plus DC-bias core-loss multipliers.
- **High-frequency core-loss-limited versus saturation-limited design:** Above $\sim 100\text{–}300\ \mathrm{kHz}$ in transformers, Steinmetz core heating—rather than $B_{\mathrm{sat}}$—forces designers to limit $\hat{B}$ down to $50\text{–}100\ \mathrm{mT}$ well below saturation.
- **Thermal-magnetic coupling:** Ferrite core loss exhibits a distinctive temperature minimum (typically around $80\text{–}100\ ^\circ\mathrm{C}$); pushing a core above that valley enters a positive temperature-coefficient zone where core losses climb with temperature, risking thermal runaway.

All magnetic core models, Steinmetz constants, and worked examples here are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, providing NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
