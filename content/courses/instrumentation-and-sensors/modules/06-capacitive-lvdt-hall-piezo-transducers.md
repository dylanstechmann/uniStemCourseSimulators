# Capacitive, Inductive (LVDT), Hall-Effect, and Piezoelectric Transducers

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Reactive and Electromagnetic Transduction Overview

Whereas resistive bridges and RTDs dissipate continuous Joule heat, **capacitive**, **inductive (LVDT)**, **Hall-effect**, and **piezoelectric** transducers convert displacement, magnetic flux, or dynamic force via electric fields, magnetic coupling, Lorentz forces, or crystal polarization. Selecting among them hinges on static (DC) versus dynamic (AC) capability, intrinsic linearity, stray cable sensitivity, and electromagnetic interference immunity.

## First-Principles Derivation

### Differential Capacitive Bridge Linearization and Stray-Capacitance Effects

A single parallel-plate gap capacitor with plate area $A$, permittivity $\varepsilon = \varepsilon_0 \varepsilon_r$, and nominal spacing $d_0$ exhibits hyperbolic displacement sensitivity $C(x) = \varepsilon A / (d_0 - x) \approx C_0[1 + (x/d_0) + (x/d_0)^2 + \dots]$, introducing substantial quadratic distortion ($10\%$ error at $x / d_0 = 0.10$) plus direct sensitivity to dielectric humidity drift in $\varepsilon_r$.

Placing a movable center electrode symmetrically between two fixed outer plates forms a complementary differential pair $C_1(x) = \frac{\varepsilon A}{d_0 - x}$ and $C_2(x) = \frac{\varepsilon A}{d_0 + x}$. Computing the normalized ratiometric difference cancels $\varepsilon A$ and both hyperbolic denominators identically:

$$\frac{C_1 - C_2}{C_1 + C_2} = \frac{\frac{\varepsilon A}{d_0 - x} - \frac{\varepsilon A}{d_0 + x}}{\frac{\varepsilon A}{d_0 - x} + \frac{\varepsilon A}{d_0 + x}} = \frac{(d_0 + x) - (d_0 - x)}{(d_0 + x) + (d_0 - x)} = \frac{2 x}{2 d_0} = \frac{x}{d_0}.$$

Driving the outer plates with anti-phase AC sinusoids $+V_d \sin(\omega t)$ and $-V_d \sin(\omega t)$ yields an unloaded center-node voltage by capacitive voltage division:

$$V_{\text{center}} = V_d\,\frac{C_1 - C_2}{C_1 + C_2} = V_d\,\frac{x}{d_0},$$

achieving **exact geometric linearity** across $|x| < d_0$ and complete rejection of uniform dielectric permittivity drift! However, if unbuffered coaxial cable capacitance $C_{\text{stray}}$ shunts the center node to ground, nodal charge conservation gives:

$$V_{\text{center,loaded}} = V_d\,\frac{C_1 - C_2}{C_1 + C_2 + C_{\text{stray}}} = V_d\,\frac{x}{d_0}\!\left[1 + \frac{C_{\text{stray}}}{2 C_0}\!\left(1 - \frac{x^2}{d_0^2}\right)\right]^{-1},$$

which both attenuates amplitude and reintroduces cubic nonlinearity unless eliminated by a **driven active guard** or an inverting op-amp virtual-ground current-to-voltage stage.

### LVDT Mutual-Inductance Balance and Synchronous Demodulation

A **Linear Variable Differential Transformer (LVDT)** excites a primary solenoid with carrier $v_p(t) = V_p \cos(\omega_c t)$ coupled magnetically through a movable ferromagnetic core of position $x$ to two symmetric, series-opposing secondary windings with mutual inductances $M_1(x) = M_0 + \gamma x$ and $M_2(x) = M_0 - \gamma x$ inside the linear stroke. By Faraday's law, the net open-circuit secondary voltage is:

$$v_{\text{sec}}(t) = (M_1 - M_2)\,\frac{di_p}{dt} = 2\gamma x\,I_p \omega_c \sin(\omega_c t) = S_{\text{ac}}\,x\,\cos(\omega_c t - \tfrac{\pi}{2}).$$

At $x = 0$, induced EMFs cancel identically; reversing core displacement across null flips the carrier phase by $180^\circ$. Simple diode rectification loses sign information, so an LVDT requires **synchronous phase-sensitive demodulation** (multiplying $v_{\text{sec}}$ by a phase-aligned carrier reference and low-pass filtering) to recover signed linear output $V_{\text{dc}} = S_{\text{LVDT}}\,x$ with zero mechanical sliding friction.

