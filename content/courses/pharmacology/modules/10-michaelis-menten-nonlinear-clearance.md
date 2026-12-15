# Saturable Michaelis-Menten Elimination and Unbound Free-Fraction Scaling

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Nonlinear Capacity-Limited Elimination

When enzymatic or active-transport elimination saturates at high concentrations, first-order linear kinetics breaks down and mass loss follows Michaelis-Menten capacity-limited dynamics:

$$V\,\frac{dC}{dt} = -\frac{V_{\max}\,C}{K_m + C}, \qquad CL(C) = \frac{V_{\max}}{K_m + C},$$

where $V_{\max}$ [$\text{mg/h}$] is maximum elimination rate and $K_m$ [$\text{mg/L}$] is the concentration achieving half-maximal rate. In the linear regime ($C \ll K_m$), clearance approaches constant $V_{\max}/K_m$. In the zero-order saturated regime ($C \gg K_m$), elimination rate plateaus near $V_{\max}$ and concentration falls linearly rather than exponentially.

Separating variables integrates the impulse decay trajectory implicitly to:

$$t = \frac{V}{V_{\max}}\left[K_m \ln\!\left(\frac{C_0}{C(t)}\right) + \left(C_0 - C(t)\right)\right] = \frac{K_m \ln(C_0 / C(t)) + (C_0 - C(t))}{v_{\max}},$$

where $v_{\max} = V_{\max}/V$. Under constant zero-order inflow $R_0 < V_{\max}$, steady-state balance $R_0 = V_{\max} C_{\text{ss}}/(K_m + C_{\text{ss}})$ yields:

$$C_{\text{ss}} = \frac{K_m\,R_0}{V_{\max} - R_0}.$$

As $R_0$ approaches $V_{\max}$, $C_{\text{ss}}$ rises hyperbolically without bound—so small fractional increments in $R_0$ trigger disproportionately large increases in exposure.

## 2. Plasma-Protein Binding and the Unbound Concentration Hypothesis

Only unbound (free) solute $C_u = f_u C_{\text{total}}$ crosses membranes and engages receptors or metabolic enzymes. In a well-stirred linear low-extraction chamber ($f_u CL_{\text{int}} \ll Q_{\text{flow}}$), total clearance scales as $CL_{\text{total}} \approx f_u CL_{\text{int}}$. Under steady inflow $R_0$:

$$C_{\text{total,ss}} = \frac{R_0}{f_u CL_{\text{int}}}, \qquad C_{u,\text{ss}} = f_u C_{\text{total,ss}} = \frac{R_0}{CL_{\text{int}}}.$$

Remarkably, doubling free fraction $f_u$ halves $C_{\text{total,ss}}$ while leaving steady-state **unbound** concentration $C_{u,\text{ss}}$ strictly unchanged!

## 3. Worked Example: Saturable Singularity and Free-Fraction Balance

Suppose a synthetic chamber has $V_{\max} = 50.0\text{ mg/h}$, $K_m = 10.0\text{ mg/L}$, and $V = 10.0\text{ L}$ ($v_{\max} = 5.0\text{ mg/(L}\cdot\text{h)}$). At $C_0 = 20.0\text{ mg/L}$, the time required to decay to $C(t) = 5.0\text{ mg/L}$ is:

$$t = \frac{10.0 \ln(20.0/5.0) + (20.0 - 5.0)}{5.0} = \frac{13.863 + 15.0}{5.0} = 5.773\text{ h}.$$

Under constant inflow $R_0 = 30.0\text{ mg/h}$, $C_{\text{ss}} = 10.0(30.0)/(50.0 - 30.0) = 15.0\text{ mg/L}$. Increasing $R_0$ by $33\%$ to $40.0\text{ mg/h}$ jumps $C_{\text{ss}}$ by $167\%$ to $10.0(40.0)/10.0 = 40.0\text{ mg/L}$. Separately, for a low-extraction linear chamber with $R_0 = 12.0\text{ mg/h}$, $CL_{\text{int}} = 6.0\text{ L/h}$, and $f_u = 0.10$, $C_{\text{total,ss}} = 20.0\text{ mg/L}$ and $C_{u,\text{ss}} = 2.0\text{ mg/L}$.

## 4. Model Assumptions and Scope Boundaries

Integrated Michaelis-Menten equations assume constant $V_{\max}, K_m$, no product inhibition, and $R_0 < V_{\text{max}}$ for steady-state existence. Free-fraction invariance holds strictly in the low-extraction linear regime and makes no clinical displacement or dosing claims.
