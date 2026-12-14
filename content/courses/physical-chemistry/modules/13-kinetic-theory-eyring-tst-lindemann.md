# Kinetic Theory of Gases, Eyring Transition-State Theory, and Lindemann Mechanisms

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Maxwell–Boltzmann Speed Distribution and Gas-Phase Collisions

In a gas of molar mass $M$ (molecular mass $m$) at temperature $T$, molecular speeds follow the 3D Maxwell–Boltzmann probability density $f(v) = 4\pi \left(\frac{m}{2\pi k_B T}\right)^{3/2} v^2 e^{-m v^2/(2 k_B T)}$. Three characteristic speeds quantify thermal motion:

$$v_{\text{mp}} = \sqrt{\frac{2 R T}{M}}, \qquad v_{\text{avg}} = \sqrt{\frac{8 R T}{\pi M}}, \qquad v_{\text{rms}} = \sqrt{\frac{3 R T}{M}}.$$

With collision cross section $\sigma = \pi d^2$ and number density $\mathcal{N} = P / (k_B T)$, a single molecule undergoes collision frequency $z = \sqrt{2}\,\sigma\,v_{\text{avg}}\,\mathcal{N}$ and travels a **mean free path** $\lambda = \frac{k_B T}{\sqrt{2}\,\sigma\,P}$. Effusion flux through a small pinhole of area $A_0$ into vacuum scales as $Z_w A_0 = \frac{P A_0}{\sqrt{2\pi m k_B T}}$ (Graham's $M^{-1/2}$ law).

## 2. Eyring Transition-State Theory (TST)

Moving beyond empirical Arrhenius pre-exponential factors $A$, **Eyring transition-state theory** assumes quasi-equilibrium ($K^\ddagger$) between reactants and an activated complex at the saddle point of the potential energy surface, converting one vibrational reaction-coordinate mode into translational passage at frequency $k_B T / h$:

$$k_{\text{TST}}(T) = \kappa\,\frac{k_B T}{h}\,K^\ddagger = \kappa\,\frac{k_B T}{h}\,\exp\left(\frac{\Delta S^\ddagger}{R} - \frac{\Delta H^\ddagger}{R T}\right),$$

where $\kappa \le 1$ is the transmission coefficient. Rearranging into an **Eyring plot** of $\ln(k/T)$ versus $1/T$ yields slope $-\Delta H^\ddagger / R$ and intercept $\ln(k_B/h) + \Delta S^\ddagger / R$ (assuming $\kappa = 1$). Negative $\Delta S^\ddagger$ characterizes associative bimolecular steps where two molecules lose translational freedom upon forming a single tight transition state.

## 3. Unimolecular Falloff: The Lindemann–Hinshelwood Mechanism

Apparently first-order gas-phase isomerizations $A \to P$ actually require collisional activation by bath gas $M$:

$$A + M \underset{k_{-1}}{\stackrel{k_1}{\rightleftharpoons}} A^* + M, \qquad A^* \xrightarrow{k_2} P.$$

Applying the **steady-state approximation** ($d[A^*]/dt \approx 0$) gives $[A^*] = \frac{k_1 [A][M]}{k_{-1}[M] + k_2}$, yielding an effective unimolecular rate constant:

$$k_{\text{uni}} = \frac{k_1 k_2 [M]}{k_{-1}[M] + k_2}.$$

- **High-pressure limit ($k_{-1}[M] \gg k_2$):** $k_{\text{uni}} \to k_\infty = k_1 k_2 / k_{-1}$ (first order in $[A]$, zero order in $[M]$).
- **Low-pressure falloff limit ($k_{-1}[M] \ll k_2$):** $k_{\text{uni}} \to k_1 [M]$ (second order overall: rate $= k_1[A][M]$). Plotting $1/k_{\text{uni}}$ against $1/[M]$ gives a straight line with intercept $1/k_\infty$ and slope $1/k_1$.

## 4. Worked Example: Mean Free Path, Eyring Rate, and Lindemann Falloff

1. **Mean free path:** A synthetic gas with collision diameter $d = 3.60 \times 10^{-10}\text{ m}$ ($\sigma = \pi d^2 = 4.0715 \times 10^{-19}\text{ m}^2$) at $T = 300.0\text{ K}$ and $P = 1.00 \times 10^5\text{ Pa}$:
   $$\lambda = \frac{1.380649 \times 10^{-23} \times 300.0}{\sqrt{2}(4.0715 \times 10^{-19})(1.00 \times 10^5)} = 7.193 \times 10^{-8}\text{ m} = 71.93\text{ nm}.$$
2. **Eyring TST rate:** At $T = 400.0\text{ K}$ with $\kappa = 1$, $\Delta H^\ddagger = 75.0\text{ kJ/mol}$, and $\Delta S^\ddagger = -40.0\text{ J/(mol}\cdot\text{K)}$:
   $$k_{\text{TST}} = \frac{k_B(400.0)}{h}\exp\left(\frac{-40.0}{8.31446} - \frac{75{,}000}{8.31446 \times 400.0}\right) = 8.3346 \times 10^{12}\,e^{-27.3627} = 10.97\text{ s}^{-1}.$$
3. **Lindemann falloff:** If $k_\infty = 5.00 \times 10^{-4}\text{ s}^{-1}$ and $k_1 = 2.00 \times 10^{-2}\text{ M}^{-1}\text{s}^{-1}$, then at $[M] = 0.0250\text{ M}$ (where $k_1[M] = k_\infty$), $k_{\text{uni}} = \frac{k_\infty (k_1 [M])}{k_\infty + k_1[M]} = 2.50 \times 10^{-4}\text{ s}^{-1}$.

## 5. Model Assumptions and Scope Boundaries

Simple Lindemann theory assumes a single energy-independent dissociation rate $k_2$ above threshold; quantitative unimolecular falloff requires RRKM energy-dependent $k(E)$ integration. Eyring TST assumes no barrier recrossing ($\kappa = 1$) and neglects quantum tunneling. No chemical weapon kinetics, hazardous synthesis, or human pharmacokinetic dosing is represented.
