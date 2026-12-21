# Grand Canonical Ensemble, Chemical Potential, Thermal Wavelength, and Gibbs Paradox

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Open Systems, Particle Exchange, and Chemical Equilibrium

Many physical systems—an open control volume inside a fluid, an adsorbing solid surface contacting a vapor, or a single quantum orbital inside a degenerate gas—exchange **both energy and particles** with a macroscopic reservoir at fixed temperature $T$ and chemical potential $\mu$. Treating the subsystem and reservoir together as an isolated microcanonical composite with fixed $E_{\text{tot}} = E_r + E_R$ and $N_{\text{tot}} = N_r + N_R$ generalizes the canonical Boltzmann factor cleanly to the **grand canonical ensemble**.

Beyond modeling open boundaries, the grand canonical ensemble solves a critical technical obstacle in quantum statistical mechanics: enforcing the global constraint $\sum_k n_k = N$ across single-particle orbitals $k$ is combinatorially intractable in the canonical ensemble, whereas summing freely over all $N \ge 0$ weighted by $e^{\beta \mu N}$ factorizes the grand partition function completely into a product over independent single-particle quantum orbitals. This factorization yields both the Fermi–Dirac and Bose–Einstein occupation laws in three lines of algebra.

## 2. First-Principles Derivation: Grand Potential, Compressibility Fluctuations, and Quantum Occupations

### 2.1 Grand Canonical Partition Function and Grand Potential $\Phi_G = -PV$

For a subsystem microstate $r$ containing $N_r$ particles and energy $E_r$ coupled to a macroscopic reservoir ($E_r \ll E_{\text{tot}}, N_r \ll N_{\text{tot}}$), expand the reservoir entropy $S_R(E_{\text{tot}} - E_r, N_{\text{tot}} - N_r) = k_B \ln \Omega_R$ to first order:

$$\ln \Omega_R(E_{\text{tot}} - E_r, N_{\text{tot}} - N_r) \approx \ln \Omega_R(E_{\text{tot}}, N_{\text{tot}}) - \left(\frac{\partial \ln \Omega_R}{\partial E_R}\right)_{V,N} E_r - \left(\frac{\partial \ln \Omega_R}{\partial N_R}\right)_{V,E} N_r.$$

From the fundamental thermodynamic identity $dU = T\,dS - P\,dV + \mu\,dN$, rearranging for $dS = \frac{1}{T}dU + \frac{P}{T}dV - \frac{\mu}{T}dN$ identifies $(\partial \ln\Omega_R/\partial E_R) = \beta$ and $(\partial \ln\Omega_R/\partial N_R) = -\beta\mu$. Exponentiating and normalizing across all particle numbers $N \ge 0$ and all $N$-particle microstates $r$ defines the **grand canonical probability** and **grand partition function** $\mathcal{Z}(T, V, \mu)$:

$$P_r = \frac{e^{-\beta(E_r - \mu N_r)}}{\mathcal{Z}}, \qquad \mathcal{Z}(T, V, \mu) \equiv \sum_{N=0}^\infty \sum_{r(N)} e^{-\beta(E_r - \mu N)} = \sum_{N=0}^\infty \lambda^N Z_N(T, V),$$

where $\lambda \equiv e^{\beta\mu}$ is the **fugacity** (absolute activity). Substituting $P_r$ into the Gibbs entropy $S = -k_B \sum_r P_r \ln P_r$:

$$S = -k_B \sum_r P_r \left[-\beta(E_r - \mu N_r) - \ln\mathcal{Z}\right] = \frac{\langle E \rangle - \mu \langle N \rangle}{T} + k_B \ln\mathcal{Z}.$$

Rearranging defines the **grand potential** (Landau potential) $\Phi_G \equiv U - TS - \mu N$:

$$\Phi_G(T, V, \mu) = -k_B T \ln\mathcal{Z}(T, V, \mu).$$

Because $U(S, V, N)$ is an extensive homogeneous function of degree $1$, Euler's theorem gives $U = TS - PV + \mu N$, which immediately yields the universal equation of state:

$$\Phi_G(T, V, \mu) = U - TS - \mu N = -P V \implies P V = k_B T \ln\mathcal{Z}(T, V, \mu),$$

with exact differential $d\Phi_G = -S\,dT - P\,dV - \langle N \rangle\,d\mu$.

### 2.2 Particle-Number Fluctuations and Isothermal Compressibility

Differentiating $\ln\mathcal{Z}$ with respect to $\mu$ at constant $(T, V)$ generates particle-number cumulants just as $\partial/\partial\beta$ generated energy cumulants:

$$\langle N \rangle = k_B T \left(\frac{\partial \ln\mathcal{Z}}{\partial \mu}\right)_{T,V} = -\left(\frac{\partial \Phi_G}{\partial \mu}\right)_{T,V},$$