### Hall-Effect Voltage from Lorentz-Force Equilibrium

Consider a rectangular semiconductor Hall plate of width $w$ (along $y$) and thickness $t$ (along $z$) carrying uniform bias current $I$ along $+x$ in a perpendicular magnetic flux density $B$ along $+z$. For charge carriers of charge $q$ (with $q = -e$ for electrons, carrier density $n$, and drift velocity $v_d$ along $x$), current relates to drift speed via $I = n q v_d (w t)$. The magnetic Lorentz force $\mathbf{F}_B = q(\mathbf{v}_d \times \mathbf{B})$ deflects carriers laterally until accumulated edge charge builds a transverse Hall electric field $E_H = V_H / w$ satisfying steady force equilibrium:

$$q E_H - q v_d B = 0 \implies \frac{V_H}{w} = v_d B = \left(\frac{I}{n e w t}\right) B \implies V_H = \frac{I B}{n e t} = \frac{R_H}{t}\,I B,$$

where $R_H = 1 / (n e)$ is the Hall coefficient (magnitude). Remarkably, plate width $w$ cancels out completely: maximizing Hall sensitivity requires **thin plates** ($t \sim 1\text{–}10\ \mu\text{m}$) and **moderate carrier density** ($n \sim 10^{21}\text{–}10^{23}\text{ m}^{-3}$ in doped semiconductors such as InSb or GaAs, vastly higher $R_H$ than metals where $n \sim 10^{29}\text{ m}^{-3}$).

### Piezoelectric Charge-Amplifier vs. Voltage-Amplifier Transfer Functions

Straining a piezoelectric crystal or poled ceramic (quartz, PZT) displaces bound lattice dipoles, generating surface charge $q(t) = d_{33} F(t)$ proportional to dynamic axial force $F(t)$. The crystal behaves electrically as a charge generator $q$ in parallel with its own capacitance $C_s$ and leakage resistance $R_s$, connected via coaxial cable capacitance $C_c$ to the readout circuit:

1. **Voltage-amplifier mode (input impedance $R_{\text{in}} \parallel C_{\text{in}}$):** Charge divides across total shunt capacitance $C_{\text{tot}} = C_s + C_c + C_{\text{in}}$ while bleeding through $R_{\text{tot}} = R_s \parallel R_{\text{in}}$, giving:
   $$H_V(j\omega) = \frac{V_{\text{in}}}{F} = \frac{d_{33}}{C_s + C_c + C_{\text{in}}}\,\frac{j\omega R_{\text{tot}} C_{\text{tot}}}{1 + j\omega R_{\text{tot}} C_{\text{tot}}}.$$
   Midband sensitivity scales inversely with cable length ($C_c$), so swapping a $1\text{ m}$ cable for a $5\text{ m}$ cable destroys calibration!
2. **Charge-amplifier mode (inverting op-amp with feedback $C_f \parallel R_f$):** Ideal virtual ground holds the inverting input node at $0\text{ V}$, so zero voltage develops across $C_s + C_c$ and $100\%$ of current $i_q = dq / dt = j\omega q$ flows into the parallel feedback impedance $Z_f = \frac{R_f}{1 + j\omega R_f C_f}$:
   $$V_{\text{out}}(j\omega) = -j\omega q\,Z_f = -\frac{d_{33} F}{C_f}\,\frac{j\omega R_f C_f}{1 + j\omega R_f C_f}, \qquad f_c = f_L = \frac{1}{2\pi R_f C_f}.$$

In the midband ($f \gg f_c$), gain $|V_{\text{out}}| = d_{33} F / C_f$ is **strictly independent** of both sensor capacitance $C_s$ and cable capacitance $C_c$ (although $C_s + C_c$ still boosts op-amp voltage-noise gain $1 + (C_s + C_c)/C_f$). Below $f_c$, feedback resistor $R_f$—needed to provide a DC bias path so op-amp bias current does not saturate $C_f$—drains charge exponentially, confirming that piezoelectric transducers are inherently AC-coupled and cannot hold static DC force readings indefinitely.

## Quantitative Scaling & Regime Comparison

