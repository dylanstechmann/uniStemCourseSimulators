# Ion-Exchange Resin Capacity, Breakthrough & Continuous Electrodeionization (EDI) for Type-I/II Lab Water

## Learning aims

Reverse osmosis routinely removes $98.5\%$ to $99.5\%$ of dissolved ions, reducing a $3000\ \mathrm{mg/L}$ brackish feed down to roughly $15\text{ to }45\ \mathrm{mg/L}$ of residual dissolved salts ($30\text{ to }90\ \mu\mathrm{S/cm}$ conductivity). For analytical chemistry, trace-metal ICP-MS, molecular biology buffers, and electronics rinsing, however, laboratory ultrapure water (Type-II analytical grade at $> 1\ \mathrm{M\Omega\cdot cm}$ and Type-I reagent grade approaching $18.2\ \mathrm{M\Omega\cdot cm}$ at $25\ ^\circ\mathrm{C}$) requires polishing residual ions down into the sub-microgram-per-liter range! Two core deionization technologies accomplish this final polishing stage: packed-bed **ion-exchange (IX) resins**—either regenerable columns or disposable mixed-bed polishing cartridges—and **continuous electrodeionization (EDI)**, which pairs ion-exchange resins with semipermeable ion-exchange membranes under a direct-current electric field to regenerate resin continuously via electrical water splitting without hazardous acid/caustic chemicals. This module derives packed-bed ion-exchange breakthrough capacity and mass-transfer-zone utilization, Faraday current and specific electrical energy for EDI stacks, and the theoretical pure-water resistivity ceiling plus dissolved $\mathrm{CO_2}$ conductivity degradation.

## Ion-exchange equilibria, mixed-bed deionization, and water resistivity

Strong-acid cation (SAC) resins carry fixed sulfonate groups ($-\mathrm{SO_3^-}$) loaded initially with $\mathrm{H^+}$, while strong-base anion (SBA) resins carry fixed quaternary ammonium groups ($-\mathrm{NR_3^+}$) loaded with $\mathrm{OH^-}$. In a **mixed-bed polisher** containing intimately blended SAC and SBA beads, dissolved $\mathrm{Na^+}$ and $\mathrm{Cl^-}$ exchange simultaneously:

$$
\mathrm{R_c-H} + \mathrm{Na^+} \rightleftharpoons \mathrm{R_c-Na} + \mathrm{H^+}, \qquad \mathrm{R_a-OH} + \mathrm{Cl^-} \rightleftharpoons \mathrm{R_a-Cl} + \mathrm{OH^-}, \qquad \mathrm{H^+} + \mathrm{OH^-} \longrightarrow \mathrm{H_2O}.
$$

Because neutralization of released $\mathrm{H^+}$ and $\mathrm{OH^-}$ to liquid water ($K_w = 10^{-14}$ at $25\ ^\circ\mathrm{C}$) pulls both equilibria overwhelmingly to the right, mixed-bed deionization drives effluent ionic concentrations down to nanogram-per-liter traces.

Water ionic purity is tracked by **electrical conductivity** $\kappa$ ($\mu\mathrm{S/cm}$) or its reciprocal **electrical resistivity** $\rho_w = 1/\kappa$ ($\mathrm{M\Omega\cdot cm}$, where $1\ \mathrm{M\Omega\cdot cm} \iff \kappa = 1.00\ \mu\mathrm{S/cm}$). Even chemically pure water self-ionizes at $25\ ^\circ\mathrm{C}$ to $[\mathrm{H^+}] = [\mathrm{OH^-}] = 1.003 \times 10^{-7}\ \mathrm{mol/L}$ (the familiar $1.00 \times 10^{-7}$ is a rounded value). Summing limiting molar ionic conductivities ($\Lambda_{\mathrm{H^+}}^0 = 349.8\ \mathrm{S\cdot cm^2/mol}$, $\Lambda_{\mathrm{OH^-}}^0 = 198.3\ \mathrm{S\cdot cm^2/mol}$) yields the **theoretical ultrapure water ceiling at $25\ ^\circ\mathrm{C}$**:

$$
\kappa_{\min} = 10^{-3}\left(1.003 \times 10^{-7}\right)(349.8 + 198.3) = 5.50 \times 10^{-8}\ \mathrm{S/cm} = 0.0550\ \mu\mathrm{S/cm} \implies \rho_{w,\max} = \frac{1}{0.0550} = 18.18\ \mathrm{M\Omega\cdot cm}.
$$

