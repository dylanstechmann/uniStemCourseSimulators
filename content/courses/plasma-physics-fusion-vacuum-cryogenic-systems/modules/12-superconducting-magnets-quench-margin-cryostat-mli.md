# Superconducting Magnets (NbTi, Nb₃Sn, REBCO), Quench Enthalpy Margin & 4.2 K / 20 K Cryostat MLI Heat Loads

## Learning aims

Copper electromagnets generating $9$–$12\ \mathrm{T}$ across a multi-meter fusion torus would dissipate hundreds of megawatts of continuous $I^2 R$ Joule waste heat—devouring a power plant's entire electrical output before producing a single net watt! Continuous high-field magnetic confinement therefore depends absolutely on **type-II superconducting magnets** operating with zero DC electrical resistance inside evacuated multi-layer-insulated **cryostats**. Yet superconductivity is fragile: crossing the 3D critical surface $(T_c, B_{c2}, J_c)$ anywhere along a single millimeter of winding triggers a **thermal quench**, dumping gigajoules of stored magnetic energy rapidly into localized resistive copper stabilizer unless fast quench detection and external dump resistors extract the current safely! Simultaneously, every watt of thermal leak entering a $4.2\ \mathrm{K}$ liquid-helium magnet demands roughly **$350\ \mathrm{W}$ of room-temperature wall-plug refrigeration power** via the Second Law of Thermodynamics (`thermodynamics`)! This module contrasts $\mathrm{NbTi}$, $\mathrm{Nb_3Sn}$, and $\mathrm{REBCO}$ high-temperature superconducting (HTS) critical surfaces, computes **current-sharing temperature margin** ($\Delta T_{\mathrm{marg}}$), **dump-resistor decay time** ($\tau_{\mathrm{dump}}$), and **adiabatic quench hot-spot energy density** ($e_{\mathrm{quench}}$), derives **multi-layer insulation (MLI) radiative shielding** (`heat-mass-transfer`), and quantifies the dramatic **$4.2\ \mathrm{K}$ versus $20\ \mathrm{K}$ Carnot cryoplant leverage** governing Link 4 of the Week 13 capstone.

## Type-II superconducting conductors and critical-surface trade-offs

Every practical high-field magnet conductor is a composite cable embedding microscopic superconducting filaments or thin-film tape inside a high-conductivity normal-metal **copper stabilizer** (carrying current safely during a quench) reinforced by stainless-steel or nickel-alloy structural conduit (resisting $30$–$60\ \mathrm{MPa}$ Lorentz hoop stresses, Module 4):

| Superconductor family | Critical $T_c$ (at $0\ \mathrm{T}$) | Practical peak coil field | Typical $T_{\mathrm{op}}$ | Key mechanical & quench engineering trade-off |
|---|---|---|---|---|
| $\mathrm{NbTi}$ (LTS alloy) | $9.2\ \mathrm{K}$ | $\le 8$–$9\ \mathrm{T}$ | $4.2\ \mathrm{K}$ (or $1.9\ \mathrm{K}$) | Ductile, inexpensive, fast normal-zone propagation; low field & low $T_{\mathrm{op}}$ |
| $\mathrm{Nb_3Sn}$ (LTS A15 intermetallic) | $18.3\ \mathrm{K}$ | $11$–$15\ \mathrm{T}$ | $4.2$–$4.5\ \mathrm{K}$ | Higher field (ITER TF coils); extremely strain-sensitive brittle wind-and-react |
| $\mathrm{REBCO}$ (2G HTS coated tape) | $\sim 92\ \mathrm{K}$ | $18$–$25+\ \mathrm{T}$ | $10$–$20\ \mathrm{K}$ | Huge $B$ & $\Delta T_{\mathrm{marg}}$, $6\times$ lower Carnot cryo power; very slow quench propagation! |

Notice the subtle quench paradox comparing low-temperature superconductors (LTS, $4.2\ \mathrm{K}$) against $\mathrm{REBCO}$ HTS ($20\ \mathrm{K}$)! At $20\ \mathrm{K}$, metal lattice heat capacity $C_p \propto T^3$ (Debye law) is roughly **$50\times$ larger** than at $4.2\ \mathrm{K}$, giving $\mathrm{REBCO}$ enormous enthalpy stability against tiny micro-disturbances (such as conductor micro-slips)—yet if a real hot spot *does* turn normal, that same high heat capacity makes the **normal-zone propagation velocity (NZPV)** $100\times$ slower ($\sim\mathrm{cm/s}$ vs. $\sim 10\ \mathrm{m/s}$ in LTS!), concentrating intense Joule heat locally before voltage taps notice unless optical-fiber or non-insulated turn-to-turn protection is engineered!

