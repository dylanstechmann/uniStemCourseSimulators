# Time-of-Flight (TOF) Analyzers, Delayed Extraction, Reflectron Energy Focusing & Resolving Power

## Learning aims

Time-of-flight (TOF) mass analyzers offer an extraordinarily attractive combination of theoretically unlimited upper $m/z$ range, microsecond spectral acquisition speed, high ion transmission, and natural compatibility with both pulsed MALDI plumes and continuous ESI streams via orthogonal acceleration (oa-TOF). Rather than filtering out $99\%$ of incoming ions like a scanning quadrupole, a TOF instrument launches an entire ion packet simultaneously down an evacuated field-free drift tube and records arrival times at a fast microchannel-plate detector. Yet raw linear TOF resolving power is severely constrained by initial spatial and kinetic-energy spreads imparted during ion formation. In this module we derive exact field-free drift kinematics and quadratic mass calibration on the synthetic analyzer `SynTOF-4`, establish the factor-of-two resolving power identity $R = t / (2\Delta t)$, derive single-stage reflectron turnaround depth $d_p$ and the first-order energy-focusing condition $L_{\mathrm{tot}} = 4 d_p$, evaluate delayed extraction and orthogonal acceleration, and quantify thermal flight-tube mass drift in $\mathrm{ppm/K}$.

## Linear TOF kinematics, delayed extraction, and orthogonal acceleration

In an idealized linear TOF analyzer, ions of mass $m$ and charge $q = z e$ start at rest inside a short acceleration region across potential drop $V$, acquiring uniform kinetic energy $z e V = \frac{1}{2} m v^2$ before coasting through a field-free flight tube of length $L$. Lighter ions travel faster ($v \propto (m/z)^{-1/2}$) and reach the detector earlier than heavier ions.

In practice, ions born in a MALDI desorption plume or continuous ESI beam never share identical initial positions or initial velocities. Two distinct broadening mechanisms limit resolution:
1. **Initial spatial spread ($\Delta s_0$):** Ions starting closer to the back repeller plate experience a larger fraction of the accelerating voltage and acquire higher kinetic energy than identical ions starting closer to the exit grid, overtaking them at a finite **space-focus plane** (Wiley–McLaren two-stage extraction moves this plane conveniently down the drift tube, typically $0.1$–$0.3\ \mathrm{m}$ from the source).
2. **Initial kinetic-energy spread ($\Delta U_0$):** Two identical ions starting at the exact same plane but moving in opposite directions (the "turnaround time" problem) or carrying different initial axial velocities arrive separated in time. In **pulsed delayed extraction (DE)** for MALDI-TOF, the extraction field stays off for $100$–$500\ \mathrm{ns}$ after the laser pulse so initially faster ions drift farther toward the exit grid; when the high-voltage extraction pulse switches on, initially slower ions sit deeper in the potential gradient, receive a larger energy kick, and catch up precisely at the detector plane!

To couple a continuous ESI source to a pulsed TOF without discarding ions continuously or inheriting axial jet energy spread, modern Q-TOF instruments deploy **orthogonal acceleration (oa-TOF)**. Collisional cooling in an RF-only quadrupole ion guide damps the continuous beam into a narrow, low-divergence ribbon coasting slowly along the $x$-axis into a pusher region; a high-voltage orthogonal pulse ($5$–$30\ \mathrm{kHz}$ repetition rate) accelerates a fresh segment along the perpendicular $z$-axis into the TOF drift tube, minimizing initial $z$-velocity spread and achieving $R = 30000$–$60000$ across the entire mass range simultaneously.

## Derivation: Quadratic mass calibration, TOF resolving power, reflectron focusing, and thermal drift

### 1. Field-free flight time and quadratic mass-to-charge inversion

Equating electrostatic acceleration work $q V = z e V$ to kinetic energy $\frac{1}{2} m v^2$ gives drift velocity $v = \sqrt{2 q V / m}$ and field-free flight time $t = L / v$:

$$
\begin{aligned}
t &= L \sqrt{\frac{m}{2 q V}} = L \sqrt{\frac{m}{2 z e V}}, \\
\frac{m}{q} &= \frac{2 V t^{2}}{L^{2}}.
\end{aligned}
$$

Because electronic trigger delays and acceleration-zone transit add a small nearly mass-independent offset $t_0$, empirical TOF mass-axis calibration takes the exact linear-in-$\sqrt{m/z}$ form:

$$
\begin{aligned}
t &= t_0 + k \sqrt{\frac{m}{z}}, \qquad \frac{m}{z} = \left(\frac{t - t_0}{k}\right)^{2}.
\end{aligned}
$$

