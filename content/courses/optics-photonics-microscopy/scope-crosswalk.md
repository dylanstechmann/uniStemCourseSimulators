# Scope Crosswalk

## Included quantitative scope

- Fermat's principle of stationary optical path, Snell's law, total internal reflection, and $2\times 2$ paraxial ABCD ray-transfer matrices (free space, thin lenses, curved refracting surfaces, dielectric slabs, and cavity stability).
- Thin and thick lenses, principal planes, back focal length, longitudinal/lateral magnification, chromatic dispersion (Abbe number achromatic doublets), and monochromatic Seidel aberrations.
- Two-beam wave superposition, fringe visibility, temporal coherence length, Michelson interferometry, and Fabry–Pérot Airy transmission, free spectral range, finesse, and resolving power.
- Scalar Huygens–Fresnel diffraction, Fresnel number classification, far-field Fraunhofer diffraction (single slit, double slit, circular Airy disk), and Fresnel half-period zones and zone-plate focusing.
- Fourier-optics interpretation of Abbe's coherent cutoff, Rayleigh lateral and axial microscopy resolution limits ($d_{\mathrm{Abbe}} = \lambda/(2\,\mathrm{NA})$, $d_R = 0.61\lambda/\mathrm{NA}$), immersion objectives, and Nyquist detector sampling.
- Paraxial Helmholtz Gaussian beams, beam waist, Rayleigh range, radius of curvature, Gouy phase, complex $q$-parameter ABCD transformation, peak irradiance, and $M^2$ beam quality.
- Polarization states, Malus's law, Brewster's angle, Fresnel $s$/$p$ reflectance, birefringent half- and quarter-wave retarders, normalized Jones vectors/matrices, and depolarization bounds requiring Mueller calculus.
- Jablonski fluorescence physics, Stokes shift, quantum yield, molecular brightness, excitation/dichroic/emission filter-cube OD blocking budgets, and two-channel linear spectral bleed-through unmixing.
- Köhler illumination conjugate planes, field and condenser apertures, incoherent circular-aperture OTF/MTF, system MTF cascading, and defocus phase reversals.
- Photodetector physics (sCMOS, EMCCD, PMT), responsivity, quantum efficiency, Poisson shot noise, dark current, excess noise factor, readout noise, dynamic range, and saturation headroom.
- Diffraction gratings, angular and reciprocal linear dispersion, free spectral range, blaze angle, and grating-limited vs. slit-limited spectral resolving power.
- Optical sectioning (confocal Airy-unit pinhole scaling, light-sheet SPIM thickness vs. field-of-view trade-off, two-photon $I^2$ confinement and pulsed duty-cycle gain).
- Optical tweezers gradient vs. scattering forces in Rayleigh and ray-optics regimes and trap stiffness calibration (equipartition, Stokes viscous drag, Lorentzian corner frequency, Faxén wall correction).
- Open-hardware low-cost microscope alignment, flexure mechanics, stage-micrometer pixel calibration, flat-field vignetting correction, and error diagnosis (OpenFlexure strictly as link-only context).
- Synthetic quantitative fluorescence/PSF/grating virtual lab, cumulative five-link optical-train capstone audit, and parameter-identifiability case analysis.

## Explicitly excluded or deferred scope

- Laser safety authorization, Class 3B/4 laser alignment protocols, ANSI Z136 maximum permissible exposure (MPE) sign-offs, eye-protection certification, and laboratory safety governance.
- Clinical, pathological, or medical diagnostic imaging claims, FDA/IVD device validation, patient-sample handling, and biosafety-level laboratory protocols.
- Traceable optical metrology certification, NIST-traceable calibration certificates, commercial lens manufacturing tolerances, and proprietary vendor optical-design files.
- Full vector electromagnetic FDTD/FEM wave solvers, nonlinear quantum-optics photon-statistics master equations, super-resolution localization software pipelines (STORM/PALM/STED hardware control), and adaptive-optics closed-loop hardware control.
- Summative graded examinations, protected assessment keys, academic credit, and formal human subject-matter review.

## Comparator read-status honesty

All seven sources in `content/sources/registry.json` (`opm-mit-2-71`, `opm-mit-2-71-syllabus`, `opm-mit-8-03sc`, `opm-mit-20-309`, `opm-openstax-uphy3`, `opm-openflexure`, and `opm-waters-microscopy`) carry `read_status=url-checked-not-imported` (checked live on 2026-12-24) with `permissions = {linking: true, quotation: false, adaptation: false, redistribution: false}` and `imported_assets = []`. They serve solely as link-only topical references and scope comparators; zero third-party prose, figures, problems, or datasets were copied or claimed as equivalent.

## Prerequisite alignment

Builds directly on Maxwell's equations, electromagnetic waves, and dielectric boundary conditions from `physics-em` and multivariable/vector calculus and Fourier integrals from `calculus-3`. Complements `signals-and-systems` (linear shift-invariant transfer functions, convolution, and Nyquist sampling) and `biophysics` (thermal fluctuations, Stokes drag, and molecular fluorescence probes).
