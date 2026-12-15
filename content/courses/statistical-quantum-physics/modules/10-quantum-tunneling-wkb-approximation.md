# Quantum Tunneling, Rectangular Barrier Transmission, and WKB Approximation

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Classically Forbidden Penetration and Rectangular Barrier Transmission

When a particle of energy $0 < E < V_0$ encounters a finite rectangular potential barrier of height $V_0$ and width $L$ ($0 \le x \le L$), classical mechanics predicts zero transmission ($T = 0$). Quantum mechanics instead permits real exponential evanescent waves $C e^{-\kappa x} + D e^{\kappa x}$ inside $0 < x < L$, where the decay constant is:

$$\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}.$$

Enforcing continuity of $\psi$ and $d\psi/dx$ at $x = 0$ and $x = L$ yields the exact **rectangular barrier transmission probability** ($T + R = 1$):

$$T(E) = \left[1 + \frac{V_0^2 \sinh^2(\kappa L)}{4 E (V_0 - E)}\right]^{-1}.$$

In the **thick-barrier (opaque) limit** ($\kappa L \gg 1$), $\sinh(\kappa L) \approx \frac{1}{2}e^{\kappa L}$, reducing $T(E)$ to the factorized prefactor-exponential form:

$$T_{\text{thick}}(E) \approx \frac{16 E (V_0 - E)}{V_0^2} e^{-2 \kappa L}.$$

Notice the extreme exponential sensitivity: doubling barrier width $L$ squares the exponential suppression, explaining scanning-tunneling-microscope (STM) sub-angstrom height sensitivity and gate-oxide leakage limits in nanoscale electronics.

## 2. Resonant Transmission Above the Barrier ($E > V_0$)

For $E > V_0$, the interior wavenumber $k_2 = \sqrt{2m(E - V_0)}/\hbar$ is real, replacing $\sinh(\kappa L)$ with $i\sin(k_2 L)$:

$$T(E > V_0) = \left[1 + \frac{V_0^2 \sin^2(k_2 L)}{4 E (E - V_0)}\right]^{-1}.$$

Except at discrete **Ramsauer-Townsend transmission resonances** where $k_2 L = n\pi$ ($n = 1, 2, \dots$), giving $T = 1$, a quantum particle with $E > V_0$ still suffers partial reflection ($R = 1 - T > 0$) due to impedance mismatch at the potential steps.

## 3. WKB Semiclassical Approximation for Smooth Barriers

For arbitrary smooth potentials $V(x)$ varying slowly over a local de Broglie wavelength, the **Wentzel-Kramers-Brillouin (WKB)** ansatz $\psi(x) = A(x) e^{\pm i S(x)/\hbar}$ yields the leading exponential transmission factor between classical turning points $x_1$ and $x_2$ (where $V(x_{1,2}) = E$):

$$T_{\text{WKB}}(E) \approx \exp\!\left(-2 \int_{x_1}^{x_2} \kappa(x)\,dx\right), \qquad \kappa(x) = \frac{\sqrt{2m\left(V(x) - E\right)}}{\hbar}.$$

For a triangular field-emission barrier $V(x) = V_0 - e \mathcal{E} x$ ($x \ge 0$, turning point $x_2 = (V_0 - E)/(e\mathcal{E})$) with barrier height $\Phi_B = V_0 - E$, integrating $\int_0^{x_2} \sqrt{2m(\Phi_B - e\mathcal{E} x)}\,dx$ gives the **Fowler-Nordheim tunneling exponent**:

$$2 \int_0^{x_2} \kappa(x)\,dx = \frac{4 \sqrt{2m}\,\Phi_B^{3/2}}{3 \hbar e \mathcal{E}}.$$

## 4. Worked Example: Thick Rectangular Barrier vs. Fowler-Nordheim WKB Exponent

Consider an electron ($m = m_e$) with kinetic energy $E = 1.50\text{ eV}$ incident on a rectangular barrier of height $V_0 = 4.00\text{ eV}$ and width $L = 0.45\text{ nm}$:

1. **Barrier height deficit and decay constant $\kappa$:**
   $$V_0 - E = 2.50\text{ eV} = 4.00544 \times 10^{-19}\text{ J},$$
   $$\kappa = \frac{\sqrt{2(9.10938 \times 10^{-31})(4.00544 \times 10^{-19})}}{1.054572 \times 10^{-34}} = 8.1003 \times 10^{9}\text{ m}^{-1} = 8.1003\text{ nm}^{-1}.$$
2. **Thick-barrier and exact transmission ($2\kappa L = 2 \times 8.1003 \times 0.45 = 7.2903$):**
   $$T_{\text{thick}} = \frac{16(1.50)(2.50)}{4.00^2} e^{-7.2903} = 3.750 \times 6.8213 \times 10^{-4} = 2.558 \times 10^{-3}.$$
   Evaluating the exact formula gives $\sinh(3.6451) = 19.124$, so $T_{\text{exact}} = [1 + \frac{16}{15}(365.73)]^{-1} = 2.557 \times 10^{-3}$, agreeing to $0.05\%$.
3. **Triangular WKB exponent at $\Phi_B = 2.50\text{ eV}$ and electric field $\mathcal{E} = 4.00 \times 10^9\text{ V/m}$:**
   $$2\gamma = \frac{4\sqrt{2(9.10938 \times 10^{-31})}\,(4.00544 \times 10^{-19})^{3/2}}{3(1.054572 \times 10^{-34})(1.602177 \times 10^{-19})(4.00 \times 10^9)} = 6.750, \qquad T_{\text{WKB}} \approx e^{-6.750} = 1.17 \times 10^{-3}.$$

## 5. Model Assumptions and Scope Boundaries

Static 1D tunneling expressions assume time-independent elastic tunneling without inelastic phonon scattering, image-charge barrier rounding, or space-charge screening. Standard WKB breaks down right near classical turning points where $\lambda(x) \to \infty$ (requiring Airy connection formulas) and omits prefactor reflections near $E \approx V_0$. All barrier widths and fields above are synthetic pedagogical models without semiconductor fabrication or vacuum-electronics design claims.
