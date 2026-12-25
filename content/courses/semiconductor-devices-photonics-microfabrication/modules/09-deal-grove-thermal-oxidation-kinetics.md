# Deal-Grove Thermal Oxidation Kinetics, Linear/Parabolic Regimes & Silicon Consumption

## Learning aims

Silicon's dominance over every other semiconductor in microelectronics rests less on carrier mobility (where $\mathrm{GaAs}$ and $\mathrm{Ge}$ outperform silicon) and far more on a remarkable materials-processing gift: heating crystalline silicon in dry oxygen ($\mathrm{O_2}$) or water vapor ($\mathrm{H_2O}$) grows a chemically stable, pinhole-free, atomically abrupt amorphous native dielectric—**thermal silicon dioxide ($\mathrm{SiO_2}$)**—that serves simultaneously as MOSFET gate insulator, field-isolation barrier, ion-implantation mask, and sacrificial MEMS release layer. Because new oxide grows at the buried $\mathrm{Si/SiO_2}$ interface rather than on top of the surface, incoming oxidant molecules must first diffuse all the way through the already-grown oxide film before reacting with fresh silicon atoms below. This lesson derives the classic **Deal-Grove linear-parabolic oxidation law**, distinguishes reaction-limited thin-oxide growth from diffusion-limited thick-oxide growth, contrasts wet versus dry oxidation ambient kinetics and crystal orientation effects, calculates exact **silicon substrate consumption** ($\Delta x_{\mathrm{Si}} = 0.44\,x_o$), demonstrates linear regression extraction of $A$ and $B$, and identifies the $< 25\ \mathrm{nm}$ rapid initial growth breakdown.

## Thermal oxidation chemistry and silicon consumption stoichiometry

Thermal oxidation proceeds at elevated furnace temperatures ($800\text{–}1150\ ^\circ\mathrm{C}$) via either **dry oxidation** ($\mathrm{Si(s)} + \mathrm{O_2(g)} \rightarrow \mathrm{SiO_2(s)}$) or **wet (steam) oxidation** ($\mathrm{Si(s)} + 2\,\mathrm{H_2O(g)} \rightarrow \mathrm{SiO_2(s)} + 2\,\mathrm{H_2(g)}$). Because every newly formed $\mathrm{SiO_2}$ molecule consumes one silicon atom from the crystal wafer below, the $\mathrm{Si/SiO_2}$ interface recedes downward into the substrate while the top oxide surface expands upward due to the larger molar volume of amorphous $\mathrm{SiO_2}$.

Calculating the exact volume expansion ratio uses only molecular weights and mass densities: crystalline silicon has molar mass $M_{\mathrm{Si}} = 28.09\ \mathrm{g/mol}$ and density $\rho_{\mathrm{Si}} = 2.33\ \mathrm{g/cm^3}$ ($N_{\mathrm{Si}} = 5.00 \times 10^{22}\ \mathrm{Si\ atoms/cm^3}$), whereas amorphous thermal $\mathrm{SiO_2}$ has $M_{\mathrm{SiO_2}} = 60.08\ \mathrm{g/mol}$ and $\rho_{\mathrm{SiO_2}} = 2.20\ \mathrm{g/cm^3}$ ($N_{\mathrm{ox}} = 2.20 \times 10^{22}\ \mathrm{SiO_2\ molecules/cm^3}$). Conserving silicon atoms across unit wafer area gives the silicon thickness $\Delta x_{\mathrm{Si}}$ consumed to grow oxide thickness $x_o$:

$$
\frac{\Delta x_{\mathrm{Si}}}{x_o} = \frac{N_{\mathrm{ox}}}{N_{\mathrm{Si}}} = \frac{\rho_{\mathrm{SiO_2}} / M_{\mathrm{SiO_2}}}{\rho_{\mathrm{Si}} / M_{\mathrm{Si}}} = \frac{2.20 / 60.08}{2.33 / 28.09} = 0.441 \approx 0.44.
$$

Thus growing $x_o$ of thermal $\mathrm{SiO_2}$ consumes $0.44\,x_o$ of silicon below the original wafer plane and protrudes $0.56\,x_o$ above it—forming characteristic recessed "bird's beak" isolation steps during local oxidation of silicon (LOCOS) and shifting diffused junction depths below oxidized surfaces.

## Derivation: the Deal-Grove three-flux balance and linear-parabolic law

Deal and Grove (1965) modeled steady-state oxidant transport from the gas stream to the reacting silicon interface as three sequential fluxes in series ($F_1 = F_2 = F_3 = F$):

