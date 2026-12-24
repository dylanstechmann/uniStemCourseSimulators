# Neutron Activation Kinetics, Burnup Correction, and Shutdown Decay Inventory

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Structural Activation, Daughter Burnup, and Cooling Trajectories

Structural steels, coolant additives, corrosion products, and shield liners exposed to core neutron flux $\phi$ gradually transmute into radioactive activation nuclides via $(n,\gamma)$, $(n,p)$, or $(n,\alpha)$ reactions. Tracking activation inventories quantitatively is essential for predicting post-shutdown component decay heating, gamma-source strength in shielding design, and alloy impurity specifications.

Two physical effects shape activation kinetics beyond the simplest linear buildup model. First, during prolonged high-flux irradiation, newly created radioactive daughter nuclei are destroyed not only by spontaneous radioactive decay ($\lambda_a$) but also by secondary **neutron capture burnup** ($\sigma_{a,2}\phi$), reducing saturation activity and accelerating equilibration. Second, in multi-component alloys, distinct activation products span half-lives from minutes to decades: short-lived bulk-alloy nuclides saturate rapidly and dominate immediately after shutdown, whereas trace-impurity nuclides (such as ${}^{60}\text{Co}$ formed from ppm-level ${}^{59}\text{Co}$) build up slowly during irradiation yet dominate multi-year cooling trajectories.

## 2. First-Principles Derivation

### 2.1 Coupled Activation ODE with Target Burnup and Daughter Neutron Capture

Consider a stable parent target nuclide of initial atomic number density $N_0(0)$ ($\text{cm}^{-3}$) with total neutron removal cross section $\sigma_0$ and specific activation cross section $\sigma_{\text{act}} \le \sigma_0$ exposed to constant neutron flux $\phi$ ($\text{cm}^{-2}\cdot\text{s}^{-1}$). The radioactive daughter concentration $N_a(t)$ is produced at rate $\sigma_{\text{act}}\phi N_0(t)$ and removed simultaneously by radioactive decay ($\lambda_a$) and daughter neutron capture ($\sigma_{a,2}\phi$). Defining the **effective daughter removal constant** $\lambda_{\text{eff}} \equiv \lambda_a + \sigma_{a,2}\phi$, the coupled Bateman kinetics are:

$$\frac{dN_0}{dt} = -\sigma_0 \phi N_0 \implies N_0(t) = N_0(0)\,e^{-\sigma_0 \phi t},$$

$$\frac{dN_a}{dt} + \lambda_{\text{eff}} N_a = \sigma_{\text{act}}\phi N_0(0)\,e^{-\sigma_0 \phi t}, \qquad N_a(0) = 0.$$

Multiply the daughter ODE by the integrating factor $e^{\lambda_{\text{eff}} t}$ and integrate from $0$ to irradiation time $t$:

$$\frac{d}{dt}\!\left(N_a e^{\lambda_{\text{eff}} t}\right) = \sigma_{\text{act}}\phi N_0(0)\,e^{(\lambda_{\text{eff}} - \sigma_0 \phi) t} \implies N_a(t) = \frac{\sigma_{\text{act}}\phi N_0(0)}{\lambda_{\text{eff}} - \sigma_0 \phi}\left(e^{-\sigma_0 \phi t} - e^{-\lambda_{\text{eff}} t}\right).$$

Multiplying by $\lambda_a$ yields the exact specific activity $A(t) = \lambda_a N_a(t)$ ($\text{Bq/cm}^3$) including both parent depletion and daughter burnup! Notice that when parent burnup is non-negligible ($\sigma_0 \phi > 0$), $N_a(t)$ does not plateau indefinitely—instead, setting $\frac{dN_a}{dt} = 0$ shows it reaches a finite maximum at the **peak irradiation time**:

$$t_{\text{peak}} = \frac{\ln\!\left(\lambda_{\text{eff}} / (\sigma_0 \phi)\right)}{\lambda_{\text{eff}} - \sigma_0 \phi},$$

