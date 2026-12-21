# Spin-1/2 Systems, Pauli Matrices, Exchange Symmetry, and Perturbation Theory

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Intrinsic Spin-1/2 and Two-State Quantum Geometry

Stern–Gerlach beam-splitting experiments revealed that electrons and protons carry an intrinsic angular momentum **spin** $\hat{\mathbf{S}}$ with quantized projections $\pm\frac{\hbar}{2}$ along any chosen measurement axis. Unlike orbital angular momentum $\hat{\mathbf{L}} = \hat{\mathbf{r}} \times \hat{\mathbf{p}}$, spin-$1/2$ cannot be represented by spatial differential operators; it acts on a two-dimensional complex Hilbert space $\mathbb{C}^2$ spanned by the $\hat{S}_z$ eigenstates $|\uparrow_z\rangle = \binom{1}{0}$ and $|\downarrow_z\rangle = \binom{0}{1}$.

Extending quantum mechanics from idealized soluble one-particle models to realistic atoms and coupled solids requires three core tools developed in this module: (i) the **Pauli matrix algebra** governing spin-$1/2$ precession and Zeeman splitting, (ii) **singlet–triplet exchange symmetry** governing identical fermions, and (iii) **non-degenerate and degenerate time-independent perturbation theory** for weak static external fields (Zeeman and Stark splittings) and avoided level crossings.

## 2. First-Principles Derivation: Pauli Algebra, Fermion Exchange Symmetry, and Perturbation Theory

### 2.1 Pauli Spin-1/2 Matrix Algebra and Larmor Precession

Write the spin-$1/2$ operators as $\hat{\mathbf{S}} = \frac{\hbar}{2}\boldsymbol{\sigma}$, where the three traceless, Hermitian, unitary **Pauli matrices** are:

$$\sigma_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad \sigma_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \qquad \sigma_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}.$$

Direct $2 \times 2$ multiplication establishes both the anticommutation relation $\{\sigma_i, \sigma_j\} = 2\delta_{ij}\mathbf{I}$ (so $\sigma_i^2 = \mathbf{I}$ and eigenvalues are $\pm 1$) and the commutation relation $[\sigma_i, \sigma_j] = 2i\sum_k \varepsilon_{ijk}\sigma_k$ (matching $[\hat{S}_i, \hat{S}_j] = i\hbar\sum_k \varepsilon_{ijk}\hat{S}_k$). Averaging these two identities yields the master **Pauli product identity**:

$$\sigma_i \sigma_j = \delta_{ij}\mathbf{I} + i\sum_k \varepsilon_{ijk}\sigma_k.$$

An immediate corollary is Euler's matrix exponential for any unit vector $\hat{\mathbf{n}}$ (since $(\hat{\mathbf{n}}\cdot\boldsymbol{\sigma})^2 = \mathbf{I}$):

$$\exp\!\left(-i\frac{\theta}{2}\hat{\mathbf{n}}\cdot\boldsymbol{\sigma}\right) = \cos\!\left(\frac{\theta}{2}\right)\mathbf{I} - i\sin\!\left(\frac{\theta}{2}\right)(\hat{\mathbf{n}}\cdot\boldsymbol{\sigma}).$$

Notice that a full spatial $2\pi$ rotation ($\theta = 2\pi$) multiplies a spin-$1/2$ state by $-\mathbf{I}$—requiring a $4\pi$ rotation to return the spinor phase to $+\mathbf{I}$! For an electron spin ($\hat{\boldsymbol{\mu}}_s = -g_s \mu_B \hat{\mathbf{S}}/\hbar$, $g_s \approx 2.00232 \approx 2$, $\mu_B = \frac{e\hbar}{2m_e} = 5.78838 \times 10^{-5}\text{ eV/T}$) in $\mathbf{B} = B\hat{\mathbf{z}}$, the **Zeeman Hamiltonian** $\hat{H}_Z = \frac{1}{2} g_s \mu_B B \sigma_z = \frac{1}{2}\hbar\omega_L \sigma_z$ splits the $m_s = \pm 1/2$ doublet by $\Delta E_Z = g_s \mu_B B = \hbar\omega_L$. Evolving $|\uparrow_x\rangle = \frac{1}{\sqrt{2}}\binom{1}{1}$ under $e^{-i\hat{H}_Z t/\hbar} = \operatorname{diag}(e^{-i\omega_L t/2}, e^{+i\omega_L t/2})$ drives exact **Larmor precession**:

$$\langle\hat{S}_x(t)\rangle = \frac{\hbar}{2}\cos(\omega_L t), \qquad \langle\hat{S}_y(t)\rangle = \frac{\hbar}{2}\sin(\omega_L t), \qquad P\!\left(\text{return to }|\uparrow_x\rangle\right) = \cos^2\!\left(\frac{\omega_L t}{2}\right).$$

### 2.2 Singlet–Triplet Exchange Symmetry for Identical Fermions

For two identical spin-$1/2$ fermions (such as two electrons in helium or a covalent bond), the spin-statistics theorem mandates that the **total two-particle wavefunction** be strictly **antisymmetric** under particle exchange $\hat{P}_{12}\Psi(1, 2) = -\Psi(1, 2)$. When the Hamiltonian is spin-independent, $\Psi(1, 2) = \psi_{\text{space}}(\mathbf{r}_1, \mathbf{r}_2)\,\chi_{\text{spin}}(1, 2)$ factorizes. Combining two spin-$1/2$ particles yields four total-spin $\hat{\mathbf{S}} = \hat{\mathbf{S}}_1 + \hat{\mathbf{S}}_2$ eigenstates sorted by exchange parity:

- **Spin triplet ($S = 1$, symmetric under $1 \leftrightarrow 2$):**
  $$|1, +1\rangle = |\uparrow\uparrow\rangle, \qquad |1, 0\rangle = \frac{|\uparrow\downarrow\rangle + |\downarrow\uparrow\rangle}{\sqrt{2}}, \qquad |1, -1\rangle = |\downarrow\downarrow\rangle.$$
- **Spin singlet ($S = 0$, antisymmetric under $1 \leftrightarrow 2$):**
  $$|0, 0\rangle = \frac{|\uparrow\downarrow\rangle - |\downarrow\uparrow\rangle}{\sqrt{2}}.$$

To keep total $\Psi(1, 2)$ antisymmetric, the **symmetric spin triplet MUST pair with an antisymmetric spatial wavefunction** $\psi_-(\mathbf{r}_1, \mathbf{r}_2) = \frac{1}{\sqrt{2}}[\phi_a(\mathbf{r}_1)\phi_b(\mathbf{r}_2) - \phi_b(\mathbf{r}_1)\phi_a(\mathbf{r}_2)]$, which vanishes identically whenever $\mathbf{r}_1 = \mathbf{r}_2$ (**Fermi hole**), keeping electrons spatially apart. Conversely, the **antisymmetric spin singlet MUST pair with a symmetric spatial wavefunction** $\psi_+(\mathbf{r}_1, \mathbf{r}_2)$, which enhances probability at $\mathbf{r}_1 = \mathbf{r}_2$. Evaluating the Coulomb repulsion $V_{12} = e^2 / (4\pi\varepsilon_0 |\mathbf{r}_1 - \mathbf{r}_2|)$ in these two spatial states produces an effective spin-dependent energy splitting $E_{\text{singlet}} - E_{\text{triplet}} = 2 K_{ab}$ (where $K_{ab}$ is the **exchange integral**) purely from electrostatic repulsion plus antisymmetry—the microscopic origin of **Hund's rule** and **ferromagnetism**!

### 2.3 Non-Degenerate Time-Independent Perturbation Theory

