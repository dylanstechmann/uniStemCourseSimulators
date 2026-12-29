# Decay Heat Generation, Shutdown Cooling Energy Budgets, and Fuel Burnup Depletion Balances

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Decay Heat Physics and Specific Fuel Burnup

Even after a fission chain reaction is brought strictly subcritical ($k_{\text{eff}} < 1$) and prompt plus delayed fissions cease, the core continues generating substantial thermal power from radioactive beta and gamma decay of hundreds of accumulated fission-product nuclides plus capture-produced actinides (${}^{239}\text{U}$, ${}^{239}\text{Np}$). Immediately following shutdown from steady thermal power $P_0$, decay power begins near $6.5\text{–}7\%$ of $P_0$ and decays slowly across timescales spanning seconds to centuries as progressively longer-lived isotopes dominate.

Over an operating cycle of effective full-power days $T_{\text{eff}}$, cumulative thermal energy extracted per metric tonne of initial heavy metal ($M_{\text{HM},0}$, in $\text{tHM}$) defines **specific burnup** $B$ (or $BU$):

$$B = \frac{P_{\text{th}}\,T_{\text{eff}}}{M_{\text{HM},0}} \quad [\text{MWd/tHM or GWd/tHM}].$$

## 2. First-Principles Derivations

### 2.1 Fission-Product Summation Kernel vs. Way–Wigner $t^{-0.2}$ Power Law and Shutdown Energy Integral

Consider a single fission event at time $t'$. It creates an ensemble of radioactive fission fragments $k$ with cumulative yield $Y_k$, decay constant $\lambda_k$, and recoverable mean beta-plus-gamma decay energy $E_k$ per disintegration. The decay power at cooling delay $\tau = t - t'$ following one instantaneous fission is the **fission-product summation kernel**:

$$f_d(\tau) = \sum_{k} Y_k\,E_k\,\lambda_k\,e^{-\lambda_k \tau} \quad [\text{W/fission}].$$

Because fission fragments span an extraordinarily dense, broad spectrum of decay constants $\lambda_k$ (milliseconds to decades) with decay energy roughly correlated to $\lambda_k$ via Sargent's rule ($E_\beta \propto \lambda^{1/5}$), Way and Wigner showed statistically that the discrete sum collapses over intermediate times ($10\text{ s} \lesssim \tau \lesssim 100\text{ d}$) onto a smooth power-law impulse kernel:

$$\frac{f_d(\tau)}{E_R} \approx A_{\text{WW}}\,\tau^{-1.2}, \qquad A_{\text{WW}} \approx 0.01244\ \text{s}^{0.2},$$