## Derivation: quench margin, dump-resistor dynamics, MLI shielding, and Carnot cryoplant power

### 1. Temperature margin, stored energy, dump time constant, and adiabatic quench heating

At operating transport current $I_{\mathrm{op}}$ and local peak magnetic field $B_{\mathrm{peak}}$, the conductor remains superconducting up to its **current-sharing temperature** $T_{\mathrm{cs}}(I_{\mathrm{op}}, B_{\mathrm{peak}}) < T_c(B_{\mathrm{peak}})$. The static thermal buffer against perturbations is the **operating temperature margin**:

$$
\Delta T_{\mathrm{marg}} = T_{\mathrm{cs}} - T_{\mathrm{op}}.
$$

When a quench is detected in a coil of self-inductance $L$ carrying current $I_0$ (stored magnetic energy $E_{\mathrm{mag}} = \frac{1}{2} L I_0^2$), an external protection switch diverts current through a room-temperature **dump resistor** $R_{\mathrm{dump}}$. Solving the series $LR$ circuit ODE $L\,(dI/dt) + R_{\mathrm{dump}} I = 0$ yields exponential current decay $I(t) = I_0 e^{-t / \tau_{\mathrm{dump}}}$ with **dump time constant** $\tau_{\mathrm{dump}}$ and **peak terminal dump voltage** $V_{\max}$:

$$
\tau_{\mathrm{dump}} = \frac{L}{R_{\mathrm{dump}}}, \qquad V_{\max} = I_0\,R_{\mathrm{dump}} = \frac{I_0\,L}{\tau_{\mathrm{dump}}} = \frac{2\,E_{\mathrm{mag}}}{I_0\,\tau_{\mathrm{dump}}}.
$$

Notice the sharp engineering trade-off: shrinking $\tau_{\mathrm{dump}}$ (raising $R_{\mathrm{dump}}$) limits hot-spot heating yet spikes $V_{\max}$ proportionally—risking high-voltage Paschen arc breakdown inside cryogenic helium gas! During an effective adiabatic quench exposure time $t_{\mathrm{dump}}$ (covering detection latency plus exponential current decay integral $\int_0^\infty (I(t)/I_0)^2\,dt = \tau_{\mathrm{dump}}/2$), all current transfers into the normal-metal copper stabilizer at winding-pack current density $J_{\mathrm{wp}}$ ($\mathrm{A/mm^2} = 10^6\ \mathrm{A/m^2}$) and effective copper resistivity $\rho_{\mathrm{Cu}}$ ($\mathrm{n\Omega\cdot m} = 10^{-9}\ \Omega\cdot\mathrm{m}$). Multiplying Joule volumetric heating power $\rho_{\mathrm{Cu}} J_{\mathrm{wp}}^2$ ($\mathrm{W/m^3}$) by $t_{\mathrm{dump}}$ and converting $\mathrm{J/m^3}$ to $\mathrm{J/cm^3}$ ($\times 10^{-6}$) yields the exact **adiabatic quench hot-spot energy density**:

$$
e_{\mathrm{quench}}\ (\mathrm{J/cm^3}) = 10^{-6}\,\left(10^{-9}\,\rho_{\mathrm{Cu,n\Omega\cdot m}}\right)\left(10^6\,J_{\mathrm{wp,A/mm^2}}\right)^2 t_{\mathrm{dump}} = 10^{-3}\,\rho_{\mathrm{Cu,n\Omega\cdot m}}\,J_{\mathrm{wp}}^2\,t_{\mathrm{dump}}.
$$

Keeping $e_{\mathrm{quench}} \le 250\ \mathrm{J/cm^3}$ bounds the adiabatic copper hot-spot temperature below roughly $150$–$200\ \mathrm{K}$ (preventing differential thermal-expansion cracking and insulation charring!).

### 2. Multi-Layer Insulation (MLI) radiative shielding

Inside an evacuated cryostat ($\mathrm{Kn} \gg 1$ so residual gas conduction is negligible), thermal radiation between a warm outer vacuum shell at $T_h$ and a cold inner surface at $T_c$ obeys Stefan–Boltzmann transfer. Interposing $N$ floating, thin, double-sided aluminized-Mylar reflective shields of effective emissivity $\varepsilon_{\mathrm{eff}} = \varepsilon / (2 - \varepsilon)$ forces identical net radiative flux $q_{\mathrm{MLI}}$ across all $N + 1$ consecutive gaps in series ($q_{\mathrm{MLI}} = \varepsilon_{\mathrm{eff}}\sigma(T_k^4 - T_{k+1}^4)$ for $k = 0, \dots, N$). Summing $T_k^4 - T_{k+1}^4$ telescopes every intermediate shield temperature cleanly:

