# Temperature Sensors: RTDs, NTC Thermistors, and Seebeck Thermocouples

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Resistance Temperature Detectors (RTDs) and Four-Wire Kelvin Sensing

Platinum Resistance Temperature Detectors (Pt100 or Pt1000, with $R_0 = 100\ \Omega$ or $1000\ \Omega$ at $t = 0^\circ\text{C}$) exploit the stable, monotonic rise of phonon scattering in pure platinum. Across $0^\circ\text{C} \le t \le 850^\circ\text{C}$, the Callendar–Van Dusen quadratic equation models resistance accurately:

$$R(t) = R_0\left(1 + A t + B t^2\right), \qquad t = T - 273.15\text{ K},$$

where standard IEC-60751 platinum coefficients are $A \approx 3.9083 \times 10^{-3}\ ^\circ\text{C}^{-1}$ and $B \approx -5.775 \times 10^{-7}\ ^\circ\text{C}^{-2}$ (giving linear slope $\alpha \approx 0.00385\ \text{K}^{-1}$ over $0\text{–}100^\circ\text{C}$). Because $R_0$ is modest ($100\ \Omega$), a $1\ \Omega$ two-wire lead adds roughly $2.6\text{ K}$ of positive error per lead ($5.2\text{ K}$ round-trip!). Four-wire Kelvin sensing separates two current-forcing leads ($I_{\text{ex}}$) from two high-impedance voltage-sensing leads ($R_{\text{in}} \gg R_{\text{lead}}$), reducing sense-lead current to near zero and completely eliminating lead-wire resistance from the measured terminal voltage $V = I_{\text{ex}} R(t)$.

## 2. NTC Thermistors and Exponential Beta Scaling

Negative Temperature Coefficient (NTC) metal-oxide ceramic thermistors exhibit an exponential decrease in resistance as thermal carrier excitation increases across a semiconductor bandgap. Over moderate temperature spans, the two-parameter Beta model relates resistance at absolute temperature $T$ [K] to reference $(T_0, R_0)$:

$$R(T) = R_0 \exp\!\left[\beta\left(\frac{1}{T} - \frac{1}{T_0}\right)\right], \qquad \frac{1}{R}\frac{dR}{dT} = -\frac{\beta}{T^2}.$$

With typical $\beta \approx 3500\text{–}4200\text{ K}$ near $298\text{ K}$, fractional sensitivity is roughly $-4\%/\text{K}$—ten times higher than a Pt100 RTD—at the cost of strong nonlinearity that requires linearization bridges, Steinhart–Hart cubic polynomial fitting ($1/T = a + b\ln R + c(\ln R)^3$), or lookup inversion.

## 3. Seebeck Thermocouples and Cold-Junction Compensation

Joining two dissimilar conductors $A$ and $B$ produces a net open-circuit EMF governed by the integral of their relative Seebeck coefficient $S_{AB}(T) = S_A(T) - S_B(T)$ between measurement junction $T_{\text{meas}}$ and reference junction $T_{\text{ref}}$:

$$V_{\text{meas}} = \int_{T_{\text{ref}}}^{T_{\text{meas}}} S_{AB}(T)\,dT \approx S_{AB}\,(T_{\text{meas}} - T_{\text{ref}}).$$

By the **Law of Intermediate Metals**, inserting copper PCB traces or solder joints at a single uniform isothermal temperature $T_{\text{ref}}$ contributes zero net parasitic EMF because the opposing junctions cancel identically. However, thermocouples remain strictly differential sensors: recovering absolute $T_{\text{meas}}$ requires measuring the isothermal terminal block temperature $T_{\text{ref}}$ with an independent RTD or IC sensor and applying Cold-Junction Compensation (CJC) via $V_{\text{abs}}(T_{\text{meas}}) = V_{\text{meas}} + V_{\text{table}}(T_{\text{ref}})$.

## 4. Worked Example: NTC Resistance and Four-Wire RTD Error Check

Consider a synthetic NTC thermistor with $R_0 = 5000\ \Omega$ at $T_0 = 298.15\text{ K}$ ($25.00^\circ\text{C}$) and $\beta = 3800\text{ K}$. At $T = 333.15\text{ K}$ ($60.00^\circ\text{C}$):

$$R(333.15) = 5000 \exp\!\left[3800\left(\frac{1}{333.15} - \frac{1}{298.15}\right)\right] = 5000 \exp(-1.3390) = 1310.7\ \Omega,$$

with local sensitivity $-\beta / T^2 = -3800 / 333.15^2 = -3.424\%/\text{K}$. Separately, on a 2-wire Pt100 RTD ($\alpha = 0.00385\ \text{K}^{-1}$, slope $0.385\ \Omega/\text{K}$), two $1.50\ \Omega$ cable leads add $3.00\ \Omega$, causing an apparent temperature offset of $3.00 / 0.385 = +7.79\text{ K}$, which four-wire Kelvin sensing reduces to zero.

## 5. Model Assumptions and Scope Boundaries

Callendar–Van Dusen, Beta, and linearized Seebeck equations assume negligible sensor self-heating ($I_{\text{ex}}^2 R \ll G_{\text{th}} \Delta T_{\text{tol}}$), isothermal CJC terminal blocks, and zero metallurgical inhomogeneity in thermocouple thermal gradients. Clinical fever thermometry and industrial furnace safety interlocks lie outside course scope.
