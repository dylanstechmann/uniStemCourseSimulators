# Chromatographic Theory: Retention, Plate Height, van Deemter/Golay Equations, and Purnell Resolution

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Partitioning, Retention Factor, and Selectivity

Chromatography separates mixture components through differential partitioning between a stationary phase (volume $V_S$) and a flowing mobile phase (void volume $V_M$). An unretained tracer elutes at the dead time $t_0$ (or $t_M = L / u$, where $L$ is column length and $u$ is average linear mobile-phase velocity). An analyte eluting at retention time $t_R$ spends adjusted retention time $t_R' = t_R - t_0$ in the stationary phase. Its dimensionless **retention factor** $k'$ (also written $k$) equals:

$$k' = \frac{t_R - t_0}{t_0} = K\,\frac{V_S}{V_M},$$

where $K = C_S / C_M$ is the thermodynamic partition coefficient and $\beta_{\text{phase}} = V_M / V_S$ is the phase ratio. For two analytes with $k_2' > k_1'$, the thermodynamic **selectivity factor** (separation factor) is:

$$\alpha = \frac{k_2'}{k_1'} = \frac{t_{R,2} - t_0}{t_{R,1} - t_0} > 1.$$

Values of $k'$ between $1$ and $10$ balance resolution against analysis time and band dilution: below $k' = 1$, peaks crowd near the unretained solvent front; above $k' = 10$, bands broaden proportionally to $(1 + k')$ with diminishing resolution gain.

## 2. Theoretical Plates, Band Broadening, and the van Deemter / Golay Equations

Even for a single pure component, a narrow injection band spreads into an approximately Gaussian peak of temporal standard deviation $\sigma_t$ (baseline width $W = 4\sigma_t$ or half-height width $W_{1/2} = 2.3548\,\sigma_t$). Column efficiency is quantified by the number of **theoretical plates** $N$ and the **height equivalent to a theoretical plate (HETP)** $H$:

$$N = \left(\frac{t_R}{\sigma_t}\right)^2 = 16\left(\frac{t_R}{W}\right)^2 = 5.545\left(\frac{t_R}{W_{1/2}}\right)^2, \qquad H = \frac{L}{N} = \frac{\sigma_x^2}{L}.$$

In packed columns, three independent kinetic dispersion mechanisms sum into the **van Deemter equation** as a function of linear mobile-phase velocity $u$:

$$H(u) = A + \frac{B}{u} + C\,u,$$

where:
- **$A$ (eddy diffusion / multipath term):** arises from tortuous, unequal flow paths around packing particles ($A \propto \lambda_p d_p$). In open-tubular capillary columns (GC or capillary LC), there is no packing, so **$A = 0$** (reducing van Deemter to the **Golay equation** $H(u) = B/u + (C_S + C_M)u$).
- **$B/u$ (longitudinal axial diffusion):** molecules diffuse forward and backward along the concentration gradient ($B = 2\gamma_{\text{tort}} D_M$). Longer residence time at slow velocity $u$ increases diffusive broadening.
- **$C u$ (resistance to mass transfer):** radial equilibration between mobile and stationary phases lags finite flow velocity ($C = C_M + C_S$, scaling as $d_p^2 / D_M$ and $d_f^2 / D_S$). Faster flow outpaces radial diffusion, skewing and widening the band.

Differentiating $H(u)$ with respect to $u$ ($dH/du = -B/u^2 + C = 0$) gives the unique **optimal linear velocity** $u_{\text{opt}}$ and **minimum plate height** $H_{\min}$:

$$u_{\text{opt}} = \sqrt{\frac{B}{C}}, \qquad H_{\min} = A + 2\sqrt{B C}.$$

## 3. Chromatographic Resolution and the Purnell Equation

The **resolution** $R_s$ between two adjacent peaks of widths $W_1, W_2$ is $R_s = \frac{2(t_{R,2} - t_{R,1})}{W_1 + W_2}$. Assuming comparable plate count $N$ for closely eluting peaks leads to the fundamental **Purnell resolution equation**:

$$R_s = \frac{\sqrt{N}}{4}\left(\frac{\alpha - 1}{\alpha}\right)\left(\frac{k_2'}{1 + k_2'}\right).$$

Baseline separation of Gaussian peaks requires $R_s \ge 1.50$ (giving $< 0.2\%$ mutual area overlap for equal-height peaks). Notice the three independent levers in Purnell's equation:
1. **Efficiency ($\sqrt{N}$):** Doubling column length $L$ at fixed $H$ doubles $N$ but increases $R_s$ by only $\sqrt{2} = 1.414\times$, while doubling backpressure and run time.
2. **Retention ($k_2'/(1+k_2')$):** Increasing $k_2'$ from $0.5$ to $3.0$ jumps this factor from $0.333$ to $0.750$ ($2.25\times$), whereas raising $k_2'$ from $5.0$ to $20.0$ gains only $0.833 \to 0.952$ ($14\%$).
3. **Selectivity ($(\alpha - 1)/\alpha$):** Changing $\alpha$ from $1.05$ to $1.10$ nearly doubles $(\alpha - 1)/\alpha$ ($0.0476 \to 0.0909$), making stationary-phase or mobile-phase chemistry far more powerful than column length alone.

## 4. Worked Example: van Deemter Optimization and Purnell Trade-Off

Consider a synthetic packed column of length $L = 150.0\text{ mm}$ ($150{,}000\ \mu\text{m}$) with van Deemter parameters $A = 2.00\ \mu\text{m}$, $B = 2400\ \mu\text{m}^2/\text{s}$, and $C = 3.00\text{ ms}$ ($3.00 \times 10^{-3}\text{ s}$).

1. **Optimal velocity and minimum plate height:**
   $$u_{\text{opt}} = \sqrt{\frac{2400\ \mu\text{m}^2/\text{s}}{3.00 \times 10^{-3}\text{ s}}} = \sqrt{8.00 \times 10^5\ (\mu\text{m/s})^2} = 894.4\ \mu\text{m/s} = 0.8944\text{ mm/s}.$$
   At $u_{\text{opt}}$, $H_{\min} = 2.00 + 2\sqrt{2400 \times 3.00 \times 10^{-3}} = 2.00 + 5.367 = 7.367\ \mu\text{m}$, yielding $N_{\max} = 150{,}000 / 7.367 = 20{,}362$ plates.
2. **Operating at $u = 1.00\text{ mm/s}$ ($1000\ \mu\text{m/s}$):**
   $$H = 2.00 + \frac{2400}{1000} + (3.00 \times 10^{-3})(1000) = 2.00 + 2.40 + 3.00 = 7.40\ \mu\text{m}, \qquad N = \frac{150{,}000}{7.40} = 20{,}270\text{ plates}.$$
3. **Purnell resolution:** For two synthetic analytes with $k_2' = 3.00$ and $\alpha = 1.12$ at $u = 1.00\text{ mm/s}$:
   $$R_s = \frac{\sqrt{20{,}270}}{4}\left(\frac{0.12}{1.12}\right)\left(\frac{3.00}{4.00}\right) = 35.593 \times 0.10714 \times 0.750 = 2.860.$$
   If selectivity dropped to $\alpha = 1.04$, $R_s$ would fall to $35.593 \times (0.04/1.04) \times 0.750 = 1.027 < 1.50$, requiring stationary-phase selectivity tuning rather than merely lengthening the column by $(1.50/1.027)^2 = 2.13\times$.

## 5. Model Boundaries and Non-Operational Scope

Purnell's equation assumes equal peak widths, symmetric Gaussian profiles (zero tailing from secondary silanol sites or column overload), and isothermal/isocratic elution. No column packing recipes, pump pressure limits, or solvent-disposal procedures are provided.
