# Reactor Criticality II: Reflected Cores, Reflector Savings, and Two-Group Neutron Balance

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Reflector Physics and Spectral Coupling

Surrounding a multiplying core with a low-absorption, high-scattering non-multiplying **reflector** (such as heavy water, graphite, or beryllium) reduces boundary neutron leakage, flattens the core flux profile (lowering peak-to-average power ratio), and reduces the critical core size required for $k_{\text{eff}} = 1$. Instead of escaping immediately across a vacuum boundary, a large fraction of neutrons entering the reflector undergoes elastic scattering and diffuses back into the core.

In thermal-spectrum systems, reflectors introduce a second crucial physical effect invisible to one-speed theory: fast neutrons leaking across the core boundary slow down *inside the reflector* and diffuse back as thermal neutrons, creating a localized **thermal flux peak** near the core–reflector interface. Capturing both geometric savings and fast–thermal spectral coupling requires two-region interface matching and two-group neutron diffusion balance.

## 2. First-Principles Derivations

### 2.1 Reflector Albedo $\beta_R$ from Partial Currents

At the planar interface ($x = 0$) between a core and a non-multiplying reflector ($x \ge 0$, diffusion coefficient $D_r$, diffusion length $L_r = \sqrt{D_r / \Sigma_{a,r}}$), the reflector obeys the source-free diffusion equation $d^2\phi_r/dx^2 - \phi_r / L_r^2 = 0$. For a finite reflector of extrapolated thickness $\tilde{b} = b + d$ ($\phi_r(\tilde{b}) = 0$), the decaying reflector flux is:

$$\phi_r(x) = C\,\sinh\!\left(\frac{\tilde{b} - x}{L_r}\right), \qquad \left.\frac{d\phi_r}{dx}\right|_{x=0} = -\frac{C}{L_r}\cosh\!\left(\frac{\tilde{b}}{L_r}\right) = -\frac{\phi_r(0)}{L_r}\coth\!\left(\frac{\tilde{b}}{L_r}\right).$$

Define the **reflector albedo** $\beta_R$ (often denoted $\alpha_R$) as the ratio of returning partial current $J_-(0)$ to outgoing partial current $J_+(0)$ at the interface. Substituting Fick's-law partial currents $J_\pm = \frac{\phi_r}{4} \mp \frac{D_r}{2}\phi'_r$ yields:

$$\beta_R = \frac{J_-(0)}{J_+(0)} = \frac{\dfrac{\phi_r(0)}{4} + \dfrac{D_r}{2}\phi'_r(0)}{\dfrac{\phi_r(0)}{4} - \dfrac{D_r}{2}\phi'_r(0)} = \frac{1 - \dfrac{2 D_r}{L_r}\coth\!\left(\dfrac{\tilde{b}}{L_r}\right)}{1 + \dfrac{2 D_r}{L_r}\coth\!\left(\dfrac{\tilde{b}}{L_r}\right)}.$$

In the semi-infinite reflector limit ($\tilde{b} \gg L_r$, where $\coth(\tilde{b}/L_r) \to 1$ and $\phi_r(x) = C e^{-x/L_r}$), this simplifies cleanly to:

$$\beta_{R,\infty} = \frac{1 - 2 D_r / L_r}{1 + 2 D_r / L_r}.$$

Low-absorption moderators with $L_r \gg 2 D_r$ (heavy water, graphite, beryllium) achieve $\beta_{R,\infty} > 0.90$, whereas thin or strongly absorbing layers drive $\beta_R \to 0$ (vacuum limit).

### 2.2 Two-Region Core–Reflector Continuity Matching and Reflector Savings $\delta$

Consider a symmetric multiplying 1D slab core ($|x| \le a$, diffusion coefficient $D_c$, material buckling $B_m^2 > 0$) bounded on both sides by reflectors of extrapolated thickness $\tilde{b}$ ($a \le |x| \le a + \tilde{b}$). Inside the core, symmetry selects $\phi_c(x) = A\cos(B_m x)$; inside the right reflector, $\phi_r(x) = C\sinh\!\left(\frac{a + \tilde{b} - x}{L_r}\right)$.

