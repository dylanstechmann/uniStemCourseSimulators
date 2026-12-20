# Transient Conduction: Lumped Capacitance, Spatial Eigenmodes, and Semi-Infinite Media

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational heat-treatment certification or biological tissue-burn prediction claims.

## 1. Time-Scale Regimes in Unsteady Heat Conduction

When a solid at uniform initial temperature $T_i$ suddenly encounters a changed ambient temperature $T_\infty$ or boundary heat flux $q''_0$, thermal energy diffuses inward over a characteristic diffusion time $L^2 / \alpha$ while boundary convection exchanges energy over a convective time $\rho L c_p / h$. The ratio of these two timescales defines the **Biot number** $Bi = h L_c / k$, while dimensionless elapsed time defines the **Fourier number** $Fo = \alpha t / L^2$.

Transient conduction splits cleanly into three analytical regimes governed by $(Bi, Fo)$: (1) **lumped capacitance** ($Bi < 0.1$), where internal gradients vanish and a single ODE suffices; (2) **one-term Heisler spatial eigenmodes** ($Bi \ge 0.1$, $Fo > 0.2$), where initial boundary transients have decayed into the slowest fundamental Sturm–Liouville mode; and (3) **semi-infinite similarity diffusion** ($Fo \ll 0.05$), where the thermal penetration front $\delta_{\text{th}} \sim \sqrt{4\alpha t}$ has not yet sensed the opposite boundary.

## 2. First-Principles Derivation

### 2.1 Biot Number Criterion ($Bi < 0.1$) and Lumped-Capacitance ODE

Consider steady-like heat transfer across a solid of characteristic length $L_c = V / A_s$ exchanging heat convectively with fluid at $T_\infty$. Equating internal conductive flux across thickness $L_c$ to external convective flux yields:

$$\frac{T_{\text{center}} - T_s}{T_s - T_\infty} \sim \frac{L_c / k}{1 / h} = \frac{h L_c}{k} \equiv Bi.$$

Whenever $Bi < 0.1$, internal spatial temperature differences stay below roughly $5\%$ of the overall solid-to-fluid temperature difference $(T - T_\infty)$, justifying the uniform-temperature approximation $T(\mathbf{x}, t) \approx T(t)$. Applying First-Law energy conservation to the entire body volume $V$ with no internal generation yields:

$$\rho V c_p \frac{dT}{dt} = -h A_s (T - T_\infty).$$

Defining excess temperature $\theta(t) = T(t) - T_\infty$, separating variables, and integrating from $\theta(0) = \theta_i = T_i - T_\infty$ gives exponential relaxation governed by thermal time constant $\tau_t$:

$$\int_{\theta_i}^{\theta(t)} \frac{d\theta}{\theta} = -\frac{h A_s}{\rho V c_p}\int_0^t dt' \implies \frac{T(t) - T_\infty}{T_i - T_\infty} = \exp\left(-\frac{t}{\tau_t}\right) = \exp(-Bi\,Fo_c),$$

where $\tau_t = \frac{\rho V c_p}{h A_s} = R_{\text{conv}} C_{\text{th}}$ and $Fo_c = \alpha t / L_c^2$. Note the crucial physical distinction between $Bi = h L_c / k_{\text{solid}}$ (using solid conductivity) and Nusselt number $Nu = h L / k_{\text{fluid}}$ (using fluid conductivity).

### 2.2 Sturm–Liouville Separation of Variables and One-Term Heisler Proof ($Fo > 0.2$)

When $Bi \ge 0.1$, spatial gradients cannot be neglected. Consider a symmetric plane wall of half-thickness $L$ ($-L \le x \le L$) initially at $T_i$, suddenly exposed to convective cooling $(h, T_\infty)$ at $x = \pm L$. Introducing dimensionless coordinates $x^* = x / L$, $Fo = \alpha t / L^2$, and $\theta^*(x^*, Fo) = (T - T_\infty)/(T_i - T_\infty)$ converts the 1D heat PDE and boundary conditions into:

$$\frac{\partial \theta^*}{\partial Fo} = \frac{\partial^2 \theta^*}{\partial x^{*2}}, \qquad \theta^*(x^*, 0) = 1, \qquad \left.\frac{\partial \theta^*}{\partial x^*}\right|_{x^*=0} = 0, \qquad -\left.\frac{\partial \theta^*}{\partial x^*}\right|_{x^*=1} = Bi\,\theta^*(1, Fo),$$

where $Bi = h L / k$. Seeking separable eigenmodes $\theta^*(x^*, Fo) = X(x^*)\,\Gamma(Fo)$ yields:

$$\frac{1}{\Gamma}\frac{d\Gamma}{dFo} = \frac{1}{X}\frac{d^2 X}{dx^{*2}} = -\zeta^2,$$

where $-\zeta^2 < 0$ is required for decaying physical solutions. Integrating $\Gamma' = -\zeta^2 \Gamma$ gives $\Gamma(Fo) = e^{-\zeta^2 Fo}$, while $X'' + \zeta^2 X = 0$ with symmetry $X'(0) = 0$ eliminates the sine branch, leaving $X_n(x^*) = \cos(\zeta_n x^*)$. Enforcing the convective Robin condition at $x^* = 1$ gives the transcendental **Sturm–Liouville eigenvalue equation**:

$$\zeta_n \sin(\zeta_n) = Bi \cos(\zeta_n) \implies \zeta_n \tan(\zeta_n) = Bi \qquad (n = 1, 2, 3, \dots).$$

Because the Sturm–Liouville operator is self-adjoint under these homogeneous boundary conditions, eigenfunctions for distinct roots satisfy exact orthogonality $\int_0^1 \cos(\zeta_m x^*)\cos(\zeta_n x^*)\,dx^* = 0$ ($m \neq n$). Superposing all modes $\theta^*(x^*, Fo) = \sum_{n=1}^\infty C_n \exp(-\zeta_n^2 Fo)\cos(\zeta_n x^*)$ and projecting the uniform initial condition $\theta^*(x^*, 0) = 1$ onto $\cos(\zeta_n x^*)$ determines each Fourier coefficient explicitly:

$$C_n = \frac{\int_0^1 \cos(\zeta_n x^*)\,dx^*}{\int_0^1 \cos^2(\zeta_n x^*)\,dx^*} = \frac{\sin(\zeta_n) / \zeta_n}{\frac{1}{2} + \frac{\sin(2\zeta_n)}{4\zeta_n}} = \frac{4\sin(\zeta_n)}{2\zeta_n + \sin(2\zeta_n)}.$$

Every root $\zeta_n$ sits strictly inside $((n - 1)\pi,\, (n - \frac{1}{2})\pi)$, so $0 < \zeta_1 < \frac{\pi}{2}$ whereas $\zeta_2 > \pi$. Consequently, $\zeta_2^2 - \zeta_1^2 > \frac{3\pi^2}{4} \approx 7.40$, and the ratio of mode 2 to mode 1 decays exponentially as $\left|\frac{C_2}{C_1}\right|\exp\left(-(\zeta_2^2 - \zeta_1^2)Fo\right)$. Once **$Fo > 0.2$**, higher harmonics contribute less than $2\%$, validating the **one-term Heisler eigenmode approximation**:

$$\theta^*(x^*, Fo) \approx C_1 \exp(-\zeta_1^2 Fo)\,f_1(\zeta_1 x^*),$$

with $f_1 = \cos(\zeta_1 x/L)$ for a plane wall, $J_0(\zeta_1 r/r_o)$ for an infinite cylinder ($\zeta_1 J_1(\zeta_1)/J_0(\zeta_1) = Bi$), and $\frac{\sin(\zeta_1 r/r_o)}{\zeta_1 r/r_o}$ for a sphere ($1 - \zeta_1 \cot \zeta_1 = Bi$). As a consistency check, in the small-$Bi$ limit $\zeta_1 \tan \zeta_1 \approx \zeta_1^2 = Bi$, so $C_1 \to 1$, $\cos(\zeta_1 x^*) \to 1$, and $\theta^* \to \exp(-Bi\,Fo)$, recovering lumped capacitance identically.

### 2.3 Boltzmann Similarity Proof for Semi-Infinite Solids and Contact Effusivity

At early times ($Fo \ll 0.05$), no geometric length scale $L$ influences the boundary layer; only $x$ and $\sqrt{\alpha t}$ enter. Defining the dimensionless **Boltzmann similarity variable** $\eta = \frac{x}{2\sqrt{\alpha t}}$ and normalized temperature $\Theta(\eta) = \frac{T(x,t) - T_i}{T_s - T_i}$ (for a step jump to constant surface temperature $T_s$ at $x = 0$), applying the chain rule gives:

$$\frac{\partial \Theta}{\partial t} = \frac{d\Theta}{d\eta}\left(-\frac{\eta}{2t}\right), \qquad \frac{\partial^2 \Theta}{\partial x^2} = \frac{d^2\Theta}{d\eta^2}\left(\frac{1}{4\alpha t}\right).$$

