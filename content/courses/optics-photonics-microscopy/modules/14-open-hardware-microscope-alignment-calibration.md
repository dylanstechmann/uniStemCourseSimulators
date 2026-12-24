# Open-Hardware Microscope Alignment, Flexure Mechanics & Stage/Pixel Calibration

## Learning aims

Precision scientific microscopes need not cost tens of thousands of dollars when flexure kinematics, finite-conjugate or infinity-corrected RMS objectives, compact CMOS sensors, and rigorous software calibration replace machined dovetail stages. Public open-hardware projects—such as the OpenFlexure Microscope (cited strictly as link-only context in `content/sources/registry.json`, with no external documentation, CAD, or firmware imported)—illustrate how 3D-printed monolithic flexures achieve sub-micrometer repeatable stepping at low cost, while also exposing classic optical and mechanical error budgets. This lesson derives finite- vs. infinity-corrected magnification, flexure-stage step scaling, flat-field vignetting correction, and quantitative alignment diagnostics.

## Optical-train magnification: finite-conjugate vs. infinity-corrected relays

Low-cost and open-hardware microscopes commonly adapt standard RMS-threaded objectives in one of two optical architectures:

1. **Infinity-corrected objective + tube lens:** The specimen sits at the objective's front focal plane, so rays from each object point leave the objective collimated ("infinity space", permitting insertion of dichroic cubes or emission filters without focal shift or spherical aberration). A tube lens of focal length $f_{\mathrm{tube}}$ focuses the parallel bundles onto the camera sensor. If the objective's rated magnification $M_{\mathrm{rated}}$ assumes reference tube length $f_{\mathrm{ref}}$ (commonly $160$, $180$, or $200\text{ mm}$ depending on standard), the objective's actual focal length is $f_{\mathrm{obj}} = f_{\mathrm{ref}} / M_{\mathrm{rated}}$. Pairing it with a compact tube lens of focal length $f_{\mathrm{tube}}$ (for example, $f_{\mathrm{tube}} = 50\text{ mm}$ inside a compact 3D-printed optics module) yields the **effective lateral magnification**:
   $$M_{\mathrm{eff}} = \frac{f_{\mathrm{tube}}}{f_{\mathrm{obj}}} = M_{\mathrm{rated}}\,\frac{f_{\mathrm{tube}}}{f_{\mathrm{ref}}}.$$
   A compact $50\text{ mm}$ tube lens reduces magnification by $4\times$ compared with a $200\text{ mm}$ reference tube—conveniently matching tiny $1.12\,\mu\text{m}$–$1.55\,\mu\text{m}$ smartphone/Raspberry-Pi-style CMOS pixels to the objective's Nyquist sampling pitch!
2. **Finite-conjugate objective ($160\text{ mm}$ DIN standard):** Designed to form a real image directly $160\text{ mm}$ behind the objective shoulder without a separate tube lens. Changing the mechanical tube distance alters both magnification and spherical aberration correction, so low-cost builds that shorten the mechanical tube must verify actual object-space pixel size experimentally using a stage micrometer rather than trusting the barrel engraving.

Given camera sensor pixel pitch $p_{\mathrm{cam}}$, the **nominal object-space pixel size** is $p_{\mathrm{obj}} = p_{\mathrm{cam}} / M_{\mathrm{eff}}$, which must be verified against a physical calibration target (stage micrometer with known line pitch $L_{\mathrm{cal}}$ spanning $\Delta N_{\mathrm{px}}$ pixels):

$$p_{\mathrm{obj,cal}} = \frac{L_{\mathrm{cal}}}{\Delta N_{\mathrm{px}}}.$$

## Derivation: Flexure stage stepping, backlash hysteresis, and flat-field vignetting correction

### Monolithic flexure mechanics and step calibration

Unlike sliding dovetail bearings—which suffer stiction and lubricant wear—a **monolithic plastic flexure stage** guides sample motion through elastically bending living hinges driven by stepper-motor leadscrews and lever reductions. If a stepper motor takes $N_{\mathrm{rev}}$ steps per revolution driving a leadscrew of pitch $P_{\mathrm{screw}}$ (mm/rev) coupled through a geometric flexure lever reduction ratio $R_{\mathrm{lev}} \ge 1$ (input actuator travel divided by sample-stage travel), the nominal stage displacement per step is

$$\Delta x_{\mathrm{step}} = \frac{P_{\mathrm{screw}}}{N_{\mathrm{rev}}\,R_{\mathrm{lev}}}.$$

Real polymer flexures also exhibit **parasitic motion** (a tiny vertical $z$-arc as the stage translates laterally in $x, y$), **creep/thermal drift** over minutes, and **gearbox/nut backlash** $B_{\mathrm{gear}}$ whenever motor direction reverses. Backlash is easily diagnosed by stepping forward $K$ steps and immediately reversing $K$ steps while tracking a stationary feature: if the feature fails to return by $\delta x_{\mathrm{err}}$, the deadband equals $\delta x_{\mathrm{err}}$ and must be compensated by consistent unidirectional approach ("anti-backlash overshoot and return").

### Flat-field (shading) and dark-offset radiometric correction

