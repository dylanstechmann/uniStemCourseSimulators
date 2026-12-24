# Cumulative Synthesis: Coupled Cutting-Deflection-Thermal-Tolerance-Cost Fabrication Balance

## Learning aims

Precision manufacturing failures rarely stem from one isolated textbook formula failing on its own; they erupt because turning a single design or shop-floor dial—tool stickout $L_o$, flexure blade thickness $t_f$, cutting speed $V_c$, Abbe offset $L_{\mathrm{Abbe}}$, or batch size $N_{\mathrm{batch}}$—pushes five coupled mechanical, geometric, statistical, and economic constraints in conflicting directions. Extending an end mill to clear a tall fixture clamp leaves spindle power completely unchanged yet magnifies cantilever wall taper by $L_o^3$ and sabotages both bore capability and assembly positioning budgets. Thickening a monolithic flexure blade to raise natural frequency increases stiffness by $t_f^3$ while eroding yield safety factor and inflating required actuator preload. This cumulative synthesis unites the entire course into one coupled fabrication balance, derives exact perturbation exponents and Pareto trade-off laws, and audits a full perturbation trace on rehearsal stage `R_STAGE_1`.

## One coupled chain from CNC toolpath to calibrated open-hardware assembly

Trace every governing link of a precision machined open-hardware translation stage from raw aluminum billet to verified bench operation:

1. **Machining kinematics, power, and static tool deflection:**
   $$
   N = \frac{1000\, V_c}{\pi D}, \qquad v_f = N\, z\, f_z, \qquad \mathrm{MRR} = \frac{w\, d\, v_f}{1000}, \qquad P_m = \frac{u_c\, \mathrm{MRR}}{60\,\eta_m}, \qquad \delta_{\mathrm{tool}} = \frac{64\,(0.50 F_t)\, L_o^3}{3\pi\, E_{\mathrm{tool}}\, (0.80 D)^4}.
   $$
2. **Tool life, kinematic surface finish, and chatter boundary:**
   $$
   T = \left(\frac{C}{V_c}\right)^{1/n}, \qquad R_a = \frac{f^2}{32\, r}, \qquad b_{\mathrm{lim}} = \frac{2\, k_{\mathrm{eff}}\, \zeta(1 + \zeta)}{K_s}.
   $$
3. **Monolithic flexure elasticity, stress, and dynamics:**
   $$
   k_x = n_b\,\frac{E_f\, b_f\, t_f^3}{L_f^3}, \qquad \sigma_{\mathrm{max}} = \frac{3\, E_f\, t_f\, \Delta x_{\mathrm{req}}}{L_f^2}, \qquad \mathrm{SF}_{\mathrm{flex}} = \frac{\sigma_y}{\sigma_{\mathrm{max}}}, \qquad f_n = \frac{1}{2\pi}\sqrt{\frac{k_x}{m}}.
   $$
4. **Precision geometric-thermal error budget and statistical capability:**
   $$
   \varepsilon_{\mathrm{RSS}} = \sqrt{\left(L_{\mathrm{Abbe}}\,\theta\right)^2 + \left(\Delta\alpha\, L_{\mathrm{th}}\,\Delta T\right)^2 + \delta_{\mathrm{tool}}^2 + u_{\mathrm{CMM}}^2}, \qquad C_{pk} = \frac{T_{\mathrm{bore}} - |\Delta\mu|}{3\,\sigma_p}.
   $$
5. **Open-hardware yield-adjusted amortization:**
   $$
   c_{\mathrm{unit}} = \frac{C_{\mathrm{fix}}}{N_{\mathrm{batch}}} + \frac{c_{\mathrm{var}}}{Y}, \qquad F_{\mathrm{cost}} = \frac{P_{\mathrm{buy}}}{c_{\mathrm{unit}}}.
   $$

Inspect the hierarchy of **scaling exponents** governing perturbations around any nominal design point:
- Cutter diameter $D$ carries exponent $-4$ in static tool deflection ($\delta_{\mathrm{tool}} \propto D^{-4}$ at fixed radial load), making tool diameter selection the single sharpest geometric rigidity knob on a 3-axis mill.
- Cutter stickout $L_o$ and flexure blade thickness $t_f$ carry cubic exponents ($\delta_{\mathrm{tool}} \propto L_o^{+3}$, $k_x \propto t_f^{+3}$, $k_x \propto L_f^{-3}$), meaning small shop-floor deviations produce amplified mechanical responses.
- Taylor cutting speed carries exponent $-1/n \approx -4$ in carbide tool life ($T \propto V_c^{-4}$), while feed carries exponent $+2$ in surface roughness ($R_a \propto f^2$).
- Abbe offset $L_{\mathrm{Abbe}}$, temperature swing $\Delta T$, and yield $Y$ enter linearly ($\varepsilon_{\mathrm{Abbe}} \propto L_{\mathrm{Abbe}}$, $\Delta L_{\mathrm{th}} \propto \Delta T$, $c_{\mathrm{var}}/Y \propto Y^{-1}$), yet still dominate budgets whenever their baseline magnitudes are large.

