# Vacuum Pumping & Metrology: Rotary/Scroll Roughing, Turbomolecular Compression Ratios, Cryopumps & Ionization Gauges

## Learning aims

No single mechanical machine can evacuate a vacuum vessel smoothly across fourteen orders of magnitude from atmospheric pressure ($1.013 \times 10^5\ \mathrm{Pa}$) down to ultra-high vacuum ($10^{-9}\ \mathrm{Pa}$). Roughing pumps sweep dense viscous gas cleanly yet stall around $1\ \mathrm{Pa}$, whereas momentum-transfer turbomolecular pumps and cryogenic capture arrays operate effortlessly at $10^{-8}\ \mathrm{Pa}$ yet burn out or frost over instantly if exposed to atmospheric air! Equally treacherous is **vacuum pressure metrology**: no single pressure gauge spans twelve decades, and the standard high-vacuum **Bayard–Alpert ionization gauge** does not even measure true mechanical pressure—it measures electron-impact ionization current, reading artificially low by more than $5\times$ in pure helium unless corrected! This module equips engineers to stage vacuum pump trains and interpret pressure sensors rigorously: sizing **rotary-vane and dry-scroll roughing crossover times**, deriving the exponential mass dependence of **turbomolecular compression ratios** ($K_0$) and light-gas ($\mathrm{H_2}, \mathrm{He}$) foreline back-diffusion limits, computing **cryopump charcoal regeneration capacities**, and applying **gas-species relative sensitivity corrections** ($R_g$) across Bayard–Alpert ionization gauges versus gas-independent **capacitance diaphragm manometers**.

## Vacuum pump staging and pressure-gauge metrology landscape

High- and ultra-high-vacuum systems pair a **backing/roughing pump** (discharging directly to atmospheric pressure) in series with a **high-vacuum transfer or capture pump**, monitored by overlapping gauges matched to each pressure band:

| Pump or gauge technology | Operating pressure band | Physical operating principle | Key light-gas / species caveat |
|---|---|---|---|
| Rotary-vane / dry-scroll roughing | $10^5$ to $1\ \mathrm{Pa}$ | Positive-displacement compression to atmosphere | Oil backstreaming in rotary vane; dry scroll preferred for clean UHV |
| Turbomolecular pump (TMP) | $10^{-1}$ to $10^{-8}\ \mathrm{Pa}$ | High-speed rotor blades ($30$–$90\ \mathrm{krpm}$) imparting downward momentum | Compression ratio $K_0$ drops exponentially for light $\mathrm{H_2}, \mathrm{He}$ |
| Closed-cycle cryopump ($15\ \mathrm{K}$) | $10^{-1}$ to $10^{-9}\ \mathrm{Pa}$ | Condenses $\mathrm{H_2O}$ ($80\ \mathrm{K}$), $\mathrm{N_2/Ar}$ ($15\ \mathrm{K}$); cryosorbs $\mathrm{H_2/He}$ on charcoal | Capture pump: finite capacity requiring periodic warm regeneration |
| Capacitance diaphragm manometer | $10^5$ to $10^{-3}\ \mathrm{Pa}$ | Direct mechanical deflection of thin tensioned metal diaphragm | **Gas-species-independent** primary/transfer force standard! |
| Pirani / thermocouple gauge | $10^5$ to $10^{-1}\ \mathrm{Pa}$ | Heat loss from heated wire via gas thermal conductivity | Strongly species-dependent ($\mathrm{H_2}/\mathrm{He}$ read artificially high!) |
| Bayard–Alpert hot-cathode ion gauge | $10^{-1}$ to $10^{-8}\ \mathrm{Pa}$ | Electron-impact ionization current ($I_+ = S_g I_e P$) | Strongly species-dependent ($R_{\mathrm{He}} \approx 0.18$, $R_{\mathrm{D_2}} \approx 0.46$ vs $\mathrm{N_2}=1$) |

