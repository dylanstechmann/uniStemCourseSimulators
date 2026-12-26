# Plasma-Wall Interactions, Bohm Sheath Criterion, Divertor Heat Flux & Sputtering/Tritium-Breeding Energy Budgets

## Learning aims

Every confined plasma eventually meets solid matter: an RF sputtering target, a Langmuir probe tip, or the actively cooled tungsten divertor plates of a toroidal fusion device. Within a few Debye lengths of any material surface, macroscopic quasineutrality breaks down violently. Because thermal electrons race dozens of times faster than heavy ions ($v_{\mathrm{th},e} / v_{\mathrm{th},i} \sim \sqrt{m_i / m_e} \gg 1$), any electrically floating wall initially receives an overwhelming flood of electrons, rapidly charging **negative** until an electrostatic boundary layer—the **Debye sheath**—repels almost all incoming electrons while accelerating positive ions violently into the surface! Simultaneously, exhausting hundreds of megawatts of alpha heating across narrow scrape-off-layer (SOL) magnetic channels threatens to melt solid targets unless impurity radiation dissipates most power upstream. This module derives the **Bohm sheath entrance criterion** ($u_i \ge c_s$) and **floating wall potential** ($\phi_f$), quantifies **divertor heat flux** ($q_{\mathrm{div}}$) and **radiative detachment** fractions, connects sheath ion impact energy to **physical sputtering thresholds**, and performs unclassified **tritium burn-mass and lithium-blanket energy bookkeeping** connecting directly to Links 2 and 5 of the Week 13 capstone.

## Plasma boundary layers: presheath, Debye sheath, and divertor detachment

Where open scrape-off-layer (SOL) magnetic field lines intersect a solid wall or divertor target, the plasma transitions across two nested electrostatic layers:

1. **Quasineutral presheath (thickness $\sim$ ion mean free path $\lambda_{\mathrm{mfp}}$ or connection length $L_\parallel$):** A weak electric field drops potential gently by $\Delta\phi_{\mathrm{pre}} \approx -k_B T_e / (2e)$, accelerating initially sluggish ions up to the **ion acoustic speed** $c_s$ while keeping $n_e \approx n_i$ and dropping plasma density at the sheath edge to $n_s \approx n_0 \exp(-1/2) \approx 0.606\,n_0$.
2. **Non-neutral collisionless Debye sheath (thickness $\sim 3$–$10\,\lambda_D$):** Potential plunges steeply by several times $k_B T_e / e$ down to the negative wall potential $\phi_w$. Electrons follow Boltzmann decay ($n_e \ll n_i$), leaving a net positive ion space-charge shield that screens the negative wall from the bulk plasma while accelerating ions to kinetic impact energy $E_{\mathrm{imp}} \approx Z_i e |\phi_w| + 2 k_B T_i \approx 5 k_B T_e$!

Because steady actively cooled plasma-facing materials (such as water- or helium-cooled tungsten monoblocks) face a severe steady thermal-stress and critical-heat-flux ceiling near **$q_{\mathrm{div}} \le 10.0\ \mathrm{MW/m^2}$** (whereas unmitigated SOL power fluxes can exceed $25$–$50\ \mathrm{MW/m^2}$!), modern tokamaks inject controlled trace low/mid-$Z$ seeding gases (such as nitrogen, neon, or argon) into the divertor leg to radiate $60\%$–$80\%$ of $P_{\mathrm{trans}}$ isotropically as ultraviolet photons onto the broad chamber walls—a regime called **radiative divertor detachment** that simultaneously cuts target heat flux AND lowers edge $T_e$ below the tungsten physical sputtering threshold!

## Derivation: Bohm criterion, floating potential, divertor flux, and tritium burn-mass bookkeeping

### 1. Bohm sheath entrance criterion ($u_i \ge c_s$)