Substituting into $\partial \Theta / \partial t = \alpha\,\partial^2 \Theta / \partial x^2$ cancels $t$ and $\alpha$ completely, collapsing the PDE into an integrable second-order ODE:

$$\frac{d^2\Theta}{d\eta^2} + 2\eta\frac{d\Theta}{d\eta} = 0 \implies \frac{d}{d\eta}\left(\ln \frac{d\Theta}{d\eta}\right) = -2\eta \implies \frac{d\Theta}{d\eta} = A e^{-\eta^2}.$$

Integrating from $0$ to $\eta$ with boundary conditions $\Theta(0) = 1$ and $\Theta(\infty) = 0$ (using $\int_0^\infty e^{-u^2}\,du = \sqrt{\pi}/2$) gives $A = -2/\sqrt{\pi}$ and the complementary error function profile:

$$\frac{T(x, t) - T_i}{T_s - T_i} = \operatorname{erfc}\left(\frac{x}{2\sqrt{\alpha t}}\right) = 1 - \operatorname{erf}\left(\frac{x}{2\sqrt{\alpha t}}\right) \iff \frac{T(x, t) - T_s}{T_i - T_s} = \operatorname{erf}\left(\frac{x}{2\sqrt{\alpha t}}\right).$$

Differentiating at $x = 0$ yields the singular $t^{-1/2}$ surface heat flux governed by **thermal effusivity** $e = \sqrt{k \rho c_p}$ ($\text{J}/(\text{m}^2\cdot\text{K}\cdot\text{s}^{1/2})$):

$$q''_s(t) = -k\left.\frac{\partial T}{\partial x}\right|_{x=0} = \frac{k(T_s - T_i)}{\sqrt{\pi \alpha t}} = \frac{e\,(T_s - T_i)}{\sqrt{\pi t}}.$$

For a constant imposed surface heat flux $q''_0$, integrating the heat equation in flux space yields $T(x, t) - T_i = \frac{2 q''_0 \sqrt{\alpha t / \pi}}{k}\exp\left(-\frac{x^2}{4\alpha t}\right) - \frac{q''_0 x}{k}\operatorname{erfc}\left(\frac{x}{2\sqrt{\alpha t}}\right)$. Finally, when two semi-infinite solids $A$ and $B$ at initial temperatures $T_A$ and $T_B$ make sudden ideal contact at $x = 0$, equating interfacial fluxes $q''_{s,A}(t) = -q''_{s,B}(t)$ cancels $\sqrt{\pi t}$ identically, proving a **time-invariant contact temperature** weighted by effusivity:

$$\frac{e_A (T_{\text{int}} - T_A)}{\sqrt{\pi t}} = -\frac{e_B (T_{\text{int}} - T_B)}{\sqrt{\pi t}} \implies T_{\text{int}} = \frac{e_A T_A + e_B T_B}{e_A + e_B}.$$

## 3. Quantitative Scaling and Regime Comparison

| Transient Regime | Criterion | Characteristic Equation | Penetration / Time Scale | Error / Breakdown Boundary |
| --- | --- | --- | --- | --- |
| Lumped capacitance | $Bi = h L_c / k < 0.1$ | $\theta^* = \exp(-Bi\,Fo_c)$ | $\tau_t = \rho V c_p / (h A_s)$ | Internal gradient $< 5\%$; fails as $Bi \ge 0.1$ |
| Plane wall one-term Heisler | $Bi \ge 0.1$, $Fo > 0.2$ | $\zeta_1 \tan \zeta_1 = Bi$, $C_1 = \frac{4\sin\zeta_1}{2\zeta_1 + \sin 2\zeta_1}$ | $\tau_1 = L^2 / (\zeta_1^2 \alpha)$ | $< 2\%$ error for $Fo > 0.2$; needs multi-term series for $Fo < 0.2$ |
| Cylinder / Sphere one-term | $Bi = h r_o / k$, $Fo > 0.2$ | $J_0(\zeta_1 r^*)$ or $\operatorname{sinc}(\zeta_1 r^*)$ | Higher $\zeta_1$ than slab at same $Bi$ | Faster cooling due to $2/r_o$ and $3/r_o$ area ratios |
| Semi-infinite constant $T_s$ | $\delta_{\text{th}} \approx 4\sqrt{\alpha t} < L$ ($Fo < 0.05$) | $\Theta = \operatorname{erfc}\left(x / (2\sqrt{\alpha t})\right)$ | $q''_s \propto t^{-1/2}$, $\delta_{\text{th}} \propto t^{1/2}$ | Breaks once thermal wave hits far boundary ($Fo \gtrsim 0.05$) |
| Semi-infinite constant $q''_0$ | $Fo < 0.05$ | $T_s(t) - T_i = \frac{2 q''_0}{e}\sqrt{t / \pi}$ | Surface rises as $t^{1/2}$ | No finite steady state in 1D semi-infinite medium |
| Two-solid sudden contact | Both bodies $Fo < 0.05$ | $T_{\text{int}} = (e_A T_A + e_B T_B)/(e_A + e_B)$ | Instantaneous constant $T_{\text{int}}$ | Modified by interfacial contact resistance $R''_{t,c}$ at small $t$ |

