# Saturable Michaelis–Menten Elimination and Unbound Free-Fraction Scaling

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Nonlinear Capacity-Limited Elimination

Linear compartmental ODEs assume elimination rate scales strictly proportionally with concentration ($CL = \text{constant}$). Whenever enzymatic catalysis or active carrier-mediated transport saturates at elevated concentrations ($C \gtrsim K_m$), clearance becomes concentration-dependent and mass conservation follows the **Michaelis–Menten capacity-limited ODE**:

$$V\,\frac{dC}{dt} = R_{\text{in}} - \frac{V_{\max}\,C}{K_m + C}, \qquad CL(C) = \frac{V_{\max}}{K_m + C},$$

where $V_{\max}$ ($\text{mg/h}$) is maximum saturable elimination rate, $K_m$ ($\text{mg/L}$) is the Michaelis constant (concentration yielding $0.5\,V_{\max}$), and $R_{\text{in}}$ ($\text{mg/h}$) is constant zero-order inflow. Two limiting regimes frame the nonlinearity:
- **First-order linear limit ($C \ll K_m$):** $CL(C) \to CL_{\text{lin}} = V_{\max}/K_m$ (constant), recovering exponential decay with rate $k_{\text{lin}} = V_{\max}/(V K_m)$.
- **Zero-order saturated limit ($C \gg K_m$):** Elimination rate plateaus at constant $V_{\max}$, clearance collapses inversely with concentration ($CL(C) \approx V_{\max}/C$), and concentration declines linearly at constant slope $-V_{\max}/V$.

## 2. First-Principles Derivation: Integrated Decay, Steady-State Blow-Up, and Unbound Scaling

### 2.1 Integrated Logarithmic and Exact Lambert-$W$ Time Course ($R_{\text{in}} = 0$)

For an impulse decay ($R_{\text{in}} = 0$) starting from $C(0) = C_0$, write $v_{\max} = V_{\max}/V$ (concentration-rate units $\text{mg/(L}\cdot\text{h)}$) and separate variables:

$$\frac{K_m + C}{C}\,dC = -v_{\max}\,dt \implies \left(\frac{K_m}{C} + 1\right)dC = -v_{\max}\,dt.$$

Integrating both sides from $(0, C_0)$ to $(t, C(t))$ produces the exact implicit **integrated Michaelis–Menten decay relation**:

$$K_m \ln\!\left(\frac{C_0}{C(t)}\right) + \left(C_0 - C(t)\right) = v_{\max}\,t \implies t = \frac{V}{V_{\max}}\!\left[K_m \ln\!\left(\frac{C_0}{C(t)}\right) + \left(C_0 - C(t)\right)\right].$$

To invert this implicit relation into an explicit closed-form trajectory $C(t)$, divide through by $K_m$, isolate the $C(t)$ terms on one side, and exponentiate:

$$\frac{C(t)}{K_m} + \ln\!\left(\frac{C(t)}{K_m}\right) = \frac{C_0 - v_{\max} t}{K_m} + \ln\!\left(\frac{C_0}{K_m}\right) \implies \frac{C(t)}{K_m}\exp\!\left(\frac{C(t)}{K_m}\right) = \frac{C_0}{K_m}\exp\!\left(\frac{C_0 - v_{\max} t}{K_m}\right).$$

Applying the principal branch of the **Lambert-$W$ function** $W_0$ (defined by $W_0(z) e^{W_0(z)} = z$ for $z \ge 0$) yields the exact explicit concentration-time curve:

$$C(t) = K_m\,W_0\!\left[\frac{C_0}{K_m}\exp\!\left(\frac{C_0 - v_{\max} t}{K_m}\right)\right].$$

