# Abstract One-Compartment Mass-Balance ODEs: Clearance, Volume, and AUC

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Fundamental Mass Balance: $CL$ and $V$ as Primary Constants

In an idealized, instantaneously mixed synthetic chamber of apparent distribution volume $V$ [$\text{L}$] undergoing first-order irreversible outflow clearance $CL$ [$\text{L/h}$], total solute mass $A(t) = V C(t)$ satisfies conservation of mass:

$$V\,\frac{dC}{dt} = R_{\text{in}}(t) - CL\,C(t).$$

Notice that $V$ and $CL$ are independent physical/transport parameters, whereas the first-order elimination rate constant $k_e$ [$\text{h}^{-1}$] and half-life $t_{1/2}$ [$\text{h}$] are derived secondary ratios:

$$k_e = \frac{CL}{V}, \qquad t_{1/2} = \frac{\ln(2)}{k_e} = \frac{\ln(2)\,V}{CL}.$$

Following an instantaneous synthetic impulse mass $M_0$ at $t = 0$ ($R_{\text{in}} = 0$, $C_0 = M_0 / V$), solving the linear ODE gives $C(t) = C_0 e^{-k_e t}$. Integrating from zero to infinity defines total area under the concentration-time curve ($\text{AUC}_{0\to\infty}$):

$$\text{AUC}_{0\to\infty} = \int_0^{\infty} C(t)\,dt = \frac{C_0}{k_e} = \frac{M_0/V}{CL/V} = \frac{M_0}{CL}.$$

Thus $\text{AUC}_{0\to\infty}$ depends solely on input mass and clearance, remaining strictly invariant to changes in distribution volume $V$.

## 2. Constant Zero-Order Input and Approach to Steady State

When a constant zero-order mass inflow $R_0$ [$\text{mg/h}$] begins at $t = 0$ from $C(0) = 0$, integrating $V dC/dt = R_0 - CL\,C$ yields:

$$C(t) = C_{\text{ss}}\left(1 - e^{-k_e t}\right), \qquad C_{\text{ss}} = \frac{R_0}{CL}.$$

Because exponential approach depends solely on $k_e$, the system reaches $50\%$ of $C_{\text{ss}}$ in $1\,t_{1/2}$, $75\%$ in $2\,t_{1/2}$, $90\%$ in $3.32\,t_{1/2}$, and $96.88\%$ in $5\,t_{1/2}$. Changing $R_0$ scales $C_{\text{ss}}$ proportionally without altering the time required to reach steady state.

## 3. Non-Compartmental Trapezoidal AUC Estimation

For discrete sampled synthetic traces $(t_i, C_i)$, linear trapezoidal integration approximates finite-interval exposure, while the terminal tail beyond the last sample $t_n$ extrapolates assuming constant terminal $k_e$:

$$\text{AUC}_{0\to t_n} \approx \sum_{i=1}^{n-1} \frac{C_i + C_{i+1}}{2}(t_{i+1} - t_i), \qquad \text{AUC}_{t_n\to\infty} = \frac{C_n}{k_e}.$$

## 4. Worked Example: Impulse vs. Zero-Order Chamber Balance

Suppose a synthetic chamber has $V = 25.0\text{ L}$ and $CL = 5.0\text{ L/h}$. Its derived rate constant and half-life are $k_e = 5.0/25.0 = 0.20\text{ h}^{-1}$ and $t_{1/2} = \ln(2)/0.20 = 3.466\text{ h}$. An impulse input $M_0 = 100.0\text{ mg}$ produces $C_0 = 4.0\text{ mg/L}$ and $\text{AUC}_{0\to\infty} = 100.0 / 5.0 = 20.0\text{ mg}\cdot\text{h/L}$. If instead a steady inflow $R_0 = 15.0\text{ mg/h}$ is applied from $C(0)=0$, steady-state concentration settles at $C_{\text{ss}} = 15.0/5.0 = 3.0\text{ mg/L}$, reaching $C(6.931\text{ h}) = 3.0(1 - 0.25) = 2.25\text{ mg/L}$ after two half-lives.

## 5. Model Assumptions and Scope Boundaries

Linear one-compartment equations assume instantaneous mixing across the chamber, time-invariant $V$ and $CL$, and first-order unsaturated elimination. All chambers and mass inputs are purely abstract mathematical constructs with no human or animal dosing prescriptions.