Notice a classic laboratory surprise: the instant $18.2\ \mathrm{M\Omega\cdot cm}$ Type-I water leaves a point-of-use tap and equilibrates with ambient laboratory air ($p_{\mathrm{CO_2}} \approx 420\ \mathrm{ppm}$), dissolved $\mathrm{CO_2}$ forms carbonic acid ($\mathrm{pH} \approx 5.65$, $[\mathrm{H^+}] \approx [\mathrm{HCO_3^-}] \approx 2.2 \times 10^{-6}\ \mathrm{M}$), collapsing resistivity from $18.2\ \mathrm{M\Omega\cdot cm}$ down to roughly $1.0\text{ to }1.2\ \mathrm{M\Omega\cdot cm}$ within minutes! That is why Type-I resistivity must ALWAYS be measured with an inline temperature-compensated sensor inside the closed recirculation loop rather than in an open beaker.

## Derivation: ion-exchange breakthrough capacity, MTZ utilization, and EDI Faraday power

### 1. Empty-bed contact time, bed volumes, and operating breakthrough capacity

Consider a cylindrical resin column of cross-sectional area $A_{\mathrm{col}}$, bed height $L_{\mathrm{bed}}$, bulk resin volume $V_{\mathrm{bed}} = A_{\mathrm{col}} L_{\mathrm{bed}}$ ($\mathrm{L}$), and volumetric flow rate $Q$ ($\mathrm{L/h}$). Two standard dimensionless hydraulic design metrics govern mass transfer:

$$
\mathrm{EBCT} = \frac{V_{\mathrm{bed}}}{Q}, \qquad \mathrm{BV}(t) = \frac{V_{\mathrm{treated}}(t)}{V_{\mathrm{bed}}} = \frac{Q\,t}{V_{\mathrm{bed}}},
$$

where $\mathrm{EBCT}$ is the **Empty-Bed Contact Time** (typically $1.5\text{ to }5\ \mathrm{min}$ for polishing resins) and $\mathrm{BV}$ is the cumulative number of **Bed Volumes** treated.

If the resin has total wet-volume exchange capacity $q_{\mathrm{tot}}$ ($\mathrm{eq/L_{resin}}$), an infinitely sharp equilibrium front would exhaust the entire column before any ion slipped through. In reality, finite film and intraparticle diffusion spread the exchange front across a **Mass-Transfer Zone (MTZ)** of axial length $L_{\mathrm{MTZ}} < L_{\mathrm{bed}}$. Assuming a symmetric S-shaped breakthrough wave, when the leading edge of the MTZ reaches the column outlet ($t = t_{\mathrm{bt}}$), the zone behind the MTZ ($L_{\mathrm{bed}} - L_{\mathrm{MTZ}}$) is $100\%$ exhausted while the MTZ itself is $50\%$ exhausted on average. The resulting **Lub/Bohart-Adams bed utilization fraction** $f_{\mathrm{util}}$ and **operating capacity** $q_{\mathrm{op}}$ are

$$
f_{\mathrm{util}} = \frac{(L_{\mathrm{bed}} - L_{\mathrm{MTZ}}) + 0.5\,L_{\mathrm{MTZ}}}{L_{\mathrm{bed}}} = 1 - \frac{L_{\mathrm{MTZ}}}{2\,L_{\mathrm{bed}}}, \qquad q_{\mathrm{op}} = f_{\mathrm{util}}\,q_{\mathrm{tot}}.
$$

Equating usable column equivalents ($q_{\mathrm{op}} V_{\mathrm{bed}}$) to cumulative influent ionic load ($C_{\mathrm{in,eq}} V_{\mathrm{bt}}$, where $C_{\mathrm{in,eq}}$ is total influent ion normality in $\mathrm{eq/L}$) yields the **breakthrough bed volumes** $\mathrm{BV}_{\mathrm{bt}}$, **breakthrough volume** $V_{\mathrm{bt}}$, and **runtime** $t_{\mathrm{bt}}$:

$$
\mathrm{BV}_{\mathrm{bt}} = \frac{q_{\mathrm{op}}}{C_{\mathrm{in,eq}}}, \qquad V_{\mathrm{bt}} = \mathrm{BV}_{\mathrm{bt}}\,V_{\mathrm{bed}} = \frac{q_{\mathrm{op}}\,V_{\mathrm{bed}}}{C_{\mathrm{in,eq}}}, \qquad t_{\mathrm{bt}} = \frac{V_{\mathrm{bt}}}{Q}.
$$

Notice the $1/C_{\mathrm{in,eq}}$ scaling: putting an RO pre-stage ($98\%$ salt rejection) upstream of a mixed-bed DI polisher drops $C_{\mathrm{in,eq}}$ by $50\times$ and stretches resin runtime $50\times$—turning weekly acid/caustic regenerations into annual cartridge swaps!

### 2. Continuous Electrodeionization (EDI) Faraday current and power

An EDI module stacks $N_{\mathrm{cell}}$ alternating **diluting compartments** (filled with mixed-bed IX resin beads) and **concentrating compartments** separated by alternating cation-exchange (CEM) and anion-exchange (AEM) membranes between a single anode and cathode pair. Because the $N_{\mathrm{cell}}$ cell pairs are wired electrically in **series** while flowing hydraulically in **parallel**, every mole of electrons flowing through the external DC circuit drives $1\ \mathrm{eq}$ of cations through EVERY CEM and $1\ \mathrm{eq}$ of anions through EVERY AEM simultaneously!

To remove ionic normality $\Delta C_{\mathrm{eq}} = C_{\mathrm{in,eq}} - C_{\mathrm{out,eq}}$ ($\mathrm{eq/L}$) from total diluate product flow $Q_p$ ($\mathrm{L/s}$) across $N_{\mathrm{cell}}$ cell pairs at Faradaic current efficiency $\eta_{\mathrm{curr}} \in (0, 1]$ (where $1 - \eta_{\mathrm{curr}}$ represents the current deliberately driving water splitting $\mathrm{H_2O} \to \mathrm{H^+} + \mathrm{OH^-}$ to continuously electro-regenerate the resin beads!), **Faraday's law** gives the required DC stack current $I$ ($\mathrm{A}$):

$$
I = \frac{F\,Q_p\,\Delta C_{\mathrm{eq}}}{\eta_{\mathrm{curr}}\,N_{\mathrm{cell}}}, \qquad F = 96{,}485\ \mathrm{C/eq}.
$$

Multiplying stack current $I$ by applied DC stack voltage $V_{\mathrm{stack}}$ ($\mathrm{V}$) gives stack electrical power $P_{\mathrm{EDI}}$ ($\mathrm{W}$) and specific electrical energy consumption $\mathrm{SEC}_{\mathrm{EDI}}$ ($\mathrm{kW\cdot h/m^3}$, with $Q_{p,\mathrm{h}}$ in $\mathrm{m^3/h}$):

$$
P_{\mathrm{EDI}} = I\,V_{\mathrm{stack}}, \qquad \mathrm{SEC}_{\mathrm{EDI}} = \frac{P_{\mathrm{EDI}}}{1000\,Q_{p,\mathrm{h}}}.
$$

## Fully worked example

Size and compare (a) a packed-bed mixed-bed resin column and (b) a continuous EDI stack polishing RO permeate ($Q_p = 1.00\ \mathrm{m^3/h} = 1000\ \mathrm{L/h} = 0.2778\ \mathrm{L/s}$) carrying residual ionic load $C_{\mathrm{in,eq}} = 0.300\ \mathrm{meq/L} = 3.00 \times 10^{-4}\ \mathrm{eq/L}$ (roughly $17.5\ \mathrm{mg/L}$ as $\mathrm{NaCl}$).

