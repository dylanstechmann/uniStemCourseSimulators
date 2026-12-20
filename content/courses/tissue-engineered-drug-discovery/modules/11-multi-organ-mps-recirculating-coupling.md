# Multi-Organ MPS Coupling and Recirculating Compartment Mass Balances

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Recirculating Loop Dynamics and Reservoir Dilution Buffering

Single-pass perfusion captures local extraction across one organ module, whereas **closed-loop recirculating MPS** connect gut, liver, kidney, and target parenchymal chambers via a shared reservoir of volume $V_{\text{res}}$ circulating at total flow $Q_{\text{tot}}$. Suppose a well-mixed recirculating system has total fluid volume $V_{\text{sys}} = V_{\text{res}} + \sum_i V_i$ and a hepatic clearance chamber with single-pass clearance $CL_H = Q_H E_H$ (and optionally renal clearance $CL_R$). Assuming rapid loop mixing compared to clearance timescale ($V_{\text{sys}} / CL_{\text{tot}} \gg V_{\text{sys}} / Q_{\text{tot}}$), systemic parent concentration decays exponentially from initial concentration $C_0$:

$$V_{\text{sys}}\,\frac{dC_P}{dt} = -(CL_H + CL_R)\,C_P \implies C_P(t) = C_0\,\exp\left(-k_{\text{elim}}\,t\right), \qquad k_{\text{elim}} = \frac{CL_H + CL_R}{V_{\text{sys}}}, \qquad t_{1/2} = \frac{\ln(2)\,V_{\text{sys}}}{CL_H + CL_R}.$$

Notice the critical role of **system fluid volume $V_{\text{sys}}$**: inflating $V_{\text{res}}$ to simplify robotic pipetting proportionally slows $k_{\text{elim}}$ and lengthens $t_{1/2}$, masking rapid hepatic turnover unless $V_{\text{sys}}$ is tightly minimized.

## 2. Coupled Parent-to-Metabolite Prodrug Activation Balance

Many drug-discovery toxicity screens require hepatic bioactivation of parent compound $P$ into an active or reactive metabolite $M$ (with stoichiometric conversion fraction $f_m$ of hepatic clearance) that then acts on a downstream cardiac or neural module, while $M$ is itself cleared at rate $CL_M$. Solving the coupled linear ODEs ($C_M(0) = 0$, $k_P = CL_H / V_{\text{sys}}$, $k_M = CL_M / V_{\text{sys}}$, $k_P \neq k_M$) yields the metabolite trajectory:

$$\frac{dC_M}{dt} = f_m\,k_P\,C_P(t) - k_M\,C_M(t) \implies C_M(t) = C_0\,\frac{f_m\,k_P}{k_M - k_P}\left(e^{-k_P t} - e^{-k_M t}\right).$$

Metabolite concentration peaks at $t_{\text{peak}} = \frac{\ln(k_M / k_P)}{k_M - k_P}$, reaching peak magnitude:

$$C_{M,\text{peak}} = C_0\,f_m\,\left(\frac{k_P}{k_M}\right)^{\frac{k_M}{k_M - k_P}}.$$

Both $t_{\text{peak}}$ and $C_{M,\text{peak}}$ depend sensitively on the clearance ratio $k_M / k_P$ and total reservoir volume $V_{\text{sys}}$ (because $t_{\text{peak}} \propto V_{\text{sys}}$ while $C_{M,\text{peak}}$ is invariant to $V_{\text{sys}}$ when $C_0$ and $CL_i$ are fixed).

## 3. Flow-Partitioning Stability in Parallel Branches

When $Q_{\text{tot}}$ splits across parallel liver ($Q_H$) and kidney ($Q_K$) branches, flow partitioning $f_{Q,H} = R_K / (R_H + R_K)$ is governed by Poiseuille hydraulic resistances $R_i = 12\mu L_i / (w_i h_i^3)$. Small height variations ($\Delta h$) or partial bubble occlusion shift $f_{Q,H}$ nonlinearly, altering downstream metabolite delivery.

## 4. First-Principles Derivation: Coupled Two-Organ ODEs, Mixing-Reservoir Eigenvalues, and Flow-Split Exposure Scaling

### 4.1 Coupled Liver–Target Mass-Balance ODEs and Metabolite Exposure Ratio

Consider a closed recirculating MPS linking a well-mixed central reservoir ($V_r, C_r$), a metabolic liver chamber ($V_h, C_h$, flow $Q_h$, unbound intrinsic clearance $CL_u = f_u CL_{\text{int}}$), and a downstream non-eliminating target tissue chamber ($V_t, C_t$, flow $Q_t$, tissue-to-medium partition coefficient $K_{pt}$). Species conservation across the three coupled nodes reads:

