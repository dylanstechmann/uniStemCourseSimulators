# Microstates, Multiplicity, Stirling Approximation, and Boltzmann Entropy

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Macrostates, Microstates, and the Microcanonical Postulate

Classical thermodynamics tracks macroscopic state variables such as internal energy $U$, volume $V$, particle number $N$, and magnetization $M$, treating entropy $S$ and temperature $T$ as phenomenological state functions. Equilibrium statistical mechanics derives these macroscopic laws by counting the discrete quantum eigenstates compatible with the macroscopic constraints. Each complete specification of the system's quantum numbers compatible with $(U, V, N)$ is a **microstate**, whereas the set of all microstates sharing the same macroscopic observables constitutes a **macrostate** of **multiplicity** $\Omega(U, V, N)$.

The **fundamental postulate of equilibrium statistical mechanics** (microcanonical ensemble) asserts that an isolated macroscopic system in equilibrium is equally likely to occupy any of its accessible microstates within a thin energy shell $[U, U + \delta U]$, assigning uniform probability $p_i = 1/\Omega$. Consider two weakly interacting subsystems $A$ and $B$ forming an isolated composite system with fixed total energy $U_{\text{tot}} = U_A + U_B$ and negligible interface interaction energy. Because every accessible microstate of $A$ pairs independently with every accessible microstate of $B$, the composite multiplicity at a given partition $(U_A, U_B)$ multiplies:

$$\Omega_{\text{tot}}(U_A) = \Omega_A(U_A)\,\Omega_B(U_{\text{tot}} - U_A).$$

Macroscopic thermodynamics requires entropy to be additive across weakly coupled subsystems: $S_{\text{tot}} = S_A + S_B$. The unique continuous function converting multiplicative probabilities and multiplicities into additive thermodynamic entropy is the logarithm, yielding **Boltzmann's entropy formula**:

$$S(U, V, N) = k_B \ln \Omega(U, V, N),$$

where $k_B = 1.380649 \times 10^{-23}\text{ J/K}$ is Boltzmann's constant. Maximizing $\Omega_{\text{tot}}$ with respect to energy transfer $U_A$ is equivalent to maximizing $\ln \Omega_{\text{tot}} = \ln \Omega_A + \ln \Omega_B$, which immediately identifies statistical temperature as an energy derivative of entropy.

## 2. First-Principles Derivation: Combinatorial Multiplicities, Stirling Entropy, Statistical Temperature, and Equilibrium Sharpness

### 2.1 Exact Combinatorial Multiplicities: Two-State Paramagnet and Einstein Solid

Two discrete quantum lattice models provide exact, closed-form multiplicities without phase-space measure subtleties:

1. **Two-state spin-$1/2$ paramagnet:** Consider $N$ distinguishable, non-interacting lattice spins in a static magnetic field $B$, where each site $j \in \{1, \dots, N\}$ occupies either the aligned state ($\uparrow$, energy $-\mu B$) or the antialigned state ($\downarrow$, energy $+\mu B$). A macrostate with $n_\uparrow$ aligned spins and $n_\downarrow = N - n_\uparrow$ antialigned spins fixes total energy $U = (n_\downarrow - n_\uparrow)\mu B = (N - 2n_\uparrow)\mu B$ and net magnetic moment $M = (2n_\uparrow - N)\mu$. Counting all distinct ways to select $n_\uparrow$ sites out of $N$ distinguishable lattice positions yields the exact binomial multiplicity:

$$\Omega_{\text{spin}}(N, n_\uparrow) = \binom{N}{n_\uparrow} = \frac{N!}{n_\uparrow!\,(N - n_\uparrow)!}.$$

Because $U$ is bounded both below ($-N\mu B$) and above ($+N\mu B$), $\Omega_{\text{spin}}$ rises to a maximum at half-filling $n_\uparrow = N/2$ ($U = 0$) and decreases symmetrically for $n_\uparrow < N/2$ ($U > 0$).

