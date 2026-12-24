# Radiation Damage Microstructure: Cascade Efficiency, Point-Defect Rate Theory, and Sink Strength

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. From Atomic Collision Cascades to Macroscopic Microstructure Evolution

Energetic neutrons colliding elastically or inelastically with structural lattice atoms transfer recoil kinetic energy to a **primary knock-on atom (PKA)**. When the PKA recoil energy exceeds the lattice **threshold displacement energy** $E_d$ ($\approx 25\text{–}40\text{ eV}$ in structural steels), it triggers a branched sub-picosecond **displacement cascade** that knocks hundreds of atoms off lattice sites, generating equal numbers of **vacancies** and **self-interstitial atoms (SIAs)** (Frenkel pairs).

Predicting dimensional swelling, creep, and hardening requires bridging two vastly separated timescales:
1. **Primary damage production ($10^{-14}\text{–}10^{-11}\text{ s}$):** Determining how many Frenkel pairs survive immediate in-cascade thermal-spike recombination to become freely migrating defects (**arc-dpa** efficiency $\xi_{\text{arc}}$).
2. **Long-range defect diffusion and annihilation ($10^{-6}\text{–}10^{8}\text{ s}$):** Solving **chemical rate-theory ODEs** tracking how surviving vacancies ($C_v$) and interstitials ($C_i$) partition between mutual bulk recombination and absorption at internal microstructural sinks (dislocations, voids, precipitates, and grain boundaries).

## 2. First-Principles Derivation

### 2.1 Kinchin–Pease / NRT Displacement Model vs. Arc-DPA Cascade Efficiency

In the classical Kinchin–Pease hard-sphere binary-collision derivation, a PKA with damage energy $T_{\text{dam}}$ (nuclear stopping energy remaining after subtracting Lindhard electronic excitation losses) splits its energy symmetrically at each collision until recoils fall below $2 E_d$, producing $N_{\text{KP}} = T_{\text{dam}} / (2 E_d)$ Frenkel pairs. Accounting for realistic screened interatomic potentials (replacing hard spheres with Lindhard–Scharff–Schiøtt power potentials) introduces the displacement efficiency factor $0.8$, yielding the **Norgett–Robinson–Torrens (NRT)** international dpa standard:

$$N_{\text{NRT}}(T_{\text{dam}}) = \begin{cases} 0, & T_{\text{dam}} < E_d, \\ 1, & E_d \le T_{\text{dam}} < \frac{2 E_d}{0.8}, \\ \dfrac{0.8\,T_{\text{dam}}}{2 E_d}, & T_{\text{dam}} \ge \dfrac{2 E_d}{0.8}. \end{cases}$$

While NRT-dpa provides a consistent exposure dose metric $\dot{D}_{\text{NRT}}$, molecular dynamics simulations reveal that energetic cascades ($T_{\text{dam}} \gtrsim 1\text{ keV}$) transiently melt the cascade core into a dense disordered **thermal spike**. As the spike cools over $\sim 5\text{–}10\text{ ps}$, $65\text{–}75\%$ of NRT-displaced atoms snap back onto regular lattice sites (athermal recombination), leaving far fewer surviving defects. Nordlund et al. formulated the **athermal recombination-corrected dpa (arc-dpa)** survival efficiency $\xi_{\text{arc}}(T_{\text{dam}}) \le 1$ so that $\xi_{\text{arc}} = 1$ at the single-defect threshold ($T_{\text{dam}} = 2 E_d / 0.8$ or normalized at $2 T_{\text{dam}}/E_d \to 1$) and decays via a power law toward a high-energy cascade saturation floor $c_{\text{arc}} \approx 0.25\text{–}0.35$:

$$\xi_{\text{arc}}(T_{\text{dam}}) = \frac{1 - c_{\text{arc}}}{\left(2 T_{\text{dam}} / E_d\right)^{b_{\text{arc}}}} + c_{\text{arc}}, \qquad K_0 = \xi_{\text{arc}}\,\dot{D}_{\text{NRT}} \quad [\text{dpa/s}],$$

