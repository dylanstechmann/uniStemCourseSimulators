# Chromatographic Theory: Retention, Plate Height, van Deemter/Golay Equations, and Purnell Resolution

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Partitioning, Retention Factor, and Selectivity

Chromatography separates mixture components through differential thermodynamic partitioning between a stationary phase (volume $V_S$) and a flowing mobile phase (void volume $V_M$). An unretained tracer elutes at the dead time $t_0$ (or $t_M = L / u$, where $L$ is column length and $u$ is average linear mobile-phase velocity). An analyte eluting at retention time $t_R$ spends adjusted retention time $t_R' = t_R - t_0$ in the stationary phase. Its dimensionless **retention factor** $k'$ (also written $k$) equals:

$$k' = \frac{t_R - t_0}{t_0} = K\,\frac{V_S}{V_M},$$

where $K = C_S / C_M$ is the thermodynamic partition coefficient and $\beta_{\text{phase}} = V_M / V_S$ is the phase ratio. For two analytes with $k_2' > k_1'$, the thermodynamic **selectivity factor** (separation factor) is:

$$\alpha = \frac{k_2'}{k_1'} = \frac{t_{R,2} - t_0}{t_{R,1} - t_0} > 1.$$

Values of $k'$ between $1$ and $10$ balance resolution against analysis time and band dilution: below $k' = 1$, peaks crowd near the unretained solvent front; above $k' = 10$, bands broaden proportionally to $(1 + k')$ with rapidly diminishing resolution gain.

## 2. Theoretical Plates, van Deemter / Golay Equations, and Purnell Resolution

Even for a single pure component, a narrow injection band spreads into an approximately Gaussian peak of temporal standard deviation $\sigma_t$ (baseline tangent width $W = 4\sigma_t$ or half-height width $W_{1/2} = 2.3548\,\sigma_t$). Column efficiency is quantified by **theoretical plates** $N$ and **height equivalent to a theoretical plate (HETP)** $H$:

$$N = \left(\frac{t_R}{\sigma_t}\right)^2 = 16\left(\frac{t_R}{W}\right)^2 = 5.545\left(\frac{t_R}{W_{1/2}}\right)^2, \qquad H = \frac{L}{N} = \frac{\sigma_x^2}{L}.$$

In packed columns, three independent dispersion mechanisms sum into the **van Deemter equation** as a function of linear mobile-phase velocity $u$:

$$H(u) = A + \frac{B}{u} + C\,u,$$

where:
- **$A$ (eddy diffusion / multipath term):** arises from tortuous, unequal interstitial flow paths around packing particles ($A \approx 2\lambda_p d_p$). Open-tubular capillaries (GC or capillary LC) have no packing particles, so **$A = 0$** (the **Golay equation**, $H(u) = B/u + (C_M + C_S)u$).
- **$B/u$ (longitudinal axial diffusion):** molecules diffuse forward and backward along axial concentration gradients ($B = 2\gamma_{\text{tort}} D_M$). Slow velocity $u$ lengthens residence time and worsens axial diffusion.
- **$C u$ (resistance to mass transfer):** radial equilibration between mobile and stationary phases lags finite linear flow ($C = C_M + C_S$, scaling as $d_p^2 / D_M$ and $d_f^2 / D_S$). Fast flow outpaces radial diffusion and widens the band.