Enforcing the two exact diffusion interface conditions at $x = a$—scalar flux continuity and net current continuity—yields a homogeneous $2 \times 2$ system in $(A, C)$:

$$\phi_c(a) = \phi_r(a) \quad \Longrightarrow \quad A\cos(B_m a) = C\sinh\!\left(\frac{\tilde{b}}{L_r}\right),$$
$$-D_c\,\phi'_c(a) = -D_r\,\phi'_r(a) \quad \Longrightarrow \quad D_c B_m A\sin(B_m a) = \frac{D_r}{L_r}\,C\cosh\!\left(\frac{\tilde{b}}{L_r}\right).$$

Dividing the second equation by the first eliminates the unknown amplitudes $A$ and $C$ (equivalently setting the interface matching determinant to zero), giving the exact **one-group reflected slab criticality equation**:

$$D_c B_m \tan(B_m a_{\text{refl}}) = \frac{D_r}{L_r}\coth\!\left(\frac{\tilde{b}}{L_r}\right).$$

Recall that an unreflected bare slab of the same composition requires extrapolated half-thickness $\tilde{a}_{\text{bare}} = \frac{\pi}{2 B_m}$. Defining **reflector savings** as $\delta \equiv \tilde{a}_{\text{bare}} - a_{\text{refl}}$ and substituting $B_m a_{\text{refl}} = \frac{\pi}{2} - B_m \delta$ converts $\tan(\frac{\pi}{2} - B_m \delta) = \cot(B_m \delta) = 1 / \tan(B_m \delta)$, yielding the exact closed-form savings identity:

$$\tan(B_m \delta) = \frac{D_c B_m L_r}{D_r}\tanh\!\left(\frac{\tilde{b}}{L_r}\right) \quad \Longrightarrow \quad \delta = \frac{1}{B_m}\arctan\!\left(\frac{D_c B_m L_r}{D_r}\tanh\!\left(\frac{\tilde{b}}{L_r}\right)\right).$$

Using $\arctan(1/y) = \frac{\pi}{2} - \arctan(y)$, this matches $\tilde{a}_{\text{bare}} - a_{\text{refl}} = \frac{\pi}{2 B_m} - \frac{1}{B_m}\arctan\!\left(\frac{D_r}{D_c B_m L_r \tanh(\tilde{b}/L_r)}\right)$ identically! In the small-savings regime ($B_m \delta \ll 1$), $\arctan(u) \approx u$ yields the famous engineering estimate $\delta \approx \frac{D_c}{D_r} L_r \tanh(\tilde{b}/L_r)$, which saturates within $1\%$ of $\frac{D_c}{D_r} L_r$ once reflector thickness reaches $\tilde{b} \approx 2.6\,L_r$.

### 2.3 Two-Group Coupled Diffusion Determinant and Criticality Equation

To capture fast slowing-down and thermal diffusion simultaneously, split the neutron spectrum into a **fast group** (group $1$: fission birth, fast fission $\nu\Sigma_{f1}$, removal $\Sigma_{R1} = \Sigma_{a1} + \Sigma_{1\to 2}$) and a **thermal group** (group $2$: downscattering source $\Sigma_{1\to 2}\phi_1$, thermal absorption $\Sigma_{a2}$, thermal fission $\nu\Sigma_{f2}$, zero upscattering). Steady-state coupled diffusion reads:

$$-D_1\nabla^2 \phi_1 + \Sigma_{R1}\phi_1 = \frac{1}{k_{\text{eff}}}\left(\nu\Sigma_{f1}\phi_1 + \nu\Sigma_{f2}\phi_2\right),$$
$$-D_2\nabla^2 \phi_2 + \Sigma_{a2}\phi_2 = \Sigma_{1\to 2}\phi_1.$$

For a bare homogeneous core where both groups share the fundamental Helmholtz mode $\nabla^2 \phi_g = -B_g^2 \phi_g$, the PDE system reduces to a homogeneous $2 \times 2$ matrix eigenvalue problem:

$$\begin{pmatrix} D_1 B_g^2 + \Sigma_{R1} - \dfrac{\nu\Sigma_{f1}}{k_{\text{eff}}} & -\dfrac{\nu\Sigma_{f2}}{k_{\text{eff}}} \\[10pt] -\Sigma_{1\to 2} & D_2 B_g^2 + \Sigma_{a2} \end{pmatrix} \begin{pmatrix} \phi_1 \\ \phi_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.$$

First, the second row directly fixes the bare-core **fast-to-thermal scalar flux ratio** without needing $k_{\text{eff}}$:

$$\frac{\phi_1}{\phi_2} = \frac{D_2 B_g^2 + \Sigma_{a2}}{\Sigma_{1\to 2}}.$$

Second, requiring a non-trivial flux vector forces the $2 \times 2$ determinant to vanish:

$$\left(D_1 B_g^2 + \Sigma_{R1} - \frac{\nu\Sigma_{f1}}{k_{\text{eff}}}\right)\,\left(D_2 B_g^2 + \Sigma_{a2}\right) - \frac{\Sigma_{1\to 2}\,\nu\Sigma_{f2}}{k_{\text{eff}}} = 0.$$

Solving linearly for $k_{\text{eff}}$ and introducing group diffusion areas $L_1^2 = D_1 / \Sigma_{R1}$ (slowing-down area $\approx \tau_{\text{th}}$) and $L_2^2 = D_2 / \Sigma_{a2}$ yields the exact **two-group criticality equation**:

$$k_{\text{eff}} = \frac{\nu\Sigma_{f1}/\Sigma_{R1}}{1 + L_1^2 B_g^2} + \frac{\left(\Sigma_{1\to 2}/\Sigma_{R1}\right)\,\left(\nu\Sigma_{f2}/\Sigma_{a2}\right)}{\left(1 + L_1^2 B_g^2\right)\,\left(1 + L_2^2 B_g^2\right)}.$$

This generalizes the six-factor formula cleanly: the first term is direct fast fission times $P_{\text{FNL}} = (1 + L_1^2 B_g^2)^{-1}$, and the second term multiplies resonance-escape proxy $p = \Sigma_{1\to 2}/\Sigma_{R1}$, thermal reproduction $\eta f = \nu\Sigma_{f2}/\Sigma_{a2}$, $P_{\text{FNL}}$, and $P_{\text{TNL}} = (1 + L_2^2 B_g^2)^{-1}$.

## 3. Quantitative Scaling & Regime Comparison

| Reflector / Spectral Regime | Governing Dimensionless Group | Behavior of Savings $\delta$ / Flux Shape | Validity & Design Implications |
| --- | --- | --- | --- |
| Thin reflector | $\tilde{b} / L_r \ll 1$ | $\tanh(\tilde{b}/L_r) \approx \tilde{b}/L_r$; $\delta$ grows linearly with $b$ | Minimal reactivity savings; high boundary leakage |
| Optimal practical reflector | $\tilde{b} / L_r \approx 2\text{–}3$ | $\tanh(2.5) = 0.987$; $\beta_R \approx \beta_{R,\infty}$ | Near-complete saturation; extra thickness adds mass/cost only |
| Large low-buckling core | $B_m L_r \ll 1$ | $\delta \approx \frac{D_c}{D_r} L_r \tanh(\tilde{b}/L_r)$ | Linear savings approximation holds; modest fractional mass saving |
| Compact high-buckling core | $B_m L_r \gtrsim 1$ | Exact $\arctan$ caps $\delta < \pi/(2 B_m)$ | Large fractional fuel savings; strong curvature/transport effects |
| Two-group reflected thermal core | $L_{2,r} \gg L_{2,c}$, $\Sigma_{a2,r} \ll \Sigma_{a2,c}$ | Fast leakage thermalizes in reflector $\implies$ peripheral $\phi_2$ peak | One-group theory misses peripheral power peaking completely |

## 4. Worked Example: Reflected Slab Savings and Two-Group $k_{\text{eff}}$

First, consider a synthetic one-group core slab ($D_c = 1.20\text{ cm}$, $B_m = 0.0400\text{ cm}^{-1}$) surrounded by a semi-infinite reflector ($D_r = 0.900\text{ cm}$, $L_r = 45.0\text{ cm}$):

