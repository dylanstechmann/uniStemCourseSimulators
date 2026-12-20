# Abstract One-Compartment Mass-Balance ODEs: Clearance, Volume, and AUC

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Fundamental Mass Balance: $CL$ and $V$ as Primary Parameters

In an idealized, instantaneously mixed synthetic chamber of apparent distribution volume $V$ ($\text{L}$) undergoing linear first-order irreversible outflow clearance $CL$ ($\text{L/h}$), total solute mass $A(t) = V C(t)$ obeys conservation of mass:

$$V\,\frac{dC}{dt} = I(t) - CL\,C(t),$$

where $I(t)$ ($\text{mg/h}$) is an arbitrary time-dependent mass input rate. A core conceptual insight of Rowland–Tozer compartmental analysis is that $V$ (governing spatial dilution) and $CL$ (governing irreversible mass-removal capacity per unit concentration) are independent primary parameters, whereas the first-order elimination rate constant $k_e$ ($\text{h}^{-1}$) and elimination half-life $t_{1/2}$ ($\text{h}$) are derived secondary ratios:

$$k_e = \frac{CL}{V}, \qquad t_{1/2} = \frac{\ln(2)}{k_e} = \frac{\ln(2)\,V}{CL}.$$

Because $t_{1/2} \propto V / CL$, doubling chamber volume $V$ at constant $CL$ doubles $t_{1/2}$ without altering total exposure $\text{AUC}$ or steady-state concentration $C_{\text{ss}}$, whereas halving $CL$ at constant $V$ doubles $t_{1/2}$, $\text{AUC}$, and $C_{\text{ss}}$ simultaneously.

## 2. First-Principles Derivation: Integrating-Factor Solutions, Peak Time, and Flip-Flop Exchange

### 2.1 General Duhamel Convolution Solution of the Linear Mass-Balance ODE

Divide $V\,dC/dt = I(t) - CL\,C(t)$ by $V$ to write the standard linear first-order ODE $\frac{dC}{dt} + k_e C(t) = \frac{I(t)}{V}$. Multiplying both sides by the integrating factor $e^{k_e t}$ collapses the left-hand side into a single derivative:

$$\frac{d}{dt}\!\left(e^{k_e t} C(t)\right) = \frac{I(t)}{V}\,e^{k_e t}.$$

Integrating from $s = 0$ to $s = t$ and multiplying by $e^{-k_e t}$ produces the exact **Duhamel convolution integral** governing every linear one-compartment input profile:

$$C(t) = C(0)\,e^{-k_e t} + \frac{1}{V}\int_0^t I(s)\,e^{-k_e(t - s)}\,ds.$$

### 2.2 Canonical Exact Solutions: Bolus Impulse, Zero-Order Inflow, and First-Order Bateman Input

1. **Instantaneous impulse (bolus) input** ($I(t) = M_0 \delta(t)$, $C(0^+) = M_0 / V$): Setting $I(s) = 0$ for $s > 0$ gives mono-exponential decay $C(t) = \frac{M_0}{V} e^{-k_e t}$. Integrating from $0$ to $\infty$ yields total exposure ($\text{AUC}_{0\to\infty}$) and Mean Residence Time ($\text{MRT}$):
   $$\text{AUC}_{0\to\infty} = \int_0^\infty \frac{M_0}{V} e^{-k_e t}\,dt = \frac{M_0}{V k_e} = \frac{M_0}{CL}, \qquad \text{MRT} = \frac{\int_0^\infty t C(t)\,dt}{\int_0^\infty C(t)\,dt} = \frac{1}{k_e} = \frac{V}{CL}.$$
   Notice that $V$ cancels identically in $\text{AUC}_{0\to\infty} = M_0 / CL$: total exposure after any linear input depends solely on total delivered mass and clearance.
2. **Constant zero-order inflow** ($I(t) = R_0$ over $[0, T_{\text{inf}}]$, $I(t) = 0$ for $t > T_{\text{inf}}$, starting from $C(0) = 0$):
   - During inflow ($0 \le t \le T_{\text{inf}}$):
     $$C(t) = \frac{R_0}{V}\int_0^t e^{-k_e(t - s)}\,ds = \frac{R_0}{V k_e}\left(1 - e^{-k_e t}\right) = C_{\text{ss}}\left(1 - e^{-k_e t}\right), \qquad C_{\text{ss}} = \frac{R_0}{CL}.$$
     As $T_{\text{inf}} \to \infty$, $C(t)$ approaches $C_{\text{ss}}$ exponentially on the timescale of $t_{1/2}$ ($50\%$ in $1\,t_{1/2}$, $75\%$ in $2\,t_{1/2}$, $90\%$ in $3.32\,t_{1/2}$, $96.88\%$ in $5\,t_{1/2}$), independent of inflow magnitude $R_0$.
   - After inflow stops ($t > T_{\text{inf}}$), concentration decays mono-exponentially from its end-of-inflow peak $C(T_{\text{inf}})$:
     $$C(t) = \frac{R_0}{CL}\left(1 - e^{-k_e T_{\text{inf}}}\right) e^{-k_e(t - T_{\text{inf}})}.$$
     Integrating both segments confirms exact mass conservation $\text{AUC}_{0\to\infty} = \frac{R_0 T_{\text{inf}}}{CL}$ regardless of inflow duration $T_{\text{inf}}$.
