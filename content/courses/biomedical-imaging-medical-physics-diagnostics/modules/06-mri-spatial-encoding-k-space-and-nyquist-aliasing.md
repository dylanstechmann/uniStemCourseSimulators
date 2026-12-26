# 2D MRI Spatial Encoding: Slice Selection, Phase/Frequency Encoding, k-Space Sampling & Nyquist Aliasing

## Learning aims

A uniform static magnetic field $B_0$ causes every water proton across an entire phantom to precess at the exact same Larmor frequency $\nu_0$, producing a single lumped radiofrequency echo with zero spatial resolution. To turn that global RF echo into a sharp two-dimensional cross-sectional image, MRI introduces weak, switchable **linear magnetic field gradients** $(G_x, G_y, G_z)$ along three orthogonal axes so precession frequency and accumulated phase encode spatial position directly into **2D Fourier space (k-space)**. This lesson builds the complete mathematical bridge from gradient waveforms to reconstructed images: slice-selective excitation thickness $\Delta z = \Delta f_{\mathrm{RF}} / ((\gamma/2\pi) G_z)$, the fundamental k-space trajectory integral $k(t) = (\gamma/2\pi)\int G(\tau)\,d\tau$, 2D Cartesian phase- and frequency-encoding rasterization, exact Fourier sampling duality linking $\Delta k$ to alias-free field of view ($\mathrm{FOV} = 1/\Delta k$) and k-space span $W_k$ to spatial voxel resolution ($\Delta x = 1/W_k$), phase-encoding Nyquist wrap-around aliasing, chemical-shift readout displacement, and scan-time budgeting.

All gradient schedules, phantom fields of view, and mineral-oil/water chemical-shift models in this lesson are strictly `synthetic-original` teaching examples from an AI-assisted personal hobby and learning STEM project. The content is unreviewed, formative-only, strictly non-clinical, and non-diagnostic, providing zero human imaging protocols, zero peripheral-nerve-stimulation clinical safety certification, and zero FDA 510(k) claims.

## Linear gradients and slice-selective excitation

In an MRI gradient coil set, switching a linear gradient $G_z = \partial B_z / \partial z$ (typically $5\text{–}40\ \mathrm{mT/m}$) superimposes a tiny linear longitudinal field ramp onto the main static field so local Larmor frequency varies linearly with position $z$:

$$
B_z(z) = B_0 + G_z\,z \implies \nu(z) = \nu_0 + \left(\frac{\gamma}{2\pi}\right) G_z\,z.
$$

Suppose we transmit a band-limited shaped RF pulse (such as a windowed $\mathrm{sinc}$ envelope whose Fourier spectrum approximates a flat rectangular passband of bandwidth $\Delta f_{\mathrm{RF}}$ centered at carrier frequency $\nu_c = \nu_0 + (\gamma/2\pi) G_z z_0$) simultaneously while gradient $G_z$ is active. Only protons inside the narrow axial slab where local Larmor frequency $\nu(z)$ falls inside $[\nu_c - \Delta f_{\mathrm{RF}}/2,\; \nu_c + \Delta f_{\mathrm{RF}}/2]$ resonate with the RF pulse and tip into the transverse plane! Dividing RF bandwidth by the spatial frequency slope $(\gamma/2\pi) G_z$ yields exact **slice thickness**:

$$
\Delta z = \frac{\Delta f_{\mathrm{RF}}}{(\gamma / 2\pi)\,G_z}.
$$

Two practical levers follow immediately: thinning the excited phantom slice at fixed RF pulse bandwidth requires a **stronger** gradient $G_z$, whereas shifting slice location $z_0$ requires merely offsetting the RF transmitter carrier frequency by $\Delta\nu_c = (\gamma/2\pi) G_z z_0$ without moving the phantom physically! Because protons across thickness $\Delta z$ accumulate linear phase across the slice during the second half of the RF pulse, a brief negative **slice-refocusing gradient lobe** (with area equal to minus half the selection lobe area) immediately rephases all spins across the slice before in-plane encoding begins.

## Derivation: the MRI signal equation, k-space duality, aliasing & chemical shift

Once transverse magnetization $m(x, y)$ (representing slice-integrated transverse spin density weighted by $T_1$/$T_2$ contrast) sits in the $x'$–$y'$ plane, turn on time-varying in-plane gradients $G_x(t)$ and $G_y(t)$. In the rotating frame demodulated at $\omega_0 = \gamma B_0$, a spin located at $(x, y)$ precesses at instantaneous angular offset $\Delta\omega(x, y, t) = \gamma[G_x(t)x + G_y(t)y]$ and accumulates spatial phase:

$$
\phi(x, y, t) = \gamma \int_0^t \bigl[G_x(\tau)\,x + G_y(\tau)\,y\bigr]\,d\tau = 2\pi\bigl[k_x(t)\,x + k_y(t)\,y\bigr],
$$

