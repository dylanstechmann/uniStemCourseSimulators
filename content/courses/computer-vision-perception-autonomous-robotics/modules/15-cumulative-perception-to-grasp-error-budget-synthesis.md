# Cumulative Synthesis: Coupled Perception-to-Grasp Error Budget & Motion-Timing Balance

## Learning aims

Autonomous robotic manipulation failures rarely happen because a single isolated equation fails on its own; they emerge because adjusting one physical hardware or software dial—camera standoff height $Z$, stereo baseline $B$, visual clutter inlier fraction $w$, visual-servo gain $\lambda$, corridor gap $W_{\mathrm{gap}}$, or batch size $N_{\mathrm{batch}}$—pushes five tightly coupled perception, compute, control, collision-clearance, and economic constraints in conflicting directions. Raising an overhead stereo bar by twenty-five percent to expand deck field of view leaves RANSAC latency, IBVS framing, and hardware BOM untouched while inflating stereo depth uncertainty by more than fifty-six percent. Conversely, pushing an aggressive visual-servo gain to shave milliseconds off settling time invites frame-to-frame instability whenever stereo depth bias shifts $\rho_Z = \hat{Z}/Z$ above unity.

This cumulative synthesis unifies the entire fourteen-week curriculum into one coupled perception-to-grasp and motion-timing balance. You will rank the exact scaling exponents governing every link, derive coupled variance-share sensitivity identities and standoff-versus-occlusion Pareto trade-offs, trace quantitative perturbations across baseline rehearsal cell `R_CELL_1`, and prove how a single zero-BOM mechanical gantry adjustment rescues failing evaluation candidate `P_CELL_1`. All models are original synthetic teaching formulations developed with AI assistance for personal hobby and STEM learning; they confer no physical robot ISO-10218 safety certification, live actuator authorization, clinical automation claims, academic credit, or HR credentialing.

## One coupled chain from photon arrival to verified labware placement

Trace the complete end-to-end engineering balance of an autonomous desktop microplate transfer cell across five coupled mathematical links:

1. **Optics, stereo triangulation, fiducial registration, and quadrature 3D grasp budget:**
   $$
   \varepsilon_{\mathrm{lat}} = \frac{1000\, Z\, e_{\mathrm{rms}}}{f}, \qquad \delta z = \frac{1000\, Z^2\, \delta d}{f\, B}, \qquad \varepsilon_{\mathrm{reg}} = L_{\mathrm{ext}}\, \sigma_\psi \times 10^{-3},
   $$
   $$
   \varepsilon_{\mathrm{grasp}} = \sqrt{\varepsilon_{\mathrm{lat}}^2 + \delta z^2 + \varepsilon_{\mathrm{reg}}^2 + \varepsilon_{\mathrm{arm}}^2}.
   $$
2. **Robust feature-to-pose RANSAC latency ($s = 4$, $p = 0.99$):**
   $$
   N_{\mathrm{req}} = \frac{\ln(1 - p)}{\ln\!\left(1 - w^s\right)} \approx -\ln(1 - p)\, w^{-s}, \qquad t_{\mathrm{RANSAC}} = N_{\mathrm{req}}\, \tau_{\mathrm{iter}}.
   $$
3. **Closed-loop discrete IBVS convergence and depth-mismatch coupling:**
   $$
   t_s = \frac{1}{\lambda}\ln\!\left(\frac{e_0}{e_{\mathrm{tol}}}\right), \qquad \eta_{\mathrm{IBVS}} = \lambda \left(\frac{\hat{Z}}{Z}\right) T_s = \lambda\, \rho_Z\, T_s \le 1.00.
   $$
4. **C-space clearance, sampling complexity, and trapezoidal trajectory timing:**
   $$
   c_{\mathrm{margin}} = \frac{W_{\mathrm{gap}}}{2} - r_{\mathrm{rob}}, \qquad N_{\mathrm{hit}} \approx \frac{-\ln(1 - p_{\mathrm{hit}})}{p_{\mathrm{pass}}}, \qquad T_{\mathrm{move}} = \frac{\Delta s}{v_{\max}} + \frac{v_{\max}}{a_{\max}}.
   $$
5. **Open-hardware yield-adjusted BOM amortization:**
   $$
   c_{\mathrm{unit}} = \frac{C_{\mathrm{fix}}}{N_{\mathrm{batch}}} + \frac{c_{\mathrm{var}}}{Y}, \qquad F_{\mathrm{cost}} = \frac{P_{\mathrm{buy}}}{c_{\mathrm{unit}}}.
   $$

