# Reinforced Concrete Flexural and Shear Design

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or construction detailing approval.

## 1. Whitney Stress Block and Ductile Strain Limits

At ultimate flexural capacity $M_n$ of a reinforced concrete beam (width $b$, effective depth $d$), concrete in the tension zone has cracked and carries zero flexural tension. Compression concrete stress at extreme fiber strain $\varepsilon_{cu} = 0.003$ is nonlinear; the Whitney equivalent rectangular stress block replaces that curve with uniform stress $0.85 f'_c$ over depth $a = \beta_1 c$, where $c$ is neutral-axis depth and $\beta_1$ decreases linearly from $0.85$ (for $f'_c \le 28\text{ MPa}$) at rate $0.05$ per $7\text{ MPa}$ down to a floor of $0.65$ (for $f'_c \ge 56\text{ MPa}$) because high-strength concrete exhibits a sharper, less ductile descending branch. For a singly reinforced section with tension steel area $A_s$ yielding at $f_y$, horizontal force equilibrium $C_c = T_s$ gives:

$$a = \frac{A_s f_y}{0.85 f'_c b}, \qquad c = \frac{a}{\beta_1}, \qquad M_n = A_s f_y\left(d - \frac{a}{2}\right).$$

To ensure ductile yielding warning prior to brittle concrete crushing, net tensile steel strain $\varepsilon_t = \varepsilon_{cu}\frac{d_t - c}{c}$ (with $d_t = d$ for a single layer of tension bars) must be checked. Sections with $\varepsilon_t \ge 0.005$ are tension-controlled with strength reduction factor $\phi = 0.90$; compression-controlled sections ($\varepsilon_t \le \varepsilon_{ty} = f_y/E_s$) drop to $\phi = 0.65$ (for tied beams/columns), with a linear transition in between.

## 2. Diagonal Tension Shear and Stirrup Truss Equilibrium

Inclined principal tensile stresses near supports generate $45^\circ$ diagonal cracks once shear demand exceeds concrete web resistance. Using SI units ($f'_c, f_{yt}$ in $\text{MPa}$; $b_w, d, A_v$ in $\text{mm}, \text{mm}^2$), nominal shear resistance combines aggregate interlock and uncracked compression-zone concrete capacity $V_c$ with vertical stirrup truss resistance $V_s$ ($\phi_v = 0.75$):

$$V_c = 0.17\sqrt{f'_c}\,b_w d\text{ [N]}, \qquad V_s = \frac{V_u}{\phi_v} - V_c, \qquad s = \frac{A_v f_{yt} d}{V_s}.$$

Every diagonal crack must intercept at least one stirrup leg, capping theoretical spacing $s$ at $\min(d/2, 600\text{ mm})$ (tightened to $\min(d/4, 300\text{ mm})$ when $V_s > 0.33\sqrt{f'_c}\,b_w d$). Furthermore, $V_s$ cannot exceed $0.66\sqrt{f'_c}\,b_w d$ regardless of stirrup area because excessive shear reinforcement causes brittle diagonal compression-strut crushing in the concrete web before stirrups yield.

## 3. First-Principles Derivation: Doubly-Reinforced & T-Beam Flexure, Strain-Compatibility $\phi(\varepsilon_t)$, and Shear Truss Capacity

### 3.1 Equivalence of Whitney Stress Block, Doubly-Reinforced Equilibrium, and T-Beam Flanges

Let $f_c(\varepsilon)$ denote the true nonlinear uniaxial compression stress–strain curve integrated over the compression zone $0 \le y \le c$ where linear strain compatibility gives $\varepsilon(y) = \varepsilon_{cu}(y/c)$:

$$C_c = b \int_0^c f_c\!\left(\varepsilon_{cu}\frac{y}{c}\right) dy = \alpha_1 f'_c b c, \qquad \bar{y}_{\text{top}} = \gamma_c c.$$

The Whitney block matches both resultant force $C_c$ and centroidal distance from the extreme compression fiber ($a/2 = \gamma_c c$) by choosing uniform stress $0.85 f'_c$ and depth $a = \beta_1 c$ with $\beta_1 = 2\gamma_c$ and $0.85 \beta_1 \approx \alpha_1$.

When architectural headroom restricts depth $d$ or requires compression reinforcement $A'_s$ at cover depth $d'$ below the top fiber, horizontal equilibrium sums concrete and compression-steel forces against tension steel $A_s f_y$:

$$C_c + C_s = T_s \implies 0.85 f'_c b (\beta_1 c) + A'_s\left(f'_s - 0.85 f'_c\right) = A_s f_y,$$

where subtracting $0.85 f'_c$ accounts for concrete displaced by $A'_s$. Compression steel stress $f'_s$ cannot simply be assumed equal to $f_y$; linear strain compatibility dictates:

$$\varepsilon'_s = \varepsilon_{cu}\left(\frac{c - d'}{c}\right), \qquad f'_s = \min\!\left(E_s \varepsilon'_s,\; f_y\right).$$

If $\varepsilon'_s < \varepsilon_{ty} = f_y/E_s$, substituting $f'_s = E_s \varepsilon_{cu}(1 - d'/c)$ produces a quadratic equation in $c$ whose positive root yields the exact neutral-axis depth, and nominal moment follows by summing moments about the tension steel centroid:

$$M_n = C_c\left(d - \frac{a}{2}\right) + C_s\left(d - d'\right).$$

For a monolithic cast-in-place **T-beam** with effective flange width $b_f$, flange thickness $h_f$, and web width $b_w$, first test rectangular-flange equilibrium $a_f = A_s f_y / (0.85 f'_c b_f)$. If $a_f \le h_f$, the compression zone lies entirely inside the flange and behaves identically to a rectangular beam of width $b_f$. If $a_f > h_f$, the compression block penetrates the web; splitting equilibrium into overhanging flange wings $C_{cf} = 0.85 f'_c (b_f - b_w) h_f$ and web strip $C_{cw} = 0.85 f'_c b_w a$ solves $a = (A_s f_y - C_{cf})/(0.85 f'_c b_w)$ and yields:

$$M_n = C_{cf}\left(d - \frac{h_f}{2}\right) + C_{cw}\left(d - \frac{a}{2}\right).$$

### 3.2 Strain-Compatibility Net Tensile Strain, Balanced Ratio, and $\phi(\varepsilon_t)$ Transition

Because plane sections remain plane, the neutral-axis ratio $c/d_t$ maps bijectively onto net tensile strain $\varepsilon_t$ in the extreme tension steel layer:

$$\frac{c}{d_t} = \frac{\varepsilon_{cu}}{\varepsilon_{cu} + \varepsilon_t} \implies \varepsilon_t = \varepsilon_{cu}\left(\frac{d_t - c}{c}\right).$$

Setting $\varepsilon_t = \varepsilon_{ty} = f_y/E_s$ locates the balanced condition where concrete crushes simultaneously with first tension yielding, defining the balanced reinforcement ratio for a singly reinforced rectangular beam:

$$\rho_b = \frac{0.85 \beta_1 f'_c}{f_y}\left(\frac{\varepsilon_{cu}}{\varepsilon_{cu} + \varepsilon_{ty}}\right).$$

To prevent sudden brittle compression crushing without flexural cracking warning, strength reduction factor $\phi(\varepsilon_t)$ ramps linearly across the transition interval $\varepsilon_{ty} < \varepsilon_t < 0.005$:

$$\phi(\varepsilon_t) = \begin{cases} 0.65, & \varepsilon_t \le \varepsilon_{ty}, \\[4pt] 0.65 + 0.25\,\dfrac{\varepsilon_t - \varepsilon_{ty}}{0.005 - \varepsilon_{ty}}, & \varepsilon_{ty} < \varepsilon_t < 0.005, \\[8pt] 0.90, & \varepsilon_t \ge 0.005. \end{cases}$$

For Grade 420 steel ($f_y = 420\text{ MPa}$, $E_s = 200{,}000\text{ MPa}$, $\varepsilon_{ty} = 0.00210$), full tension-controlled ductility ($\varepsilon_t \ge 0.005$) requires $c/d_t \le 0.003/(0.003 + 0.005) = 0.375$. Adding excess tension steel beyond $c/d_t = 0.375$ yields diminishing gains in $\phi M_n$ because $\phi$ drops rapidly even as nominal $M_n$ rises slowly.

### 3.3 Diagonal-Tension Ritter–Mörsch Truss Shear Derivation

In a cracked reinforced concrete web carrying shear force $V$, principal stresses near the neutral axis rotate to $\pm 45^\circ$, cracking concrete along angle $\theta$ (idealized as $\theta = 45^\circ$ in baseline design). Cutting a free-body diagram along an inclined crack spanning horizontal length $z \cot\theta$ (with internal flexural lever arm approximated by $z \approx d$), vertical equilibrium across the crack sums concrete resistance $V_c$ plus the tension forces of $n_s = (d \cot\theta)/s$ vertical stirrups crossing the crack:

$$V_s = n_s\,A_v f_{yt} = \frac{A_v f_{yt}\,d \cot\theta}{s} \xrightarrow{\theta = 45^\circ} \frac{A_v f_{yt}\,d}{s}.$$

Simultaneously, the diagonal concrete compression struts between parallel cracks carry compressive force $D_{\text{strut}} = V_s / \sin\theta$ across perpendicular width $b_w d \cos\theta$, generating average diagonal strut compressive stress:

$$\sigma_{2,\text{strut}} = \frac{V_s}{b_w d \sin\theta \cos\theta} = \frac{2 V_s}{b_w d} \quad (\theta = 45^\circ).$$

Because transverse tensile strain across cracked web concrete softens concrete compressive strength well below $f'_c$, capping nominal truss resistance at $V_{s,\max} = 0.66\sqrt{f'_c}\,b_w d$ bounds diagonal strut stress safely below cracked web crushing.

## 4. Worked Example: Ductile Flexure, Transition-Zone Beam, and Stirrup Spacing

1. **Tension-controlled flexure and shear:** Consider a rectangular beam with $b = b_w = 350\text{ mm}$, $d = 520\text{ mm}$, $A_s = 2000\text{ mm}^2$ ($f_y = 420\text{ MPa}$), and $f'_c = 30.0\text{ MPa}$ ($\beta_1 = 0.85$):
   - Stress block and ductility: $a = \frac{2000 \times 420}{0.85 \times 30.0 \times 350} = 94.12\text{ mm}$, $c = 94.12 / 0.85 = 110.73\text{ mm}$, and $\varepsilon_t = 0.003(520 - 110.73)/110.73 = 0.01109 \ge 0.005$ (tension-controlled, $\phi = 0.90$).
   - Design moment: $\phi M_n = 0.90(2000)(420)(520 - 47.06)\times 10^{-6} = 357.54\text{ kN}\cdot\text{m}$.
   - Shear stirrups at $V_u = 280.0\text{ kN}$: $V_c = 0.17\sqrt{30.0}(350)(520)\times 10^{-3} = 169.47\text{ kN}$, $V_s = 280.0/0.75 - 169.47 = 203.86\text{ kN}$; with $A_v = 142\text{ mm}^2$ and $f_{yt} = 420\text{ MPa}$, theoretical spacing is $s = \frac{142 \times 420 \times 520}{203{,}860} = 152.1\text{ mm}$ ($\le d/2 = 260\text{ mm}$).
2. **Transition-zone check:** For a heavily reinforced rectangular beam ($b = 300\text{ mm}$, $d = 460\text{ mm}$, $A_s = 3200\text{ mm}^2$, $f_y = 420\text{ MPa}$, $E_s = 200{,}000\text{ MPa}$, $f'_c = 28.0\text{ MPa}$, $\beta_1 = 0.85$), $a = 188.24\text{ mm}$, $c = 221.45\text{ mm}$, and $\varepsilon_t = 0.003232 \in (0.00210, 0.005)$. Linear interpolation reduces $\phi$ to $0.65 + 0.25(0.001132/0.00290) = 0.7475$, yielding $\phi M_n = 0.7475(491.75) = 367.6\text{ kN}\cdot\text{m}$.

## 5. Quantitative Scaling & Regime Comparison Table

| RC Behavior Regime | Controlling Parameter | Governing Scaling Law | Structural Failure Signature |
| --- | --- | --- | --- |
| Tension-controlled flexure | $\varepsilon_t \ge 0.005$ ($c/d_t \le 0.375$) | $\phi = 0.90$, $M_n \approx A_s f_y (d - a/2)$ | Large ductile steel yielding and wide visible flexural cracks before crushing |
| Transition-zone flexure | $\varepsilon_{ty} < \varepsilon_t < 0.005$ | $\phi = 0.65 + 0.25\frac{\varepsilon_t - \varepsilon_{ty}}{0.005 - \varepsilon_{ty}}$ | Limited post-yield warning; reduced $\phi$ penalizes over-reinforcement |
| Compression-controlled flexure | $\varepsilon_t \le \varepsilon_{ty}$ | $\phi = 0.65$, $f_s = E_s \varepsilon_t < f_y$ | Sudden explosive concrete crushing without tension-steel yielding |
| T-beam flange vs. web regime | $a_f \le h_f$ vs. $a_f > h_f$ | Rectangular width $b_f$ vs. $C_{cf} + C_{cw}$ | Flange width lowers $a$, increasing lever arm and ductility |
| Moderate shear truss | $V_s \le 0.33\sqrt{f'_c}\,b_w d$ | $s \le \min(A_v f_{yt} d / V_s,\, d/2,\, 600\text{ mm})$ | Stirrup yielding governs ductile diagonal-tension behavior |
| High shear / strut crushing cap | $V_s > 0.66\sqrt{f'_c}\,b_w d$ | Redesign web ($b_w, d$, or $f'_c$) | Concrete diagonal compression strut crushes before stirrups yield |

## 6. Model Breakdown & Field Confounders

Plane-section Whitney flexure and $45^\circ$ truss shear models break down under four field confounders:
1. **Size effect in deep and lightly reinforced shear members:** In wide slabs or deep beams without minimum stirrups, wider diagonal cracks reduce aggregate interlock across crack faces, causing empirical $V_c$ to scale down roughly as $(1 + d/d_0)^{-1/2}$ rather than linearly with $d$.
2. **Disturbed D-regions and deep-beam arching:** Within distance $\sim d$ of concentrated loads, corbels, or beam openings, Bernoulli plane sections fail and loads travel directly via compression struts and tension ties (requiring strut-and-tie modeling rather than sectional $V_c + V_s$).
3. **Bar development, anchorage slip, and combined torsion–shear:** Full steel stress $f_y$ requires adequate embedment length $l_d$; inadequate hooks or lap splices trigger bond-splitting failure below $M_n$, while eccentric spandrel beams generate circulatory torsional shear that compounds vertical stirrup demand.
4. **Non-operational scope boundaries:** All concrete beams, material strengths, and stirrup calculations above are synthetic instructional models; PE structural stamping, municipal building permits, seismic detailing approvals, and construction shop drawings are strictly excluded.