Model a 1D collisionless, planar, steady sheath starting at $x = 0$ (sheath edge: $\phi(0) = 0$, $n_e(0) = n_i(0) = n_s$, cold ions entering with drift speed $u_0 > 0$) and ending at a negatively biased wall at $x = x_w$ ($\phi < 0$). Inside the sheath, electron density decays exponentially while steady ion flux conservation ($n_i(x) u_i(x) = n_s u_0$) and energy conservation ($\frac{1}{2} m_i u_i^2 + e\phi = \frac{1}{2} m_i u_0^2$) yield:

$$
n_e(\phi) = n_s\,\exp\!\left(\frac{e\phi}{k_B T_e}\right), \qquad n_i(\phi) = n_s\left(1 - \frac{2 e \phi}{m_i u_0^2}\right)^{-1/2}.
$$

Substituting $n_i(\phi) - n_e(\phi)$ into Poisson's equation $\frac{d^2\phi}{dx^2} = -\frac{e}{\varepsilon_0}[n_i(\phi) - n_e(\phi)]$, multiplying by $d\phi/dx$, and integrating from $x = 0$ ($\phi = 0, d\phi/dx = 0$) gives the Sagdeev potential condition $\frac{1}{2}(d\phi/dx)^2 \ge 0$, which requires $n_i(\phi) \ge n_e(\phi)$ immediately inside the sheath as $\phi \to 0^-$! Expanding both densities to first order in small negative potential $\phi < 0$:

$$
n_i(\phi) \approx n_s\left(1 + \frac{e\phi}{m_i u_0^2}\right) \ge n_e(\phi) \approx n_s\left(1 + \frac{e\phi}{k_B T_e}\right).
$$

Because $e\phi < 0$, dividing both sides by $e\phi$ reverses the inequality sign, yielding the **Bohm sheath criterion** (generalized for warm ions with polytropic index $\gamma_i$):

$$
\frac{1}{m_i u_0^2} \le \frac{1}{k_B T_e} \quad \implies \quad u_0 \ge c_s = \sqrt{\frac{k_B T_e}{m_i}} \qquad \left(\text{warm ions: } c_s = \sqrt{\frac{k_B(T_e + \gamma_i T_i)}{m_i}}\right).
$$

Physically, if ions entered subsonically ($u_0 < c_s$), ion density would drop *faster* than Boltzmann electron density as $\phi$ turns negative, destroying the positive space-charge layer needed to monotonically shield the negative wall!

### 2. Floating wall potential ($\phi_f$)

An electrically insulated (floating) wall collects zero net electrical current at steady state, requiring incoming ion flux $\Gamma_i = n_s c_s$ to balance random one-way Maxwellian electron flux $\Gamma_e = \frac{1}{4} n_s \bar{v}_e \exp(e\phi_f / (k_B T_e))$, where $\bar{v}_e = \sqrt{8 k_B T_e / (\pi m_e)}$:

$$
n_s\,\sqrt{\frac{k_B T_e}{m_i}} = \frac{1}{4}\,n_s\,\sqrt{\frac{8\,k_B T_e}{\pi\,m_e}}\,\exp\!\left(\frac{e\phi_f}{k_B T_e}\right) = n_s\,\sqrt{\frac{k_B T_e}{2\pi\,m_e}}\,\exp\!\left(\frac{e\phi_f}{k_B T_e}\right).
$$

Solving explicitly for the **floating wall potential** $\phi_f$ relative to the sheath edge gives

$$
\phi_f = -\frac{k_B T_e}{2\,e}\,\ln\!\left(\frac{m_i}{2\pi\,m_e}\right).
$$

For deuterium ($m_D / m_e = 3671$), $\frac{1}{2}\ln(3671 / (2\pi)) = \frac{1}{2}\ln(584.3) = 3.185$, so the floating wall sits roughly **$3.2\,T_{e,\mathrm{eV}}$ negative** relative to the sheath edge (and $\approx 3.7\,T_{e,\mathrm{eV}}$ below bulk plasma potential after adding the presheath drop)! Ions falling through that sheath gain $\sim 3.2\,e T_{e,\mathrm{eV}}$ of directed kinetic energy—directly setting the energy threshold for knocking wall atoms loose via **physical sputtering** ($E_{\mathrm{th}} \approx 200\ \mathrm{eV}$ for $\mathrm{D}^+$ on tungsten vs. $\sim 30\ \mathrm{eV}$ on carbon!).

