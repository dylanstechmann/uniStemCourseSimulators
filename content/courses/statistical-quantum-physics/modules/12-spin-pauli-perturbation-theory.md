# Spin-1/2 Systems, Pauli Matrices, Zeeman Splitting, and Perturbation Theory

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Intrinsic Spin-1/2, Pauli Matrices, and Magnetic Zeeman Splitting

Intrinsic spin $\hat{\mathbf{S}} = \frac{\hbar}{2}\boldsymbol{\sigma}$ carries no spatial coordinate representation; for spin-$1/2$ particles, it acts on a two-dimensional complex spinor space spanned by $|\uparrow_z\rangle = \binom{1}{0}$ and $|\downarrow_z\rangle = \binom{0}{1}$ via the Hermitian, unitary **Pauli matrices**:

$$\sigma_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad \sigma_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \qquad \sigma_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}.$$

An electron spin carries magnetic moment $\hat{\boldsymbol{\mu}}_s = -g_s \mu_B \hat{\mathbf{S}}/\hbar$ with $g_s \approx 2.00232 \approx 2$ and Bohr magneton $\mu_B = \frac{e\hbar}{2 m_e} = 5.78838 \times 10^{-5}\text{ eV/T}$. In an external magnetic field $\mathbf{B} = B\hat{\mathbf{z}}$, the **Zeeman Hamiltonian** $\hat{H}_Z = -\hat{\boldsymbol{\mu}}_s \cdot \mathbf{B} = g_s \mu_B B (\hat{S}_z / \hbar)$ splits the $m_s = \pm 1/2$ doublet by:

$$\Delta E_Z = g_s \mu_B B \qquad (\approx 2 \mu_B B \text{ for } g_s = 2).$$

If a spin initialized in $|\uparrow_x\rangle = \frac{1}{\sqrt{2}}(|\uparrow_z\rangle + |\downarrow_z\rangle)$ evolves under $\hat{H}_Z$, the relative phase $\omega_L t = (\Delta E_Z / \hbar)t$ drives Larmor spin precession around $\hat{\mathbf{z}}$, with $\langle \hat{S}_x(t)\rangle = \frac{\hbar}{2}\cos(\omega_L t)$ and probability $P(\text{return to }|\uparrow_x\rangle) = \cos^2(\omega_L t/2)$.

## 2. Non-Degenerate Time-Independent Perturbation Theory

Exact Schrödinger solutions exist only for a handful of potentials. When $\hat{H} = \hat{H}_0 + \lambda \hat{H}'$ adds a small perturbation $\lambda \hat{H}'$ to a solved spectrum $\hat{H}_0 |n^{(0)}\rangle = E_n^{(0)}|n^{(0)}\rangle$ with non-degenerate levels, expanding $E_n = E_n^{(0)} + \lambda E_n^{(1)} + \lambda^2 E_n^{(2)} + \dots$ yields:

$$E_n^{(1)} = \langle n^{(0)}|\hat{H}'|n^{(0)}\rangle, \qquad E_n^{(2)} = \sum_{m \neq n} \frac{|\langle m^{(0)}|\hat{H}'|n^{(0)}\rangle|^2}{E_n^{(0)} - E_m^{(0)}}.$$

Notice a universal theorem: for the **ground state** ($n = 0$), every denominator $E_0^{(0)} - E_m^{(0)} < 0$ is strictly negative while numerators are non-negative, so **second-order perturbation theory always lowers (or leaves unchanged) the ground-state energy** ($E_0^{(2)} \le 0$).

## 3. Degenerate Perturbation Theory and Two-Level Avoided Crossings

When two unperturbed states $|1^{(0)}\rangle, |2^{(0)}\rangle$ share identical (or near-identical) energy $E^{(0)}$, non-degenerate denominators blow up. Diagonalizing $\hat{H}'$ within the degenerate subspace solves the secular equation $\det(\mathbf{W} - E^{(1)}\mathbf{I}) = 0$, where $W_{ij} = \langle i^{(0)}|\hat{H}'|j^{(0)}\rangle$. For a symmetric two-state matrix:

$$\mathbf{H} = \begin{pmatrix} E_0 + \delta & V \\ V & E_0 - \delta \end{pmatrix} \implies E_{\pm} = E_0 \pm \sqrt{\delta^2 + V^2}.$$

Off-diagonal coupling $V \neq 0$ turns an unperturbed level crossing at $\delta = 0$ into an **avoided crossing** of minimum gap $2|V|$, mixing the eigenstates equally at resonance ($\delta = 0$).

## 4. Worked Example: Zeeman Splitting, Stark Second-Order Shift, and Two-Level Matrix

Consider an electron spin ($g = 2.00$) in $B = 10.0\text{ T}$, and separately a two-level system with unperturbed energies $E_1^{(0)} = 0$, $E_2^{(0)} = 0.400\text{ eV}$ coupled by $\hat{H}'$ having diagonal elements $H'_{11} = +0.020\text{ eV}$, $H'_{22} = -0.020\text{ eV}$, and off-diagonal coupling $H'_{12} = 0.060\text{ eV}$:

1. **Electron Zeeman splitting and Larmor frequency at $B = 10.0\text{ T}$:**
   $$\Delta E_Z = 2.00 \times (5.78838 \times 10^{-5}\text{ eV/T}) \times 10.0\text{ T} = 1.1577 \times 10^{-3}\text{ eV} = 1.1577\text{ meV},$$
   $$\nu_L = \frac{\Delta E_Z}{h} = \frac{1.1577 \times 10^{-3}\text{ eV}}{4.13567 \times 10^{-15}\text{ eV}\cdot\text{s}} = 2.7992 \times 10^{11}\text{ Hz} = 279.92\text{ GHz}.$$
2. **Perturbative vs. exact lower eigenvalue of the $2 \times 2$ system:**
   - **First- plus second-order perturbation ($E_1^{(0)} = 0$):**
     $$E_1 \approx 0 + 0.020 + \frac{0.060^2}{0 - 0.400} = 0.020 - 0.0090 = +0.0110\text{ eV}.$$
   - **Exact $2 \times 2$ diagonalization** with $H_{11} = 0.020$, $H_{22} = 0.380$, midpoint $\bar{E} = 0.200$, half-splitting $\delta = 0.180$:
     $$E_- = 0.200 - \sqrt{0.180^2 + 0.060^2} = 0.200 - \sqrt{0.0360} = 0.200 - 0.18974 = +0.01026\text{ eV}.$$

## 5. Model Assumptions and Scope Boundaries

Static Zeeman and finite-basis perturbation models neglect diamagnetic $B^2$ shifts, nuclear hyperfine coupling, radiative spontaneous decay widths, and continuum ionization states in the $\sum_{m \neq n}$ sum. Degenerate perturbation theory is required whenever $|H'_{12}| \gtrsim |E_1^{(0)} - E_2^{(0)}|$. All magnetic fields and matrix couplings above are synthetic teaching parameters with no MRI clinical imaging or hardware magnet safety guidance.