$$
(N + 1)\,q_{\mathrm{MLI}} = \varepsilon_{\mathrm{eff}}\,\sigma\left(T_h^4 - T_c^4\right) \quad \implies \quad q_{\mathrm{MLI}} = \frac{\varepsilon_{\mathrm{eff}}\,\sigma\left(T_h^4 - T_c^4\right)}{N + 1},
$$

where $\sigma = 5.67037 \times 10^{-8}\ \mathrm{W/(m^2\cdot K^4)}$. Notice how interposing an intermediate **$77\ \mathrm{K}$ liquid-nitrogen or cryocooler thermal shield** between $300\ \mathrm{K}$ and $4.2\ \mathrm{K}$ exploits the fourth power $T^4$ dramatically: $(77/300)^4 = 0.00434$, slashing radiative heat flux arriving at the $4.2\ \mathrm{K}$ cold mass by more than **$200\times$**!

### 3. Carnot cryoplant wall-plug electrical power ($P_{\mathrm{cryo}}$)

Total cold-mass thermal load sums radiative MLI flux across cold surface area $A_{\mathrm{MLI}}$ plus solid structural-support, current-lead, and nuclear-heating conduction loads $\dot{Q}_{\mathrm{cond}}$: $\dot{Q}_{\mathrm{cold}} = q_{\mathrm{MLI}} A_{\mathrm{MLI}} + \dot{Q}_{\mathrm{cond}}$. By the Second Law of Thermodynamics, an ideal Carnot refrigerator lifting $\dot{Q}_{\mathrm{cold}}$ from $T_{\mathrm{op}}$ to ambient $T_{\mathrm{amb}} = 300.0\ \mathrm{K}$ requires minimum work $\dot{Q}_{\mathrm{cold}}(T_{\mathrm{amb}} - T_{\mathrm{op}})/T_{\mathrm{op}}$. Accounting for real cryoplant fraction-of-Carnot mechanical efficiency $\eta_{\mathrm{cryo}}$ ($\approx 0.20$ at $4.2\ \mathrm{K}$, $\approx 0.25$ at $20\ \mathrm{K}$) yields total **cryoplant wall-plug electrical power**:

$$
P_{\mathrm{cryo}} = \frac{\dot{Q}_{\mathrm{cold}}}{\eta_{\mathrm{cryo}}}\left(\frac{T_{\mathrm{amb}} - T_{\mathrm{op}}}{T_{\mathrm{op}}}\right).
$$

Evaluate the specific wall-plug multiplier $(T_{\mathrm{amb}} - T_{\mathrm{op}})/(\eta_{\mathrm{cryo}} T_{\mathrm{op}})$! At $T_{\mathrm{op}} = 20.0\ \mathrm{K}$ ($\eta_{\mathrm{cryo}} = 0.25$), lifting $1\ \mathrm{W}$ costs $56.0\ \mathrm{W}$ of electricity; at $T_{\mathrm{op}} = 4.20\ \mathrm{K}$ ($\eta_{\mathrm{cryo}} = 0.20$), lifting that **exact same $1\ \mathrm{W}$** costs **$352.1\ \mathrm{W}$** of electricity—a crushing **$6.29\times$ Carnot penalty**!

## Fully worked example

Evaluate quench heating, dump-resistor timing, MLI shielding, and $20\ \mathrm{K}$ versus $4.2\ \mathrm{K}$ Carnot cryoplant loads across synthetic magnet benchmarks ($\sigma = 5.67037 \times 10^{-8}\ \mathrm{W/(m^2\cdot K^4)}$, $T_{\mathrm{amb}} = 300.0\ \mathrm{K}$).

1. **Adiabatic quench hot-spot energy density ($J_{\mathrm{wp}} = 110.0\ \mathrm{A/mm^2}$, $\rho_{\mathrm{Cu}} = 1.00\ \mathrm{n\Omega\cdot m}$, $t_{\mathrm{dump}} = 12.0\ \mathrm{s}$):**

