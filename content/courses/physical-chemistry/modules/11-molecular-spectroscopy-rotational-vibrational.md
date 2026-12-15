# Molecular Spectroscopy: Rotational, Anharmonic Vibrational, and Franck–Condon Transitions

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Pure Rotational (Microwave) Spectroscopy and Centrifugal Distortion

Electric-dipole absorption of radiation requires a nonzero **transition dipole moment** $\boldsymbol{\mu}_{fi} = \langle \psi_f | \hat{\boldsymbol{\mu}} | \psi_i \rangle$. For pure rotation, the **gross selection rule** demands a permanent electric dipole moment ($\mu_{\text{perm}} \neq 0$, excluding homonuclear $\text{N}_2, \text{O}_2$ and symmetric $\text{CO}_2, \text{CH}_4$), and the **specific selection rule** restricts transitions to $\Delta J = \pm 1$. Including first-order **centrifugal distortion** $D_J$ as high-$J$ molecules stretch:

$$F(J) = B J(J+1) - D_J J^2(J+1)^2, \qquad \tilde{\nu}_{J \to J+1} = 2 B (J+1) - 4 D_J (J+1)^3 \quad [\text{cm}^{-1}].$$

Thus rigid-rotor lines are spaced by $2B$, enabling direct determination of reduced-mass-dependent bond lengths $r_e = \sqrt{h / (8\pi^2 c \mu B)}$.

## 2. Anharmonic Vibrational Spectroscopy and Vibration–Rotation Bands

Infrared vibrational absorption requires a change in dipole moment during the normal mode ($(\partial\mu/\partial Q)_0 \neq 0$). Real chemical bonds dissociate at large stretch rather than rising parabolically, following the **Morse potential** $V(x) = D_e(1 - e^{-a x})^2$. Solving the Morse Schrödinger equation introduces anharmonicity constant $x_e$:

$$G(v) = \tilde{\nu}_e\left(v + \frac{1}{2}\right) - \tilde{\nu}_e x_e\left(v + \frac{1}{2}\right)^2 \quad [\text{cm}^{-1}].$$

Anharmonicity relaxes $\Delta v = \pm 1$ to permit weak **overtone** transitions ($v = 0 \to 2, 3, \dots$):
- **Fundamental ($0 \to 1$):** $\tilde{\nu}_{0\to 1} = G(1) - G(0) = \tilde{\nu}_e - 2\tilde{\nu}_e x_e$.
- **First overtone ($0 \to 2$):** $\tilde{\nu}_{0\to 2} = G(2) - G(0) = 2\tilde{\nu}_e - 6\tilde{\nu}_e x_e$.

By **Birge–Sponer extrapolation**, consecutive spacings $\Delta G_{v+1/2} = \tilde{\nu}_e - 2\tilde{\nu}_e x_e(v + 1)$ decrease linearly and vanish at $v_{\max} + 1 = 1/(2 x_e)$, giving equilibrium dissociation depth $D_e \approx \tilde{\nu}_e^2 / (4\tilde{\nu}_e x_e)$ and ground-state dissociation energy $D_0 = D_e - G(0)$. In gas-phase IR spectra of linear molecules ($\Delta v = +1, \Delta J = \pm 1$), lines form the **P-branch** ($\Delta J = -1$, below band origin $\tilde{\nu}_0$) and **R-branch** ($\Delta J = +1$, above $\tilde{\nu}_0$), separated by a $4B$ gap when $\Delta J = 0$ is forbidden.

## 3. Electronic Transitions and the Franck–Condon Principle

Electronic transitions occur on femtosecond timescales, far faster than nuclear motion. Under the **Franck–Condon principle**, transitions appear vertical on a potential-energy diagram, with vibronic intensity proportional to the squared vibrational overlap integral $|\langle v' | v'' \rangle|^2$. Stokes fluorescence shifts toward lower wavenumbers than absorption due to rapid vibrational relaxation in the excited electronic state.

## 4. Worked Example: Morse Parameters and Birge–Sponer Dissociation

Suppose a synthetic diatomic shows its IR fundamental at $\tilde{\nu}_{0\to 1} = 2140.0\text{ cm}^{-1}$ and first overtone at $\tilde{\nu}_{0\to 2} = 4252.0\text{ cm}^{-1}$:

1. **Extract anharmonicity $\tilde{\nu}_e x_e$ and harmonic $\tilde{\nu}_e$:**
   $$2\tilde{\nu}_{0\to 1} - \tilde{\nu}_{0\to 2} = 2(\tilde{\nu}_e - 2\tilde{\nu}_e x_e) - (2\tilde{\nu}_e - 6\tilde{\nu}_e x_e) = 2\tilde{\nu}_e x_e = 4280.0 - 4252.0 = 28.0\text{ cm}^{-1},$$
   giving $\tilde{\nu}_e x_e = 14.0\text{ cm}^{-1}$ and $\tilde{\nu}_e = 2140.0 + 2(14.0) = 2168.0\text{ cm}^{-1}$.
2. **Zero-point energy and Morse dissociation energy:**
   $$G(0) = \frac{2168.0}{2} - \frac{14.0}{4} = 1080.5\text{ cm}^{-1}, \qquad D_e = \frac{(2168.0)^2}{4(14.0)} = 83{,}932.6\text{ cm}^{-1},$$
   $$D_0 = D_e - G(0) = 82{,}852.1\text{ cm}^{-1} = 991.1\text{ kJ/mol}.$$

## 5. Model Assumptions and Scope Boundaries

The Morse two-parameter polynomial truncates higher cubic/quartic Dunham corrections ($\tilde{\nu}_e y_e$) and neglects rovibrational $\alpha_e$ coupling between $B_v$ and vibrational state $v$. No analytical instrument operating procedures or clinical diagnostics are represented.
