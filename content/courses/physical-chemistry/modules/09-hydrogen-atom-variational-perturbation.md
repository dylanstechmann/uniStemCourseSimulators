# Hydrogenic Atoms, Electron Spin, Variational Principle, and Perturbation Theory

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Hydrogenic Orbitals, Radial Nodes, and Accidental Degeneracy

For a one-electron hydrogenic ion of nuclear charge $+Z e$ and electron–nucleus reduced mass $\mu$ moving in the central Coulomb potential $V(r) = -Z e^2 / (4\pi\varepsilon_0 r)$, separating the Schrödinger equation in spherical polar coordinates yields factorized orbitals $\psi_{n,l,m_l}(r, \theta, \phi) = R_{n,l}(r)\,Y_l^{m_l}(\theta, \phi)$ labeled by principal ($n \ge 1$), orbital angular momentum ($0 \le l \le n - 1$), and magnetic ($-l \le m_l \le +l$) quantum numbers. Remarkably, the non-relativistic energy depends solely on $n$:

$$E_n = -\frac{Z^2 E_h}{2 n^2} = -\frac{13.6057\text{ eV}\cdot Z^2}{n^2} \qquad (n = 1, 2, 3, \dots),$$

where $E_h = 27.2114\text{ eV}$ is the Hartree atomic energy unit ($1\text{ Ha} = 2 R_H$). Because states with distinct $l \in \{0, \dots, n - 1\}$ share identical energy (an "accidental" $SO(4)$ symmetry of the exact $1/r$ potential), spatial degeneracy sums to $\sum_{l=0}^{n-1}(2l + 1) = n^2$ (or $2n^2$ including electron spin). Each orbital has $n - 1$ total nodal surfaces partitioned into $l$ angular nodes and $n - l - 1$ spherical radial nodes. For the $1s$ ground state, the radial probability distribution $P_{1s}(r) = 4\pi r^2 |R_{1,0}(r)|^2 = 4(Z/a_0)^3 r^2 e^{-2Zr/a_0}$ peaks at the most probable radius $r_{\text{mp}} = a_0 / Z$, while its expectation values obey $\langle r \rangle_{1s} = \frac{3}{2} a_0 / Z$ and $\langle 1/r \rangle_{n,l} = Z / (n^2 a_0)$.

## 2. Electron Spin and Fermionic Slater-Determinant Antisymmetry

Electrons carry intrinsic spin angular momentum $s = 1/2$ with two orthonormal spin projections $\alpha$ ($m_s = +1/2$) and $\beta$ ($m_s = -1/2$). Because electrons are indistinguishable fermions, the Pauli **antisymmetry postulate** mandates that exchanging the full space–spin coordinates $\mathbf{x}_i = (\mathbf{r}_i, \sigma_i)$ of any two electrons flips the sign of the total $N$-electron wavefunction: $\Psi(\dots, \mathbf{x}_i, \dots, \mathbf{x}_j, \dots) = -\Psi(\dots, \mathbf{x}_j, \dots, \mathbf{x}_i, \dots)$. Arranging $N$ orthonormal spin-orbitals $\{\chi_1, \dots, \chi_N\}$ into a normalized **Slater determinant**:

$$\Psi(\mathbf{x}_1, \dots, \mathbf{x}_N) = \frac{1}{\sqrt{N!}}\det\!\begin{pmatrix} \chi_1(\mathbf{x}_1) & \chi_2(\mathbf{x}_1) & \cdots & \chi_N(\mathbf{x}_1) \\ \chi_1(\mathbf{x}_2) & \chi_2(\mathbf{x}_2) & \cdots & \chi_N(\mathbf{x}_2) \\ \vdots & \vdots & \ddots & \vdots \\ \chi_1(\mathbf{x}_N) & \chi_2(\mathbf{x}_N) & \cdots & \chi_N(\mathbf{x}_N) \end{pmatrix}$$

enforces antisymmetry automatically (swapping two rows multiplies a determinant by $-1$) and guarantees the **Pauli exclusion principle** (two identical columns yield $\Psi \equiv 0$).

## 3. First-Principles Derivation: Hydrogenic Radial Separation, Variational Upper Bound, and Rayleigh–Schrödinger Perturbation Theory

### 3.1 Hydrogenic Radial Separation and Quantization of Bohr Levels $E_n = -E_h / (2 n^2)$

Substituting $\psi(r,\theta,\phi) = \frac{u(r)}{r}\,Y_l^{m_l}(\theta,\phi)$ into the 3D Coulomb Schrödinger equation and applying $\hat{L}^2 Y_l^{m_l} = \hbar^2 l(l+1) Y_l^{m_l}$ collapses the problem to a 1D effective radial equation for $u(r) = r R(r)$:

