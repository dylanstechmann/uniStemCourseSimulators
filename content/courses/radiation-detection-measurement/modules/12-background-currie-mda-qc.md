# Background, Currie Lc/Ld & Measurement QC

## Background sources and reduction

Every detector records events that are not from the sample. Terrestrial gamma rays from $^{40}$K and the uranium and thorium chains, cosmic-ray muons and secondary neutrons, radon progeny, airborne contamination, electronic noise and radiation from the detector or shield itself all contribute. The background spectrum is not flat: low-energy photons, annihilation radiation and environmental peaks shape both the continuum and the peak regions. Backgrounds change with location, weather, building materials, shielding and time.

Passive shielding with lead, copper or iron reduces external gamma rays; an inner copper or tin liner absorbs lead fluorescence X-rays. Active anticoincidence detectors veto cosmic-ray events. Pulse-shape discrimination separates neutron or alpha events from gamma events. Coincidence counting reduces random background by a factor set by the coincidence window. None of these methods removes background completely. Each introduces its own systematic effects and must be validated with a blank measured in the same geometry and under the same electronics settings as the sample.

The blank is not merely a number to subtract. It is a measurement with its own counting time, dead time and uncertainty. If the blank is counted for a different time from the sample, its expectation must be scaled to the sample counting interval, and the scaling contributes to the variance of the net result.

## Derivation: the Currie decision problem

The Currie formalism separates two questions. The critical level $L_c$ controls a decision on one observed result: is the net signal large enough to claim detection at a stated false-positive probability? The detection limit $L_d$ describes the method: what true signal would be detected with a stated probability, usually 95%, while keeping the false-positive probability at 5%? The minimum detectable activity (MDA) converts $L_d$ into activity for a defined counting time, efficiency and emission probability.

Let $N_g$ be the gross count in time $t_g$ and $N_b$ the blank count in time $t_b$. The expected blank in the gross interval is

$$\mu_b=N_b\frac{t_g}{t_b}.$$

For a paired blank measurement, the variance of the blank-subtracted count estimate is not simply $\mu_b$. The blank is estimated from a finite count and then scaled by $t_g/t_b$, so its variance is $\mu_b(1+t_g/t_b)$ when the underlying count rate is Poisson. Define

$$V=\mu_b\left(1+\frac{t_g}{t_b}\right).$$

At the one-sided 95% decision level,

$$L_c=z_{0.95}\sqrt{V}=1.645\sqrt{V}.$$

The detection limit is the true net signal that exceeds $L_c$ with 95% probability. In the course Gaussian convention, $L_d=z^2+2z\sqrt{V}$ with $z=1.645$, so

$$L_d=2.71+3.29\sqrt{V}.$$

The coefficients are approximations to Poisson counting. They are adequate when the relevant counts are not too small, roughly $\mu_b>20$; below that, exact Poisson or Bayesian intervals should be used. The paired-time form is the general one. When $t_g=t_b$, $V=2\mu_b$ and the expressions reduce to

$$L_c=1.645\sqrt{2\mu_b}=2.326\sqrt{\mu_b},$$

$$L_d=2.71+3.29\sqrt{2\mu_b}=2.71+4.653\sqrt{\mu_b}.$$

The familiar rounded $2.326$ and $4.653$ coefficients are therefore equal-time special cases, not general formulas. Using them with $t_g\ne t_b$ understates the limit whenever the gross count is longer than the blank, because it omits the $t_g/t_b$ inflation of the blank variance.

The MDA follows from dividing the detection limit in counts by the counting time, efficiency and emission probability:

$$\mathrm{MDA}=\frac{L_d}{t_g\varepsilon P_\gamma}.$$

The MDA is a property of the measurement conditions. For fixed $t_g/t_b$ and efficiency, $V$ is proportional to the background expectation, so the MDA scales as the square root of background—not its fourth root. Doubling the background raises the MDA by about $\sqrt{2}=1.41$. Doubling the counting time lowers the MDA roughly as $1/\sqrt{t}$ only when the background expectation and the time ratio are held fixed; changing both times changes $V$ and the scaling.

## Fully worked example

A synthetic method counts a blank for 600 s and obtains $N_b=480$ counts. The gross count is 1800 in 1200 s. The detector has $\varepsilon=0.22$, $P_\gamma=0.75$ and a non-paralyzable dead time $\tau=25\,\mu$s. Compute the net rate, Currie limits and MDA.

1. Observed rates: $m_g=1800/1200=1.500$ cps and $m_b=480/600=0.800$ cps.
2. Dead-time products: $m_g\tau=3.75\times10^{-5}$ and $m_b\tau=2.0\times10^{-5}$, both below one.
3. Corrected rates: $r_g=1.500/(1-3.75\times10^{-5})=1.500056$ cps and $r_b=0.800/(1-2.0\times10^{-5})=0.800016$ cps.
4. Net rate: $n=1.500056-0.800016=0.700040$ cps.
5. Blank expectation in the gross interval: $\mu_b=0.800016(1200)=960.019$ counts.
6. Paired variance: $V=960.019(1+1200/600)=2880.057$ counts$^2$.
7. Critical level: $L_c=1.645\sqrt{2880.057}=88.29$ counts.
8. Detection limit: $L_d=2.71+3.29\sqrt{2880.057}=179.27$ counts.
9. MDA: $\mathrm{MDA}=179.27/(1200\times0.22\times0.75)=0.9054$ Bq.
10. Activity: $A=n/(\varepsilon P_\gamma)=0.700040/(0.22\times0.75)=4.2427$ Bq. It exceeds the MDA, so a detection is supported under the stated model.

The net-rate variance from the observed counts is $\sigma_r^2=1800/1200^2+480/600^2=0.002583$ cps$^2$, or $\sigma_r=0.0508$ cps. That counting uncertainty is separate from the Currie blank variance used for the decision limit and from the efficiency and emission-probability uncertainties in the activity.

## Common misuses

A result below the MDA is not a measurement of zero. Report it as "less than MDA" with the MDA value and the counting conditions. The critical level and detection limit are different: $L_c$ governs a decision about one observed count, while $L_d$ describes the method's capability. Using $3\sigma$ of the blank as a decision threshold does not guarantee the stated false-negative rate. Omitting the blank-scaling factor when $t_g\ne t_b$ understates the MDA. Applying a dead-time correction to the net rate instead of separately to the gross and blank rates mixes two different observed streams. Treating a blank cell as zero in a workbook destroys the distinction between "not measured" and "measured as zero."

## Quality control

A measurement program needs blanks, calibration checks, duplicates and control charts. The blank count rate should be tracked over time; a sudden increase suggests contamination, shielding damage or an electronic problem. Calibration-source peak positions and efficiencies should be checked at each counting session. Control charts typically use a mean with $\pm2\sigma$ warning and $\pm3\sigma$ action limits. A run of points on one side of the mean indicates drift even when no point exceeds a limit. Records must include detector settings, geometry, source identity, counting times, dead-time model, environmental conditions and the analysis code or spreadsheet version.

## Scope

This reading presents idealized Gaussian Currie formulas and synthetic quality-control examples. It does not constitute a regulatory method, a release criterion or a radiation-safety decision. Real environmental or radiochemical measurements require validated procedures, accredited laboratories, blank-subtraction methods appropriate to the matrix, and legal reporting requirements that vary by jurisdiction. The associated practice items and counting-statistics Study tool are formative checks of the algebra, not a compliance determination.
