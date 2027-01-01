# Fine Structure and Fermi's Golden Rule

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.5.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Spin–Orbit Coupling in the Coupled Basis

In a hydrogen-like atom, the electron's spin couples to the orbital angular momentum through the spin–orbit interaction. A compact teaching model writes the spin–orbit Hamiltonian as

$$\hat{H}_{\text{so}} = \lambda\,\frac{\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}}{\hbar^2},$$

where $\lambda$ is a synthetic coupling energy that absorbs the radial expectation value of the spin–orbit coefficient. Because $\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ commutes with $\hat{J}^2$, $\hat{L}^2$, $\hat{S}^2$, and $\hat{J}_z$, it is diagonal in the coupled basis $|\ell, s; j, m_j\rangle$. Using

$$\hat{J}^2 = (\hat{\mathbf{L}} + \hat{\mathbf{S}})^2 = \hat{L}^2 + \hat{S}^2 + 2\hat{\mathbf{L}}\cdot\hat{\mathbf{S}},$$

the eigenvalues are

$$\frac{\langle \hat{\mathbf{L}}\cdot\hat{\mathbf{S}}\rangle}{\hbar^2} = \frac{1}{2}\left[j(j+1) - \ell(\ell+1) - s(s+1)\right].$$

For an orbital state with $\ell = 1$ and $s = 1/2$, the allowed total angular momenta are $j = 3/2$ and $j = 1/2$. Substituting the quantum numbers gives

$$\frac{\langle \hat{\mathbf{L}}\cdot\hat{\mathbf{S}}\rangle}{\hbar^2} = +\frac{1}{2}\;\; (j = 3/2), \qquad \frac{\langle \hat{\mathbf{L}}\cdot\hat{\mathbf{S}}\rangle}{\hbar^2} = -1\;\; (j = 1/2).$$

The four $j = 3/2$ states therefore shift upward by $\lambda/2$, while the two $j = 1/2$ states shift downward by $\lambda$. The multiplet centroid is preserved because $4(\lambda/2) + 2(-\lambda) = 0$, and the spin–orbit splitting between the two multiplets is

$$\Delta E_{\text{so}} = \frac{\lambda}{2} - (-\lambda) = \frac{3\lambda}{2}.$$

This is why spin–orbit coupling resolves the degeneracy of an $\ell > 0$ level into two multiplets with degeneracies $2j+1$: the aligned coupling $j = \ell + 1/2$ is higher for $\lambda > 0$ than the anti-aligned coupling $j = \ell - 1/2$.

## 2. Fine Structure in a Synthetic Hydrogen-Like Model

For a one-electron Coulomb atom, leading-order relativistic kinematics, spin–orbit coupling, and the Darwin contact term combine into the standard fine-structure energy shift. In a **synthetic hydrogen-like model** with nuclear charge $Z$, infinite-mass Rydberg energy $R_y = 13.6057\;\text{eV}$, and dimensionless coupling $\alpha = 1/137.036$, the leading-order shift is

$$E_{\text{fs}}(n,j) = -\frac{Z^4 \alpha^2 R_y}{n^3}\left[\frac{1}{j + 1/2} - \frac{3}{4n}\right].$$

The unperturbed Bohr energy remains $E_n^{(0)} = -Z^2 R_y/n^2$, and the fine-structure formula is a perturbation of relative size $\mathcal{O}((Z\alpha)^2)$ that depends on $j$ but not on $\ell$ separately. For $n = 2$, $Z = 1$, the allowed total angular momenta are $j = 1/2$ and $j = 3/2$:

- For $j = 3/2$: $1/(j+1/2) = 1/2$, so $1/2 - 3/8 = 1/8$, giving $E_{\text{fs}} = -R_y\alpha^2/64 \approx -11.32\;\mu\text{eV}$.
- For $j = 1/2$: $1/(j+1/2) = 1$, so $1 - 3/8 = 5/8$, giving $E_{\text{fs}} = -5R_y\alpha^2/64 \approx -56.60\;\mu\text{eV}$.

The splitting between the two $n = 2$ fine-structure levels is therefore

$$\Delta E_{\text{fs}}(n=2) = E_{\text{fs}}\!\left(2,\tfrac{3}{2}\right) - E_{\text{fs}}\!\left(2,\tfrac{1}{2}\right) = \frac{4R_y\alpha^2}{64} = \frac{R_y\alpha^2}{16} \approx 45.28\;\mu\text{eV}.$$

