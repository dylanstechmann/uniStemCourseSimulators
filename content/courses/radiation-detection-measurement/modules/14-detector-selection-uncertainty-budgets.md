# Detector Selection, Calibration Hierarchy & Uncertainty Budgets

## Requirements drive selection

Detector selection begins with a requirements table, not with a preferred instrument. Key requirements include radiation type and energy range, required energy resolution, absolute or relative efficiency, maximum count rate, timing resolution, portability, environmental stability, sample geometry and budget. A high-purity germanium detector may be the right choice for resolving close gamma lines in a laboratory, but a NaI(Tl) counter is often preferable for a rugged, high-efficiency survey where energy resolution of a few percent is sufficient. Silicon detectors excel for alpha and low-energy X-ray spectroscopy but are inefficient for high-energy gamma rays. CZT offers room-temperature operation with moderate resolution for compact gamma instruments, at the cost of charge trapping, polarization and higher leakage.

A simple figure of merit for comparing detectors in a counting application is $\mathrm{FOM} = \varepsilon^2 / B$, where $\varepsilon$ is the detection efficiency and $B$ is the background count rate. A detector with higher efficiency reduces counting time, but if its background is proportionally higher the improvement may vanish. For spectroscopy, resolution, peak-to-Compton ratio and efficiency-energy curve matter together. No single scalar captures all requirements.

## Calibration hierarchy

A defensible measurement rests on a chain of calibrations. At the top are primary standards and national metrology traceability: certified activities and emission probabilities with stated uncertainties. Next are secondary or working standards used to calibrate the detector in its actual geometry: energy scale, efficiency vs. energy, resolution and dead time. Below that are periodic quality-control checks using long-lived check sources, and daily checks of electronics and background. Each link must be documented, and the uncertainty of each link must be propagated to the final result.

Common traceability gaps include using a calibration source in a different geometry from the sample, applying an efficiency curve measured for a different detector, ignoring attenuation in the sample or container, using outdated emission probabilities, and failing to track dead-time changes between calibration and measurement. These gaps are systematic and are not revealed by counting statistics.

## Building an uncertainty budget

An uncertainty budget lists each component, its type (statistical or systematic), its relative standard uncertainty and how it propagates. For activity derived from a gross peak,

$$\frac{u_A}{A} = \sqrt{\left(\frac{u_r}{r}\right)^2 + \left(\frac{u_\varepsilon}{\varepsilon}\right)^2 + \left(\frac{u_{P_\gamma}}{P_\gamma}\right)^2 + \left(\frac{u_{f_d}}{f_d}\right)^2}.$$

The dead-time factor is $f_d=1/(1-m\tau)$ for a non-paralyzable observed rate $m$ and dead time $\tau$. Its relative standard uncertainty from the dead-time parameter is

$$\frac{u_{f_d}}{f_d}=\frac{m\tau}{1-m\tau}\,\frac{u_\tau}{\tau},$$

which grows sharply as $m\tau\to1$. If the dead-time correction is not applied, the corresponding sensitivity term is omitted and the high-rate bias is treated as a model limitation rather than a random uncertainty.

The counting term $u_r/r$ already contains the counting-time information because $r=N/t$; do not add a separate $u_t/t$ term for the same timing quantity or the timing contribution will be double counted. Add an independent time-uncertainty term only when the timer calibration or window boundary contributes an uncertainty not already represented in the count-rate variance. Efficiency calibration uncertainty is often 2–5% and does not improve by counting longer; it may dominate. Decay-data uncertainty and decay-during-counting corrections add further terms. Correlated components, such as a shared calibration source affecting several samples, must be handled as correlated rather than added independently.

## Reporting and decision rules

Report the combined standard uncertainty and, if a coverage interval is required, the expanded uncertainty with a stated coverage factor. Compare a result with a threshold only if the threshold and the result are expressed in compatible quantities and both uncertainties are considered. For a formative exercise with synthetic inputs, the budget should still identify the dominant term and show how it would change with a better calibration or a longer count. The selection and calibration framework in this course is conceptual and synthetic; real detector deployment requires manufacturer calibration, metrology traceability and radiation-safety review outside the scope of this package.

## A worked selection and budget example

A synthetic laboratory needs to quantify 662 keV activity in small environmental samples. Requirement A is a 5% combined uncertainty at 10 kBq; requirement B is the ability to resolve a 662 keV line from a nearby 610 keV interference; requirement C is continuous operation at up to $2\times10^4$ cps. A NaI(Tl) counter has high efficiency and low cost but its 6–7% FWHM at 662 keV may not resolve the interference and its gain can drift. A coaxial HPGe detector has roughly 0.15–0.25% FWHM at 662 keV and resolves the pair, but it needs liquid-nitrogen or mechanical cooling, has lower absolute efficiency at high energy, and is expensive. CZT is compact and room-temperature but its resolution and hole collection may be marginal for the interference and its large-volume uniformity is limited.

Suppose the chosen HPGe system has a measured peak efficiency of $6.2\times10^{-4}$ at 662 keV, with a 3.0% relative calibration uncertainty, and the sample count gives a net rate of 0.95 cps with a 1.8% counting uncertainty. The emission probability is known to 0.4%. The dead-time correction is 1.2% with a 0.15% relative uncertainty in $\tau$. The combined relative uncertainty before sample attenuation is

$$\frac{u_A}{A}=\sqrt{(0.018)^2+(0.030)^2+(0.004)^2+(0.0015)^2}=0.0353,$$

or 3.5%. If the sample self-attenuation correction has a 2.5% uncertainty, the total becomes 4.3%, which still meets the 5% requirement. If the efficiency calibration were transferred from a different geometry with a 6% uncertainty while retaining the 2.5% attenuation term, the total would be about 6.8% and the requirement would fail even with a very long count. This is the practical meaning of a dominant systematic term.

The detection limit is a separate requirement. With a blank rate of 0.12 cps, a 600 s gross count and a 600 s blank, the corrected blank expectation is about 72 counts, $V\approx144$, $L_d\approx42.2$ counts and the MDA is $42.2/(600\times6.2\times10^{-4}\times0.85)\approx133$ Bq for this efficiency and emission probability. If the decision threshold is 50 Bq, the selected detector and count time cannot meet it; a larger detector, longer count or lower background is required. A selection table should therefore list both the resolution requirement and the achievable MDA, not just the detector model.

## Documentation and change control

Record the detector serial number, bias, shaping time, calibration date, source certificates, geometry, sample container, attenuation correction and software version. Any change to one of these invalidates part of the calibration hierarchy. A gain change alters the energy calibration; a new sample container alters attenuation; a new shaping time alters dead time and pile-up; a new source certificate alters the emission probabilities. The uncertainty budget should be tied to the same configuration as the reported result. If a configuration change is unavoidable, repeat the affected calibration checks and state which earlier results remain valid. This discipline is what separates a traceable measurement from a plausible number.
