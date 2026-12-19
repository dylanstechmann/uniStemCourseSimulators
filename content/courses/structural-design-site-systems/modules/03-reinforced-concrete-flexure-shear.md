# Reinforced Concrete Flexural and Shear Design

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or construction detailing approval.

## 1. Whitney Stress Block and Ductile Strain Limits

At ultimate flexural capacity $M_n$ of a reinforced concrete beam (width $b$, effective depth $d$), concrete in the tension zone has cracked and carries zero flexural tension. Compression concrete stress at extreme fiber strain $\epsilon_{cu} = 0.003$ is nonlinear; the Whitney equivalent rectangular stress block replaces that curve with uniform stress $0.85 f'_c$ over depth $a = \beta_1 c$, where $c$ is neutral-axis depth and $\beta_1$ decreases from $0.85$ (for $f'_c \le 28\text{ MPa}$) toward $0.65$ in high-strength concrete because higher-strength mixes exhibit less plastic plateau. For a singly reinforced section with tension steel area $A_s$ yielding at $f_y$, horizontal force equilibrium $C_c = T_s$ gives:

$$a = \frac{A_s f_y}{0.85 f'_c b}, \qquad c = \frac{a}{\beta_1}, \qquad M_n = A_s f_y\left(d - \frac{a}{2}\right).$$

To ensure ductile yielding warning prior to brittle concrete crushing, net tensile steel strain $\epsilon_t = \epsilon_{cu}\frac{d - c}{c}$ must be evaluated. Sections with $\epsilon_t \ge 0.005$ are tension-controlled with strength reduction factor $\phi = 0.90$; compression-controlled sections ($\epsilon_t \le \epsilon_{ty} = f_y/E_s$) drop to $\phi = 0.65$, with a linear transition in between. When space limits beam depth so a singly reinforced section cannot reach $\phi M_n \ge M_u$ at $\epsilon_t \ge 0.005$, doubly reinforced beams add compression steel $A'_s$ at depth $d'$ (verifying $\epsilon'_s = 0.003(c - d')/c \ge \epsilon_{ty}$ before setting $f'_s = f_y$).

## 2. Diagonal Tension Shear and Stirrup Truss Equilibrium

Inclined principal tensile stresses near supports generate $45^\circ$ diagonal cracks once shear demand exceeds concrete web resistance. Using SI units ($f'_c, f_{yt}$ in $\text{MPa}$; $b_w, d, A_v$ in $\text{mm}, \text{mm}^2$), nominal shear resistance combines aggregate interlock / uncracked compression-zone concrete capacity $V_c$ and vertical stirrup truss resistance $V_s$ ($\phi_v = 0.75$):

$$V_c = 0.17\sqrt{f'_c}\,b_w d\text{ [N]}, \qquad V_s = \frac{V_u}{\phi_v} - V_c, \qquad s = \frac{A_v f_{yt} d}{V_s}.$$

Every diagonal crack must intercept at least one stirrup leg, capping theoretical spacing $s$ at $\min(d/2, 600\text{ mm})$ (tightened to $\min(d/4, 300\text{ mm})$ when $V_s > 0.33\sqrt{f'_c}\,b_w d$). Furthermore, $V_s$ cannot exceed $0.66\sqrt{f'_c}\,b_w d$ regardless of stirrup area because excessive shear reinforcement causes brittle diagonal compression-strut crushing in the concrete web before stirrups yield.

## 3. Worked Example: Singly Reinforced Flexure and Stirrup Spacing

Consider a rectangular beam with $b = b_w = 350\text{ mm}$, $d = 520\text{ mm}$, tension steel $A_s = 2000\text{ mm}^2$ ($f_y = 420\text{ MPa}$), and $f'_c = 30.0\text{ MPa}$ ($\beta_1 = 0.85$):
1. **Stress block and ductility:** $a = \frac{2000 \times 420}{0.85 \times 30.0 \times 350} = 94.12\text{ mm}$, so $c = 94.12 / 0.85 = 110.73\text{ mm}$ and $\epsilon_t = 0.003(520 - 110.73)/110.73 = 0.01109 \ge 0.005$ (tension-controlled, $\phi = 0.90$).
2. **Design moment:** $\phi M_n = 0.90(2000)(420)(520 - 47.06)\times 10^{-6} = 357.54\text{ kN}\cdot\text{m}$.
3. **Shear stirrups at $V_u = 280.0\text{ kN}$:** $V_c = 0.17\sqrt{30.0}(350)(520)\times 10^{-3} = 169.47\text{ kN}$, $V_s = 280.0/0.75 - 169.47 = 203.86\text{ kN}$, and with $A_v = 142\text{ mm}^2$, $f_{yt} = 420\text{ MPa}$, theoretical spacing is $s = \frac{142 \times 420 \times 520}{203{,}860} = 152.1\text{ mm}$ ($\le d/2 = 260\text{ mm}$).

## 4. Model Assumptions and Scope Boundaries

Whitney equilibrium assumes perfect steel–concrete bond, plane sections remaining plane, and adequate bar development length. Detailed anchorage hooks, torsion–shear interaction, and seismic confinement hoops require full design-code specification outside this synthetic course.
