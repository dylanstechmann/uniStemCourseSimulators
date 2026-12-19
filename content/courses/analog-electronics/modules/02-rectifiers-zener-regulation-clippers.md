# Rectification, Capacitive Ripple Filtering, Zener Shunt Regulation, and Clamp Networks

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading for low-voltage signal and bench supply conditioning; line-voltage safety certification and utility grid isolation are excluded.

## 1. Half-Wave and Full-Wave Bridge Rectifier Dynamics

Rectifiers convert bipolar sinusoidal waveforms $v_s(t) = V_p \sin(\omega t)$ (line frequency $f = \omega / (2\pi)$) into unipolar DC rails. In a full-wave bridge with turn-on drop $V_\gamma$ per diode, two devices conduct in series on each half-cycle, yielding peak rectified rail $V_{\text{peak,out}} = V_p - 2 V_\gamma$, ripple frequency $f_r = 2 f$, and peak inverse voltage $\text{PIV} = V_p - V_\gamma$ (versus $V_p - V_\gamma$, $f_r = f$, and $\text{PIV} = 2 V_p - V_\gamma$ for half-wave).

Shunting load current $I_L$ with reservoir capacitor $C$ confines diode conduction to a brief angle $\Delta\theta$ just before each crest. Between crests, linear discharge at $dv_C/dt \approx -I_L / C$ yields first-order ripple, average DC voltage, and repetitive peak surge current:

$$V_r \approx \frac{I_L}{f_r C} = \frac{I_L}{2 f C}\quad(\text{full-wave}), \qquad V_{DC} \approx V_{\text{peak,out}} - \frac{V_r}{2}, \qquad I_{D,\text{peak}} \approx I_L\left(1 + 2\pi\sqrt{\frac{V_{\text{peak,out}}}{2 V_r}}\right).$$

## 2. Zener Shunt Regulation, Clippers, and Precision Super-Diodes

A reverse-biased Zener diode operated above knee current $I_{ZK}$ behaves as voltage source $V_{Z0}$ in series with incremental resistance $r_z$. Fed from supply $V_S$ through series resistor $R_s$ into load $I_L$, it obeys $V_O = V_{Z0} + I_Z r_z$ and $I_Z = (V_S - V_O)/R_s - I_L$. Guaranteed regulation requires checking dropout $I_{Z,\min} = \frac{V_{S,\min} - V_O}{R_s} - I_{L,\max} \ge I_{ZK}$ and peak thermal stress $P_{Z,\max} = V_O I_{Z,\max}$ at $(V_{S,\max}, I_{L,\min})$.

Passive diode clippers clamp excursions at $\pm(V_{\text{ref}} + V_\gamma)$, while capacitive DC-restoring clamps shift periodic waveforms vertically when $R C \gg T_{\text{sig}}$. For millivolt inputs well below $V_\gamma$, placing the diode inside an op-amp negative-feedback loop creates a precision super-diode whose effective threshold drops to $V_\gamma / A_{OL}$.

## First-Principles Derivation

### A. Full-Wave Capacitive-Filter Ripple Approximation $V_r \approx I_L / (2 f C)$

Let $V_m = V_{\text{peak,out}} = V_p - 2 V_\gamma$ denote the peak rectified voltage across parallel load $R_L$ and filter capacitor $C$. Immediately after the crest at $t = 0$, the rectified sinusoid $V_m \cos(\omega t)$ drops faster than $v_C(t)$, reverse-biasing all bridge diodes. During the off interval $0 \le t \le T_{\text{off}}$, the capacitor decays exponentially:

$$v_C(t) = V_m e^{-t / (R_L C)}.$$

In the small-ripple regime ($V_r \ll V_m$, equivalently $R_L C \gg T_r$), conduction lasts only a tiny fraction of the full-wave ripple period $T_r = 1/(2 f)$, so $T_{\text{off}} \approx T_r$. Expanding the exponential to first order proves the classic ripple formula:

$$V_r = V_m - v_C(T_{\text{off}}) = V_m\left(1 - e^{-T_{\text{off}}/(R_L C)}\right) \approx V_m\,\frac{T_r}{R_L C} = \frac{V_m / R_L}{2 f C} \approx \frac{I_L}{2 f C},$$