$$V_r \frac{dC_r}{dt} = Q_h(C_h - C_r) + Q_t\left(\frac{C_t}{K_{pt}} - C_r\right), \qquad V_h \frac{dC_h}{dt} = Q_h(C_r - C_h) - CL_u\,C_h, \qquad V_t \frac{dC_t}{dt} = Q_t\left(C_r - \frac{C_t}{K_{pt}}\right).$$

Summing the three mass balances eliminates internal circulation flows identically and reveals exact global conservation: $\frac{d}{dt}(V_r C_r + V_h C_h + V_t C_t) = -CL_u C_h$. In the rapid-recirculation limit, replacing $C_h \approx \frac{Q_h}{Q_h + CL_u} C_r$ recovers single-pass well-stirred clearance $CL_H = Q_h \frac{CL_u}{Q_h + CL_u}$ acting on an effective apparent distribution volume $V_{\text{app}} = V_r + V_h + K_{pt} V_t$.

For coupled parent-to-metabolite bioactivation in the well-mixed loop ($\dot{C}_P = -k_P C_P$, $\dot{C}_M + k_M C_M = f_m k_P C_0 e^{-k_P t}$), multiplying by the integrating factor $e^{k_M t}$ and integrating from $t = 0$ ($C_M(0) = 0$) proves:

$$C_M(t) = C_0\,\frac{f_m k_P}{k_M - k_P}\left(e^{-k_P t} - e^{-k_M t}\right).$$

Setting $\frac{dC_M}{dt} = 0$ forces $k_P e^{-k_P t_{\text{peak}}} = k_M e^{-k_M t_{\text{peak}}} \implies t_{\text{peak}} = \frac{\ln(k_M/k_P)}{k_M - k_P}$. Integrating both trajectories over $t \in [0, \infty)$ gives the exact **cumulative exposure (AUC) ratio** experienced by the target tissue:

$$\text{AUC}_P = \frac{C_0}{k_P} = \frac{C_0 V_{\text{sys}}}{CL_P}, \qquad \text{AUC}_M = \frac{f_m C_0}{k_M} = \frac{f_m C_0 V_{\text{sys}}}{CL_M} \implies \frac{\text{AUC}_M}{\text{AUC}_P} = f_m\,\frac{CL_P}{CL_M}.$$

Remarkably, $\text{AUC}_M/\text{AUC}_P$ depends purely on stoichiometry $f_m$ and the organ clearance ratio $CL_P / CL_M$, cancelling $V_{\text{sys}}$ identically—even though $V_{\text{sys}}$ stretches $t_{\text{peak}}$ linearly!

### 4.2 Exact Two-Compartment Mixing-Reservoir Delay Eigenvalues

To determine rigorously when the lumped single-exponential decay $e^{-(CL_H/V_{\text{sys}})t}$ breaks down due to finite mixing delay between reservoir ($V_r, C_r$) and liver chamber ($V_h, C_h$) at flow $Q$, write the $2 \times 2$ linear ODE system $\dot{\mathbf{c}} = \mathbf{A}\,\mathbf{c}$ for $\mathbf{c} = (C_r, C_h)^T$:

$$\mathbf{A} = \begin{pmatrix} -\dfrac{Q}{V_r} & \dfrac{Q}{V_r} \\[6pt] \dfrac{Q}{V_h} & -\dfrac{Q + CL_u}{V_h} \end{pmatrix}.$$

Its trace and determinant are strictly negative and positive respectively:

$$\text{Tr}(\mathbf{A}) = -\left(\frac{Q}{V_r} + \frac{Q + CL_u}{V_h}\right) < 0, \qquad \det(\mathbf{A}) = \frac{Q\,CL_u}{V_r\,V_h} > 0.$$

Since $\text{Tr}(\mathbf{A})^2 - 4\det(\mathbf{A}) = \left(\frac{Q}{V_r} - \frac{Q + CL_u}{V_h}\right)^2 + \frac{4 Q^2}{V_r V_h} > 0$, both eigenvalues are strictly real and negative (no unphysical oscillations):

$$\lambda_{\text{fast},\text{slow}} = \frac{1}{2}\left[\text{Tr}(\mathbf{A}) \mp \sqrt{\text{Tr}(\mathbf{A})^2 - 4\det(\mathbf{A})}\right].$$

When $V_h \ll V_r$ (microscale organ chamber fed by a larger reservoir), define small ratio $\epsilon = V_h / V_r \ll 1$ and extraction ratio $E_H = CL_u/(Q + CL_u)$. Expanding the square root to first order yields the clean timescale separation:

$$-\lambda_{\text{fast}} \approx \frac{Q + CL_u}{V_h} = \frac{1}{\tau_h(1 - E_H)}, \qquad -\lambda_{\text{slow}} \approx \frac{\det(\mathbf{A})}{-\text{Tr}(\mathbf{A})} = \frac{Q\,E_H}{V_r + V_h(1 - E_H)} \approx \frac{CL_{H,\text{WS}}}{V_r}.$$

Thus the quasi-steady lumped loop approximation ($C_h(t) \approx (1 - E_H) C_r(t)$) is accurate precisely when the eigenvalue ratio $|\lambda_{\text{fast}}/\lambda_{\text{slow}}| \approx \frac{V_r}{V_h E_H(1 - E_H)} \gg 1$—which fails whenever $V_h$ approaches $V_r$ or high extraction ($E_H \to 1$) combines with slow circulation $Q$ so the reservoir lags the chamber!

### 4.3 Flow-Split Ratio Scaling and Sensitivity to Hydraulic Resistance

In a parallel two-organ manifold feeding liver ($R_h, Q_h$) and kidney/target ($R_t, Q_t$) from common pressure drop $\Delta P$, flow splits inversely with Poiseuille resistance $R_i = 12\mu L_i / (w_i h_i^3)$:

$$f_{Q,h} = \frac{Q_h}{Q_{\text{tot}}} = \frac{R_t}{R_h + R_t}, \qquad \frac{Q_h}{Q_t} = \frac{R_t}{R_h} = \frac{L_t\,w_h\,h_h^3}{L_h\,w_t\,h_t^3}.$$

To match physiological inter-organ residence-time ratio $(\tau_h / \tau_t)_{\text{ref}} = (V_h/Q_h)/(V_t/Q_t)$ simultaneously with physiological flow split $f_{Q,h,\text{ref}}$, the chip resistance ratio must satisfy $R_t/R_h = f_{Q,h,\text{ref}}/(1 - f_{Q,h,\text{ref}})$ while volumes match $V_h/V_t = (\tau_h/\tau_t)_{\text{ref}} (Q_h/Q_t)$. Differentiating $f_{Q,h}$ logarithmically with respect to liver channel height $h_h$ proves cubic fabrication sensitivity:

$$\frac{\partial \ln f_{Q,h}}{\partial \ln h_h} = 3\,(1 - f_{Q,h}).$$

If $f_{Q,h} = 0.25$ (typical hepatic arterial/portal split relative to renal flow), a mere $+10\%$ fabrication error in $h_h$ shifts hepatic flow fraction upward by $+22.5\%$, altering both hepatic extraction $E_H(Q_h)$ and downstream metabolite $\text{AUC}_M/\text{AUC}_P$!

## 5. Worked Example: Synthetic Recirculating Prodrug–Metabolite Coupling and Eigenvalue Verification

Consider a recirculating two-organ chip ($V_{\text{sys}} = 2.00\text{ mL} = 2000\ \mu\text{L}$) dosed at $C_0 = 10.0\ \mu\text{M}$ parent $P$, with hepatic conversion $CL_H = 10.0\ \mu\text{L/min}$ ($f_m = 0.800$) and downstream metabolite clearance $CL_M = 30.0\ \mu\text{L/min}$:

1. **Elimination rate constants:** $k_P = 10.0 / 2000 = 0.00500\text{ min}^{-1}$ ($t_{1/2,P} = 138.6\text{ min}$) and $k_M = 30.0 / 2000 = 0.01500\text{ min}^{-1}$.
2. **Peak metabolite time:** $t_{\text{peak}} = \frac{\ln(0.01500 / 0.00500)}{0.01500 - 0.00500} = \frac{\ln(3)}{0.0100} = 109.9\text{ min}$.
3. **Peak metabolite concentration and AUC ratio:** At $t_{\text{peak}}$, $C_M(t_{\text{peak}}) = 10.0 \times \frac{0.800 \times 0.00500}{0.0100}\left(e^{-0.5493} - e^{-1.6479}\right) = 4.00(0.5774 - 0.1925) = 1.540\ \mu\text{M}$. Total exposures are $\text{AUC}_P = 10.0 / 0.00500 = 2000\ \mu\text{M}\cdot\text{min}$ and $\text{AUC}_M = 0.800 \times 10.0 / 0.01500 = 533.3\ \mu\text{M}\cdot\text{min}$, giving $\text{AUC}_M / \text{AUC}_P = 0.800 \times (10.0/30.0) = 0.2667$.
4. **Two-compartment eigenvalue check:** Suppose $V_r = 1950\ \mu\text{L}$, $V_h = 50.0\ \mu\text{L}$, $Q = 20.0\ \mu\text{L/min}$, and $CL_u = 20.0\ \mu\text{L/min}$ (so $E_H = 0.500$ and $CL_H = 10.0\ \mu\text{L/min}$). Then $\text{Tr}(\mathbf{A}) = -(20/1950 + 40/50) = -0.8103\text{ min}^{-1}$ and $\det(\mathbf{A}) = 400 / 97500 = 0.004103\text{ min}^{-2}$, giving exact eigenvalues $\lambda_{\text{fast}} = -0.8052\text{ min}^{-1}$ ($\tau_{\text{fast}} = 1.24\text{ min}$) and $\lambda_{\text{slow}} = -0.005095\text{ min}^{-1}$ (within $1.9\%$ of the lumped $k_P = 0.00500\text{ min}^{-1}$!).

