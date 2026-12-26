# Fusion Power Balance: D–T / D–D Reactivity, Bremsstrahlung Radiation, Lawson Triple Product & Q-Factor

## Learning aims

Confinement equilibrium and stability only matter if a plasma generates vastly more fusion energy than it loses by thermal transport and electromagnetic radiation. Because light nuclei carry positive electric charge, approaching close enough for the short-range strong nuclear force to bind them requires quantum-mechanical **Gamow tunneling** through the Coulomb barrier (`statistical-quantum-physics`). Folding that energy-dependent cross section $\sigma(E)$ against a Maxwellian velocity distribution yields the **thermal reactivity** $\langle\sigma v\rangle(T)$, which favors the deuterium–tritium (D–T) reaction at $10$–$20\ \mathrm{keV}$ by nearly two orders of magnitude over deuterium–deuterium (D–D). This module constructs the quantitative zero-dimensional **fusion power balance** governing Link 2 of the Week 13 capstone and Virtual Lab dataset `labs/lawson-energy-balance-synthetic.csv`: calculating D–T fusion power density and quadratic **impurity fuel dilution** $(f_{\mathrm{DT}})^2$, evaluating **bremsstrahlung radiation** loss ($P_{\mathrm{Br}}$) and the **ideal ignition temperature**, deriving **energy gain $Q$** and **alpha self-heating fraction** $f_\alpha = Q / (Q + 5)$, and deriving the celebrated **Lawson triple product** ($n T \tau_E$) across scientific breakeven ($Q = 1$), burning plasmas ($Q \ge 5$), and ignition ($Q \to \infty$).

## Nuclear fusion reactions, reactivity peak, and fuel dilution

Every unclassified magnetic-confinement fusion textbook begins with the two primary hydrogen-isotope reactions and their exact exothermic energy release ($Q$-values) partitioned inversely by product mass via momentum conservation:

1. **Deuterium–Tritium (D–T):** $\mathrm{D} + \mathrm{T} \to {}^4\mathrm{He}\ (3.52\ \mathrm{MeV}) + n\ (14.08\ \mathrm{MeV})$, total $E_{\mathrm{DT}} = 17.6\ \mathrm{MeV}$. Exactly $20\%$ ($E_\alpha / E_{\mathrm{DT}} = 3.52 / 17.6 = 0.200$) resides in the electrically charged **alpha particle** (${}^4\mathrm{He}^{2+}$), which stays magnetically confined to self-heat the plasma; the remaining $80\%$ exits immediately via the uncharged $14.08\ \mathrm{MeV}$ neutron to deposit thermal power and breed replacement tritium in a surrounding lithium blanket (Module 9).
2. **Deuterium–Deuterium (D–D, two roughly equal branches):** $\mathrm{D} + \mathrm{D} \to {}^3\mathrm{He}\ (0.82\ \mathrm{MeV}) + n\ (2.45\ \mathrm{MeV})$ ($50\%$) and $\mathrm{D} + \mathrm{D} \to \mathrm{T}\ (1.01\ \mathrm{MeV}) + p\ (3.02\ \mathrm{MeV})$ ($50\%$). Although D–D avoids tritium breeding initially, its peak reactivity near $15\ \mathrm{keV}$ is roughly $100\times$ lower than D–T, pushing the required D–D ignition triple product above $10^{23}\ \mathrm{keV\cdot s/m^3}$.

At fixed kinetic pressure $p = 2 n k_B T$ (constrained by MHD $\beta_N$ stability!), fusion power density scales as $p_{\mathrm{fus}} \propto n^2 \langle\sigma v\rangle \propto p^2 \,(\langle\sigma v\rangle / T^2)$. Evaluating $\langle\sigma v\rangle_{\mathrm{DT}} / T^2$ reveals a remarkably sharp optimum around **$T = 13$–$15\ \mathrm{keV}$** (where $\langle\sigma v\rangle_{\mathrm{DT}} \approx 2.40 \times 10^{-22}\ \mathrm{m^3/s}$ at $14.0\ \mathrm{keV}$)! Below $10\ \mathrm{keV}$, Gamow tunneling collapses exponentially; above $25\ \mathrm{keV}$, rising $T^2$ pressure cost outpaces reactivity growth.