Notice that the instantaneous apparent half-life $t_{1/2,\text{inst}}(C) = \frac{\ln(2)\,V}{CL(C)} = \frac{\ln(2)\,V(K_m + C)}{V_{\max}}$ is *not* constant: it lengthens linearly with concentration $C$ at high concentrations and shrinks back toward $\ln(2)\,V K_m / V_{\max}$ as $C$ drops below $K_m$, giving semi-log decay traces a characteristic concave-down "hockey-stick" bow.

### 2.2 Super-Proportional Impulse AUC Scaling

To compute exact total exposure $\text{AUC}_{0\to\infty} = \int_0^\infty C(t)\,dt$ after an impulse mass $M_0 = V C_0$ without integrating the Lambert-$W$ function directly, substitute $dt = -\frac{V(K_m + C)}{V_{\max} C}\,dC$ into the integral:

$$\text{AUC}_{0\to\infty} = \int_{C_0}^{0} C\left(-\frac{V(K_m + C)}{V_{\max} C}\right)dC = \frac{V}{V_{\max}}\int_0^{C_0} (K_m + C)\,dC = \frac{V}{V_{\max}}\!\left(K_m C_0 + \frac{C_0^2}{2}\right).$$

Factoring out $M_0 = V C_0$ and linear clearance $CL_{\text{lin}} = V_{\max}/K_m$ exposes the exact nonlinear exposure inflation:

$$\text{AUC}_{0\to\infty} = \frac{M_0}{V_{\max}/K_m}\!\left(1 + \frac{C_0}{2 K_m}\right) = \frac{M_0}{CL_{\text{lin}}} + \frac{M_0^2}{2 V V_{\max}}.$$

Whereas linear elimination scales $\text{AUC} \propto M_0$, saturable Michaelis–Menten elimination adds a quadratic term $\propto M_0^2$: doubling impulse mass from $C_0 = 2 K_m$ to $C_0 = 4 K_m$ raises $\text{AUC}$ by a factor of $3.0$ rather than $2.0$, breaking linear superposition completely.

### 2.3 Disproportionate Steady-State Sensitivity ($dC_{\text{ss}}/dR_{\text{in}}$ Blow-Up as $R_{\text{in}} \to V_{\max}$)

Under constant zero-order inflow $R_{\text{in}} > 0$, a finite steady state exists *if and only if* $R_{\text{in}} < V_{\max}$. Setting $dC/dt = 0$ gives $R_{\text{in}} = \frac{V_{\max} C_{\text{ss}}}{K_m + C_{\text{ss}}}$, which solves directly to:

$$C_{\text{ss}} = \frac{K_m\,R_{\text{in}}}{V_{\max} - R_{\text{in}}}.$$

If $R_{\text{in}} \ge V_{\max}$, no finite steady state exists: concentration grows asymptotically linearly at rate $(R_{\text{in}} - V_{\max})/V$ without bound (capacity overload). Even below $V_{\max}$, differentiating $C_{\text{ss}}$ with respect to $R_{\text{in}}$ quantifies the explosive sensitivity near saturation:

$$\frac{dC_{\text{ss}}}{dR_{\text{in}}} = \frac{K_m(V_{\max} - R_{\text{in}}) - K_m R_{\text{in}}(-1)}{(V_{\max} - R_{\text{in}})^2} = \frac{K_m V_{\max}}{(V_{\max} - R_{\text{in}})^2}.$$

Dividing by $C_{\text{ss}}/R_{\text{in}}$ produces the dimensionless **steady-state relative sensitivity (local elasticity)**:

$$S_{R_{\text{in}}}^{C_{\text{ss}}} = \frac{d\ln C_{\text{ss}}}{d\ln R_{\text{in}}} = \frac{R_{\text{in}}}{C_{\text{ss}}}\frac{dC_{\text{ss}}}{dR_{\text{in}}} = \frac{V_{\max}}{V_{\max} - R_{\text{in}}} = 1 + \frac{C_{\text{ss}}}{K_m}.$$