where $E_R \approx 200\text{ MeV} = 3.204 \times 10^{-11}\text{ J}$ is recoverable energy per fission. Now suppose the core operates at constant thermal power $P_0$ (constant fission rate $\dot{F} = P_0 / E_R$) over $-T_0 \le t' \le 0$ and shuts down instantaneously at $t' = 0$. At cooling time $t_s > 0$ after shutdown, linear superposition convolves $\dot{F}$ against $f_d(t_s - t')$:

$$P_d(t_s, T_0) = \int_{-T_0}^{0} \frac{P_0}{E_R}\,f_d(t_s - t')\,dt' = P_0 \int_{t_s}^{t_s + T_0} \frac{f_d(\tau)}{E_R}\,d\tau.$$

Substituting the Way–Wigner impulse kernel $A_{\text{WW}} \tau^{-1.2}$ and integrating $\int \tau^{-1.2}\,d\tau = -\frac{\tau^{-0.2}}{0.2} = -5\tau^{-0.2}$ (with $5 A_{\text{WW}} = 0.0622$) directly proves the **Way–Wigner decay-heat formula**:

$$\frac{P_d(t_s, T_0)}{P_0} = 0.0622\left[t_s^{-0.2} - (t_s + T_0)^{-0.2}\right],$$

where both $t_s$ and $T_0$ must be in **seconds**. Two limiting regimes follow immediately by Taylor expansion:
- **Long irradiation ($T_0 \gg t_s$):** $(t_s + T_0)^{-0.2} \ll t_s^{-0.2}$, so $P_d / P_0 \approx 0.0622\,t_s^{-0.2}$ (short-lived isotopes in secular equilibrium dominate).
- **Short pulse ($T_0 \ll t_s$):** Expanding $(t_s + T_0)^{-0.2} = t_s^{-0.2}\left(1 + T_0/t_s\right)^{-0.2} \approx t_s^{-0.2} - 0.2 T_0 t_s^{-1.2}$ recovers the impulse tail $P_d / P_0 \approx 0.01244\,T_0\,t_s^{-1.2}$.

To size passive cooling heat sinks over a cooling interval $[t_1, t_2]$, integrate $P_d(t_s, T_0)$ analytically using $\int u^{-0.2}\,du = \frac{u^{0.8}}{0.8} = 1.25\,u^{0.8}$ (where $0.0622 / 0.8 = 0.07775$):

$$E_d(t_1, t_2) = \int_{t_1}^{t_2} P_d(t_s, T_0)\,dt_s = 0.07775\,P_0\left[\left(t_2^{0.8} - t_1^{0.8}\right) - \left((t_2 + T_0)^{0.8} - (t_1 + T_0)^{0.8}\right)\right].$$

Dividing $E_d$ (in $\text{J}$ when $P_0$ is in $\text{W}$) by coolant latent heat $h_{fg}$ yields equivalent boil-off mass $m_{\text{boil}} = E_d / h_{fg}$, or dividing by $m_{\text{sink}} c_p$ yields adiabatic sensible temperature rise.

### 2.2 Burnup Equivalence and Bateman Fissile Depletion Coupling

Connecting macroscopic burnup $B = P_{\text{th}} T_{\text{eff}} / M_{\text{HM},0}$ to microscopic atom depletion uses $1\text{ MWd} = 8.64 \times 10^{10}\text{ J}$ and $E_R = 3.204 \times 10^{-11}\text{ J/fission}$:

$$\text{Fissions per MWd} = \frac{8.64 \times 10^{10}}{3.204 \times 10^{-11}} = 2.697 \times 10^{21}\text{ fissions/MWd}.$$

Since one metric tonne ($10^6\text{ g}$) of heavy metal with molar mass $M_{\text{HM}} \approx 238\text{ g/mol}$ contains $N_{\text{HM}} = \frac{10^6 \times 6.02214 \times 10^{23}}{238} = 2.530 \times 10^{27}$ heavy atoms, burning $1\text{ GWd/tHM}$ ($1000\text{ MWd/tHM}$) fissions $2.697 \times 10^{24}$ atoms—a fraction $\frac{2.697 \times 10^{24}}{2.530 \times 10^{27}} \approx 1.07 \times 10^{-3} \approx 0.10\%\text{ FIMA}$ (fissions per initial metal atom), or equivalently $\approx 1.05\text{ g}$ of heavy metal fissioned per $\text{MWd}$.

Microscopically, fissile nuclide density $N_5(t)$ is depleted by both fission ($\sigma_{f,5}$) and non-fission radiative capture ($\sigma_{\gamma,5} = \alpha \sigma_{f,5}$, so $\sigma_{a,5} = (1 + \alpha)\sigma_{f,5}$), while fertile capture feeds bred fissile species $N_9(t)$ through coupled Bateman transmutation equations:

$$\frac{dN_5}{dt} = -\sigma_{a,5}\,\phi(t)\,N_5(t), \qquad \frac{dN_8}{dt} = -\sigma_{a,8}\,\phi(t)\,N_8(t), \qquad \frac{dN_9}{dt} = \sigma_{c,8}\,\phi(t)\,N_8(t) - \sigma_{a,9}\,\phi(t)\,N_9(t).$$

In the zero-conversion single-fissile limit ($N_8 = 0$), contrast two contrasting operating constraints:
1. **Constant neutron flux ($\phi(t) = \phi_0$):** Separating variables yields pure exponential depletion:
   $$N_5(t) = N_5(0)\,e^{-\sigma_{a,5}\phi_0 t}, \qquad P_{\text{th}}(t) = P_0\,e^{-\sigma_{a,5}\phi_0 t}.$$
2. **Constant thermal power ($P_{\text{th}}(t) = E_R V \sigma_{f,5}\phi(t) N_5(t) = P_0$):** The fission rate $\sigma_{f,5}\phi N_5 = R_{f,0}$ stays constant, making $dN_5/dt = -(1 + \alpha) R_{f,0}$ linear in time! Thus $N_5(t) = N_5(0)\left(1 - t/\tau_{\text{depl}}\right)$ with $\tau_{\text{depl}} = 1 / (\sigma_{a,5}\phi_0)$, forcing neutron flux to **rise** over cycle life to sustain power:
   $$\phi(t) = \frac{\phi_0}{1 - t / \tau_{\text{depl}}} = \frac{\phi_0}{1 - \sigma_{a,5}\phi_0 t}.$$

When fertile conversion is active, the **conversion ratio** $CR = (\sigma_{c,8} N_8) / (\sigma_{a,5} N_5)$ partially replenishes fissile inventory, moderating flux rise and shifting the fission spectrum toward bred actinides at high burnup.

## 3. Quantitative Scaling & Regime Comparison

| Cooling / Burnup Regime | Dimensionless / Time Scale | Dominant Physical Source | Governing Scaling & Model Accuracy |
| --- | --- | --- | --- |
| Prompt shutdown ($0 < t_s < 10\text{ s}$) | Delayed precursor decay ($t_s \sim 1/\lambda_i$) | Delayed-neutron fissions + short $\beta/\gamma$ | Way–Wigner overpredicts; point kinetics + summation required |
| Intermediate cooling ($10\text{ s} \text{–} 100\text{ d}$) | $t_s \ll T_0$ | Short- & medium-lived fission products + ${}^{239}\text{Np}$ | Way–Wigner $t_s^{-0.2}$ accurate within $\sim \pm 20\%$ |
| Multi-year spent cooling ($t_s > 1\text{ yr}$) | $t_s \gg T_0$ | ${}^{90}\text{Sr}$, ${}^{137}\text{Cs}$ ($t_{1/2} \approx 30\text{ yr}$), minor actinides | Way–Wigner breaks down; isotopic Bateman matrix required |
| Low burnup ($B \lesssim 10\text{ GWd/tHM}$) | $\text{FIMA} \lesssim 1\%$ | Primary fissile depletion, minor poisoning | Linear burnup approximation accurate; small actinide buildup |
| High burnup ($B \sim 40\text{–}60\text{ GWd/tHM}$) | $\text{FIMA} \sim 4\text{–}6\%$, $\sigma_a \Phi \gtrsim 1$ | Bred fissile sharing, fission-product poisons | Coupled Bateman depletion + spectral re-homogenization essential |

## 4. Worked Example: Synthetic Decay Heat, Energy Sink, and Burnup Budget

Consider a synthetic thermal core operating at $P_0 = 1500\text{ MW}_{\text{th}}$ containing $M_{\text{HM},0} = 45.0\text{ tHM}$ of heavy-metal inventory, irradiated for $T_0 = 300\text{ days} = 2.592 \times 10^7\text{ s}$:

1. **Specific burnup achieved:**
   $$B = \frac{1500\text{ MW} \times 300\text{ d}}{45.0\text{ tHM}} = 10{,}000\text{ MWd/tHM} = 10.0\text{ GWd/tHM}.$$
   At $E_R = 200\text{ MeV}$, total energy $E_{\text{tot}} = 1500 \times 10^6 \times 2.592 \times 10^7 = 3.888 \times 10^{16}\text{ J}$ corresponds to $1.213 \times 10^{27}$ fissions ($\approx 1.07\%\text{ FIMA}$), consuming roughly $473\text{ kg}$ of fissioned mass (plus $\alpha$ fraction via radiative capture).
2. **Way–Wigner decay power at $t_s = 100\text{ s}$ and $t_s = 3600\text{ s}$ ($1\text{ h}$):**
   - At $t_s = 100\text{ s}$: $100^{-0.2} = 0.39811$, $(100 + 2.592 \times 10^7)^{-0.2} = 0.03291$, so:
     $$P_d(100\text{ s}) = 1500 \times 0.0622 \times (0.39811 - 0.03291) = 1500 \times 0.022715 = 34.07\text{ MW}.$$
   - At $t_s = 3600\text{ s}$: $3600^{-0.2} = 0.19442$, $(3600 + 2.592 \times 10^7)^{-0.2} = 0.03290$, so:
     $$P_d(3600\text{ s}) = 1500 \times 0.0622 \times (0.19442 - 0.03290) = 1500 \times 0.010046 = 15.07\text{ MW}.$$
3. **Cumulative decay energy from $t_1 = 100\text{ s}$ to $t_2 = 3600\text{ s}$:**
   $$E_d = 0.07775 \times 1500\text{ MW} \left[\left(3600^{0.8} - 100^{0.8}\right) - \left((2.59236 \times 10^7)^{0.8} - (2.59201 \times 10^7)^{0.8}\right)\right].$$
   Evaluating $3600^{0.8} - 100^{0.8} = 699.91 - 39.81 = 660.10\text{ s}^{0.8}$ and subtracting the finite-$T_0$ term ($92.14\text{ s}^{0.8}$) yields $567.96\text{ s}^{0.8}$, so $E_d = 116.625 \times 567.96 = 66{,}238\text{ MJ} = 66.24\text{ GJ}$.

## 5. Model Breakdown & Engineering Confounders

- **Actinide capture decay heat omitted by Way–Wigner:** Neutron capture in ${}^{238}\text{U}$ produces ${}^{239}\text{U}$ ($t_{1/2} = 23.5\text{ min}$) and ${}^{239}\text{Np}$ ($t_{1/2} = 2.36\text{ d}$), adding an extra $\sim 0.3\text{–}0.6\%$ of $P_0$ in the first few days after shutdown not captured by pure fission-product Way–Wigner scaling.
- **Delayed-neutron fission power right after shutdown ($t_s < 10\text{ s}$):** Way–Wigner diverges unphysically as $t_s^{-0.2} \to \infty$ at $t_s \to 0$; realistic short-time shutdown curves combine point-kinetics delayed fission tails with ANS-5.1 multi-exponential summation tables.
- **Secondary neutron capture in fission products:** At high burnup and high flux, neutron capture converts stable or short-lived fission products into longer-lived emitters (e.g., ${}^{133}\text{Cs}(n,\gamma){}^{134}\text{Cs}$), increasing multi-year decay heat above linear superposition predictions.
- **Spatially non-uniform burnup and spectral shift:** Core-center fuel accumulates higher local burnup than peripheral assemblies, shifting isotopic inventories and requiring coupled 3D neutronics–depletion solvers (matrix-exponential Bateman integrators).

All inputs above are synthetic pedagogical models; safety-case cooling qualification, spent-fuel storage licensing, and plant emergency procedures remain strictly out of scope.
