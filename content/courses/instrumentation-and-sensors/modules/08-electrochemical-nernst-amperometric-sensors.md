# Electrochemical Transducers: Nernst Potentiometry and Amperometric Probes

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Potentiometric Ion-Selective Electrodes and Electrometer Loading

Potentiometric sensors—such as glass pH electrodes and ion-selective electrodes (ISEs)—measure zero-current interfacial equilibrium potential governed by the Nernst equation:

$$E = E_0 + \frac{R T}{z F} \ln(a_i) = E_0 + S(T)\,\log_{10}(a_i), \qquad S(T) = \frac{\ln(10)\,R\,T}{z\,F},$$

where $R = 8.31446\text{ J/(mol}\cdot\text{K)}$, $F = 96{,}485.3\text{ C/mol}$, $z$ is ion charge, and $a_i$ is chemical activity. At $T = 298.15\text{ K}$ and $z = +1$, the theoretical Nernst slope is $+59.16\text{ mV/decade}$ (or $-59.16\text{ mV/pH}$ because $\text{pH} = -\log_{10} a_{\text{H}^+}$). Because $S(T) \propto T$, a calibration performed at $298.15\text{ K}$ incurs systematic slope error at $310.15\text{ K}$ unless temperature is measured and the curves pivoted around the electrode's isopotential point ($\text{pH}_{\text{iso}} \approx 7.00$). Real electrodes also respond weakly to interfering ions $j$ via the Nikolsky–Eisenman equation $E = E_0 + S\log_{10}(a_i + K_{ij}^{\text{pot}} a_j^{z_i/z_j})$.

Converting a potentiometric voltage error $\Delta E$ into relative activity error shows strict sensitivity: $\frac{\Delta a_i}{a_i} \approx \frac{z F}{RT}\Delta E$ ($\sim 3.9\%$ error per $1\text{ mV}$ at $298\text{ K}$, $z=1$). Because glass pH membranes exhibit huge source impedance ($R_{\text{glass}} \sim 10\text{–}500\text{ M}\Omega$), standard op-amps with nanoamp bias currents or $10\text{ M}\Omega$ input impedance destroy accuracy:

$$\Delta V_{\text{err}} = I_B\,R_{\text{glass}} + V_{\text{cell}}\,\frac{R_{\text{glass}}}{R_{\text{in}} + R_{\text{glass}}}.$$

Reliable potentiometry therefore demands CMOS/JFET electrometer front ends ($R_{\text{in}} \ge 10^{12}\ \Omega$, $I_B < 100\text{ fA}$) surrounded by driven guard rings on clean PTFE/PCB standoffs to block surface moisture leakage currents.

## 2. Amperometric Clark Oxygen Diffusion Probes

Unlike zero-current potentiometry, an **amperometric Clark probe** polarizes a noble-metal cathode behind an $\text{O}_2$-permeable polymer membrane at sufficient negative potential to consume all oxygen reaching the cathode surface ($n = 4$ electrons per $\text{O}_2$ molecule). Under steady-state Fickian diffusion across membrane thickness $L_m$ with diffusivity $D_m$ and dissolved membrane concentration $C_m = S_m P_{\text{O}_2}$:

$$I_{\text{lim}} = \frac{n\,F\,A\,D_m\,C_m}{L_m}, \qquad \tau_m \approx \frac{L_m^2}{\pi^2 D_m}.$$

Because the membrane imposes the rate-limiting diffusion barrier ($L_m \sim 15\text{–}50\ \mu\text{m}$), steady current scales linearly with oxygen partial pressure $P_{\text{O}_2}$ and remains much less sensitive to bulk fluid stirring than an exposed bare electrode. Halving $L_m$ doubles output current $I_{\text{lim}}$ and reduces membrane response lag $\tau_m$ fourfold ($L_m^2$ scaling).

## 3. Worked Example: Synthetic Nernst Shift and Clark Probe Scaling

Suppose a synthetic glass pH probe ($E = 0\text{ mV}$ at $\text{pH}_{\text{iso}} = 7.00$) measures a buffer at $\text{pH} = 4.00$ and $T = 308.15\text{ K}$. The Nernst slope magnitude is:

$$|S(308.15)| = \frac{\ln(10) \times 8.31446 \times 308.15}{96485.3} = 61.14\text{ mV/pH},$$

giving $E = +61.14 \times (7.00 - 4.00) = +183.4\text{ mV}$ (whereas using the $298.15\text{ K}$ slope $59.16\text{ mV/pH}$ would underestimate by $5.94\text{ mV}$). Separately, a Clark probe ($n=4$, $A = 1.00 \times 10^{-6}\text{ m}^2$, $D_m = 1.80 \times 10^{-9}\text{ m}^2/\text{s}$, $L_m = 20.0\ \mu\text{m}$, $C_m = 0.220\text{ mol/m}^3$) produces $I_{\text{lim}} = \frac{4 \times 96485.3 \times 10^{-6} \times 1.80\times 10^{-9} \times 0.220}{2.00\times 10^{-5}} = 7.64\ \mu\text{A}$ and membrane diffusion lag $\tau_m = \frac{(2.00\times 10^{-5})^2}{\pi^2 (1.80\times 10^{-9})} = 22.5\text{ ms}$.

## 4. Model Assumptions and Scope Boundaries

Ideal Nernst and Clark equations assume unit activity coefficients at low ionic strength, zero liquid-junction potential drift, negligible oxygen depletion in the sample boundary layer, and uniform membrane thickness. Clinical blood-gas analyzers, patient arterial monitoring, and medical regulatory clearances are outside course scope.