after which continued irradiation depletes the parent faster than it replaces decaying daughters.

### 2.2 Negligible Parent-Burnup Limit, Saturation Factor, and Flux Ceiling

In most structural alloys over typical irradiation durations, parent depletion is small ($\sigma_0 \phi t \ll 1$, so $e^{-\sigma_0 \phi t} \approx 1$ and $\lambda_{\text{eff}} - \sigma_0 \phi \approx \lambda_{\text{eff}}$). Defining the constant activation production rate $R_0 \equiv N_0(0)\,\sigma_{\text{act}}\phi$ reduces the exact Bateman solution directly to the canonical **burnup-corrected saturation equation**:

$$A(t_{\text{irr}}) = \lambda_a N_a(t_{\text{irr}}) = \frac{\lambda_a R_0}{\lambda_{\text{eff}}}\underbrace{\left(1 - e^{-\lambda_{\text{eff}} t_{\text{irr}}}\right)}_{f_{\text{sat}}(t_{\text{irr}})}, \qquad \lambda_{\text{eff}} = \lambda_a + \sigma_{a,2}\phi.$$

Here $f_{\text{sat}}(t_{\text{irr}}) = 1 - e^{-\lambda_{\text{eff}} t_{\text{irr}}} \in [0, 1)$ is the **saturation factor**: after one effective half-life ($t_{\text{irr}} = \ln 2 / \lambda_{\text{eff}}$), $f_{\text{sat}} = 0.50$; after $3/\lambda_{\text{eff}}$, $f_{\text{sat}} = 0.9502$; after $5/\lambda_{\text{eff}}$, $f_{\text{sat}} = 0.9933$. Expanding for short irradiation ($\lambda_{\text{eff}} t_{\text{irr}} \ll 1$) gives linear buildup $A(t_{\text{irr}}) \approx \lambda_a R_0 t_{\text{irr}}$, independent of daughter burnup.

Examining the long-irradiation saturation limit ($t_{\text{irr}} \gg 1/\lambda_{\text{eff}}$) as a function of flux $\phi$ exposes a crucial nonlinear **daughter-burnup activity ceiling**:

$$A_{\text{sat}}(\phi) = \frac{\lambda_a N_0 \sigma_{\text{act}} \phi}{\lambda_a + \sigma_{a,2}\phi}.$$

When $\sigma_{a,2}\phi \ll \lambda_a$, $A_{\text{sat}} \approx N_0 \sigma_{\text{act}}\phi$ grows linearly with flux. However, when $\sigma_{a,2}\phi \gg \lambda_a$ (high-cross-section daughters in high flux), $\phi$ cancels completely between numerator and denominator, capping specific activity at $A_{\max} = \lambda_a N_0 (\sigma_{\text{act}} / \sigma_{a,2})$! Doubling flux therefore raises saturation activity by strictly less than a factor of $2$ whenever $\sigma_{a,2} > 0$, while shortening the time needed to reach saturation.

### 2.3 Multi-Nuclide Post-Shutdown Decay-Power Trajectory and Crossover Time

Immediately after shutdown ($\phi = 0$), daughter neutron burnup vanishes instantaneously ($\lambda_{\text{eff}} \to \lambda_a$), so each activated nuclide $k$ decays purely at its nuclear decay constant $\lambda_{a,k} = \ln 2 / t_{1/2,k}$ over cooling time $t_c \ge 0$:

$$A_k(t_{\text{irr}} + t_c) = A_k(t_{\text{irr}})\,e^{-\lambda_{a,k} t_c}, \qquad P_{\text{act}}(t_c) = \sum_{k=1}^{M} A_k(t_{\text{irr}} + t_c)\,\bar{E}_k = \sum_{k=1}^{M} P_k(0)\,e^{-\lambda_{a,k} t_c},$$

