# Pulse-Echo B-Mode Axial/Lateral Resolution, Transducer Focusing, Phased-Array Beamforming & Doppler Shift

## Learning aims

Knowing how a single acoustic plane wave reflects from a planar phantom layer explains the physics of an echo, yet building a crisp real-time 2D B-mode image or measuring synthetic fluid flow requires solving three distinct wave-engineering challenges simultaneously: separating two closely spaced wire targets along the beam axis (**axial resolution**), focusing acoustic energy into a narrow pencil beam perpendicular to the propagation axis (**lateral resolution and phased-array beamforming**), and extracting moving-scatterer speed from tiny kilohertz carrier-frequency shifts (**Doppler velocimetry**) without violating pulse-echo range-ambiguity or Nyquist aliasing limits. This lesson derives pulse-echo range time-of-flight and maximum pulse repetition frequency $\mathrm{PRF}_{\max}$, axial spatial resolution $\Delta z_{\mathrm{ax}} = N_{\mathrm{cyc}} c / (2 f_0)$, diffraction-limited focused lateral beamwidth $\Delta x_{\mathrm{lat}} = \lambda F / D$, phased-array electronic steering delays $\Delta\tau = p\sin\theta / c$ and grating-lobe pitch ceilings ($p \le \lambda / 2$), and continuous- versus pulsed-wave Doppler frequency shifts and range–velocity trade-offs on synthetic peristaltic-pump agar flow phantoms.

