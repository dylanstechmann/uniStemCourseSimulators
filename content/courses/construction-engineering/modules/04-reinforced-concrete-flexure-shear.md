# Reinforced Concrete and Composite Bending: Whitney Stress Block and Shear Equilibrium

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, structural code sign-off, or construction fabrication recipe.

## 1. Ultimate Flexural Equilibrium via the Whitney Stress Block

Plain concrete possesses high compressive strength $f'_c$ ($25\text{–}50\text{ MPa}$) but low tensile strength and brittle cracking. Embedding ductile steel reinforcement of area $A_s$ and yield strength $f_y$ at effective depth $d$ creates a composite couple: concrete carries compression near the top fiber while yielded steel carries tension near the bottom fiber.

At ultimate flexural strength, extreme compression concrete strain reaches the idealized crushing limit $\varepsilon_{cu} = 0.003$. Whitney's equivalent rectangular stress block replaces the nonlinear parabolic compression stress profile over neutral-axis depth $c$ with a uniform stress $0.85 f'_c$ acting over depth $a = \beta_1 c$, where $\beta_1 = 0.85$ for $f'_c \le 28\text{ MPa}$ (decreasing linearly by $0.05$ per $7\text{ MPa}$ above $28\text{ MPa}$, floored at $0.65$). Assuming the tension steel has yielded ($f_s = f_y$), horizontal force equilibrium $C_c = T$ gives:

$$0.85 f'_c b a = A_s f_y \implies a = \frac{A_s f_y}{0.85 f'_c b}, \qquad c = \frac{a}{\beta_1}.$$

Summing internal couple moments about the tension steel centroid yields the nominal flexural moment capacity $M_n$:

$$M_n = A_s f_y \left(d - \frac{a}{2}\right).$$