Real plasmas never remain $100\%$ pure hydrogen: helium ash and wall-sputtered impurities of ionic charge $Z_{\mathrm{imp}}$ accumulate, elevating the **effective ionic charge** $Z_{\mathrm{eff}} = (\sum_j n_j Z_j^2) / n_e > 1$. For a single representative low-$Z$ carbon-like impurity surrogate ($Z_{\mathrm{imp}} = 6$) alongside 50/50 D–T fuel ($Z_{\mathrm{DT}} = 1$, total fuel density $n_{\mathrm{DT}} = n_D + n_T$), solving quasineutrality ($n_{\mathrm{DT}} + 6 n_z = n_e$) and the $Z_{\mathrm{eff}}$ definition ($n_{\mathrm{DT}} + 36 n_z = Z_{\mathrm{eff}} n_e$) simultaneously yields the exact **D–T fuel dilution fraction**:

$$
f_{\mathrm{DT}} \equiv \frac{n_{\mathrm{DT}}}{n_e} = \frac{Z_{\mathrm{imp}} - Z_{\mathrm{eff}}}{Z_{\mathrm{imp}} - 1} = \frac{6 - Z_{\mathrm{eff}}}{5}.
$$

Because $n_D = n_T = \frac{1}{2} f_{\mathrm{DT}} n_e$, fusion power scales quadratically as $(f_{\mathrm{DT}})^2$! Even modest wall contamination raising $Z_{\mathrm{eff}}$ from $1.0$ to $2.0$ cuts $f_{\mathrm{DT}}$ to $0.80$, slashing fusion power by $36\%$ while simultaneously doubling bremsstrahlung radiation!

## Derivation: steady fusion power balance, bremsstrahlung, alpha fraction, and Lawson triple product

### 1. Volumetric D–T fusion power, alpha heating, and bremsstrahlung radiation

For an isothermal 50/50 D–T plasma of electron density $n_e$, temperature $T = T_e = T_i$ (in $\mathrm{keV}$), effective charge $Z_{\mathrm{eff}}$, and volume $V_p$, the volumetric fusion reaction rate is $n_D n_T \langle\sigma v\rangle = \frac{1}{4}(f_{\mathrm{DT}} n_e)^2 \langle\sigma v\rangle$. Total fusion power $P_{\mathrm{fus}}$ and confined alpha self-heating power $P_\alpha$ are:

$$
P_{\mathrm{fus}} = \frac{1}{4}\,(f_{\mathrm{DT}}\,n_e)^2\,\langle\sigma v\rangle\,E_{\mathrm{DT}}\,V_p, \qquad P_\alpha = 0.20\,P_{\mathrm{fus}}.
$$

Simultaneously, accelerating thermal electrons past ions emits continuous free–free **bremsstrahlung X-ray radiation** that escapes an optically thin plasma completely, scaling linearly with $Z_{\mathrm{eff}}$ and as $\sqrt{T_e}$:

$$
P_{\mathrm{Br}}\ (\mathrm{W}) = C_{\mathrm{Br}}\,Z_{\mathrm{eff}}\,n_e^2\,\sqrt{T_{\mathrm{keV}}}\,V_p, \qquad C_{\mathrm{Br}} = 5.35 \times 10^{-37}\ \mathrm{W\cdot m^3\cdot keV^{-1/2}}.
$$

Stored plasma thermal energy is $W_{\mathrm{th}} = \frac{3}{2}(n_e k_B T_e + n_i k_B T_i) V_p \approx 3\,n_e k_B T\,V_p$ (for $p = 2 n_e k_B T$), which leaks across magnetic surfaces via turbulence and conduction at **energy confinement time** $\tau_E$, defining conductive/convective transport loss $P_{\mathrm{trans}} = W_{\mathrm{th}} / \tau_E$.

### 2. Steady power balance, gain $Q$, and alpha heating fraction ($f_\alpha$)