1. **Packed-bed IX polisher ($V_{\mathrm{bed}} = 50.0\ \mathrm{L}$, $L_{\mathrm{bed}} = 1.20\ \mathrm{m}$, $L_{\mathrm{MTZ}} = 0.240\ \mathrm{m}$, $q_{\mathrm{tot}} = 1.80\ \mathrm{eq/L}$):**
   - Empty-bed contact time:
     $$
     \mathrm{EBCT} = \frac{50.0\ \mathrm{L}}{1000\ \mathrm{L/h}} = 0.0500\ \mathrm{h} = 3.00\ \mathrm{min}.
     $$
   - Utilization fraction and operating capacity:
     $$
     f_{\mathrm{util}} = 1 - \frac{0.240}{2 \times 1.20} = 1 - 0.100 = 0.900, \qquad q_{\mathrm{op}} = 0.900 \times 1.80 = 1.620\ \mathrm{eq/L}.
     $$
   - Breakthrough bed volumes, volume treated, and continuous runtime:
     $$
     \mathrm{BV}_{\mathrm{bt}} = \frac{1.620}{3.00 \times 10^{-4}} = 5400\ \mathrm{BV}, \qquad V_{\mathrm{bt}} = 5400 \times 50.0 = 270{,}000\ \mathrm{L} = 270.0\ \mathrm{m^3},
     $$
     giving $t_{\mathrm{bt}} = 270.0 / 1.00 = 270.0\ \mathrm{h}$ ($11.25\ \mathrm{days}$ continuous operation before regeneration or swap!). Note that if raw brackish water ($51.3\ \mathrm{meq/L}$) were sent directly without RO, $\mathrm{BV}_{\mathrm{bt}}$ would plunge to $31.6\ \mathrm{BV}$ ($1.58\ \mathrm{h}$ runtime—completely impractical!).

2. **Continuous EDI stack ($Q_p = 1.00\ \mathrm{m^3/h} = 0.2778\ \mathrm{L/s}$, $\Delta C_{\mathrm{eq}} = 0.250\ \mathrm{meq/L} = 2.50 \times 10^{-4}\ \mathrm{eq/L}$, $N_{\mathrm{cell}} = 20$ cell pairs, $\eta_{\mathrm{curr}} = 0.35$, $V_{\mathrm{stack}} = 60.0\ \mathrm{V}$):**
   - Stack DC current:
     $$
     I = \frac{96{,}485 \times (1000 / 3600) \times (2.50 \times 10^{-4})}{0.35 \times 20} = \frac{6.7003}{7.00} = 0.9572\ \mathrm{A}.
     $$
   - Stack DC power and specific electrical energy consumption:
     $$
     P_{\mathrm{EDI}} = 0.9572 \times 60.0 = 57.43\ \mathrm{W}, \qquad \mathrm{SEC}_{\mathrm{EDI}} = \frac{57.43}{1000 \times 1.00} = 0.0574\ \mathrm{kW\cdot h/m^3}.
     $$
   Look how tiny EDI electricity is ($0.057\ \mathrm{kW\cdot h/m^3}$—less than one-tenth of RO pumping SEC!) while eliminating regenerant acid and caustic entirely!

3. **Pure-water versus air-equilibrated resistivity check:**
   Polishing residual ionic conductivity down to $0.0550\ \mu\mathrm{S/cm}$ yields $18.18\ \mathrm{M\Omega\cdot cm}$; even $0.50\ \mathrm{mg/L}$ of dissolved $\mathrm{NaCl}$ ($8.56 \times 10^{-6}\ \mathrm{M}$, $\Lambda_{\mathrm{NaCl}}^0 = 126.4\ \mathrm{S\cdot cm^2/mol}$) adds $\Delta\kappa = 1.08\ \mu\mathrm{S/cm}$, dropping resistivity immediately below $0.88\ \mathrm{M\Omega\cdot cm}$!

## Regimes, assumptions, and non-operational scope boundaries

The Bohart-Adams symmetric MTZ capacity model assumes single-solute or lumped-normality exchange at constant flow; in multi-ion mixtures, resins display selectivity sequences ($\mathrm{Ca^{2+} > Mg^{2+} > Na^+ > H^+}$ on SAC; $\mathrm{SO_4^{2-} > Cl^- > HCO_3^- > SiO_2}$ on SBA), meaning weakly held silica and boron break through first—often before bulk conductivity sensors alarm! Similarly, EDI stacks require strict upstream RO pretreatment (total hardness $< 1.0\ \mathrm{mg/L\ as\ CaCO_3}$, free chlorine $= 0$, dissolved $\mathrm{CO_2}$ controlled) because local high pH at the anion-membrane water-splitting interface precipitates $\mathrm{CaCO_3}$ scale irreversibly inside concentrate spacers. Producing clinical or pharmaceutical **Water for Injection (WFI)** additionally involves endotoxin, total organic carbon (TOC), microbial validation, and pharmacopeial compendial auditing far beyond ionic resistivity. All models in this personal hobby and learning open-source STEM module are AI-assisted original synthetic teaching constructs conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