In a linear chamber, $S = 1$ everywhere (a $10\%$ rise in $R_{\text{in}}$ produces a $10\%$ rise in $C_{\text{ss}}$). In a saturable chamber at $R_{\text{in}} = 0.80\,V_{\max}$, $S = 5.0$, and at $R_{\text{in}} = 0.90\,V_{\max}$, $S = 10.0$: tiny fractional perturbations in input rate trigger order-of-magnitude surges in steady-state concentration, while the time required to re-equilibrate to the new steady state also diverges!

### 2.4 Plasma-Protein Binding and the Unbound Concentration Hypothesis

Only unbound (free) solute $C_u = f_u C_{\text{total}}$ partitions across membranes and engages receptors or enzymes. In the well-stirred organ clearance model with flow rate $Q$ and unbound intrinsic clearance $CL_{\text{int}}$, total clearance obeys:

$$CL_{\text{total}} = \frac{Q\,f_u\,CL_{\text{int}}}{Q + f_u\,CL_{\text{int}}}.$$

- **Low-extraction linear limit ($f_u CL_{\text{int}} \ll Q$):** $CL_{\text{total}} \approx f_u CL_{\text{int}}$. Under steady inflow $R_0$:
  $$C_{\text{total,ss}} = \frac{R_0}{f_u CL_{\text{int}}}, \qquad C_{u,\text{ss}} = f_u C_{\text{total,ss}} = \frac{R_0}{CL_{\text{int}}}.$$
  Doubling unbound fraction $f_u$ halves $C_{\text{total,ss}}$ while leaving steady-state **unbound** concentration $C_{u,\text{ss}}$ strictly invariant!
- **High-extraction flow-limited limit ($f_u CL_{\text{int}} \gg Q$):** $CL_{\text{total}} \approx Q$, so $C_{\text{total,ss}} \approx R_0 / Q$ is invariant to $f_u$ while $C_{u,\text{ss}} \approx f_u R_0 / Q$ scales proportionally with $f_u$ during central inflow.

## 3. Quantitative Scaling & Regime Comparison

| Saturation / Extraction Regime | Governing Condition | Clearance $CL(C)$ or $CL_{\text{total}}$ | Steady-State Elasticity $S = d\ln C_{\text{ss}}/d\ln R_{\text{in}}$ | Key Quantitative Signature |
| --- | --- | --- | --- | --- |
| Linear unsaturated regime | $C \ll K_m$ ($R_{\text{in}} \ll V_{\max}$) | Constant $V_{\max}/K_m$ | $S \approx 1.0$ | Straight semi-log decay; $\text{AUC} \propto M_0$ |
| Mid-saturation transition | $C = K_m$ ($R_{\text{in}} = 0.5 V_{\max}$) | $0.5\,V_{\max}/K_m$ | $S = 2.0$ | $t_{1/2,\text{inst}}$ doubles; $1\%$ input rise raises $C_{\text{ss}}$ by $2\%$ |
| Near-capacity nonlinear regime | $R_{\text{in}} = 0.8\text{–}0.9\,V_{\max}$ | $\approx V_{\max}/C$ (collapsing) | $S = 5.0\text{–}10.0$ (steep blow-up) | Concave-down "hockey-stick" decay; quadratic $\text{AUC}$ growth |
| Capacity overload | $R_{\text{in}} \ge V_{\max}$ | Saturation ceiling $V_{\max}$ | Undefined (no steady state) | Unbounded linear accumulation at slope $(R_{\text{in}} - V_{\max})/V$ |
| Low-extraction protein binding | $f_u CL_{\text{int}} \ll Q$ | $CL_{\text{total}} \approx f_u CL_{\text{int}}$ | $C_{u,\text{ss}} = R_0/CL_{\text{int}}$ invariant to $f_u$ | Changing $f_u$ shifts total $C_{\text{ss}}$ inversely but spares free $C_{u,\text{ss}}$ |
| High-extraction protein binding | $f_u CL_{\text{int}} \gg Q$ | $CL_{\text{total}} \approx Q$ | $C_{u,\text{ss}} \approx f_u R_0 / Q$ scales with $f_u$ | Flow-limited total clearance; $f_u$ change directly shifts $C_{u,\text{ss}}$ |