## Derivation: roughing crossover, turbomolecular compression, cryopump saturation, and gauge corrections

### 1. Roughing-pump evacuation time to crossover pressure

Evacuating a clean chamber of volume $V$ across the viscous regime from atmospheric pressure $P_0 = 1.00 \times 10^5\ \mathrm{Pa}$ down to the molecular-regime crossover pressure $P_{\mathrm{cross}} \approx 1$–$10\ \mathrm{Pa}$ (where $\mathrm{Kn}$ enters the transitional/molecular band and turbomolecular blade drag becomes safe) with constant roughing pump speed $S_{\mathrm{rough}}$ integrates $V\,dP/dt = -S_{\mathrm{rough}}\,P$ directly:

$$
t_{\mathrm{rough}} = \frac{V}{S_{\mathrm{rough}}}\,\ln\!\left(\frac{P_0}{P_{\mathrm{cross}}}\right).
$$

Switching from roughing to high-vacuum pumping at a well-chosen crossover pressure (typically $10\ \mathrm{Pa}$ on dry scrolls) minimizes viscous oil/dust entrainment while keeping rotor heating safe on the turbomolecular pump.

### 2. Turbomolecular compression ratio ($K_0$) and light-gas back-diffusion limit

Inside a multi-stage turbomolecular pump, blade tips travel at tangential velocity $v_b \sim 350$–$500\ \mathrm{m/s}$, comparable to room-temperature molecular thermal speed $\bar{v}_{\mathrm{N_2}} = 476\ \mathrm{m/s}$ yet far slower than hydrogen ($\bar{v}_{\mathrm{H_2}} = 1780\ \mathrm{m/s}$)! Because each spinning blade stage creates a forward-to-backward transmission bias exponential in the blade-to-thermal speed ratio $v_b / \bar{v} \propto \sqrt{M}$, the zero-throughput **maximum compression ratio** $K_0 = (P_{\mathrm{fore}} / P_{\mathrm{in}})_{Q=0}$ scales **exponentially with the square root of molar mass** $\sqrt{M}$:

$$
K_0(M) = \exp\!\left(\alpha\,\sqrt{M}\right).
$$

Examine that staggering exponential spread! If a turbomolecular stack delivers $K_0(\mathrm{N_2}) \sim 10^9$ at $M = 28$, then $\alpha\sqrt{28} \approx 20.7 \implies \alpha \approx 3.92$. Plugging in hydrogen ($M = 2$, $\sqrt{2} = 1.414$) drops $K_0(\mathrm{H_2})$ all the way down to $\exp(3.92 \times 1.414) \sim 2.5 \times 10^2$–$5 \times 10^4$ (improved in modern compound turbo-molecular-drag stages to $10^4$–$10^5$)! Consequently, even with zero chamber outgassing, foreline backing partial pressure $P_{\mathrm{fore}}$ diffuses backward through the spinning blades to impose an absolute **compression-limited chamber pressure floor**:

$$
P_{\mathrm{in,min}} = \frac{P_{\mathrm{fore}}}{K_0(M)}.
$$

That is why residual gas analyzers (RGAs) on well-baked UHV chambers nearly always see **$\mathrm{H_2}$ dominating the base pressure**—both from bulk stainless-steel hydrogen diffusion AND from modest turbo $\mathrm{H_2}$ compression ratio—and why high-compression UHV setups back a primary turbo with a small secondary backing turbo or a low-base-pressure dry scroll!

### 3. Cryopump capture capacity and regeneration lifetime

