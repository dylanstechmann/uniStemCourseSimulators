# Intermittent Superposition, Accumulation Ratio, and First-Order Absorption

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Linear Superposition in Compartmental Systems

Because the one-compartment mass-balance ODE $V\,dC/dt + CL\,C = I(t)$ is linear and time-invariant, its response to any sequence of repeated inputs equals the exact sum of the independent trajectories launched by each individual input. This **principle of superposition** connects single-input parameters ($V, CL, k_e, k_a, F$) directly to periodic steady-state accumulation, peak-to-trough oscillation amplitude, and steady-state interval exposure without solving a fresh boundary-value problem from scratch.

## 2. First-Principles Derivation: Geometric Superposition, Fluctuation Ratios, and AUC Invariance

### 2.1 Exact Geometric-Series Superposition of Repeated Periodic Impulses

Suppose identical synthetic impulse masses $M_0$ (each incrementing chamber concentration by $C_0 = M_0 / V$) are injected at uniform periodic interval $\tau$ (also written $\Delta t$) at times $t = 0, \tau, 2\tau, \dots, (n-1)\tau$. Immediately after the $n$-th impulse, the $j$-th prior impulse ($j = 0, 1, \dots, n-1$ intervals earlier) has decayed by factor $e^{-j k_e \tau}$. Summing the finite geometric series with ratio $r = e^{-k_e \tau} \in (0, 1)$ gives the exact concentration at intra-interval elapsed time $t' \in [0, \tau)$ following the $n$-th impulse:

$$C_n(t') = C_0 \sum_{j=0}^{n-1} e^{-j k_e \tau}\,e^{-k_e t'} = C_0\,\frac{1 - e^{-n k_e \tau}}{1 - e^{-k_e \tau}}\,e^{-k_e t'}.$$

Taking the limit $n \to \infty$ ($e^{-n k_e \tau} \to 0$) yields the periodic steady-state waveform, steady-state peak $C_{\text{ss,max}} = C_{\text{ss}}(0^+)$, steady-state trough $C_{\text{ss,min}} = C_{\text{ss}}(\tau^-)$, and **accumulation factor** $R_{\text{ac}}$ (also denoted $R_{\text{acc}}$):

$$R_{\text{ac}} = \frac{C_{\text{ss,max}}}{C_0} = \frac{1}{1 - e^{-k_e \tau}}, \qquad C_{\text{ss,max}} = \frac{C_0}{1 - e^{-k_e \tau}}, \qquad C_{\text{ss,min}} = \frac{C_0\,e^{-k_e \tau}}{1 - e^{-k_e \tau}}.$$

Notice three immediate algebraic identities from these exact formulas:
1. **Exact steady-state swing conservation:** Subtracting trough from peak cancels the denominator identically:
   $$C_{\text{ss,max}} - C_{\text{ss,min}} = C_0\,\frac{1 - e^{-k_e \tau}}{1 - e^{-k_e \tau}} = C_0 = \frac{M_0}{V},$$
   reflecting that mass eliminated during one steady-state interval $\tau$ must equal the periodic input mass $M_0$.
2. **Exact peak-to-trough fluctuation ratios:** Dividing peak by trough eliminates $C_0$ and the accumulation denominator completely:
   $$\frac{C_{\text{ss,max}}}{C_{\text{ss,min}}} = e^{k_e \tau} = 2^{\tau / t_{1/2}}.$$
   Normalizing the absolute swing $(C_{\text{ss,max}} - C_{\text{ss,min}})$ by the time-averaged steady-state concentration $\bar{C}_{\text{ss}} = \frac{M_0}{CL\,\tau} = \frac{C_0}{k_e \tau}$ gives the dimensionless **peak-to-trough fluctuation index** ($\text{PTF}$):
   $$\text{PTF} = \frac{C_{\text{ss,max}} - C_{\text{ss,min}}}{\bar{C}_{\text{ss}}} = \frac{C_0}{C_0 / (k_e \tau)} = k_e \tau = \ln(2)\,\frac{\tau}{t_{1/2}}.$$
   Thus shortening the interval $\tau$ relative to $t_{1/2}$ simultaneously *increases* accumulation ($R_{\text{ac}} \approx 1/(k_e \tau)$) and *compresses* peak-to-trough oscillation ($\text{PTF} = k_e \tau \to 0$), approaching a smooth continuous inflow of rate $R_0 = M_0 / \tau$.
3. **Instantaneous steady-state startup (priming impulse ratio):** Reaching $C_{\text{ss,max}}$ immediately on the first cycle requires an initial priming impulse $M_{\text{prime}} = V C_{\text{ss,max}} = M_0 R_{\text{ac}} = \frac{M_0}{1 - e^{-k_e \tau}}$; notice that when $\tau = t_{1/2}$, $R_{\text{ac}} = 2.0$, so $M_{\text{prime}} = 2 M_0$.

### 2.2 Linear AUC–Bioavailability Invariance Across Repeated Inputs

A fundamental conservation theorem of linear time-invariant compartmental systems states that the area under the steady-state curve over *one* periodic interval $[0, \tau]$ equals the total area from zero to infinity after a *single* identical input. Let $C_{\text{single}}(t)$ be the concentration response to any single linear input delivering total mass $F M_0$ (impulse, finite zero-order inflow, or first-order Bateman reservoir). By linear superposition, the periodic steady-state concentration at $t' \in [0, \tau]$ sums all infinitely many past cycles:

$$C_{\text{ss}}(t') = \sum_{j=0}^{\infty} C_{\text{single}}(t' + j\tau).$$

Integrating term-by-term over one interval $[0, \tau]$ (valid by Tonelli's theorem because $C_{\text{single}} \ge 0$) and substituting $u = t' + j\tau$ partitions the entire positive real line $[0, \infty)$ without overlap:

$$\text{AUC}_{0\to\tau,\text{ss}} = \int_0^\tau \sum_{j=0}^\infty C_{\text{single}}(t' + j\tau)\,dt' = \sum_{j=0}^\infty \int_{j\tau}^{(j+1)\tau} C_{\text{single}}(u)\,du = \int_0^\infty C_{\text{single}}(u)\,du = \text{AUC}_{0\to\infty,\text{single}} = \frac{F M_0}{CL}.$$

Dividing by interval length $\tau$ proves that time-averaged steady-state concentration obeys exact linear **AUC–bioavailability invariance**:

$$\bar{C}_{\text{ss}} = \frac{\text{AUC}_{0\to\tau,\text{ss}}}{\tau} = \frac{F M_0}{CL\,\tau},$$

strictly independent of distribution volume $V$ and absorption rate $k_a$! Any deviation where $\text{AUC}_{0\to\tau,\text{ss}} \neq \text{AUC}_{0\to\infty,\text{single}}$ directly diagnoses **non-stationarity** (time-dependent clearance such as enzyme auto-induction or mechanism-based inactivation) or **nonlinear saturable elimination**.

### 2.3 Superposed First-Order Bateman Input and Steady-State Peak Shift

Applying the identical geometric series separately to both exponential terms of the single-input Bateman curve $C_{\text{single}}(t) = \frac{F M_0 k_a}{V(k_a - k_e)}(e^{-k_e t} - e^{-k_a t})$ yields the exact periodic steady-state Bateman profile on $t' \in [0, \tau]$:

$$C_{\text{ss}}(t') = \frac{F M_0 k_a}{V(k_a - k_e)}\left(\frac{e^{-k_e t'}}{1 - e^{-k_e \tau}} - \frac{e^{-k_a t'}}{1 - e^{-k_a \tau}}\right).$$

Setting $dC_{\text{ss}}/dt' = 0$ locates the steady-state peak time:

$$t_{\max,\text{ss}} = \frac{1}{k_a - k_e}\ln\!\left(\frac{k_a\left(1 - e^{-k_e \tau}\right)}{k_e\left(1 - e^{-k_a \tau}\right)}\right).$$

Because $1 - e^{-k_e \tau} < 1 - e^{-k_a \tau}$ whenever $k_a > k_e$, the logarithmic numerator decreases relative to the single-input ratio $k_a / k_e$, proving that **repeated accumulation shifts $t_{\max,\text{ss}}$ strictly earlier than single-input $t_{\max}$** while compressing peak-to-trough fluctuation relative to direct impulses.

## 3. Quantitative Scaling & Regime Comparison

| Periodic Ratio $\tau / t_{1/2}$ | Residual Fraction $e^{-k_e \tau}$ | Accumulation $R_{\text{ac}}$ | Peak-to-Trough Ratio $C_{\text{ss,max}}/C_{\text{ss,min}}$ | Normalized Swing $\text{PTF} = k_e \tau$ | Dynamical Regime |
| --- | --- | --- | --- | --- | --- |
| $\tau / t_{1/2} = 0.25$ | $0.8409$ | $6.285$ | $1.189$ | $0.173$ | Quasi-continuous inflow; high accumulation, tiny ripple |
| $\tau / t_{1/2} = 0.50$ | $0.7071$ | $3.414$ | $1.414$ | $0.347$ | Smooth accumulation; moderate buildup |
| $\tau / t_{1/2} = 1.00$ | $0.5000$ | $2.000$ | $2.000$ | $0.693$ | Canonical $2\times$ accumulation; $2:1$ peak-to-trough ratio |
| $\tau / t_{1/2} = 1.50$ | $0.3536$ | $1.547$ | $2.828$ | $1.040$ | Moderate swing; peak nearly $3\times$ trough |
| $\tau / t_{1/2} = 2.00$ | $0.2500$ | $1.333$ | $4.000$ | $1.386$ | Large swing; $75\%$ cleared per cycle |
| $\tau / t_{1/2} = 4.00$ | $0.0625$ | $1.067$ | $16.00$ | $2.773$ | Near-complete washout; negligible carryover between pulses |

## 4. Worked Example: Periodic Accumulation, Fluctuation Ratio, and Bateman Peak

Consider a linear synthetic chamber ($V = 20.0\text{ L}$, $CL = 2.3105\text{ L/h}$, so $k_e = 0.11552\text{ h}^{-1}$ and $t_{1/2} = 6.0\text{ h}$) receiving repeated impulses $M_0 = 40.0\text{ mg}$ ($C_0 = 2.0\text{ mg/L}$) every $\tau = 6.0\text{ h}$.

1. **Steady-state accumulation and fluctuation:** Since $\tau = t_{1/2}$, $e^{-k_e \tau} = 0.50$, giving $R_{\text{ac}} = 1/(1 - 0.50) = 2.0$, $C_{\text{ss,max}} = 4.0\text{ mg/L}$, $C_{\text{ss,min}} = 2.0\text{ mg/L}$, peak-to-trough ratio $C_{\text{ss,max}}/C_{\text{ss,min}} = 2.0$, and time-averaged concentration $\bar{C}_{\text{ss}} = 40.0 / (2.3105 \times 6.0) = 2.885\text{ mg/L}$. Verifying the normalized fluctuation index: $(4.0 - 2.0)/2.885 = 0.6931 = \ln(2) = k_e \tau$!
2. **AUC invariance check:** Single-impulse $\text{AUC}_{0\to\infty} = 40.0 / 2.3105 = 17.31\text{ mg}\cdot\text{h/L}$, matching steady-state interval exposure $\text{AUC}_{0\to\tau,\text{ss}} = \bar{C}_{\text{ss}} \tau = 2.885 \times 6.0 = 17.31\text{ mg}\cdot\text{h/L}$.
3. **First-order absorption peak:** Separately, for a single Bateman input ($F = 0.75, M_0 = 80.0\text{ mg}, V = 20.0\text{ L}, k_a = 0.90\text{ h}^{-1}, k_e = 0.15\text{ h}^{-1}$):
   $$t_{\max} = \frac{\ln(0.90 / 0.15)}{0.90 - 0.15} = \frac{\ln(6)}{0.75} = 2.389\text{ h}, \qquad C_{\max} = \frac{0.75(80.0)}{20.0}\,e^{-0.15(2.389)} = 3.0(0.6988) = 2.096\text{ mg/L}.$$
   If this exact Bateman input repeats every $\tau = 6.0\text{ h}$, the steady-state peak shifts earlier to $t_{\max,\text{ss}} = \frac{1}{0.75}\ln\!\left(\frac{0.90(1 - e^{-0.90})}{0.15(1 - e^{-5.40})}\right) = 1.694\text{ h}$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Failure of superposition under nonlinear clearance:** When concentrations approach $K_m$ of a saturable elimination pathway, clearance falls as solute accumulates, causing steady-state $\text{AUC}_{0\to\tau,\text{ss}} > \text{AUC}_{0\to\infty,\text{single}}$ and making $R_{\text{ac}}$ grow super-linearly with $M_0$.
- **Time-dependent clearance (auto-induction or TDI):** If repeated exposure up-regulates or irreversibly inactivates elimination enzymes, $CL(t)$ drifts across cycles, breaking stationarity so that $\text{AUC}_{0\to\tau,\text{ss}} / \text{AUC}_{0\to\infty,\text{single}} \neq 1$.
- **Bioavailability saturation ($F(M_0)$) and solubility limits:** In finite-solubility reservoirs, increasing input mass $M_0$ can lower fractional transfer $F$ or convert first-order input into zero-order dissolution-limited release.
- **Multi-compartment effective accumulation:** In two-compartment chambers, single-exponential $R_{\text{ac}} = 1/(1 - e^{-\beta\tau})$ overpredicts true peak accumulation whenever the rapid $\alpha$-distribution phase dominates the peak.

All periodic input sequences and reservoirs modeled here are purely abstract linear ODE systems and exclude clinical administration schedules or regulatory protocols.
