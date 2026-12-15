# Steady and Unsteady Fickian Mass Diffusion

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no pharmaceutical formulation, clinical drug-release, or hazardous chemical release claims.

## 1. Concentrations, Velocities, and Fick's First Law

In a binary mixture of species $A$ and $B$, composition is quantified via molar concentration $c_A$ ($\text{mol/m}^3$), mass density $\rho_A = M_A c_A$ ($\text{kg/m}^3$), or mole fraction $x_A = c_A / c$. Relative to the molar-average velocity $\mathbf{v}^* = x_A \mathbf{v}_A + x_B \mathbf{v}_B$, **Fick's first law** expresses the diffusive molar flux $\mathbf{J}_A^*$:

$$\mathbf{J}_A^* = -c\,D_{AB}\,\nabla x_A, \qquad \mathbf{N}_A = \mathbf{J}_A^* + x_A(\mathbf{N}_A + \mathbf{N}_B),$$

where $D_{AB}$ ($\text{m}^2/\text{s}$) is the binary diffusion coefficient and $\mathbf{N}_A = c_A \mathbf{v}_A$ is the total molar flux relative to fixed laboratory coordinates. The convective drift term $x_A(\mathbf{N}_A + \mathbf{N}_B)$ becomes critical whenever net molar flux $\mathbf{N}_A + \mathbf{N}_B \neq 0$:
- **Equimolar counterdiffusion ($N_A = -N_B$):** drift vanishes, yielding linear $x_A(z)$ and $N_{A,z} = D_{AB}(c_{A,1} - c_{A,2})/L$.
- **Stefan diffusion through a stagnant gas B ($N_B = 0$):** solving $N_{A,z} = -c D_{AB}\frac{dx_A/dz}{1 - x_A}$ integrates to the logarithmic Stefan profile:
  $$N_{A,z} = \frac{c D_{AB}}{L}\ln\left(\frac{1 - x_{A,2}}{1 - x_{A,1}}\right) = \frac{c D_{AB}}{L}\frac{x_{A,1} - x_{A,2}}{x_{B,\text{lm}}},$$
  demonstrating bulk drift enhancement when $x_{A,1}$ is non-dilute.

## 2. Steady Diffusion with Reaction and Unsteady Penetration

Applying species conservation $\nabla \cdot \mathbf{N}_A + \partial c_A/\partial t = \dot{R}_A$ at constant $c$ and $D_{AB}$ in dilute mixtures yields the diffusion–reaction PDE. For steady 1D diffusion into a planar porous slab or catalyst film of half-thickness $L$ with first-order consumption $\dot{R}_A = -k_1 c_A$ ($\text{mol}/(\text{m}^3\cdot\text{s})$) and symmetric center $dc_A/dx|_{x=0} = 0$, defining the **Thiele modulus** $\phi = L\sqrt{k_1 / D_{\text{eff}}}$ gives:

$$\frac{c_A(x)}{c_{A,s}} = \frac{\cosh(\phi\,x/L)}{\cosh(\phi)}, \qquad \eta_{\text{cat}} = \frac{\tanh(\phi)}{\phi},$$

where effectiveness factor $\eta_{\text{cat}}$ mirrors fin efficiency mathematically! When $\phi \ll 1$, kinetics limit the rate ($\eta_{\text{cat}} \to 1$); when $\phi \gg 1$, diffusion starves the interior ($\eta_{\text{cat}} \approx 1/\phi$).

For unsteady diffusion without reaction into a semi-infinite medium ($c_A(z, 0) = c_{A,i}$, surface jumped to $c_{A,s}$ for $t > 0$), replacing thermal diffusivity $\alpha$ with $D_{AB}$ yields:

$$\frac{c_A(z, t) - c_{A,s}}{c_{A,i} - c_{A,s}} = \operatorname{erf}\left(\frac{z}{2\sqrt{D_{AB} t}}\right), \qquad N''_{A,s}(t) = \frac{D_{AB}(c_{A,s} - c_{A,i})}{\sqrt{\pi D_{AB} t}}.$$

## 3. Worked Example: Stefan Diffusion and Porous Reaction–Diffusion

Consider dilute-to-moderate vapor $A$ diffusing through stagnant gas $B$ across a $L = 0.050\text{ m}$ tube at $c = 40.0\text{ mol/m}^3$ and $D_{AB} = 2.50 \times 10^{-5}\text{ m}^2/\text{s}$ from $x_{A,1} = 0.250$ to $x_{A,2} = 0.050$:
- Stagnant Stefan flux: $N_{A,z} = \frac{40.0(2.50 \times 10^{-5})}{0.050}\ln\left(\frac{0.950}{0.750}\right) = 0.0200 \times 0.23639 = 4.728 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$, which exceeds the equimolar approximation $0.0200(0.200) = 4.000 \times 10^{-3}$ by $18.2\%$ due to bulk Stefan flow.

Separately, in a planar film ($L = 0.0020\text{ m}$, $D_{\text{eff}} = 1.00 \times 10^{-6}\text{ m}^2/\text{s}$, $k_1 = 0.900\text{ s}^{-1}$): $\phi = 0.0020\sqrt{0.900 / 1.00 \times 10^{-6}} = 1.897$, yielding $\eta_{\text{cat}} = \frac{\tanh(1.897)}{1.897} = 0.5039$.

## 4. Model Assumptions and Scope Boundaries

Fickian binary diffusion assumes ideal or constant-molar-density solutions, isothermal/isobaric conditions (no Soret thermal diffusion or barodiffusion), and negligible multicomponent Stefan–Maxwell friction. Synthetic pedagogical models only.