## Derivation: coupled sensitivity perturbations and design Pareto identities

### 1. Monolithic flexure stiffness-versus-stress Pareto conflict

Optical engineers simultaneously crave high stage stiffness $k_x$ (for high natural frequency $f_n$ and resistance to bench vibrations) and low root bending stress $\sigma_{\mathrm{max}}$ (for generous yield and fatigue safety factor $\mathrm{SF}_{\mathrm{flex}}$ across stroke $\Delta x$). If a designer attempts to stiffen an existing flexure simply by thickening its blades $t_f \to (1 + \epsilon_t) t_f$, stiffness climbs by $(1 + \epsilon_t)^3$ while bending stress rises linearly by $(1 + \epsilon_t)$, directly penalizing $\mathrm{SF}_{\mathrm{flex}}$!

To see which geometric levers break that conflict cleanly, solve the stiffness equation $k_x = n_b E_f b_f t_f^3 / L_f^3$ for blade thickness $t_f$:

$$
t_f = L_f\left(\frac{k_x}{n_b\, E_f\, b_f}\right)^{1/3}.
$$

Substitute $t_f$ directly into the peak bending stress formula $\sigma_{\mathrm{max}} = 3 E_f t_f \Delta x / L_f^2$:

$$
\sigma_{\mathrm{max}} = \frac{3\, E_f\, \Delta x}{L_f}\left(\frac{k_x}{n_b\, E_f\, b_f}\right)^{1/3} = \frac{3\,\Delta x}{L_f}\left(\frac{E_f^2\, k_x}{n_b\, b_f}\right)^{1/3}.
$$

Study that coupled Pareto identity carefully! At a **fixed required stiffness $k_x$ and fixed required stroke $\Delta x$**:
- **Lengthening the blade $L_f$** (while increasing $t_f$ proportionally so $t_f / L_f$ stays constant!) keeps stiffness $k_x$ strictly unchanged while cutting bending stress as $L_f^{-1}$!
- **Widening the blade depth $b_f$** (making the monolithic block taller along the non-bending axis while slightly thinning $t_f$) lowers bending stress as $b_f^{-1/3}$ at identical stiffness!
- **Switching to a lower-modulus, higher-yield alloy** (higher $\sigma_y / E_f^{2/3}$, such as 7075-T6 aluminum or Ti-6Al-4V over mild steel) boosts safety factor dramatically at fixed $k_x$!

### 2. Coupled machining-deflection-to-error-budget amplification

In Link 3, static end-mill deflection $\delta_{\mathrm{tool}}$ feeds directly into $\varepsilon_{\mathrm{RSS}}$ as $\delta_{\mathrm{tool}}^2$. Whenever $\delta_{\mathrm{tool}}$ starts small compared with Abbe and thermal terms (as in `R_STAGE_1`, where $\delta_{\mathrm{tool}} = 0.89\ \mu\mathrm{m}$ versus $\Delta L_{\mathrm{th}} = 5.52\ \mu\mathrm{m}$), a $+20\%$ stickout bump barely budges $\varepsilon_{\mathrm{RSS}}$. By stark contrast, once long stickout drives $\delta_{\mathrm{tool}}$ past Abbe and thermal errors (as in `P_STAGE_1`, where $L_o = 52\ \mathrm{mm}$ produces $\delta_{\mathrm{tool}} = 97.8\ \mu\mathrm{m}$), tool deflection captures $99.6\%$ of total positioning variance—meaning a single setup fix (clamping the cutter deeper into the collet!) simultaneously repairs *both* Link 1 and Link 3 without changing a single CAD dimension on the stage!

## Fully worked example

