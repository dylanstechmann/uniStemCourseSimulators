# Case Analysis: Black-Box Identifiability, Parasitic Degeneracy, and Orthogonal Probing

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Non-Uniqueness in Single-Measurement Circuit Inference

A single scalar measurement at a two-terminal port cannot uniquely identify multi-parameter internal topologies:
1. **DC Thévenin Degeneracy:** Measuring only $V_L = 10.0\text{ V}$ across one known load $R_L = 50.0\ \Omega$ constrains $V_{\text{th}} = 10.0\,(1 + R_{\text{th}}/50.0)$ along a line in $(V_{\text{th}}, R_{\text{th}})$ space—infinitely many source pairs produce the identical $V_L$! Breaking this degeneracy requires at least *two* distinct load values (e.g., $R_{L,1}$ and $R_{L,2}$ or open-circuit and loaded readings).
2. **Series $RLC$ Single-Frequency Degeneracy:** Measuring impedance magnitude $|Z(\omega_1)|$ and phase $\theta(\omega_1)$ at one frequency $\omega_1$ yields $R = |Z|\cos\theta$ and net reactance $X(\omega_1) = \omega_1 L - \frac{1}{\omega_1 C}$, leaving $(L, C)$ degenerate along a hyperbola! Sweeping to a second distinct frequency $\omega_2 \neq \omega_1$ gives two linear equations in $(L, 1/C)$ with determinant $\frac{\omega_1}{\omega_2} - \frac{\omega_2}{\omega_1} \neq 0$, uniquely identifying $L$ and $C$.
3. **Op-Amp Finite-Gain vs. Resistor-Ratio Degeneracy:** A slight drop in closed-loop gain $|A_{\text{cl}}|$ below ideal $R_f / R_1$ could come from either finite $A_{\text{ol}}$ or resistor tolerance drift $\\Delta R_f / R_f$; varying the external feedback ratio $\beta$ separates $A_{\text{ol}}$-dependent roll-off from fixed resistor-ratio error.

## 2. Worked Example: Breaking $(L, C)$ Reactance Degeneracy

Two candidate black-box series networks (`M1`: $R = 30.0\ \Omega$, $L = 40.0\text{ mH}$, $C = 50.0\ \\mu\text{F}$; `M2`: $R = 30.0\ \Omega$, $L = 20.0\text{ mH}$, $C = \infty$? Wait—let's make `M2` have finite $C$! Suppose at $\omega_1 = 1000\text{ rad/s}$, `M1` has $X_1 = 40.0 - 20.0 = +20.0\ \Omega$. For `M2`, pick $L = 60.0\text{ mH}$ and $C = 25.0\ \\mu\text{F}$, so at $\omega_1 = 1000\text{ rad/s}$, $X_1 = 60.0 - 40.0 = +20.0\ \Omega$!).

1. **Degeneracy at $\omega_1 = 1000\text{ rad/s}$:** Both `M1` and `M2` exhibit identical impedance $Z(j1000) = 30.0 + j20.0\ \Omega$ ($|Z| = 36.056\ \Omega$, $\theta = 0.5880\text{ rad}$), so no single-frequency AC measurement at $1000\text{ rad/s}$ can distinguish them.
2. **Orthogonal probe at $\omega_2 = 2000\text{ rad/s}$:**
   - For `M1`: $X_{M1}(2000) = 2000(0.0400) - 1/(2000\times 50.0\times 10^{-6}) = 80.0 - 10.0 = +70.0\ \Omega$ ($|Z_{M1}| = \sqrt{30^2 + 70^2} = 76.158\ \Omega$).
   - For `M2`: $X_{M2}(2000) = 2000(0.0600) - 1/(2000\times 25.0\times 10^{-6}) = 120.0 - 20.0 = +100.0\ \Omega$ ($|Z_{M2}| = \sqrt{30^2 + 100^2} = 104.403\ \Omega$).
   A single multi-frequency probe breaks the degeneracy by $28.25\ \Omega$ in impedance magnitude!

## 3. Model Assumptions and Scope Boundaries

Linear identifiability analysis assumes time-invariant, bias-independent parameters and noise-free synthetic port observations. Mathematical identifiability of a lumped equivalent never proves physical internal topology (e.g., $\\Delta$ vs. Y, or parasitic distributed capacitance) without independent physical teardown or broadband spectroscopy, and establishes no compliance or safety certification.
