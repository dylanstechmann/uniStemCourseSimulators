# Bose-Einstein Condensation and Degenerate Fermi-Dirac Electron Gases

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Conserved Quantum Gases and the 3D Single-Particle Density of States

When total particle number $N$ is conserved and the thermal de Broglie wavelength $\lambda_{\text{th}} = h / \sqrt{2\pi m k_B T}$ becomes comparable to or larger than the mean interparticle spacing $n^{-1/3}$ ($n\lambda_{\text{th}}^3 \gtrsim 1$), classical Maxwell–Boltzmann statistics breaks down completely. Conserved non-relativistic particles of mass $m$ and internal spin degeneracy $g_s$ inside a 3D box of volume $V$ obey $\varepsilon(k) = \frac{\hbar^2 k^2}{2m}$, with single-particle occupations given by the Bose–Einstein ($-$) or Fermi–Dirac ($+$) grand-canonical laws from Module 4:

$$\langle n(\varepsilon) \rangle_{\text{BE/FD}} = \frac{1}{e^{\beta(\varepsilon - \mu)} \mp 1}.$$

Converting the wavevector state count $dN_{\mathbf{k}} = g_s \frac{V}{2\pi^2} k^2\,dk$ into energy using $k = \sqrt{2m\varepsilon}/\hbar$ and $dk = \sqrt{m/(2\varepsilon)}\,d\varepsilon/\hbar$ yields the **3D non-relativistic density of states**:

$$g(\varepsilon)\,d\varepsilon = \frac{g_s V}{4\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2} \varepsilon^{1/2}\,d\varepsilon.$$

In three dimensions, $g(\varepsilon) \propto \varepsilon^{1/2}$ vanishes smoothly at $\varepsilon = 0$, driving two profoundly opposite macroscopic quantum phases as $T \to 0$: non-interacting bosons undergo **Bose–Einstein condensation (BEC)** into the single $\varepsilon = 0$ ground state, whereas spin-$1/2$ fermions stack into a rigid **Fermi sea** sustaining enormous zero-temperature degeneracy pressure.

## 2. First-Principles Derivation: 3D Ideal BEC, Fermi Degeneracy Pressure, and the Sommerfeld Expansion

### 2.1 Ideal 3D Bose–Einstein Condensation: Critical Temperature $T_c$ and Condensate Fraction

For conserved spinless bosons ($g_s = 1$, $\varepsilon \ge 0$), requiring $\langle n(\varepsilon) \rangle \ge 0$ for every orbital enforces $\mu \le 0$. Approximating the discrete sum $N = \sum_{\mathbf{k}} \langle n(\varepsilon_{\mathbf{k}}) \rangle$ by the continuum integral $\int_0^\infty g(\varepsilon)\langle n(\varepsilon)\rangle\,d\varepsilon$ assigns **zero weight** to the $\varepsilon = 0$ ground state because $g(0) = 0$. Separating the ground state $N_0 = (e^{-\beta\mu} - 1)^{-1}$ explicitly from the excited continuum $N_{\text{ex}}$ gives:

$$N = N_0 + N_{\text{ex}}(T, \mu), \qquad N_{\text{ex}}(T, \mu) = \frac{V}{4\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2}\int_0^\infty \frac{\varepsilon^{1/2}\,d\varepsilon}{e^{\beta(\varepsilon - \mu)} - 1}.$$

Changing variable to $x = \beta\varepsilon$ and noting $\frac{1}{4\pi^2}\left(\frac{2 m k_B T}{\hbar^2}\right)^{3/2} = \frac{2}{\sqrt{\pi}\,\lambda_{\text{th}}^3}$ yields:

$$N_{\text{ex}}(T, \mu) = \frac{V}{\lambda_{\text{th}}^3}\,\frac{2}{\sqrt{\pi}}\int_0^\infty \frac{x^{1/2}\,dx}{z^{-1} e^x - 1} = \frac{V}{\lambda_{\text{th}}^3}\,g_{3/2}(z), \qquad z \equiv e^{\beta\mu} \in (0, 1],$$

where $g_{3/2}(z) \equiv \sum_{m=1}^\infty \frac{z^m}{m^{3/2}}$ is the Bose polylogarithm. Because $g_{3/2}(z)$ increases monotonically on $(0, 1]$, the excited states possess a **finite upper capacity** achieved at $\mu = 0$ ($z = 1$), where $g_{3/2}(1) = \zeta(3/2) \approx 2.612375$:

$$N_{\text{ex,max}}(T) = V\,\frac{\zeta(3/2)}{\lambda_{\text{th}}^3} = V\,\zeta(3/2)\left(\frac{2\pi m k_B T}{h^2}\right)^{3/2}.$$

