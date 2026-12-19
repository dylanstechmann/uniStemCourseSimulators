# Rectification, Capacitive Ripple Filtering, Zener Shunt Regulation, and Clamp Networks

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading for low-voltage signal and bench supply conditioning; mains-isolation and line-voltage safety certification are excluded.

## 1. Half-Wave and Full-Wave Bridge Rectifier Dynamics

Rectifier networks convert bipolar sinusoidal AC waveforms $v_s(t) = V_p \sin(\omega t)$ into unipolar DC rails. In a full-wave bridge with diode turn-on voltage $V_\gamma$ per conducting device, two diodes sit in series with the load during each half-cycle, yielding peak rectified output $V_{\text{peak,out}} = V_p - 2V_\gamma$ at ripple frequency $f_r = 2 f_{\text{line}}$ (compared to $V_p - V_\gamma$ and $f_r = f_{\text{line}}$ for half-wave rectification).

When a smoothing capacitor $C$ shunts load current $I_L$, the diodes conduct only over a short angle $\Delta\theta$ near the input crest. Between peaks, the capacitor discharges nearly linearly at rate $dV/dt \approx -I_L / C$ over interval $\Delta t \approx 1/f_r$, giving the first-order peak-to-peak ripple voltage and peak diode surge current:

$$\Delta V_r \approx \frac{I_L}{f_r C}, \qquad V_{DC} \approx V_{\text{peak,out}} - \frac{\Delta V_r}{2}, \qquad I_{D,\text{peak}} \approx I_L \left(1 + 2\pi \sqrt{\frac{V_{\text{peak,out}}}{2 \Delta V_r}}\right).$$

Smaller ripple $\Delta V_r$ narrows the conduction window $\Delta t$, forcing larger repetitive peak currents $I_{D,\text{peak}}$ through the rectifier diodes and transformer winding resistance.

## 2. Zener Breakdown, Line Regulation, and Load Regulation

A Zener diode operated in reverse breakdown maintains an approximately constant voltage $V_Z$ above its knee current $I_{ZK}$. Modeling the active breakdown branch as an ideal voltage $V_{Z0}$ in series with dynamic incremental resistance $r_z$ across a series dropping resistor $R_S$ fed by unregulated supply $V_S$ and feeding load $I_L$:

$$V_O = V_{Z0} + I_Z r_z, \qquad I_Z = \frac{V_S - V_O}{R_S} - I_L.$$

Solving for $V_O$ isolates the small-signal line-regulation sensitivity and Thevenin output resistance (load regulation slope):

$$\frac{\Delta V_O}{\Delta V_S} = \frac{r_z}{R_S + r_z}, \qquad R_{\text{out}} = -\frac{\Delta V_O}{\Delta I_L} = R_S \parallel r_z = \frac{R_S r_z}{R_S + r_z}.$$

To prevent dropout out of the regulated breakdown region under worst-case conditions, the designer must verify $I_{Z,\min} = \frac{V_{S,\min} - V_O}{R_S} - I_{L,\max} \ge I_{ZK}$ and check worst-case power dissipation $P_{Z,\max} = V_O I_{Z,\max}$ at $(V_{S,\max}, I_{L,\min})$.

## 3. Diode Limiters, Clamps, and Precision Half-Wave Circuits

Passive diode clippers bound voltage excursions to $\pm(V_{\text{ref}} + V_\gamma)$, whereas DC-restoring clamp circuits combine a series coupling capacitor with a shunt diode to shift a periodic waveform's positive or negative extremum to a reference rail when $R C \gg T_{\text{sig}}$. When signals are smaller than $V_\gamma \approx 0.7\text{ V}$, placing the diode inside an op-amp negative-feedback loop creates a precision super-diode whose effective turn-on threshold drops to $V_\gamma / A_{OL}$.

## 4. Worked Example: Full-Wave Filter Feeding a Zener Shunt Stage

Suppose a synthetic low-voltage bridge rectifier ($V_p = 14.0\text{ V}$, $f_{\text{line}} = 60.0\text{ Hz}$, diode drop $V_\gamma = 0.70\text{ V}$) drives a $C = 1000\text{ }\mu\text{F}$ reservoir capacitor supplying $I_{\text{pre}} = 30.0\text{ mA}$ to a downstream Zener regulator ($R_S = 150\text{ }\Omega$, $V_{Z0} = 5.00\text{ V}$, $r_z = 8.00\text{ }\Omega$, $I_L = 18.0\text{ mA}$):

1. **Peak rectified rail and ripple:** $V_{\text{peak,out}} = 14.0 - 2(0.70) = 12.60\text{ V}$, $f_r = 120\text{ Hz}$, so $\Delta V_r \approx \frac{0.030}{120 \times 1.00 \times 10^{-3}} = 0.250\text{ V}$, and $V_{DC} \approx 12.60 - 0.125 = 12.475\text{ V}$.
2. **Zener line-ripple attenuation:** $\frac{\Delta v_o}{\Delta v_s} = \frac{8.00}{150 + 8.00} = 0.05063$, attenuating the $250\text{ mV}_{\text{pp}}$ input ripple down to $12.66\text{ mV}_{\text{pp}}$ at the regulated output.
3. **Output voltage:** $I_Z \approx \frac{12.475 - 5.00}{150 + 8.00} - \frac{150}{158}(0.018) = 47.31 - 17.09 = 30.22\text{ mA}$ (exact nodal check: $V_O = \frac{12.475/150 + 5.00/8.00 - 0.018}{1/150 + 1/8.00} = 5.242\text{ V}$).

## 5. Model Assumptions and Scope Boundaries

The linear discharge ripple equation $\Delta V_r \approx I_L/(f_r C)$ assumes $\Delta V_r \ll V_{\text{peak,out}}$ and negligible transformer winding resistance or capacitor ESR. Zener shunt regulators become inefficient above tens of milliamperes because quiescent power burns continuously in $R_S$; high-power switching converters and utility mains isolation standards lie outside this course.