3. **First-order reservoir input (Bateman function):** Suppose an upstream reservoir holds deliverable mass $F M_0$ ($F \in (0, 1]$) decaying at first-order input rate $k_a$, supplying $I(t) = k_a F M_0 e^{-k_a t}$ to an initially empty central chamber ($C(0) = 0$). Substituting into the Duhamel integral gives:
   $$C(t) = \frac{F M_0 k_a}{V}\,e^{-k_e t}\int_0^t e^{(k_e - k_a)s}\,ds.$$
   Evaluating the integral for distinct rates ($k_a \neq k_e$) yields the classic **Bateman equation**, while taking the L'Hôpital limit $k_a \to k_e = k$ yields the confluent gamma-function solution:
   $$C(t) = \begin{cases} \dfrac{F M_0 k_a}{V(k_a - k_e)}\left(e^{-k_e t} - e^{-k_a t}\right), & k_a \neq k_e, \\[10pt] \dfrac{F M_0}{V}\,k\,t\,e^{-k t}, & k_a = k_e = k. \end{cases}$$
   Integrating either form from $0$ to $\infty$ recovers $\text{AUC}_{0\to\infty} = \frac{F M_0}{CL}$ identically, confirming that changing absorption rate $k_a$ reshapes peak height and timing without changing total area under the curve.

### 2.3 Peak Time $t_{\max}$ and Flip-Flop ($k_a < k_e$) Eigenvalue Exchange

Differentiating the Bateman curve with respect to $t$ and setting $dC/dt = 0$ locates the unique peak time $t_{\max}$:

$$\frac{dC}{dt} = \frac{F M_0 k_a}{V(k_a - k_e)}\left(-k_e e^{-k_e t_{\max}} + k_a e^{-k_a t_{\max}}\right) = 0 \implies e^{(k_a - k_e)t_{\max}} = \frac{k_a}{k_e} \implies t_{\max} = \frac{\ln(k_a / k_e)}{k_a - k_e}.$$

At $t = t_{\max}$, substituting $e^{-k_a t_{\max}} = (k_e / k_a) e^{-k_e t_{\max}}$ collapses peak height to $C_{\max} = \frac{F M_0}{V} e^{-k_e t_{\max}}$ (and in the confluent limit $k_a = k_e = k$, $t_{\max} = 1/k$ and $C_{\max} = \frac{F M_0}{V} e^{-1}$).

Now examine what happens when the input rate is slower than elimination (**flip-flop kinetics**, $k_a < k_e$). Because $\frac{\ln(k_a / k_e)}{k_a - k_e} = \frac{\ln(k_e / k_a)}{k_e - k_a}$ and $\frac{e^{-k_e t} - e^{-k_a t}}{k_a - k_e} = \frac{e^{-k_a t} - e^{-k_e t}}{k_e - k_a}$, **swapping the two eigenvalues $(k_a, k_e) \leftrightarrow (k_e, k_a)$ leaves $t_{\max}$ and the exact normalized curve shape completely unchanged!** For large $t$, the slower exponential dominates the terminal slope:

$$\lim_{t\to\infty} \left(-\frac{d\ln C(t)}{dt}\right) = \min(k_a, k_e).$$

When $k_a < k_e$, the terminal log-linear slope measures the *input reservoir constant* $k_a$ rather than elimination $k_e$, while the faster ascending phase reflects elimination $k_e$. Matching the same absolute peak concentration under the swapped pair scales apparent volume $V/F$ by the ratio $k_a / k_e$, making extravascular-only traces structurally non-identifiable without an independent direct central impulse measurement of $k_e$.

### 2.4 Non-Compartmental Trapezoidal AUC and Tail Extrapolation

For discrete sampled traces $(t_1, C_1), \dots, (t_n, C_n)$, finite-window exposure is approximated by linear (or log-linear) trapezoids, while the unobserved tail beyond $t_n$ integrates the terminal mono-exponential slope $\lambda_z$:

$$\text{AUC}_{0\to t_n} \approx \sum_{i=1}^{n-1} \frac{C_i + C_{i+1}}{2}(t_{i+1} - t_i), \qquad \text{AUC}_{t_n\to\infty} = \int_{t_n}^\infty C_n e^{-\lambda_z(t - t_n)}\,dt = \frac{C_n}{\lambda_z}.$$

## 3. Quantitative Scaling & Regime Comparison