where $I_L \approx V_m / R_L$. Retaining the quadratic term gives $V_r \approx \frac{I_L}{2 f C}\left(1 - \frac{T_r}{2 R_L C}\right)$, confirming that the linear constant-current approximation conservatively overestimates ripple by $\sim V_r / (2 V_m)$.

### B. Conduction Angle $\Delta\theta$ and Peak Diode Surge Current

Shift phase $\theta = \omega t$ to the upcoming crest so the rectified source follows $V_m \cos\theta$ near $\theta = 0$. Diode conduction begins at $\theta = -\Delta\theta$ where $V_m \cos(\Delta\theta) = V_m - V_r$. Expanding $\cos(\Delta\theta) \approx 1 - \frac{1}{2}(\Delta\theta)^2$ for small $\Delta\theta$ solves for the conduction angle:

$$1 - \left[1 - \frac{1}{2}(\Delta\theta)^2\right] \approx \frac{V_r}{V_m} \implies \Delta\theta \approx \sqrt{\frac{2 V_r}{V_m}}.$$

Across $[-\Delta\theta, 0]$, the conducting diode pair supplies load current $I_L$ plus capacitor charging current $i_C(\theta) = C \frac{dv_C}{dt} = \omega C \frac{d}{d\theta}(V_m \cos\theta) = -\omega C V_m \sin\theta$. Charging current peaks right at turn-on ($\theta = -\Delta\theta$):

$$I_{D,\text{peak}} = I_L + \omega C V_m \sin(\Delta\theta) \approx I_L + \omega C V_m \Delta\theta = I_L + \omega C \sqrt{2 V_m V_r}.$$

For a full-wave rectifier, $V_r = I_L / (2 f C)$ implies $\omega C = 2\pi f C = \pi I_L / V_r$. Substituting $\omega C$ proves the full-wave peak surge relation:

$$I_{D,\text{peak,FW}} \approx I_L + \frac{\pi I_L}{V_r}\sqrt{2 V_m V_r} = I_L\left(1 + \pi\sqrt{\frac{2 V_m}{V_r}}\right) = I_L\left(1 + 2\pi\sqrt{\frac{V_m}{2 V_r}}\right).$$

For a half-wave rectifier ($f_r = f$, $\omega C = 2\pi I_L / V_r$), the surge factor doubles to $2\pi\sqrt{2 V_m / V_r}$. Tightening ripple $V_r$ by increasing $C$ narrows $\Delta\theta \propto \sqrt{V_r}$ and drives peak diode current upward as $1/\sqrt{V_r}$.

### C. Zener Line and Load Regulation Sensitivity Proof

Write Kirchhoff's current law at regulated node $V_O$ joining $R_s$ (from supply $V_S$), the linearized Zener branch ($V_{Z0}$ in series with $r_z$), and load $I_L$:

$$\frac{V_O - V_S}{R_s} + \frac{V_O - V_{Z0}}{r_z} + I_L = 0 \implies V_O = \frac{r_z}{R_s + r_z} V_S + \frac{R_s}{R_s + r_z} V_{Z0} - \frac{R_s r_z}{R_s + r_z} I_L.$$

Differentiating directly with respect to $V_S$ and $I_L$ proves exact line regulation sensitivity and Thevenin load output resistance:

$$\frac{\Delta V_O}{\Delta V_S} = \frac{\partial V_O}{\partial V_S} = \frac{r_z}{R_s + r_z}, \qquad R_{\text{out}} = -\frac{\partial V_O}{\partial I_L} = \frac{R_s r_z}{R_s + r_z} = R_s \parallel r_z.$$

Consequently, upstream rectifier ripple $V_r$ attenuates at the regulated rail by $\frac{r_z}{R_s + r_z}$, while load transients produce voltage droop $\Delta V_O = -R_{\text{out}} \Delta I_L$.

## Quantitative Scaling & Regime Comparison

