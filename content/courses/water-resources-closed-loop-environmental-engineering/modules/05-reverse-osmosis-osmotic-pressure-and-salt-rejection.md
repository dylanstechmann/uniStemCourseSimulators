# Reverse Osmosis: Osmotic Pressure, Net Driving Pressure, Permeate Flux & Salt Rejection

## Learning aims

Coagulation, sedimentation, and granular filtration remove suspended solids and colloids effectively, yet leave dissolved monovalent and divalent ions—sodium, chloride, hardness cations, sulfate, and nitrate—completely untouched. Producing low-salinity process water from brackish groundwater, reclaiming closed-loop laboratory greywater, or desalinating seawater requires a dense semipermeable polymeric barrier capable of rejecting dissolved ions while transmitting pure water: **reverse osmosis (RO)**. Unlike porous ultrafiltration sieves, thin-film composite (TFC) polyamide RO membranes operate by a coupled **solution-diffusion** transport mechanism driven by chemical-potential gradients across an approximately $100\text{ to }200\ \mathrm{nm}$ dense active skin layer. This module derives the van 't Hoff osmotic pressure equation ($\Pi = i M R T$), develops the solution-diffusion permeate water flux law ($J_w = A_w(\Delta P - \Delta\Pi)$) and solute flux/rejection relation, links volumetric recovery ratio $Y$ to brine concentration factor $\mathrm{CF}$, and derives the reversible thermodynamic minimum specific energy of desalination alongside practical pumping energy with energy-recovery devices (ERDs).

## Osmotic equilibrium and solution-diffusion transport physics

When a pure-water compartment and a saline solution are separated by an ideal semipermeable membrane permeable only to solvent water, water molecules spontaneously diffuse from the pure side (higher solvent chemical potential) into the saline side (lower solvent chemical potential) until hydrostatic pressure on the saline side rises to the **osmotic pressure** $\Pi$. Applying a hydraulic transmembrane pressure difference $\Delta P = P_f - P_p$ greater than the transmembrane osmotic pressure difference $\Delta\Pi = \Pi_f - \Pi_p$ reverses the chemical-potential gradient, forcing water from the saline feed into the purified permeate stream.

For dilute-to-moderate aqueous electrolyte solutions, the thermodynamic **van 't Hoff equation** expresses osmotic pressure directly from the total molarity of dissociated solute ions:

$$
\Pi = i\,M\,R\,T,
$$

where $i$ is the van 't Hoff dissociation factor ($i = 2$ for strong $1:1$ electrolytes such as $\mathrm{NaCl}$, $i = 3$ for $\mathrm{CaCl_2}$, $i = 1$ for uncharged organics such as glucose), $M$ is molar concentration of the salt ($\mathrm{mol/m^3}$ for $\Pi$ in $\mathrm{Pa}$, or $\mathrm{mol/L}$ with $R = 8.3145 \times 10^{-3}\ \mathrm{MPa\cdot L/(mol\cdot K)}$ for $\Pi$ in $\mathrm{MPa}$), $R = 8.3145\ \mathrm{J/(mol\cdot K)}$ is the universal gas constant, and $T$ is absolute temperature ($\mathrm{K}$). Brackish water at $3000\ \mathrm{mg/L\ NaCl}$ exerts roughly $0.255\ \mathrm{MPa}$ ($2.55\ \mathrm{bar}$) of osmotic pressure at $25\ ^\circ\mathrm{C}$, whereas standard seawater at $35{,}000\ \mathrm{mg/L\ NaCl}$ exerts nearly $2.97\ \mathrm{MPa}$ (roughly $2.7\ \mathrm{MPa}$ once Pitzer non-ideal osmotic coefficients $\phi_{\mathrm{osm}} \approx 0.91$ are included).

## Derivation: solution-diffusion water flux, salt rejection, recovery mass balance, and minimum energy

### 1. Water flux and solute rejection in the solution-diffusion model