2. **Einstein harmonic-oscillator solid:** Consider $N$ distinguishable 3D isotropic quantum harmonic oscillators—equivalently $M = 3N$ independent 1D harmonic oscillator modes of identical angular frequency $\omega$—sharing $q$ indistinguishable energy quanta of size $\hbar\omega$. Ignoring the constant zero-point offset $\frac{1}{2}M\hbar\omega$, the excitation energy is $U = q\hbar\omega = \sum_{j=1}^{M} n_j \hbar\omega$ with non-negative integers $n_j \in \{0, 1, 2, \dots\}$. Representing each quantum by a dot and each boundary between adjacent oscillators by a vertical bar requires arranging $q$ dots and $M - 1$ bars along $q + M - 1$ positions (**stars-and-bars** bijection):

$$\Omega_{\text{Ein}}(M, q) = \binom{q + M - 1}{q} = \frac{(q + M - 1)!}{q!\,(M - 1)!}.$$

Because $q$ is unbounded above, $\Omega_{\text{Ein}}(M, q)$ increases strictly monotonically with $q$ for every $M \ge 2$.

### 2.2 Stirling's Asymptotic Expansion and Boltzmann Entropy

For macroscopic systems ($N \sim 10^{23}$), direct evaluation of factorials is impossible. Using Euler's Gamma integral $n! = \int_0^\infty t^n e^{-t}\,dt = \int_0^\infty \exp(n\ln t - t)\,dt$ and expanding the exponent $f(t) = n\ln t - t$ around its maximum at $t = n$ (where $f'(n) = 0$ and $f''(n) = -1/n$) via Laplace's method:

$$n! \approx \int_{-\infty}^{\infty} e^{n\ln n - n} \exp\!\left(-\frac{(t - n)^2}{2n}\right) dt = \sqrt{2\pi n}\,n^n e^{-n}.$$

Taking the natural logarithm gives **Stirling's expansion**:

$$\ln n! = n\ln n - n + \frac{1}{2}\ln(2\pi n) + \frac{1}{12n} - \mathcal{O}(n^{-3}).$$

In the thermodynamic limit ($n \to \infty$), the leading $\mathcal{O}(n \ln n)$ and $\mathcal{O}(n)$ terms dominate while $\frac{1}{2}\ln(2\pi n)$ contributes only $\mathcal{O}\!\left(\frac{\ln n}{n}\right)$ to intensive entropy per particle. Applying the two-term truncation $\ln n! \approx n\ln n - n$ to the two-state paramagnet with aligned fraction $x \equiv n_\uparrow / N \in (0, 1)$ gives:

$$\ln \Omega_{\text{spin}} \approx N\ln N - N - \left(Nx\ln(Nx) - Nx\right) - \left(N(1-x)\ln\!\left(N(1-x)\right) - N(1-x)\right).$$

Canceling the $N\ln N$ and linear $N$ terms yields the intensive **Shannon–Boltzmann binary entropy** per spin:

$$\frac{S_{\text{spin}}}{N k_B} = -\left[x\ln x + (1 - x)\ln(1 - x)\right].$$

Applying the same truncation to the Einstein solid for $M \gg 1$ and $q \gg 1$ (so $M - 1 \approx M$) yields:

$$\frac{S_{\text{Ein}}(M, q)}{k_B} = \ln\Omega_{\text{Ein}} \approx (q + M)\ln(q + M) - q\ln q - M\ln M = M\left[(1 + \bar{q})\ln(1 + \bar{q}) - \bar{q}\ln\bar{q}\right],$$

where $\bar{q} \equiv q / M$ is the mean quantum occupation per oscillator mode.

### 2.3 Statistical Temperature, Thermal Equilibrium, and Negative-Temperature Regimes

When two weakly coupled subsystems $A$ and $B$ exchange energy at fixed total energy $U_{\text{tot}} = U_A + U_B$ and fixed volumes/particle numbers, the stationary condition for maximum total multiplicity $\Omega_{\text{tot}}(U_A) = \Omega_A(U_A)\,\Omega_B(U_{\text{tot}} - U_A)$ is:

$$\frac{\partial \ln \Omega_{\text{tot}}}{\partial U_A} = \left(\frac{\partial \ln \Omega_A}{\partial U_A}\right)_{V_A, N_A} - \left(\frac{\partial \ln \Omega_B}{\partial U_B}\right)_{V_B, N_B} = 0.$$

Multiplying by $k_B$ equates the two subsystems' intensive slopes $(\partial S / \partial U)_{V,N}$. Identifying this shared equilibrium parameter with the thermodynamic inverse temperature defines **statistical temperature**:

$$\frac{1}{T} \equiv \left(\frac{\partial S}{\partial U}\right)_{V,N} = k_B \left(\frac{\partial \ln \Omega}{\partial U}\right)_{V,N}.$$

If initially $1/T_A < 1/T_B$, transferring a positive heat increment $\delta Q > 0$ from $A$ to $B$ changes total entropy by $\delta S_{\text{tot}} = \left(\frac{1}{T_B} - \frac{1}{T_A}\right)\delta Q > 0$; thus energy always flows spontaneously from smaller $1/T$ to larger $1/T$.

Evaluating $1/T$ for the two models reveals stark structural contrast:
- **Einstein solid** ($U = q\hbar\omega$, $\partial/\partial U = (\hbar\omega)^{-1}\partial/\partial q$):
  $$\frac{1}{T} = \frac{k_B}{\hbar\omega}\frac{\partial}{\partial q}\left[(q+M)\ln(q+M) - q\ln q - M\ln M\right] = \frac{k_B}{\hbar\omega}\ln\!\left(1 + \frac{M}{q}\right).$$
  Inverting gives the **Planck–Einstein thermal occupation** $\bar{q} = q/M = \left(e^{\hbar\omega/(k_B T)} - 1\right)^{-1}$ directly from pure microcanonical combinatorics!
- **Two-state paramagnet** ($U = (1 - 2x)N\mu B$, $dx/dU = -(2N\mu B)^{-1}$):
  $$\frac{1}{T} = \frac{k_B}{2\mu B}\ln\!\left(\frac{x}{1 - x}\right) \implies x = \frac{1}{1 + e^{-2\mu B / (k_B T)}}, \qquad U = -N\mu B\tanh\!\left(\frac{\mu B}{k_B T}\right).$$
  When population is inverted ($x < 1/2$, $U > 0$), $\ln[x/(1-x)] < 0$, so $1/T < 0$ ($T < 0$). Because $1/T$ is negative, an inverted spin subsystem sits strictly below any positive-temperature system on the $1/T$ axis and spontaneously dumps heat into any $T > 0$ reservoir: negative absolute temperatures are physically **hotter** than $T = +\infty$.

### 2.4 Gaussian Sharpness of Thermal Equilibrium

Why can statistical mechanics equate the microcanonical ensemble average $\langle U_A \rangle$ with the single most probable partition $U_A^*$? Expanding $\ln\Omega_{\text{tot}}(q_A) = \ln\Omega_A(q_A) + \ln\Omega_B(q_{\text{tot}} - q_A)$ to second order about the equilibrium maximum $q_A^*$ (where the first derivative vanishes) yields a Gaussian distribution in $\Delta q_A = q_A - q_A^*$:

$$\Omega_{\text{tot}}(q_A) \approx \Omega_{\text{tot}}(q_A^*)\,\exp\!\left[-\frac{(\Delta q_A)^2}{2\sigma_{q_A}^2}\right], \qquad \frac{1}{\sigma_{q_A}^2} = -\left.\frac{\partial^2 \ln \Omega_{\text{tot}}}{\partial q_A^2}\right|_{q_A^*}.$$

Differentiating the Einstein solid slope $\partial \ln\Omega_A / \partial q_A = \ln(q_A + M) - \ln q_A$ once more gives the negative curvature required for thermodynamic stability:

$$\frac{\partial^2 \ln \Omega_A}{\partial q_A^2} = \frac{1}{q_A + M} - \frac{1}{q_A} = -\frac{M}{q_A(q_A + M)} < 0.$$

