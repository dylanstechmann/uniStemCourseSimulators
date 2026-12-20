# Steady and Unsteady Fickian Mass Diffusion

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no pharmaceutical formulation, clinical drug-release, or hazardous chemical release claims.

## 1. Binary Mixture Kinematics and Diffusive vs. Total Molar Flux

Molecular mass diffusion transports chemical species down concentration (strictly, chemical-potential) gradients via random thermal motion. Unlike heat conduction in a stationary solid, mass diffusion can generate a net macroscopic drift velocity whenever different species move at unequal molar rates. In a binary mixture of species $A$ and $B$ with molar concentrations $c_A, c_B$, total molar density $c = c_A + c_B$, and mole fractions $y_A = c_A / c$ (often written $x_A$ in liquids), define species velocities $\mathbf{v}_A, \mathbf{v}_B$ and the **molar-average velocity** $\mathbf{v}^* = y_A \mathbf{v}_A + y_B \mathbf{v}_B$.

The total molar flux of species $A$ relative to fixed laboratory coordinates is $\mathbf{N}_A = c_A \mathbf{v}_A$, which splits strictly into molecular diffusion $\mathbf{J}_A^* = c_A(\mathbf{v}_A - \mathbf{v}^*)$ relative to the moving molar-average frame plus bulk convective drift carried by total molar flow $\mathbf{N}_A + \mathbf{N}_B = c\mathbf{v}^*$:

$$\mathbf{N}_A = \mathbf{J}_A^* + y_A(\mathbf{N}_A + \mathbf{N}_B).$$

Binary diffusivities $D_{AB}$ ($\text{m}^2/\text{s}$) span nearly eight orders of magnitude across phases: $\sim 10^{-5}\text{ m}^2/\text{s}$ in atmospheric gases (scaling as $T^{3/2} / p$ by Chapman–Enskog kinetic theory), $\sim 10^{-9}\text{ m}^2/\text{s}$ in liquids (Stokes–Einstein $D_{AB} \propto T / \mu$), and $10^{-14}\text{–}10^{-10}\text{ m}^2/\text{s}$ in solids and polymers (Arrhenius activated hopping).

## 2. First-Principles Derivation

### 2.1 Fick's First and Second Laws

Empirically analogous to Fourier's law, **Fick's first law** states that diffusive molar flux relative to the molar-average velocity is proportional to the negative mole-fraction gradient:

$$\mathbf{J}_A^* = -c\,D_{AB}\,\nabla y_A \implies \mathbf{N}_A = -c\,D_{AB}\,\nabla y_A + y_A(\mathbf{N}_A + \mathbf{N}_B).$$

Applying species molar conservation to a fixed differential control volume with homogeneous volumetric reaction rate $\dot{R}_A$ ($\text{mol}/(\text{m}^3\cdot\text{s})$) yields the species continuity PDE:

$$\frac{\partial c_A}{\partial t} + \nabla \cdot \mathbf{N}_A = \dot{R}_A.$$

In dilute mixtures ($y_A \ll 1$) or equimolar/stationary media ($\mathbf{v}^* = 0$) with constant total molar concentration $c$ and constant $D_{AB}$, substituting $\mathbf{N}_A = -D_{AB}\nabla c_A$ proves **Fick's second law**:

$$\frac{\partial c_A}{\partial t} = D_{AB}\,\nabla^2 c_A + \dot{R}_A,$$

which is mathematically isomorphic to the heat diffusion PDE under the mapping $(T, \alpha, \dot{q}/(\rho c_p)) \mapsto (c_A, D_{AB}, \dot{R}_A)$.

### 2.2 Equimolar Counterdiffusion vs. Stefan Unidirectional Diffusion Proof

Consider steady 1D binary gas diffusion across a stagnant film or tube of length $L$ ($z \in [0, L]$) with zero chemical reaction ($\dot{R}_A = 0$) and constant $c, D_{AB}$. Species continuity $dN_{A,z}/dz = 0$ enforces constant total flux $N_{A,z}$ across every cross-section. Two canonical boundary constraints separate linear diffusion from bulk-drift-enhanced transport:

1. **Equimolar counterdiffusion ($N_{B,z} = -N_{A,z}$, e.g., ideal distillation of equal-latent-heat binaries):** Because $N_{A,z} + N_{B,z} = 0$, the convective drift term vanishes identically, leaving $N_{A,z} = -c D_{AB}\frac{dy_A}{dz}$. Integrating from $(0, y_{A,1})$ to $(L, y_{A,2})$ yields a linear mole-fraction profile and flux:
   $$y_A(z) = y_{A,1} - (y_{A,1} - y_{A,2})\frac{z}{L}, \qquad N_{A,z,\text{equi}} = \frac{c D_{AB}}{L}(y_{A,1} - y_{A,2}).$$
2. **Stefan unidirectional diffusion through a stagnant gas $B$ ($N_{B,z} = 0$, e.g., evaporation from a liquid pool into insoluble air):** Setting $N_{B,z} = 0$ in Fick's total flux equation leaves an active bulk drift term $y_A N_{A,z}$:
   $$N_{A,z} = -c D_{AB}\frac{dy_A}{dz} + y_A N_{A,z} \implies N_{A,z}(1 - y_A) = -c D_{AB}\frac{dy_A}{dz}.$$
   Separating variables and integrating from $z = 0$ ($y_{A,1}$) to $z = L$ ($y_{A,2}$) proves the exact **Stefan diffusion law**:
   $$N_{A,z}\int_0^L dz = -c D_{AB}\int_{y_{A,1}}^{y_{A,2}} \frac{dy_A}{1 - y_A} \implies N_{A,z,\text{Stefan}} = \frac{c D_{AB}}{L}\ln\left(\frac{1 - y_{A,2}}{1 - y_{A,1}}\right).$$
   Integrating to arbitrary depth $z$ produces a curved exponential concentration profile $\frac{1 - y_A(z)}{1 - y_{A,1}} = \left(\frac{1 - y_{A,2}}{1 - y_{A,1}}\right)^{z/L}$. Defining the logarithmic-mean stagnant inert fraction $y_{B,\text{lm}} = \frac{(1 - y_{A,2}) - (1 - y_{A,1})}{\ln\left[(1 - y_{A,2})/(1 - y_{A,1})\right]} < 1$ expresses Stefan flux directly as an enhancement factor over equimolar diffusion:
   $$N_{A,z,\text{Stefan}} = \frac{c D_{AB}}{L}\frac{y_{A,1} - y_{A,2}}{y_{B,\text{lm}}}, \qquad \frac{N_{A,z,\text{Stefan}}}{N_{A,z,\text{equi}}} = \frac{1}{y_{B,\text{lm}}} > 1.$$
   Physically, because gas $B$ cannot cross the liquid boundary at $z = 0$, downward molecular diffusion of $B$ must be canceled by an upward bulk **Stefan wind** $v^* = N_{A,z}/c > 0$, which convectively sweeps extra species $A$ upward!

### 2.3 Steady Reaction–Diffusion (Thiele Modulus) and Transient Diffusion Proofs

In a symmetric porous planar catalyst slab ($-L \le x \le L$) with dilute first-order consumption $\dot{R}_A = -k_1 c_A$ and effective diffusivity $D_{\text{eff}}$, steady Fick's second law becomes $D_{\text{eff}}\frac{d^2 c_A}{dx^2} - k_1 c_A = 0$. Defining the dimensionless **Thiele modulus** $\phi = L\sqrt{k_1 / D_{\text{eff}}}$ (reaction-to-diffusion rate ratio) gives the exact same ODE as Module 2's adiabatic fin:

$$\frac{c_A(x)}{c_{A,s}} = \frac{\cosh(\phi\,x / L)}{\cosh(\phi)}, \qquad \eta_{\text{cat}} = \frac{-D_{\text{eff}}\left.\frac{dc_A}{dx}\right|_{x=L}}{k_1 c_{A,s} L} = \frac{\tanh(\phi)}{\phi}.$$