with empirical cascade slope $b_{\text{arc}} \approx 0.50\text{–}0.60$. Notice that $K_0$ represents the effective atomic-fraction production rate of surviving Frenkel pairs feeding long-range diffusion.

### 2.2 Coupled Vacancy–Interstitial Rate-Theory ODEs and Exact Steady-State Solution

Treat surviving atomic-fraction vacancy concentration $C_v(t)$ and interstitial concentration $C_i(t)$ in a homogeneous continuum containing internal sinks of total **sink strength** $k_v^2$ and $k_i^2$ ($\text{m}^{-2}$). Summing dislocations (density $\rho_d$ with elastic capture efficiencies $Z_v, Z_i$) and spherical cavities (radius $r_c$, number density $N_c$) yields additive sink strengths $k_v^2 = Z_v \rho_d + 4\pi r_c N_c$ and $k_i^2 = Z_i \rho_d + 4\pi r_c N_c$. Writing mass-action conservation for generation, mutual recombination (rate constant $K_{iv} = \frac{4\pi r_{iv}(D_i + D_v)}{\Omega}$, $\text{s}^{-1}$, where $r_{iv}$ is the spontaneous recombination radius and $\Omega$ is atomic volume), and sink absorption gives the coupled **chemical rate-theory ODEs**:

$$\frac{dC_v}{dt} = K_0 - K_{iv} C_i C_v - k_v^2 D_v (C_v - C_v^{\text{th}}),$$

$$\frac{dC_i}{dt} = K_0 - K_{iv} C_i C_v - k_i^2 D_i C_i.$$

Because interstitial formation energy is much higher than vacancy formation energy ($E_f^i \gg E_f^v$), thermal interstitial emission is negligible everywhere; at intermediate irradiation temperatures ($T \lesssim 0.50\,T_m$), thermal equilibrium vacancy concentration is also negligible ($C_v^{\text{th}} \ll C_v$). Setting $\frac{dC_v}{dt} = \frac{dC_i}{dt} = 0$ at steady state and subtracting the two equations proves exact **sink-flux equality**:

$$k_i^2 D_i C_i = k_v^2 D_v C_v \implies C_i = \frac{k_v^2 D_v}{k_i^2 D_i}\,C_v.$$

Because interstitial migration energy is tiny ($E_m^i \approx 0.1\text{–}0.3\text{ eV}$) compared with vacancy migration ($E_m^v \approx 0.7\text{–}1.3\text{ eV}$), $D_i \gg D_v$ by many orders of magnitude, forcing $C_i \ll C_v$ even though both species arrive at sinks at equal rates! Substituting $C_i$ into the steady-state vacancy balance yields a closed quadratic equation in $C_v$:

$$\left(\frac{K_{iv} k_v^2 D_v}{k_i^2 D_i}\right) C_v^2 + \left(k_v^2 D_v\right) C_v - K_0 = 0.$$

Applying the positive root of the quadratic formula and factoring out $\frac{k_i^2 D_i}{2 K_{iv}}$ defines the central dimensionless **recombination parameter** $\eta$:

$$\eta \equiv \frac{4 K_{iv} K_0}{D_i D_v k_i^2 k_v^2}, \qquad C_v = \frac{k_i^2 D_i}{2 K_{iv}}\left(\sqrt{1 + \eta} - 1\right), \qquad C_i = \frac{k_v^2 D_v}{2 K_{iv}}\left(\sqrt{1 + \eta} - 1\right).$$

### 2.3 Sink-Dominated vs. Recombination-Dominated Scaling and Defect Partition

Substituting $C_v$ back into the steady-state balance immediately yields the exact fraction of surviving Frenkel pairs absorbed at microstructural sinks ($f_{\text{sink}}$) versus annihilated harmlessly by mutual bulk recombination ($f_{\text{rec}}$):