Inspect the **hierarchy of scaling exponents** dictating which knobs dominate system margins around any nominal operating point:
- **Inlier fraction $w$ carries exponent $-s$ ($-4$ for P4P/homography, $-8$ for 8-point Fundamental)** inside RANSAC compute latency! Losing half of matched features to partial wrist occlusion or specular glare multiplies compute latency more than sixteenfold for $s = 4$ and $256\times$ for $s = 8$.
- **Camera standoff distance $Z$ carries exponent $+2$** in stereo depth uncertainty ($\delta z \propto Z^{+2}$) and exponent $+1$ in monocular lateral error ($\varepsilon_{\mathrm{lat}} \propto Z^{+1}$)—making gantry mounting height the single highest-leverage geometric dial in overhead 3D perception.
- **Focal-baseline product $f B$ carries exponent $-1$** in $\delta z$ while simultaneously raising the near-field blind range $z_{\min} = f B / d_{\max}$ linearly with exponent $+1$.
- **Depth-estimate ratio $\rho_Z = \hat{Z}/Z$, servo gain $\lambda$, frame period $T_s$, and yield inverse $Y^{-1}$** enter linearly, yet couple directly across links: stereo depth bias inside Link 1 feeds $\rho_Z$ directly into Link 3's IBVS stability margin!

## Derivation: variance-share elasticity and coupled perception-control Pareto limits

### 1. Quadrature variance-share elasticity of 3D grasp error

Suppose one error component $u_k$ (for instance, stereo depth error $\delta z$) changes by small fractional perturbation $\epsilon_k = \Delta u_k / u_k$ while the remaining quadrature error terms stay fixed. Differentiating $\varepsilon_{\mathrm{grasp}}^2 = \sum_i u_i^2$ yields the exact **local log-sensitivity (elasticity)** of combined grasp error with respect to component $u_k$:

$$
2\,\varepsilon_{\mathrm{grasp}}\, d\varepsilon_{\mathrm{grasp}} = 2\, u_k\, du_k \implies \frac{d\varepsilon_{\mathrm{grasp}} / \varepsilon_{\mathrm{grasp}}}{du_k / u_k} = \frac{u_k^2}{\varepsilon_{\mathrm{grasp}}^2} = S_k.
$$

The fractional elasticity of combined grasp error with respect to component $u_k$ equals its exact **variance share** $S_k = u_k^2 / \varepsilon_{\mathrm{grasp}}^2$! This theorem carries an immediate engineering lesson for upgrading robotic workcells: if stereo depth error accounts for $97.6\%$ of total grasp variance while manipulator repeatability accounts for only $0.5\%$ (as in `P_CELL_1` below), spending thousands of currency units to replace a $0.25\ \mathrm{mm}$ desktop arm with a $0.02\ \mathrm{mm}$ industrial arm improves total 3D grasp accuracy by less than $0.3\%$—a complete waste of budget! Conversely, cutting the dominant variance driver $\delta z$ by $4\times$ transforms the entire error budget overnight.

### 2. Coupled standoff-height elasticity when both $\varepsilon_{\mathrm{lat}}(Z)$ and $\delta z(Z)$ depend on $Z$

Because raising camera height $Z \to (1 + \epsilon_Z) Z$ scales $\varepsilon_{\mathrm{lat}} \propto Z^1$ and $\delta z \propto Z^2$ simultaneously while leaving $\varepsilon_{\mathrm{reg}}$ and $\varepsilon_{\mathrm{arm}}$ fixed, differentiate $\varepsilon_{\mathrm{grasp}}^2(Z)$ with respect to $Z$:

$$
\frac{d\ln \varepsilon_{\mathrm{grasp}}}{d\ln Z} = 1 \cdot S_{\mathrm{lat}} + 2 \cdot S_{\delta z}.
$$

When stereo depth already dominates ($S_{\delta z} \to 1$), total 3D grasp error climbs nearly quadratically ($\propto Z^2$); when a wide baseline makes $\delta z$ negligible ($S_{\mathrm{lat}} \to 1$), grasp error scales linearly ($\propto Z^1$).

### 3. Coupled perception-speed-stability trade-off

Consider an engineer trying to speed up pick-and-place throughput by increasing frame rate or raising IBVS gain $\lambda$ to shorten visual settling time $t_s = \ln(e_0 / e_{\mathrm{tol}}) / \lambda$. Requiring monotonic discrete convergence $\eta_{\mathrm{IBVS}} = \lambda \rho_Z T_s \le 1$ caps maximum safe gain at $\lambda \le 1 / (\rho_Z T_s)$, which imposes a hard **minimum monotonic visual settling time**:

$$
t_{s,\min} = \rho_Z\, T_s\, \ln\!\left(\frac{e_0}{e_{\mathrm{tol}}}\right).
$$

Improving stereo calibration to reduce worst-case depth-bias ratio $\rho_Z$ from $1.60$ down to $1.15$ or cutting camera frame period $T_s$ from $0.040\ \mathrm{s}$ ($25\ \mathrm{Hz}$) to $0.020\ \mathrm{s}$ ($50\ \mathrm{Hz}$)—provided $t_{\mathrm{RANSAC}}$ still fits comfortably inside $T_s$!—directly lowers $t_{s,\min}$ without sacrificing closed-loop stability.

## Fully worked example