For **unsteady diffusion without reaction** ($\dot{R}_A = 0$) into a **semi-infinite medium** ($z \ge 0$, uniform initial $c_{A,i}$, surface stepped to $c_{A,s}$ at $t = 0$), applying Boltzmann similarity $\eta = z / (2\sqrt{D_{AB} t})$ to $\partial c_A / \partial t = D_{AB}\,\partial^2 c_A / \partial z^2$ produces $\Theta'' + 2\eta\Theta' = 0$ and the exact error-function concentration profile, surface flux, and cumulative molar uptake $M''_A(t)$:

$$\frac{c_A(z, t) - c_{A,i}}{c_{A,s} - c_{A,i}} = \operatorname{erfc}\left(\frac{z}{2\sqrt{D_{AB} t}}\right), \qquad N''_{A,s}(t) = (c_{A,s} - c_{A,i})\sqrt{\frac{D_{AB}}{\pi t}},$$

$$M''_A(t) = \int_0^t N''_{A,s}(\tau)\,d\tau = 2(c_{A,s} - c_{A,i})\sqrt{\frac{D_{AB}\,t}{\pi}}.$$

For a **finite slab** ($-L \le z \le L$) stepped to surface concentration $c_{A,s}$ (Dirichlet boundary, mass Fourier number $Fo_m = D_{AB} t / L^2$), separation of variables yields orthogonal cosines with eigenvalues $\lambda_n = (n + \frac{1}{2})\pi$:

$$\frac{c_A(z, t) - c_{A,s}}{c_{A,i} - c_{A,s}} = \frac{4}{\pi}\sum_{n=0}^\infty \frac{(-1)^n}{2n + 1}\exp\left[-\left(\frac{(2n + 1)\pi}{2}\right)^2 Fo_m\right]\cos\left(\frac{(2n + 1)\pi z}{2 L}\right).$$

Once $Fo_m > 0.2$, the $n = 0$ eigenmode ($\lambda_0 = \pi/2$) dominates within $2\%$, directly paralleling Heisler conduction at $Bi \to \infty$.

## 3. Quantitative Scaling and Regime Comparison

| Mass-Diffusion Regime | Criterion / Geometry | Exact Profile / Flux Solution | Characteristic Time or Drift Factor | Physical Control |
| --- | --- | --- | --- | --- |
| Equimolar counterdiffusion | $N_B = -N_A$, steady 1D | Linear $y_A(z)$; $N_{A,z} = \frac{c D_{AB}}{L}(y_{A,1} - y_{A,2})$ | Zero bulk drift ($v^* = 0$) | Pure molecular counter-exchange |
| Stefan stagnant diffusion | $N_B = 0$, non-dilute $y_{A,1}$ | Curved $1 - y_A$; $N_{A,z} = \frac{c D_{AB}}{L}\ln\left(\frac{1-y_{A,2}}{1-y_{A,1}}\right)$ | Enhancement factor $1 / y_{B,\text{lm}} > 1$ | Outward Stefan wind accelerates $A$ |
| Kinetic-controlled slab | Thiele $\phi = L\sqrt{k_1/D_{\text{eff}}} < 0.3$ | $c_A(x) \approx c_{A,s}$, $\eta_{\text{cat}} \to 1$ | Reaction rate $\propto L$ (volume) | Intrinsic kinetics limit total uptake |
| Diffusion-controlled slab | Thiele $\phi > 3$ | $c_A$ decays in skin $L/\phi$, $\eta_{\text{cat}} \approx 1/\phi$ | Apparent $E_{a,\text{app}} \approx E_a / 2$ | Interior catalyst starved by slow pores |
| Semi-infinite transient | $Fo_m = D_{AB} t / L^2 < 0.05$ | $\operatorname{erfc}(z/(2\sqrt{D_{AB} t}))$, $M''_A \propto t^{1/2}$ | Penetration $\delta_m \approx 4\sqrt{D_{AB} t}$ | Early-time surface absorption / doping |
| Finite-slab eigenmode | $Fo_m > 0.2$ | $\frac{4}{\pi}\exp\left(-(\pi/2)^2 Fo_m\right)\cos(\pi z/(2L))$ | Relaxation $\tau_m = 4 L^2 / (\pi^2 D_{AB})$ | Fundamental diffusion mode decay |