$$
e_{\mathrm{quench}} = 10^{-3}\,(1.00)\,(110.0)^2\,(12.0) = 145.2\ \mathrm{J/cm^3} \le 250.0\ \mathrm{J/cm^3}.
$$

   Contrast aggressive $4.2\ \mathrm{K}$ candidate `P_TOK_4` ($J_{\mathrm{wp}} = 155.0\ \mathrm{A/mm^2}$, $t_{\mathrm{dump}} = 13.0\ \mathrm{s}$): $e_{\mathrm{quench}} = 10^{-3}(1.00)(155.0)^2(13.0) = 312.3\ \mathrm{J/cm^3} > 250.0\ \mathrm{J/cm^3}$—failing the quench screen badly because of quadratic $J_{\mathrm{wp}}^2$ escalation!

2. **Dump-resistor decay time constant ($L = 12.0\ \mathrm{H}$, $R_{\mathrm{dump}} = 0.800\ \Omega$):**

$$
\tau_{\mathrm{dump}} = \frac{12.0\ \mathrm{H}}{0.800\ \Omega} = 15.0\ \mathrm{s}.
$$

   At $I_0 = 20{,}000\ \mathrm{A}$, stored energy is $E_{\mathrm{mag}} = \frac{1}{2}(12.0)(20{,}000)^2 = 2.40\ \mathrm{GJ}$ and peak dump voltage is $V_{\max} = I_0 R_{\mathrm{dump}} = 16.0\ \mathrm{kV}$.

3. **MLI radiative heat flux ($N = 30$ floating shields, $\varepsilon_{\mathrm{eff}} = 0.030$, $T_h = 300.0\ \mathrm{K}$, $T_c = 77.0\ \mathrm{K}$):**

$$
q_{\mathrm{MLI}} = \frac{(0.030)(5.67037 \times 10^{-8})\left(300.0^4 - 77.0^4\right)}{30 + 1} = \frac{(1.70111 \times 10^{-9})(8.06485 \times 10^9)}{31} = 0.4426\ \mathrm{W/m^2}.
$$

   Without those $30$ reflective layers, blackbody radiation across $300 \to 77\ \mathrm{K}$ would dump $457\ \mathrm{W/m^2}$—over $1000\times$ larger!

4. **Carnot cryoplant electrical power at $20.0\ \mathrm{K}$ versus $4.20\ \mathrm{K}$ ($\dot{Q}_{\mathrm{cold}} = 56{,}000\ \mathrm{W}$):**
   - At $20.0\ \mathrm{K}$ ($\mathrm{REBCO}$ HTS, $\eta_{\mathrm{cryo}} = 0.250$, matching `R_TOK_1`):

$$
P_{\mathrm{cryo}}(20\ \mathrm{K}) = \frac{56{,}000}{0.250}\left(\frac{300.0 - 20.0}{20.0}\right) \times 10^{-6} = 3.136\ \mathrm{MW}.
$$

   - Shifting that exact same $56{,}000\ \mathrm{W}$ cold load down to $4.20\ \mathrm{K}$ ($\mathrm{Nb_3Sn}$/$\mathrm{NbTi}$ LTS, $\eta_{\mathrm{cryo}} = 0.200$):

$$
P_{\mathrm{cryo}}(4.2\ \mathrm{K}) = \frac{56{,}000}{0.200}\left(\frac{300.0 - 4.20}{4.20}\right) \times 10^{-6} = 19.72\ \mathrm{MW}.
$$

   Operating at $20\ \mathrm{K}$ saves $16.6\ \mathrm{MW}$ of continuous recirculating electrical power on the exact same cryostat heat leak!

## Regimes, assumptions, and non-operational scope boundaries

Real MLI performance degrades sharply if blankets are compressed tightly (adding solid spacer conduction between layers) or if cryostat vacuum deteriorates above $10^{-2}\ \mathrm{Pa}$ (turning on residual gas thermal conduction, often pushing real effective $q_{\mathrm{MLI}}$ to $1$–$2\ \mathrm{W/m^2}$ as modeled in Capstone Link 4!). Likewise, real magnet quench design integrates temperature-dependent copper resistivity $\rho(T, B)$ and volumetric heat capacity $C_p(T)$ via the adiabatic MIITs integral $\int J^2\,dt = \int_{T_{\mathrm{op}}}^{T_{\max}} (C_p(T)/\rho(T))\,dT$, and includes detailed quench-venting and ASME cryostat burst-disk protection. All superconducting magnet and cryostat calculations in this personal hobby and learning open-source STEM module are `synthetic-original` educational constructs developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no liquid-helium/liquid-nitrogen oxygen-deficiency hazard (ODH) or quench-venting operational clearance, high-voltage electrical safety approval, ASME pressure/cryostat vessel certification, strong-magnetic-field occupational sign-off, PE stamp, university academic credit, or HR credentialing**.