In steady-state operation ($dW_{\mathrm{th}}/dt = 0$), total heating power ($P_\alpha + P_{\mathrm{aux}}$) must balance total power loss ($P_{\mathrm{trans}} + P_{\mathrm{Br}}$):

$$
P_\alpha + P_{\mathrm{aux}} = P_{\mathrm{trans}} + P_{\mathrm{Br}} \quad \implies \quad P_{\mathrm{aux,req}} = P_{\mathrm{trans}} + P_{\mathrm{Br}} - P_\alpha.
$$

Define **plasma fusion energy gain** $Q = P_{\mathrm{fus}} / P_{\mathrm{aux,req}}$. Because $P_\alpha = P_{\mathrm{fus}} / 5$, substituting $P_{\mathrm{aux,req}} = P_{\mathrm{fus}} / Q$ yields the exact **alpha self-heating fraction** $f_\alpha$ (share of total plasma heating supplied internally by fusion alphas):

$$
f_\alpha \equiv \frac{P_\alpha}{P_\alpha + P_{\mathrm{aux,req}}} = \frac{P_{\mathrm{fus}}/5}{P_{\mathrm{fus}}/5 + P_{\mathrm{fus}}/Q} = \frac{Q}{Q + 5}.
$$

Inspect the landmark milestones along $f_\alpha = Q / (Q + 5)$!
- **$Q = 1$ (scientific breakeven):** $f_\alpha = 1/6 = 16.7\%$—external heating still supplies $83.3\%$ of plasma heating!
- **$Q = 5$ (burning-plasma threshold):** $f_\alpha = 5/10 = 50.0\%$—fusion alphas match external heating $1:1$!
- **$Q = 10$ (commercial pilot target):** $f_\alpha = 10/15 = 66.7\%$—two-thirds of heating is self-sustained!
- **$Q \to \infty$ (ignition, $P_{\mathrm{aux,req}} \to 0$):** $f_\alpha \to 100\%$—alpha heating balances both transport and bremsstrahlung without external drive!

### 3. Ideal ignition temperature and the Lawson triple product ($n T \tau_E$)

Even with *infinite* energy confinement ($\tau_E \to \infty$, $P_{\mathrm{trans}} \to 0$), ignition is physically impossible unless $P_\alpha > P_{\mathrm{Br}}$! Setting $\frac{1}{4} n_e^2 \langle\sigma v\rangle E_\alpha = C_{\mathrm{Br}} n_e^2 \sqrt{T_{\mathrm{keV}}}$ cancels $n_e^2$ identically—yielding the clean-D–T **ideal ignition temperature** $T_{\mathrm{ig}} \approx 4.4\ \mathrm{keV}$ (rising sharply if $Z_{\mathrm{eff}} > 1$!). Above $T_{\mathrm{ig}}$, solving the ignition condition $P_\alpha = W_{\mathrm{th}} / \tau_E + P_{\mathrm{Br}}$ for the confinement product $n_e \tau_E$ and multiplying both sides by $T$ yields the **Lawson triple product**:

$$
n_e\,T\,\tau_E \ge \frac{12\,k_B\,T^2}{f_{\mathrm{DT}}^2\,\langle\sigma v\rangle\,E_\alpha - 4\,C_{\mathrm{Br}}\,Z_{\mathrm{eff}}\,\sqrt{T_{\mathrm{keV}}}}.
$$

Near the $14\ \mathrm{keV}$ D–T reactivity optimum, clean D–T ignition requires $n_e T \tau_E \gtrsim 3.0$–$3.5 \times 10^{21}\ \mathrm{keV\cdot s/m^3}$ (with $Q = 10$ burning plasmas achieved near $2.5$–$3.0 \times 10^{21}\ \mathrm{keV\cdot s/m^3}$ depending on $Z_{\mathrm{eff}}$ and profile peaking).

## Fully worked example

Evaluate fusion power density, bremsstrahlung radiation, Lawson triple product, alpha heating fraction, and impurity dilution penalties across synthetic D–T tokamak operating points ($e = 1.60217663 \times 10^{-19}\ \mathrm{C}$, $E_{\mathrm{DT}} = 17.6\ \mathrm{MeV} = 2.81983 \times 10^{-12}\ \mathrm{J}$).