1. **Gas-phase mass transfer ($F_1$):** Oxidant molecules cross the gas boundary layer to the outer oxide surface, maintaining near-equilibrium dissolved surface concentration $C_o \approx C^* = H P_g$ (Henry's law solubility in $\mathrm{SiO_2}$, where $C^*$ is nearly three orders of magnitude higher for $\mathrm{H_2O}$ than for $\mathrm{O_2}$!):
   $$
   F_1 = h_g\,(C^* - C_o).
   $$
2. **Fickian diffusion across existing oxide thickness $x_o$ ($F_2$):** Assuming quasi-steady linear concentration drop from $C_o$ at the outer surface to $C_i$ at the buried $\mathrm{Si/SiO_2}$ interface with effective oxide diffusivity $D_{\mathrm{ox}}$:
   $$
   F_2 = D_{\mathrm{ox}}\,\frac{C_o - C_i}{x_o}.
   $$
3. **First-order chemical reaction at the $\mathrm{Si/SiO_2}$ interface ($F_3$):** Oxidant reacts with silicon bonds at rate constant $k_s$:
   $$
   F_3 = k_s\,C_i.
   $$

Equating $F_1 = F_2 = F_3 = F$ and eliminating the unknown intermediate concentrations $C_o$ and $C_i$ mirrors three conductances in series (adding series resistances $1/h_g$, $x_o / D_{\mathrm{ox}}$, and $1 / k_s$):

$$
F = \frac{C^*}{\dfrac{1}{h_g} + \dfrac{x_o}{D_{\mathrm{ox}}} + \dfrac{1}{k_s}} \approx \frac{C^*}{\dfrac{x_o}{D_{\mathrm{ox}}} + \dfrac{1}{k_s}},
$$

where gas-phase resistance $1 / h_g$ is negligible in typical atmospheric furnaces. Letting $N_1$ denote the number of oxidant molecules incorporated per unit volume of grown $\mathrm{SiO_2}$ ($N_1 = 2.2 \times 10^{22}\ \mathrm{cm}^{-3}$ for $\mathrm{O_2}$, and $4.4 \times 10^{22}\ \mathrm{cm}^{-3}$ for $\mathrm{H_2O}$ since two water molecules supply two oxygen atoms per $\mathrm{SiO_2}$), the oxide growth rate is $\mathrm{d}x_o / \mathrm{d}t = F / N_1$:

$$
\frac{\mathrm{d}x_o}{\mathrm{d}t} = \frac{D_{\mathrm{ox}} C^* / N_1}{x_o + D_{\mathrm{ox}} / k_s} \equiv \frac{B / 2}{x_o + A / 2}, \qquad B = \frac{2 D_{\mathrm{ox}} C^*}{N_1}, \qquad \frac{B}{A} = \frac{k_s C^*}{N_1}, \qquad A = 2 D_{\mathrm{ox}}\left(\frac{1}{k_s} + \frac{1}{h_g}\right).
$$

Separating variables and integrating from initial oxide thickness $x_o(0) = x_i$ to $x_o(t)$ yields the celebrated **Deal-Grove quadratic equation**:

$$
x_o^2 + A x_o = B\,(t + \tau), \qquad \tau = \frac{x_i^2 + A x_i}{B},
$$

where $\tau$ represents the equivalent furnace time required to grow the preexisting oxide layer $x_i$ from bare silicon. Solving the quadratic for the positive root gives oxide thickness explicitly as a function of time:

$$
x_o(t) = \frac{A}{2}\left[\sqrt{1 + \frac{4 B\,(t + \tau)}{A^2}} - 1\right].
$$

Two transparent asymptotic limits reveal the underlying transport physics:
- **Thin-oxide linear (interface-reaction-limited) regime ($x_o \ll A$, or $t + \tau \ll A^2 / (4 B)$):** Expanding $\sqrt{1 + u} \approx 1 + u / 2$ yields $x_o(t) \approx (B / A)(t + \tau)$. Growth proceeds at constant **linear rate constant** $B / A \propto k_s C^*$, which depends strongly on silicon crystal orientation: $\langle 111 \rangle$ planes expose a higher surface silicon atom density than $\langle 100 \rangle$ planes, so $\langle 111 \rangle$ oxidizes faster in thin films.
- **Thick-oxide parabolic (diffusion-limited) regime ($x_o \gg A$, or $t + \tau \gg A^2 / (4 B)$):** The quadratic $x_o^2$ term dominates, yielding $x_o(t) \approx \sqrt{B\,(t + \tau)}$. Here growth slows down inversely with thickness as oxidant molecules struggle across the thickening amorphous $\mathrm{SiO_2}$ barrier; **parabolic rate constant** $B \propto D_{\mathrm{ox}} C^*$ is completely independent of substrate orientation!

Both $B$ and $B / A$ follow Arrhenius thermal activation ($\propto \exp(-E_a / (k_B T))$), with $E_a \approx 0.78\text{–}1.23\ \mathrm{eV}$ for diffusion ($B$) and $\approx 2.0\ \mathrm{eV}$ for $\mathrm{Si–Si}$ bond breaking ($B / A$). For parameter extraction from bare-wafer measurements ($\tau = 0$), dividing $x_o^2 + A x_o = B t$ by $x_o$ linearizes the equation cleanly:

$$
x_o = B\left(\frac{t}{x_o}\right) - A.
$$

Plotting $x_o$ vertically against $t / x_o$ horizontally yields a straight line with slope $B$ and vertical intercept $-A$.

## Fully worked example

Model a synthetic $1000\ ^\circ\mathrm{C}$ wet ($\mathrm{H_2O}$) oxidation furnace on bare $\langle 100 \rangle$ silicon with Deal-Grove constants $A = 0.300\ \mu\mathrm{m}$, $B = 0.360\ \mu\mathrm{m}^2/\mathrm{h}$ (giving linear rate constant $B / A = 1.200\ \mu\mathrm{m}/\mathrm{h}$ and convenient grouping $4 B / A^2 = 16.0\ \mathrm{h}^{-1}$).

1. **Oxide thickness at $t = 1.50\ \mathrm{h}$ and $t = 3.00\ \mathrm{h}$ ($\tau = 0$):**
   $$
   x_o(1.50\ \mathrm{h}) = \frac{0.300}{2}\left[\sqrt{1 + 16.0(1.50)} - 1\right] = 0.150\,(\sqrt{25} - 1) = 0.600\ \mu\mathrm{m}\ (600\ \mathrm{nm}),
   $$
   $$
   x_o(3.00\ \mathrm{h}) = 0.150\left[\sqrt{1 + 16.0(3.00)} - 1\right] = 0.150\,(\sqrt{49} - 1) = 0.900\ \mu\mathrm{m}\ (900\ \mathrm{nm}).
   $$
   Notice that doubling furnace time from $1.50\ \mathrm{h}$ to $3.00\ \mathrm{h}$ grows thickness only $1.5\times$ (not $2\times$), showing the transition into diffusion-limited parabolic slowdown.

2. **Time to target thickness ($x_o = 0.900\ \mu\mathrm{m}$) and multi-step oxidation:** Inverting Deal-Grove directly verifies bare-wafer time:
   $$
   t = \frac{x_o^2 + A x_o}{B} = \frac{(0.900)^2 + (0.300)(0.900)}{0.360} = \frac{0.810 + 0.270}{0.360} = 3.00\ \mathrm{h}.
   $$
   If a wafer enters the furnace already carrying $x_i = 0.300\ \mu\mathrm{m}$ of thermal oxide, its equivalent pre-oxidation offset is $\tau = (0.300^2 + 0.300^2) / 0.360 = 0.50\ \mathrm{h}$. Thickening from $0.300\ \mu\mathrm{m}$ to $0.600\ \mu\mathrm{m}$ therefore takes $\Delta t = 1.50 - 0.50 = 1.00\ \mathrm{h}$—twice as long as growing the first $0.300\ \mu\mathrm{m}$!

3. **Silicon consumption:** Growing $x_o = 0.600\ \mu\mathrm{m}$ of thermal $\mathrm{SiO_2}$ consumes:
   $$
   \Delta x_{\mathrm{Si}} = 0.44 \times 0.600\ \mu\mathrm{m} = 0.264\ \mu\mathrm{m}
   $$
   of the underlying silicon crystal, while the top oxide surface rises $0.336\ \mu\mathrm{m}$ above the original wafer level.

4. **Asymptotic error at crossover ($x_o = A = 0.300\ \mu\mathrm{m}$ at $t = 0.50\ \mathrm{h}$):** A naive pure-parabolic estimate predicts $\sqrt{B t} = \sqrt{(0.360)(0.50)} = \sqrt{0.180} = 0.4243\ \mu\mathrm{m}$, overpredicting true thickness $0.300\ \mu\mathrm{m}$ by a factor of $\sqrt{2} = 1.414$ ($+41.4\%$).

## Regimes and model breakdown

Three well-known physical anomalies limit the classical Deal-Grove equation:

- **Ultra-thin dry oxidation regime ($x_o < 20\text{–}25\ \mathrm{nm}$):** In dry $\mathrm{O_2}$, the initial $15\text{–}25\ \mathrm{nm}$ of oxide grows substantially faster than Deal-Grove extrapolates from thicker films, due to interfacial strain, fixed charge fields assisting charged oxygen transport, and structural nanoporosity near the wafer surface. Process engineers either add an empirical $\tau_0$ offset or use thin-oxide models (and rapid thermal oxidation / ALD high-$\kappa$ for modern $< 5\ \mathrm{nm}$ gates).
- **Heavy dopant enhancement and redistribution:** Heavily doped silicon ($> 10^{19}\ \mathrm{cm}^{-3}$) weakens interfacial bonds and accelerates $B / A$, while unequal segregation coefficients cause boron to deplete into growing $\mathrm{SiO_2}$ whereas phosphorus piles up in silicon ahead of the advancing interface.
- **Two-dimensional corner stress:** Oxidation around sharp trench corners or nitride mask edges experiences compressive viscoelastic stress that retards local oxide thickness and alters transistor threshold voltages.

All oxidation constants and synthetic runs in this course are `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring zero high-temperature furnace operation authorization, hydrogen/pyrophoric gas safety clearance, cleanroom chemical approval, or academic credit.