$$-\frac{\hbar^2}{2\mu}\frac{d^2 u}{dr^2} + \left[-\frac{Z e^2}{4\pi\varepsilon_0 r} + \frac{\hbar^2 l(l+1)}{2\mu r^2}\right]u(r) = E\,u(r).$$

For bound states ($E < 0$), define $\kappa = \sqrt{-2\mu E}/\hbar$, dimensionless radius $\rho = 2\kappa r$, and dimensionless eigenvalue parameter $\lambda = \frac{Z \mu e^2}{4\pi\varepsilon_0 \hbar^2 \kappa}$, converting the radial ODE into:

$$\frac{d^2 u}{d\rho^2} + \left[\frac{\lambda}{\rho} - \frac{1}{4} - \frac{l(l+1)}{\rho^2}\right]u(\rho) = 0.$$

As $\rho \to \infty$, $u'' \approx \frac{1}{4} u$ selects normalizable decay $e^{-\rho/2}$; as $\rho \to 0$, $u'' \approx \frac{l(l+1)}{\rho^2} u$ selects regular behavior $\rho^{l+1}$. Factoring both asymptotes via $u(\rho) = \rho^{l+1} e^{-\rho/2} L(\rho)$ yields Kummer's confluent hypergeometric equation:

$$\rho L'' + (2l + 2 - \rho)L' + (\lambda - l - 1)L = 0.$$

Inserting the power series $L(\rho) = \sum_{k=0}^\infty c_k \rho^k$ produces the two-term recursion relation:

$$\frac{c_{k+1}}{c_k} = \frac{k + l + 1 - \lambda}{(k + 1)(k + 2l + 2)}.$$

If the series failed to terminate, $c_{k+1}/c_k \sim 1/k$ would behave like $e^{+\rho}$, forcing $u(\rho) \sim e^{+\rho/2} \to \infty$ (unnormalizable). Normalizability therefore demands termination at a non-negative integer degree $n_r = k_{\max} \ge 0$, quantizing $\lambda = n_r + l + 1 \equiv n \in \{1, 2, 3, \dots\}$ (where $n_r = n - l - 1$ counts radial nodes and $L(\rho)$ becomes an associated Laguerre polynomial). Solving $\lambda = n$ for $\kappa$ and $E = -\hbar^2 \kappa^2 / (2\mu)$ proves the exact **Bohr–Schrödinger energy spectrum**:

$$E_n = -\frac{Z^2 \mu e^4}{32\pi^2 \varepsilon_0^2 \hbar^2 n^2} = -\frac{Z^2 E_h}{2 n^2}, \qquad E_h = \frac{\mu e^4}{(4\pi\varepsilon_0)^2 \hbar^2} = \frac{\hbar^2}{\mu a_0^2}.$$

### 3.2 Rayleigh–Ritz Variational Upper-Bound Proof and Helium Screening

Exact analytical solutions cease for $N \ge 2$ electrons because the interelectronic repulsion $e^2 / (4\pi\varepsilon_0 r_{12})$ prevents separation of variables. Let $\{|\psi_k\rangle\}$ be the complete orthonormal eigenbasis of a bounded-below Hamiltonian $\hat{H}$ ($\hat{H}|\psi_k\rangle = E_k|\psi_k\rangle$ with $E_0 \le E_1 \le E_2 \le \dots$). Expand any admissible normalized trial wavefunction as $|\tilde{\psi}\rangle = \sum_k c_k |\psi_k\rangle$ with $\sum_k |c_k|^2 = 1$. Subtracting the exact ground-state energy $E_0$:

$$E_{\text{trial}} - E_0 = \langle \tilde{\psi} | \hat{H} | \tilde{\psi} \rangle - E_0 = \sum_k |c_k|^2 E_k - E_0 \sum_k |c_k|^2 = \sum_{k \ge 1} |c_k|^2 (E_k - E_0) \ge 0,$$

proving rigorously that $E_{\text{trial}} \ge E_0$, with equality if and only if $|\tilde{\psi}\rangle$ belongs exclusively to the ground-state eigenspace. Moreover, if $|\tilde{\psi}\rangle$ deviates from $|\psi_0\rangle$ by small orthogonal admixture $\epsilon$ ($|c_k| = \mathcal{O}(\epsilon)$ for $k \ge 1$), the energy error is strictly second order, $\mathcal{O}(\epsilon^2)$—explaining why approximate variational wavefunctions deliver remarkably accurate ground-state energies.