| Stage / Topology | Ripple Freq. $f_r$ | Peak Output Rail | Diode PIV | Surge / Regulation Law | Key Engineering Trade-Off |
| --- | --- | --- | --- | --- | --- |
| Half-wave capacitive | $f$ | $V_p - V_\gamma$ | $2 V_p - V_\gamma$ | $V_r \approx I_L/(f C)$; $I_{D,\text{peak}} \propto \sqrt{2 V_m/V_r}$ | Minimal diodes; $2\times$ ripple and surge |
| Full-wave center-tap | $2 f$ | $V_p - V_\gamma$ | $2 V_p - V_\gamma$ | $V_r \approx I_L/(2 f C)$; $I_{D,\text{peak}} \propto \sqrt{V_m/(2 V_r)}$ | Single diode drop; center tap & $2\times$ PIV |
| Full-wave bridge | $2 f$ | $V_p - 2 V_\gamma$ | $V_p - V_\gamma$ | $V_r \approx I_L/(2 f C)$; $I_{D,\text{peak}} \propto \sqrt{V_m/(2 V_r)}$ | Half PIV, no center tap; $2 V_\gamma$ drop |
| Zener shunt regulator | Regulated DC | $V_{Z0} + I_Z r_z$ | Reverse breakdown | Line $r_z/(R_s + r_z)$; $R_{\text{out}} = R_s \parallel r_z$ | Simple; wastes continuous power in $R_s$ |
| Passive diode clipper | Signal freq. | $\pm(V_{\text{ref}} + V_\gamma)$ | Signal swing | Offset $\sim 0.7\text{ V}$; $-2\text{ mV/K}$ drift | Fast passive limit; poor low-level accuracy |
| Op-amp super-diode | Signal freq. | Ideal $0\text{ V}$ knee | Op-amp rails | Effective threshold $V_\gamma / A_{OL}$ | Eliminates $V_\gamma$ drop; slew-rate limited |

## 3. Worked Example: Full-Wave Filter Feeding a Zener Shunt Stage

Suppose a synthetic low-voltage bridge rectifier ($V_p = 14.0\text{ V}$, $f_{\text{line}} = 60.0\text{ Hz}$, $V_\gamma = 0.70\text{ V}$) drives $C = 1000\text{ }\mu\text{F}$ supplying $I_{\text{pre}} = 30.0\text{ mA}$ to a Zener regulator ($R_s = 150\text{ }\Omega$, $V_{Z0} = 5.00\text{ V}$, $r_z = 8.00\text{ }\Omega$, $I_L = 18.0\text{ mA}$):

1. **Rectified rail and ripple:** $V_{\text{peak,out}} = 14.0 - 2(0.70) = 12.60\text{ V}$, $f_r = 120\text{ Hz}$, $V_r \approx \frac{0.030}{120 \times 1.00 \times 10^{-3}} = 0.250\text{ V}$, and $V_{DC} \approx 12.60 - 0.125 = 12.475\text{ V}$.
2. **Conduction angle and peak diode surge:** $\Delta\theta \approx \sqrt{0.500 / 12.60} = 0.1992\text{ rad}$ ($11.4^\circ$), yielding $I_{D,\text{peak}} \approx 30.0\left(1 + 2\pi\sqrt{12.60/0.500}\right) = 976\text{ mA}$.
3. **Zener attenuation and output rail:** $\frac{\Delta V_O}{\Delta V_S} = \frac{8.00}{158} = 0.05063$, cutting ripple to $12.66\text{ mV}_{\text{pp}}$. Exact nodal balance gives $V_O = \frac{12.475/150 + 5.00/8.00 - 0.018}{1/150 + 1/8.00} = 5.242\text{ V}$ and $I_Z = 30.22\text{ mA}$.

## Model Breakdown & Hardware Confounders

- **Winding resistance and capacitor ESR:** Real transformer resistance caps repetitive $I_{D,\text{peak}}$ and cold-start inrush below ideal estimates, while electrolytic capacitor $\text{ESR}$ adds an ohmic ripple step $I_{D,\text{peak}}\,\text{ESR}$ and internal heating.
- **Zener temperature crossover and knee softening:** Below $\sim 5\text{ V}$, Zener tunneling produces a negative tempco; above $\sim 6\text{ V}$, avalanche ionization produces a positive tempco (nearly canceling near $5.6\text{ V}$). Approaching $I_{ZK}$ inflates $r_z$ sharply, degrading regulation.
- **Shunt dissipation ceiling:** Because $R_s$ continuously passes $I_{L,\max} + I_{ZK}$, shunt regulation wastes heavy static power above tens of milliamperes.
- **Super-diode saturation recovery:** Without an anti-saturation feedback diode, an op-amp super-diode slams into the negative rail on reverse half-cycles, causing slew-limited distortion at zero crossings.

All values above are synthetic low-voltage teaching models; utility grid isolation, line-voltage approvals, and switching power magnetics remain outside this course.
