# Electrochemical Transducers: Nernst Potentiometry and Amperometric Probes

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Potentiometric vs. Amperometric Electrochemical Sensing

Electrochemical sensors translate dissolved ionic activity or redox analyte concentration into electrical signals through two distinct operating regimes:
- **Zero-current potentiometry** (glass pH probes, ion-selective electrodes / ISEs): Measures an open-circuit interfacial equilibrium voltage $E$ proportional to the logarithm of ion activity $a_i$ without consuming analyte. Because glass sensing membranes exhibit extreme source impedances ($R_{\text{glass}} \sim 10\text{–}500\text{ M}\Omega$), readout circuits must draw virtually zero bias current.
- **Polarized amperometry** (Clark oxygen electrodes, planar chronoamperometric biosensors): Holds a working electrode at a fixed reducing or oxidizing potential so the redox reaction consumes analyte completely at the electrode surface, yielding a diffusion-limited current proportional linearly to bulk analyte concentration $C^*$.

## First-Principles Derivation

### Nernst Equilibrium Slope from Electrochemical Potential Balance

Consider an ion $i$ of integer charge $z$ and molar chemical activity $a_i$ distributed across a selectively permeable membrane separating an internal reference solution (fixed activity $a_{i,\text{int}}$, electric potential $\phi_{\text{int}}$) from an external sample solution (activity $a_i$, potential $\phi_{\text{ext}}$). At thermodynamic equilibrium, zero net ionic flux requires the **electrochemical potential** $\tilde{\mu}_i = \mu_i^\circ + R T \ln a_i + z F \phi$ to be equal on both sides of the membrane:

$$\mu_i^\circ + R T \ln a_{i,\text{int}} + z F \phi_{\text{int}} = \mu_i^\circ + R T \ln a_i + z F \phi_{\text{ext}}.$$

Solving for the interfacial potential difference $\Delta\phi = \phi_{\text{ext}} - \phi_{\text{int}}$ and absorbing all fixed reference-electrode and internal-solution constants into $E_0$ yields the **Nernst equation**:

$$E = E_0 + \frac{R T}{z F}\ln(a_i) = E_0 + S(T)\,\log_{10}(a_i), \qquad S(T) \equiv \frac{\ln(10)\,R\,T}{z\,F},$$

where $R = 8.31446\text{ J/(mol}\cdot\text{K)}$, $F = 96{,}485.3\text{ C/mol}$, and $\ln(10) \approx 2.302585$. Evaluating $S(T)$ at standard temperature $T = 298.15\text{ K}$ ($25.00^\circ\text{C}$) for a univalent ion ($z = +1$) gives the canonical Nernst slope:

$$S(298.15\text{ K}) = \frac{2.302585 \times 8.31446 \times 298.15}{1 \times 96{,}485.3} = 0.059159\text{ V/decade} \approx 59.16\text{ mV/decade}.$$

For hydrogen-ion glass electrodes ($\text{pH} = -\log_{10} a_{\text{H}^+}$), the slope is $-59.16\text{ mV/pH}$ at $298.15\text{ K}$ and scales linearly with absolute temperature ($-61.54\text{ mV/pH}$ at $310.15\text{ K}$), necessitating temperature measurement and pivoting about the probe's isopotential point ($\text{pH}_{\text{iso}} \approx 7.00$).

Differentiating $E = E_0 + \frac{RT}{zF}\ln a_i$ shows how tightly voltage errors constrain potentiometric precision:

$$\Delta E = \frac{R T}{z F}\,\frac{\Delta a_i}{a_i} \implies \frac{\Delta a_i}{a_i} = \frac{z F}{R T}\,\Delta E \approx 3.89\%\text{ per }1\text{ mV}\quad (z = 1,\; 298.15\text{ K}).$$

Because an electrometer with input bias current $I_B$ and finite input resistance $R_{\text{in}}$ loads a glass electrode of resistance $R_{\text{glass}}$ by $\Delta V_{\text{err}} = I_B R_{\text{glass}} + V_{\text{cell}}\,\frac{R_{\text{glass}}}{R_{\text{in}} + R_{\text{glass}}}$, keeping error under $0.1\text{ mV}$ across $R_{\text{glass}} = 200\text{ M}\Omega$ demands $R_{\text{in}} \ge 10^{12}\ \Omega$ and $I_B < 100\text{ fA}$ with driven PCB guard rings.

### Nikolskii–Eisenman Interfering-Ion Selectivity Bias

No real ion-selective membrane excludes competing ions $j$ of charge $z_j$ perfectly. Accounting for ion-exchange equilibrium at the membrane interface replaces $a_i$ inside the logarithm with an effective weighted sum, yielding the **Nikolskii–Eisenman equation**:

$$E = E_0 + \frac{\ln(10)\,R\,T}{z_i F}\,\log_{10}\!\left(a_i + \sum_{j \ne i} K_{ij}^{\text{pot}}\,a_j^{z_i / z_j}\right),$$

where $K_{ij}^{\text{pot}}$ is the dimensionless potentiometric selectivity coefficient. When a single interferent $j$ is present, the apparent fractional bias in inferred target activity is $\frac{a_{i,\text{app}} - a_i}{a_i} = K_{ij}^{\text{pot}}\,\frac{a_j^{z_i / z_j}}{a_i}$, inducing a voltage error $\Delta E_{\text{int}} = S(T)\log_{10}\!\left(1 + K_{ij}^{\text{pot}} a_j^{z_i/z_j} / a_i\right)$. For instance, an alkaline sodium error on a glass pH electrode ($K_{\text{H},\text{Na}}^{\text{pot}} \sim 10^{-12}$) is negligible at $\text{pH } 7$ yet causes a large negative pH bias at $\text{pH } 12$ in $0.1\text{ M }\text{Na}^+$, where $K_{\text{H},\text{Na}}^{\text{pot}} a_{\text{Na}^+} \sim 10^{-13}$ becomes comparable to $a_{\text{H}^+} = 10^{-12}$.

### Cottrell Planar Diffusion-Limited Amperometric Decay

Consider a flat planar working electrode of area $A$ immersed in an unstirred solution of redox analyte at uniform bulk concentration $C^*$ [$\text{mol/m}^3$] and diffusivity $D$ [$\text{m}^2/\text{s}$]. At $t = 0$, the electrode potential steps sharply into the mass-transport-limited regime so that surface concentration drops instantaneously to $C(0, t > 0) = 0$, while bulk concentration stays $C(x \to \infty, t) = C^*$. Analyte transport obeys Fick's second law in one dimension:

$$\frac{\partial C}{\partial t} = D\,\frac{\partial^2 C}{\partial x^2}, \qquad C(x, 0) = C^*, \quad C(0, t > 0) = 0.$$

Introducing the dimensionless similarity variable $\eta = \frac{x}{2\sqrt{D t}}$ reduces the PDE to the ordinary differential equation $C''(\eta) + 2\eta C'(\eta) = 0$. Integrating twice with $C(0) = 0$ and $C(\infty) = C^*$ yields the error-function concentration profile:

$$C(x, t) = C^*\,\operatorname{erf}\!\left(\frac{x}{2\sqrt{D t}}\right) = \frac{2 C^*}{\sqrt{\pi}}\int_0^{x/(2\sqrt{Dt})} e^{-u^2}\,du.$$

By Faraday's law and Fick's first law, the diffusion-limited current $i(t) = n F A D \left.\frac{\partial C}{\partial x}\right|_{x=0}$ (for $n$ electrons transferred per molecule) evaluates the surface concentration gradient $\left.\frac{\partial C}{\partial x}\right|_{x=0} = \frac{C^*}{\sqrt{\pi D t}}$, producing the **Cottrell equation**:

$$i(t) = n F A C^*\sqrt{\frac{D}{\pi t}}.$$

As the depletion boundary layer thickens as $\delta(t) = \sqrt{\pi D t}$, transient current decays as $t^{-1/2}$. To achieve a stable steady-state reading instead of indefinite $t^{-1/2}$ decay, an **amperometric Clark oxygen probe** confines the diffusion gradient inside a fixed polymer membrane of thickness $L_m$ and diffusivity $D_m$ ($C_m = S_m P_{\text{O}_2}$). Once $t \gg \tau_m \approx L_m^2 / (\pi^2 D_m)$, the concentration profile becomes linear across $L_m$, giving steady limiting current $I_{\text{lim}} = \frac{n F A D_m C_m}{L_m}$—double the sensitivity and $4\times$ faster settling when $L_m$ is halved.

## Quantitative Scaling & Regime Comparison