where the **2D spatial-frequency (k-space) trajectory coordinates** (in $\mathrm{m}^{-1}$ or cycles per meter) equal the time integrals of the gradient waveforms:

$$
k_x(t) = \frac{\gamma}{2\pi} \int_0^t G_x(\tau)\,d\tau, \qquad k_y(t) = \frac{\gamma}{2\pi} \int_0^t G_y(\tau)\,d\tau.
$$

Summing complex transverse precessing magnetization across the entire excited 2D phantom slice gives the baseband demodulated receiver coil voltage $s(t)$ (neglecting relaxation during the brief readout):

$$
s(t) = \iint_{\text{slice}} m(x, y)\,e^{-i 2\pi [k_x(t) x + k_y(t) y]}\,dx\,dy = M\bigl(k_x(t),\, k_y(t)\bigr),
$$

where $M(k_x, k_y)$ is the exact **2D spatial Fourier transform** of the phantom image $m(x, y)$! Pause and appreciate the astonishing unity of this equation: every single sample acquired by the MRI receiver ADC is NOT a pixel intensity—it is one complex point in the 2D Fourier transform of the entire phantom slice! Central k-space near $(k_x, k_y) = (0, 0)$ carries DC brightness and broad contrast; outer high-$|k|$ k-space encodes sharp boundaries and fine spatial detail.

In standard **2D Cartesian spin-warp encoding**, each repetition $\mathrm{TR}$ follows a three-step dance:
1. A brief **phase-encoding gradient pulse** $G_y$ of stepped amplitude (and pre-phasing negative $G_x$ lobe) steers k-space to row $k_y = n_y\,\Delta k_y$ at left edge $-k_{x,\max}$.
2. A constant **frequency-encoding readout gradient** $G_x$ sweeps horizontally across that entire $k_y$ row over readout duration $T_{\mathrm{ro}}$ while the ADC records $N_x$ complex samples at interval $\Delta t = T_{\mathrm{ro}} / N_x$, spanning total k-space width:
   $$
   W_k = 2\,k_{x,\max} = \left(\frac{\gamma}{2\pi}\right) G_x\,T_{\mathrm{ro}}.
   $$
3. Repeating for $N_y$ distinct phase-encoding steps with $N_{\mathrm{avg}}$ signal averages fills an $N_x \times N_y$ Cartesian grid in total acquisition time:
   $$
   T_{\mathrm{scan}} = \mathrm{TR}\,N_y\,N_{\mathrm{avg}}.
   $$

Applying the 2D discrete inverse Fourier transform ($\mathrm{IFFT}$) imposes two exact **Fourier duality relations** along both $x$ and $y$:

$$
\mathrm{FOV}_x = \frac{1}{\Delta k_x}, \qquad \mathrm{FOV}_y = \frac{1}{\Delta k_y}, \qquad \Delta x = \frac{1}{W_{k,x}} = \frac{\mathrm{FOV}_x}{N_x}, \qquad \Delta y = \frac{1}{W_{k,y}} = \frac{\mathrm{FOV}_y}{N_y}.
$$

Inspect the **Nyquist aliasing asymmetry** between readout ($x$) and phase-encoding ($y$): because the readout signal arrives as a continuous analog waveform in time, passing it through a steep analog/digital anti-aliasing low-pass receiver filter before sampling cleanly suppresses frequencies outside $\pm \mathrm{FOV}_x / 2$. Along the phase-encoding axis $y$, however, each $k_y$ step is acquired in a separate $\mathrm{TR}$ milliseconds or seconds apart—no continuous time-domain anti-aliasing filter exists across discrete phase encodes! Therefore, whenever the phantom diameter exceeds $\mathrm{FOV}_y = 1 / \Delta k_y$, outer phantom edges violate Nyquist sampling and **wrap around (fold over)** onto the opposite side of the reconstructed image!

Finally, inspect **chemical-shift displacement** along the frequency-encoding axis. Protons in mineral oil or adipose-mimicking phantom inserts experience stronger local electronic diamagnetic shielding than water protons, resonating roughly $\delta_{\mathrm{cs}} \approx 3.50\ \mathrm{ppm}$ lower in Larmor frequency ($\Delta f_{\mathrm{cs}} = \delta_{\mathrm{cs}}\,\nu_0$). Because frequency encoding interprets every frequency shift as spatial position via receiver bandwidth per pixel $\mathrm{BW}_{\mathrm{px}} = 1 / T_{\mathrm{ro}} = \mathrm{BW}_{\mathrm{tot}} / N_x$, oil inserts shift spatially along $x$ by:

$$
\Delta x_{\mathrm{px}} = \frac{\Delta f_{\mathrm{cs}}}{\mathrm{BW}_{\mathrm{px}}}.
$$

Raising receiver bandwidth $\mathrm{BW}_{\mathrm{px}}$ shrinks chemical-shift misregistration linearly, though at the cost of admitting more thermal receiver noise (quantified in Module 7).

## Fully worked example