Setting $N_{\text{ex,max}}(T_c) = N$ defines the **BEC critical temperature** $T_c$ for number density $n = N/V$:

$$n \lambda_{\text{th}}(T_c)^3 = \zeta(3/2) \implies T_c = \frac{h^2}{2\pi m k_B}\left(\frac{n}{\zeta(3/2)}\right)^{2/3} = \frac{2\pi\hbar^2}{m k_B}\left(\frac{n}{2.61238}\right)^{2/3}.$$

For $T < T_c$, $\mu$ stays pinned at $\mathcal{O}(-k_B T / N) \approx 0$, excited states saturate at $N_{\text{ex}}(T) = N(T/T_c)^{3/2}$, and the remaining bosons macroscopically occupy the single $\mathbf{k} = \mathbf{0}$ ground state with **condensate fraction**:

$$\frac{N_0(T)}{N} = 1 - \frac{N_{\text{ex}}(T)}{N} = 1 - \left(\frac{T}{T_c}\right)^{3/2} \qquad (T \le T_c).$$

Because condensed ground-state bosons carry zero kinetic energy and zero momentum, both internal energy $U(T) = \frac{3}{2} k_B T \frac{V}{\lambda_{\text{th}}^3} \zeta(5/2)$ ($\zeta(5/2) \approx 1.34149$) and pressure $P(T) = \frac{2}{3} U/V \propto T^{5/2}$ below $T_c$ depend solely on temperature and are completely independent of density $n$! Differentiating $U(T)$ yields $C_V(T) = \frac{15}{4} \frac{\zeta(5/2)}{\zeta(3/2)} N k_B (T/T_c)^{3/2}$, peaking at a sharp cusp $C_V(T_c) \approx 1.925\,N k_B$ before decreasing toward the classical $\frac{3}{2} N k_B$ ceiling for $T \gg T_c$.

### 2.2 Degenerate Spin-$1/2$ Fermi Gas: Fermi Energy $E_F$ and Degeneracy Pressure $P_0$

For spin-$1/2$ conduction electrons ($g_s = 2$), the Pauli exclusion principle caps every orbital at $n_{\mathbf{k},\sigma} \le 1$. As $T \to 0$, the Fermi–Dirac occupation sharpens into a Heaviside step function $\langle n(\varepsilon) \rangle = \Theta(E_F - \varepsilon)$, filling all states inside a momentum sphere of **Fermi wavevector** $k_F$ and **Fermi energy** $E_F = \frac{\hbar^2 k_F^2}{2m}$:

$$N = \int_0^{E_F} g(\varepsilon)\,d\varepsilon = \frac{V}{2\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2} \int_0^{E_F} \varepsilon^{1/2}\,d\varepsilon = \frac{V}{3\pi^2}\left(\frac{2m E_F}{\hbar^2}\right)^{3/2} = \frac{V k_F^3}{3\pi^2}.$$

Solving for $k_F$, $E_F$, and the **Fermi temperature** $T_F \equiv E_F / k_B$ yields:

$$k_F = \left(3\pi^2 n\right)^{1/3}, \qquad E_F = \frac{\hbar^2}{2m}\left(3\pi^2 n\right)^{2/3}, \qquad g(E_F) = \frac{3 N}{2 E_F}.$$

Integrating the total zero-temperature kinetic energy $U_0 = \int_0^{E_F} \varepsilon\,g(\varepsilon)\,d\varepsilon$ gives:

$$U_0 = \frac{V}{2\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2}\frac{2}{5} E_F^{5/2} = \frac{3}{5} N E_F \propto N^{5/3} V^{-2/3}.$$

Differentiating $U_0(V)$ at constant $N$ and $S = 0$ proves that even at absolute zero, Pauli exclusion sustains a massive **Fermi degeneracy pressure**:

$$P_0 = -\left(\frac{\partial U_0}{\partial V}\right)_{N, S=0} = \frac{2}{3}\frac{U_0}{V} = \frac{2}{5} n E_F = \frac{(3\pi^2)^{2/3}\hbar^2}{5m}\,n^{5/3}.$$

This purely quantum pressure stabilizes ordinary metals against collapse and supports white-dwarf stars against gravitational implosion.

### 2.3 Sommerfeld Expansion and Linear Electronic Heat Capacity $C_{V,\text{el}} \propto T$

At finite cryogenic or room temperatures ($T \ll T_F$), thermal excitations are restricted by Pauli blocking to an energy shell of width $\sim k_B T$ centered on $\mu \approx E_F$. For any smooth integrand $H(\varepsilon)$ vanishing at $\varepsilon = 0$, integrating by parts against $-\partial f_{\text{FD}} / \partial\varepsilon$ (which is an even, sharply peaked kernel centered at $\varepsilon = \mu$) and Taylor-expanding $H(\varepsilon)$ around $\mu$ produces the **Sommerfeld expansion**:

$$\int_0^\infty H(\varepsilon) f_{\text{FD}}(\varepsilon)\,d\varepsilon = \int_0^\mu H(\varepsilon)\,d\varepsilon + \frac{\pi^2}{6}(k_B T)^2 H'(\mu) + \frac{7\pi^4}{360}(k_B T)^4 H'''(\mu) + \cdots,$$

where $\int_{-\infty}^\infty \frac{x^2 e^x}{(e^x + 1)^2}\,dx = \frac{\pi^2}{3}$ supplies the exact $\pi^2/6$ coefficient. Applying this identity to particle conservation ($H(\varepsilon) = g(\varepsilon) \propto \varepsilon^{1/2}$, so $g'(E_F) = \frac{g(E_F)}{2 E_F}$) gives the quadratic chemical-potential shift:

$$N \approx \int_0^{E_F} g(\varepsilon)\,d\varepsilon + (\mu - E_F)g(E_F) + \frac{\pi^2}{6}(k_B T)^2 g'(E_F) \implies \mu(T) \approx E_F\left[1 - \frac{\pi^2}{12}\left(\frac{T}{T_F}\right)^2\right].$$

Applying the same expansion to $U(T)$ ($H(\varepsilon) = \varepsilon g(\varepsilon)$, whose derivative at $E_F$ is $g(E_F) + E_F g'(E_F)$) and substituting $\mu(T) - E_F = -\frac{\pi^2}{6}(k_B T)^2 g'(E_F)/g(E_F)$ cancels the $E_F g'(E_F)$ term identically:

$$U(T) \approx U_0 + \frac{\pi^2}{6} g(E_F)\,(k_B T)^2 = \frac{3}{5} N E_F + \frac{\pi^2}{4} N k_B T \left(\frac{T}{T_F}\right).$$

Differentiating with respect to $T$ yields the celebrated **Sommerfeld linear electronic heat capacity**:

$$C_{V,\text{el}}(T) = \left(\frac{\partial U}{\partial T}\right)_{V,N} = \frac{\pi^2}{3} g(E_F) k_B^2 T = \frac{\pi^2}{2} N k_B \left(\frac{T}{T_F}\right) \equiv \gamma_e T.$$

Only the tiny fraction $\sim T/T_F$ of conduction electrons near the Fermi surface participates in thermal excitation, resolving the classical Drude paradox of why metallic electrons contribute negligibly to room-temperature heat capacity while dominating over $T^3$ Debye phonons at liquid-helium temperatures.

## 3. Quantitative Scaling & Regime Comparison Table

| Quantum Gas / Regime | Degeneracy Criterion | Chemical Potential $\mu(T)$ | Pressure $P(T, n)$ | Heat Capacity $C_V(T)$ |
| --- | --- | --- | --- | --- |
| Classical Boltzmann gas | $n\lambda_{\text{th}}^3 \ll 1$ | $k_B T \ln(n\lambda_{\text{th}}^3/g_s) < 0$ | $n k_B T$ | $\frac{3}{2} N k_B$ |
| Ideal 3D BEC ($T < T_c$) | $n\lambda_{\text{th}}^3 > \zeta(3/2) \approx 2.612$ | $\mu \approx 0^-$ (pinned) | $\frac{\zeta(5/2)}{\lambda_{\text{th}}^3} k_B T \propto T^{5/2}$ ($n$-indep.) | $1.925\,N k_B (T/T_c)^{3/2}$ |
| Ideal 3D Bose gas ($T > T_c$) | $n\lambda_{\text{th}}^3 < 2.612$ | $\mu < 0$ decreasing with $T$ | Lower than $n k_B T$ (bunching) | Decays from $1.925\,Nk_B$ to $\frac{3}{2}Nk_B$ |
| Degenerate Fermi gas ($T \ll T_F$) | $n\lambda_{\text{th}}^3 \gg 1$ ($T \ll T_F$) | $E_F\left[1 - \frac{\pi^2}{12}(T/T_F)^2\right] > 0$ | $\frac{2}{5} n E_F\left[1 + \frac{5\pi^2}{12}(T/T_F)^2\right]$ | $\frac{\pi^2}{2} N k_B (T/T_F) = \gamma_e T$ |
| 2D non-interacting Bose gas | Constant $g(\varepsilon) = \frac{m A}{2\pi\hbar^2}$ | $\mu < 0$ for all $T > 0$ | Smooth at all $T > 0$ | No 2D uniform BEC ($T_c = 0$); BKT instead |

## 4. Worked Example: Ideal BEC Onset, Fermi Energy, Degeneracy Pressure, and Sommerfeld Suppression

Evaluate two contrasting synthetic quantum gases with CODATA constants:

1. **Dilute spinless 3D boson gas ($m = 1.443 \times 10^{-25}\text{ kg}$, $n = 1.00 \times 10^{20}\text{ m}^{-3}$):**
   $$T_c = \frac{(6.62607015 \times 10^{-34})^2}{2\pi(1.443 \times 10^{-25})(1.380649 \times 10^{-23})}\left(\frac{1.00 \times 10^{20}}{2.612375}\right)^{2/3} = 3.984 \times 10^{-7}\text{ K} = 398.4\text{ nK}.$$
   At $T = 0.50\,T_c = 199.2\text{ nK}$, the macroscopic condensate fraction is $N_0/N = 1 - (0.50)^{3/2} = 0.6464$ ($64.6\%$ in the single ground state).
2. **Degenerate monovalent metallic electron gas ($m = m_e$, $n = 8.49 \times 10^{28}\text{ m}^{-3}$):**
   - **Fermi energy and Fermi temperature:**
     $$E_F = \frac{(1.054572 \times 10^{-34})^2}{2(9.109384 \times 10^{-31})}\left(3\pi^2 \times 8.49 \times 10^{28}\right)^{2/3} = 1.1285 \times 10^{-18}\text{ J} = 7.044\text{ eV},$$
     $$T_F = \frac{E_F}{k_B} = 81{,}740\text{ K}.$$
   - **Zero-temperature Pauli degeneracy pressure:**
     $$P_0 = \frac{2}{5} n E_F = 0.40 \times (8.49 \times 10^{28}\text{ m}^{-3})(1.1285 \times 10^{-18}\text{ J}) = 3.833 \times 10^{10}\text{ Pa} = 38{,}325\text{ MPa} \quad (38.33\text{ GPa}).$$
   - **Room-temperature ($T = 300\text{ K}$) Sommerfeld molar heat capacity:**
     At $T / T_F = 300 / 81{,}740 = 3.670 \times 10^{-3}$,
     $$C_{V,\text{el}}(300\text{ K}) = \frac{\pi^2}{2}(8.31446)(3.670 \times 10^{-3}) = 0.1506\text{ J/(mol}\cdot\text{K)},$$
     which is $82.8\times$ smaller than the classical ideal-gas prediction $\frac{3}{2} R = 12.47\text{ J/(mol}\cdot\text{K)}$, while the thermal de Broglie parameter $n\lambda_{\text{th}}^3 = 6{,}767 \gg 1$ confirms deep quantum degeneracy even at $300\text{ K}$.

## 5. Model Breakdown & Experimental Confounders

1. **Interparticle interactions and superfluidity in BEC:** Real Bose condensates (ultracold alkali vapors or liquid ${}^4\text{He}$) are never strictly non-interacting. Repulsive $s$-wave scattering shifts $T_c$, stabilizes the condensate against mechanical collapse, and transforms the excitation spectrum from quadratic $\hbar^2 k^2/(2m)$ to linear Bogoliubov phonons $\omega = c_s k$—the microscopic condition required for dissipationless **superfluidity** (which an ideal non-interacting BEC actually lacks!).
2. **Harmonic trapping geometry vs. uniform box:** Magneto-optical traps confine cold atoms in harmonic potentials $V(r) = \frac{1}{2}m\omega_0^2 r^2$, changing the 3D density of states from $\varepsilon^{1/2}$ to $\varepsilon^2$ and modifying the condensate fraction law from $1 - (T/T_c)^{3/2}$ to $1 - (T/T_c)^3$ (with $\zeta(3) \approx 1.202$ replacing $\zeta(3/2)$).
3. **Band structure, effective mass, and Fermi-liquid renormalization:** Real metallic conduction electrons move in periodic ionic lattices and interact via screened Coulomb repulsion and phonons. While Landau Fermi-liquid theory preserves the linear $C_{V,\text{el}} = \gamma_e T$ form, the measured Sommerfeld coefficient reflects an enhanced effective mass $m^*$ and non-spherical Fermi surface density of states $g(E_F)$ that can differ from the free-electron value by factors of $0.5\text{–}1000$ (heavy-fermion alloys).
4. **Superconducting gap opening:** Below a metal's superconducting transition temperature $T_{\text{sc}}$, attractive phonon-mediated electron pairing opens a BCS energy gap $2\Delta$ around $E_F$, causing a sharp jump in $C_{V,\text{el}}$ at $T_{\text{sc}}$ followed by exponential suppression $\propto e^{-\Delta/(k_B T)}$ rather than linear Sommerfeld decay.

*Scope boundary:* All atomic masses, electron densities, and pressures above are synthetic instructional models without cryogenic engineering, superconductor magnet qualification, or laboratory metrology claims.