For two identical Einstein solids ($M_A = M_B = M$) sharing $q_{\text{tot}} = 2q^*$ quanta equally at equilibrium ($q_A^* = q_B^* = q^* = M\bar{q}$), the curvatures add:

$$\frac{1}{\sigma_{q_A}^2} = \frac{2M}{q^*(q^* + M)} \implies \sigma_{q_A} = \sqrt{\frac{q^*(q^* + M)}{2M}} = \sqrt{\frac{M}{2}\,\bar{q}(1 + \bar{q})}.$$

Consequently, the **fractional equilibrium width** collapses as $1/\sqrt{M}$:

$$\frac{\sigma_{q_A}}{q^*} = \sqrt{\frac{1 + \bar{q}}{2 M \bar{q}}} \propto M^{-1/2}.$$

For a mole of atoms ($M = 3N_A \approx 1.8 \times 10^{24}$), $\sigma_{q_A}/q^* \sim 10^{-12}$, meaning deviations exceeding one part in a billion are suppressed by factors smaller than $\exp(-10^{6})$.

## 3. Quantitative Scaling & Regime Comparison Table

| Model / Limit | Governing Multiplicity or Entropy | Temperature / Stability Behavior | Validity Bound | Primary Breakdown Signature |
| --- | --- | --- | --- | --- |
| Exact binomial paramagnet | $\Omega = \binom{N}{n_\uparrow}$, $S = k_B\ln\Omega$ | Discrete differences $\Delta S/\Delta U$; bounded spectrum | Any $N \ge 1$, $0 \le n_\uparrow \le N$ | Continuous derivative $1/T$ ill-defined for $N \lesssim 10$ |
| Stirling two-state paramagnet | $\frac{S}{Nk_B} = -[x\ln x + (1-x)\ln(1-x)]$ | $\frac{1}{T} = \frac{k_B}{2\mu B}\ln\frac{x}{1-x}$; $T < 0$ for $x < \frac{1}{2}$ | $N x \gg 1$ and $N(1-x) \gg 1$ | Two-term truncation omits $-\frac{1}{2}\ln[2\pi N x(1-x)]$ |
| Exact Einstein solid | $\Omega = \binom{q + M - 1}{q}$ | Strictly positive $T$; discrete jumps | Any $M \ge 1$, $q \ge 0$ | Combinatorial blowup for $M + q \gtrsim 10^3$ |
| High-$T$ Einstein limit ($q \gg M$) | $\frac{S}{M k_B} \approx \ln\bar{q} + 1$, $U \approx M k_B T$ | $C_V \to M k_B = 3 N k_B$ (Dulong–Petit) | $k_B T \gg \hbar\omega$ ($\bar{q} \gg 1$) | Fails below $\Theta_E = \hbar\omega/k_B$ |
| Low-$T$ Einstein limit ($q \ll M$) | $\bar{q} \approx e^{-\hbar\omega/(k_B T)}$ | $C_V \propto T^{-2} e^{-\Theta_E/T}$ (exponential freeze-out) | $k_B T \ll \hbar\omega$ | Real acoustic crystals decay as $T^3$ (Debye), not exponentially |
| Composite Gaussian equilibrium peak | $\sigma_{q_A} = \sqrt{\frac{q^*(q^* + M)}{2M}}$ | $\frac{\sigma_{q_A}}{q^*} \propto M^{-1/2}$; saddle-point equivalence | $M, q^* \gg 1$; concave $S(U)$ | Fails near first-order phase coexistence or small clusters |

## 4. Worked Example: Multiplicity, Einstein Temperature, and Equilibrium Sharpness

Consider three benchmark calculations on synthetic discrete models:

1. **Exact discrete two-state multiplicity ($N = 12, n_\uparrow = 4$):**
   $$\Omega = \frac{12!}{4!\,8!} = \frac{12 \times 11 \times 10 \times 9}{24} = 495,$$
   $$S = k_B \ln(495) = (1.380649 \times 10^{-23}\text{ J/K})(6.20456) = 8.5663 \times 10^{-23}\text{ J/K}.$$
   Comparing against the two-term Stirling formula at $x = 4/12 = 1/3$ gives $S_{\text{Stirling}} = 12 k_B [-\frac{1}{3}\ln\frac{1}{3} - \frac{2}{3}\ln\frac{2}{3}] = 1.0548 \times 10^{-22}\text{ J/K}$, an overshoot of $+23.1\%$ because $N = 12$ is small and omits the $-\frac{1}{2}\ln[2\pi (12)(1/3)(2/3)] = -1.409$ logarithmic correction; restoring $\frac{1}{2}\ln(2\pi n)$ reduces the error to $-0.8\%$.
2. **Stirling Einstein crystal temperature ($M = 100$ modes, $q = 50$ quanta, $\hbar\omega = 2.00 \times 10^{-21}\text{ J}$):**
   With $\Theta_E = \hbar\omega / k_B = 2.00 \times 10^{-21} / 1.380649 \times 10^{-23} = 144.86\text{ K}$ and $1 + M/q = 3.00$:
   $$T = \frac{\Theta_E}{\ln(1 + M/q)} = \frac{144.86}{\ln(3.00)} = \frac{144.86}{1.09861} = 131.86\text{ K}.$$
3. **Gaussian sharpness of thermal equilibrium ($M = 1200$ modes per identical solid, $q_{\text{tot}} = 3600$ quanta):**
   At equilibrium $q^* = 1800$ ($\bar{q} = 1.50$), the second-order Gaussian fluctuation width is:
   $$\sigma_{q_A} = \sqrt{\frac{1800 \times (1800 + 1200)}{2 \times 1200}} = \sqrt{2250} = 47.43\text{ quanta}, \qquad \frac{\sigma_{q_A}}{q^*} = \frac{47.43}{1800} = 2.635\%,$$
   agreeing with the exact discrete binomial sum standard deviation ($47.42\text{ quanta}$) to $0.02\%$. Scaling $M$ by $10^{20}$ shrinks this fractional width by $10^{-10}$.

## 5. Model Breakdown & Experimental Confounders

1. **Failure of weak-coupling additivity in long-range or nanosized systems:** Setting $U_{\text{tot}} = U_A + U_B$ and $\Omega_{\text{tot}} = \Omega_A \Omega_B$ requires surface interaction energies to vanish relative to bulk energies ($E_{\text{surf}}/E_{\text{bulk}} \propto N^{-1/3} \to 0$). Self-gravitating astrophysical clusters, unscreened dipolar arrays, and sub-nanometer metallic clusters violate extensivity and can display microcanonical negative heat capacities ($(\partial^2 S / \partial U^2) > 0$) where ensembles become inequivalent.
2. **Anharmonicity and acoustic phonon dispersion:** Real crystalline lattices possess a continuous spectrum of coupled acoustic and optical normal modes rather than a single Einstein frequency $\omega$. Consequently, the Einstein solid predicts an exponentially suppressed low-$T$ heat capacity that underestimates measured cryogenic insulating heat capacities, which follow the Debye $T^3$ power law derived in Module 5.
3. **Spin-lattice relaxation and finite negative-temperature lifetimes:** Realizing inverted spin populations ($T < 0$) in nuclear magnetic spin ensembles requires spin-spin equilibration timescales $\tau_{ss}$ orders of magnitude shorter than spin-lattice relaxation $\tau_{sl}$, so the spin degrees of freedom form a transiently isolated quasi-equilibrium subsystem before relaxing into the positive-temperature lattice bath.
4. **Ergodicity and broken symmetry confounders:** Equal a priori probability fails when kinetics arrest a system in a metastable glassy valley or when spontaneous symmetry breaking splits phase space into disconnected ergodic components separated by macroscopic free-energy barriers.

*Scope boundary:* All multiplicities, lattice counts, and characteristic energies above are original synthetic pedagogical models; they do not represent experimental calorimetry calibrations, clinical NMR/MRI protocols, or cryogenics engineering specifications.