For $n = 3$, the three allowed values $j = 1/2, 3/2, 5/2$ produce shifts proportional to $1/(j+1/2) - 1/4$, giving approximately $-20.13$, $-6.71$, and $-2.24\;\mu\text{eV}$ in the same synthetic model. The ratio of successive shifts is governed by the combined $1/n^3$ and $j$-dependent bracket, not by a single power law. This model deliberately omits the Lamb shift, hyperfine structure, finite nuclear mass, recoil, and nuclear-size corrections; it is a leading-order teaching model rather than a precision spectroscopy prediction.

## 3. First-Order Time-Dependent Perturbation Theory

Consider a quantum system with unperturbed Hamiltonian $\hat{H}_0$ and orthonormal eigenstates $\hat{H}_0|n\rangle = E_n|n\rangle$. Turn on a weak time-dependent perturbation $\hat{H}'(t)$ at $t = 0$, so that the full Hamiltonian is $\hat{H}(t) = \hat{H}_0 + \hat{H}'(t)$ for $t \ge 0$. Expanding the evolving state in the unperturbed basis,

$$|\psi(t)\rangle = \sum_n c_n(t)\,e^{-iE_n t/\hbar}|n\rangle,$$

and inserting into the time-dependent Schrödinger equation gives the exact coupled equations

$$i\hbar\,\dot{c}_f(t) = \sum_n \langle f|\hat{H}'(t)|n\rangle\,e^{i\omega_{fn} t}\,c_n(t), \qquad \omega_{fn} \equiv \frac{E_f - E_n}{\hbar}.$$

Suppose the system starts in $|i\rangle$ at $t = 0$, so $c_i(0) = 1$ and $c_f(0) = 0$ for $f \ne i$. To first order in the perturbation, replace $c_n(t)$ by its zeroth-order value $\delta_{ni}$ on the right-hand side. The **first-order transition amplitude** is then