Plotting measured flight time $t$ against $\sqrt{m/z}$ across known calibrants therefore yields a straight line with intercept $t_0$ and slope $k$, directly exposing any high-intensity detector saturation or space-charge arrival bias as deviation from linearity.

### 2. Temporal FWHM resolving power $R = t / (2\Delta t)$

Differentiating the quadratic relation $m = c\,t^2$ yields $dm = 2 c t\,dt$, so the fractional mass peak width equals **twice** the fractional arrival-time peak width:

$$
\begin{aligned}
\frac{\Delta m}{m} &= 2\,\frac{\Delta t}{t} \implies R = \frac{m}{\Delta m} = \frac{t}{2\,\Delta t}.
\end{aligned}
$$

That factor of $2$ in the denominator is vital for instrument budgeting: achieving $R = 20000$ on a $32\ \mu\mathrm{s}$ flight time demands sub-nanosecond peak width $\Delta t = 0.80\ \mathrm{ns}$, placing stringent requirements on pulse rise times, reflectron grid flatness, and sub-$100\ \mathrm{ps}$ time-to-digital converter (TDC) or multi-GHz ADC digitizer timing!

### 3. Single-stage reflectron turnaround depth and first-order energy focusing

An electrostatic ion mirror (**reflectron**) placed at the far end of the drift tube decelerates incoming ions in a uniform retarding field $E_{\mathrm{ref}}$ until they come to rest at penetration depth $d_p$ and re-accelerates them back toward an off-axis detector. An ion with kinetic energy $U = q V_0$ entering the reflectron penetrates to depth $d_p = V_0 / E_{\mathrm{ref}}$ and spends turnaround time $t_{\mathrm{ref}} = 2 \sqrt{2 m U} / (q E_{\mathrm{ref}})$ inside the mirror, while spending field-free time $t_{\mathrm{ff}} = L_{\mathrm{tot}} \sqrt{m / (2 U)}$ across total drift length $L_{\mathrm{tot}} = L_1 + L_2$. Total flight time as a function of kinetic energy $U$ is therefore:

$$
\begin{aligned}
T(U) &= L_{\mathrm{tot}} \sqrt{\frac{m}{2}}\,U^{-1/2} + \frac{2\sqrt{2 m}}{q E_{\mathrm{ref}}}\,U^{1/2}.
\end{aligned}
$$

Faster (higher-$U$) ions cross the field-free tube earlier ($U^{-1/2}$) yet penetrate deeper into the reflectron and spend longer turning around ($U^{+1/2}$)! Setting the first derivative $dT / dU = 0$ at nominal energy $U_0 = q V_0$ eliminates first-order kinetic-energy spread identically:

$$
\begin{aligned}
\frac{dT}{dU}\bigg|_{U_0} &= -\frac{L_{\mathrm{tot}}}{2}\sqrt{\frac{m}{2}}\,U_0^{-3/2} + \frac{\sqrt{2 m}}{q E_{\mathrm{ref}}}\,U_0^{-1/2} = 0 \\
&\implies L_{\mathrm{tot}} = \frac{4 U_0}{q E_{\mathrm{ref}}} = \frac{4 V_0}{E_{\mathrm{ref}}} = 4\,d_p.
\end{aligned}
$$

Whenever total field-free flight length equals exactly four times the nominal mirror penetration depth ($L_{\mathrm{tot}} = 4 d_p$), first-order energy dispersion vanishes completely (two-stage dual-field or gridless quadratic reflectrons cancel second-order $d^2 T / dU^2$ dispersion as well).

### 4. Thermal flight-tube expansion mass drift

If ambient laboratory temperature rises by $\Delta T$, a flight tube fabricated from alloy with linear coefficient of thermal expansion $\alpha_{\mathrm{CTE}}$ elongates by $\Delta L / L = \alpha_{\mathrm{CTE}}\,\Delta T$, lengthening every ion's flight time by $\Delta t / t = \alpha_{\mathrm{CTE}}\,\Delta T$. Because the stored calibration converts $t$ quadratically via $m/z \propto t^2$, the uncalibrated apparent mass error doubles the fractional length expansion:

$$
\begin{aligned}
\frac{\Delta m}{m} &= 2\,\frac{\Delta t}{t} = 2\,\alpha_{\mathrm{CTE}}\,\Delta T, \\
\Delta m_{\mathrm{ppm}} &= 2 \times 10^{6}\,\alpha_{\mathrm{CTE}}\,\Delta T.
\end{aligned}
$$

## Fully worked example

Analyze the complete kinematic and calibration error budget of the synthetic reflectron time-of-flight instrument `SynTOF-4`:

1. **Field-free flight time ($m/z = 1000$ vs. $4000$, $V = 20000\ \mathrm{V}$, $L = 1.50\ \mathrm{m}$):**
   Using $1\ \mathrm{u} = 1.66053907 \times 10^{-27}\ \mathrm{kg}$ and $e = 1.60217663 \times 10^{-19}\ \mathrm{C}$ for a singly charged ion at $m/z = 1000$:

$$
\begin{aligned}
t(1000) &= 1.50 \sqrt{\frac{1000 \times 1.66053907 \times 10^{-27}}{2 \times 1.60217663 \times 10^{-19} \times 20000}} \\
&= 1.50 \sqrt{2.591068 \times 10^{-10}} = 2.41452 \times 10^{-5}\ \mathrm{s} = 24.145\ \mu\mathrm{s}.
\end{aligned}
$$

   Quadrupling mass-to-charge ratio to $m/z = 4000$ increases flight time exactly $\sqrt{4} = 2$-fold to $48.290\ \mu\mathrm{s}$.

2. **Linear $\sqrt{m/z}$ calibration axis (`SynTOF-4` / `SynTOF-L1`):**
   With empirical trigger offset $t_0 = 0.50\ \mu\mathrm{s}$ and slope $k = 0.80\ \mu\mathrm{s}$, calibrants at $m/z = 100, 400, 900$ ($\sqrt{m/z} = 10, 20, 30$) map cleanly to exact linear arrival coordinates $(10, 8.50\ \mu\mathrm{s})$, $(20, 16.50\ \mu\mathrm{s})$, and $(30, 24.50\ \mu\mathrm{s})$.

3. **Temporal FWHM resolving power:**
   At flight time $t = 32.00\ \mu\mathrm{s}$ and observed peak FWHM $\Delta t = 0.80\ \mathrm{ns} = 0.00080\ \mu\mathrm{s}$:

$$
\begin{aligned}
R &= \frac{t}{2\,\Delta t} = \frac{32.00}{2 \times 0.00080} = 20000.
\end{aligned}
$$

4. **Single-stage reflectron turnaround depth and focusing length:**
   With accelerating voltage $V_0 = 20000\ \mathrm{V}$ and uniform mirror retarding field $E_{\mathrm{ref}} = 40000\ \mathrm{V/m}$:

$$
\begin{aligned}
d_p &= \frac{20000}{40000} = 0.500\ \mathrm{m}, \qquad L_{\mathrm{tot}} = 4\,d_p = 2.00\ \mathrm{m}.
\end{aligned}
$$

5. **Thermal flight-tube mass drift:**
   A stainless-steel flight tube ($\alpha_{\mathrm{CTE}} = 16.0\ \mathrm{ppm/K}$) warming by $\Delta T = +1.50\ \mathrm{K}$ shifts apparent uncalibrated mass by $\Delta m_{\mathrm{ppm}} = 2 \times 16.0 \times 1.50 = +48.0\ \mathrm{ppm}$—almost $10$-fold above a $5\ \mathrm{ppm}$ proteomics threshold! This explains why high-accuracy Q-TOF analyzers use low-expansion Invar spacers, active temperature stabilization, and continuous internal lock-mass infusion.

## Regimes, model breakdown and non-clinical scope

Several physical constraints bound real TOF performance outside the idealized one-dimensional kinematic model:
- **Post-source decay (PSD) in reflectron mode:** Metastable ions that dissociate inside the field-free drift tube retain their parent velocity yet carry only a fraction of parent kinetic energy; in linear mode they co-arrive at the parent flight time, whereas in reflectron mode they turn around shallowly and appear as broad unfocused artifacts unless the reflectron voltage is stepped purposefully.
- **Orthogonal-acceleration duty cycle vs. $m/z$:** Because faster low-$m/z$ ions transit the orthogonal pusher volume more quickly than slow heavy ions, oa-TOF duty cycle scales roughly as $\sqrt{m/z}$ unless a synchronized ion-bunching trap (such as Zeno-trapping or TIMS mobility accumulation) releases ions in mass-ordered packets.
- **TDC dead-time centroid bias at high ion flux:** Intense peaks saturate single-hit time-to-digital converters on the leading edge of the arrival distribution or experience pulse pileup, shifting centroids systematically by tens to hundreds of ppm (examined directly on row `TOF_10` in the Module 13 virtual lab).
- **Power-supply ripple and grid lensing:** High-voltage drift $\Delta V / V$ enters $m/z$ linearly ($\Delta m / m = -\Delta V / V$), while wire mesh grids inside gridded reflectrons introduce micro-lensing angular divergence and reduce transmission by $5\%$–$15\%$ per pass.

All flight times, mirror fields, and calibration equations in `SynTOF-4` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, contains zero high-voltage pulser or vacuum flight-tube fabrication instructions, and makes strictly zero clinical, diagnostic, forensic, or regulated bioanalytical claims.