1. **Reflector albedo:**
   $$\beta_R = \frac{1 - 2(0.900)/45.0}{1 + 2(0.900)/45.0} = \frac{1 - 0.0400}{1 + 0.0400} = 0.9231.$$
2. **Bare critical extrapolated half-thickness:** $\tilde{a}_{\text{bare}} = \frac{\pi}{2(0.0400)} = 39.27\text{ cm}$.
3. **Reflected critical core half-thickness and exact reflector savings:**
   $$\tan(B_m a_{\text{refl}}) = \frac{D_r}{D_c B_m L_r} = \frac{0.900}{1.20 \times 0.0400 \times 45.0} = \frac{0.900}{2.160} = 0.4167.$$
   Hence $B_m a_{\text{refl}} = \arctan(0.4167) = 0.3948\text{ rad}$, giving $a_{\text{refl}} = 0.3948 / 0.0400 = 9.870\text{ cm}$ and reflector savings $\delta = 39.27 - 9.87 = 29.40\text{ cm}$ (verified directly via $\delta = \frac{1}{0.0400}\arctan(2.160/0.900) = 25 \times 1.1760 = 29.40\text{ cm}$).

Second, evaluate a synthetic bare two-group lattice with $B_g^2 = 2.50 \times 10^{-3}\text{ cm}^{-2}$, $D_1 = 1.40\text{ cm}$, $\Sigma_{R1} = 0.0300\text{ cm}^{-1}$, $\Sigma_{1\to 2} = 0.0250\text{ cm}^{-1}$, $\nu\Sigma_{f1} = 0.00600\text{ cm}^{-1}$, $D_2 = 0.360\text{ cm}$, $\Sigma_{a2} = 0.0900\text{ cm}^{-1}$, and $\nu\Sigma_{f2} = 0.1350\text{ cm}^{-1}$:
- Group diffusion areas: $L_1^2 = 1.40 / 0.0300 = 46.67\text{ cm}^2$, $L_2^2 = 0.360 / 0.0900 = 4.00\text{ cm}^2$.
- Non-leakage probabilities: $P_{\text{FNL}} = 1 / (1 + 46.67 \times 2.50 \times 10^{-3}) = 0.8955$, $P_{\text{TNL}} = 1 / (1 + 4.00 \times 2.50 \times 10^{-3}) = 0.9901$.
- Fast contribution: $(0.00600 / 0.0300) \times 0.8955 = 0.1791$.
- Thermal contribution: $(0.0250 / 0.0300) \times (0.1350 / 0.0900) \times 0.8955 \times 0.9901 = 0.8333 \times 1.500 \times 0.8866 = 1.1083$.
- Total $k_{\text{eff}} = 0.1791 + 1.1083 = 1.2874$, with bare flux ratio $\phi_1 / \phi_2 = (0.0900 + 0.360 \times 2.50 \times 10^{-3}) / 0.0250 = 3.636$.

## 5. Model Breakdown & Engineering Confounders

- **Two-group reflected interface modes:** In a reflected two-group core, fast and thermal fluxes no longer share a single buckling; the coupled $2 \times 2$ spatial operator produces two core eigenvalues ($\mu^2 > 0$ oscillatory fundamental and $-\nu^2 < 0$ boundary transient) whose superposition generates the thermal flux peak right inside the reflector and periphery.
- **Discontinuity factors and transport boundary layers:** Strong cross-section jumps between fuel assemblies and heavy-water or steel baffles violate Fick's law across the interface; modern nodal diffusion codes introduce assembly discontinuity factors (ADFs) calibrated against fine-mesh transport.
- **Thermal upscattering and spectral mismatch:** Neglecting group $2 \to 1$ upscattering fails in hot graphite or molten-salt cores where thermal energies extend into the low-eV plutonium resonance region, requiring $4\text{–}8$ thermal groups.
- **Reflector gamma heating and photoneutrons:** Heavy reflectors absorb core gamma rays (requiring dedicated cooling), and in $\text{D}_2\text{O}$ or $\text{Be}$ reflectors high-energy fission-product gammas generate delayed photoneutrons that lengthen shutdown kinetics.

All parameters above are synthetic models; core loading and licensing calculations remain strictly outside scope.
