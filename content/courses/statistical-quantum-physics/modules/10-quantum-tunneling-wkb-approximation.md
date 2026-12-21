# Quantum Tunneling, Rectangular Barrier Transmission, and WKB Approximation

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Barrier Penetration as a Pure Wave Phenomenon

In classical mechanics, a particle with total energy $E$ incident upon a potential barrier $V(x)$ whose peak exceeds $E$ reflects with unit probability ($R = 1, T = 0$) at the classical turning point $V(x_1) = E$. In quantum mechanics, the time-independent Schrödinger equation permits real exponential **evanescent solutions** inside classically forbidden regions where $V(x) > E$. Whenever the barrier has finite spatial thickness $L$, the decaying tail emerges on the far side with nonzero amplitude, yielding finite **quantum tunneling transmission** $T = |J_{\text{trans}} / J_{\text{inc}}| > 0$ that conserves total probability flux ($R + T = 1$).

Conversely, even when $E > V_0$ above the barrier top, impedance mismatch at sharp potential steps causes partial quantum reflection ($R > 0$) except at discrete constructive-interference **Ramsauer–Townsend resonances**. Solving the 1D rectangular barrier exactly via **transfer matrices** and generalizing to smooth barriers via the **Wentzel–Kramers–Brillouin (WKB)** phase integral unifies scanning tunneling microscopy, gate-oxide leakage, alpha decay, and field emission.

## 2. First-Principles Derivation: Transfer-Matrix Tunneling, Resonances, WKB Integral, and Fowler–Nordheim Scaling

### 2.1 Exact 2×2 Transfer-Matrix Solution of the 1D Rectangular Barrier

Consider a rectangular barrier $V(x) = V_0 > 0$ for $0 \le x \le L$ and $V(x) = 0$ elsewhere, with a particle of mass $m$ and energy $E > 0$ incident from the left ($x < 0$). Let $k_1 = \sqrt{2mE}/\hbar$ be the exterior wavenumber, and let $k_2$ denote the interior wavevector ($k_2 = i\kappa$ with $\kappa = \sqrt{2m(V_0 - E)}/\hbar$ for sub-barrier $0 < E < V_0$, or real $k_2 = \sqrt{2m(E - V_0)}/\hbar$ for above-barrier $E > V_0$). Write the piecewise plane-wave amplitudes as:

$$\psi(x) = \begin{cases} A e^{i k_1 x} + B e^{-i k_1 x}, & x < 0, \\ C e^{i k_2 x} + D e^{-i k_2 x}, & 0 < x < L, \\ F e^{i k_1 (x - L)} + G e^{-i k_1 (x - L)}, & x > L, \end{cases}$$

with purely outgoing transmitted wave $G = 0$. Matching $\psi$ and $\psi'$ at $x = 0$ links left and interior amplitudes through an interface matrix $\mathbf{D}_{12}$, propagating across width $L$ applies the diagonal phase matrix $\mathbf{P}_2(L) = \operatorname{diag}(e^{-i k_2 L}, e^{i k_2 L})$, and matching at $x = L$ applies $\mathbf{D}_{21} = \mathbf{D}_{12}^{-1}$:

$$\begin{pmatrix} A \\ B \end{pmatrix} = \mathbf{M}\begin{pmatrix} F \\ 0 \end{pmatrix}, \qquad \mathbf{M} = \frac{1}{4 k_1 k_2}\begin{pmatrix} k_1 + k_2 & k_1 - k_2 \\ k_1 - k_2 & k_1 + k_2 \end{pmatrix}\begin{pmatrix} e^{-i k_2 L} & 0 \\ 0 & e^{i k_2 L} \end{pmatrix}\begin{pmatrix} k_2 + k_1 & k_2 - k_1 \\ k_2 - k_1 & k_2 + k_1 \end{pmatrix}.$$

Multiplying out the top-left element $M_{11} = A / F$ directly yields:

$$\frac{A}{F} = M_{11} = \cos(k_2 L) - \frac{i}{2}\left(\frac{k_1}{k_2} + \frac{k_2}{k_1}\right)\sin(k_2 L).$$

Taking $T(E) = |F / A|^2 = |M_{11}|^{-2}$ immediately gives both energy regimes in closed form:

