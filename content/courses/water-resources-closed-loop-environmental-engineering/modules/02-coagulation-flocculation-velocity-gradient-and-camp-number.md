# Coagulation-Flocculation Velocity Gradient G, Camp Number Gt & Rapid Mixing

## Learning aims

Natural surface waters and reclaimed laboratory greywaters carry colloidal clay minerals, humic organic macromolecules, and microbial cells with diameters between $0.01\ \mu\mathrm{m}$ and $2\ \mu\mathrm{m}$. Because gravitational settling velocities scale with the square of particle diameter (Module 3), individual $0.5\ \mu\mathrm{m}$ colloids require weeks to settle across a one-meter clarifier, and repulsive negative surface charges (zeta potentials typically $-15\ \mathrm{mV}$ to $-35\ \mathrm{mV}$) prevent Brownian collisions from sticking together. Engineered coagulation-flocculation overcomes electrostatic stabilization in two distinct hydraulic stages: an intense **rapid-mix** basin that disperses hydrolyzing metal coagulants (such as aluminum sulfate, alum) in seconds to compress electrical double layers or form sweep-floc hydroxide precipitates, followed by a gentle **flocculation** basin that supplies controlled fluid shear to drive interparticle collisions without ripping apart growing aggregates. This module derives the Camp-Stein root-mean-square velocity gradient $G$, the dimensionless Camp number $Gt$, paddle-drag and impeller shaft power relations, orthokinetic flocculation collision kinetics, and alum-alkalinity stoichiometry.

## Physical regimes of destabilization and tapered flocculation

Colloidal destabilization and aggregation separate cleanly into **coagulation** (chemistry and micro-mixing) and **flocculation** (transport-limited aggregation):
1. **Rapid mixing (coagulation):** Hydrolyzing aluminum or ferric salts react with water within $0.1\ \mathrm{s}$ to $5\ \mathrm{s}$ to form positively charged polymeric hydroxo-complexes and amorphous $\mathrm{Al(OH)_3}(s)$ precipitates. Rapid-mix basins operate at high shear intensity ($G \approx 600\text{ to }1000\ \mathrm{s^{-1}}$) and short hydraulic retention time ($t = V/Q \approx 15\text{ to }60\ \mathrm{s}$) so coagulant disperses uniformly before hydroxide nucleation completes.
2. **Perikinetic versus orthokinetic transport:** Once surface charges are neutralized, submicron particles ($d_p < 1\ \mu\mathrm{m}$) collide primarily by thermal Brownian diffusion (**perikinetic flocculation**), independent of bulk fluid shear. Above $d_p \approx 1\text{ to }2\ \mu\mathrm{m}$, bulk laminar and turbulent velocity gradients dominate collision frequency (**orthokinetic flocculation**), scaling directly with the velocity gradient $G$ and solid volume fraction $\phi$.
3. **Tapered multi-stage flocculation:** Newly formed micro-flocs withstand relatively strong velocity gradients ($G_1 \approx 60\text{ to }80\ \mathrm{s^{-1}}$), accelerating initial aggregation, whereas mature millimeter-scale flocs are fragile porous fractals that shear apart if exposed to excessive strain. Engineers therefore divide flocculation tanks into three baffled compartments in series with progressively stepped-down shear—for instance $G_1 = 70\ \mathrm{s^{-1}}$, $G_2 = 40\ \mathrm{s^{-1}}$, and $G_3 = 20\ \mathrm{s^{-1}}$—preserving a cumulative Camp number $\sum G_k t_k$ in the classic teaching window of $20{,}000$ to $150{,}000$ while preventing aggregate breakup prior to sedimentation.

## Derivation: Camp-Stein velocity gradient G, paddle drag power, and orthokinetic kinetics

### 1. Relating mechanical power dissipation to root-mean-square velocity gradient $G$