In consistent SI units ($b, d, a$ in $\text{mm}$, $A_s$ in $\text{mm}^2$, $f'_c, f_y$ in $\text{MPa} = \text{N/mm}^2$), multiplying $A_s f_y (d - a/2)$ by $10^{-6}$ converts $\text{N}\cdot\text{mm}$ directly into $\text{kN}\cdot\text{m}$.

## 2. Tensile Strain Ductility and Balanced Reinforcement Ratio

Yielding of tension steel before concrete crushing is essential so beams exhibit large visible deflections and warning rather than sudden brittle compression failure. By linear strain compatibility across the section:

$$\varepsilon_t = \varepsilon_{cu}\left(\frac{d - c}{c}\right) = 0.003\left(\frac{d}{c} - 1\right).$$

For grade $420\text{ MPa}$ steel ($E_s = 200{,}000\text{ MPa}$), yield strain is $\varepsilon_y = f_y / E_s = 0.0021$. Setting $\varepsilon_t = \varepsilon_y$ defines the **balanced neutral-axis ratio** $c_b / d = \frac{\varepsilon_{cu}}{\varepsilon_{cu} + \varepsilon_y}$ and the **balanced reinforcement ratio** $\rho_b = A_{s,b} / (b d)$:

$$\rho_b = 0.85 \beta_1 \frac{f'_c}{f_y} \left(\frac{\varepsilon_{cu}}{\varepsilon_{cu} + f_y / E_s}\right).$$

An **under-reinforced** section has $\rho = A_s / (b d) < \rho_b$ (and typically $\varepsilon_t \ge 0.005$ in tension-controlled synthetic screening, warranting $\phi = 0.90$), guaranteeing steel yields well ahead of concrete crushing. Over-reinforcing a beam beyond $\rho_b$ makes the compression block crush prematurely, so adding steel beyond $\rho_b$ yields diminishing capacity while creating brittle failure risk.

## 3. Transverse Shear Equilibrium and Stirrup Spacing

Bending moments vary along a beam span according to $V = dM/dx$, generating diagonal tension stresses in the web. In a truss-analogy model, total nominal shear capacity $V_n$ combines concrete aggregate-interlock/uncracked-zone resistance $V_c$ with vertical steel stirrup resistance $V_s$ crossing an idealized $45^\circ$ diagonal crack over effective depth $d$:

$$V_n = V_c + V_s, \qquad V_c = 0.17 \sqrt{f'_c}\, b_w d \quad [\text{N, with } f'_c\text{ in MPa},\; b_w, d\text{ in mm}],$$
$$V_s = \frac{A_v f_{yt} d}{s},$$

where $A_v$ is the total cross-sectional area of all vertical stirrup legs at one spacing $s$ and $f_{yt}$ is stirrup yield stress. Notice that $V_c$ scales only with $\sqrt{f'_c}$, whereas $V_s$ scales inversely with stirrup spacing $s$. To ensure at least one stirrup crosses any $45^\circ$ crack and to avoid diagonal concrete web crushing, synthetic models cap spacing at $s \le d/2$ and bound $V_s \le 0.66\sqrt{f'_c} b_w d$.

## 4. Worked Example: Singly Reinforced Beam Flexure, Ductility, and Shear Check

Analyze a synthetic rectangular reinforced concrete beam (`SynthBeam-4`) with width $b = 300\text{ mm}$, effective depth $d = 520\text{ mm}$, $f'_c = 35.0\text{ MPa}$ ($\beta_1 = 0.80$), and $f_y = 420.0\text{ MPa}$ ($E_s = 200{,}000\text{ MPa}$), reinforced with tension steel area $A_s = 1500\text{ mm}^2$ ($\rho = 1500 / (300 \times 520) = 0.009615$).

1. **Stress-block depth and neutral axis:**
   $$a = \frac{1500 \times 420.0}{0.85 \times 35.0 \times 300} = \frac{630{,}000}{8925} = 70.59\text{ mm}, \qquad c = \frac{70.59}{0.80} = 88.24\text{ mm}.$$
2. **Tensile strain verification:**
   $$\varepsilon_t = 0.003 \left(\frac{520}{88.24} - 1\right) = 0.003 (5.893 - 1) = 0.01468 \gg 0.005,$$
   confirming tension-controlled ductile yielding ($\phi = 0.90$). Let us also check $\rho_b$:
   $$\rho_b = 0.85(0.80)\frac{35.0}{420.0}\left(\frac{0.003}{0.003 + 0.0021}\right) = 0.05667 \times 0.5882 = 0.03333,$$
   so $\rho / \rho_b = 0.288$.
3. **Nominal and factored flexural capacity:**
   $$M_n = 1500 \times 420.0 \times \left(520 - \frac{70.59}{2}\right) \times 10^{-6} = 630{,}000 \times 484.71 \times 10^{-6} = 305.4\text{ kN}\cdot\text{m},$$
   giving $\phi M_n = 0.90 \times 305.4 = 274.8\text{ kN}\cdot\text{m}$.
4. **Shear capacity with two-leg stirrups ($A_v = 142\text{ mm}^2$, $f_{yt} = 420\text{ MPa}$, $s = 200\text{ mm}$):**
   $$V_c = 0.17\sqrt{35.0}(300)(520) \times 10^{-3} = 156.9\text{ kN},$$
   $$V_s = \frac{142 \times 420 \times 520}{200} \times 10^{-3} = 155.1\text{ kN},$$
   $$V_n = 156.9 + 155.1 = 312.0\text{ kN} \implies \phi V_n = 0.75(312.0) = 234.0\text{ kN}.$$

## 5. Model Assumptions and Non-Operational Boundaries

Whitney's block assumes perfect bond between steel and concrete, plane sections remaining plane, negligible tensile concrete contribution, and monotonic flexural loading without biaxial torsion, development-length slip, or cyclic degradation. Shear $V_c$ ignores axial compression or tension effects. All numbers are synthetic first-principles models; no structural permit, bar-bending schedule, or building-code certification is implied.