All B-mode wire-target spacings, phased-array apertures, and glycerol-water flow-phantom parameters in this lesson are strictly `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning STEM project. The content is unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic, making zero human imaging, clinical vascular diagnostics, or FDA 510(k) device claims.

## Pulse-echo range timing, axial resolution, and the frequency–depth trade-off

In pulse-echo B-mode ultrasound, the transducer emits a brief damped acoustic burst of duration $T_p = N_{\mathrm{cyc}} / f_0$ (spatial pulse length $\mathrm{SPL} = N_{\mathrm{cyc}}\,\lambda = c T_p$) into a uniform agar phantom ($c = 1540.0\ \mathrm{m/s}$) and then switches into receive mode to listen for returning echoes. An echo from a nylon calibration wire at depth $d$ travels out distance $d$ and back distance $d$, arriving at round-trip time-of-flight:

$$
t = \frac{2\,d}{c} \implies d = \frac{c\,t}{2}.
$$

To prevent a deep echo from pulse $n$ from arriving *after* pulse $n + 1$ has already fired—which falsely places the deep target right next to the probe face (**range-ambiguity artifact**)—the transmitter must wait at least $T_{\mathrm{PRP}} = 2 d_{\max} / c$ between successive pulses. Taking the reciprocal bounds the **maximum unambiguous pulse repetition frequency**:

$$
\mathrm{PRF}_{\max} = \frac{c}{2\,d_{\max}}.
$$

Now ask: how close along the beam axis can two wires sit at depths $d_1$ and $d_2 = d_1 + \Delta z$ while still producing two non-overlapping returning echoes? Because the second echo travels an extra round-trip distance $2\Delta z$, it separates cleanly from the tail of the first echo once $2\Delta z \ge \mathrm{SPL} = N_{\mathrm{cyc}}\lambda$. Dividing by $2$ yields the **pulse-echo axial spatial resolution**:

$$
\Delta z_{\mathrm{ax}} = \frac{\mathrm{SPL}}{2} = \frac{N_{\mathrm{cyc}}\,\lambda}{2} = \frac{N_{\mathrm{cyc}}\,c}{2\,f_0}.
$$

Notice two clean levers for sharpening axial resolution: (1) adding an acoustically lossy backing damper behind the PZT crystal shortens ring-down to $N_{\mathrm{cyc}} \approx 2\text{–}3$ cycles (broadening fractional bandwidth); and (2) raising center frequency $f_0$ shrinks wavelength $\lambda = c / f_0$ inversely. Yet Module 8 proved that two-way attenuation climbs linearly with $f_0$ ($\mathrm{Loss}_{\mathrm{2w}} = \alpha_0 f_0 (2d)$)! That clash between $\Delta z_{\mathrm{ax}} \propto 1 / f_0$ and $\mathrm{Loss}_{\mathrm{2w}} \propto f_0$ establishes ultrasound's iconic **resolution-versus-penetration frequency window** (exercised directly in our Module 15 Capstone!).

## Derivation: lateral diffraction focusing, phased-array steering & Doppler velocimetry

Perpendicular to the acoustic axis, spatial resolution is governed not by pulse length but by **diffraction beamwidth** of the finite active transducer aperture of width $D$ focused at depth $F$. Defining the dimensionless focal ratio (**F-number**) $F_\# = F / D$, Fraunhofer diffraction of a focused rectangular aperture yields a lateral $\mathrm{sinc}$ pressure profile whose main-lobe null-to-null half-width (and closely matching $-6\ \mathrm{dB}$ focal beamwidth) obeys:

$$
\Delta x_{\mathrm{lat}} \approx \lambda\,\frac{F}{D} = \lambda\,F_\# = \frac{c\,F}{f_0\,D}.
$$

Unlike axial resolution, which stays nearly uniform at every depth (ignoring attenuation downshift), lateral resolution is sharpest right at the focal depth $F$ and diverges rapidly in the unfocussed far field. Modern linear and phased-array probes overcome that single-depth limitation using **dynamic receive focusing**: after each transmit pulse, the digital beamformer continuously adjusts parabolic time delays across active receive elements—and dynamically expands active aperture width $D(z)$ proportionally with echo depth $z$ to hold constant $F_\# = z / D(z)$—keeping lateral resolution crisp throughout the phantom!

To steer an ultrasound plane wave electronically to angle $\theta$ without moving the probe mechanically, consider a uniform 1D linear phased array of $M$ elements with center-to-center element pitch $p$ located at positions $x_m = m\,p$. For a plane wavefront inclined at angle $\theta$ from the array normal, element $m$ sits farther from the wavefront by geometric path difference $x_m\sin\theta$, requiring a linear **electronic steering time delay** across elements:

$$
\tau_m = \frac{m\,p\,\sin\theta}{c}, \qquad \Delta\tau = \tau_{m+1} - \tau_m = \frac{p\,\sin\theta}{c}.
$$

Adding a concave parabolic delay profile $\tau_{\mathrm{foc},m} \approx (D^2 / 4 - x_m^2) / (2 c F)$ on top of the linear steering ramp simultaneously steers AND focuses the acoustic beam electronically! However, sampling a continuous aperture discretely at pitch $p$ introduces spatial aliasing peaks (**grating lobes**) whenever $p(\sin\theta_{\mathrm{gr}} - \sin\theta) = \pm k\lambda$ ($k = 1, 2, \dots$). Ensuring zero grating lobes even at steep steering angles ($\sin\theta \to \pm 1$) demands the **half-wavelength phased-array pitch criterion**:

$$
p \le \frac{\lambda}{2}.
$$

Finally, derive the **pulse-echo Doppler frequency shift** for synthetic glycerol-water blood-mimicking fluid flowing at speed $v$ inside an agar flow-loop phantom tube inclined at Doppler angle $\theta$ relative to the ultrasound beam vector. In the non-relativistic acoustic limit ($v \ll c$, since $v \sim 0.1\text{–}2\ \mathrm{m/s}$ versus $c = 1540\ \mathrm{m/s}$), two identical Doppler shifts occur in series: (1) moving scatterers receive the incident wave shifted by $+f_0 (v\cos\theta / c)$, and (2) they re-radiate that echo back toward the stationary transducer, adding a second equal shift $+f_0 (v\cos\theta / c)$. Summing both legs produces the exact **round-trip Doppler frequency shift**:

$$
f_D = \frac{2\,f_0\,v\,\cos\theta}{c}.
$$

Notice immediately why $\theta$ is mission-critical: scanning perpendicular to a flow tube ($\theta = 90^\circ$, $\cos 90^\circ = 0$) produces **zero** Doppler shift regardless of fluid velocity, whereas estimating $v$ from $f_D$ near $80^\circ\text{–}89^\circ$ explodes angle-measurement errors because $1/\cos\theta$ diverges!

Whereas continuous-wave (CW) Doppler uses separate continuous transmit/receive crystals and measures arbitrarily high speeds without aliasing (losing depth localization), **pulsed-wave (PW) Doppler** samples the returning echo phase once per pulse repetition interval at rate $\mathrm{PRF}$ inside a range-gated depth window $d$. By the discrete-time Nyquist sampling theorem, PW Doppler reconstructs Doppler frequency unambiguously only while $|f_D| \le \mathrm{PRF} / 2$. Substituting both $\mathrm{PRF} \le c / (2 d_{\max})$ and $f_D = 2 f_0 v\cos\theta / c$ exposes the fundamental **pulsed-Doppler range–velocity product ceiling**:

$$
\frac{2\,f_0\,v_{\max}\,\cos\theta}{c} \le \frac{\mathrm{PRF}_{\max}}{2} = \frac{c}{4\,d_{\max}} \implies d_{\max}\,v_{\max} \le \frac{c^2}{8\,f_0\,\cos\theta}.
$$

Measuring fast fluid flow inside a deep phantom channel therefore forces a lower carrier frequency $f_0$ or larger Doppler angle $\theta$ to stay below Nyquist wrap-around aliasing!

## Fully worked example

Calculate five synthetic B-mode resolution, beamforming, and flow-phantom Doppler benchmarks ($c = 1540.0\ \mathrm{m/s}$):

1. **Axial resolution ($5.00\ \mathrm{MHz}$, $N_{\mathrm{cyc}} = 3.0$ vs. $10.0\ \mathrm{MHz}$, $N_{\mathrm{cyc}} = 2.0$):**
   At $5.00\ \mathrm{MHz}$, $\lambda = 1540.0 / (5.00 \times 10^6) = 0.3080\ \mathrm{mm}$, giving:
   $$
   \Delta z_{\mathrm{ax}} = \frac{3.0(0.3080\ \mathrm{mm})}{2} = 0.4620\ \mathrm{mm}.
   $$
   Upgrading to a tightly damped $2.0$-cycle $10.0\ \mathrm{MHz}$ probe ($\lambda = 0.1540\ \mathrm{mm}$) sharpens axial resolution threefold to $0.1540\ \mathrm{mm}$.

2. **Focused lateral beamwidth ($f_0 = 5.00\ \mathrm{MHz}$, $D = 15.0\ \mathrm{mm}$, $F = 45.0\ \mathrm{mm}$):**
   Here $F_\# = 45.0 / 15.0 = 3.00$, yielding:
   $$
   \Delta x_{\mathrm{lat}} = (0.3080\ \mathrm{mm})(3.00) = 0.9240\ \mathrm{mm},
   $$
   roughly twice as broad as axial resolution even right at the focus!

3. **Maximum unambiguous PRF for phantom depth $d_{\max} = 15.4\ \mathrm{cm}$ ($0.154\ \mathrm{m}$):**
   Round-trip echo time is $2(0.154)/1540.0 = 2.00 \times 10^{-4}\ \mathrm{s} = 200\ \mu\mathrm{s}$, capping:
   $$
   \mathrm{PRF}_{\max} = \frac{1540.0}{2(0.154)} = 5000\ \mathrm{Hz} = 5.000\ \mathrm{kHz}.
   $$

4. **Phased-array inter-element steering delay ($p = 0.250\ \mathrm{mm}$, $\theta = 30.0^\circ$):**
   With $\sin 30^\circ = 0.500$:
   $$
   \Delta\tau = \frac{(0.250 \times 10^{-3}\ \mathrm{m})(0.500)}{1540.0\ \mathrm{m/s}} = 8.117 \times 10^{-8}\ \mathrm{s} = 0.08117\ \mu\mathrm{s} \quad (81.2\ \mathrm{ns}).
   $$

5. **Doppler shift in an agar flow-loop phantom ($f_0 = 4.00\ \mathrm{MHz}$, $v = 0.500\ \mathrm{m/s}$, $\theta = 60.0^\circ$):**
   With $\cos 60^\circ = 0.500$:
   $$
   f_D = \frac{2(4.00 \times 10^6\ \mathrm{Hz})(0.500\ \mathrm{m/s})(0.500)}{1540.0\ \mathrm{m/s}} = 1298.7\ \mathrm{Hz} = 1.299\ \mathrm{kHz},
   $$
   falling squarely in the audible kilohertz range and safely below a $5.00\ \mathrm{kHz}$ PRF's $2.50\ \mathrm{kHz}$ Nyquist ceiling!

## Regimes and model breakdown

Three realistic effects complicate simple geometric pulse-echo beamforming and Doppler models:

- **Elevation (out-of-plane) slice thickness:** Standard 1D linear arrays focus electronically only in-plane; perpendicular elevation focus is fixed by a molded acoustic lens, producing broader out-of-plane slice-thickness averaging away from its fixed mechanical focus.
- **Sound-speed aberration:** Beamformers assume uniform $c = 1540\ \mathrm{m/s}$; passing through layered silicone ($c \approx 1000\ \mathrm{m/s}$) or acrylic ($c = 2700\ \mathrm{m/s}$) phantom inclusions introduces phase delays that defocus the beam and shift apparent wire depths.
- **Spectral broadening and clutter:** Finite transit time of scatterers crossing a narrow Doppler sample volume broadens the Doppler spectrum around $f_D$, while high-amplitude slow-moving phantom tube walls require high-pass wall filters to expose weak fluid echoes.

All beamforming, pulse-echo, and Doppler flow calculations in this lesson are `synthetic-original` phantom models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging or FDA 510(k) device claims.
