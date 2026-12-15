# Reaction–Diffusion Coupling, Péclet & Damköhler Numbers, and Morphogen Decay Lengths

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Advection–Diffusion–Reaction Balance and Dimensionless Numbers

Biological signaling gradients, oxygen delivery in tissues, and microfluidic assay channels simultaneously involve fluid advection (velocity $v$), molecular diffusion (diffusivity $D$), and first-order biochemical degradation or uptake (rate constant $k$). Along a characteristic domain length $L$, the 1D scalar concentration $c(x, t)$ obeys:

$$\frac{\partial c}{\partial t} + v \frac{\partial c}{\partial x} = D \frac{\partial^2 c}{\partial x^2} - k c.$$

Nondimensionalizing position by $\tilde{x} = x/L$ and time by the diffusive timescale $\tilde{t} = t D / L^2$ reveals two fundamental dimensionless numbers:

1. **Péclet number ($Pe$):** Ratio of advective transport rate to diffusive transport rate:
   $$Pe = \frac{\tau_{\text{diff}}}{\tau_{\text{adv}}} = \frac{L^2/D}{L/v} = \frac{v L}{D}.$$
   When $Pe \ll 1$, diffusion homogenizes solutes faster than flow sweeps them downstream; when $Pe \gg 1$, sharp concentration plumes and Taylor–Aris dispersion regimes dominate.

2. **Damköhler numbers ($Da_I$, $Da_{II}$):** Ratio of reaction rate to transport rate:
   $$Da_I = \frac{\tau_{\text{adv}}}{\tau_{\text{rxn}}} = \frac{k L}{v} \quad \text{(advective)}, \qquad Da_{II} = \frac{\tau_{\text{diff}}}{\tau_{\text{rxn}}} = \frac{k L^2}{D} \quad \text{(diffusive)}.$$
   Notice the identity $Da_{II} = Pe \cdot Da_I$, and notice that the square root of the diffusive Damköhler number is the **Thiele modulus** $\phi = \sqrt{Da_{II}} = L \sqrt{k/D}$. When $Da_{II} \ll 1$, reaction is slow compared with diffusion, so concentration stays nearly uniform across the compartment (reaction-limited regime). When $Da_{II} \gg 1$, molecules decay before crossing $L$, creating steep boundary layers (diffusion-limited regime).

## 2. Steady-State Morphogen and Signaling Gradient Decay Length

In a stationary fluid ($v = 0$) with localized secretion flux $J_0$ at $x = 0$ and uniform linear degradation $k c$ across a semi-infinite tissue ($x \ge 0$), the steady-state reaction–diffusion equation simplifies to:

$$D \frac{d^2 c}{dx^2} - k c = 0 \implies c(x) = c_0 \exp\!\left(-\frac{x}{\lambda}\right), \qquad \lambda = \sqrt{\frac{D}{k}}.$$

Enforcing the boundary flux condition $-D \left.\frac{dc}{dx}\right|_{x=0} = J_0$ links source strength directly to amplitude:

$$c_0 = \frac{J_0}{\sqrt{D k}} = \frac{J_0 \lambda}{D}.$$

Observe two non-intuitive scaling laws of the French-flag morphogen gradient model:
- Increasing diffusivity $D$ fourfold *doubles* the decay length $\lambda$, but at fixed source flux $J_0$ it *halves* the peak boundary concentration $c_0$!
- Because $\lambda = L / \sqrt{Da_{II}}$, pattern precision across embryos of variable size $L$ requires either $D$ or $k$ (or active feedback sinks) to scale with $L^2$ if relative positional coordinates $x/L$ are preserved.

## 3. Worked Example: Synthetic Channel Transport & Morphogen Profile

Consider a synthetic signaling molecule `SynthMorph-9` with diffusivity $D = 20.0\ \mu\text{m}^2/\text{s}$ and first-order clearance rate $k = 0.080\text{ s}^{-1}$ across a domain of length $L = 120.0\ \mu\text{m}$ with interstitial flow velocity $v = 0.50\ \mu\text{m/s}$.

1. **Péclet number:** $Pe = \frac{0.50 \times 120.0}{20.0} = 3.00$ (moderate advection competing with diffusion).
2. **Diffusive Damköhler number and Thiele modulus:**
   $$Da_{II} = \frac{0.080 \times 120.0^2}{20.0} = \frac{1152}{20.0} = 57.6, \qquad \phi = \sqrt{57.6} = 7.589.$$
3. **Pure reaction–diffusion decay length ($v \to 0$ limit):**
   $$\lambda = \sqrt{\frac{20.0}{0.080}} = \sqrt{250.0} = 15.81\ \mu\text{m}.$$
   If a source maintains $c_0 = 80.0\text{ nM}$ at $x = 0$, the concentration at $x = 31.62\ \mu\text{m} = 2\lambda$ falls to $80.0\, e^{-2} = 10.83\text{ nM}$, and the required steady source flux is $J_0 = \sqrt{D k}\,c_0$.

## 4. Model Assumptions and Boundaries

The exponential profile $c_0 e^{-x/\lambda}$ assumes 1D planar geometry, constant $D$ and $k$, zero advection, infinite sink at $x \to \infty$, and strictly linear unsaturated clearance (no Michaelis–Menten receptor saturation, which produces power-law rather than exponential tails). All parameters are synthetic teaching models with no tissue-engineering protocol or medical claims.