### 3. Divertor surface heat flux ($q_{\mathrm{div}}$) and unclassified tritium-breeding energy/mass accounting

When conductive/convective exhaust power $P_{\mathrm{trans}}$ leaves the core across the separatrix and a fraction $f_{\mathrm{rad,div}}$ radiates harmlessly inside the divertor chamber prior to plate contact, steady wetted surface heat flux across effective divertor strike-point footprint area $A_{\mathrm{div}}$ is

$$
q_{\mathrm{div}}\ (\mathrm{MW/m^2}) = \frac{(1 - f_{\mathrm{rad,div}})\,P_{\mathrm{trans}}}{A_{\mathrm{div}}}, \qquad f_{\mathrm{rad,min}} = 1 - \frac{q_{\mathrm{div,max}}\,A_{\mathrm{div}}}{P_{\mathrm{trans}}}.
$$

Meanwhile, every single D–T fusion event consumes one tritium nucleus ($\mathrm{T}$, atomic mass $M_T = 3.016\ \mathrm{g/mol}$) and releases $E_{\mathrm{DT}} = 17.6\ \mathrm{MeV}$ ($2.8198 \times 10^{-12}\ \mathrm{J}$). Pure unclassified mass conservation gives the daily tritium burn mass at steady fusion power $P_{\mathrm{fus}}$:

$$
\dot{m}_T\ (\mathrm{g/day}) = \left(\frac{P_{\mathrm{fus}}}{E_{\mathrm{DT}}}\right)\frac{M_T}{N_A}\,(86{,}400\ \mathrm{s/day}) \approx 153.4\ \mathrm{g/day}\text{ per }\mathrm{GW_{fus}}.
$$

Because terrestrial natural tritium inventories are negligible, a D–T power plant surrounds the vacuum vessel with a lithium-bearing blanket capturing the $14.08\ \mathrm{MeV}$ fusion neutron via exothermic ${}^6\mathrm{Li} + n \to {}^4\mathrm{He} + \mathrm{T} + 4.78\ \mathrm{MeV}$ (and endothermic ${}^7\mathrm{Li}$ breakup), both regenerating replacement tritium ($\mathrm{TBR} > 1.05$ required to cover decay and extraction losses) AND boosting total neutron thermal power by the **blanket energy multiplication factor** $M_{\mathrm{blk}} \approx 1.15$ (used directly in Capstone Link 5: $P_{\mathrm{th}} = M_{\mathrm{blk}}(0.80 P_{\mathrm{fus}}) + 0.20 P_{\mathrm{fus}} + P_{\mathrm{aux}}$)!

## Fully worked example

Quantify sheath speeds, floating potential, divertor detachment, and daily tritium burn mass across synthetic edge-plasma and reactor conditions ($e = 1.60217663 \times 10^{-19}\ \mathrm{C}$, $m_D = 3.344 \times 10^{-27}\ \mathrm{kg}$, $m_D / m_e = 3671$, $N_A = 6.02214 \times 10^{23}\ \mathrm{mol^{-1}}$).

1. **Bohm ion acoustic speed ($T_e = 50.0\ \mathrm{eV}$, cold deuterium ions $T_i = 0$):**

$$
c_s = \sqrt{\frac{e\,T_{e,\mathrm{eV}}}{m_D}} = \sqrt{\frac{(1.60218 \times 10^{-19})(50.0)}{3.344 \times 10^{-27}}} = 4.895 \times 10^4\ \mathrm{m/s} = 48.95\ \mathrm{km/s}.
$$

   Quadrupling edge electron temperature to $T_e = 200.0\ \mathrm{eV}$ doubles Bohm entry speed to $c_s = 97.89\ \mathrm{km/s}$!