In an incompressible Newtonian fluid of dynamic viscosity $\mu$ ($\mathrm{Pa\cdot s}$) occupying a stirred basin of volume $V$ ($\mathrm{m^3}$), viscous energy dissipation per unit volume $\Phi_v$ ($\mathrm{W/m^3}$) arises from local velocity gradients. In simple one-dimensional laminar shear $du/dy$, viscous stress is $\tau = \mu (du/dy)$ and local power dissipated per unit volume is $\tau (du/dy) = \mu (du/dy)^2$. Extending this energy balance to a three-dimensional turbulent mixing tank receiving total mechanical power input $P$ ($\mathrm{W}$), the volume-averaged viscous dissipation rate equals $\overline{\Phi}_v = P / V$. Defining the **Camp-Stein root-mean-square velocity gradient** $G$ ($\mathrm{s^{-1}}$) by setting $\mu G^2 \equiv P / V$ yields

$$
G = \sqrt{\frac{P}{\mu\,V}}.
$$

Notice how viscosity enters inversely under the square root: cold winter water ($5\ ^\circ\mathrm{C}$, $\mu = 1.52 \times 10^{-3}\ \mathrm{Pa\cdot s}$) is $52\%$ more viscous than $20\ ^\circ\mathrm{C}$ water ($\mu = 1.00 \times 10^{-3}\ \mathrm{Pa\cdot s}$), so keeping constant $G$ in cold water requires $52\%$ higher shaft power! Multiplying $G$ by the hydraulic retention time $t = V/Q$ ($\mathrm{s}$) yields the dimensionless **Camp number**:

$$
\mathrm{Ca} = G\,t = \frac{V}{Q}\sqrt{\frac{P}{\mu\,V}} = \frac{1}{Q}\sqrt{\frac{P\,V}{\mu}}.
$$

Physically, $G t$ measures the total cumulative fluid shear strain experienced by an average parcel of water while transiting the basin.

### 2. Mechanical shaft power for flocculator paddles and rapid-mix impellers

For a rotating horizontal or vertical **flocculator paddle** of submerged blade area $A_p$ ($\mathrm{m^2}$) moving through water of density $\rho_w$ ($\mathrm{kg/m^3}$) at tip/centroid velocity $v_p$ ($\mathrm{m/s}$), bulk swirl carries the surrounding water at a fraction $k_{\mathrm{slip}}$ of the paddle speed (typically $k_{\mathrm{slip}} \approx 0.25$, so relative fluid velocity is $v_r = (1 - k_{\mathrm{slip}})\,v_p = 0.75\,v_p$). The quadratic hydrodynamic drag force is $F_D = \frac{1}{2} C_D \rho_w A_p v_r^2$, and the mechanical power transferred into the water is $P = F_D\,v_r$:

$$
P_{\mathrm{paddle}} = \frac{1}{2}\,C_D\,\rho_w\,A_p\,v_r^3.
$$

Because $P_{\mathrm{paddle}} \propto v_r^3$, substituting into $G = \sqrt{P/(\mu V)}$ reveals $G \propto v_r^{3/2}$: doubling paddle rotational speed multiplies power draw by $8\times$ and raises velocity gradient $G$ by $2^{3/2} = 2.828\times$! Similarly, for a baffled **rapid-mix turbine impeller** of diameter $D$ ($\mathrm{m}$), rotational speed $N$ ($\mathrm{rev/s}$), and turbulent dimensionless power number $N_p$ (for example $N_p \approx 5.0$ for a six-blade Rushton flat-blade turbine at $Re_{\mathrm{imp}} = \rho_w N D^2 / \mu > 10^4$), dimensional analysis yields

$$
P_{\mathrm{imp}} = N_p\,\rho_w\,N^3\,D^5.
$$

### 3. First-order orthokinetic flocculation collision kinetics

Consider a suspension of uniform spherical primary particles of diameter $d_p$ and number concentration $N$ ($\mathrm{m^{-3}}$) sheared at uniform gradient $G$. Smoluchowski showed that the orthokinetic collision rate per unit volume scales as $\frac{2}{3} G d_p^3 N^2$. Because solid volume fraction is $\phi = \frac{\pi}{6} d_p^3 N$ (which remains conserved during ideal volume-preserving aggregation), substituting $d_p^3 N = \frac{6}{\pi}\phi$ converts the second-order encounter rate into a pseudo-first-order decay of primary particle count with collision attachment efficiency $\eta_c \in (0, 1]$:

$$
\frac{dN}{dt} = -\frac{4}{\pi}\,\eta_c\,\phi\,G\,N \implies \ln\!\left(\frac{N_0}{N(t)}\right) = \frac{4}{\pi}\,\eta_c\,\phi\,G\,t.
$$

This elegant relation explains why the product $G t$ governs aggregation extent directly—and also why **very low-turbidity waters** (tiny solid volume fraction $\phi$) flocculate sluggishly even at large $Gt$, often requiring extra coagulant dose to precipitate sweep-floc $\mathrm{Al(OH)_3}$ solids that raise $\phi$ artificially!

### 4. Alum coagulation alkalinity stoichiometry

Adding hydrated aluminum sulfate ($\mathrm{Al_2(SO_4)_3 \cdot 14H_2O}$, molar mass $594.4\ \mathrm{g/mol}$) into bicarbonate-buffered water precipitates amorphous aluminum hydroxide according to

$$
\mathrm{Al_2(SO_4)_3 \cdot 14H_2O} + 6\,\mathrm{HCO_3^-} \longrightarrow 2\,\mathrm{Al(OH)_3}(s) + 3\,\mathrm{SO_4^{2-}} + 6\,\mathrm{CO_2} + 14\,\mathrm{H_2O}.
$$

Each mole of alum ($594.4\ \mathrm{g}$) consumes $6\ \mathrm{eq}$ of bicarbonate alkalinity, equivalent to $6 \times 50.045 = 300.27\ \mathrm{g\ as\ CaCO_3}$ (or $3 \times 100.09\ \mathrm{g}$). Dividing gives the stoichiometric alkalinity consumption factor:

$$
\Delta \mathrm{Alk}_{\mathrm{CaCO_3}} = D_{\mathrm{alum}} \times \frac{3\,M_{\mathrm{CaCO_3}}}{M_{\mathrm{alum}}} = D_{\mathrm{alum}} \times \frac{300.27}{594.4} = 0.5052\,D_{\mathrm{alum}}.
$$

Thus every $1.0\ \mathrm{mg/L}$ of alum consumes $0.505\ \mathrm{mg/L\ as\ CaCO_3}$ of alkalinity and releases dissolved $\mathrm{CO_2}$, depressing pH. If raw water alkalinity is exhausted, $\mathrm{pH}$ crashes below $5.5$, aluminum dissolves into toxic soluble $\mathrm{Al^{3+}}$ rather than precipitating $\mathrm{Al(OH)_3}(s)$, and turbidity removal fails unless supplemental alkalinity (lime or soda ash) is co-dosed.

## Fully worked example

Size and audit a synthetic two-stage pretreatment train treating $Q = 0.040\ \mathrm{m^3/s}$ ($144\ \mathrm{m^3/h}$) of $20\ ^\circ\mathrm{C}$ turbid surface water ($\rho_w = 998\ \mathrm{kg/m^3}$, $\mu = 0.00100\ \mathrm{Pa\cdot s}$, raw alkalinity $150.0\ \mathrm{mg/L\ as\ CaCO_3}$) dosed with $D_{\mathrm{alum}} = 45.0\ \mathrm{mg/L}$.

1. **Rapid-mix basin ($V_{\mathrm{rm}} = 1.20\ \mathrm{m^3}$, shaft power imparted to fluid $P_{\mathrm{rm}} = 864.0\ \mathrm{W}$):**
   - Hydraulic retention time: $t_{\mathrm{rm}} = V_{\mathrm{rm}} / Q = 1.20 / 0.040 = 30.0\ \mathrm{s}$.
   - Velocity gradient and Camp number:
     $$
     G_{\mathrm{rm}} = \sqrt{\frac{864.0}{0.00100 \times 1.20}} = \sqrt{720{,}000} = 848.5\ \mathrm{s^{-1}}, \qquad (Gt)_{\mathrm{rm}} = 848.5 \times 30.0 = 25{,}456.
     $$
   Both $G_{\mathrm{rm}} \approx 850\ \mathrm{s^{-1}}$ and $t_{\mathrm{rm}} = 30\ \mathrm{s}$ sit squarely in the standard rapid-mix dispersion regime.

