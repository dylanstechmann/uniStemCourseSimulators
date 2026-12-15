# Radiation Damage Microstructure: Cascade Efficiency, Point-Defect Rate Theory, and Sink Strength

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Beyond NRT-DPA: Athermal Cascade Recombination (Arc-DPA)

While the standard Norgett–Robinson–Torrens (NRT) displacement model provides a universal baseline dose metric $\dot{D}_{\text{NRT}}$, molecular dynamics simulations reveal that dense thermal spikes inside energetic collision cascades cause most displaced atoms to recombine athermally within picoseconds. To quantify surviving freely migrating and clustered Frenkel pairs, the **athermal recombination-corrected dpa (arc-dpa)** model multiplies NRT damage by a recoil-energy-dependent efficiency $\xi(T_d) \le 1$:

$$\xi(T_d) = \frac{1 - c_{\text{arc}}}{(2 T_d / E_d)^{b_{\text{arc}}}} + c_{\text{arc}}, \qquad K_0 = \xi\,\dot{D}_{\text{NRT}} \quad [\text{dpa/s}],$$

where $T_d$ is the damage energy, $E_d$ is the threshold displacement energy, $c_{\text{arc}} \approx 0.25\text{–}0.35$ is the high-energy saturation survival floor, and $b_{\text{arc}} > 0$ (e.g., $b_{\text{arc}} = 0.56$) controls the transition slope so that $\xi$ decreases smoothly from $1$ near threshold toward $c_{\text{arc}}$ at high recoil energy.

## 2. Steady-State Point-Defect Rate Theory and Sink vs. Recombination Regimes

Surviving vacancies ($C_v$) and self-interstitials ($C_i$, in atomic fractions) diffuse thermally with diffusivities $D_v(T)$ and $D_i(T) \gg D_v(T)$ until they either annihilate by mutual recombination (rate constant $K_{iv}$) or are absorbed at internal microstructural sinks (dislocations of density $\rho_d$ and cavities of radius $r_c$ and number density $N_c$, giving total sink strength $k_v^2 = Z_v \rho_d + 4\pi r_c N_c$ and $k_i^2 = Z_i \rho_d + 4\pi r_c N_c$). Neglecting thermal vacancy emission at moderate irradiation temperatures, steady-state balances require:

$$K_0 - K_{iv} C_i C_v - k_i^2 D_i C_i = 0, \qquad K_0 - K_{iv} C_i C_v - k_v^2 D_v C_v = 0.$$

Because equal fluxes arrive at sinks ($k_i^2 D_i C_i = k_v^2 D_v C_v$), substituting $C_i = \frac{k_v^2 D_v}{k_i^2 D_i} C_v$ gives an exact quadratic equation governed by the dimensionless recombination parameter $\eta = \frac{4 K_{iv} K_0}{D_i D_v k_i^2 k_v^2}$:

$$C_v = \frac{k_i^2 D_i}{2 K_{iv}}\left(\sqrt{1 + \eta} - 1\right).$$

- **Sink-dominated regime ($\eta \ll 1$, high sink strength or higher $T$):** $\sqrt{1 + \eta} - 1 \approx \eta/2$, giving $C_v \approx K_0 / (k_v^2 D_v) \propto K_0$. Cold-worked steels with high $\rho_d$ suppress $C_v$ and delay void nucleation.
- **Recombination-dominated regime ($\eta \gg 1$, low $T$ or annealed low-sink lattice):** $C_v \approx \sqrt{\frac{K_0 k_i^2 D_i}{K_{iv} k_v^2 D_v}} \propto K_0^{1/2}$.

## 3. Worked Example: Arc-DPA Production and Point-Defect Concentrations

Consider a synthetic BCC structural alloy with $E_d = 40.0\text{ eV}$, $T_d = 20.0\text{ keV}$, $c_{\text{arc}} = 0.280$, $b_{\text{arc}} = 0.560$, and $\dot{D}_{\text{NRT}} = 4.00 \times 10^{-7}\text{ dpa/s}$:

$$\frac{2 T_d}{E_d} = \frac{40{,}000}{40.0} = 1000, \qquad \xi = \frac{1 - 0.280}{1000^{0.560}} + 0.280 = \frac{0.720}{47.863} + 0.280 = 0.2950,$$
$$K_0 = (0.2950)(4.00 \times 10^{-7}) = 1.180 \times 10^{-7}\text{ dpa/s}.$$

Now take $D_i = 2.00 \times 10^{-9}\text{ m}^2/\text{s}$, $D_v = 4.00 \times 10^{-14}\text{ m}^2/\text{s}$, $K_{iv} = 1.00 \times 10^{16}\text{ s}^{-1}$, $k_i^2 = 1.20 \times 10^{14}\text{ m}^{-2}$, and $k_v^2 = 1.00 \times 10^{14}\text{ m}^{-2}$:

$$\eta = \frac{4(1.00 \times 10^{16})(1.180 \times 10^{-7})}{(2.00 \times 10^{-9})(4.00 \times 10^{-14})(1.20 \times 10^{14})(1.00 \times 10^{14})} = 4.917,$$
$$C_v = \frac{(1.20 \times 10^{14})(2.00 \times 10^{-9})}{2(1.00 \times 10^{16})}\left(\sqrt{1 + 4.917} - 1\right) = (1.20 \times 10^{-11})(1.4324) = 1.719 \times 10^{-11}.$$

## 4. Assumptions and Boundaries

Mean-field rate theory treats sinks as spatially homogeneous, omits thermal vacancy re-emission near $T > 0.55\,T_m$, and ignores mobile interstitial clusters. All kinetic prefactors are synthetic instructional values.
