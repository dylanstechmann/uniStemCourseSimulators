# Bose-Einstein Condensation and Degenerate Fermi-Dirac Electron Gases

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Conserved Quantum Gases: Bose-Einstein vs. Fermi-Dirac Occupations

When total particle number $N$ is conserved, single-particle orbital occupations follow the Bose-Einstein ($-$) or Fermi-Dirac ($+$) distributions:

$$\langle n(\epsilon) \rangle_{\text{BE/FD}} = \frac{1}{e^{\beta(\epsilon - \mu)} \mp 1}.$$

For massive non-relativistic spin-degeneracy-$g_s$ particles in a 3D box ($\epsilon = p^2 / (2m)$), the single-particle density of states is $g(\epsilon) = \frac{g_s V}{4\pi^2} \left(\frac{2m}{\hbar^2}\right)^{3/2} \epsilon^{1/2}$. Integrating $\int_0^\infty g(\epsilon)\langle n(\epsilon)\rangle d\epsilon$ reveals diametrically opposite zero-temperature behavior: bosons macroscopically pile into the $\epsilon = 0$ ground state below a critical temperature, whereas fermions obey the Pauli exclusion principle ($0 \le \langle n \rangle \le 1$) and fill states up to the Fermi energy.

## 2. Ideal 3D Bose-Einstein Condensation (BEC)

For conserved bosons ($g_s = 1$, $\epsilon \ge 0$), non-negativity of $\langle n(\epsilon) \rangle$ forces $\mu \le 0$. Because the excited-state density of states vanishes as $\epsilon^{1/2}$ at $\epsilon = 0$, the maximum number of bosons accommodated in all $\epsilon > 0$ excited states occurs at $\mu = 0$:

$$N_{\text{ex,max}}(T) = V \frac{\zeta(3/2)}{\lambda_{\text{th}}^3}, \qquad \zeta(3/2) \approx 2.61238.$$

Setting $N_{\text{ex,max}}(T_c) = N$ defines the **Bose-Einstein condensation temperature** $T_c$ for number density $n = N/V$:

$$k_B T_c = \frac{2\pi \hbar^2}{m} \left(\frac{n}{\zeta(3/2)}\right)^{2/3} \implies T_c = \frac{h^2}{2\pi m k_B} \left(\frac{n}{2.61238}\right)^{2/3}.$$

For $T < T_c$, excited states saturate at $N_{\text{ex}} = N (T/T_c)^{3/2}$, forcing the macroscopic **condensate fraction** into the $\epsilon = 0$ ground state:

$$\frac{N_0}{N} = 1 - \left(\frac{T}{T_c}\right)^{3/2} \qquad (T \le T_c).$$

Below $T_c$, the heat capacity scales as $C_V \propto T^{3/2}$ and reaches a sharp cusp of $C_V(T_c) \approx 1.925\,N k_B$ before decaying toward the classical $\frac{3}{2} N k_B$ ceiling at high $T$.

## 3. Degenerate Fermi Gas, Fermi Energy, and Sommerfeld Expansion

For spin-$1/2$ electrons ($g_s = 2$) at $T = 0$, the Fermi-Dirac function becomes a step function $\Theta(E_F - \epsilon)$, filling all states up to the **Fermi energy** $E_F$ (and **Fermi temperature** $T_F = E_F / k_B$):

$$E_F = \frac{\hbar^2}{2m} \left(3\pi^2 n\right)^{2/3}, \qquad U_0 = \frac{3}{5} N E_F, \qquad P_0 = \frac{2}{5} n E_F.$$

Even at absolute zero, Pauli exclusion sustains a huge **degeneracy pressure** $P_0$. At finite low temperatures ($T \ll T_F$), only electrons within a thin thermal shell of width $\sim k_B T$ around $E_F$ can absorb thermal energy. Applying the **Sommerfeld expansion** to $\mu(T)$ and $U(T)$ yields:

$$\mu(T) \approx E_F \left[1 - \frac{\pi^2}{12}\left(\frac{T}{T_F}\right)^2\right], \qquad C_{V,\text{el}}(T) \approx \frac{\pi^2}{2} N k_B \left(\frac{T}{T_F}\right) = \gamma_e T,$$

giving the linear-in-$T$ **Sommerfeld electronic heat capacity** observed in metals at cryogenic temperatures alongside the $T^3$ Debye phonon term.

## 4. Worked Example: BEC Critical Temperature and Metallic Fermi Gas

First consider a synthetic dilute spinless boson gas of mass $m = 1.443 \times 10^{-25}\text{ kg}$ (rubidium-scale) at number density $n = 1.00 \times 10^{20}\text{ m}^{-3}$:

$$T_c = \frac{(6.62607 \times 10^{-34})^2}{2\pi (1.443 \times 10^{-25})(1.380649 \times 10^{-23})} \left(\frac{1.00 \times 10^{20}}{2.61238}\right)^{2/3} = 3.5059 \times 10^{-20} \times 1.1370 \times 10^{13} = 3.986 \times 10^{-7}\text{ K}.$$

At $T = 0.50\,T_c$, the condensate fraction is $N_0 / N = 1 - (0.50)^{3/2} = 1 - 0.35355 = 0.6464$.

Second, consider a synthetic monovalent metal with conduction electron density $n = 8.49 \times 10^{28}\text{ m}^{-3}$ and effective mass $m = m_e$:

$$E_F = \frac{(1.054572 \times 10^{-34})^2}{2(9.10938 \times 10^{-31})} \left(3\pi^2 \times 8.49 \times 10^{28}\right)^{2/3} = 1.1299 \times 10^{-18}\text{ J} = 7.052\text{ eV},$$

giving $T_F = E_F / k_B = 81{,}840\text{ K}$. At $T = 300\text{ K}$, $T/T_F = 3.666 \times 10^{-3}$, so the molar electronic heat capacity is $C_{V,\text{el}} = \frac{\pi^2}{2} (8.31446)(3.666 \times 10^{-3}) = 0.1504\text{ J/(mol}\cdot\text{K)}$—nearly $200\times$ smaller than the classical equipartition prediction $\frac{3}{2} R$.

## 5. Model Assumptions and Scope Boundaries

Ideal BEC and Fermi-gas formulas neglect two-body s-wave scattering, trapping potentials (which change the 3D harmonic-trap BEC exponent from $3/2$ to $3$), electron-phonon renormalization, and Coulomb band-structure screening. Sommerfeld's leading linear term assumes $T / T_F \ll 1$ and smooth density of states $g(\epsilon)$ near $E_F$. All numerical specifications above are synthetic model examples with no experimental metrology or cryogenics engineering qualification.