Inside a dense non-porous RO polyamide layer, water molecules partition into the polymer matrix and diffuse down a pressure-and-activity gradient while dissolved salt ions diffuse down a pure concentration gradient, essentially independent of applied hydraulic pressure. Linearizing chemical potential gradients across the active skin yields the two foundational **solution-diffusion transport equations**:

$$
J_w = A_w\,(\Delta P - \Delta\Pi), \qquad J_s = B_s\,(C_m - C_p),
$$

where $J_w$ is permeate water flux (commonly reported in $\mathrm{L/(m^2\cdot h)}$, abbreviated $\mathrm{LMH}$, where $1\ \mathrm{LMH} = 2.778 \times 10^{-7}\ \mathrm{m/s}$), $A_w$ is the pure-water permeability coefficient ($\mathrm{L/(m^2\cdot h\cdot MPa)}$), $\mathrm{NDP} = \Delta P - \Delta\Pi$ is the **Net Driving Pressure** ($\mathrm{MPa}$), $J_s$ is solute mass flux ($\mathrm{mg/(m^2\cdot h)}$), $B_s$ is the salt permeability coefficient ($\mathrm{L/(m^2\cdot h)}$), and $C_m, C_p$ are membrane-surface feed and permeate solute concentrations ($\mathrm{mg/L}$). Notice that plotting $J_w(\Delta P)$ versus feed transmembrane pressure $\Delta P$ at fixed osmotic pressure $\Delta\Pi$ produces a straight line of slope $A_w$ and horizontal intercept $\Delta P = \Delta\Pi$ (zero flux whenever $\Delta P \le \Delta\Pi$)!

Because the permeate stream contains only the water and salt that cross the membrane, permeate concentration equals the flux ratio $C_p = J_s / J_w$. Neglecting boundary-layer polarization ($C_m \approx C_f$, relaxed in Module 6), substituting $J_s = B_s (C_f - C_p)$ gives

$$
C_p = \frac{B_s\,(C_f - C_p)}{J_w} \implies C_p\,(J_w + B_s) = B_s\,C_f \implies \frac{C_p}{C_f} = \frac{B_s}{J_w + B_s}.
$$

Defining fractional **salt rejection** $R = 1 - C_p / C_f$ and **salt passage** $\mathrm{SP} = 1 - R = C_p / C_f$ yields

$$
R = 1 - \frac{C_p}{C_f} = \frac{J_w}{J_w + B_s}, \qquad \mathrm{SP} = \frac{B_s}{J_w + B_s}.
$$

Observe a critical operational consequence: because $J_w$ increases linearly with net driving pressure while diffusive salt flux $J_s$ remains nearly constant, **increasing applied pressure dilutes the permeate and improves salt rejection**! Conversely, letting flux sag near zero causes salt passage to climb toward $100\%$ as diffusive salt leakage overwhelms dwindling water permeation.

### 2. Recovery ratio, brine concentration factor, and module mass balance

An RO pressure vessel separates feed flow $Q_f$ (concentration $C_f$) into purified permeate $Q_p$ ($C_p$) and rejected concentrate/brine $Q_b$ ($C_b$). Defining the **volumetric recovery ratio** $Y = Q_p / Q_f$, volumetric continuity gives $Q_b = (1 - Y) Q_f$. Enforcing steady solute mass conservation $Q_f C_f = Q_p C_p + Q_b C_b$ and substituting $C_p = (1 - R) C_f$ yields the **brine concentration factor ($\mathrm{CF}$)**:

$$
\mathrm{CF} = \frac{C_b}{C_f} = \frac{1 - Y\,(1 - R)}{1 - Y} \approx \frac{1}{1 - Y} \quad (R \to 1).
$$

