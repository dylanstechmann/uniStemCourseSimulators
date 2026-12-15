# Decay Heat Generation, Shutdown Cooling Energy Budgets, and Fuel Burnup Depletion Balances

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Decay Heat Physics and the Way–Wigner Scaling Law

Even after a fission chain reaction is brought strictly subcritical ($k_{\text{eff}} < 1$) and prompt plus delayed fissions cease, the core continues generating substantial thermal power from radioactive beta and gamma decay of accumulated fission products and actinides (${}^{239}\text{U}$, ${}^{239}\text{Np}$). Immediately following shutdown from steady thermal power $P_0$, decay power starts at roughly $6.5\text{–}7\%$ of $P_0$ and falls across timescales spanning seconds to years as short-lived isotopes decay away.

Summing hundreds of individual nuclides yields the empirical **Way–Wigner correlation**, valid approximately from $t_s \approx 10\text{ s}$ up to $\sim 100\text{ days}$ after shutdown following an operating duration $T_0$ at constant thermal power $P_0$:

$$\frac{P_d(t_s, T_0)}{P_0} = 0.0622\left[t_s^{-0.2} - (t_s + T_0)^{-0.2}\right],$$

where both cooling time after shutdown $t_s$ and irradiation duration $T_0$ are expressed in **seconds**! Notice the physical structure of the bracketed difference:
- For short cooling times ($t_s \ll T_0$), $(t_s + T_0)^{-0.2} \approx T_0^{-0.2}$ is small, so $P_d \propto t_s^{-0.2}$ is dominated by short-lived fission products already in secular equilibrium during irradiation.
- For infinite irradiation ($T_0 \to \infty$), $P_d(t_s) / P_0 \to 0.0622\,t_s^{-0.2}$ (for $t_s \ge 10\text{ s}$).
- For short pulses ($T_0 \ll t_s$), expanding $(t_s + T_0)^{-0.2} \approx t_s^{-0.2} - 0.2 T_0 t_s^{-1.2}$ gives $P_d / P_0 \propto T_0\,t_s^{-1.2}$, reflecting the cumulative inventory produced during a brief irradiation.

## 2. Shutdown Cooling Cumulative Energy Budgets

For passive heat-sink and energy-balance modeling, thermal engineers integrate decay power over a cooling window $[t_1, t_2]$ to determine cumulative decay energy $E_d(t_1, t_2) = \int_{t_1}^{t_2} P_d(t_s, T_0)\,dt_s$. Integrating the Way–Wigner power law analytically ($t^{-0.2} \mapsto \frac{t^{0.8}}{0.8} = 1.25\,t^{0.8}$) yields:

$$E_d(t_1, t_2) = 0.0622\,P_0\,\frac{1}{0.8}\left[\left(t_2^{0.8} - t_1^{0.8}\right) - \left((t_2 + T_0)^{0.8} - (t_1 + T_0)^{0.8}\right)\right] \quad [\text{J, with } P_0 \text{ in W and } t \text{ in s}].$$

Dividing $E_d$ by the latent heat of vaporization $h_{fg}$ of an idealized secondary coolant tank estimates the equivalent mass of liquid evaporated ($m_{\text{boil}} = E_d / h_{fg}$), or dividing by $m_{\text{sink}} c_p$ estimates adiabatic heat-sink temperature rise $\Delta T = E_d / (m_{\text{sink}} c_p)$.

## 3. Fuel Burnup and Depletion Mass Balances

Fuel utilization over time is quantified by **specific burnup** $BU$, defined as total thermal energy extracted per unit initial heavy-metal mass ($M_{\text{HM},0}$, in metric tonnes $\text{tHM}$ or $\text{kgHM}$):

$$BU = \frac{P_{\text{th}}\,T_{\text{eff}}}{M_{\text{HM},0}} \quad [\text{MWd/tHM or GWd/tHM}],$$

where $T_{\text{eff}}$ is effective full-power days (EFPD). Linking macroscopic energy to microscopic nuclide depletion uses recoverable energy per fission ($E_R \approx 200\text{ MeV} = 3.204 \times 10^{-11}\text{ J}$):
- One megawatt-day ($1\text{ MWd} = 8.64 \times 10^{10}\text{ J}$) requires $8.64 \times 10^{10} / 3.204 \times 10^{-11} = 2.697 \times 10^{21}$ fissions.
- With heavy-metal molar mass $\approx 235\text{–}238\text{ g/mol}$, $1\text{ g}$ of fissioned actinide releases roughly $0.95\text{ MWd} \approx 1\text{ MWd/g}$ ($1000\text{ MWd/kg}$), giving the classic benchmark: **$\mathbf{1\text{ GWd/tHM} \approx 0.10\%\text{ FIMA}}$** (fissions per initial metal atom), or $10\text{ GWd/tHM} \approx 1\%$ of heavy atoms fissioned!