$$\sigma_N^2 = \langle N^2 \rangle - \langle N \rangle^2 = (k_B T)^2 \left(\frac{\partial^2 \ln\mathcal{Z}}{\partial \mu^2}\right)_{T,V} = k_B T \left(\frac{\partial \langle N \rangle}{\partial \mu}\right)_{T,V}.$$

To express $(\partial \langle N \rangle / \partial \mu)_{T,V}$ in terms of a directly measurable mechanical response function, use the intensive Gibbs–Duhem identity at constant $T$: $dP = n\,d\mu$ where $n = \langle N \rangle / V$ (so $d\mu = dP / n$). Applying the chain rule at constant $T$ and $V$ (noting $V = \langle N \rangle / n$ so $(\partial n / \partial P)_T = -n V^{-1}(\partial V / \partial P)_{T,N} = n\kappa_T$):

$$\left(\frac{\partial \langle N \rangle}{\partial \mu}\right)_{T,V} = V \left(\frac{\partial n}{\partial P}\right)_T \left(\frac{\partial P}{\partial \mu}\right)_T = V\,(n \kappa_T)\,n = \frac{\langle N \rangle^2}{V}\,\kappa_T,$$

where $\kappa_T \equiv -\frac{1}{V}\left(\frac{\partial V}{\partial P}\right)_{T,N}$ is the **isothermal compressibility**. Substituting into $\sigma_N^2$ proves the **grand-canonical fluctuation–compressibility theorem**:

$$\sigma_N^2 = k_B T\,\frac{\langle N \rangle^2}{V}\,\kappa_T \implies \frac{\sigma_N}{\langle N \rangle} = \sqrt{\frac{k_B T\,\kappa_T}{V}}.$$

For an ideal classical gas ($P = n k_B T$, $\kappa_T = 1/P = V / (\langle N \rangle k_B T)$), this reduces to exact Poisson statistics $\sigma_N^2 = \langle N \rangle$ ($\sigma_N / \langle N \rangle = 1/\sqrt{\langle N \rangle}$). In contrast, near a liquid–vapor critical point where $\kappa_T \to \infty$, density fluctuations grow macroscopic, producing **critical opalescence**!

### 2.3 Classical Dilute Limit, Sackur–Tetrode Entropy, and Langmuir Adsorption

For a dilute classical monatomic gas of spin degeneracy $g_s$ with indistinguishability factor $1/N!$, $Z_N = \frac{1}{N!}(g_s V / \lambda_{\text{th}}^3)^N$, so the grand partition sum collapses to an exact exponential:

$$\mathcal{Z} = \sum_{N=0}^\infty \frac{1}{N!}\left(\frac{\lambda g_s V}{\lambda_{\text{th}}^3}\right)^N = \exp\!\left(\frac{\lambda g_s V}{\lambda_{\text{th}}^3}\right).$$

Evaluating $\langle N \rangle = \lambda \partial \ln\mathcal{Z}/\partial \lambda = \lambda g_s V / \lambda_{\text{th}}^3$ immediately recovers both the ideal-gas law $P V = k_B T \ln\mathcal{Z} = \langle N \rangle k_B T$ and the classical chemical potential and **Sackur–Tetrode entropy**:

$$\mu = k_B T \ln\!\left(\frac{n \lambda_{\text{th}}^3}{g_s}\right), \qquad S = N k_B \left[\ln\!\left(\frac{g_s}{n\lambda_{\text{th}}^3}\right) + \frac{5}{2}\right].$$

Likewise, for $M$ independent substrate adsorption sites that each bind either $0$ particles ($E = 0$) or $1$ particle ($E = -\varepsilon_b$), $\mathcal{Z} = \left(1 + e^{\beta(\mu + \varepsilon_b)}\right)^M$, giving fractional occupancy (**Langmuir isotherm**):

$$\theta = \frac{\langle N \rangle}{M} = \frac{e^{\beta(\mu + \varepsilon_b)}}{1 + e^{\beta(\mu + \varepsilon_b)}} = \frac{P}{P + P_0(T)}, \qquad P_0(T) = \frac{k_B T}{g_s \lambda_{\text{th}}^3} e^{-\beta\varepsilon_b}.$$

### 2.4 First-Principles Derivation of Fermi–Dirac and Bose–Einstein Occupations

Consider a gas of non-interacting identical quantum particles occupying single-particle eigenstates $k$ of energies $\varepsilon_k$. A complete many-body microstate is specified solely by the occupation numbers $\{n_k\}$, with total energy $E = \sum_k n_k \varepsilon_k$ and total particle number $N = \sum_k n_k$. Because $\mathcal{Z}$ sums over all $N \ge 0$ without restricting $\sum_k n_k$, the grand sum factorizes identically across every single-particle orbital $k$:

$$\mathcal{Z} = \sum_{\{n_k\}} \exp\!\left[-\beta\sum_k n_k(\varepsilon_k - \mu)\right] = \prod_k \left(\sum_{n_k} e^{-\beta n_k (\varepsilon_k - \mu)}\right) \equiv \prod_k \mathcal{Z}_k.$$

Quantum exchange symmetry fixes the allowed values of $n_k$:
- **Fermions (half-integer spin, antisymmetric wavefunction, Pauli exclusion):** $n_k \in \{0, 1\}$, so:
  $$\mathcal{Z}_k^{\text{FD}} = 1 + e^{-\beta(\varepsilon_k - \mu)} \implies \langle n_k \rangle_{\text{FD}} = -\frac{1}{\beta}\frac{\partial \ln \mathcal{Z}_k^{\text{FD}}}{\partial \varepsilon_k} = \frac{e^{-\beta(\varepsilon_k - \mu)}}{1 + e^{-\beta(\varepsilon_k - \mu)}} = \frac{1}{e^{\beta(\varepsilon_k - \mu)} + 1}.$$
- **Bosons (integer spin, symmetric wavefunction, unlimited occupation):** $n_k \in \{0, 1, 2, \dots\}$. Convergence of the geometric series requires $\mu < \varepsilon_k$ for every orbital $k$, giving:
  $$\mathcal{Z}_k^{\text{BE}} = \sum_{n=0}^\infty \left(e^{-\beta(\varepsilon_k - \mu)}\right)^n = \frac{1}{1 - e^{-\beta(\varepsilon_k - \mu)}} \implies \langle n_k \rangle_{\text{BE}} = -\frac{1}{\beta}\frac{\partial \ln \mathcal{Z}_k^{\text{BE}}}{\partial \varepsilon_k} = \frac{1}{e^{\beta(\varepsilon_k - \mu)} - 1}.$$

The grand potential simultaneously yields $\Phi_G = \mp k_B T \sum_k \ln\!\left(1 \pm e^{-\beta(\varepsilon_k - \mu)}\right)$ (upper sign fermions, lower sign bosons). In the dilute high-temperature limit $e^{\beta(\varepsilon_k - \mu)} \gg 1$ ($\lambda = e^{\beta\mu} \ll 1$), the $\pm 1$ denominator term is negligible and both quantum distributions converge smoothly to classical Maxwell–Boltzmann occupation $\langle n_k \rangle \approx e^{-\beta(\varepsilon_k - \mu)}$.

## 3. Quantitative Scaling & Regime Comparison Table

| Regime / Distribution | Grand Sum $\mathcal{Z}_k$ | Mean Occupation $\langle n_k \rangle$ | Occupation Variance $\sigma_{n_k}^2$ | Validity & Degeneracy Signature |
| --- | --- | --- | --- | --- |
| Classical dilute gas ($n\lambda_{\text{th}}^3 \ll 1$) | $\exp\!\left(\lambda e^{-\beta\varepsilon_k}\right)$ | $e^{-\beta(\varepsilon_k - \mu)} \ll 1$ | $\langle n_k \rangle$ (Poissonian) | $\mu < 0$ large; Sackur–Tetrode $S > 0$ valid |
| Fermi–Dirac (spin-$\frac{1}{2}$ fermions) | $1 + e^{-\beta(\varepsilon_k - \mu)}$ | $\frac{1}{e^{\beta(\varepsilon_k - \mu)} + 1} \le 1$ | $\langle n_k \rangle(1 - \langle n_k \rangle)$ (sub-Poissonian) | Pauli antibunching; $\mu \to E_F > 0$ as $T \to 0$ |
| Bose–Einstein (conserved bosons) | $\left(1 - e^{-\beta(\varepsilon_k - \mu)}\right)^{-1}$ | $\frac{1}{e^{\beta(\varepsilon_k - \mu)} - 1} \ge 0$ | $\langle n_k \rangle(1 + \langle n_k \rangle)$ (super-Poissonian) | Boson bunching; $\mu \le \varepsilon_0$ strictly enforced |
| Non-conserved bosons (photons/phonons) | $\left(1 - e^{-\beta\hbar\omega_k}\right)^{-1}$ | $\frac{1}{e^{\beta\hbar\omega_k} - 1}$ | $\langle n_k \rangle(1 + \langle n_k \rangle)$ | $\mu \equiv 0$; number fluctuates freely with $T$ |
| Interacting fluid (compressibility) | $\sum_N \lambda^N Z_N$ | $\langle N \rangle = n V$ | $n k_B T \kappa_T \langle N \rangle$ | $\kappa_T < \kappa_{\text{ideal}}$ suppresses $\sigma_N$; $\kappa_T \to \infty$ at $T_c$ |