Consider $\hat{H} = \hat{H}_0 + \lambda \hat{H}'$ where $\hat{H}_0 |n^{(0)}\rangle = E_n^{(0)}|n^{(0)}\rangle$ has an exact, non-degenerate orthonormal spectrum and $\lambda \in [0, 1]$ tracks perturbative order. Expand $|n\rangle = |n^{(0)}\rangle + \lambda|n^{(1)}\rangle + \lambda^2|n^{(2)}\rangle + \cdots$ and $E_n = E_n^{(0)} + \lambda E_n^{(1)} + \lambda^2 E_n^{(2)} + \cdots$ under intermediate normalization $\langle n^{(0)}|n^{(k)}\rangle = 0$ ($k \ge 1$). Matching powers of $\lambda$ in $(\hat{H}_0 + \lambda \hat{H}')|n\rangle = E_n|n\rangle$:

- **$\mathcal{O}(\lambda^1)$:** $(\hat{H}_0 - E_n^{(0)})|n^{(1)}\rangle = (E_n^{(1)} - \hat{H}')|n^{(0)}\rangle$.
  Projecting onto $\langle n^{(0)}|$ annihilates the left-hand side (since $\hat{H}_0$ is Hermitian) and gives the **first-order energy shift**:
  $$E_n^{(1)} = \langle n^{(0)}|\hat{H}'|n^{(0)}\rangle.$$
  Projecting onto $\langle m^{(0)}|$ ($m \neq n$) solves for the first-order state correction:
  $$|n^{(1)}\rangle = \sum_{m \neq n} \frac{\langle m^{(0)}|\hat{H}'|n^{(0)}\rangle}{E_n^{(0)} - E_m^{(0)}}\,|m^{(0)}\rangle.$$
- **$\mathcal{O}(\lambda^2)$:** $(\hat{H}_0 - E_n^{(0)})|n^{(2)}\rangle = (E_n^{(1)} - \hat{H}')|n^{(1)}\rangle + E_n^{(2)}|n^{(0)}\rangle$.
  Projecting onto $\langle n^{(0)}|$ and substituting $|n^{(1)}\rangle$ yields the **second-order energy shift**:
  $$E_n^{(2)} = \langle n^{(0)}|\hat{H}'|n^{(1)}\rangle = \sum_{m \neq n} \frac{|\langle m^{(0)}|\hat{H}'|n^{(0)}\rangle|^2}{E_n^{(0)} - E_m^{(0)}}.$$

Every pair of coupled levels repels each other (higher states push the lower state down and vice versa); in particular, for the non-degenerate ground state $n = 0$, every denominator $E_0^{(0)} - E_m^{(0)} < 0$, proving $E_0^{(2)} \le 0$ universally.

### 2.4 Degenerate Perturbation Theory: Linear Stark Effect and Avoided Crossings

Whenever two or more unperturbed states $\{|a^{(0)}\rangle, |b^{(0)}\rangle, \dots\}$ share identical energy $E^{(0)}$, non-degenerate denominators vanish. Any linear combination $|\psi^{(0)}\rangle = \sum_\alpha c_\alpha |\alpha^{(0)}\rangle$ inside the degenerate subspace $\mathcal{D}$ is an eigenstate of $\hat{H}_0$; projecting the $\mathcal{O}(\lambda^1)$ equation onto $\langle\beta^{(0)}| \in \mathcal{D}$ gives the finite-dimensional **degenerate secular eigenvalue problem**:

$$\sum_\alpha W_{\beta\alpha} c_\alpha = E^{(1)} c_\beta, \qquad W_{\beta\alpha} \equiv \langle\beta^{(0)}|\hat{H}'|\alpha^{(0)}\rangle, \qquad \det\!\left(\mathbf{W} - E^{(1)}\mathbf{I}\right) = 0.$$

A classic first-order application is the **linear Stark effect** in the fourfold-degenerate $n = 2$ manifold $\{|2s\rangle, |2p_0\rangle, |2p_{+1}\rangle, |2p_{-1}\rangle\}$ of atomic hydrogen placed in a uniform electric field $\boldsymbol{\mathcal{E}} = \mathcal{E}\hat{\mathbf{z}}$ ($\hat{H}' = e\mathcal{E}\hat{z}$). Because $\hat{z}$ is parity-odd and commutes with $\hat{L}_z$ ($\Delta m = 0$), every diagonal element vanishes ($W_{\alpha\alpha} = 0$) and $|2p_{\pm 1}\rangle$ decouple completely ($E^{(1)} = 0$). Only the opposite-parity $m = 0$ pair $\{|2s\rangle, |2p_0\rangle\}$ mixes, with exact dipole integral $W_{12} = \langle 2s|e\mathcal{E}z|2p_0\rangle = -3 e a_0 \mathcal{E}$:

$$\mathbf{W}_{2\times 2} = \begin{pmatrix} 0 & -3 e a_0 \mathcal{E} \\ -3 e a_0 \mathcal{E} & 0 \end{pmatrix} \implies E_{\pm}^{(1)} = \pm 3 e a_0 \mathcal{E}, \qquad \Delta E_{\text{Stark}} = 6 e a_0 \mathcal{E},$$

with hybridized permanent-dipole eigenstates $\frac{1}{\sqrt{2}}(|2s\rangle \mp |2p_0\rangle)$ (whereas the non-degenerate $1s$ ground state has zero linear Stark shift and only a quadratic $E_{1s}^{(2)} = -\frac{9}{4}(4\pi\varepsilon_0)a_0^3\mathcal{E}^2$ polarizability shift). More generally, any near-degenerate $2 \times 2$ Hamiltonian $\mathbf{H} = \begin{pmatrix} \bar{E} + \delta & V \\ V & \bar{E} - \delta \end{pmatrix}$ diagonalizes to $E_\pm = \bar{E} \pm \sqrt{\delta^2 + V^2}$, opening an **avoided crossing** of minimum gap $2|V|$ at $\delta = 0$.

## 3. Quantitative Scaling & Regime Comparison Table

| Spin / Perturbation Regime | Governing Formula | Validity Criterion | Leading Scaling | Physical Signature |
| --- | --- | --- | --- | --- |
| Electron Zeeman splitting | $\Delta E_Z = g_s \mu_B B = \hbar\omega_L$ | Weak field ($\Delta E_Z \ll$ fine structure) | Linear in $B$ ($0.1158\text{ meV/T}$) | Larmor precession at $28.0\text{ GHz/T}$ |
| Singlet vs. triplet exchange | $E_{\text{sing}} - E_{\text{trip}} = 2 K_{ab}$ | Spin-independent $\hat{H}$; $2$ fermions | Electrostatic $e^2/\langle r_{12}\rangle$ | Fermi hole lowers triplet energy (Hund's rule) |
| Non-degenerate PT (1st & 2nd) | $E_n^{(1)} = H'_{nn}$, $E_n^{(2)} = \sum_{m\neq n}\frac{|H'_{mn}|^2}{E_n^{(0)} - E_m^{(0)}}$ | $|H'_{mn}| \ll |E_n^{(0)} - E_m^{(0)}|$ | $\mathcal{O}(\lambda)$ and $\mathcal{O}(\lambda^2)$; $E_0^{(2)} \le 0$ | Level repulsion; $1s$ quadratic Stark shift |
| Degenerate 1st-order PT | $\det(\mathbf{W} - E^{(1)}\mathbf{I}) = 0$ | $E_a^{(0)} = E_b^{(0)}$ (or $|V| \gtrsim |\delta|$) | Linear in perturbation strength | Hydrogen $n = 2$ Stark $\Delta E = 6 e a_0 \mathcal{E}$ |
| Exact $2 \times 2$ avoided crossing | $E_\pm = \bar{E} \pm \sqrt{\delta^2 + V^2}$ | Isolated $2$-state subspace | Min gap $2|V|$ at $\delta = 0$ | Smoothly bridges degenerate ($|\delta| \ll |V|$) and PT ($|\delta| \gg |V|$) |

## 4. Worked Example: Zeeman Larmor Frequency, Perturbative vs. Exact Matrix, and Linear Stark Splitting

Evaluate three benchmark calculations across spin-$1/2$ and perturbation models:

1. **Electron Zeeman splitting and Larmor frequency ($g = 2.00$, $B = 10.0\text{ T}$):**
   $$\Delta E_Z = 2.00(5.78838 \times 10^{-5}\text{ eV/T})(10.0\text{ T}) = 1.1577\text{ meV},$$
   $$\nu_L = \frac{\Delta E_Z}{h} = \frac{1.1577 \times 10^{-3}\text{ eV}}{4.13567 \times 10^{-15}\text{ eV}\cdot\text{s}} = 279.92\text{ GHz}.$$
2. **Non-degenerate PT vs. exact $2 \times 2$ diagonalization ($E_1^{(0)} = 0$, $E_2^{(0)} = 0.400\text{ eV}$, $H'_{11} = +0.020\text{ eV}$, $H'_{22} = -0.020\text{ eV}$, $H'_{12} = 0.060\text{ eV}$):**
   - **1st + 2nd-order perturbation:**
     $$E_1 \approx 0 + 0.020 + \frac{0.060^2}{0 - 0.400} = 0.020 - 0.0090 = +0.0110\text{ eV}.$$
   - **Exact $2 \times 2$ eigenvalue** ($H_{11} = 0.020$, $H_{22} = 0.380$, $\bar{E} = 0.200$, $\delta = 0.180$):
     $$E_- = 0.200 - \sqrt{0.180^2 + 0.060^2} = 0.200 - 0.18974 = +0.01026\text{ eV},$$
     confirming perturbation accuracy within $0.74\text{ meV}$ when $|H'_{12}| / (E_2^{(0)} - E_1^{(0)}) = 0.15$.
3. **Hydrogen $n = 2$ degenerate linear Stark splitting ($\mathcal{E} = 5.00 \times 10^{6}\text{ V/m}$):**
   Solving the $\{|2s\rangle, |2p_0\rangle\}$ secular determinant gives eigenvalues $E_\pm^{(1)} = \pm 3 e a_0 \mathcal{E}$ and total splitting:
   $$\Delta E_{\text{Stark}} = 6 e a_0 \mathcal{E} = 6(0.0529177 \times 10^{-9}\text{ m})(5.00 \times 10^{6}\text{ V/m})\text{ eV} = 1.5875 \times 10^{-3}\text{ eV} = 1.588\text{ meV}.$$

## 5. Model Breakdown & Experimental Confounders

1. **Fine-structure vs. linear Stark crossover:** In real atomic hydrogen, relativistic fine structure already splits $2s_{1/2}$ from $2p_{3/2}$ by $\sim 45\ \mu\text{eV}$ (and the Lamb shift splits $2s_{1/2}$ from $2p_{1/2}$ by $4.4\ \mu\text{eV}$). Thus the $n = 2$ Stark shift is actually **quadratic** in ultra-weak fields ($\mathcal{E} \lesssim 10^{4}\text{ V/m}$) and transitions to linear $6 e a_0 \mathcal{E}$ only once $3 e a_0 \mathcal{E}$ overwhelms fine-structure splitting!
2. **Anomalous Zeeman and Paschen–Back regimes:** When spin–orbit coupling $\xi\,\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ coexists with magnetic field $B$, weak fields conserve total $\hat{\mathbf{J}} = \hat{\mathbf{L}} + \hat{\mathbf{S}}$ with Landé $g_J$-factor splitting, whereas strong fields ($g_s\mu_B B \gg \xi$) decouple $\mathbf{L}$ and $\mathbf{S}$ (**Paschen–Back limit**).
3. **Divergent asymptotic series and Stark ionization:** Even a weak uniform electric field $\hat{H}' = e\mathcal{E}z$ tilts the Coulomb potential to $-\infty$ as $z \to -\infty$, turning every bound state into a metastable tunneling resonance! Perturbation series in $\mathcal{E}$ are therefore **asymptotic** (diverging at high order) rather than strictly convergent.
4. **Spin decoherence ($T_1, T_2$) in real solids:** Fluctuating nuclear-spin baths and spin–orbit phonon scattering damp coherent Larmor oscillations on longitudinal ($T_1$) and transverse ($T_2$) relaxation timescales absent from static closed-system Pauli Hamiltonians.

*Scope boundary:* All magnetic fields, electric fields, and matrix couplings above are synthetic pedagogical models without clinical MRI imaging, superconducting magnet safety certification, or device metrology claims.