Trace three coupled perturbations on baseline rehearsal cell **`R_CELL_1`** ($\varepsilon_{\mathrm{lat}} = 0.200\ \mathrm{mm}$, $\delta z = 0.889\ \mathrm{mm}$, $\varepsilon_{\mathrm{reg}} = 0.300\ \mathrm{mm}$, $\varepsilon_{\mathrm{arm}} = 0.250\ \mathrm{mm}$, $\varepsilon_{\mathrm{grasp}} = 0.991\ \mathrm{mm}$, $t_{\mathrm{RANSAC}} = 8.56\ \mathrm{ms}$, $\eta_{\mathrm{IBVS}} = 0.400$, $c_{\mathrm{margin}} = 20.0\ \mathrm{mm}$, $T_{\mathrm{move}} = 1.70\ \mathrm{s}$, $F_{\mathrm{cost}} = 4.00\ \text{fold}$) and verify the single-knob rescue of **`P_CELL_1`**:

1. **Perturbation A — $+25\%$ camera standoff increase on `R_CELL_1` ($Z = 0.80 \to 1.00\ \mathrm{m}$):**
   - Monocular lateral error grows $+25.0\%$ to $\varepsilon_{\mathrm{lat}}' = 0.200 \times 1.25 = 0.250\ \mathrm{mm}$.
   - Stereo depth uncertainty jumps by $1.25^2 = 1.5625$ ($+56.25\%$) from $0.889\ \mathrm{mm}$ to $\delta z' = 1.389\ \mathrm{mm}$!
   - Combined 3D grasp error climbs $+47.7\%$ from $0.991\ \mathrm{mm}$ to
     $$
     \varepsilon_{\mathrm{grasp}}' = \sqrt{0.250^2 + 1.389^2 + 0.300^2 + 0.250^2} = \sqrt{2.1443} = 1.464\ \mathrm{mm} \le 2.50\ \mathrm{mm}.
     $$
   `R_CELL_1` still passes Link 1, yet stereo depth variance share jumps from $80.4\%$ to $90.0\%$!

2. **Perturbation B — Partial occlusion halving RANSAC inlier ratio on `R_CELL_1` ($w = 0.50 \to 0.25$):**
   - Required $99\%$ P4P iterations skyrocket $16.49\times$ from $71.36$ to $1176.62$, exploding compute latency from $8.56\ \mathrm{ms}$ to
     $$
     t_{\mathrm{RANSAC}}' = 1176.62 \times 0.12 = 141.19\ \mathrm{ms} \gg 20.0\ \mathrm{ms}!
     $$
   Not only does Link 2 fail catastrophically, the $141\ \mathrm{ms}$ stall forces effective frame period $T_s$ from $40\ \mathrm{ms}$ past $150\ \mathrm{ms}$, coupling straight into Link 3 and pushing $\eta_{\mathrm{IBVS}} = 8.0(1.25)(0.15) = 1.50 > 1.00$ into oscillatory visual servoing!

3. **Single-variable rescue of failing evaluation candidate `P_CELL_1`:**
   - In `assignments/capstone-candidates.csv`, `P_CELL_1` ($f = 1200\ \mathrm{px}$, $B = 0.120\ \mathrm{m}$, $Z = 1.60\ \mathrm{m}$) already passes Links 2 ($5.76\ \mathrm{ms}$), 3 ($0.384$), 4 ($22.5\ \mathrm{mm}$, $1.70\ \mathrm{s}$), and 5 ($4.43\ \text{fold}$), failing *solely* on Link 1 because $Z = 1.60\ \mathrm{m}$ inflates $\delta z = 3.556\ \mathrm{mm}$ ($97.6\%$ of variance!) and $\varepsilon_{\mathrm{grasp}} = 3.599\ \mathrm{mm} > 2.50\ \mathrm{mm}$.
   - Lowering the stereo gantry mount from $Z = 1.60\ \mathrm{m}$ down to $Z = 0.80\ \mathrm{m}$ leaves Links 2–5 completely intact, halves $\varepsilon_{\mathrm{lat}}$ ($0.400 \to 0.200\ \mathrm{mm}$), and slashes $\delta z$ fourfold ($3.556 \to 0.889\ \mathrm{mm}$):
     $$
     \varepsilon_{\mathrm{grasp,fix}} = \sqrt{0.200^2 + 0.889^2 + 0.300^2 + 0.250^2} = 0.991\ \mathrm{mm} \le 2.50\ \mathrm{mm},
     $$
     converting `P_CELL_1` into a clean five-link pass with zero added hardware BOM cost! (Provided the $0.80\ \mathrm{m}$ mount still covers the required deck FOV and clears the arm's vertical travel envelope.)

## What coupled synthesis establishes and what it leaves unverified

Coupled algebraic synthesis proves dimensional consistency, reveals high-exponent variance bottlenecks ($w^{-4}$, $Z^{+2}$), and stops narrow component upgrades from wasting engineering effort. It explicitly does *not* verify full 3D multi-link swept-volume collisions, non-Gaussian outlier distributions from transparent labware reflections, dynamic joint vibration settling, electrical/mechanical E-stop reliability, or physical human-robot collision forces. All coupled models here remain synthetic educational exercises carrying zero ISO-10218 physical safety certification, live actuator authorization, or clinical laboratory approval.