Applying this theorem to two-electron helium-like ions (atomic units: $\hbar = m_e = e = 4\pi\varepsilon_0 = 1$) with scaled hydrogenic product $\tilde{\psi}(\mathbf{r}_1, \mathbf{r}_2) = \phi_{1s}(\mathbf{r}_1; Z_{\text{eff}})\phi_{1s}(\mathbf{r}_2; Z_{\text{eff}})$ evaluates each Hamiltonian term analytically:
- Kinetic energy of two scaled $1s$ electrons: $2 \times \frac{1}{2} Z_{\text{eff}}^2 = Z_{\text{eff}}^2$.
- Nuclear attraction of both electrons to charge $+Z$: $2 \times (-Z Z_{\text{eff}}) = -2 Z Z_{\text{eff}}$.
- Two-electron Coulomb repulsion integral: $\langle 1s(1)1s(2) | r_{12}^{-1} | 1s(1)1s(2) \rangle = \frac{5}{8} Z_{\text{eff}}$.

Minimizing $E(Z_{\text{eff}}) = Z_{\text{eff}}^2 - 2 Z Z_{\text{eff}} + \frac{5}{8} Z_{\text{eff}}$ via $\frac{dE}{dZ_{\text{eff}}} = 2 Z_{\text{eff}} - 2 Z + \frac{5}{8} = 0$ yields optimal nuclear screening $Z_{\text{eff}}^* = Z - \frac{5}{16}$ and variational energy $E_{\min} = -(Z - \frac{5}{16})^2\text{ Ha}$.

### 3.3 First- and Second-Order Nondegenerate Rayleigh–Schrödinger Perturbation Theory

Decompose a difficult Hamiltonian as $\hat{H}(\lambda) = \hat{H}^{(0)} + \lambda \hat{H}'$ around an exactly solved reference $\hat{H}^{(0)}|\psi_n^{(0)}\rangle = E_n^{(0)}|\psi_n^{(0)}\rangle$ (nondegenerate state $n$) and expand both state and energy in powers of coupling parameter $\lambda \in [0, 1]$:

$$|\psi_n\rangle = |\psi_n^{(0)}\rangle + \lambda |\psi_n^{(1)}\rangle + \lambda^2 |\psi_n^{(2)}\rangle + \cdots, \qquad E_n = E_n^{(0)} + \lambda E_n^{(1)} + \lambda^2 E_n^{(2)} + \cdots,$$