1. **Pure 50/50 D–T volumetric fusion power density ($f_{\mathrm{DT}} = 1.00$, $n_e = 1.80 \times 10^{20}\ \mathrm{m^{-3}}$, $\langle\sigma v\rangle = 2.40 \times 10^{-22}\ \mathrm{m^3/s}$):**

$$
p_{\mathrm{fus}} = \frac{1}{4}\,(1.80 \times 10^{20})^2\,(2.40 \times 10^{-22})\,(2.81983 \times 10^{-12}) = 5.4817 \times 10^6\ \mathrm{W/m^3} = 5.482\ \mathrm{MW/m^3}.
$$

   Lowering density to $n_e = 1.50 \times 10^{20}\ \mathrm{m^{-3}}$ reduces power density quadratically by $(1.50/1.80)^2 = 0.6944$ to $3.807\ \mathrm{MW/m^3}$.

2. **Bremsstrahlung radiation loss ($Z_{\mathrm{eff}} = 1.50$, $n_e = 1.80 \times 10^{20}\ \mathrm{m^{-3}}$, $T_e = 14.0\ \mathrm{keV}$, $V_p = 140.0\ \mathrm{m^3}$):**

$$
P_{\mathrm{Br}} = (5.35 \times 10^{-37})(1.50)(1.80 \times 10^{20})^2\sqrt{14.0}\,(140.0) \times 10^{-6} = 13.62\ \mathrm{MW}.
$$

3. **Lawson triple product ($n_e = 1.80 \times 10^{20}\ \mathrm{m^{-3}}$, $T = 14.0\ \mathrm{keV}$, $\tau_E = 1.18\ \mathrm{s}$):**

$$
n_e\,T\,\tau_E = (1.80 \times 10^{20})(14.0)(1.18) = 2.974 \times 10^{21}\ \mathrm{keV\cdot s/m^3}.
$$

   At $V_p = 140.0\ \mathrm{m^3}$ and $Z_{\mathrm{eff}} = 1.50$ (`LB3` in Virtual Lab!), this triple product delivers $P_{\mathrm{fus}} = 621.6\ \mathrm{MW}$, $P_{\mathrm{aux,req}} = 33.00\ \mathrm{MW}$, and $Q = 18.84$!

4. **Alpha heating fraction at $Q = 10.0$:**

$$
f_\alpha = 100\,\frac{10.0}{10.0 + 5.0} = 66.67\%.
$$

5. **Carbon impurity dilution audit ($Z_{\mathrm{imp}} = 6$, raising $Z_{\mathrm{eff}}$ from $1.00$ to $2.00$ at fixed $n_e$):**
   - Fuel fraction drops to $f_{\mathrm{DT}} = (6 - 2.00)/5 = 0.800$, so fusion power drops by $1 - (0.800)^2 = 1 - 0.640 = 36.0\%$ while bremsstrahlung simultaneously **doubles** ($2.00 / 1.00 = 2.0\times$)!

## Regimes, assumptions, and non-operational scope boundaries

Zero-dimensional volume-averaged power balance omits radial density and temperature peaking (which boosts core $n^2 \langle\sigma v\rangle$ reactivity significantly), neglects partially stripped high-$Z$ tungsten line radiation (which dominates over bremsstrahlung whenever core tungsten concentration exceeds $\sim 10^{-4}$, demonstrated explicitly in Virtual Lab row `LB5`!), omits synchrotron radiation (important above $T_e \gtrsim 25\ \mathrm{keV}$ in high-$B$ machines), and assumes instantaneous thermalization of $3.52\ \mathrm{MeV}$ alpha particles rather than finite slowing-down times. Every fusion reactivity and power-balance model in this personal hobby and learning open-source STEM module is strictly unclassified `synthetic-original` educational physics developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no nuclear or NRC reactor licensing, radiological safety clearance, tritium-handling procedure, PE stamp, university academic credit, or HR credentialing**.