2. **Paddle flocculation basin ($V_{\mathrm{floc}} = 72.0\ \mathrm{m^3}$, total paddle area $A_p = 4.50\ \mathrm{m^2}$, drag coefficient $C_D = 1.80$, paddle centroid velocity $v_p = 0.60\ \mathrm{m/s}$, slip factor $k_{\mathrm{slip}} = 0.25$):**
   - Hydraulic retention time: $t_{\mathrm{floc}} = 72.0 / 0.040 = 1800\ \mathrm{s}$ ($30.0\ \mathrm{min}$).
   - Relative water velocity: $v_r = (1 - 0.25)(0.60) = 0.450\ \mathrm{m/s}$.
   - Mechanical power transferred to water:
     $$
     P_{\mathrm{paddle}} = 0.5(1.80)(998)(4.50)(0.450)^3 = 4041.9 \times 0.091125 = 368.32\ \mathrm{W}.
     $$
   - Velocity gradient and Camp number:
     $$
     G_{\mathrm{floc}} = \sqrt{\frac{368.32}{0.00100 \times 72.0}} = \sqrt{5115.6} = 71.52\ \mathrm{s^{-1}}, \qquad (Gt)_{\mathrm{floc}} = 71.52 \times 1800 = 128{,}741.
     $$
   Notice the dramatic contrast: moving from rapid mix ($849\ \mathrm{s^{-1}}$) to flocculation ($71.5\ \mathrm{s^{-1}}$) lowers shear intensity by $11.9\times$ while raising cumulative strain $Gt$ by $5.1\times$! In practice, splitting this $72\ \mathrm{m^3}$ tank into three $24\ \mathrm{m^3}$ tapered zones ($G_1 \approx 72$, $G_2 \approx 45$, $G_3 \approx 22\ \mathrm{s^{-1}}$) would reduce final-stage floc shear while keeping total $\sum G_k t_k \approx 83{,}400$.

3. **Alum alkalinity consumption and residual buffer check:**
   $$
   \Delta \mathrm{Alk}_{\mathrm{CaCO_3}} = 45.0 \times \frac{300.27}{594.4} = 22.73\ \mathrm{mg/L\ as\ CaCO_3}.
   $$
   Residual alkalinity remains $150.0 - 22.73 = 127.3\ \mathrm{mg/L\ as\ CaCO_3}$, leaving an ample carbonate buffer so pH stays near optimal $\mathrm{Al(OH)_3}$ sweep-floc precipitation ($\mathrm{pH} \approx 6.5\text{ to }7.2$).

4. **Orthokinetic primary-particle aggregation check:**
   With solid volume fraction $\phi = 1.50 \times 10^{-4}$ and collision attachment efficiency $\eta_c = 0.20$ at $(Gt)_{\mathrm{floc}} = 128{,}741$:
   $$
   \ln\!\left(\frac{N_0}{N}\right) = \frac{4}{\pi}(0.20)(1.50 \times 10^{-4})(128{,}741) = 4.918 \implies \frac{N}{N_0} = e^{-4.918} = 0.00731,
   $$
   corresponding to $99.27\%$ incorporation of free primary colloids into settleable flocs (before accounting for turbulent shear breakup).

## Regimes, assumptions, and non-operational scope boundaries

The Camp-Stein global average $G$ idealizes turbulent mixing as spatially homogeneous viscous dissipation. In reality, local energy dissipation rates near Rushton turbine blades exceed the tank average by $10\times$ to $50\times$, so large fragile flocs passing through the impeller swept zone suffer shear erosion even when tank-averaged $G$ looks mild; this is why full-scale flocculation relies on low-shear hydrofoils or slow-moving wide paddles ($v_p \le 0.75\ \mathrm{m/s}$) rather than tiny high-RPM propellers. Furthermore, real coagulation chemistry depends sensitively on natural organic matter (NOM), temperature, pH-dependent aluminum speciation, and jar-test empirical dosing curves rather than single-reaction stoichiometry alone. All numerical models and basin examples in this personal hobby and learning open-source STEM module are AI-assisted original synthetic educational exercises conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
