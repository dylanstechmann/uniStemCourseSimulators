# Capacitive, Inductive (LVDT), Hall-Effect, and Piezoelectric Transducers

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Differential Capacitive Ratiometric Bridges

A parallel-plate gap capacitor $C(x) = \varepsilon_0 \varepsilon_r A / (d_0 - x)$ varies nonlinearly with displacement $x$ when operated as a single element because $C \propto (d_0 - x)^{-1}$. Placing a movable center electrode symmetrically between two fixed plates separated by $d_0$ forms a differential pair $C_1(x) = \frac{\varepsilon A}{d_0 - x}$ and $C_2(x) = \frac{\varepsilon A}{d_0 + x}$. Driving the outer plates with complementary AC sinusoids $\pm V_d \sin(\omega t)$ yields a center-electrode voltage whose ratiometric combination eliminates both dielectric permittivity drift and hyperbolic nonlinearity:

$$\frac{C_1 - C_2}{C_1 + C_2} = \frac{\frac{1}{d_0 - x} - \frac{1}{d_0 + x}}{\frac{1}{d_0 - x} + \frac{1}{d_0 + x}} = \frac{x}{d_0}, \qquad V_{\text{out}} = V_d\,\frac{x}{d_0}.$$

Notice that stray capacitance $C_{\text{stray}}$ from the center plate to ground attenuates absolute voltage amplitude unless buffered by an active guard or virtual-ground current-to-voltage stage.

## 2. Linear Variable Differential Transformers (LVDT) and Hall-Effect Sensors

An **LVDT** couples an AC-excited primary coil to two symmetrically wound, series-opposing secondary coils via a movable high-permeability ferromagnetic core. At the null position ($x = 0$), induced secondary voltages cancel identically; displacing the core by $\pm x$ yields a differential AC amplitude proportional to $|x|$ with a $180^\circ$ phase flip across null. Synchronous phase-sensitive demodulation recovers signed displacement $V_{\text{dc}} = S_{\text{LVDT}}\,x$.

A **Hall-effect transducer** exploits the Lorentz force on charge carriers carrying bias current $I$ perpendicular to magnetic flux density $B$ in a semiconductor plate of thickness $t$ and carrier density $n$:

$$V_H = \frac{I\,B}{n\,q\,t} = K_H\,I\,B.$$

While linear in $B$, raw Hall elements suffer offset voltage from geometric contact misalignment and temperature-dependent carrier mobility, commonly mitigated by spinning-current chopping.

## 3. Piezoelectric Sensors and Charge Amplifiers

Piezoelectric crystals and polarized ceramics (quartz, PZT) generate surface charge $q = d_{33}\,F$ directly proportional to dynamic axial force $F$, where $d_{33}$ [pC/N] is the longitudinal piezoelectric coefficient. Connected directly to a high-impedance voltage preamplifier through a coaxial cable of capacitance $C_c$, the open-circuit voltage $V_{\text{oc}} = q / (C_s + C_c)$ varies strongly whenever cable length changes!

Connecting the transducer instead to an inverting op-amp **charge amplifier** with feedback capacitor $C_f$ and bleed resistor $R_f$ pins the cable node to virtual ground ($0\text{ V}$), forcing all charge onto $C_f$:

$$V_{\text{out}}(j\omega) = -\frac{q}{C_f}\,\frac{j\omega R_f C_f}{1 + j\omega R_f C_f}, \qquad f_L = \frac{1}{2\pi R_f C_f}.$$

In the passband ($f \gg f_L$), gain $|V_{\text{out}}| = d_{33} F / C_f$ is completely independent of sensor capacitance $C_s$ and cable capacitance $C_c$ (though $C_s + C_c$ still amplifies op-amp voltage noise gain $1 + (C_s + C_c)/C_f$). Below $f_L$, finite $R_f$—together with crystal leakage—causes exponential charge bleed-off, so piezoelectric sensors cannot measure static DC forces indefinitely.

## 4. Worked Example: Synthetic Piezoelectric Charge Amplifier

Suppose a synthetic force sensor with $d_{33} = 22.0\text{ pC/N}$ and $C_s = 120\text{ pF}$ connects via a $300\text{ pF}$ coaxial cable to a charge amplifier using $C_f = 1.00\text{ nF}$ and $R_f = 500\text{ M}\Omega$. Under a dynamic $25.0\text{ N}$ sinusoidal force at $100\text{ Hz}$:
1. **Generated charge:** $q = 22.0 \times 10^{-12} \times 25.0 = 550\text{ pC}$.
2. **Low-frequency pole:** $f_L = \frac{1}{2\pi (5.00 \times 10^8)(1.00 \times 10^{-9})} = 0.3183\text{ Hz} \ll 100\text{ Hz}$.
3. **Midband output amplitude:** $|V_{\text{out}}| = \frac{550 \times 10^{-12}}{1.00 \times 10^{-9}} = 0.550\text{ V}$. Changing the cable to $900\text{ pF}$ leaves $|V_{\text{out}}| = 0.550\text{ V}$ unchanged in the midband.

## 5. Model Assumptions and Scope Boundaries

Idealized transducer equations assume uniform electric fields without edge fringing, linear piezoelectricity below depoling stress, and infinite op-amp open-loop gain at the carrier frequency. Medical ultrasound imaging arrays, implantable neuro-stimulators, and regulatory safety certification are excluded from this package.
