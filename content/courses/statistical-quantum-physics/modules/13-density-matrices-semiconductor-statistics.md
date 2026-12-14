# Quantum Density Matrices, Von Neumann Entropy, and Semiconductor Carrier Statistics

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Pure vs. Mixed Ensembles: The Quantum Density Matrix

State vectors $|\psi\rangle$ describe only **pure quantum states** (maximal quantum information). Open systems entangled with an environment or prepared as classical statistical mixtures $\{p_k, |\psi_k\rangle\}$ ($\sum_k p_k = 1$, $p_k \ge 0$) require the **density operator**:

$$\hat{\rho} = \sum_k p_k |\psi_k\rangle\langle \psi_k|, \qquad \operatorname{Tr}(\hat{\rho}) = 1, \qquad \langle \hat{A} \rangle = \operatorname{Tr}(\hat{\rho}\hat{A}).$$

Two coordinate-invariant diagnostics distinguish coherent superpositions from classical statistical mixtures:
1. **Purity:** $\gamma \equiv \operatorname{Tr}(\hat{\rho}^2) \le 1$, with $\operatorname{Tr}(\hat{\rho}^2) = 1$ if and only if $\hat{\rho}$ is pure, and $\operatorname{Tr}(\hat{\rho}^2) = 1/d$ for a maximally mixed $d$-level state.
2. **Von Neumann entropy:** Diagonalizing $\hat{\rho}$ to eigenvalues $\{\lambda_i\}$ yields:

$$S_{\text{vN}} = -k_B \operatorname{Tr}(\hat{\rho}\ln\hat{\rho}) = -k_B \sum_i \lambda_i \ln \lambda_i \quad (\text{or } S_{\text{vN}}/k_B \text{ in nats}).$$

For the **canonical thermal density matrix** $\hat{\rho}_{\text{th}} = e^{-\beta \hat{H}} / Z$, $S_{\text{vN}}$ equals the canonical Gibbs-Boltzmann entropy $-k_B \sum_i P_i \ln P_i$, unifying quantum measurement statistics and equilibrium thermodynamics.

## 2. Semiconductor Band Edges, Non-Degenerate Carrier Statistics, and Mass Action

In a crystalline semiconductor with conduction-band minimum $E_c$ and valence-band maximum $E_v = E_c - E_g$ (band gap $E_g$), electrons occupy conduction states with Fermi-Dirac probability $f_e(\epsilon) = [e^{(\epsilon-\mu)/(k_B T)} + 1]^{-1}$, while empty valence states act as positively charged **holes** with occupancy $f_h(\epsilon) = 1 - f_e(\epsilon) = [e^{(\mu-\epsilon)/(k_B T)} + 1]^{-1}$.

When the chemical potential (Fermi level $E_F = \mu$) lies inside the band gap more than $3 k_B T$ away from both band edges ($E_c - E_F \gg k_B T$ and $E_F - E_v \gg k_B T$), Boltzmann tails apply and integrating the 3D parabolic density of states gives:

$$n = N_c \exp\!\left(-\frac{E_c - E_F}{k_B T}\right), \qquad p = N_v \exp\!\left(-\frac{E_F - E_v}{k_B T}\right),$$

where $N_{c,v} = 2\left(\frac{2\pi m_{e,h}^* k_B T}{h^2}\right)^{3/2}$ are the effective band-edge densities of states. Multiplying $n$ and $p$ cancels $E_F$ identically, yielding the **law of mass action** and **intrinsic carrier concentration** $n_i(T)$:

$$n p = n_i^2(T) = N_c N_v \exp\!\left(-\frac{E_g}{k_B T}\right), \qquad n_i(T) = \sqrt{N_c N_v}\,\exp\!\left(-\frac{E_g}{2 k_B T}\right).$$

In an **intrinsic** crystal ($n = p = n_i$), equating $n = p$ places the intrinsic Fermi level near mid-gap: $E_{F,i} = \frac{E_c + E_v}{2} + \frac{3}{4} k_B T \ln(m_h^*/m_e^*)$. In a doped $n$-type crystal ($N_d \gg n_i$ fully ionized, $n \approx N_d$), minority hole density is suppressed to $p = n_i^2 / N_d$.

## 3. Worked Example: Density-Matrix Purity/Entropy and Intrinsic Carrier Density

First, consider a two-qubit/two-level diagonalized thermal density matrix $\hat{\rho} = \begin{pmatrix} 0.70 & 0.15 \\ 0.15 & 0.30 \end{pmatrix}$ in the $\{|0\rangle, |1\rangle\}$ basis:

1. **Trace and Purity:** $\operatorname{Tr}(\hat{\rho}) = 0.70 + 0.30 = 1.00$, and:
   $$\operatorname{Tr}(\hat{\rho}^2) = 0.70^2 + 0.30^2 + 2(0.15)^2 = 0.49 + 0.09 + 0.045 = 0.625 < 1 \quad (\text{mixed state}).$$
2. **Eigenvalues and dimensionless von Neumann entropy ($S_{\text{vN}} / k_B$):**
   The characteristic equation $(\lambda - 0.70)(\lambda - 0.30) - 0.15^2 = 0$ gives $\lambda_{\pm} = 0.50 \pm \sqrt{0.20^2 + 0.15^2} = 0.50 \pm 0.25 = \{0.75, 0.25\}$. Thus:
   $$\frac{S_{\text{vN}}}{k_B} = -\left[0.75\ln(0.75) + 0.25\ln(0.25)\right] = 0.562335\text{ nats}.$$

Second, consider a synthetic semiconductor with $E_g = 1.12\text{ eV}$ and $N_{\text{eff}} = \sqrt{N_c N_v} = 2.00 \times 10^{19}\text{ cm}^{-3}$ at $T = 300\text{ K}$ ($k_B T = 0.025852\text{ eV}$):
$$n_i = 2.00 \times 10^{19} \exp\!\left(-\frac{1.12}{2 \times 0.025852}\right) = 2.00 \times 10^{19} e^{-21.6618} = 7.83 \times 10^9\text{ cm}^{-3}.$$
With full donor doping $N_d = 1.00 \times 10^{16}\text{ cm}^{-3} \gg n_i$, minority holes drop to $p = n_i^2 / N_d = 6.13 \times 10^3\text{ cm}^{-3}$.

## 4. Model Assumptions and Scope Boundaries

The non-degenerate Boltzmann carrier approximation fails when heavy doping or narrow gaps push $E_F$ within $3 k_B T$ of $E_c$ or $E_v$ (requiring full Fermi-Dirac integrals $F_{1/2}$), and cryogenic freeze-out ($k_B T \lesssim E_{\text{donor}}$) invalidates complete donor ionization ($n \approx N_d$). Density-matrix Markovian equilibrium ignores non-Markovian bath memory. All parameters above are idealized synthetic models without semiconductor device manufacturing or reliability qualification claims.