$$c_f^{(1)}(t) = -\frac{i}{\hbar}\int_0^t \langle f|\hat{H}'(t')|i\rangle\,e^{i\omega_{fi} t'}\,dt',$$

and the transition probability is $P_{i\to f}(t) = |c_f^{(1)}(t)|^2$.

For a perturbation that is switched on as a constant step, $\hat{H}'(t) = \hat{V}$ for $0 \le t \le T$, the amplitude integrates directly:

$$c_f^{(1)}(T) = -\frac{i}{\hbar}V_{fi}\int_0^T e^{i\omega_{fi} t'}\,dt' = -\frac{V_{fi}}{\hbar\omega_{fi}}\left(e^{i\omega_{fi} T} - 1\right),$$

so the transition probability is

$$P_{i\to f}(T) = \frac{4|V_{fi}|^2}{\hbar^2}\,\frac{\sin^2(\omega_{fi} T/2)}{\omega_{fi}^2} = \frac{4|V_{fi}|^2}{\Delta E_{fi}^2}\,\sin^2\!\left(\frac{\Delta E_{fi} T}{2\hbar}\right).$$

At very short times $\Delta E_{fi}T/\hbar \ll 1$, this behaves as $P \approx |V_{fi}|^2 T^2/\hbar^2$, a quadratic onset rather than a constant rate. A well-defined constant rate emerges only after the observation time is long compared with $\hbar/\Delta E_{fi}$ and the final states form a dense or continuous manifold.

## 4. Fermi's Golden Rule and the Density of Final States

For a harmonic perturbation describing absorption from a monochromatic drive, write the Hermitian perturbation in the rotating-wave form

$$\hat{H}'(t) = \hat{V}e^{-i\omega t} + \hat{V}^\dagger e^{+i\omega t}.$$

Keeping the resonant term and integrating over times long compared with $\hbar/\Delta E$ but short compared with any slow amplitude change gives the transition probability into a continuum of final states. Summing over final states with density $\rho(E_f)$ and using

$$\lim_{T\to\infty}\frac{\sin^2(\Delta E\,T/(2\hbar))}{\Delta E^2}\,\frac{1}{T} \to \frac{\pi\hbar}{2}\,\delta(\Delta E),$$

yields **Fermi's golden rule** for the transition rate:

$$\Gamma_{i\to f} = \frac{2\pi}{\hbar}\left|\langle f|\hat{V}|i\rangle\right|^2 \rho(E_f), \qquad \Delta E = E_f - E_i = \hbar\omega.$$

Here $\langle f|\hat{V}|i\rangle$ is a transition matrix element with dimensions of energy, $\rho(E_f)$ is the density of final states per unit energy, and $\Gamma$ has dimensions of inverse time. If the absorption is driven by a real field written as $V_0\cos(\omega t)$, the rotating-wave amplitude carries a factor of $1/2$ relative to $V_0$; the factor convention must always be stated explicitly. The golden rule is a first-order, long-time result. It fails when the perturbation is strong enough to cause Rabi oscillations, when the final state is discrete rather than continuous, when the density of states varies rapidly over the relevant linewidth, or when the interaction time is too short for the delta-function limit to apply.

For spin-degenerate free particles of mass $m$ in a three-dimensional box of volume $V$, the number of orbital states with wavevector magnitude below $k$ is $V k^3/(6\pi^2)$. Including a spin degeneracy $g_s$ and differentiating with respect to energy gives

$$\rho(E) = \frac{g_s V m k}{2\pi^2\hbar^2}, \qquad k = \frac{\sqrt{2mE}}{\hbar}.$$

For $g_s = 2$ and $V = 1.00\times 10^{-27}\;\text{m}^3$ at $E = 1.00\;\text{eV}$, the wavevector is about $5.123\times 10^{9}\;\text{m}^{-1}$ and the density of states is approximately $6.812\;\text{eV}^{-1}$. Because $\rho \propto \sqrt{E}$, doubling the energy to $4.00\;\text{eV}$ doubles the density of states to about $13.62\;\text{eV}^{-1}$.

## 5. Decay Rates, Branching, and Lifetime Arithmetic

When a state can decay into several channels, the total rate is the sum of the partial rates,

$$\Gamma_{\text{tot}} = \sum_r \Gamma_r, \qquad \tau = \frac{1}{\Gamma_{\text{tot}}}, \qquad B_r = \frac{\Gamma_r}{\Gamma_{\text{tot}}},$$

with branching fractions $B_r$ summing to one. The associated energy width is $\Gamma_E = \hbar\Gamma_{\text{tot}}$ in energy units. If only one channel exists, the lifetime is simply the inverse of the golden-rule rate. As an example, take a synthetic continuum transition with transition matrix element magnitude $|M| = 1.00\times 10^{-8}\;\text{eV}$ and final-state density $\rho = 5.00\times 10^{8}\;\text{eV}^{-1}$, using $\hbar = 6.58212\times 10^{-16}\;\text{eV}\cdot\text{s}$. The rate is

$$\Gamma = \frac{2\pi}{\hbar}|M|^2\rho = 4.7729\times 10^{8}\;\text{s}^{-1},$$

corresponding to a lifetime $\tau = 1/\Gamma \approx 2.095\;\text{ns}$ and an energy width $\hbar\Gamma \approx 0.314\;\mu\text{eV}$. If a second independent channel adds $\Gamma_2 = 1.60\times 10^{8}\;\text{s}^{-1}$ to a first channel $\Gamma_1 = 3.20\times 10^{8}\;\text{s}^{-1}$, then $\Gamma_{\text{tot}} = 4.80\times 10^{8}\;\text{s}^{-1}$, $\tau \approx 2.083\;\text{ns}$, and the branching fractions are $2/3$ and $1/3$.

## 6. Worked Example: Fine Structure and Golden-Rule Arithmetic

For the synthetic hydrogen-like model with $Z = 1$, $R_y = 13.6057\;\text{eV}$, and $\alpha = 1/137.036$, the $n = 2$ fine-structure shifts are $-11.32\;\mu\text{eV}$ for $j = 3/2$ and $-56.60\;\mu\text{eV}$ for $j = 1/2$, giving a splitting of $45.28\;\mu\text{eV}$. The spin–orbit factors in the same coupled basis are $+1/2$ for $j = 3/2$ and $-1$ for $j = 1/2$, with degeneracy-weighted centroid $(4)(1/2) + (2)(-1) = 0$. For the synthetic golden-rule transition with $|M| = 1.00\times 10^{-8}\;\text{eV}$ and $\rho = 5.00\times 10^{8}\;\text{eV}^{-1}$, the rate is $4.7729\times 10^{8}\;\text{s}^{-1}$, the lifetime is $2.095\;\text{ns}$, and the width is $0.314\;\mu\text{eV}$; doubling $\rho$ doubles the rate and halves the lifetime to $1.048\;\text{ns}$.

## 7. Model Limits and Scope Boundaries

The fine-structure formula above is a leading-order $\mathcal{O}(\alpha^2)$ hydrogenic model. It omits the Lamb shift, hyperfine coupling, finite nuclear mass and recoil, nuclear-size effects, and multi-electron screening or exchange. The golden-rule examples use a synthetic energy-independent continuum density of states and a stipulated constant matrix element; real transitions require frequency-dependent matrix elements, line-shape and threshold analysis, and possibly non-perturbative or open-system dynamics such as Rabi oscillations or master-equation relaxation. None of the numbers here represent measured spectroscopic data, fabricated device performance, or clinical/regulatory claims.
