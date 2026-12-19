# Hydrogenic Atoms, Electron Spin, Variational Principle, and Perturbation Theory

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Hydrogenic Atom Orbitals and Accidental Degeneracy

Solving the Schrödinger equation for an electron (or reduced mass $\mu$) in the central Coulomb potential $V(r) = -Z e^2 / (4\pi\varepsilon_0 r)$ separates into spherical harmonics $Y_l^{m_l}(\theta,\phi)$ and radial functions $R_{n,l}(r)$. Energy depends only on principal quantum number $n$:

$$E_n = -\frac{Z^2 R_H}{n^2} = -\frac{13.6057\text{ eV}\cdot Z^2}{n^2} \quad (n = 1, 2, 3, \dots),$$

exhibiting $n^2$-fold spatial degeneracy (excluding spin) because states of different $l \in \{0, \dots, n-1\}$ share the same $E_n$ in a pure $1/r$ potential. Total nodes equal $n - 1$, divided into $l$ angular nodal planes/cones and $n - l - 1$ spherical radial nodes. For $1s$, the radial probability density $4\pi r^2 |R_{1,0}(r)|^2$ peaks at the Bohr radius $r_{\text{mp}} = a_0 / Z$, while the expectation value is $\langle r \rangle_{1s} = \frac{3}{2} a_0 / Z$ and $\langle 1/r \rangle_{n,l} = Z / (n^2 a_0)$.

## 2. Spin and Pauli Antisymmetry

Electrons possess intrinsic spin $s = 1/2$ ($m_s = \pm 1/2$). Because electrons are indistinguishable fermions, any valid many-electron wavefunction MUST be **antisymmetric** under exchange of any two electron coordinates (space $\times$ spin): $\Psi(1, 2) = -\Psi(2, 1)$. Forming an $N \times N$ **Slater determinant** of orthonormal spin-orbitals enforces antisymmetry automatically and guarantees that two identical spin-orbitals yield $\Psi = 0$ (the Pauli exclusion principle).

## 3. Variational Principle and Perturbation Theory

Exact analytical solutions vanish beyond one-electron atoms because of interelectronic repulsion $e^2/(4\pi\varepsilon_0 r_{12})$. Two systematic approximation methods bridge this gap:

- **Rayleigh–Ritz Variational Theorem:** For any normalized trial wavefunction $\tilde{\psi}$ obeying the boundary conditions, the expectation value is a strict upper bound to the exact ground-state energy:
  $$E_{\text{trial}} = \frac{\langle \tilde{\psi} | \hat{H} | \tilde{\psi} \rangle}{\langle \tilde{\psi} | \tilde{\psi} \rangle} \ge E_0.$$
  Optimizing variational parameters (such as effective nuclear charge $Z_{\text{eff}}$ in helium, where screening lowers the optimal $Z_{\text{eff}} = 2 - 5/16 = 1.6875$) minimizes $E_{\text{trial}}$.
- **Time-Independent Perturbation Theory:** Writing $\hat{H} = \hat{H}^{(0)} + \hat{H}'$ around a solved zero-order problem $\hat{H}^{(0)}\psi_n^{(0)} = E_n^{(0)}\psi_n^{(0)}$, the first-order energy correction for a nondegenerate state is simply the zero-order expectation value of the perturbation, while second order mixes excited states:
  $$E_n^{(1)} = \langle \psi_n^{(0)} | \hat{H}' | \psi_n^{(0)} \rangle, \qquad E_n^{(2)} = \sum_{k \neq n} \frac{|\langle \psi_k^{(0)} | \hat{H}' | \psi_n^{(0)} \rangle|^2}{E_n^{(0)} - E_k^{(0)}} < 0 \quad (\text{for } n = 0).$$

## 4. Worked Example: Helium Variational Screening and 1D Box Perturbation

1. **Helium variational energy ($Z = 2$):** In atomic units ($1\text{ Ha} = 27.2114\text{ eV}$), the two-electron trial energy with scaled $1s$ orbitals is $E(Z_{\text{eff}}) = Z_{\text{eff}}^2 - 2 Z Z_{\text{eff}} + \frac{5}{8} Z_{\text{eff}}$. Setting $dE/dZ_{\text{eff}} = 0$ gives $Z_{\text{eff}} = 2 - \frac{5}{16} = 1.6875$ and $E_{\min} = -Z_{\text{eff}}^2 = -2.8477\text{ Ha} = -77.49\text{ eV}$ (versus first-order perturbation $E^{(0)} + E^{(1)} = -4 + \frac{5}{4} = -2.750\text{ Ha}$).
2. **Perturbed 1D box:** Suppose a particle in a 1D box $[0, L]$ experiences a constant perturbation $\hat{H}' = V_p$ only over the central half $[L/4, 3L/4]$. For $n = 1$, $E_1^{(1)} = V_p \int_{L/4}^{3L/4} \frac{2}{L}\sin^2(\pi x/L)\,dx = V_p\left(\frac{1}{2} + \frac{1}{\pi}\right) = 0.8183\,V_p$.

## 5. Model Assumptions and Scope Boundaries

Non-relativistic hydrogenic energies neglect spin–orbit coupling, Darwin/relativistic corrections, and Lamb shifts. Single-Slater-determinant Hartree–Fock theory omits dynamic electron correlation, which requires configuration interaction, perturbation (MP2), or density functional approximations.