Trace coupled perturbations on baseline rehearsal stage **`R_STAGE_1`** ($P_m = 189.08\ \mathrm{W}$, $\delta_{\mathrm{tool}} = 0.890\ \mu\mathrm{m}$, $k_x = 51.75\ \mathrm{N/mm}$, $\sigma_{\mathrm{max}} = 103.50\ \mathrm{MPa}$, $\mathrm{SF}_{\mathrm{flex}} = 2.667$, $\varepsilon_{\mathrm{RSS}} = 7.78\ \mu\mathrm{m}$, $C_{pk} = 1.630$, $F_{\mathrm{cost}} = 4.00\ \text{fold}$) and verify the single-knob rescue of **`P_STAGE_1`**:

1. **Perturbation A — $+20\%$ cutter stickout drift on `R_STAGE_1` ($L_o = 25.0 \to 30.0\ \mathrm{mm}$):**
   - Spindle power remains strictly unchanged ($P_m' = 189.08\ \mathrm{W}$), illustrating why spindle-load meters miss stickout setup errors completely.
   - Static cantilever deflection jumps by $1.20^3 = 1.728$ ($+72.8\%$) from $0.890$ to $1.538\ \mu\mathrm{m}$ (still passing $\le 15.0\ \mu\mathrm{m}$).
   - Combined positioning budget shifts gently from $7.78$ to
     $$
     \varepsilon_{\mathrm{RSS}}' = \sqrt{4.80^2 + 5.52^2 + 1.538^2 + 2.50^2} = 7.88\ \mu\mathrm{m} \quad (+1.3\%).
     $$

2. **Perturbation B — $+15\%$ blade thickness undercut on `R_STAGE_1` ($t_f = 1.00 \to 1.15\ \mathrm{mm}$):**
   - Stage stiffness surges $+52.1\%$ to $k_x' = 51.75 \times 1.15^3 = 78.71\ \mathrm{N/mm}$, pushing required actuation force at $\Delta x = 0.80\ \mathrm{mm}$ from $41.40$ to $62.97\ \mathrm{N}$ (potentially stalling an undersized piezo or micrometer drive!).
   - Peak root bending stress increases $+15.0\%$ to $\sigma_{\mathrm{max}}' = 103.50 \times 1.15 = 119.03\ \mathrm{MPa}$, lowering safety factor $-13.0\%$ to $\mathrm{SF}_{\mathrm{flex}}' = 276.0 / 119.03 = 2.319$ (still safely above $2.00$, confirming robust margin).

3. **Single-variable rescue of failing candidate `P_STAGE_1`:**
   - As specified in `assignments/capstone-candidates.csv`, `P_STAGE_1` ($D = 8.0\ \mathrm{mm}$, $L_o = 52.0\ \mathrm{mm}$) fails Link 1 ($\delta_{\mathrm{tool}} = 97.82\ \mu\mathrm{m} > 15.0\ \mu\mathrm{m}$) and Link 3 ($\varepsilon_{\mathrm{RSS}} = 98.03\ \mu\mathrm{m} > 25.0\ \mu\mathrm{m}$) while already passing power ($945.4\ \mathrm{W}$), flexure ($\mathrm{SF}_{\mathrm{flex}} = 2.940$), capability ($C_{pk} = 1.704$), and cost ($4.44\ \text{fold}$).
   - Shortening cutter stickout from $L_o = 52.0\ \mathrm{mm}$ to $L_o = 22.0\ \mathrm{mm}$ leaves all other links untouched while slashing cantilever deflection by $(22.0 / 52.0)^3 = 0.07570$:
     $$
     \delta_{\mathrm{tool,fix}} = 97.82 \times \left(\frac{22.0}{52.0}\right)^3 = 7.40\ \mu\mathrm{m} \le 15.0\ \mu\mathrm{m},
     $$
     $$
     \varepsilon_{\mathrm{RSS,fix}} = \sqrt{3.50^2 + 4.60^2 + 7.40^2 + 2.50^2} = 9.72\ \mu\mathrm{m} \le 25.0\ \mu\mathrm{m},
     $$
     converting `P_STAGE_1` from a dual-failure design into a clean five-link pass with zero added BOM cost!

## What coupled synthesis establishes and what it leaves unverified

Coupled algebraic synthesis proves dimensional consistency, highlights high-exponent sensitivity bottlenecks, and prevents narrow local optimizations that break neighboring links. It explicitly does *not* verify multi-mode dynamic chatter lobes, nonlinear fillet fatigue life, residual-stress distortion in rolled 6061-T6 plate, real shop-floor G-code clearances, or machine-operator safety. Every calculation in this synthesis rests on synthetic teaching parameters and carries no CNC machine-safety authorization, production release approval, or structural sign-off.