## 4. Worked Example: Stefan Diffusion and Porous Reaction–Diffusion

Consider vapor $A$ diffusing steadily through stagnant gas $B$ across a $L = 0.050\text{ m}$ tube at $c = 40.0\text{ mol/m}^3$ and $D_{AB} = 2.50 \times 10^{-5}\text{ m}^2/\text{s}$ from $x_{A,1} = 0.250$ to $x_{A,2} = 0.050$:
- Stagnant Stefan flux: $N_{A,z} = \frac{40.0(2.50 \times 10^{-5})}{0.050}\ln\left(\frac{0.950}{0.750}\right) = 0.0200 \times 0.23639 = 4.728 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$.
- Equimolar baseline: $N_{A,z,\text{equi}} = 0.0200(0.250 - 0.050) = 4.000 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$. Bulk Stefan drift elevates flux by $1 / y_{B,\text{lm}} = 1 / 0.8461 = 1.182$ ($+18.2\%$).

Separately, in a planar porous film ($L = 0.0020\text{ m}$, $D_{\text{eff}} = 1.00 \times 10^{-6}\text{ m}^2/\text{s}$, $k_1 = 0.900\text{ s}^{-1}$):
- Thiele modulus: $\phi = 0.0020\sqrt{0.900 / (1.00 \times 10^{-6})} = 1.897$, yielding catalyst effectiveness $\eta_{\text{cat}} = \frac{\tanh(1.897)}{1.897} = 0.5039$ (only half the interior volume operates at surface concentration).

## 5. Model Breakdown and Experimental Confounders

- **Multicomponent Stefan–Maxwell cross-diffusion:** In mixtures with three or more non-dilute species, pairwise friction couples gradients across all components, allowing reverse (uphill) diffusion and osmotic barriers that scalar binary $D_{AB}$ cannot represent.
- **Knudsen diffusion in nanoporous solids:** When pore diameter $d_p$ falls below the gas mean free path $\lambda_{\text{mfp}}$ ($Kn = \lambda_{\text{mfp}} / d_p \gtrsim 1$), molecule–wall collisions replace molecule–molecule collisions, scaling $D_K \propto d_p \sqrt{T / M_A}$ independently of pressure and combining via Bosanquet's rule $D_{\text{eff}}^{-1} = \frac{\tau}{\epsilon}(D_{AB}^{-1} + D_K^{-1})$.
- **Concentration-dependent $D_{AB}(c_A)$ and polymer swelling:** In concentrated liquid solutions and glassy polymers, thermodynamic activity factor $\left(1 + \frac{d\ln\gamma_A}{d\ln x_A}\right)$ and solvent plasticization shift $D_{AB}$ by orders of magnitude across a membrane, skewing uptake away from Fickian $t^{1/2}$ scaling (Case II non-Fickian transport).
- **Natural convection in Arnold diffusion-cell measurements:** In vertical Stefan-tube experiments, if the diffusing vapor has higher molecular weight than stagnant gas $B$ while evaporating from the top—or lower molecular weight from the bottom—density stratification triggers buoyant mixing that biases inferred $D_{AB}$ artificially high.
- **Non-isothermal catalyst pellets (Weisz–Prater thermal runaway):** Exothermic reactions inside porous slabs raise interior temperature above $T_s$; the resulting Arrhenius speedup can actually push overall effectiveness $\eta_{\text{cat}} > 1$, invalidating isothermal $\tanh(\phi)/\phi$.

All concentrations, diffusivities, and kinetic parameters above are synthetic instructional models without pharmaceutical formulation, clinical drug-release, or hazardous chemical release claims.