## 4. Worked Example: Lumped Sphere and Semi-Infinite Slab

Consider a synthetic metallic sphere ($D = 0.040\text{ m}$, $k = 45.0\text{ W}/(\text{m}\cdot\text{K})$, $\rho = 7800\text{ kg/m}^3$, $c_p = 460\text{ J}/(\text{kg}\cdot\text{K})$) quenched from $T_i = 600.0\text{ K}$ in fluid at $T_\infty = 300.0\text{ K}$ with $h = 150.0\text{ W}/(\text{m}^2\cdot\text{K})$:
- Characteristic length $L_c = V / A_s = D/6 = 0.006667\text{ m}$, giving $Bi = \frac{150.0 \times 0.006667}{45.0} = 0.02222 < 0.1$ (lumped capacitance valid).
- Thermal time constant $\tau_t = \frac{7800 \times 460 \times 0.006667}{150.0} = 159.47\text{ s}$.
- After $t = 120.0\text{ s}$, $T(120) = 300.0 + 300.0\exp(-120.0/159.47) = 441.3\text{ K}$.

Separately, for a semi-infinite ceramic block ($k = 2.00\text{ W}/(\text{m}\cdot\text{K})$, $\alpha = 1.00 \times 10^{-6}\text{ m}^2/\text{s}$, $T_i = 300.0\text{ K}$) whose surface jumps to $T_s = 500.0\text{ K}$, at $x = 0.020\text{ m}$ and $t = 100.0\text{ s}$, $\eta = \frac{0.020}{2\sqrt{1.00 \times 10^{-6} \times 100.0}} = 1.000$, giving $T = 500.0 - 200.0\,\operatorname{erf}(1.000) = 331.5\text{ K}$ and instantaneous wall flux $q''_s(100) = \frac{2.00(200.0)}{\sqrt{\pi(1.00 \times 10^{-6})(100.0)}} = 22{,}568\text{ W/m}^2$. The thermal penetration depth $\delta_{\text{th}} \approx 4\sqrt{\alpha t} = 0.040\text{ m}$ confirms that a block thicker than $40\text{ mm}$ behaves semi-infinitely throughout the first $100\text{ s}$.

## 5. Model Breakdown and Experimental Confounders

- **Finite thermocouple response and lead-wire shunting:** Measuring $T(t)$ during fast quenching introduces sensor thermal lag $\tau_{\text{probe}}$ and conductive heat loss along metallic thermocouple wires, artificially inflating apparent $\tau_t$ and biasing inferred $h$ low.
- **Time-varying boiling or buoyancy $h(T_s)$ during quenching:** In liquid quenching from $600\text{ K}$, the surface traverses film boiling, transition boiling, nucleate boiling, and natural convection, causing $h$ to jump by more than an order of magnitude mid-transient and violating constant-$h$ exponential decay.
- **Thermal contact resistance at early contact times:** Real solid-to-solid interfaces exhibit finite $R''_{t,c}$, which introduces a characteristic contact timescale $t_c \sim (e R''_{t,c})^2$ below which $T_{\text{int}}(t)$ ramps gradually rather than jumping instantaneously to the ideal effusivity mean.
- **Intermediate Fourier gap ($0.05 < Fo < 0.2$):** Neither semi-infinite $\operatorname{erfc}$ (contaminated by back-wall reflection) nor one-term Heisler (missing decaying higher modes $\zeta_2, \zeta_3$) holds cleanly; multiple eigenmodes or numerical time-stepping are mandatory.
- **Phase change (Stefan moving-boundary problem):** Melting or solidification absorbs latent enthalpy $h_{fg}$ at a moving front $s(t) \propto \sqrt{\alpha t}$, invalidating linear constant-$\alpha$ diffusion solutions whenever the Stefan number $Ste = c_p \Delta T / h_{fg}$ is small.

All transient parameters and geometries above are synthetic instructional models without operational metallurgical heat-treatment certification or biological tissue-burn prediction claims.
