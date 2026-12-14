# Classical Ideal Gas, Maxwell-Boltzmann Speeds, and Equipartition Limits

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Phase-Space Partition Function and the Maxwell-Boltzmann Distribution

For a classical monatomic particle of mass $m$ confined to a 3D box of volume $V$ in canonical equilibrium at temperature $T$, the translational Hamiltonian is $H = (p_x^2 + p_y^2 + p_z^2)/(2m)$. Integrating the Boltzmann factor over continuous phase space in units of $h^3$ gives the single-particle translational partition function:

$$z_{\text{tr}} = \frac{1}{h^3} \int_V d^3r \int_{\mathbb{R}^3} d^3p \, \exp\!\left(-\frac{p^2}{2 m k_B T}\right) = \frac{V}{\lambda_{\text{th}}^3}, \qquad \lambda_{\text{th}} \equiv \frac{h}{\sqrt{2\pi m k_B T}},$$

where $\lambda_{\text{th}}$ is the **thermal de Broglie wavelength**. Integrating out spatial coordinates and converting Cartesian momentum $d^3p = 4\pi p^2 dp$ to scalar speed $v = p/m$ yields the **Maxwell-Boltzmann speed probability density**:

$$f(v) = 4\pi \left(\frac{m}{2\pi k_B T}\right)^{3/2} v^2 \exp\!\left(-\frac{m v^2}{2 k_B T}\right), \qquad \int_0^\infty f(v)\,dv = 1.$$

Because $f(v)$ rises quadratically at low speeds ($v^2$ phase-space shell factor) and decays as a Gaussian at high speeds, it is skewed toward higher speeds, producing three distinct characteristic speeds:

$$v_{\text{mp}} = \sqrt{\frac{2 k_B T}{m}}, \qquad \langle v \rangle = \sqrt{\frac{8 k_B T}{\pi m}} \approx 1.1284\,v_{\text{mp}}, \qquad v_{\text{rms}} = \sqrt{\frac{3 k_B T}{m}} \approx 1.2247\,v_{\text{mp}}.$$

## 2. Classical Equipartition Theorem and Internal Degrees of Freedom

The **equipartition theorem** states that in the classical limit ($k_B T$ much larger than quantum level spacings), every independent quadratic degree of freedom entering the Hamiltonian as $\alpha_j q_j^2$ contributes $\frac{1}{2} k_B T$ to the average energy per particle and $\frac{1}{2} R$ to the molar heat capacity $C_{V,m}$.

For a rigid diatomic molecule with 3 translational and 2 rotational quadratic coordinates ($f = 5$), classical equipartition predicts $U_m = \frac{5}{2} R T$ and $C_{V,m} = \frac{5}{2} R$. Including harmonic bond vibration adds 2 quadratic terms (kinetic $\frac{1}{2}\mu \dot{x}^2$ and potential $\frac{1}{2} k x^2$), raising the classical high-temperature limit to $f = 7$ and $C_{V,m} = \frac{7}{2} R$.

## 3. Quantum Freezing-Out of Rotational and Vibrational Modes

Equipartition fails whenever $k_B T$ becomes comparable to or smaller than the discrete quantum energy spacing. Defining characteristic temperatures:
- **Rotational temperature:** $\Theta_{\text{rot}} = \frac{\hbar^2}{2 I k_B}$, where $I$ is the molecular moment of inertia. For heteronuclear or high-$T$ homonuclear diatomics at $T \gg \Theta_{\text{rot}}$, $C_{V,\text{rot}} \to R$; for $T \ll \Theta_{\text{rot}}$, rotational excitations freeze out exponentially.
- **Vibrational temperature:** $\Theta_{\text{vib}} = \frac{\hbar \omega}{k_B}$. Using the harmonic oscillator canonical partition function $z_{\text{vib}} = \frac{e^{-\Theta_{\text{vib}}/(2T)}}{1 - e^{-\Theta_{\text{vib}}/T}}$, the exact quantum vibrational molar heat capacity is:

$$C_{V,\text{vib}} = R \left(\frac{\Theta_{\text{vib}}}{T}\right)^2 \frac{e^{\Theta_{\text{vib}}/T}}{\left(e^{\Theta_{\text{vib}}/T} - 1\right)^2}.$$

As $T / \Theta_{\text{vib}} \to \infty$, $C_{V,\text{vib}} \to R$ (recovering equipartition); as $T / \Theta_{\text{vib}} \to 0$, $C_{V,\text{vib}} \to 0$ exponentially, resolving the 19th-century mystery of why room-temperature diatomic gases exhibit $C_{V,m} \approx \frac{5}{2} R$ rather than $\frac{7}{2} R$.

## 4. Worked Example: Molecular Speeds and Vibrational Heat Capacity

Consider a synthetic diatomic gas of molecular mass $m = 4.6517 \times 10^{-26}\text{ kg}$ (comparable to $28.01\text{ g/mol}$) with vibrational temperature $\Theta_{\text{vib}} = 3000\text{ K}$ and rotational temperature $\Theta_{\text{rot}} = 2.88\text{ K}$, held at $T = 600\text{ K}$:

1. **Characteristic speeds:**
   $$v_{\text{mp}} = \sqrt{\frac{2 \times 1.380649 \times 10^{-23} \times 600}{4.6517 \times 10^{-26}}} = \sqrt{3.5618 \times 10^5} = 596.8\text{ m/s},$$
   $$\langle v \rangle = 1.12838 \times 596.8 = 673.4\text{ m/s}, \qquad v_{\text{rms}} = \sqrt{\frac{3}{2}}\,v_{\text{mp}} = 730.9\text{ m/s}.$$
2. **Vibrational contribution at $T = 600\text{ K}$ ($u = \Theta_{\text{vib}}/T = 5.00$):**
   $$C_{V,\text{vib}} = 8.31446 \times (5.00)^2 \frac{e^{5.00}}{(e^{5.00} - 1)^2} = 8.31446 \times 25.0 \times \frac{148.413}{147.413^2} = 1.4197\text{ J/(mol}\cdot\text{K)}.$$
   Since $T = 600\text{ K} \gg \Theta_{\text{rot}}$, translation and rotation contribute $\frac{5}{2} R = 20.786\text{ J/(mol}\cdot\text{K)}$, giving total $C_{V,m} = 22.206\text{ J/(mol}\cdot\text{K)}$.

## 5. Model Assumptions and Scope Boundaries

The Maxwell-Boltzmann distribution assumes dilute non-interacting gases ($n\lambda_{\text{th}}^3 \ll 1$), non-relativistic particle speeds ($v \ll c$), and negligible anharmonic vibrational coupling or centrifugal stretching at elevated temperatures. Homonuclear diatomics at ultra-low temperatures additionally require nuclear spin-statistics symmetry (ortho/para hydrogen) beyond the simple rigid-rotor sum. All molecular constants here serve synthetic theoretical instruction rather than chemical engineering process design.