Combining plate efficiency $N$, retention $k_2'$, and selectivity $\alpha$ yields the **Purnell resolution equation** $R_s = \frac{\sqrt{N}}{4}\!\left(\frac{\alpha - 1}{\alpha}\right)\!\left(\frac{k_2'}{1 + k_2'}\right)$, where $R_s \ge 1.50$ achieves baseline separation ($< 0.2\%$ mutual overlap for equal-height Gaussian peaks).

## 3. First-Principles Derivation: Gaussian Plate Metrics, van Deemter Optimization, Knox Scaling, and Purnell Inversion

### 3.1 Gaussian Width Conversions and Variance-Additivity Origin of $H(u)$

Model an eluting peak by the normalized Gaussian profile $C(t) = C_{\max}\exp\!\left(-\frac{(t - t_R)^2}{2\sigma_t^2}\right)$.
1. **Half-height width ($W_{1/2}$):** Setting $C(t) / C_{\max} = \frac{1}{2}$ gives $\frac{(t - t_R)^2}{2\sigma_t^2} = \ln 2 \implies |t - t_R| = \sigma_t\sqrt{2\ln 2}$, so $W_{1/2} = 2\sqrt{2\ln 2}\,\sigma_t = 2.3548\,\sigma_t$. Squaring $t_R/\sigma_t$ yields $N = (2.3548)^2 (t_R/W_{1/2})^2 = (8\ln 2)(t_R/W_{1/2})^2 = 5.545\,(t_R/W_{1/2})^2$.
2. **Baseline tangent width ($W$):** The inflection points lie at $t = t_R \pm \sigma_t$, where the slope of $C(t)$ is $\mp \frac{C_{\max}}{\sigma_t} e^{-1/2}$. Drawing tangents from $(t_R \pm \sigma_t,\ C_{\max}e^{-1/2})$ down to $C = 0$ intersects the baseline at $t = t_R \pm 2\sigma_t$, proving $W = 4\sigma_t$ and $N = 16(t_R/W)^2$.

From random-walk statistics along column length $L$, spatial variance grows linearly with column length ($\sigma_x^2 = H L$) whenever local band-broadening mechanisms act independently: $\sigma_{x,\text{tot}}^2 = \sigma_{x,A}^2 + \sigma_{x,B}^2 + \sigma_{x,C}^2$. For axial diffusion over mobile-phase residence time $t_M = L/u$, Einstein's diffusion law gives $\sigma_{x,B}^2 = 2\gamma_{\text{tort}} D_M (L/u)$, so $\sigma_{x,B}^2 / L = B/u$. Meanwhile, radial mass-transfer lag over characteristic equilibration time $\tau_{\text{eq}} \propto d_p^2 / D_M$ generates axial step variance proportional to $(u\,\tau_{\text{eq}})^2$ over $L/(u\,\tau_{\text{eq}})$ steps, yielding $\sigma_{x,C}^2 / L = C\,u$. Summing the three independent variances per unit length gives $H(u) = A + B/u + C u$.

### 3.2 Calculus Minimization of van Deemter and Particle-Diameter Pressure Trade-Off

Differentiating $H(u) = A + B u^{-1} + C u$ with respect to linear velocity $u$ and verifying upward convexity ($d^2 H / du^2 = 2 B / u^3 > 0$ for all $u > 0$):

$$\frac{dH}{du} = -\frac{B}{u^2} + C = 0 \implies u_{\text{opt}} = \sqrt{\frac{B}{C}}.$$

Substituting $u_{\text{opt}}$ back into $H(u)$ demonstrates that at the optimum, axial diffusion and mass-transfer broadening contribute **equally** ($B/u_{\text{opt}} = C u_{\text{opt}} = \sqrt{BC}$):

$$H_{\min} = A + \frac{B}{\sqrt{B/C}} + C\sqrt{\frac{B}{C}} = A + 2\sqrt{B C}.$$

Now examine particle-size scaling via dimensionless reduced plate height $h = H/d_p$ and reduced velocity $\nu_{\text{red}} = u d_p / D_M$ (Knox form $h = A_K \nu_{\text{red}}^{1/3} + B_K/\nu_{\text{red}} + C_K \nu_{\text{red}}$). Since $A \propto d_p$, $B \propto D_M$ (independent of $d_p$), and $C \propto d_p^2 / D_M$:
- $H_{\min} \propto d_p$ (typically $2\text{–}3\,d_p$ for well-packed columns),
- $u_{\text{opt}} = \sqrt{B/C} \propto D_M / d_p$ increases as particles shrink!

However, laminar flow through a packed bed obeys the **Kozeny–Carman pressure-drop law**:

$$\Delta P = \frac{\phi_{\text{flow}}\,\eta\,L\,u}{d_p^2},$$

where $\eta$ is mobile-phase viscosity and $\phi_{\text{flow}} \approx 500\text{–}1000$ is the flow-resistance factor. At fixed column length $L$ operated at $u_{\text{opt}} \propto 1/d_p$, pressure scales as **$\Delta P \propto 1/d_p^3$** (halving $d_p$ from $5\ \mu\text{m}$ to $2.5\ \mu\text{m}$ raises $\Delta P$ by $8\times$ at fixed $L$, or by $4\times$ at fixed $N = L/H_{\min}$ while cutting run time $4\times$!)—explaining why sub-$2\ \mu\text{m}$ UHPLC demands $> 1000\text{ bar}$ pumps.

### 3.3 Exact Derivation of the Purnell Equation and Time-Optimal Retention $k_{2,\text{opt}}' = 2$

Start from the definition of resolution between two adjacent peaks $1$ and $2$ ($t_{R,2} > t_{R,1}$):

$$R_s = \frac{2\left(t_{R,2} - t_{R,1}\right)}{W_1 + W_2}.$$

For closely eluting critical pairs, $W_1 \approx W_2 \approx W_2 = 4 t_{R,2}/\sqrt{N}$. Substituting $t_{R,2} - t_{R,1} = t_0(k_2' - k_1')$ and $t_{R,2} = t_0(1 + k_2')$:

$$R_s = \frac{t_{R,2} - t_{R,1}}{W_2} = \frac{\sqrt{N}}{4}\left(\frac{t_0(k_2' - k_1')}{t_0(1 + k_2')}\right) = \frac{\sqrt{N}}{4}\left(\frac{k_2' - k_1'}{k_2'}\right)\left(\frac{k_2'}{1 + k_2'}\right).$$

Substituting $k_1' = k_2' / \alpha$ collapses $(k_2' - k_1')/k_2' = (\alpha - 1)/\alpha$, yielding the exact **Purnell equation**:

$$R_s = \frac{\sqrt{N}}{4}\left(\frac{\alpha - 1}{\alpha}\right)\left(\frac{k_2'}{1 + k_2'}\right).$$

Squaring and solving for the required plate count $N_{\text{req}}$ and column length $L_{\text{req}} = N_{\text{req}} H$ to hit a target resolution $R_s$ gives:

$$N_{\text{req}} = 16\,R_s^2\left(\frac{\alpha}{\alpha - 1}\right)^2\left(\frac{1 + k_2'}{k_2'}\right)^2, \qquad L_{\text{req}} = N_{\text{req}}\,H.$$

Finally, substitute $L_{\text{req}}$ into the elution time of the second peak, $t_{R,2} = \frac{L_{\text{req}}}{u}(1 + k_2')$:

$$t_{R,2} = \frac{16\,R_s^2\,H}{u}\left(\frac{\alpha}{\alpha - 1}\right)^2\,\frac{(1 + k_2')^3}{(k_2')^2}.$$

Minimizing $f(k') = (1 + k')^3 / (k')^2$ by setting $f'(k') = \frac{(1 + k')^2 (k' - 2)}{(k')^3} = 0$ proves a classic optimization theorem: at fixed $R_s$, $\alpha$, $H$, and $u$, **minimum analysis time occurs strictly at $k_{2,\text{opt}}' = 2$**!

## 4. Quantitative Scaling and Regime Comparison

| Chromatographic Regime | Plate Height Law | Scaling with $d_p$ or $u$ | Pressure / Time Cost | Optimal Design Lever |
| --- | --- | --- | --- | --- |
| Axial-diffusion limited ($u \ll u_{\text{opt}}$) | $H \approx A + B/u$ | $H$ rises as $1/u$ | Low $\Delta P$, long run time | Increase $u$ toward $u_{\text{opt}}$ |
| Optimal velocity ($u = u_{\text{opt}}$) | $H_{\min} = A + 2\sqrt{BC}$ | $H_{\min} \propto d_p$, $u_{\text{opt}} \propto D_M/d_p$ | Balanced $\Delta P$ and time | Shrink $d_p$ (if pump $\Delta P$ allows) |
| Mass-transfer limited ($u \gg u_{\text{opt}}$) | $H \approx A + C u$ | $H$ rises linearly with $u$ | High $\Delta P$, fast run time | Reduce $d_p$ (or use core-shell particles) |
| Open-tubular capillary (Golay) | $H = B/u + (C_M + C_S)u$ ($A = 0$) | $C_M \propto r_c^2 / D_M$ | Very low $\Delta P$ (allows $30\text{–}60\text{ m}$ GC) | Narrow bore $r_c$ + fast carrier ($\text{H}_2/\text{He}$) |
| Purnell resolution trade-off | $R_s = \frac{\sqrt{N}}{4}\frac{\alpha-1}{\alpha}\frac{k_2'}{1+k_2'}$ | $L_{\text{req}} \propto R_s^2 (\frac{\alpha}{\alpha-1})^2$ | Minimum $t_{R,2}$ at $k_2' = 2$ | Tune selectivity $\alpha$ before lengthening $L$ |

## 5. Worked Example: van Deemter Optimization and Purnell Trade-Off

Consider a synthetic packed column of length $L = 150.0\text{ mm}$ ($150{,}000\ \mu\text{m}$) with van Deemter parameters $A = 2.00\ \mu\text{m}$, $B = 2400\ \mu\text{m}^2/\text{s}$, and $C = 3.00\text{ ms}$ ($3.00 \times 10^{-3}\text{ s}$).

1. **Optimal velocity and minimum plate height:**
   $$u_{\text{opt}} = \sqrt{\frac{2400\ \mu\text{m}^2/\text{s}}{3.00 \times 10^{-3}\text{ s}}} = \sqrt{8.00 \times 10^5\ (\mu\text{m/s})^2} = 894.4\ \mu\text{m/s} = 0.8944\text{ mm/s}.$$
   At $u_{\text{opt}}$, $H_{\min} = 2.00 + 2\sqrt{2400 \times 3.00 \times 10^{-3}} = 2.00 + 5.367 = 7.367\ \mu\text{m}$, yielding $N_{\max} = 150{,}000 / 7.367 = 20{,}362$ plates.
2. **Operating at $u = 1.00\text{ mm/s}$ ($1000\ \mu\text{m/s}$):**
   $$H = 2.00 + \frac{2400}{1000} + (3.00 \times 10^{-3})(1000) = 2.00 + 2.40 + 3.00 = 7.40\ \mu\text{m}, \qquad N = \frac{150{,}000}{7.40} = 20{,}270\text{ plates}.$$
3. **Purnell resolution and required-length inversion:** For two synthetic analytes with $k_2' = 3.00$ and $\alpha = 1.12$ at $u = 1.00\text{ mm/s}$:
   $$R_s = \frac{\sqrt{20{,}270}}{4}\left(\frac{0.12}{1.12}\right)\left(\frac{3.00}{4.00}\right) = 35.593 \times 0.10714 \times 0.750 = 2.860.$$
   If selectivity dropped to $\alpha = 1.04$, $R_s$ would fall to $35.593 \times (0.04/1.04) \times 0.750 = 1.027 < 1.50$. Inverting Purnell shows that achieving $R_s = 1.50$ by lengthening the column alone demands $N_{\text{req}} = 16(1.50)^2(1.04/0.04)^2(4/3)^2 = 43{,}264$ plates—requiring $L_{\text{req}} = 43{,}264 \times 7.40\ \mu\text{m} = 320.2\text{ mm}$ ($2.13\times$ longer column, $2.13\times$ higher backpressure, and $2.13\times$ longer run time), whereas restoring selectivity $\alpha$ achieves baseline separation immediately without hardware penalties!

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Extra-column band broadening:** Total observed temporal variance adds independent non-column sources: $\sigma_{t,\text{obs}}^2 = \sigma_{t,\text{col}}^2 + \sigma_{t,\text{inj}}^2 + \sigma_{t,\text{tubing}}^2 + \sigma_{t,\text{det}}^2$. On short narrow-bore UHPLC columns where intrinsic peak volume is only a few microliters, oversized injection loops or wide connecting tubing can erase more than half of the column's theoretical plate count $N$!
2. **Peak asymmetry (tailing and fronting):** Secondary electrostatic adsorption on residual silanol sites creates exponential peak tailing ($A_s > 1.2$), while injecting excess sample mass saturates Langmuir binding sites and produces fronting ($A_s < 0.8$). Asymmetric peaks violate $W = 4\sigma_t$ and require Foley–Dorsey moments rather than Gaussian plate formulas.
3. **Frictional viscous heating at ultra-high pressure:** Pumping liquid through sub-$2\ \mu\text{m}$ beds at $> 800\text{ bar}$ dissipates frictional power $F\,\Delta P$ inside the column, creating radial temperature and viscosity gradients that bow the velocity profile and inflate apparent $C$ unless narrow column IDs are used.
4. **Unequal peak widths in Purnell's equation:** When peaks are widely separated in retention ($k_2' \gg k_1'$), $W_2 > W_1$ makes the $W_1 \approx W_2$ approximation conservative relative to exact $2(t_{R,2} - t_{R,1})/(W_1 + W_2)$.

### 6.2 Scope Boundaries

All retention, plate-height, and resolution equations above assume linear partitioning isotherms, isothermal/isocratic flow, and symmetric Gaussian peaks. No column packing recipes, pump pressure limits, solvent-disposal procedures, or regulatory chromatographic system-suitability SOPs are provided.
