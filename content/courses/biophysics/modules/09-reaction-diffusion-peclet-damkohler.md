# Reaction–Diffusion Coupling, Péclet & Damköhler Numbers, and Morphogen Decay Lengths

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Advection–Diffusion–Reaction Balance in Biological Transport

Biological signaling gradients, microvascular nutrient transport, and microfluidic assays simultaneously involve convective fluid flow (velocity $v$), Brownian diffusion (diffusivity $D$), and first-order biochemical clearance or uptake (rate constant $k$). Along a characteristic domain length $L$, conservation of scalar concentration $C(x, t)$ obeys the 1D advection–diffusion–reaction PDE:

$$\frac{\partial C}{\partial t} + v \frac{\partial C}{\partial x} = D \frac{\partial^2 C}{\partial x^2} - k C.$$

Three fundamental timescales compete directly: advective transit $\tau_{\text{adv}} = L / v$, diffusive spread $\tau_{\text{diff}} = L^2 / D$, and chemical turnover $\tau_{\text{rxn}} = 1 / k$. Their pairwise ratios govern spatial patterns without needing to re-solve the PDE for every geometry.

## 2. First-Principles Derivation: Nondimensionalization & Exact Exponential Decay Roots

### 2.1 Nondimensionalization to Péclet and Damköhler Numbers
In steady state ($\partial C / \partial t = 0$), the governing ODE becomes:

$$v \frac{dC}{dx} - D \frac{d^2 C}{dx^2} + k C = 0.$$

Introduce dimensionless position $\tilde{x} \equiv x / L$ and normalized concentration $\tilde{C}(\tilde{x}) \equiv C(x) / C_0$, where $C_0 = C(0)$ is the boundary concentration scale. By the chain rule, $\frac{dC}{dx} = \frac{C_0}{L}\tilde{C}'$ and $\frac{d^2 C}{dx^2} = \frac{C_0}{L^2}\tilde{C}''$. Substituting into the steady ODE and dividing every term by the diffusive flux scale $D C_0 / L^2$ yields a strictly dimensionless boundary-value equation:

$$-\tilde{C}'' + \text{Pe}\,\tilde{C}' + \text{Da}_{II}\,\tilde{C} = 0,$$

where the two controlling dimensionless groups emerge naturally:

$$\text{Pe} \equiv \frac{\tau_{\text{diff}}}{\tau_{\text{adv}}} = \frac{v L}{D}, \qquad \text{Da}_{II} \equiv \frac{\tau_{\text{diff}}}{\tau_{\text{rxn}}} = \frac{k L^2}{D}.$$

The advective Damköhler number $\text{Da}_I \equiv \frac{\tau_{\text{adv}}}{\tau_{\text{rxn}}} = \frac{k L}{v}$ satisfies the exact identity $\text{Da}_{II} = \text{Pe}\cdot\text{Da}_I$, while the **Thiele modulus** $\phi \equiv \sqrt{\text{Da}_{II}} = L\sqrt{k/D}$ measures the ratio of domain length to the pure reaction–diffusion length $\lambda_0 = \sqrt{D/k}$.

### 2.2 Characteristic Roots and Exact Downstream / Upstream Decay Lengths
Because the dimensionless ODE has constant coefficients, substitute the exponential trial solution $\tilde{C}(\tilde{x}) = e^{r \tilde{x}}$ to obtain the characteristic quadratic equation:

$$r^2 - \text{Pe}\,r - \text{Da}_{II} = 0.$$

Applying the quadratic formula produces two real roots of strictly opposite sign whenever $\text{Da}_{II} > 0$:

$$r_{\pm} = \frac{\text{Pe} \pm \sqrt{\text{Pe}^2 + 4\,\text{Da}_{II}}}{2}, \qquad r_+ > 0, \qquad r_- < 0.$$

The general solution is $\tilde{C}(\tilde{x}) = A e^{r_+ \tilde{x}} + B e^{r_- \tilde{x}}$. Now apply physical boundary conditions on a semi-infinite downstream tissue ($x \ge 0$, flow $v \ge 0$ directed toward $+x$) with fixed concentration $\tilde{C}(0) = 1$ and bounded far-field decay $\lim_{\tilde{x} \to \infty} \tilde{C}(\tilde{x}) = 0$. Boundedness forces $A = 0$ and $B = 1$, leaving a single exact exponential decay profile:

$$C(x) = C_0 \exp\!\left(-\frac{x}{\lambda_{\text{down}}}\right), \qquad \frac{L}{\lambda_{\text{down}}} = -r_- = \frac{\sqrt{\text{Pe}^2 + 4\,\text{Da}_{II}} - \text{Pe}}{2} = \frac{2\,\text{Da}_{II}}{\sqrt{\text{Pe}^2 + 4\,\text{Da}_{II}} + \text{Pe}}.$$

Inspecting the asymptotic limits exposes how flow stretches downstream morphogen reach while compressing upstream spread:
1. **Diffusion-dominated limit ($\text{Pe} \ll 2\sqrt{\text{Da}_{II}}$, or $v \ll 2\sqrt{D k}$):** $-r_- \to \sqrt{\text{Da}_{II}}$, recovering the stationary **reaction–diffusion decay length**:
   $$\lambda_0 = \sqrt{\frac{D}{k}}, \qquad C(x) = C_0 e^{-x/\lambda_0}.$$
   Imposing a fixed secretion flux $-D C'(0) = J_0$ links peak amplitude directly to $J_0$ via $C_0 = \frac{J_0}{\sqrt{D k}} = \frac{J_0 \lambda_0}{D}$: quadrupling $D$ doubles $\lambda_0$ yet *halves* boundary peak $C_0$ at fixed flux!
2. **Advection-dominated downstream limit ($\text{Pe} \gg 2\sqrt{\text{Da}_{II}}$, or $v \gg 2\sqrt{D k}$):** Expanding $\sqrt{\text{Pe}^2 + 4\,\text{Da}_{II}} \approx \text{Pe} + \frac{2\,\text{Da}_{II}}{\text{Pe}}$ gives $-r_- \to \frac{\text{Da}_{II}}{\text{Pe}} = \text{Da}_I = \frac{k L}{v}$, yielding the pure advective reach $\lambda_{\text{down}} \to \frac{v}{k}$ (distance swept by flow during mean chemical lifetime $1/k$).
3. **Upstream counter-flow profile ($x \le 0$, $C(-\infty) = 0$):** Boundedness retains only the positive root $r_+$, giving an upstream decay length $\frac{L}{\lambda_{\text{up}}} = r_+ = \frac{\text{Pe} + \sqrt{\text{Pe}^2 + 4\,\text{Da}_{II}}}{2}$. At high flow ($\text{Pe} \gg 2\sqrt{\text{Da}_{II}}$), $\lambda_{\text{up}} \to D / v$ shrinks inversely with velocity as flow sweeps solutes away from the upstream half-space.

On a finite slab $x \in [0, L]$ with fixed concentration $C(0) = C_0$, an impermeable distal boundary $C'(L) = 0$ (no-flux wall), and $v = 0$, retaining both symmetric roots $e^{\pm \phi \tilde{x}}$ enforces $A e^{\phi} - B e^{-\phi} = 0$, yielding the exact hyperbolic cosine concentration profile:

$$C(x) = C_0 \frac{\cosh\!\left[\phi\left(1 - x/L\right)\right]}{\cosh\phi}, \qquad \eta_{\text{eff}} \equiv \frac{\frac{1}{L}\int_0^L k C(x)\,dx}{k C_0} = \frac{\tanh\phi}{\phi}.$$

Here $\eta_{\text{eff}}$ is the **Thiele effectiveness factor**: when $\phi \ll 1$ ($\text{Da}_{II} \ll 1$), $\eta_{\text{eff}} \to 1$ because diffusion rapidly replenishes the entire slab, whereas when $\phi \gg 1$, $\eta_{\text{eff}} \approx 1/\phi$ because biochemical consumption depletes the interior and confines active uptake to a thin boundary layer of thickness $\lambda_0 = L / \phi$. Notice also the scaling challenge in embryonic patterning: maintaining fixed relative positional thresholds $x/L$ across organisms of different sizes $L$ requires keeping $\phi = L/\lambda_0$ constant, meaning $D/k$ must scale as $L^2$ unless feedback mechanisms reshape clearance.

## 3. Quantitative Scaling & Regime Comparison