## 6. Quantitative Scaling & Regime Comparison Table

| Multi-Organ Coupling Regime | Controlling Parameter / Criterion | Governing Scaling Law | Loop Dynamics & Assay Behavior |
| --- | --- | --- | --- |
| Rapidly mixed recirculating loop | $|\lambda_{\text{fast}} / \lambda_{\text{slow}}| \gg 10$, $V_r \gg V_h$ | $k_{\text{elim}} = CL_{\text{tot}} / V_{\text{sys}}$ | Clean single-exponential parent decay; chamber tracks reservoir quasi-statically |
| Reservoir-lagged / large-organ loop | $V_h \sim V_r$ or $Q \lesssim CL_u$ | Bi-exponential $\lambda_{\text{fast}}, \lambda_{\text{slow}}$ | Pronounced mixing transient between organ outlet and reservoir sampling port |
| Formation-rate-limited metabolite | $k_M \gg k_P$ ($CL_M \gg CL_H$) | $C_M(t) \approx f_m (k_P/k_M) C_P(t)$ (after $t_{\text{peak}}$) | Metabolite terminal slope mirrors parent $k_P$; low $C_{M,\text{peak}}$ |
| Elimination-rate-limited metabolite | $k_M \ll k_P$ ($CL_M \ll CL_H$) | $C_{M,\text{peak}} \to f_m C_0$, $\text{AUC}_M/\text{AUC}_P = f_m k_P/k_M$ | Metabolite accumulates steeply and persists long after parent clears |
| Tissue-partitioned target sink | $K_{pt} V_t \gtrsim V_r$ | $V_{\text{app}} = V_r + V_h + K_{pt} V_t$ | Lipophilic uptake into target tissue buffers systemic $C_r(t)$ and lengthens $t_{1/2}$ |
| Parallel-branch hydraulic split | $f_{Q,h} = R_t / (R_h + R_t)$ | $\partial \ln f_{Q,h} / \partial \ln h_h = 3(1 - f_{Q,h})$ | Cubic height/bubble sensitivity redirects flow across coupled organs |

## 7. Model Breakdown & Experimental Confounders

Lumped linear multi-organ ODE networks break down under five experimental confounders:

1. **Finite tubing transport delay ($\tau_{\text{plug}} = V_{\text{tube}}/Q$):** Long connecting capillaries introduce pure plug-flow time lags $C_{\text{in},h}(t) = C_r(t - \tau_{\text{plug}})$ governed by delay differential equations rather than instantaneous ODE coupling, smearing sharp concentration pulses via Taylor–Aris dispersion.
2. **Repeated sampling volume depletion:** Withdrawing $50\text{–}100\ \mu\text{L}$ LC-MS aliquots from a $500\ \mu\text{L}$ reservoir progressively shrinks $V_{\text{sys}}(t)$ (or dilutes concentrations if replaced with blank medium), accelerating apparent $k_{\text{elim}}$ over time unless sampling withdrawals are explicitly modeled in mass balance.
3. **Differential PDMS sorption of parent vs. polar metabolite:** Hydrophobic parent drugs typically have much larger $K_{\text{PDMS}}$ than their hydroxylated or glucuronidated metabolites, so wall sorption distorts apparent $f_m$ and $\text{AUC}_M / \text{AUC}_P$ unless both species are quantified in cell-free controls.
4. **Gravity-rocker bidirectional oscillatory flow:** Pumpless tilted-plate organ chips reverse flow direction periodically rather than circulating unidirectionally, invalidating continuous one-way CSTR/PFR recirculation equations unless oscillation period is much faster than $1/k_P$.
5. **Non-operational scope boundaries:** These coupled ODE and eigenvalue analyses model synthetic microfluidic loops only and do not predict human plasma pharmacokinetics, clinical dosing schedules, clinical trial outcomes, or FDA/EMA regulatory submissions.