## 4. Worked Example: Saturable Singularity, Elasticity, and Free-Fraction Balance

Suppose a synthetic chamber has $V_{\max} = 50.0\text{ mg/h}$, $K_m = 10.0\text{ mg/L}$, and $V = 10.0\text{ L}$ ($v_{\max} = 5.0\text{ mg/(L}\cdot\text{h)}$).

1. **Integrated decay and impulse AUC:** Starting from $C_0 = 20.0\text{ mg/L}$ ($M_0 = 200.0\text{ mg}$), the time to decay to $C(t) = 5.0\text{ mg/L}$ is:
   $$t = \frac{10.0 \ln(20.0/5.0) + (20.0 - 5.0)}{5.0} = \frac{13.863 + 15.0}{5.0} = 5.773\text{ h}.$$
   Exact total impulse exposure is $\text{AUC}_{0\to\infty} = \frac{200.0}{5.0}(1 + \frac{20.0}{20.0}) = 40.0(2.0) = 80.0\text{ mg}\cdot\text{h/L}$—double the naive linear prediction $M_0 / (V_{\max}/K_m) = 40.0\text{ mg}\cdot\text{h/L}$.
2. **Steady-state blow-up and elasticity:** Under constant inflow $R_{\text{in}} = 30.0\text{ mg/h}$, $C_{\text{ss}} = 10.0(30.0)/(50.0 - 30.0) = 15.0\text{ mg/L}$ with elasticity $S = 50.0 / 20.0 = 2.50$. Increasing $R_{\text{in}}$ by $33.3\%$ to $40.0\text{ mg/h}$ jumps $C_{\text{ss}}$ by $167\%$ to $10.0(40.0)/10.0 = 40.0\text{ mg/L}$, while elasticity doubles to $S = 50.0 / 10.0 = 5.00$.
3. **Unbound free-fraction invariance:** In a separate low-extraction linear chamber ($R_0 = 12.0\text{ mg/h}$, $CL_{\text{int}} = 6.0\text{ L/h}$, $f_u = 0.10$), $C_{\text{total,ss}} = 20.0\text{ mg/L}$ and $C_{u,\text{ss}} = 2.0\text{ mg/L}$. Raising $f_u$ to $0.20$ cuts $C_{\text{total,ss}}$ to $10.0\text{ mg/L}$ while keeping $C_{u,\text{ss}} = 2.0\text{ mg/L}$ unchanged.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Parallel linear elimination pathway ($CL_{\text{lin}}$):** Adding an unsaturable clearance path ($V dC/dt = R_{\text{in}} - \frac{V_{\max} C}{K_m + C} - CL_{\text{lin}} C$) eliminates true capacity-overload divergence ($C_{\text{ss}}$ remains finite even for $R_{\text{in}} > V_{\max}$), though elasticity still peaks sharply near $C \sim K_m$.
- **Product inhibition and substrate inhibition:** Accumulated metabolites competing for the enzyme active site mimic slow decay and distort fitted $(V_{\max}, K_m)$ across repeated cycles.
- **Saturable plasma-protein binding ($f_u(C)$):** If binding sites on carrier proteins saturate at high $C_{\text{total}}$, $f_u$ increases with concentration, creating concentration-dependent apparent volume $V(C)$ alongside nonlinear elimination.
- **Poor parameter identifiability from a single low-concentration curve:** When $C_0 \ll K_m$, only the ratio $V_{\max}/K_m$ is identifiable; separating $V_{\max}$ from $K_m$ requires sampling well above $K_m$ across multiple input rates.

All chambers and saturable transport parameters represent abstract synthetic benchmarks with no clinical displacement or therapeutic claims.