| Transport–Reaction Regime | Dimensionless Criteria | Spatial Profile / Characteristic Length | Biological / Microfluidic Example |
| --- | --- | --- | --- |
| Well-mixed reaction-limited | $\text{Pe} \ll 1,\; \text{Da}_{II} \ll 1$ ($\phi \ll 1$) | Nearly uniform $C(x) \approx C_0$ ($\eta_{\text{eff}} \approx 1$) | Small cytoplasmic metabolite pools ($L \sim 1\ \mu\text{m}$) |
| Pure morphogen gradient | $\text{Pe} \ll 2\phi,\; \text{Da}_{II} \gg 1$ | $C_0 e^{-x/\lambda_0}$, $\lambda_0 = \sqrt{D/k}$, $C_0 = J_0/\sqrt{Dk}$ | Embryonic Bicoid / Dpp tissue patterning |
| Advection-stretched plume | $\text{Pe} \gg 2\phi$ (downstream $x > 0$) | $C_0 e^{-k x / v}$, $\lambda_{\text{down}} \approx v / k$ | Interstitial lymph flow, vascular washout |
| Upstream flow-arrested layer | $\text{Pe} \gg 2\phi$ (upstream $x < 0$) | $C_0 e^{v x / D}$, $\lambda_{\text{up}} \approx D / v$ | Upstream boundary layer in microfluidic channels |
| Finite-slab diffusion boundary | $v = 0,\; \phi = L\sqrt{k/D} \gg 1$ | Depleted interior; effectiveness $\eta_{\text{eff}} \approx 1/\phi$ | Oxygen penetration into dense spheroids |
| Scale-invariant patterning | $\lambda_0 / L = \phi^{-1} = \text{const}$ | Requires $D/k \propto L^2$ across embryos | Feedback-regulated morphogen scaling |

## 4. Worked Example: Synthetic Channel Transport & Exact Advection–Diffusion Root

Consider a synthetic signaling molecule `SynthMorph-9` with $D = 20.0\ \mu\text{m}^2/\text{s}$ and first-order clearance $k = 0.080\text{ s}^{-1}$ across domain length $L = 120.0\ \mu\text{m}$ with interstitial flow velocity $v = 0.50\ \mu\text{m/s}$.

1. **Péclet number:** $\text{Pe} = \frac{0.50 \times 120.0}{20.0} = 3.00$ (advection comparable to diffusion).
2. **Diffusive Damköhler number and Thiele modulus:**
   $$\text{Da}_{II} = \frac{0.080 \times 120.0^2}{20.0} = 57.6, \qquad \phi = \sqrt{57.6} = 7.589, \qquad \text{Da}_I = \frac{\text{Da}_{II}}{\text{Pe}} = 19.2.$$
3. **Pure reaction–diffusion limit ($v \to 0$):** $\lambda_0 = \sqrt{20.0 / 0.080} = 15.81\ \mu\text{m}$. At $c_0 = 80.0\text{ nM}$, $c(2\lambda_0) = 80.0\,e^{-2} = 10.83\text{ nM}$, requiring source flux $J_0 = \sqrt{Dk}\,c_0$.
4. **Exact downstream advection–diffusion–reaction root ($v = 0.50\ \mu\text{m/s}$):**
   $$r_- = \frac{3.00 - \sqrt{3.00^2 + 4(57.6)}}{2} = \frac{3.00 - \sqrt{239.4}}{2} = -6.236 \implies \lambda_{\text{down}} = \frac{120.0}{6.236} = 19.24\ \mu\text{m}.$$
   Even modest flow ($\text{Pe} = 3.00$) extends the downstream signaling reach by $21.7\%$ while compressing the upstream reach to $\lambda_{\text{up}} = 120.0 / 9.236 = 12.99\ \mu\text{m}$.

## 5. Model Breakdown, Experimental Confounders, and Boundaries

### Model Breakdown & Experimental Confounders
- **Nonlinear Michaelis–Menten or receptor-mediated clearance:** When uptake saturates ($k_{\text{eff}}(C) = V_{\max}/(K_m + C)$) or self-enhanced degradation scales as $k \propto C^n$, profiles transition from exponential to algebraic power-law decay ($C(x) \propto (x + x_0)^{-2}$), yielding robustness to source-flux fluctuations impossible in linear models.
- **Transient pre-steady-state readout:** Early embryonic patterning often reads concentration before $t \gg k^{-1}$, where the moving diffusive front produces sharper time-dependent thresholds than the steady-state exponential.
- **Transient receptor binding and hindered tortuous diffusion:** Reversible extracellular-matrix immobilization slows effective macroscopic diffusivity $D_{\text{eff}} = D_{\text{free}} / (1 + K_{\text{bind}})$ and splits fluorescence recovery (FRAP) timescales from microscopic FCS diffusivity.
- **Taylor–Aris shear dispersion in 2D/3D channels:** Parabolic Poiseuille flow profiles couple radial diffusion with axial shear, augmenting effective axial dispersion to $D_{\text{eff}} = D\left(1 + \frac{\text{Pe}_{\text{channel}}^2}{48}\right)$ in cylindrical tubes and invalidating uniform plug-flow $v$.

All parameters are synthetic teaching models with no tissue-engineering protocol or medical claims.
