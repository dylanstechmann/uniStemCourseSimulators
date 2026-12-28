# High- & Ultra-High-Vacuum Physics: Knudsen Number, Viscous vs. Molecular Conductance, Outgassing & Pump-Down ODEs

## Learning aims

Whether confining a $14\ \mathrm{keV}$ fusion plasma inside a toroidal vessel or depositing optical thin films in an open-hardware physical vapor deposition (PVD) chamber, background air and water vapor are lethal contaminants: residual nitrogen and oxygen molecules cool plasmas via line radiation, scatter ion beams, and poison reactive surfaces within seconds. Reaching high vacuum ($\mathrm{HV}$, $10^{-1}$–$10^{-5}\ \mathrm{Pa}$) and ultra-high vacuum ($\mathrm{UHV}$, $< 10^{-6}\ \mathrm{Pa}$) requires abandoning continuum fluid intuition completely. Once the molecular **mean free path** ($\lambda_{\mathrm{mfp}}$) exceeds the vacuum pipe diameter $d$, gas molecules stop colliding with one another and bounce ballistically from wall to wall—obeying **free-molecular kinetic gas theory** rather than Navier–Stokes continuum aerodynamics! Building directly on kinetic theory (`statistical-quantum-physics`), fluid mechanics (`fluid-mechanics`), and first-order ODEs (`differential-equations`), this module derives $\lambda_{\mathrm{mfp}}$ and the **Knudsen number** ($\mathrm{Kn}$), contrasts viscous Poiseuille conductance ($C \propto d^4 \bar{P} / L$) against **free-molecular aperture and cylindrical-tube conductance** ($C \propto d^3 / L$), derives **series effective pumping speed** ($S_{\mathrm{eff}}$), and solves the **vacuum pump-down ODE** with wall **outgassing** ($P_{\mathrm{base}} = q_{\mathrm{out}} A / S_{\mathrm{eff}}$)—powering Link 3 of the Week 13 capstone and Virtual Lab dataset `labs/uhv-pumpdown-outgassing-synthetic.csv`.

## Vacuum pressure regimes and the Knudsen number

Gas transport physics changes qualitatively across ten orders of magnitude in pressure according to the dimensionless **Knudsen number**, the ratio of molecular mean free path $\lambda_{\mathrm{mfp}}$ to characteristic duct diameter $d$:

$$
\mathrm{Kn} = \frac{\lambda_{\mathrm{mfp}}}{d}, \qquad \lambda_{\mathrm{mfp}} = \frac{k_B\,T}{\sqrt{2}\,\pi\,d_m^2\,P},
$$

where $d_m$ is the effective hard-sphere kinetic collision diameter ($d_m \approx 0.370\ \mathrm{nm}$ for room-temperature $\mathrm{N_2}$ at $T = 300\ \mathrm{K}$, giving the handy mnemonic $\lambda_{\mathrm{mfp}}\,P \approx 6.81 \times 10^{-3}\ \mathrm{Pa\cdot m}$, or $\lambda_{\mathrm{mfp}} \approx 6.8\ \mathrm{mm}$ at $1\ \mathrm{Pa}$ and $68\ \mathrm{m}$ at $10^{-4}\ \mathrm{Pa}$!).

| Vacuum flow regime | Knudsen number $\mathrm{Kn}$ | Dominant collisions | Pipe conductance scaling | Typical apparatus domain |
|---|---|---|---|---|
| Viscous (continuum) | $\mathrm{Kn} < 0.01$ | Molecule–molecule | $C_{\mathrm{visc}} \propto \frac{d^4\,\bar{P}}{\mu\,L}$ (pressure-dependent) | Roughing lines ($10^5$–$10\ \mathrm{Pa}$) |
| Transitional (Knudsen) | $0.01 \le \mathrm{Kn} \le 0.5$ | Both comparable | Slip-flow interpolation (Knudsen formula) | Crossover ($10$–$0.1\ \mathrm{Pa}$) |
| Free-molecular (HV/UHV) | $\mathrm{Kn} > 0.5$ | Molecule–wall only | $C_{\mathrm{mol}} \propto \bar{v}\,\frac{d^3}{L}$ (independent of $P$!) | HV/UHV chambers, tokamak ducts ($< 0.1\ \mathrm{Pa}$) |

