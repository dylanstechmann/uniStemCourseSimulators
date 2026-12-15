# Two-Compartment Synthetic Mass-Balance ODEs and Bi-Exponential Eigenvalues

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Coupled Two-Chamber System and Characteristic Polynomial

Many synthetic transport systems exhibit an initial rapid drop from the sampled central chamber ($V_1$) followed by a slower terminal decay as mass equilibrates reversibly with a peripheral chamber ($V_2$). Denoting central mass $A_1(t) = V_1 C_1(t)$, peripheral mass $A_2(t)$, irreversible central exit rate $k_{10} = CL/V_1$, and inter-compartmental exchange constants $k_{12}, k_{21}$, the linear system reads:

$$\frac{dA_1}{dt} = -(k_{10} + k_{12})A_1 + k_{21} A_2, \qquad \frac{dA_2}{dt} = k_{12} A_1 - k_{21} A_2.$$

Eliminating $A_2$ yields a second-order ODE whose eigenvalues $-\alpha$ and $-\beta$ ($\alpha > \beta > 0$) satisfy $\lambda^2 - (k_{10} + k_{12} + k_{21})\lambda + k_{10}k_{21} = 0$. Therefore:

$$\alpha + \beta = k_{10} + k_{12} + k_{21}, \qquad \alpha \beta = k_{10} k_{21},$$

with explicit roots:

$$\alpha, \beta = \frac{(k_{10} + k_{12} + k_{21}) \pm \sqrt{(k_{10} + k_{12} + k_{21})^2 - 4 k_{10} k_{21}}}{2}.$$

## 2. Bi-Exponential Trajectory, $V_{\text{ss}}$, and Volume Hierarchy

For an impulse mass $M_0$ placed into $V_1$ at $t = 0$ ($A_2(0) = 0$, $C_1(0) = M_0/V_1$), the central concentration follows $C_1(t) = A e^{-\alpha t} + B e^{-\beta t}$, where:

$$A = C_1(0)\,\frac{\alpha - k_{21}}{\alpha - \beta}, \qquad B = C_1(0)\,\frac{k_{21} - \beta}{\alpha - \beta}.$$

Integrating $C_1(t)$ preserves clearance mass balance: $\text{AUC}_{0\to\infty} = \frac{A}{\alpha} + \frac{B}{\beta} = \frac{M_0}{CL}$. At steady state ($dA_2/dt = 0$), $A_{2,\text{ss}} = (k_{12}/k_{21}) A_{1,\text{ss}}$, giving the equilibrium steady-state volume of distribution:

$$V_{\text{ss}} = V_1\left(1 + \frac{k_{12}}{k_{21}}\right).$$

During the terminal $\beta$-phase, peripheral mass exceeds equilibrium ($A_2/A_1 = k_{12}/(k_{21} - \beta) > k_{12}/k_{21}$), producing the strict inequality $V_1 < V_{\text{ss}} < V_\beta = CL/\beta$.

## 3. Worked Example: Eigenvalue Decomposition and Bi-Exponential AUC

Consider a synthetic two-chamber system with $V_1 = 10.0\text{ L}$, $k_{10} = 0.30\text{ h}^{-1}$, $k_{12} = 0.50\text{ h}^{-1}$, and $k_{21} = 0.20\text{ h}^{-1}$. Here $\alpha + \beta = 1.00\text{ h}^{-1}$ and $\alpha\beta = 0.060\text{ h}^{-2}$, so:

$$\alpha = \frac{1.00 + \sqrt{1.00 - 0.24}}{2} = 0.9359\text{ h}^{-1}, \qquad \beta = \frac{1.00 - \sqrt{0.76}}{2} = 0.06411\text{ h}^{-1}.$$

Clearance is $CL = k_{10} V_1 = 3.0\text{ L/h}$, and $V_{\text{ss}} = 10.0(1 + 0.50/0.20) = 35.0\text{ L}$, whereas $V_\beta = 3.0 / 0.06411 = 46.80\text{ L} > V_{\text{ss}}$. For an impulse $M_0 = 90.0\text{ mg}$ ($C_1(0) = 9.0\text{ mg/L}$), $A = 9.0(0.9359 - 0.20)/0.8718 = 7.598\text{ mg/L}$ and $B = 1.402\text{ mg/L}$, confirming $\text{AUC} = 7.598/0.9359 + 1.402/0.06411 = 30.0\text{ mg}\cdot\text{h/L} = 90.0/3.0$.

## 4. Model Assumptions and Scope Boundaries

Two-compartment mammillary models assume elimination occurs exclusively from the central chamber ($k_{20} = 0$) and that both chambers remain internally well mixed. Models describe abstract synthetic systems without human compartmental extrapolation.