2. **Floating sheath potential magnitude ($T_e = 50.0\ \mathrm{eV}$, deuterium plasma):**

$$
|\phi_f| = \frac{50.0\ \mathrm{V}}{2}\,\ln\!\left(\frac{3671}{2\pi}\right) = 25.0\,\ln(584.26) = 25.0 \times 6.3703 = 159.3\ \mathrm{V}.
$$

   Incoming $\mathrm{D}^+$ ions therefore impact a floating tungsten plate near $159\ \mathrm{eV}$ (plus thermal ion energy)—right on the threshold of physical sputtering, showing why cooling the divertor edge below $T_e \lesssim 10\ \mathrm{eV}$ via detachment suppresses tungsten erosion dramatically!

3. **Divertor surface heat flux and minimum radiative detachment fraction:**
   - At $P_{\mathrm{trans}} = 150.0\ \mathrm{MW}$, $f_{\mathrm{rad,div}} = 0.60$, $A_{\mathrm{div}} = 10.0\ \mathrm{m^2}$:

$$
q_{\mathrm{div}} = \frac{(1 - 0.60)(150.0\ \mathrm{MW})}{10.0\ \mathrm{m^2}} = 6.000\ \mathrm{MW/m^2} \le 10.0\ \mathrm{MW/m^2}.
$$

   - Now audit a high-exhaust scenario ($P_{\mathrm{trans}} = 200.0\ \mathrm{MW}$, $A_{\mathrm{div}} = 8.00\ \mathrm{m^2}$, unmitigated load $25.0\ \mathrm{MW/m^2}$!): keeping $q_{\mathrm{div}} \le 10.0\ \mathrm{MW/m^2}$ demands a minimum divertor radiative fraction of

$$
f_{\mathrm{rad,min}} = 100\left(1 - \frac{10.0 \times 8.00}{200.0}\right) = 60.0\%.
$$

4. **Unclassified daily tritium burn mass at $P_{\mathrm{fus}} = 500.0\ \mathrm{MW}$:**
   - Fusion reaction rate $\dot{N}_{\mathrm{DT}} = (500.0 \times 10^6\ \mathrm{W}) / (2.81983 \times 10^{-12}\ \mathrm{J}) = 1.77316 \times 10^{20}\ \mathrm{s^{-1}}$.

$$
\dot{m}_T = (1.77316 \times 10^{20}\ \mathrm{s^{-1}})\,(86{,}400\ \mathrm{s/day})\,\frac{3.016\ \mathrm{g/mol}}{6.02214 \times 10^{23}\ \mathrm{mol^{-1}}} = 76.72\ \mathrm{g/day}.
$$

   Producing $500\ \mathrm{MW}$ of fusion power continuously for an entire day consumes just $76.7\ \mathrm{g}$ of tritium—illustrating the extraordinary energy density of nuclear fusion ($3.39 \times 10^{14}\ \mathrm{J/kg}$ of D–T fuel!).

## Regimes, assumptions, and non-operational scope boundaries

The 1D collisionless Bohm sheath assumes magnetic field lines strike the wall nearly perpendicularly; in real tokamak divertors, grazing field-line incidence angles ($\alpha \approx 1^\circ$–$3^\circ$) introduce a wider magnetic Chodura presheath (thickness $\sim r_{Li}$) that spreads heat flux geometrically across $A_{\mathrm{div}}$, while secondary electron emission ($\gamma_{\mathrm{SEE}}$) lowers $|\phi_f|$ and raises electron heat transmission factor $\gamma_{\mathrm{sh}}$. Real divertor engineering must also survive transient ELM heat pulses, volumetric plasma recombination, and 3D neutronics tritium-breeding transport. All sheath, divertor, and unclassified tritium-bookkeeping models in this personal hobby and learning open-source STEM module are `synthetic-original` educational constructs developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no nuclear or NRC reactor licensing, tritium-handling or radiological-safety procedures, thermal-hydraulic ASME design approval, PE stamp, university academic credit, or HR credentialing**.
