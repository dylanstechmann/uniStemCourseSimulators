# Reinforced Concrete and Composite Bending: Whitney Stress Block and Shear Equilibrium

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, structural code sign-off, or construction fabrication recipe.

## 1. Whitney Stress Block Flexural Equilibrium and Ductility

Plain concrete exhibits high compressive strength $f'_c$ ($25\text{–}50\text{ MPa}$) but low brittle tensile strength. Embedding ductile tension steel of area $A_s$ and yield strength $f_y$ at effective depth $d$ forms an internal couple resisting bending. At ultimate flexural capacity, extreme concrete compression strain reaches $\varepsilon_{cu} = 0.003$, and Whitney's rectangular stress block replaces the nonlinear compression zone over neutral-axis depth $c$ with uniform intensity $0.85 f'_c$ over depth $a = \beta_1 c$ ($\beta_1 = 0.85$ for $f'_c \le 28\text{ MPa}$, stepping down $0.05$ per $7\text{ MPa}$ to a $0.65$ floor). Assuming yielded tension steel ($f_s = f_y$), force balance $C_c = T$ and moment balance about the steel centroid yield:

$$a = \frac{A_s f_y}{0.85 f'_c b}, \qquad c = \frac{a}{\beta_1}, \qquad M_n = A_s f_y \left(d - \frac{a}{2}\right),$$

where multiplying $\text{N}\cdot\text{mm}$ by $10^{-6}$ converts $M_n$ directly to $\text{kN}\cdot\text{m}$. Linear strain compatibility gives steel tensile strain $\varepsilon_t = 0.003(d/c - 1)$. Setting $\varepsilon_t = \varepsilon_y = f_y / E_s$ ($E_s = 200{,}000\text{ MPa}$) defines the **balanced reinforcement ratio**:

$$\rho_b = 0.85 \beta_1 \frac{f'_c}{f_y} \left(\frac{\varepsilon_{cu}}{\varepsilon_{cu} + f_y / E_s}\right).$$

Maintaining $\rho = A_s / (b d) < \rho_b$ with $\varepsilon_t \ge 0.005$ ensures ductile tension-controlled failure ($\phi = 0.90$) with clear warning deflections rather than sudden brittle concrete crushing.

## 2. Transverse Shear Equilibrium and Stirrup Spacing

Shear $V = dM/dx$ induces diagonal web tension. In the $45^\circ$ truss model, nominal shear resistance sums concrete aggregate-interlock resistance $V_c$ with vertical stirrup resistance $V_s$ (leg area $A_v$, yield stress $f_{yt}$, spacing $s$):

$$V_n = V_c + V_s, \qquad V_c = 0.17 \sqrt{f'_c}\, b_w d \quad [\text{N}], \qquad V_s = \frac{A_v f_{yt} d}{s}.$$

Synthetic design rules cap spacing at $s \le d/2$ (guaranteeing at least one stirrup intercepts any $45^\circ$ crack) and bound $V_s \le 0.66\sqrt{f'_c}\,b_w d$ to prevent diagonal concrete web crushing.

## 3. First-Principles Derivation: Stress-Block Equivalence, Tension-Controlled Ceiling, and Ritter–Mörsch Shear Truss

### 3.1 Moment- and Force-Equivalence Proof of the Whitney Stress Block

Let the true nonlinear uniaxial stress–strain law $\sigma_c(\varepsilon)$ act over depth $c$ under Euler–Bernoulli linear strain $\varepsilon(y) = \varepsilon_{cu}(y / c)$ ($0 \le y \le c$ upward from the neutral axis). Integrating across width $b$ yields exact compressive resultant $C_c$ and centroid depth $\gamma_c c$ from the top fiber:

$$C_c = \int_0^c \sigma_c\!\left(\varepsilon_{cu}\frac{y}{c}\right) b\,dy = \alpha_1 f'_c b c, \qquad \gamma_c c = c - \frac{\int_0^c y\,\sigma_c(y)\,dy}{\int_0^c \sigma_c(y)\,dy}.$$

For Hognestad's parabola at $\varepsilon_{cu} = 0.003$ and $\varepsilon_0 = 0.002$, $\alpha_1 \approx 0.72$ and $\gamma_c \approx 0.42$. Whitney's block enforces two simultaneous equivalences with uniform stress $0.85 f'_c$ over depth $a = \beta_1 c$:
1. **Centroid equivalence:** $a / 2 = \gamma_c c \implies \beta_1 = 2\gamma_c \approx 0.85$ for normal-strength concrete (dropping toward $0.65$ as high-strength stress blocks sharpen toward triangular profiles with $\gamma_c \to 1/3$).
2. **Resultant force equivalence:** $0.85 f'_c b (\beta_1 c) = \alpha_1 f'_c b c \implies 0.85 \beta_1 \approx \alpha_1 \approx 0.72$.

Substituting $a = \frac{\rho f_y}{0.85 f'_c} d$ into $M_n = A_s f_y (d - a/2)$ gives the flexural resistance index $R_n$:

$$R_n = \frac{M_n}{b d^2} = \rho f_y \left(1 - 0.5882\,\omega\right), \qquad \omega = \frac{\rho f_y}{f'_c}.$$

Differentiating with respect to $A_s$ shows marginal gain $dM_n / dA_s = f_y (d - a)$ falls linearly as the compression block deepens.

### 3.2 Balanced Ratio $\rho_b$ and Tension-Controlled Ductility Limit ($\varepsilon_t \ge 0.005$)

Similar triangles in the linear strain profile ($\frac{\varepsilon_t}{d - c} = \frac{\varepsilon_{cu}}{c}$) solve explicitly for neutral-axis ratio $c/d$:

$$\frac{c}{d} = \frac{\varepsilon_{cu}}{\varepsilon_{cu} + \varepsilon_t}, \qquad \rho(\varepsilon_t) = 0.85 \beta_1 \frac{f'_c}{f_y}\left(\frac{\varepsilon_{cu}}{\varepsilon_{cu} + \varepsilon_t}\right).$$

Two boundary limits govern section ductility:
- **Balanced failure ($\varepsilon_t = \varepsilon_y = f_y / E_s$):** reproduces $\rho_b$. For $\rho > \rho_b$, steel remains elastic ($f_s = E_s \varepsilon_{cu}(d - c)/c < f_y$), requiring quadratic equilibrium $0.85 f'_c b \beta_1 c^2 + A_s E_s \varepsilon_{cu} c - A_s E_s \varepsilon_{cu} d = 0$ and leading to brittle compression failure.
- **Tension-controlled ceiling ($\varepsilon_t = 0.005$ at $\varepsilon_{cu} = 0.003$):**
  $$\left(\frac{c}{d}\right)_{0.005} = \frac{0.003}{0.003 + 0.005} = \frac{3}{8} = 0.375, \qquad a_{0.005} = 0.375\,\beta_1 d, \qquad \rho_{t,\max} = 0.31875\,\beta_1 \frac{f'_c}{f_y}.$$
  Consequently, concrete geometry and strength strictly cap singly reinforced tension-controlled moment capacity at:
  $$M_{n,0.005} = 0.85 f'_c b (0.375\,\beta_1 d)\left(d - \frac{0.375\,\beta_1 d}{2}\right).$$
- **Minimum reinforcement floor ($\rho_{\min}$):** Conversely, to prevent sudden brittle fracture immediately upon first flexural cracking (when cracking moment $M_{\text{cr}} = f_r I_g / y_t$ transfers abruptly into tension steel), nominal capacity must exceed $M_{\text{cr}}$, establishing the minimum reinforcement floor $\rho_{\min} = \max\!\left(0.25\sqrt{f'_c}/f_y,\; 1.4/f_y\right)$. When factored demand $M_u$ exceeds $0.90 M_{n,0.005}$ under fixed cross-section dimensions, adding compression steel $A'_s$ at depth $d'$ forms a coupled steel–steel couple $A'_s f'_s (d - d')$ that carries excess moment without deepening neutral axis $c$ beyond $0.375\,d$.

### 3.3 Variable-Angle Ritter–Mörsch Shear Truss Equilibrium

Cut a beam free body along a diagonal crack inclined at angle $\theta$ spanning effective depth $d$ (horizontal projection $d \cot\theta$). Balancing vertical shear across $n_{\text{st}} = (d \cot\theta) / s$ yielded stirrup legs gives:

$$V_s = \frac{A_v f_{yt} d}{s}\cot\theta \xrightarrow{\;\theta = 45^\circ\;} \frac{A_v f_{yt} d}{s}.$$

Simultaneously, the diagonal concrete compression strut carries force $D_c = V_s / \sin\theta$ over perpendicular width $b_w d \cos\theta$, creating web compressive stress:

$$\sigma_{d,\text{web}} = \frac{V_s}{b_w d \sin\theta \cos\theta} = \frac{2 V_s}{b_w d \sin(2\theta)}.$$

Because excessive stirrups cannot prevent strut crushing once $\sigma_{d,\text{web}}$ hits cracked concrete compression limits, synthetic codes cap $V_s \le 0.66\sqrt{f'_c}\,b_w d$.

## 4. Worked Example: Singly Reinforced Beam Flexure, Ductility Ceiling, and Shear

Analyze synthetic beam `SynthBeam-4` ($b = 300\text{ mm}$, $d = 520\text{ mm}$, $f'_c = 35.0\text{ MPa}$, $\beta_1 = 0.80$, $f_y = 420.0\text{ MPa}$, $E_s = 200{,}000\text{ MPa}$, $A_s = 1500\text{ mm}^2$).

1. **Stress block and ductility:** $a = \frac{1500(420)}{0.85(35)(300)} = 70.59\text{ mm}$, $c = 70.59 / 0.80 = 88.24\text{ mm}$, giving $\varepsilon_t = 0.003(520/88.24 - 1) = 0.01468 \gg 0.005$ ($\phi = 0.90$) and $\rho_b = 0.85(0.80)(35/420)(0.003/0.0051) = 0.03333$ ($\rho = 0.009615$). At the tension-controlled ceiling ($c_{0.005} = 195.0\text{ mm}$, $a_{0.005} = 156.0\text{ mm}$), this section caps at $M_{n,0.005} = 615.3\text{ kN}\cdot\text{m}$.
2. **Flexural capacity:** $M_n = 1500(420)(520 - 35.29) \times 10^{-6} = 305.4\text{ kN}\cdot\text{m}$ ($\phi M_n = 274.8\text{ kN}\cdot\text{m}$).
3. **Shear capacity ($A_v = 142\text{ mm}^2$, $f_{yt} = 420\text{ MPa}$, $s = 200\text{ mm} \le d/2 = 260\text{ mm}$):**
   $$V_c = 0.17\sqrt{35.0}(300)(520)\times 10^{-3} = 156.9\text{ kN}, \qquad V_s = \frac{142(420)(520)}{200}\times 10^{-3} = 155.1\text{ kN},$$
   giving $V_n = 312.0\text{ kN}$ and $\phi V_n = 0.75(312.0) = 234.0\text{ kN}$ (well below web-crushing limit $609.2\text{ kN}$).

## 5. Quantitative Scaling & Regime Comparison Table

| RC Member Limit State | Controlling Criterion | Scaling Relationship | Failure Character |
| --- | --- | --- | --- |
| Tension-controlled flexure | $\varepsilon_t \ge 0.005$ ($c/d \le 0.375$) | $M_n = A_s f_y (d - a/2)$, $\phi = 0.90$ | Ductile steel yielding with wide flexural warning |
| Transition flexure | $\varepsilon_y < \varepsilon_t < 0.005$ | $\phi$ interpolates $0.65 \to 0.90$ | Limited plastic rotation before top-fiber crushing |
| Compression-controlled flexure | $\rho \ge \rho_b$ ($\varepsilon_t \le \varepsilon_y$) | $f_s = E_s \varepsilon_{cu}(d - c)/c < f_y$ | Brittle concrete crushing prior to steel yield |
| Stirrup-governed shear | $V_s \le 0.66\sqrt{f'_c}\,b_w d$, $s \le d/2$ | $V_n = 0.17\sqrt{f'_c}\,b_w d + (A_v f_{yt} d / s)\cot\theta$ | Yielding web ties arrest diagonal crack widening |
| Web-crushing shear limit | $V_s > 0.66\sqrt{f'_c}\,b_w d$ | $\sigma_{d,\text{web}} = 2 V_s / [b_w d \sin(2\theta)]$ | Diagonal strut crushing requires larger $b_w d$, not extra stirrups |

## 6. Model Breakdown & Field Confounders

Whitney blocks and the $45^\circ$ truss analogy break down under four field confounders:
1. **Deep beams and disturbed (D-) regions:** When shear span ratio $a_v / d < 2.0$, plane sections distort and forces bypass sectional flexure via direct compressive arch action (strut-and-tie models).
2. **Shear size effect without stirrups:** In deep slabs or lightly reinforced transfer girders, wider diagonal cracks weaken aggregate interlock so $V_c$ scales closer to $d^{-1/2}$ than linearly with $d$.
3. **Bond anchorage and axial–shear coupling:** Inadequate development length lets bars slip before reaching $f_y$, axial tension slashes $V_c$ sharply, and cyclic seismic loading degrades crack-face interlock.
4. **Non-operational boundaries:** All sections and grades (`SynthBeam-4`) are synthetic educational models; no structural permit, bar-bending schedule, PE stamp, or code certification is implied.