where $P_k(0) = A_k(t_{\text{irr}})\,\bar{E}_k$ is nuclide $k$'s shutdown volumetric decay power ($1\text{ MeV} = 1.60218 \times 10^{-13}\text{ J}$). Note that plotting $\ln P_{\text{act}}(t_c)$ versus $t_c$ produces a convex piecewise-linear envelope whose instantaneous effective decay constant decreases steadily over time as short-lived species die away.

For two dominant activation products—a short-lived bulk nuclide ($P_1(0) > P_2(0)$, $\lambda_1 > \lambda_2$) and a long-lived trace impurity ($P_2(0), \lambda_2$)—equating their decaying powers $P_1(0) e^{-\lambda_1 t_{\text{cross}}} = P_2(0) e^{-\lambda_2 t_{\text{cross}}}$ yields the exact **decay-power crossover time**:

$$t_{\text{cross}} = \frac{1}{\lambda_1 - \lambda_2}\ln\!\left(\frac{P_1(0)}{P_2(0)}\right).$$

Because $P_1(0)/P_2(0)$ enters logarithmically while $\lambda_1$ enters inversely, even a $1000\times$ initial advantage for a short-lived nuclide disappears in just $\sim 10$ of its half-lives ($\ln 1000 / \ln 2 \approx 9.97$), after which trace long-lived impurities such as ${}^{60}\text{Co}$ ($t_{1/2} \approx 5.27\text{ yr}$) govern component gamma fields for decades.

## 3. Quantitative Scaling and Regime Comparison

| Activation Nuclide Class (Synthetic Archetype) | Typical Half-Life $t_{1/2}$ | Saturation Behavior ($t_{\text{irr}} \sim 1\text{ yr}$) | Burnup Sensitivity ($\sigma_{a,2}\phi / \lambda_a$) | Dominant Cooling Window |
| --- | --- | --- | --- | --- |
| Short-lived bulk alloy (${}^{56}\text{Mn}$-like) | $\sim 2.6\text{ h}$ | Instant saturation ($f_{\text{sat}} = 1.000$) | Negligible ($\lambda_a$ huge) | $0\text{–}24\text{ h}$ after shutdown |
| Coolant/sodium activator (${}^{24}\text{Na}$-like) | $\sim 15\text{ h}$ | Rapid saturation ($f_{\text{sat}} = 1.000$) | Negligible | $1\text{–}7\text{ days}$ after shutdown |
| Medium-lived alloy (${}^{51}\text{Cr}$ / ${}^{58}\text{Co}$-like) | $28\text{–}71\text{ d}$ | Near-saturated ($f_{\text{sat}} \approx 0.97\text{–}1.00$) | Moderate if $\sigma_{a,2} > 10^3\text{ b}$ | Weeks to several months |
| Long-lived trace impurity (${}^{60}\text{Co}$-like) | $\sim 5.27\text{ yr}$ | Sub-saturated ($f_{\text{sat}} \approx 0.12\text{–}0.40$) | Minor to moderate | $1\text{–}30\text{ years}$ (drives low-Co steel specs) |
| High-burnup absorber daughter ($\sigma_{a,2} \sim 10^4\text{ b}$) | Days to years | Accelerated approach via $\lambda_{\text{eff}}$ | Strong ($A_{\text{sat}} \to \lambda_a N_0 \sigma_{\text{act}}/\sigma_{a,2}$) | Flux-capped inventory at high $\phi$ |

## 4. Worked Example: Synthetic Burnup-Corrected Activation and Cooling Power

Consider a synthetic structural alloy with $N_0 = 8.00 \times 10^{20}\text{ cm}^{-3}$ parent atoms ($\sigma_{\text{act}} = 4.00 \times 10^{-24}\text{ cm}^2$), irradiated at $\phi = 2.50 \times 10^{14}\text{ cm}^{-2}\cdot\text{s}^{-1}$ for $t_{\text{irr}} = 2.00 \times 10^7\text{ s}$ ($\approx 231\text{ days}$). The daughter has $\lambda_a = 1.20 \times 10^{-7}\text{ s}^{-1}$ and secondary burnup cross section $\sigma_{a,2} = 1.20 \times 10^{-22}\text{ cm}^2$:

1. **Production rate and effective removal constant:**
   $$R_0 = (8.00 \times 10^{20})(4.00 \times 10^{-24})(2.50 \times 10^{14}) = 8.00 \times 10^{11}\text{ cm}^{-3}\cdot\text{s}^{-1},$$
   $$\sigma_{a,2}\phi = (1.20 \times 10^{-22})(2.50 \times 10^{14}) = 3.00 \times 10^{-8}\text{ s}^{-1}, \qquad \lambda_{\text{eff}} = 1.20 \times 10^{-7} + 3.00 \times 10^{-8} = 1.50 \times 10^{-7}\text{ s}^{-1}.$$
   Checking parent depletion: $\sigma_{\text{act}}\phi t_{\text{irr}} = 0.020 \ll 1$, justifying constant $N_0$.
2. **End-of-irradiation activity ($\lambda_{\text{eff}} t_{\text{irr}} = 3.000$):**
   $$A(t_{\text{irr}}) = \frac{1.20 \times 10^{-7}}{1.50 \times 10^{-7}}(8.00 \times 10^{11})(1 - e^{-3.000}) = (6.40 \times 10^{11})(0.95021) = 6.081 \times 10^{11}\text{ Bq/cm}^3.$$
   Note that daughter burnup trims saturation activity by $20\%$ ($\lambda_a / \lambda_{\text{eff}} = 0.80$) while lifting $f_{\text{sat}}$ from $1 - e^{-2.40} = 0.9093$ to $0.9502$.
3. **Post-shutdown cooling for $t_c = 1.00 \times 10^7\text{ s}$ ($\lambda_a t_c = 1.200$):**
   $$A(t_{\text{irr}} + t_c) = 6.081 \times 10^{11}\,e^{-1.200} = 1.832 \times 10^{11}\text{ Bq/cm}^3.$$
   At $\bar{E} = 1.50\text{ MeV} = 2.4033 \times 10^{-13}\text{ J/decay}$, volumetric decay heat is $P_{\text{act}} = 0.0440\text{ W/cm}^3$.

## 5. Model Breakdown and Engineering Confounders

- **Epithermal resonance integrals and spatial self-shielding:** Many structural isotopes (notably ${}^{59}\text{Co}$ with resonance integral $I_0 \approx 75\text{ b}$ at $132\text{ eV}$) absorb epithermal neutrons strongly. In thick plates, outer surfaces depress resonance flux before it reaches the interior (**spatial self-shielding**), making single-group thermal $\sigma_{\text{act}}\phi$ inaccurate without spectrum-averaged group cross sections.
- **Intermittent duty cycles and refueling outages:** Real components experience alternating irradiation intervals $t_{\text{on}}$ and shutdown intervals $t_{\text{off}}$. While short-lived isotopes decay away completely between cycles, long-lived isotopes accumulate ratcheting inventory across multi-year campaigns.
- **Multi-step chains and threshold fast reactions:** High-energy fast neutrons drive $(n,p)$ and $(n,\alpha)$ threshold reactions (such as ${}^{58}\text{Ni}(n,p){}^{58}\text{Co}$) whose reaction rates depend on the fast flux above $1\text{–}3\text{ MeV}$ rather than thermal flux, and two-step chains ($A \to B \to C$) require matrix exponential Bateman solvers.
- **Activated corrosion-product transport (crud):** Stable cobalt/nickel released from out-of-core piping deposits onto fuel cladding, activates in peak core flux, and later re-dissolves to plate out onto primary pumps and steam-generator headers—decoupling activation location from gamma-field location.

This single-group model assumes constant flux spectrum, negligible parent depletion, and independent single-step activation chains. All cross sections and concentrations are synthetic teaching numbers; human biological dose calculations and waste-disposal regulatory classifications are excluded.