At $Y = 50\%$, brine doubles in salinity ($\mathrm{CF} = 2.0$); at $Y = 75\%$, $\mathrm{CF} = 4.0$; at $Y = 80\%$, $\mathrm{CF} = 5.0$; and at $Y = 90\%$, $\mathrm{CF} = 10.0$! Because the tail element of a pressure vessel sees brine osmotic pressure $\Pi_b \approx \mathrm{CF}\cdot\Pi_f$, applied hydraulic feed pressure $\Delta P_f$ MUST exceed $\Pi_b$ (otherwise the tail end stalls completely or suffers backward osmosis!).

### 3. Thermodynamic minimum specific energy and practical pump energy

To separate pure water reversibly from a feed of initial osmotic pressure $\Pi_f$ up to recovery fraction $Y$, an infinitesimal permeate element $dV_p$ extracted at instantaneous concentrate osmotic pressure $\Pi(V_p) = \Pi_f / (1 - V_p/V_f)$ requires work $\Pi(V_p)\,dV_p$. Integrating from $0$ to $Y V_f$ and dividing by total permeate volume $Y V_f$ gives the **ideal reversible thermodynamic minimum specific energy consumption ($\mathrm{SEC}_{\min}$)**:

$$
\mathrm{SEC}_{\min} = \frac{1}{Y\,V_f}\int_0^{Y V_f} \frac{\Pi_f}{1 - V / V_f}\,dV = \frac{\Pi_f}{Y}\ln\!\left(\frac{1}{1 - Y}\right).
$$

Here $\Pi_f$ in $\mathrm{MPa}$ equals $\mathrm{MJ/m^3}$; dividing by $3.6\ \mathrm{MJ/(kW\cdot h)}$ converts directly to $\mathrm{kW\cdot h/m^3}$. In a real single-stage high-pressure RO pump (efficiency $\eta_p$) operating at constant feed pressure $\Delta P_f$ paired with an isobaric **energy recovery device (ERD)** of efficiency $\eta_{\mathrm{ERD}}$ recovering pressure energy from the high-pressure brine stream $Q_b = (1 - Y) Q_f$, practical pumping specific energy consumption is

$$
\mathrm{SEC}_{\mathrm{RO}}\ (\mathrm{kW\cdot h/m^3}) = \frac{\Delta P_{f,\mathrm{MPa}}}{3.6\,\eta_p}\left(\frac{1 - \eta_{\mathrm{ERD}}\,(1 - Y)}{Y}\right).
$$

Without an ERD ($\eta_{\mathrm{ERD}} = 0$), all pressure energy in the rejected concentrate blows down wastefully across a throttling valve; installing a $90\%$ isobaric pressure exchanger on seawater RO ($Y = 50\%$) slashes net pumping energy by roughly $45\%$!

## Fully worked example

Analyze a synthetic brackish-water RO desalination skid treating $C_f = 3000\ \mathrm{mg/L\ NaCl}$ ($M_{\mathrm{NaCl}} = 58.44\ \mathrm{g/mol}$, $i = 2$) at $T = 25.0\ ^\circ\mathrm{C}$ ($298.15\ \mathrm{K}$). The TFC polyamide membrane has $A_w = 25.0\ \mathrm{L/(m^2\cdot h\cdot MPa)}$ and $B_s = 0.150\ \mathrm{L/(m^2\cdot h)}$, operating at $Y = 75\%$ recovery with channel-average $\Delta\Pi = 0.400\ \mathrm{MPa}$ and feed transmembrane pressure $\Delta P = 1.400\ \mathrm{MPa}$.

1. **Feed molarity and van 't Hoff osmotic pressure:**
   - Molarity: $M_f = 3000 / 58.44 = 51.335\ \mathrm{mmol/L} = 51.335\ \mathrm{mol/m^3}$.
   - Osmotic pressure:
     $$
     \Pi_f = 2 \times 51.335 \times 8.3145 \times 298.15 = 254{,}510\ \mathrm{Pa} = 0.2545\ \mathrm{MPa}.
     $$

