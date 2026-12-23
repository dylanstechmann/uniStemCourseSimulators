# Virtual Lab: Synthetic Gamma Spectroscopy, Counting Statistics & Detection Limits

## Purpose

This virtual lab combines the counting, calibration, spectroscopy and detection-limit tools of the course in one synthetic workbook. The dataset is authored for teaching and is labeled `synthetic-original`; it is not a measurement from any real detector or radionuclide source. The goal is to practice a reproducible analysis pipeline and to identify which quantities are constrained by the data and which remain model-dependent.

## Dataset map

Three synthetic tables are used, each with a different job.

1. `labs/gamma-counting-spectroscopy-synthetic.csv` contains six row-level counting records, L1 through L6. Its columns are `record_id`, `data_status`, `gross_counts`, `gross_time_s`, `background_counts`, `background_time_s`, `dead_time_us`, `efficiency`, `emission_probability`, `shield_thickness_cm`, `mu_per_cm`, `buildup_factor`, `gamma_energy_keV`, `gamma_multiplicity` and `notes`. It contains no source-activity column: activity is derived from the net rate, efficiency and emission probability. It also contains no MCA channels. L4 intentionally leaves `dead_time_us` and `shield_thickness_cm` blank; L5 has $m\tau>1$; L6 is the below-MDA case.

2. `labs/gamma-spectroscopy-channels-synthetic.csv` contains `channel`, `counts`, `known_energy_keV` and `notes`. Channels run from 400 to 1700 in steps of 10. The explicitly labeled calibration peaks are channel 510 at 122 keV and channel 1600 at 1332 keV. Channel 1140 is the unknown peak. Channels 700 and 710 are missing and must stay missing. Fit the two-point energy calibration from the labeled rows, then apply it to the unknown channel.

3. `labs/shield-transmission-synthetic.csv` contains thickness, attenuation coefficient, buildup factor and transmission for a synthetic absorber. It is the third table used in the lab, separate from the two files above.

## Tasks

### Counting, dead time and activity

Compute the observed gross and background rates, $m_g=N_g/t_g$ and $m_b=N_b/t_b$. Apply the non-paralyzable correction separately to each observed rate,

$$r_i=\frac{m_i}{1-m_i\tau},$$

and only then subtract:

$$n=r_g-r_b.$$

Check both $m_g\tau<1$ and $m_b\tau<1$. Do not apply $1/(1-m\tau)$ to the already-subtracted net rate: the gross and background streams have different observed rates and therefore different corrections. For L1, $m_g=2.000$ cps and $m_b=1.000$ cps with $\tau=20\,\mu$s, giving $r_g=2.000080$ cps, $r_b=1.000020$ cps and $n=1.000060$ cps. L5 must be flagged as invalid for this model because $m_g\tau=2.0>1$, not corrected.

Propagate the Poisson variance of the observed counts,

$$\sigma_r^2=\frac{N_g}{t_g^2}+\frac{N_b}{t_b^2},$$

and use the corrected net rate for the activity:

$$A=\frac{n}{\varepsilon P_\gamma}.$$

State the efficiency and emission-probability uncertainties separately; they do not improve with longer counting.

### Two-point calibration and peak analysis

Use the labeled rows at channels 510 and 1600:

$$b=\frac{1332-122}{1600-510}=1.11009\ \mathrm{keV/channel},$$

$$a=122-b(510)=-444.147\ \mathrm{keV}.$$

The unknown channel 1140 then gives $E=a+b(1140)=821.36$ keV. Fit a local Gaussian plus continuum to the peak counts if a width is required, and report the fitted FWHM and relative resolution with the fit window and background model. Do not invent a width from a single channel count.

Check whether a peak is 511 keV or 1022 keV below a stronger peak before calling it an escape peak. A consistent energy difference is supporting evidence, not proof: escape identification also requires the parent line, detector response and summing context.

### Currie limits and MDA

Use the paired-time Currie variance with the dead-time-corrected background rate:

$$\mu_b=r_b t_g,\qquad V=\mu_b\left(1+\frac{t_g}{t_b}\right),$$

$$L_c=1.645\sqrt{V},\qquad L_d=2.71+3.29\sqrt{V},$$

$$\mathrm{MDA}=\frac{L_d}{t_g\varepsilon P_\gamma}.$$

When $t_g=t_b$, these reduce to $V=2\mu_b$, $L_c=2.326\sqrt{\mu_b}$ and $L_d=2.71+4.653\sqrt{\mu_b}$. For unequal times, the factor $1+t_g/t_b$ is required; substituting $2\mu_b$ understates the limit whenever the gross count is longer than the blank. Compare the derived activity with the MDA and report a below-MDA result as an upper bound, not as a precise activity or zero.

### Shield transmission

Use the shield table to estimate an effective attenuation coefficient in the narrow-beam region, then compare the predicted transmission at a new thickness with the tabulated value:

$$T=\exp(-\mu x),\qquad T_B=B\exp(-\mu x).$$

If the measured transmission is higher than the narrow-beam prediction, attribute the excess to buildup and state that separating $\mu$ from $B$ requires more than one thickness. A single thickness cannot identify both parameters.

## Preserving missing channels and reporting

Any calculation that uses a channel with a missing value must either skip that channel with an explicit note or use a documented interpolation; it must never silently treat a blank as zero. The same rule applies to L4's missing dead time and shield thickness: skip the affected link or present a conditional result, not an imputed value. Report each result with units, the formula used, the input values and an uncertainty. Distinguish measured inputs, synthetic inputs and model assumptions.

Finally, state at least two things the workbook cannot establish: for example, the true source identity, the actual detector calibration traceability, or whether the synthetic shield would meet any real regulatory limit. The lab is formative only and provides no radiation-safety, licensing or operational conclusion. Use the counting-statistics Study tool to check the paired-time formulas and the course practice items to check the calibration and dead-time conventions.

## Reconciliation checklist

Before writing the lab conclusion, reconcile the two independent links. For the counting table, compute the gross and blank rates, verify both dead-time products are below one, correct each rate separately, and compare the corrected net activity with the paired-time MDA. For the channel table, fit the two known peaks, report the slope, intercept and residual at a third line if available, then convert the unknown channel and state the calibration uncertainty. A result that passes one check but not the other is a partial result, not a pass. The workbook should show the uncorrected and corrected rates side by side, identify any row that cannot be corrected (L4 and L5), and explain why a missing channel was skipped rather than set to zero. This reconciliation is the minimum evidence that the calculation is internally consistent.