| Electrochemical Regime | Governing Equation | Output vs. Analyte Scaling | Limiting Time or Impedance Scale | Primary Calibration Vulnerability |
| --- | --- | --- | --- | --- |
| Ideal Nernst ISE ($z = 1$) | $E = E_0 + 59.16\text{ mV}\log_{10} a_i$ | Logarithmic ($3.89\%$ per mV) | $R_{\text{glass}} \sim 10\text{–}500\text{ M}\Omega$ | Slope drift with $T$; electrometer $I_B$ loading |
| Nikolskii–Eisenman interferent | $a_{\text{eff}} = a_i + K_{ij}^{\text{pot}} a_j^{z_i/z_j}$ | Flattens at low $a_i$ (detection floor) | Same high-impedance membrane | Alkaline error ($\text{Na}^+$ on glass pH); ionic matrix shift |
| Planar Cottrell step | $i(t) = n F A C^* \sqrt{D / (\pi t)}$ | Linear in $C^*$; decays as $t^{-1/2}$ | $\delta(t) = \sqrt{\pi D t}$ (unbounded) | Natural convection breaks $t^{-1/2}$ after $\sim 10\text{–}30\text{ s}$ |
| Membrane Clark probe | $I_{\text{lim}} = n F A D_m C_m / L_m$ | Linear in $P_{\text{O}_2}$ ($n = 4$) | $\tau_m \approx L_m^2 / (\pi^2 D_m)$ | Membrane biofouling increases effective $L_m$ |

## 3. Worked Example: Synthetic Nernst Shift, Clark Scaling, and Cottrell Decay

Suppose a synthetic glass pH probe ($E = 0\text{ mV}$ at $\text{pH}_{\text{iso}} = 7.00$) measures a $\text{pH } 4.00$ buffer at $T = 308.15\text{ K}$:

1. **Temperature-adjusted Nernst potential:** $|S(308.15)| = \frac{\ln(10) \times 8.31446 \times 308.15}{96{,}485.3} = 61.14\text{ mV/pH}$, yielding $E = +61.14 \times (7.00 - 4.00) = +183.4\text{ mV}$ (failing to compensate from $298.15\text{ K}$ introduces a $-5.94\text{ mV}$ error, nearly $0.10\text{ pH}$ unit).
2. **Steady Clark probe:** With $n = 4$, $A = 1.00 \times 10^{-6}\text{ m}^2$, $D_m = 1.80 \times 10^{-9}\text{ m}^2/\text{s}$, $L_m = 20.0\ \mu\text{m}$, and $C_m = 0.220\text{ mol/m}^3$, steady current is $I_{\text{lim}} = \frac{4 \times 96{,}485.3 \times 10^{-6} \times 1.80 \times 10^{-9} \times 0.220}{2.00 \times 10^{-5}} = 7.64\ \mu\text{A}$ and membrane lag is $\tau_m = \frac{(2.00 \times 10^{-5})^2}{\pi^2 (1.80 \times 10^{-9})} = 22.5\text{ ms}$.
3. **Cottrell transient check:** On a bare planar electrode ($A = 1.00 \times 10^{-6}\text{ m}^2$, $n = 1$, $C^* = 2.00\text{ mol/m}^3$, $D = 7.00 \times 10^{-10}\text{ m}^2/\text{s}$), the current at $t = 1.00\text{ s}$ is $i(1.00) = 1 \times 96{,}485.3 \times 10^{-6} \times 2.00 \times \sqrt{7.00 \times 10^{-10} / \pi} = 2.88\ \mu\text{A}$, dropping by $\sqrt{4} = 2\times$ to $1.44\ \mu\text{A}$ at $t = 4.00\text{ s}$.

## Model Breakdown & Hardware Confounders

Real electrochemical sensors exhibit non-idealities that confound idealized Nernst and Cottrell predictions:

- **Liquid-junction potential drift and activity coefficients:** Potentiometers sense **activity** $a_i = \gamma_i c_i$, not molar concentration $c_i$; shifts in background ionic strength alter $\gamma_i$ (Debye–Hückel effect) while clogged reference frits generate tens of millivolts of drifting liquid-junction potential.
- **Surface moisture leakage on high-impedance PCBs:** Humidity films across unguarded PCB solder mask create $10^{9}\text{–}10^{10}\ \Omega$ parallel leakage paths that shunt $R_{\text{glass}}$ and mimic sub-Nernstian slope loss.
- **Double-layer charging and ohmic $i R_u$ drop:** In Cottrell step experiments, early microsecond-to-millisecond currents are dominated by capacitive charging of the electrical double layer ($i_c = (V_{\text{step}}/R_u)e^{-t/(R_u C_{\text{dl}})}$), while uncompensated solution resistance $R_u$ distorts electrode overpotential at high currents.
- **Flow-sensitivity and biofouling in Clark probes:** Too-thin membranes let bulk fluid velocity modulate the external boundary layer (stirring artifact), while protein or biofilm deposition thickens the diffusion path and drifts sensitivity downward.

All parameters above are synthetic instructional models; clinical blood-gas analyzers, arterial monitoring, and medical regulatory clearances lie outside course scope.