$$f_{\text{sink}} \equiv \frac{k_v^2 D_v C_v}{K_0} = \frac{2}{\eta}\left(\sqrt{1 + \eta} - 1\right), \qquad f_{\text{rec}} \equiv \frac{K_{iv} C_i C_v}{K_0} = 1 - f_{\text{sink}}.$$

Expanding $\sqrt{1 + \eta} - 1$ in the two asymptotic limits of $\eta$ reveals sharply contrasting physical scaling laws:

- **Sink-dominated regime ($\eta \ll 1$, high sink strength $k^2$ or higher $T$ where $D_v$ is large):** Expanding $\sqrt{1 + \eta} - 1 \approx \frac{\eta}{2} - \frac{\eta^2}{8}$ gives $f_{\text{sink}} \to 1$ and:
  $$C_v \approx \frac{K_0}{k_v^2 D_v} \propto K_0^{1}\,e^{+E_m^v / (k_B T)}.$$
  Nearly every surviving defect reaches a sink; cold-working a steel (raising $\rho_d$ by $100\times$) slashes $C_v$ proportionally and suppresses void nucleation.
- **Recombination-dominated regime ($\eta \gg 1$, low $T$ where $D_v$ is tiny, or low-sink annealed lattices):** Taking $\sqrt{1 + \eta} - 1 \approx \sqrt{\eta}$ gives $f_{\text{sink}} \approx 2/\sqrt{\eta} \ll 1$ and:
  $$C_v \approx \sqrt{\frac{K_0 k_i^2 D_i}{K_{iv} k_v^2 D_v}} \propto K_0^{1/2}.$$
  Crucially, because $K_{iv} \approx \frac{4\pi r_{iv}}{\Omega} D_i$ (since $D_i \gg D_v$), **$D_i$ cancels identically** inside the square root! Therefore $C_v \propto \left(\frac{K_0}{D_v}\right)^{1/2} \propto K_0^{1/2}\,e^{+E_m^v / (2 k_B T)}$, exhibiting exactly half the vacancy-migration activation slope of the sink-dominated regime.

## 3. Quantitative Scaling and Regime Comparison

| Point-Defect Kinetic Regime | Condition on $\eta$ / $T$ | Vacancy Scaling $C_v(K_0, T)$ | Sink Fraction $f_{\text{sink}}$ | Microstructural Consequence |
| --- | --- | --- | --- | --- |
| Recombination-dominated | $\eta \gg 1$ ($T \lesssim 0.30\,T_m$, low $k^2$) | $C_v \propto K_0^{1/2}\,e^{+E_m^v/(2 k_B T)}$ | $f_{\text{sink}} \approx 2/\sqrt{\eta} \ll 1$ | High $C_v$ but low sink flux; suppresses void swelling |
| Mixed recombination / sink | $\eta \sim 1\text{–}10$ | Exact $\frac{k_i^2 D_i}{2 K_{iv}}(\sqrt{1+\eta} - 1)$ | $f_{\text{sink}} \in (0.45, 0.83)$ | Transition zone; active defect clustering |
| Sink-dominated | $\eta \ll 1$ ($0.35\text{–}0.50\,T_m$, high $k^2$) | $C_v \propto K_0^{1}\,e^{+E_m^v/(k_B T)}$ | $f_{\text{sink}} \to 1$ | Peak void-swelling window (biased dislocation sink) |
| Thermal-emission dominated | $T \gtrsim 0.55\,T_m$ ($C_v^{\text{th}} \gtrsim C_v$) | $C_v \to C_v^{\text{th}} \propto e^{-E_f^v/(k_B T)}$ | Net vacancy emission from voids | Voids evaporate thermally; swelling ceases |

## 4. Worked Example: Synthetic Arc-DPA Production and Point-Defect Partition