| Input Mode / Kinetic Regime | Exact Governing Profile $C(t)$ | Peak Time $t_{\max}$ | Total Exposure $\text{AUC}_{0\to\infty}$ | Terminal Log-Slope | Primary Identification Hazard |
| --- | --- | --- | --- | --- | --- |
| Central impulse ($M_0$) | $(M_0/V)e^{-k_e t}$ | $0$ | $M_0 / CL$ | $k_e = CL/V$ | Missing early samples underestimate $C_0$ and inflate $V$ |
| Zero-order inflow ($R_0$, $[0, T_{\text{inf}}]$) | $(R_0/CL)(1 - e^{-k_e t})$ then washout | $T_{\text{inf}}$ | $R_0 T_{\text{inf}} / CL$ | $k_e$ (for $t > T_{\text{inf}}$) | Stopping early before $5 t_{1/2}$ underestimates $C_{\text{ss}}$ |
| Fast-input Bateman ($k_a \gg k_e$) | $\frac{F M_0 k_a}{V(k_a - k_e)}(e^{-k_e t} - e^{-k_a t})$ | $\approx \frac{\ln(k_a/k_e)}{k_a}$ | $F M_0 / CL$ | $k_e$ | Sparse early points blur $k_a$ and $C_{\max}$ |
| Confluent Bateman ($k_a = k_e = k$) | $(F M_0 / V)\,k t\,e^{-k t}$ | $1/k$ | $F M_0 / CL$ | $k$ | Standard two-rate formula gives $0/0$ numerical cancellation |
| Flip-flop Bateman ($k_a < k_e$) | Identical normalized shape to $(k_e, k_a)$ | $\frac{\ln(k_e/k_a)}{k_e - k_a}$ | $F M_0 / CL$ | $k_a$ (not $k_e$!) | Mistaking slow input $k_a$ for elimination $k_e$; $V/F$ biased by $k_a/k_e$ |

## 4. Worked Example: Impulse, Finite Zero-Order Inflow, and Bateman Check

Consider a synthetic linear chamber with $V = 25.0\text{ L}$ and $CL = 5.0\text{ L/h}$, yielding $k_e = 5.0 / 25.0 = 0.20\text{ h}^{-1}$, $t_{1/2} = \ln(2)/0.20 = 3.466\text{ h}$, and $\text{MRT} = 5.0\text{ h}$.

1. **Impulse input:** Injecting $M_0 = 100.0\text{ mg}$ gives $C_0 = 100.0 / 25.0 = 4.0\text{ mg/L}$ and $\text{AUC}_{0\to\infty} = 100.0 / 5.0 = 20.0\text{ mg}\cdot\text{h/L}$.
2. **Finite zero-order inflow + washout:** Applying constant inflow $R_0 = 15.0\text{ mg/h}$ from $C(0) = 0$ targets $C_{\text{ss}} = 15.0 / 5.0 = 3.0\text{ mg/L}$. Stopping inflow after two half-lives ($T_{\text{inf}} = 6.931\text{ h}$) yields peak $C(6.931) = 3.0(1 - 0.25) = 2.25\text{ mg/L}$; one half-life later ($t = 10.397\text{ h}$), concentration falls to $1.125\text{ mg/L}$, while total delivered mass $15.0 \times 6.931 = 103.97\text{ mg}$ integrates to $\text{AUC}_{0\to\infty} = 103.97 / 5.0 = 20.79\text{ mg}\cdot\text{h/L}$.
3. **Flip-flop contrast:** Pairing $k_e = 0.20\text{ h}^{-1}$ with fast $k_a = 1.00\text{ h}^{-1}$ yields $t_{\max} = \ln(5.0)/0.80 = 2.012\text{ h}$ and terminal slope $0.20\text{ h}^{-1}$. Swapping to slow input $k_a = 0.20\text{ h}^{-1}$ and fast elimination $k_e = 1.00\text{ h}^{-1}$ produces the exact same $t_{\max} = 2.012\text{ h}$ and terminal slope $0.20\text{ h}^{-1}$, even though true clearance rose five-fold!

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Multi-exponential distribution phases:** Rapid reversible partitioning into peripheral chambers creates concave-up semi-log curves after impulse injection, causing a one-compartment model to overestimate $V$ and misfit early concentrations.
- **Linear trapezoidal overshoot on convex decay:** Joining convex exponential points with straight chords systematically overestimates $\text{AUC}$; log-linear trapezoidal rules eliminate this curvature bias on descending limbs.
- **Excessive extrapolated tail fraction:** Whenever $\text{AUC}_{t_n\to\infty}$ exceeds $\sim 20\%$ of total $\text{AUC}$, small noise in terminal slope $\lambda_z$ propagates heavily into estimated $CL = M_0/\text{AUC}$.
- **Absorption lag time and saturable elimination:** Delayed reservoir onset introduces $t_{\text{lag}}$ shifts, while capacity-limited clearance breaks strict proportionality between $M_0$ and $\text{AUC}$.

All chambers, volumes, clearances, and mass inputs are purely abstract mathematical teaching constructs with no human or veterinary administration instructions.