Unlike throughput transfer pumps (scrolls and turbos), a **cryopump** traps gas molecules permanently onto cold surfaces inside the vacuum envelope ($80\ \mathrm{K}$ chevron baffles freeze $\mathrm{H_2O}$ and $\mathrm{CO_2}$; $15\ \mathrm{K}$ panels condense $\mathrm{N_2}$, $\mathrm{O_2}$, and $\mathrm{Ar}$; activated coconut-shell charcoal bonded to the $15\ \mathrm{K}$ inner stage physically cryosorbs non-condensable $\mathrm{H_2}$, $\mathrm{D_2}$, and $\mathrm{He}$!). Because charcoal adsorption capacity $C_{\mathrm{gas}}$ ($\mathrm{Pa\cdot L}$ or $\mathrm{bar\cdot L}$) is finite, pumping steady gas throughput $Q_{\mathrm{gas}}$ ($\mathrm{Pa\cdot L/s}$) saturates the pump after finite **regeneration lifetime**:

$$
t_{\mathrm{regen}} = \frac{C_{\mathrm{gas}}}{Q_{\mathrm{gas}}}.
$$

Once $t_{\mathrm{regen}}$ is approached, the gate valve must be closed and the cryopump warmed to room temperature while safely venting desorbed gas through a roughing/exhaust line (requiring strict engineering controls whenever flammable $\mathrm{H_2}/\mathrm{D_2}$ or radioactive tritium is pumped in fusion torus cryopumps!).

### 4. Bayard–Alpert ionization gauge gas-species sensitivity correction

A hot-cathode Bayard–Alpert ionization gauge accelerates thermionic electrons (emission current $I_e$) from a glowing tungsten or iridium filament through a spiral grid, ionizing neutral gas molecules in proportion to gas density $n = P / (k_B T)$ and gas-specific ionization cross section $\sigma_{\mathrm{ion}}(g)$, and collects the resulting positive ion current $I_+$ on a thin central collector wire (minimizing soft-X-ray photoelectric floor down to $\sim 10^{-8}\ \mathrm{Pa}$):

$$
I_+ = S_g\,I_e\,P_{\mathrm{true}}.
$$

Standard gauge controllers assume pure nitrogen calibration ($S_{\mathrm{N_2}}$) and display an **indicated nitrogen-equivalent pressure** $P_{\mathrm{ind}} = I_+ / (S_{\mathrm{N_2}} I_e)$. Defining the dimensionless **relative gas sensitivity factor** $R_g = S_g / S_{\mathrm{N_2}}$ (tabulated by NIST metrology standards: $R_{\mathrm{N_2}} = 1.00$, $R_{\mathrm{Ar}} \approx 1.29$, $R_{\mathrm{H_2}/D_2} \approx 0.46$, $R_{\mathrm{He}} \approx 0.18$) gives the mandatory correction to recover **true gas pressure**:

$$
P_{\mathrm{true}} = \frac{P_{\mathrm{ind}}}{R_g}.
$$

Ignoring $R_g$ in a helium-backfilled plasma chamber or deuterium torus under-reports true gas pressure by $5.6\times$ (helium) or $2.2\times$ (deuterium)—corrupting every particle-balance and sputtering calculation! Whenever absolute species-independent pressure is required between $10^{-3}$ and $10^5\ \mathrm{Pa}$, engineers calibrate directly against a **capacitance diaphragm manometer**.

## Fully worked example

Size roughing, turbomolecular, cryopump, and ionization-gauge metrology parameters for a synthetic research vacuum manifold.

1. **Turbomolecular $\mathrm{H_2}$ back-diffusion base-pressure floor ($K_0(\mathrm{H_2}) = 5.00 \times 10^4$, $P_{\mathrm{fore}} = 2.00\ \mathrm{Pa}$):**

$$
P_{\mathrm{in,min}} = \frac{2.00\ \mathrm{Pa}}{5.00 \times 10^4} = 4.00 \times 10^{-5}\ \mathrm{Pa} = 40.0\ \mu\mathrm{Pa}.
$$

   Upgrading to a compound turbo-drag pump doubling $\mathrm{H_2}$ compression ratio to $K_0(\mathrm{H_2}) = 1.00 \times 10^5$ halves the foreline-limited $\mathrm{H_2}$ floor directly to $20.0\ \mu\mathrm{Pa}$!