## 4. Worked Example: Quantum Concentration, Sackur–Tetrode Entropy, and Compressibility Fluctuations

First evaluate a synthetic spinless monatomic gas ($g_s = 1$, $m = 6.6465 \times 10^{-27}\text{ kg}$) at $T = 300\text{ K}$ and number density $n = 2.414 \times 10^{25}\text{ m}^{-3}$:

1. **Thermal de Broglie wavelength and degeneracy parameter:**
   $$\lambda_{\text{th}} = \frac{6.62607015 \times 10^{-34}}{\sqrt{2\pi(6.6465 \times 10^{-27})(1.380649 \times 10^{-23})(300)}} = 5.0381 \times 10^{-11}\text{ m},$$
   $$n\lambda_{\text{th}}^3 = (2.414 \times 10^{25})(5.0381 \times 10^{-11})^3 = 3.0870 \times 10^{-6} \ll 1.$$
   Because $n\lambda_{\text{th}}^3 \ll 1$, wavepackets are spaced roughly $69\times$ wider than $\lambda_{\text{th}}$, validating the classical dilute expansion.
2. **Chemical potential and molar Sackur–Tetrode entropy:**
   $$\mu = k_B T \ln(n\lambda_{\text{th}}^3) = (8.61733 \times 10^{-5}\text{ eV/K})(300\text{ K})(-12.6883) = -0.3280\text{ eV},$$
   $$S_m = R\left[-\ln(n\lambda_{\text{th}}^3) + \frac{5}{2}\right] = (8.31446)(12.6883 + 2.5000) = 126.28\text{ J/(mol}\cdot\text{K)}.$$
3. **Grand-canonical fluctuation–compressibility check in a non-ideal open nanovolume:**
   Consider an open synthetic control volume $V = 4.00 \times 10^{-24}\text{ m}^3$ at $T = 300\text{ K}$ with mean density $n = 2.50 \times 10^{25}\text{ m}^{-3}$ ($\langle N \rangle = 100$) where short-range repulsion lowers isothermal compressibility to $\kappa_T = 3.20 \times 10^{-6}\text{ Pa}^{-1}$ (compared to $\kappa_{T,\text{ideal}} = (n k_B T)^{-1} = 9.657 \times 10^{-6}\text{ Pa}^{-1}$). The relative RMS particle-number fluctuation is:
   $$\frac{\sigma_N}{\langle N \rangle} = \sqrt{\frac{k_B T\,\kappa_T}{V}} = \sqrt{\frac{(1.380649 \times 10^{-23})(300)(3.20 \times 10^{-6})}{4.00 \times 10^{-24}}} = \sqrt{3.3136 \times 10^{-3}} = 0.05756 \quad (5.76\%),$$
   significantly narrower than the ideal-gas Poisson spread $1/\sqrt{100} = 10.0\%$ because repulsive interactions resist density crowding.

## 5. Model Breakdown & Experimental Confounders

1. **Third-law failure of Sackur–Tetrode as $T \to 0$:** Because $\ln(n\lambda_{\text{th}}^3) \to +\infty$ as $T \to 0$, the classical Sackur–Tetrode formula predicts unphysical negative entropy once $n\lambda_{\text{th}}^3 \gtrsim e^{5/2} \approx 12.2$. Quantum exchange statistics (Bose–Einstein condensation or Fermi degeneracy) intervenes well before this limit and drives $S \to 0$ as $T \to 0$.
2. **Breakdown of grand-canonical equivalence at first-order phase coexistence:** Inside a two-phase liquid–vapor coexistence region where $\kappa_T \to \infty$ (flat isotherm), fixing $\mu = \mu_{\text{coex}}$ produces a bimodal probability distribution jumping between all-vapor and all-liquid volumes rather than a narrow Gaussian around a single density.
3. **Lateral interactions and multilayer confounding in Langmuir adsorption:** Real solid surfaces exhibit adsorbate–adsorbate interactions (Frumkin/Ising coupling), energetic site heterogeneity (Freundlich deviations), and second-layer condensation at moderate relative pressure (BET isotherm), all of which violate the single-occupancy independent-site grand sum $\mathcal{Z} = z_{\text{site}}^M$.
4. **Canonical finite-size constraints in mesoscopic traps:** In isolated ultracold atomic traps or single quantum dots with small fixed $N$, canonical particle-number conservation suppresses the macroscopic ground-state fluctuation divergence $\sigma_{n_0}^2 = \langle n_0 \rangle(1 + \langle n_0 \rangle)$ that appears unphysically in the grand canonical treatment of an ideal Bose condensate.

*Scope boundary:* All gas densities, compressibilities, and adsorption parameters above are synthetic pedagogical models without experimental metrology, vacuum-engineering, or chemical-process claims.