Consider a synthetic BCC structural alloy with $E_d = 40.0\text{ eV}$, $T_{\text{dam}} = 20.0\text{ keV}$, $c_{\text{arc}} = 0.280$, $b_{\text{arc}} = 0.560$, and $\dot{D}_{\text{NRT}} = 4.00 \times 10^{-7}\text{ dpa/s}$:

$$\frac{2 T_{\text{dam}}}{E_d} = \frac{40{,}000}{40.0} = 1000, \qquad \xi_{\text{arc}} = \frac{1 - 0.280}{1000^{0.560}} + 0.280 = \frac{0.720}{47.863} + 0.280 = 0.2950,$$

$$K_0 = (0.2950)(4.00 \times 10^{-7}) = 1.180 \times 10^{-7}\text{ dpa/s}.$$

Now take $D_i = 2.00 \times 10^{-9}\text{ m}^2/\text{s}$, $D_v = 4.00 \times 10^{-14}\text{ m}^2/\text{s}$, $K_{iv} = 1.00 \times 10^{16}\text{ s}^{-1}$, $k_i^2 = 1.20 \times 10^{14}\text{ m}^{-2}$, and $k_v^2 = 1.00 \times 10^{14}\text{ m}^{-2}$:

$$\eta = \frac{4(1.00 \times 10^{16})(1.180 \times 10^{-7})}{(2.00 \times 10^{-9})(4.00 \times 10^{-14})(1.20 \times 10^{14})(1.00 \times 10^{14})} = 4916.7,$$

$$C_v = \frac{(1.20 \times 10^{14})(2.00 \times 10^{-9})}{2(1.00 \times 10^{16})}\left(\sqrt{1 + 4916.7} - 1\right) = (1.20 \times 10^{-11})(69.126) = 8.295 \times 10^{-10}.$$

Because $\eta \gg 1$, this operating state is strongly recombination-dominated: evaluating the defect partition yields $f_{\text{sink}} = \frac{2}{4916.7}(69.126) = 0.02812$ ($2.81\%$ reach sinks) and $f_{\text{rec}} = 1 - 0.02812 = 0.9719$ ($97.2\%$ recombine in the bulk). Raising dislocation sink strength $10\times$ via cold work divides $\eta$ by $100$ ($\eta = 49.17$), lifting $f_{\text{sink}}$ nearly ninefold to $24.7\%$ while cutting $C_v$ sharply.

## 5. Model Breakdown and Engineering Confounders

- **Intra-cascade defect clustering and production bias:** Dense cascades generate not only isolated point defects but also sessile vacancy clusters and fast, 1D-gliding self-interstitial clusters (SIA loops). Rapid 1D SIA escape to grain boundaries leaves an uncompensated vacancy supersaturation (**production bias**) beyond standard dislocation bias.
- **Radiation-induced segregation (RIS):** In multi-component steels (Fe–Cr–Ni), unequal vacancy/interstitial exchange rates with alloying elements couple solute fluxes to defect fluxes toward grain boundaries (inverse Kirkendall effect), depleting chromium at boundaries and promoting irradiation-assisted stress-corrosion cracking (IASCC).
- **Spatial sink correlation and helium stabilization:** Mean-field rate theory smears sinks uniformly, omitting elastic interaction fields around closely spaced sinks and neglecting transmutation helium ($n,\alpha$), which stabilizes sub-critical vacancy clusters against thermal dissolution.
- **Dose-rate shift in ion-emulation experiments:** Accelerating damage rates $10^4\times$ with heavy ions increases $\eta \propto K_0$, pushing recombination dominance to higher temperatures and requiring an upward temperature shift $\Delta T$ to preserve equal microstructural regimes.

Mean-field rate theory treats sinks as spatially homogeneous and omits thermal vacancy emission above $0.55\,T_m$ and mobile cluster transport. All kinetic prefactors are synthetic instructional values without licensing status.