2. **Roughing pump evacuation time to crossover ($V = 600.0\ \mathrm{L}$, $S_{\mathrm{rough}} = 10.0\ \mathrm{L/s}$, $P_0 = 1.00 \times 10^5\ \mathrm{Pa} \to P_{\mathrm{cross}} = 10.0\ \mathrm{Pa}$):**

$$
t_{\mathrm{rough}} = \frac{600.0\ \mathrm{L}}{10.0\ \mathrm{L/s}}\,\ln\!\left(\frac{1.00 \times 10^5}{10.0}\right) = 60.0 \times 9.21034 = 552.6\ \mathrm{s} = 9.210\ \mathrm{min}.
$$

3. **Cryopump $\mathrm{H_2}$ regeneration lifetime ($C_{\mathrm{H_2}} = 1.80 \times 10^5\ \mathrm{Pa\cdot L}$, $Q_{\mathrm{H_2}} = 0.500\ \mathrm{Pa\cdot L/s}$):**

$$
t_{\mathrm{regen}} = \frac{1.80 \times 10^5\ \mathrm{Pa\cdot L}}{0.500\ \mathrm{Pa\cdot L/s}} = 3.60 \times 10^5\ \mathrm{s} = 100.0\ \mathrm{h}.
$$

4. **Ionization-gauge gas-species corrections (pure $\mathrm{He}$ and pure $\mathrm{D_2}$):**
   - Indicated $\mathrm{N_2}$-equivalent reading $P_{\mathrm{ind}} = 1.80\ \mu\mathrm{Pa}$ in pure helium ($R_{\mathrm{He}} = 0.180$):

$$
P_{\mathrm{true,He}} = \frac{1.80\ \mu\mathrm{Pa}}{0.180} = 10.00\ \mu\mathrm{Pa}.
$$

   - Indicated $\mathrm{N_2}$-equivalent reading $P_{\mathrm{ind}} = 4.60\ \mu\mathrm{Pa}$ in pure deuterium ($R_{\mathrm{D_2}} = 0.460$):

$$
P_{\mathrm{true,D_2}} = \frac{4.60\ \mu\mathrm{Pa}}{0.460} = 10.00\ \mu\mathrm{Pa}.
$$

5. **Series conductance vs. equilibrium base-pressure curve check ($q_{\mathrm{out}} A = 1200\ \mu\mathrm{Pa\cdot L/s}$):**
   Across three manifold duct configurations delivering $S_{\mathrm{eff}} = 150.0, 200.0, 300.0\ \mathrm{L/s}$, equilibrium base pressure follows the exact hyperbola $P_{\mathrm{base}} = 1200 / S_{\mathrm{eff}}$: $8.00\ \mu\mathrm{Pa}$ at $150\ \mathrm{L/s}$, $6.00\ \mu\mathrm{Pa}$ at $200\ \mathrm{L/s}$, and $4.00\ \mu\mathrm{Pa}$ at $300\ \mathrm{L/s}$!

## Regimes, assumptions, and non-operational scope boundaries

Real turbomolecular pumping speeds decline slightly at high foreline pressures when molecular-drag stages transition into viscous flow, and high-field tokamak fringe magnetic fields induce eddy-current heating in spinning aluminum turbo rotors unless magnetic shielding or distant shielded pump ducts are engineered. Likewise, Bayard–Alpert gauges suffer soft-X-ray collector floors near $10^{-8}\ \mathrm{Pa}$, electron-stimulated desorption (ESD) artifacts, and magnetic-field trajectory distortion (requiring cold-cathode Penning/inverted-magnetron or extractor gauges near strong magnets). All vacuum-pumping and metrology calculations in this personal hobby and learning open-source STEM module are `synthetic-original` educational models developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no ASME pressure/vacuum-vessel design approval, flammable-gas ($\mathrm{H_2}/\mathrm{D_2}$) explosion-safety or cryopump venting authorization, electrical/high-voltage clearance, PE stamp, university academic credit, or HR credentialing**.