2. **Net driving pressure, permeate water flux, and salt rejection:**
   - $\mathrm{NDP} = 1.400 - 0.400 = 1.000\ \mathrm{MPa}$.
   - Water flux:
     $$
     J_w = A_w\,(\Delta P - \Delta\Pi) = 25.0 \times (1.400 - 0.400) = 25.00\ \mathrm{L/(m^2\cdot h)}.
     $$
   - Observed salt rejection and permeate salinity (neglecting CP):
     $$
     R = \frac{25.00}{25.00 + 0.150} = 0.994036 \quad (99.40\%), \qquad C_p = 3000 \times (1 - 0.994036) = 17.89\ \mathrm{mg/L}.
     $$
   Notice that if feed pressure drops to $\Delta P = 0.800\ \mathrm{MPa}$, flux drops to $J_w = 25.0(0.400) = 10.00\ \mathrm{LMH}$ and salt rejection falls from $99.40\%$ to $10.00/10.15 = 98.52\%$ (permeate salinity jumps $2.5\times$ to $44.3\ \mathrm{mg/L}$!). Plotting replicate flux measurements at $\Delta P = 0.80, 1.40, 2.00\ \mathrm{MPa}$ yields a crisp linear trend through $(0.80, 10.0)$, $(1.40, 25.0)$, and $(2.00, 40.0)\ \mathrm{LMH}$ extrapolating cleanly to $J_w = 0$ at $\Delta P = 0.40\ \mathrm{MPa}$.

3. **Brine concentration factor, ideal thermodynamic minimum SEC, and real pump SEC:**
   - Exact brine concentration factor at $Y = 0.75$ and $R = 0.994036$:
     $$
     \mathrm{CF} = \frac{1 - 0.75(0.005964)}{1 - 0.75} = 3.982 \approx 4.00, \qquad C_b = 3.982 \times 3000 = 11{,}946\ \mathrm{mg/L}.
     $$
   - Reversible thermodynamic minimum energy:
     $$
     \mathrm{SEC}_{\min} = \frac{0.2545}{0.75}\ln\!\left(\frac{1}{0.25}\right) = 0.3393 \times 1.3863 = 0.4704\ \mathrm{MJ/m^3} = 0.1307\ \mathrm{kW\cdot h/m^3}.
     $$
   - Practical pump SEC at $\Delta P_f = 1.40\ \mathrm{MPa}$, $\eta_p = 0.78$, with zero ERD ($\eta_{\mathrm{ERD}} = 0$) vs. an $80\%$ ERD ($\eta_{\mathrm{ERD}} = 0.80$):
     $$
     \mathrm{SEC}_{\mathrm{no\,ERD}} = \frac{1.40}{3.6(0.78)(0.75)} = 0.6648\ \mathrm{kW\cdot h/m^3}, \qquad \mathrm{SEC}_{\mathrm{ERD}} = 0.6648\,[1 - 0.80(0.25)] = 0.5318\ \mathrm{kW\cdot h/m^3}.
     $$

## Regimes, assumptions, and non-operational scope boundaries

The lumped single-element solution-diffusion model assumes isothermal operation ($A_w$ rises roughly $3\%$ per kelvin because water viscosity decreases with warming), ideal van 't Hoff osmotic pressure ($\phi_{\mathrm{osm}} = 1$), negligible feed-spacer hydraulic pressure drop along the vessel, and zero boundary-layer concentration polarization (addressed in Module 6). Real multi-element spiral-wound vessels experience axial concentration buildup so lead elements run at much higher flux than tail elements, requiring segmented finite-difference membrane design software for commercial skids. Furthermore, polyamide membranes degrade irreversibly upon exposure to free chlorine ($\mathrm{Cl_2}/\mathrm{HOCl}$), requiring dechlorination with bisulfite or activated carbon ahead of the membrane. All membrane models and energy figures in this personal hobby and learning open-source STEM module are AI-assisted original synthetic teaching constructs conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