imposing intermediate normalization $\langle \psi_n^{(0)} | \psi_n \rangle = 1$ so that $\langle \psi_n^{(0)} | \psi_n^{(j)} \rangle = 0$ for all $j \ge 1$. Collecting coefficients of $\lambda^1$ and $\lambda^2$ in $(\hat{H}^{(0)} + \lambda\hat{H}')|\psi_n\rangle = E_n|\psi_n\rangle$:

$$\left(\hat{H}^{(0)} - E_n^{(0)}\right)|\psi_n^{(1)}\rangle = \left(E_n^{(1)} - \hat{H}'\right)|\psi_n^{(0)}\rangle \qquad (\text{order }\lambda^1),$$

$$\left(\hat{H}^{(0)} - E_n^{(0)}\right)|\psi_n^{(2)}\rangle = \left(E_n^{(1)} - \hat{H}'\right)|\psi_n^{(1)}\rangle + E_n^{(2)}|\psi_n^{(0)}\rangle \qquad (\text{order }\lambda^2).$$

Projecting the $\lambda^1$ equation onto $\langle \psi_n^{(0)}|$ annihilates the left-hand side (by Hermiticity of $\hat{H}^{(0)}$), immediately proving the **first-order energy shift**:

$$E_n^{(1)} = \langle \psi_n^{(0)} | \hat{H}' | \psi_n^{(0)} \rangle.$$

Projecting the $\lambda^1$ equation onto orthogonal excited states $\langle \psi_k^{(0)}|$ ($k \neq n$) solves for every expansion coefficient of $|\psi_n^{(1)}\rangle = \sum_{k \neq n} c_{kn}^{(1)} |\psi_k^{(0)}\rangle$:

$$c_{kn}^{(1)} = \frac{\langle \psi_k^{(0)} | \hat{H}' | \psi_n^{(0)} \rangle}{E_n^{(0)} - E_k^{(0)}}.$$

Finally, projecting the $\lambda^2$ equation onto $\langle \psi_n^{(0)}|$ eliminates both $(\hat{H}^{(0)} - E_n^{(0)})|\psi_n^{(2)}\rangle$ and $E_n^{(1)}\langle \psi_n^{(0)}|\psi_n^{(1)}\rangle = 0$, proving the **second-order energy correction**:

$$E_n^{(2)} = \langle \psi_n^{(0)} | \hat{H}' | \psi_n^{(1)} \rangle = \sum_{k \neq n} \frac{\left|\langle \psi_k^{(0)} | \hat{H}' | \psi_n^{(0)} \rangle\right|^2}{E_n^{(0)} - E_k^{(0)}}.$$

Because $E_0^{(0)} - E_k^{(0)} < 0$ for every excited state $k > 0$, $E_0^{(2)}$ is strictly negative (or zero), demonstrating that second-order mixing always stabilizes a nondegenerate ground state and drives level repulsion between nearby states.

## 4. Quantitative Scaling and Regime Comparison

| Atomic / approximation method | Energy error for He ($E_{\text{exact}} = -2.9037\text{ Ha}$) | Upper-bound guarantee? | Key physics captured | Primary limitation |
| --- | --- | --- | --- | --- |
| Independent electrons ($Z_{\text{eff}} = 2$, $E^{(0)}$) | $-4.000\text{ Ha}$ ($-37.8\%$) | No | Exact nuclear attraction | Completely omits $1/r_{12}$ repulsion |
| First-order RSPT ($E^{(0)} + E^{(1)}$) | $-2.750\text{ Ha}$ ($+5.3\%$) | Yes (since $E^{(0)}+E^{(1)} = \langle\psi^{(0)}|\hat{H}|\psi^{(0)}\rangle$) | Mean unrelaxed repulsion | Orbitals stay too contracted ($Z = 2$) |
| 1-parameter variational ($Z_{\text{eff}} = 27/16$) | $-2.8477\text{ Ha}$ ($+1.93\%$) | Yes | Radial orbital expansion (screening) | Still assumes product wavefunction (no correlation) |
| Hartree–Fock SCF (single Slater det.) | $-2.8617\text{ Ha}$ ($+1.45\%$) | Yes | Exact exchange & optimal mean field | Omits dynamic Coulomb cusp ($r_{12} \to 0$) |
| MP2 (RSPT2 on HF) / Hylleraas CI | $-2.899$ / $-2.9037\text{ Ha}$ ($< 0.2\%$) | MP2: No; CI: Yes | Instantaneous electron correlation | Rapid computational scaling with $N$ electrons |

## 5. Worked Example: Helium Variational Screening and 1D Box Perturbation

1. **Helium variational energy ($Z = 2$):** In atomic units ($1\text{ Ha} = 27.2114\text{ eV}$), minimizing $E(Z_{\text{eff}}) = Z_{\text{eff}}^2 - 2 Z Z_{\text{eff}} + \frac{5}{8} Z_{\text{eff}}$ gives $Z_{\text{eff}} = 2 - \frac{5}{16} = 1.6875$ and $E_{\min} = -Z_{\text{eff}}^2 = -2.8477\text{ Ha} = -77.49\text{ eV}$ (improving substantially over first-order perturbation $E^{(0)} + E^{(1)} = -4 + \frac{5}{4} = -2.750\text{ Ha}$).
2. **Perturbed 1D box:** Suppose a particle in a 1D box $[0, L]$ experiences a constant perturbation $\hat{H}' = V_p$ only over the central half $[L/4, 3L/4]$. For $n = 1$, $E_1^{(1)} = V_p \int_{L/4}^{3L/4} \frac{2}{L}\sin^2(\pi x/L)\,dx = V_p\left(\frac{1}{2} + \frac{1}{\pi}\right) = 0.8183\,V_p$.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Nondegenerate RSPT breakdown near degeneracies:** When $|E_n^{(0)} - E_k^{(0)}| \lesssim |\langle k|\hat{H}'|n\rangle|$ (e.g., hydrogen $2s/2p$ linear Stark mixing or avoided curve crossings), the denominator in $E_n^{(2)}$ explodes; one must diagonalize $\hat{H}'$ explicitly inside the degenerate or quasi-degenerate subspace.
2. **Relativistic fine structure and spin–orbit splitting:** Non-relativistic hydrogenic levels omit mass–velocity kinetic corrections ($\propto \alpha_{\text{fs}}^2 Z^4$), the Darwin contact term, and spin–orbit coupling $\xi(r)\,\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$; for heavy nuclei ($Z \gtrsim 40$), relativistic contraction of $s/p$ orbitals and $d$-shell expansion reshape atomic radii and colors (e.g., gold and mercury).
3. **Failure of variational monotonicity for excited states:** Applying the Rayleigh–Ritz theorem to an excited trial state guarantees $E_{\text{trial}} \ge E_1$ only if $|\tilde{\psi}\rangle$ is strictly orthogonal to the exact ground state $|\psi_0\rangle$; otherwise variational collapse pulls the state back down toward $E_0$.
4. **Non-variational nature of MP2:** Unlike variational CI, second-order Møller–Plesset perturbation theory can undershoot the true ground-state energy and diverges for strongly correlated stretched bonds with small HOMO–LUMO gaps.

### 6.2 Scope Boundaries

All atomic energies, screening parameters, and perturbations above are synthetic idealized quantum-chemistry models with no computational-chemistry licensing, spectroscopy-instrument certification, or clinical claims.