1. **Sub-barrier tunneling ($0 < E < V_0$, substituting $k_2 = i\kappa$, $\cos(i\kappa L) = \cosh(\kappa L)$, $\sin(i\kappa L) = i\sinh(\kappa L)$):**
   Since $\left(\frac{k_1}{i\kappa} + \frac{i\kappa}{k_1}\right) = -i\frac{k_1^2 - \kappa^2}{k_1\kappa}$, taking $|M_{11}|^2 = \cosh^2(\kappa L) + \frac{(k_1^2 - \kappa^2)^2}{4 k_1^2 \kappa^2}\sinh^2(\kappa L)$ and substituting $\cosh^2(\kappa L) = 1 + \sinh^2(\kappa L)$ with $k_1^2 + \kappa^2 = 2m V_0/\hbar^2$ yields the **exact rectangular barrier transmission**:
   $$T(E < V_0) = \left[1 + \frac{(k_1^2 + \kappa^2)^2}{4 k_1^2 \kappa^2}\sinh^2(\kappa L)\right]^{-1} = \left[1 + \frac{V_0^2 \sinh^2(\kappa L)}{4 E(V_0 - E)}\right]^{-1}.$$
   In the **thick-barrier (opaque) regime** ($\kappa L \gg 1$), $\sinh(\kappa L) \approx \frac{1}{2}e^{\kappa L}$ and the $+1$ term is negligible, yielding the factorized approximation:
   $$T_{\text{thick}}(E) \approx \frac{16 E(V_0 - E)}{V_0^2}\,e^{-2\kappa L}.$$
2. **Above-barrier scattering ($E > V_0$, real $k_2 = \sqrt{2m(E - V_0)}/\hbar$):**
   Since $k_1^2 - k_2^2 = 2mV_0/\hbar^2$, evaluating $|M_{11}|^{-2}$ gives:
   $$T(E > V_0) = \left[1 + \frac{V_0^2 \sin^2(k_2 L)}{4 E(E - V_0)}\right]^{-1}.$$
   Whenever $\sin(k_2 L) = 0$—that is, when an integer number of half-wavelengths fits across the barrier width, $k_2 L = n\pi$ ($n = 1, 2, 3, \dots$)—reflections from $x = 0$ and $x = L$ interfere destructively, producing **perfect Ramsauer–Townsend transmission resonances** $T = 1$ at discrete energies:
   $$E_{\text{res}, n} = V_0 + \frac{n^2 \pi^2 \hbar^2}{2 m L^2} = V_0 + \frac{n^2 h^2}{8 m L^2}.$$
   Note also the continuous $E \to V_0$ threshold limit: using $\lim_{\kappa \to 0}\sinh(\kappa L)/\kappa = L$ gives $T(V_0) = \left[1 + \frac{m V_0 L^2}{2\hbar^2}\right]^{-1}$.

### 2.2 WKB Semiclassical Phase Integral for Smooth Barriers

Arbitrary smooth potentials $V(x)$ cannot be solved by piecewise constant matrices. Substitute the eikonal ansatz $\psi(x) = \exp\!\left[\frac{i}{\hbar} S(x)\right]$ into the 1D TISE $-\frac{\hbar^2}{2m}\psi'' + (V(x) - E)\psi = 0$:

$$\frac{1}{2m}\left(S'(x)\right)^2 - \frac{i\hbar}{2m} S''(x) = E - V(x).$$

Expand the phase $S(x) = S_0(x) + \hbar S_1(x) + \mathcal{O}(\hbar^2)$ in powers of $\hbar$ (valid whenever the local de Broglie wavelength varies slowly: $|\frac{d\lambda}{dx}| \ll 1$, i.e., $|\hbar S_0''| \ll (S_0')^2$):
- **$\mathcal{O}(\hbar^0)$:** $(S_0')^2 = 2m(E - V(x)) \equiv p(x)^2 \implies S_0(x) = \pm\int p(x)\,dx$.
- **$\mathcal{O}(\hbar^1)$:** $2 S_0' S_1' - i S_0'' = 0 \implies S_1' = \frac{i}{2}\frac{S_0''}{S_0'} = \frac{i}{2}\frac{d}{dx}\ln|p(x)| \implies e^{i S_1(x)} = |p(x)|^{-1/2}$.

Inside a classically forbidden region ($V(x) > E$) bounded by turning points $x_1 < x_2$ where $V(x_{1,2}) = E$, $p(x) = i\hbar\kappa(x)$ with $\kappa(x) = \sqrt{2m(V(x) - E)}/\hbar$, giving the decaying WKB amplitude $\psi(x) \propto \kappa(x)^{-1/2}\exp\!\left(-\int_{x_1}^x \kappa(x')\,dx'\right)$. Matching across the turning points via Airy connection formulas (in the thick-barrier limit $\gamma \equiv \int_{x_1}^{x_2}\kappa(x)\,dx \gg 1$) yields the **WKB tunneling transmission**:

$$T_{\text{WKB}}(E) \approx \exp(-2\gamma) = \exp\!\left(-2\int_{x_1}^{x_2} \frac{\sqrt{2m\left(V(x) - E\right)}}{\hbar}\,dx\right).$$

### 2.3 Fowler–Nordheim Triangular-Barrier Field Emission Scaling

When a strong static electric field $\mathcal{E}$ pulls electrons out of a metallic surface of work function (or effective barrier height above $E$) $\Phi_B = V_0 - E$, the exterior potential tilts into a triangular barrier $V(x) - E = \Phi_B - e\mathcal{E} x$ between turning points $x_1 = 0$ and $x_2 = \Phi_B / (e\mathcal{E})$. Evaluating the WKB phase integral exactly via $u = \Phi_B - e\mathcal{E} x$ ($du = -e\mathcal{E}\,dx$):

$$\gamma_{\text{FN}} = \frac{\sqrt{2m}}{\hbar}\int_0^{\Phi_B/(e\mathcal{E})} \sqrt{\Phi_B - e\mathcal{E} x}\,dx = \frac{\sqrt{2m}}{\hbar e\mathcal{E}}\left[\frac{2}{3} u^{3/2}\right]_0^{\Phi_B} = \frac{2\sqrt{2m}\,\Phi_B^{3/2}}{3\hbar e\mathcal{E}}.$$

Doubling $\gamma_{\text{FN}}$ yields the celebrated **Fowler–Nordheim tunneling probability**:

$$T_{\text{FN}}(\mathcal{E}) \approx \exp\!\left(-\frac{4\sqrt{2m}\,\Phi_B^{3/2}}{3\hbar e\mathcal{E}}\right).$$

Notice the distinctive $\ln(J / \mathcal{E}^2) \propto -1/\mathcal{E}$ scaling: a small increase in electric field simultaneously thins the barrier ($x_2 \propto \mathcal{E}^{-1}$) while lowering its average height, causing field-emission current to surge by many orders of magnitude.

## 3. Quantitative Scaling & Regime Comparison Table

| Tunneling Regime | Exact / Leading Transmission $T(E)$ | Key Exponent / Control Group | Validity Bound | Dominant Sensitivity / Signature |
| --- | --- | --- | --- | --- |
| Exact rectangular ($E < V_0$) | $\left[1 + \frac{V_0^2\sinh^2(\kappa L)}{4E(V_0-E)}\right]^{-1}$ | $\kappa L = \frac{L}{\hbar}\sqrt{2m(V_0 - E)}$ | All $0 < E < V_0$; sharp walls | Exact unitarity $R + T = 1$ at all widths |
| Thick rectangular ($\kappa L \gg 1$) | $\frac{16 E(V_0-E)}{V_0^2} e^{-2\kappa L}$ | $2\kappa L \gtrsim 4$ | $e^{-2\kappa L} \ll 1$ | $\Delta L = +0.1\text{ nm}$ drops $T$ by $\sim 5\text{–}10\times$ (STM contrast) |
| Above-barrier ($E > V_0$) | $\left[1 + \frac{V_0^2\sin^2(k_2 L)}{4E(E-V_0)}\right]^{-1}$ | $k_2 L = \frac{L}{\hbar}\sqrt{2m(E - V_0)}$ | $E > V_0$ | $T = 1$ Ramsauer–Townsend peaks at $k_2 L = n\pi$ |
| Smooth WKB barrier | $\exp\!\left(-2\int_{x_1}^{x_2}\kappa(x)\,dx\right)$ | $2\gamma \gg 1$ | $|\lambda'(x)| \ll 1$ away from $x_{1,2}$ | Ignores prefactor reflections; Airy needed near $E \approx V_0$ |
| Fowler–Nordheim triangular | $\exp\!\left(-\frac{4\sqrt{2m}\Phi_B^{3/2}}{3\hbar e\mathcal{E}}\right)$ | $\Phi_B^{3/2} / \mathcal{E}$ | High field; zero image rounding | Straight Fowler–Nordheim plot $\ln(I/\mathcal{E}^2)$ vs. $1/\mathcal{E}$ |

## 4. Worked Example: Rectangular Tunneling, Fowler–Nordheim WKB, and Ramsauer Resonance

Evaluate three benchmark electron ($m = m_e$) barrier calculations using CODATA constants:

1. **Sub-barrier rectangular transmission ($E = 1.50\text{ eV}$, $V_0 = 4.00\text{ eV}$, $L = 0.45\text{ nm}$):**
   With $V_0 - E = 2.50\text{ eV} = 4.00544 \times 10^{-19}\text{ J}$:
   $$\kappa = \frac{\sqrt{2(9.109384 \times 10^{-31})(4.00544 \times 10^{-19})}}{1.054572 \times 10^{-34}} = 8.1004 \times 10^{9}\text{ m}^{-1} = 8.1004\text{ nm}^{-1}.$$
   With $\kappa L = 3.6452$ and $2\kappa L = 7.2904$:
   $$T_{\text{thick}} = \frac{16(1.50)(2.50)}{4.00^2} e^{-7.2904} = 3.750(6.8206 \times 10^{-4}) = 2.558 \times 10^{-3},$$
   while the exact transfer-matrix formula gives $\sinh(3.6452) = 19.130$, so $T_{\text{exact}} = \left[1 + \frac{16}{15}(365.98)\right]^{-1} = 2.555 \times 10^{-3}$, agreeing to $0.12\%$.
2. **Triangular Fowler–Nordheim WKB exponent ($\Phi_B = 2.50\text{ eV}$, $\mathcal{E} = 4.00 \times 10^{9}\text{ V/m}$):**
   $$2\gamma_{\text{FN}} = \frac{4\sqrt{2 m_e}\,(2.50\,e)^{3/2}}{3\hbar e(4.00 \times 10^{9})} = 6.7504 \implies T_{\text{WKB}} \approx e^{-6.7504} = 1.170 \times 10^{-3}.$$
3. **Second Ramsauer–Townsend resonance above a barrier ($V_0 = 4.00\text{ eV}$, $L = 0.600\text{ nm}$, $n = 2$):**
   Setting $k_2 L = 2\pi$ ($k_2 = 2\pi / (0.600 \times 10^{-9}\text{ m}) = 1.0472 \times 10^{10}\text{ m}^{-1}$) gives the excess kinetic energy above the barrier top:
   $$E_{\text{res}, 2} - V_0 = \frac{\hbar^2 k_2^2}{2 m_e} = \frac{h^2}{2 m_e L^2} = 6.6941 \times 10^{-19}\text{ J} = 4.178\text{ eV},$$
   yielding perfect $T = 1$ transmission at incident energy $E_{\text{res}, 2} = 4.00 + 4.178 = 8.178\text{ eV}$.

## 5. Model Breakdown & Experimental Confounders

1. **Image-charge barrier rounding (Schottky–Nordheim effect):** An electron exiting a metallic electrode induces an attractive mirror charge $-\frac{e^2}{16\pi\varepsilon_0 x}$, rounding the sharp corner of the triangular barrier and lowering the effective peak by $\Delta\Phi = \sqrt{e^3\mathcal{E}/(4\pi\varepsilon_0)}$, which increases real field-emission currents by $10\text{–}100\times$ above bare Fowler–Nordheim estimates.
2. **Trap-assisted and phonon-assisted inelastic tunneling:** In ultra-thin gate oxides ($\text{SiO}_2$/$\text{HfO}_2$), localized oxygen vacancies act as intermediate stepping stones (resonant two-step tunneling) that drastically enhance leakage current and add temperature dependence absent from elastic 1D direct tunneling.
3. **Effective mass and band-edge mismatch inside insulators:** Evanescent decay inside a crystalline oxide is governed by the complex evanescent band structure ($m_{\text{ox}}^* \approx 0.4\text{–}0.6\,m_e$) rather than free-electron mass $m_e$, confounding single-point barrier height vs. thickness inversions unless multi-bias $I(V)$ spectroscopy is applied.
4. **Breakdown of WKB near barrier top and multi-dimensional tunneling:** Whenever $E \to V_{\max}$, turning points $x_1$ and $x_2$ coalesce and the simple WKB exponent $e^{-2\gamma}$ must be replaced by the Kemble/parabolic-barrier form $(1 + e^{2\gamma})^{-1}$ (correctly yielding $T = 1/2$ at the barrier peak rather than $1$).

*Scope boundary:* All barrier heights, oxide widths, and electric fields above are synthetic pedagogical models without semiconductor cleanroom fabrication, gate-oxide reliability qualification, or vacuum-electronics engineering claims.
