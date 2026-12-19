# Quantum Foundations: Postulates, Operators, Commutators, and Particle-in-a-Box Systems

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Failure of Classical Mechanics and Quantum Postulates

Classical physics failed to explain the ultraviolet catastrophe of blackbody radiation, the threshold frequency of the photoelectric effect ($K_{\max} = h\nu - \Phi$), and discrete atomic emission lines. de Broglie proposed matter wavelength $\lambda = h/p$, leading Schrödinger to formulate wave mechanics around a complex wavefunction $\psi(\mathbf{r}, t)$ satisfying Born's probability density interpretation $P(\mathbf{r})\,d\tau = |\psi(\mathbf{r})|^2\,d\tau$ with normalization $\int |\psi|^2\,d\tau = 1$.

In the **postulates of quantum mechanics**:
1. Every physical observable $A$ corresponds to a linear **Hermitian operator** $\hat{A}$ satisfying $\int \psi_m^* (\hat{A}\psi_n)\,d\tau = \int (\hat{A}\psi_m)^* \psi_n\,d\tau$, guaranteeing real eigenvalues and orthogonal eigenstates for distinct eigenvalues.
2. Position and momentum operators in 1D are $\hat{x} = x$ and $\hat{p}_x = -i\hbar\frac{d}{dx}$, obeying the canonical **commutator** $[\hat{x}, \hat{p}_x] = \hat{x}\hat{p}_x - \hat{p}_x\hat{x} = i\hbar$.
3. Two observables share a complete set of simultaneous eigenfunctions if and only if $[\hat{A}, \hat{B}] = 0$. Non-commuting operators obey the Robertson–Heisenberg uncertainty bound $\sigma_A \sigma_B \ge \frac{1}{2}|\langle [\hat{A}, \hat{B}] \rangle|$, giving $\sigma_x \sigma_p \ge \hbar/2$.
4. Stationary states obey the time-independent Schrödinger equation $\hat{H}\psi = E\psi$, where $\hat{H} = -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r})$.

## 2. 1D, 2D, and 3D Particle in a Box

Confining a particle of mass $m$ to $0 \le x \le L$ inside infinite walls ($V = 0$ inside, $\infty$ outside) forces $\psi(0) = \psi(L) = 0$. Solving $-\frac{\hbar^2}{2m}\psi'' = E\psi$ yields quantized normalized eigenfunctions and energies:

$$\psi_n(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{n\pi x}{L}\right), \qquad E_n = \frac{n^2 h^2}{8 m L^2} \quad (n = 1, 2, 3, \dots).$$

Because $n \ge 1$, the ground state retains nonzero **zero-point energy** $E_1 = h^2/(8 m L^2)$ required by Heisenberg confinement ($\Delta x \sim L$). In 2D or 3D boxes ($L_x, L_y, L_z$), energies add via separation of variables: $E_{n_x,n_y,n_z} = \frac{h^2}{8m}\left(\frac{n_x^2}{L_x^2} + \frac{n_y^2}{L_y^2} + \frac{n_z^2}{L_z^2}\right)$. When $L_x = L_y = L_z = L$ (a cubic box), distinct permutations like $(2,1,1), (1,2,1), (1,1,2)$ share the same energy $6 E_1$, exhibiting symmetry-induced **degeneracy**.

## 3. Worked Example: Conjugated Polyene Box and Transition Wavelength

Modeling $\pi$-electrons in a synthetic conjugated chain of length $L = 0.850\text{ nm} = 8.50 \times 10^{-10}\text{ m}$ as free electrons ($m = m_e$) in a 1D box with $6$ $\pi$-electrons filling levels $n = 1, 2, 3$ (two spins per level):

1. **HOMO-to-LUMO transition ($n = 3 \to n = 4$):**
   $$\Delta E = \frac{(4^2 - 3^2) h^2}{8 m_e L^2} = \frac{7\,(6.62607 \times 10^{-34})^2}{8(9.10938 \times 10^{-31})(8.50 \times 10^{-10})^2} = 5.8396 \times 10^{-19}\text{ J}.$$
2. **Absorption wavelength:**
   $$\lambda = \frac{h c}{\Delta E} = \frac{6.62607 \times 10^{-34} \times 2.99792 \times 10^8}{5.8396 \times 10^{-19}} = 3.4017 \times 10^{-7}\text{ m} = 340.2\text{ nm}.$$
3. **1D ground-state probability in the central half [$L/4, 3L/4$]:** For $n = 1$, $\int_{L/4}^{3L/4} \frac{2}{L}\sin^2(\pi x/L)\,dx = \frac{1}{2} + \frac{1}{\pi} = 0.8183$.

## 4. Model Assumptions and Scope Boundaries

Infinite potential walls neglect finite work-function escape and electron–electron repulsion; real conjugated polyenes also exhibit bond-length alternation (Peierls distortion), which introduces a periodic potential splitting the HOMO–LUMO gap even as $L \to \infty$. All systems analyzed are idealized quantum teaching models.