Compact low-cost optics modules using short focal-length tube lenses and small board-level CMOS sensors frequently show severe **vignetting** (corners receiving $30$–$60\%$ less irradiance than the image center) and **chief-ray-angle color shading** across Bayer microlens arrays. Before measuring relative brightness across the field of view, raw pixel counts $I_{\mathrm{raw}}(x, y)$ must be corrected using a dark frame $I_{\mathrm{dark}}(x, y)$ (blocked light at identical exposure/gain) and a uniform empty-field reference image $I_{\mathrm{flat}}(x, y)$:

$$I_{\mathrm{corr}}(x, y) = \frac{I_{\mathrm{raw}}(x, y) - I_{\mathrm{dark}}(x, y)}{I_{\mathrm{flat}}(x, y) - I_{\mathrm{dark}}(x, y)}\,\overline{\big(I_{\mathrm{flat}} - I_{\mathrm{dark}}\big)}.$$

Notice what flat-field division does to **noise** near dark vignetted corners: dividing by a small transmittance factor $T_{\mathrm{corner}} < 1$ amplifies both read noise and shot noise by $1/T_{\mathrm{corner}}$, and if $I_{\mathrm{flat}}(x, y)$ itself is saturated or noisy, flat-fielding injects fixed-pattern error across every subsequent measurement! Always average many dark and flat frames (e.g., $N \ge 20$) kept safely at $50$–$70\%$ of ADC saturation.

## Fully worked example

Evaluate a synthetic compact open-hardware microscope module combining a $40\times$ ($\mathrm{NA} = 0.65$, $f_{\mathrm{ref}} = 160\text{ mm}$) infinity-corrected objective, a compact $f_{\mathrm{tube}} = 50.0\text{ mm}$ achromatic tube lens, and a board-level CMOS sensor with physical pixel pitch $p_{\mathrm{cam}} = 1.55\,\mu\text{m} = 1550\text{ nm}$ imaging at $\lambda = 520\text{ nm}$.
1. **Effective magnification and object-space pixel size:**
   $$f_{\mathrm{obj}} = \frac{160\text{ mm}}{40} = 4.00\text{ mm}, \qquad M_{\mathrm{eff}} = \frac{50.0\text{ mm}}{4.00\text{ mm}} = 12.50,$$
   $$p_{\mathrm{obj}} = \frac{1550\text{ nm}}{12.50} = 124.0\text{ nm/pixel}.$$
   Check Nyquist sampling for $\mathrm{NA} = 0.65$ at $\lambda = 520\text{ nm}$: $p_{\mathrm{Nyq}} = 520 / (4 \times 0.65) = 200.0\text{ nm}$. Since $124.0\text{ nm} < 200.0\text{ nm}$, the compact $12.5\times$ relay cleanly oversamples the full optical diffraction bandwidth!
2. **Stage-micrometer calibration verification:** Imaging a $100.0\,\mu\text{m}$ synthetic calibration scale spans $\Delta N_{\mathrm{px}} = 794.0$ pixels across the center of the sensor:
   $$p_{\mathrm{obj,cal}} = \frac{100000\text{ nm}}{794.0\text{ px}} = 125.94\text{ nm/pixel},$$
   revealing a $+1.57\%$ scale discrepancy from nominal $124.0\text{ nm/px}$ (caused by slight tube-lens focal-length tolerance or tube spacing error). Quantitative length measurements must therefore use $125.94\text{ nm/px}$ rather than the barrel label.
3. **Flexure step size:** A $2048\text{-step/rev}$ geared stepper drives an M3 leadscrew ($P_{\mathrm{screw}} = 0.500\text{ mm/rev}$) through a $R_{\mathrm{lev}} = 2.00$ flexure reduction lever:
   $$\Delta x_{\mathrm{step}} = \frac{0.500\text{ mm}}{2048 \times 2.00} = 1.2207\times 10^{-4}\text{ mm} = 122.1\text{ nm/step}.$$
4. **Flat-field vignetting correction:** Suppose an image corner reads $I_{\mathrm{raw}} = 1100\text{ ADU}$, $I_{\mathrm{dark}} = 100\text{ ADU}$, local flat-field $I_{\mathrm{flat}} = 2100\text{ ADU}$, and field-mean net flat $\overline{I_{\mathrm{flat}} - I_{\mathrm{dark}}} = 4000\text{ ADU}$. The corner has $50\%$ vignetting transmission ($2000/4000 = 0.50$), and flat-field correction restores
   $$I_{\mathrm{corr}} = \frac{1100 - 100}{2100 - 100} \times 4000 = \frac{1000}{2000} \times 4000 = 2000\text{ ADU},$$
   while doubling the local standard error relative to the unvignetted image center.

## Regimes and model breakdown

Monolithic polymer flexures are limited to small travel ranges (typically a few millimeters) before elastic fatigue, nonlinear arc-coupled $z$-defocus, or temperature-induced polymer creep degrades positioning accuracy. Furthermore, Bayer RGB color cameras used in budget open-hardware microscopes interleave red, green, and blue filters on alternating pixels, cutting effective spatial sampling density per color channel and distorting narrowband fluorescence quantification unless monochrome sensors or explicit demosaicing calibration are used. Reference to OpenFlexure (`opm-openflexure`) is strictly link-only educational context; this lesson provides synthetic teaching algebra only and makes **no** claims of clinical, pathological, malaria/blood-smear diagnostic validation, or certified optical metrology.