Examine the **monolayer formation time** $\tau_{\mathrm{ML}}$ to see *why* UHV is non-negotiable for surface science and clean fusion walls: at $P = 10^{-4}\ \mathrm{Pa}$, thermal gas impingement rate $\Gamma = P / \sqrt{2\pi m k_B T}$ coats an atomically clean surface with a full adsorbed monolayer ($\sim 10^{19}\ \mathrm{m^{-2}}$) in roughly **$3\ \mathrm{seconds}$**! Dropping base pressure to $10^{-7}\ \mathrm{Pa}$ stretches monolayer contamination time to nearly an hour, while $10^{-8}\ \mathrm{Pa}$ provides an entire clean experimental shift!

## Derivation: free-molecular conductance, series pumping speed, and pump-down ODEs

### 1. Throughput, pumping speed, and free-molecular aperture and tube conductance

Define **gas throughput** $Q = P\,(dV/dt) = P\,S$ ($\mathrm{Pa\cdot m^3/s}$ or $\mathrm{Pa\cdot L/s}$), which represents isothermal molar flow rate ($Q = \dot{n} R_g T$) and is strictly **conserved** everywhere along a leak-free steady vacuum manifold! **Pumping speed** $S = Q / P$ ($\mathrm{m^3/s}$ or $\mathrm{L/s}$) is the volumetric rate at which gas is swept out at pressure $P$, and **conductance** $C = Q / (P_1 - P_2)$ ($\mathrm{m^3/s}$ or $\mathrm{L/s}$) plays the exact mathematical role of electrical conductance ($I = G\,\Delta V$) in an analog resistor circuit!

For a thin circular orifice of area $A_{\mathrm{ap}} = \frac{\pi}{4} d^2$ connecting two chambers in the free-molecular regime, one-way Maxwellian kinetic effusion flux is $\frac{1}{4} n \bar{v} A_{\mathrm{ap}}$ with mean molecular thermal speed $\bar{v} = \sqrt{8 R_g T / (\pi M)}$. Net molecular throughput $Q = k_B T (\frac{1}{4}\bar{v} A_{\mathrm{ap}})(n_1 - n_2) = (\frac{1}{4}\bar{v} A_{\mathrm{ap}})(P_1 - P_2)$ yields exact **aperture conductance**:

$$
C_{\mathrm{ap}} = \frac{1}{4}\,\bar{v}\,A_{\mathrm{ap}} = \frac{\pi}{16}\,\bar{v}\,d^2, \qquad \bar{v} = \sqrt{\frac{8\,R_g\,T}{\pi\,M}}.
$$

For room-temperature $\mathrm{N_2}$ ($M = 0.02801\ \mathrm{kg/mol}$, $T = 300\ \mathrm{K}$), $\bar{v} = 476.0\ \mathrm{m/s}$, giving $C_{\mathrm{ap}} \approx 11.9\ \mathrm{L/(s\cdot cm^2)}$! Now attach a long circular pipe of length $L \gg d$ to that aperture. Because molecules strike the pipe walls diffusely and re-emit isotropically (cosine law), Martin Knudsen proved that the transmission probability down a long pipe is $W_{\mathrm{trans}} = \frac{4 d}{3 L}$. Multiplying $C_{\mathrm{ap}} \times W_{\mathrm{trans}}$ yields the fundamental **Knudsen long-tube free-molecular conductance**:

$$
C_{\mathrm{tube}} = C_{\mathrm{ap}}\left(\frac{4\,d}{3\,L}\right) = \frac{\pi}{12}\,\bar{v}\,\frac{d^3}{L}.
$$

Respect that cubic **$d^3 / L$ scaling**! Halving the diameter of a connecting bellows or gate valve cuts its molecular conductance by a crushing **$8\times$** ($2^3 = 8$)! Note also that $\bar{v} \propto M^{-1/2}$, so light hydrogen ($\mathrm{H_2}$, $M = 2$) flows $\sqrt{28/2} = 3.74\times$ faster through a free-molecular duct than $\mathrm{N_2}$!

### 2. Series effective pumping speed ($S_{\mathrm{eff}}$)

When a vacuum pump of nominal inlet speed $S_p$ connects to a chamber through a duct of conductance $C$, identical steady throughput $Q = S_{\mathrm{eff}} P_{\mathrm{ch}} = C(P_{\mathrm{ch}} - P_{\mathrm{in}}) = S_p P_{\mathrm{in}}$ flows through both elements in series. Dividing by $Q$ adds inverse conductances just like series electrical resistors:

$$
\frac{1}{S_{\mathrm{eff}}} = \frac{1}{S_p} + \frac{1}{C} \quad \implies \quad S_{\mathrm{eff}} = \frac{S_p\,C}{S_p + C}.
$$

Notice the brutal engineering trap: $S_{\mathrm{eff}}$ can **NEVER exceed** the smaller of $S_p$ and $C$! Bolting a $2000\ \mathrm{L/s}$ turbomolecular pump onto a chamber through a narrow $100\ \mathrm{L/s}$ pipe yields only $S_{\mathrm{eff}} = 95.2\ \mathrm{L/s}$—wasting over $95\%$ of your pump purchase!

### 3. Linear vacuum pump-down ODE and outgassing-limited base pressure ($P_{\mathrm{base}}$)

Perform isothermal ideal-gas mass conservation ($P V = n R_g T$) inside a chamber of volume $V$, interior wall surface area $A_{\mathrm{wall}}$, specific wall thermal outgassing flux $q_{\mathrm{out}}$ ($\mathrm{Pa\cdot m^3/(s\cdot m^2)} = \mathrm{Pa\cdot m/s}$), optional real leak throughput $Q_{\mathrm{leak}}$, and constant effective pumping speed $S_{\mathrm{eff}}$:

$$
V\,\frac{dP}{dt} = Q_{\mathrm{tot}} - S_{\mathrm{eff}}\,P, \qquad Q_{\mathrm{tot}} = q_{\mathrm{out}}\,A_{\mathrm{wall}} + Q_{\mathrm{leak}}.
$$

Solving this first-order linear ODE from initial pressure $P(0) = P_0$ defines the **vacuum pump-down time constant** $\tau_{\mathrm{vac}} = V / S_{\mathrm{eff}}$ and the **outgassing-limited equilibrium base pressure** $P_{\mathrm{base}} = Q_{\mathrm{tot}} / S_{\mathrm{eff}}$:

$$
P(t) = P_{\mathrm{base}} + \left(P_0 - P_{\mathrm{base}}\right)\,\exp\!\left(-\frac{t}{\tau_{\mathrm{vac}}}\right), \qquad P_{\mathrm{base}} = \frac{q_{\mathrm{out}}\,A_{\mathrm{wall}} + Q_{\mathrm{leak}}}{S_{\mathrm{eff}}}, \qquad \tau_{\mathrm{vac}} = \frac{V}{S_{\mathrm{eff}}}.
$$

During initial evacuation ($P \gg P_{\mathrm{base}}$), pressure drops exponentially by a factor of $10$ every $2.3026\,\tau_{\mathrm{vac}}$ seconds ($t = \tau_{\mathrm{vac}}\ln(P_0 / P)$). Once $P$ approaches $P_{\mathrm{base}}$, however, the gas already inside the volume has vanished—pumps are now fighting continuous thermal desorption of adsorbed $\mathrm{H_2O}$ monolayers from stainless-steel walls, which decays slowly as $q_{\mathrm{out}}(t) \propto t^{-\alpha}$ ($\alpha \approx 0.8$–$1.0$)! Baking a 316L stainless-steel ConFlat chamber to $150$–$250^\circ\mathrm{C}$ for $24$–$48\ \mathrm{h}$ drives off bound water exponentially via Arrhenius desorption, dropping room-temperature $q_{\mathrm{out}}$ by two orders of magnitude—the sole practical path into UHV!

## Fully worked example

Size and audit a synthetic 316L stainless-steel vacuum chamber and free-molecular pumping duct at $T = 300.0\ \mathrm{K}$ ($\mathrm{N_2}$: $M = 0.02801\ \mathrm{kg/mol}$, $d_m = 0.370\ \mathrm{nm}$, $k_B = 1.38065 \times 10^{-23}\ \mathrm{J/K}$, $R_g = 8.3145\ \mathrm{J/(mol\cdot K)}$).

1. **Knudsen number regime classification ($d = 0.100\ \mathrm{m}$ pipe, $P = 0.100\ \mathrm{Pa}$):**
   - Mean free path:

$$
\lambda_{\mathrm{mfp}} = \frac{(1.38065 \times 10^{-23})(300.0)}{\sqrt{2}\,\pi\,(3.70 \times 10^{-10})^2\,(0.100)} = 0.06809\ \mathrm{m} = 68.09\ \mathrm{mm}.
$$

   - Knudsen number:

$$
\mathrm{Kn} = \frac{\lambda_{\mathrm{mfp}}}{d} = \frac{0.06809}{0.100} = 0.6809 > 0.5,
$$

   placing flow strictly inside the **free-molecular regime**! Dropping pressure one decade further to $P = 0.0100\ \mathrm{Pa}$ boosts $\mathrm{Kn}$ $10\times$ to $6.809$.

2. **Free-molecular cylindrical tube conductance ($d = 0.100\ \mathrm{m}$, $L = 1.00\ \mathrm{m}$, $\mathrm{N_2}$ at $300\ \mathrm{K}$):**
   - Mean thermal speed $\bar{v} = \sqrt{8(8.3145)(300.0) / (\pi \times 0.02801)} = 476.0\ \mathrm{m/s}$.

$$
C_{\mathrm{tube}} = \frac{\pi}{12}\,(476.0)\,\frac{(0.100)^3}{1.00} = 0.1246\ \mathrm{m^3/s} = 124.6\ \mathrm{L/s}.
$$

3. **Series effective pumping speed ($S_p = 600.0\ \mathrm{L/s}$ pump behind $C = 300.0\ \mathrm{L/s}$ duct):**

$$
S_{\mathrm{eff}} = \frac{(600.0)(300.0)}{600.0 + 300.0} = 200.0\ \mathrm{L/s} = 0.200\ \mathrm{m^3/s}.
$$

   Even though the pump is rated at $600\ \mathrm{L/s}$, the $300\ \mathrm{L/s}$ duct throttles net chamber speed by two-thirds down to $200\ \mathrm{L/s}$! (Exactly Virtual Lab row `VP3`!)

4. **Outgassing-limited UHV base pressure ($A_{\mathrm{wall}} = 6.00\ \mathrm{m^2}$, $q_{\mathrm{out}} = 0.200\ \mu\mathrm{Pa\cdot m/s}$, $S_{\mathrm{eff}} = 240.0\ \mathrm{L/s} = 0.240\ \mathrm{m^3/s}$):**

$$
P_{\mathrm{base}} = \frac{(0.200\ \mu\mathrm{Pa\cdot m/s})(6.00\ \mathrm{m^2})}{0.240\ \mathrm{m^3/s}} = 5.000\ \mu\mathrm{Pa} = 5.00 \times 10^{-6}\ \mathrm{Pa}.
$$

   (Matches Virtual Lab verification run `VP6` identically!)

5. **Four-decade volume pump-down time audit ($V = 200.0\ \mathrm{L}$, $S_{\mathrm{eff}} = 200.0\ \mathrm{L/s}$, negligible outgassing):**
   - Pump-down time constant $\tau_{\mathrm{vac}} = 200.0 / 200.0 = 1.000\ \mathrm{s}$.
   - Time to evacuate $4$ decades ($P / P_0 = 10^{-4}$):

$$
t_{4\mathrm{dec}} = \tau_{\mathrm{vac}}\,\ln(10^4) = 1.000 \times 9.2103 = 9.210\ \mathrm{s}.
$$

   In real vacuum chambers, hitting $10^{-6}\ \mathrm{Pa}$ takes hours rather than $10\ \mathrm{s}$ because wall water outgassing—not bulk gas volume—dominates once $P$ falls below $10^{-3}\ \mathrm{Pa}$!

## Regimes, assumptions, and non-operational scope boundaries

Knudsen's long-tube formula $C_{\mathrm{tube}} = (\pi/12)\bar{v} d^3/L$ overpredicts conductance on short stub pipes ($L / d < 10$) where entrance-aperture impedance is non-negligible; short tubes require Clausing transmission probability factors ($C = C_{\mathrm{ap}} / (1 + \frac{3L}{4d})$ approximately). Likewise, uniform constant $q_{\mathrm{out}}$ omits virtual leaks (trapped air pockets behind unvented blind screw threads inside vacuum!) and permeation of atmospheric helium through elastomeric O-rings (which limits Viton-sealed chambers near $10^{-5}\ \mathrm{Pa}$, mandating knife-edge copper-gasket **ConFlat (CF) flanges** for UHV!). Every vacuum calculation in this personal hobby and learning open-source STEM module is a `synthetic-original` educational model developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no ASME BPVC external-pressure vacuum-vessel buckling certification, flange mechanical design approval, pressure-relief safety clearance, PE stamp, university academic credit, or HR credentialing**.