Because fissile nuclide $N_5(t)$ is also destroyed by non-fission radiative capture ($\sigma_a = \sigma_f + \sigma_\gamma = (1 + \alpha)\sigma_f$), total fissile consumption rate exceeds the fission rate by $(1 + \alpha)$:

$$\frac{dN_5}{dt} = -\sigma_{a,5}\,\phi\,N_5 + \text{conversion source}.$$

In a simplified zero-conversion burnup balance ($\text{conversion} = 0$) at constant flux $\phi$, $N_5(t) = N_5(0) e^{-\sigma_{a,5} \phi t}$, whereas at constant thermal power $P_{\text{th}}$ with a single fissile species, flux must rise over cycle life as $\phi(t) = \phi_0 / (1 - t/\tau_{\text{depl}})$ to maintain constant $E_R N_5 \sigma_{f,5} \phi$.

## 4. Worked Example: Synthetic Decay Heat, Energy Sink, and Burnup Budget

Consider a synthetic thermal core operating at $P_0 = 1500\text{ MW}_{\text{th}}$ containing $M_{\text{HM},0} = 45.0\text{ tHM}$ of heavy-metal inventory, irradiated for $T_0 = 300\text{ days} = 2.592 \times 10^7\text{ s}$:

1. **Specific burnup achieved:**
   $$BU = \frac{1500\text{ MW} \times 300\text{ d}}{45.0\text{ tHM}} = 10{,}000\text{ MWd/tHM} = 10.0\text{ GWd/tHM}.$$
   At $E_R = 200\text{ MeV}$, total energy $E_{\text{tot}} = 1500 \times 10^6 \times 2.592 \times 10^7 = 3.888 \times 10^{16}\text{ J}$ corresponds to $1.213 \times 10^{27}$ fissions, consuming roughly $473\text{ kg}$ of fissioned mass (plus $(1+\alpha)$ capture).
2. **Way–Wigner decay power at $t_s = 100\text{ s}$ and $t_s = 3600\text{ s}$ ($1\text{ h}$):**
   - At $t_s = 100\text{ s}$: $100^{-0.2} = 0.39811$, $(100 + 2.592 \times 10^7)^{-0.2} = 0.03293$, so:
     $$P_d(100\text{ s}) = 1500 \times 0.0622 \times (0.39811 - 0.03293) = 1500 \times 0.02271 = 34.07\text{ MW}.$$
   - At $t_s = 3600\text{ s}$: $3600^{-0.2} = 0.19434$, $(3600 + 2.592 \times 10^7)^{-0.2} = 0.03293$, so:
     $$P_d(3600\text{ s}) = 1500 \times 0.0622 \times (0.19434 - 0.03293) = 1500 \times 0.01004 = 15.06\text{ MW}.$$
3. **Cumulative decay energy from $t_1 = 100\text{ s}$ to $t_2 = 3600\text{ s}$:**
   $$E_d = 0.07775 \times 1500\text{ MW} \left[(3600^{0.8} - 100^{0.8}) - ((2.59236 \times 10^7)^{0.8} - (2.59201 \times 10^7)^{0.8})\right].$$
   Evaluating $3600^{0.8} - 100^{0.8} = 700.0 - 39.81 = 660.19\text{ s}^{0.8}$ and subtracting the finite-$T_0$ term ($92.0\text{ s}^{0.8}$) yields $568.2\text{ s}^{0.8}$, so $E_d = 116.625 \times 568.2 = 66{,}270\text{ MJ} = 66.27\text{ GJ}$.

## 5. Model Assumptions and Scope Boundaries

The Way–Wigner formula is an unshielded average scaling law accurate to roughly $\pm 20\%$ for intermediate cooling times ($10\text{ s}$–$100\text{ d}$) and does not separate actinide decay heat (${}^{239}\text{Np}$, ${}^{241}\text{Am}$) or ${}^{239}\text{Pu}$ fission shifts at high burnup; detailed decay-heat curves use isotopic summation standards (such as ANS/ANSI decay heat summation). All inputs above are synthetic pedagogical models; safety-case cooling qualification, spent-fuel storage licensing, and plant emergency procedures remain out of scope.