| Transducer & Readout | Governing Law | Static (DC) Capable? | Cable Capacitance Immunity | Dominant Linearity / Sensitivity Trade-Off |
| --- | --- | --- | --- | --- |
| Single parallel-plate cap | $C = \varepsilon A / (d_0 - x)$ | Yes (AC bridge) | Poor without guard | Hyperbolic nonlinearity ($\sim x/d_0$ error) |
| Differential cap bridge | $V_{\text{out}} = V_d (x / d_0)$ | Yes (AC bridge) | Needs active guard / virtual ground | Exact linearity & permittivity cancellation |
| LVDT + sync demodulator | $V_{\text{dc}} = S_{\text{LVDT}}\,x$ | Yes (carrier AC) | Moderate (inductive impedance) | Frictionless, rugged; core mass limits bandwidth |
| Hall-effect plate | $V_H = I B / (n e t)$ | Yes (DC or chopped) | High (low-to-medium $R$) | Thin low-$n$ die boosts $V_H$ but raises thermal drift |
| Piezo + voltage amp | $|V| = d_{33} F / (C_s + C_c)$ | No ($f \gg f_L$) | Poor (gain shifts with cable) | Simple buffer, but cable changes break calibration |
| Piezo + charge amp | $|V| = d_{33} F / C_f$, $f_c = (2\pi R_f C_f)^{-1}$ | No (bleeds below $f_c$) | High signal immunity ($C_c$ boosts noise) | Stable gain across cable runs; wide dynamic range |

## 4. Worked Example: Synthetic Piezoelectric Charge Amplifier and Hall Plate

Suppose a synthetic piezoelectric force sensor ($d_{33} = 22.0\text{ pC/N}$, $C_s = 120\text{ pF}$) connects via a $300\text{ pF}$ coaxial cable to a charge amplifier with $C_f = 1.00\text{ nF}$ and $R_f = 500\text{ M}\Omega$ under a $25.0\text{ N}$ sinusoidal force at $100\text{ Hz}$:

1. **Generated charge and pole:** $q = 22.0 \times 10^{-12} \times 25.0 = 550\text{ pC}$, and $f_c = \frac{1}{2\pi (5.00 \times 10^8)(1.00 \times 10^{-9})} = 0.3183\text{ Hz} \ll 100\text{ Hz}$.
2. **Midband output:** $|V_{\text{out}}| = \frac{550 \times 10^{-12}}{1.00 \times 10^{-9}} = 0.550\text{ V}$. Extending the cable to $900\text{ pF}$ leaves midband signal fixed at $0.550\text{ V}$, whereas a direct voltage amplifier would suffer a $2.43\times$ gain drop (from $1.31\text{ V}$ down to $0.539\text{ V}$).
3. **Hall-plate check:** A synthetic $n$-type Hall sensor ($t = 5.00\ \mu\text{m}$, $n = 1.00 \times 10^{22}\text{ m}^{-3}$) carrying $I = 2.00\text{ mA}$ in $B = 0.100\text{ T}$ produces $V_H = \frac{2.00 \times 10^{-3} \times 0.100}{1.00 \times 10^{22} \times 1.60218 \times 10^{-19} \times 5.00 \times 10^{-6}} = 24.97\text{ mV}$.

## Model Breakdown & Hardware Confounders

Real reactive and piezoelectric transducers deviate from clean first-principles formulas through subtle physical couplings:

- **Capacitive edge fringing and tilt:** When $d_0 / \sqrt{A}$ is non-negligible or the movable plate tilts relative to the fixed electrodes, fringe electric fields break exact $1/(d_0 \pm x)$ cancellation, requiring Kelvin guard rings around the sensing area.
- **Triboelectric cable noise and pyroelectric drift:** Flexing a coaxial cable rubs shield against dielectric, injecting picocoulomb triboelectric spikes directly into a charge amplifier; meanwhile, PZT ceramics are also **pyroelectric**, generating spurious charge under ambient temperature swings.
- **Hall geometric offset and piezoresistive packaging stress:** Slight misalignment of Hall sense contacts creates a zero-$B$ resistive offset voltage comparable to millitesla signals; commercial Hall ICs employ orthogonal **spinning-current chopping** to cancel both contact misalignment and packaging stress offsets.
- **LVDT core eddy currents and phase shift:** Operating an LVDT above its rated carrier frequency increases core eddy-current losses and winding capacitance phase shifts, causing residual quadrature voltage at null.

All transducer constants above are synthetic instructional parameters; ultrasound imaging arrays, implantable devices, and regulatory safety certifications lie outside course scope.
