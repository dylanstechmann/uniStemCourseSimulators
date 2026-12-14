# Microstates, Multiplicity, Stirling Approximation, and Boltzmann Entropy

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Macrostates, Microstates, and the Fundamental Postulate

Thermodynamics tracks macroscopic variables such as total internal energy $U$, volume $V$, and particle number $N$, whereas statistical mechanics enumerates the underlying quantum eigenstates consistent with those macroscopic constraints. Each distinct quantum state compatible with $(U, V, N)$ is a **microstate**, and the total number of accessible microstates is the **multiplicity** $\Omega(U, V, N)$.

The fundamental postulate of equilibrium statistical mechanics (microcanonical ensemble) states that an isolated macroscopic system in equilibrium is equally likely to occupy any of its $\Omega$ accessible microstates, giving uniform probability $p_i = 1/\Omega$. Connecting microstate counting to thermodynamic entropy $S$ requires additivity across weakly coupled independent subsystems $A$ and $B$: total multiplicity multiplies ($\Omega_{AB} = \Omega_A \Omega_B$), so taking the logarithm produces additive entropy via Boltzmann's relation:

$$S(U, V, N) = k_B \ln \Omega(U, V, N),$$

where $k_B = 1.380649 \times 10^{-23}\text{ J/K}$ is Boltzmann's constant. Using the thermodynamic identity $1/T = (\partial S / \partial U)_{V,N}$, temperature emerges as the inverse logarithmic slope of multiplicity with energy: heat flows spontaneously from lower $(\partial \ln\Omega / \partial U)$ to higher $(\partial \ln\Omega / \partial U)$ because the combined multiplicity $\Omega_A \Omega_B$ maximizes at thermal equilibrium.

## 2. Two-State Paramagnet and Einstein Solid Multiplicity

Two canonical discrete models illustrate exact multiplicity counting without phase-space ambiguities. In an idealized **two-state spin-$1/2$ paramagnet** of $N$ distinguishable lattice sites in magnetic field $B$, each site carries magnetic moment $\pm\mu$ with energies $\mp\mu B$. If $n_\uparrow$ spins align parallel to the field and $n_\downarrow = N - n_\uparrow$ align antiparallel, total energy is $U = (N - 2 n_\uparrow)\mu B$ and the exact multiplicity is the binomial coefficient:

$$\Omega(N, n_\uparrow) = \binom{N}{n_\uparrow} = \frac{N!}{n_\uparrow!\,(N - n_\uparrow)!}.$$

Because $U$ has a strict upper bound $+N\mu B$, $\Omega(N, n_\uparrow)$ peaks at $n_\uparrow = N/2$ ($U = 0$) and declines when $n_\uparrow < N/2$ ($U > 0$), giving inverted-population regimes with formally negative absolute temperatures ($T < 0$) that are hotter than $T = +\infty$!

In an **Einstein crystal** of $N$ distinguishable 3D quantum harmonic oscillators ($3N$ independent 1D modes) sharing $q$ indistinguishable energy quanta of size $\hbar\omega$, the stars-and-bars combinatorics gives:

$$\Omega(3N, q) = \binom{q + 3N - 1}{q} = \frac{(q + 3N - 1)!}{q!\,(3N - 1)!}.$$

Unlike the two-state paramagnet, $q$ has no upper bound, so $\Omega$ increases monotonically with energy and temperature remains strictly positive.

## 3. Stirling Approximation and Sharp Equilibrium Maxima

Macroscopic systems involve $N \sim 10^{23}$, making direct factorials intractable. For large integers $n \gg 1$, Stirling's asymptotic expansion yields:

$$\ln n! = n \ln n - n + \frac{1}{2}\ln(2\pi n) + \mathcal{O}(n^{-1}) \approx n \ln n - n.$$

Applying $\ln n! \approx n \ln n - n$ to the two-state paramagnet with fraction $x = n_\uparrow / N$ gives the entropy per spin:

$$\frac{S}{N k_B} = -\left[x \ln x + (1 - x)\ln(1 - x)\right].$$

When two Einstein solids $A$ and $B$ exchange energy quanta, the combined multiplicity $\Omega_A(q_A)\Omega_B(q_{\text{tot}} - q_A)$ forms a Gaussian peak whose relative width scales as $1/\sqrt{N} \sim 10^{-11}$. Consequently, the most probable macrostate overwhelmingly dominates the microcanonical average, justifying equating mean thermodynamic observables with maximum-multiplicity values.

## 4. Worked Example: Multiplicity, Stirling Entropy, and Einstein Crystal Temperature

Consider an idealized two-state system of $N = 12$ distinguishable non-interacting sites with $n_\uparrow = 4$ aligned spins, and separately a large Einstein solid of $N_{\text{osc}} = 100$ independent 1D oscillators ($M = 100$) sharing $q = 50$ energy quanta of spacing $\hbar\omega = 2.00 \times 10^{-21}\text{ J}$:

1. **Exact discrete multiplicity and entropy ($N = 12, n_\uparrow = 4$):**
   $$\Omega = \frac{12!}{4!\,8!} = \frac{12 \times 11 \times 10 \times 9}{24} = 495, \qquad S = k_B \ln(495) = 1.380649 \times 10^{-23} \times 6.20456 = 8.5663 \times 10^{-23}\text{ J/K}.$$
2. **Large-$N$ Einstein solid entropy and temperature ($M = 100, q = 50$):**
   With $U = q\hbar\omega$ and $S/k_B \approx (q + M)\ln(q + M) - q\ln q - M\ln M$, differentiating with respect to $q$ gives:
   $$\frac{1}{T} = \frac{k_B}{\hbar\omega}\ln\!\left(1 + \frac{M}{q}\right) \implies T = \frac{\hbar\omega}{k_B \ln(1 + M/q)}.$$
   Substituting $\hbar\omega / k_B = 2.00 \times 10^{-21} / 1.380649 \times 10^{-23} = 144.86\text{ K}$ and $1 + M/q = 3.00$:
   $$T = \frac{144.86}{\ln(3.00)} = \frac{144.86}{1.09861} = 131.86\text{ K}.$$

## 5. Model Assumptions and Scope Boundaries

Microcanonical multiplicity counting assumes strictly isolated, weakly coupled subsystems whose quantum states are non-degenerate or explicitly weighted, and neglects anharmonic phonon couplings in real crystals (which cause the Einstein heat capacity to overestimate experimental low-$T$ lattice heat capacity compared with the Debye spectrum). Stirling's two-term truncation omits the $\frac{1}{2}\ln(2\pi n)$ correction, which remains measurable for small clusters ($N < 50$) even though its fractional effect on intensive quantities vanishes as $(\ln N)/N$. All parameters above are synthetic pedagogical models without laboratory calorimetry or materials qualification claims.