Design and verify a complete 2D Cartesian water-and-oil phantom MRI protocol ($\gamma / (2\pi) = 42.57748\ \mathrm{kHz/mT} = 42{,}577.48\ \mathrm{kHz/T}$):

1. **Slice thickness ($\Delta f_{\mathrm{RF}} = 2.00\ \mathrm{kHz}$, $G_z = 10.0\ \mathrm{mT/m}$ vs. $20.0\ \mathrm{mT/m}$):**
   Spatial frequency slope is $(42.57748\ \mathrm{kHz/mT})(10.0\ \mathrm{mT/m}) = 425.775\ \mathrm{kHz/m}$, giving:
   $$
   \Delta z(10\ \mathrm{mT/m}) = \frac{2.00\ \mathrm{kHz}}{425.775\ \mathrm{kHz/m}} = 0.004697\ \mathrm{m} = 4.697\ \mathrm{mm}.
   $$
   Doubling slice gradient to $G_z = 20.0\ \mathrm{mT/m}$ halves slice thickness cleanly to $2.349\ \mathrm{mm}$.

2. **Nyquist k-space phase-encode step for $\mathrm{FOV}_y = 200.0\ \mathrm{mm}$ ($0.200\ \mathrm{m}$):**
   $$
   \Delta k_y = \frac{1}{\mathrm{FOV}_y} = \frac{1}{0.200\ \mathrm{m}} = 5.00\ \mathrm{m}^{-1}.
   $$
   If an operator mistakenly coarsens $\Delta k_y$ to $8.00\ \mathrm{m}^{-1}$, alias-free FOV collapses to $125.0\ \mathrm{mm}$, wrapping a $160\ \mathrm{mm}$ phantom right back into itself (as seen in Capstone rehearsal `R_IMG_2`!).

3. **Frequency-encoding resolution ($G_x = 12.0\ \mathrm{mT/m}$, $T_{\mathrm{ro}} = 4.00\ \mathrm{ms}$):**
   Total readout k-space span is $W_k = (42.57748 \times 10^3\ \mathrm{Hz/mT})(12.0\ \mathrm{mT/m})(0.00400\ \mathrm{s}) = 2043.72\ \mathrm{m}^{-1}$, yielding nominal voxel resolution:
   $$
   \Delta x = \frac{1}{W_k} = \frac{1}{2043.72\ \mathrm{m}^{-1}} = 0.4893\ \mathrm{mm}.
   $$

4. **2D Cartesian scan duration ($N_y = 192$, $\mathrm{TR} = 0.500\ \mathrm{s}$, $N_{\mathrm{avg}} = 2$):**
   $$
   T_{\mathrm{scan}} = (0.500\ \mathrm{s})(192)(2) = 192.0\ \mathrm{s} \quad (3.20\ \mathrm{min}).
   $$

5. **Water–mineral-oil chemical shift at $B_0 = 1.50\ \mathrm{T}$ ($\mathrm{BW}_{\mathrm{px}} = 220.0\ \mathrm{Hz/px}$):**
   With $\nu_0 = 63.8662\ \mathrm{MHz}$, a $3.50\ \mathrm{ppm}$ shielding difference equals $\Delta f_{\mathrm{cs}} = (3.50 \times 10^{-6})(63.8662 \times 10^6) = 223.53\ \mathrm{Hz}$, displacing the oil compartment by:
   $$
   \Delta x_{\mathrm{px}} = \frac{223.53\ \mathrm{Hz}}{220.0\ \mathrm{Hz/px}} = 1.016\ \text{pixels}
   $$
   along frequency encoding, leaving a $1$-pixel dark cancellation rim on one edge and bright pile-up rim on the opposite edge!

## Regimes and model breakdown

Four hardware and physics boundaries depart from idealized instantaneous Cartesian k-space encoding:

- **Finite gradient slew rate and ramp sampling:** Physical gradient coils carry inductance, forcing trapezoidal ramps rather than rectangular pulses; sampling during ramps requires regridding onto uniform $\Delta k_x$ before $\mathrm{IFFT}$.
- **Gibbs truncation ringing:** Truncating k-space sharply at $\pm k_{\max}$ convolves sharp phantom walls with a $\mathrm{sinc}$ PSF whose oscillatory side lobes produce parallel ringing ripples near high-contrast plastic interfaces.
- **Static $\Delta B_0$ geometric distortion:** Just like chemical shift, static field inhomogeneity shifts frequency-encoded positions by $(\gamma/2\pi)\Delta B_0 / \mathrm{BW}_{\mathrm{px}}$—especially pronounced in unshimmed low-field Halbach magnets or echo-planar (EPI) trajectories with very low phase-encode bandwidth.
- **Gradient nonlinearity:** Near the ends of compact phantom bore coils, gradients lose strict linearity, warping square grid phantoms into pincushion or barrel shapes unless unwarped by polynomial coil maps.

All k-space trajectories, phantom FOVs, and chemical-shift examples here are `synthetic-original` water-and-oil phantom models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging or FDA 510(k) device claims.
