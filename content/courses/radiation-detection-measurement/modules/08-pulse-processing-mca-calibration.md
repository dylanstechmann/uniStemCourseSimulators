# Pulse Shaping, Discrimination, MCA & Energy Calibration

## From charge to digital spectrum

A radiation interaction produces a small charge pulse at the detector output. The preamplifier converts charge to a voltage step; the shaping amplifier then filters the pulse to optimize signal-to-noise ratio and provide a pulse height proportional to energy. The shaped pulse is fed to a discriminator to reject noise and to a multichannel analyzer (MCA) that sorts pulses by peak height into channels. In modern digital systems, the pulse is digitized and shaped numerically, but the same physical trade-offs apply.

## Shaping time and noise

For a semi-Gaussian shaping amplifier, the equivalent noise charge has series and parallel contributions. Series voltage noise from the input transistor dominates at short shaping times and decreases with longer shaping; parallel current noise from leakage current and feedback resistor increases with shaping time. There is an optimum shaping time that minimizes total noise for a given detector capacitance and leakage current. A practical rule is that the shaping time should be several times the charge-collection time to avoid ballistic deficit, but short enough that pulse overlap stays small. High-rate spectroscopy may use shorter shaping to reduce pile-up at the cost of slightly worse resolution.

## Discriminators and pulse-shape discrimination

A lower-level discriminator rejects pulses below a threshold set above electronic noise. This improves the signal-to-background ratio in counting but complicates absolute efficiency calibration, because the threshold cuts part of the low-energy tail. Pulse-shape discrimination uses differences in rise time or pulse decay to separate events with different ionization density. In liquid scintillation and certain plastic scintillators, alpha and beta events have different decay constants, allowing two windows. In semiconductor detectors, rise time can distinguish single-site from multi-site events for background rejection.

## Energy calibration

A multichannel analyzer records counts per channel. For a linear system, the energy corresponding to channel $c$ is

$$E(c) = a + b\,c,$$

where $a$ is the offset and $b$ the gain in energy per channel. Two known reference peaks at $(c_1, E_1)$ and $(c_2, E_2)$ determine

$$b = \frac{E_2 - E_1}{c_2 - c_1}, \qquad a = E_1 - b\,c_1.$$

A third source checks linearity. Nonlinearity may indicate gain instability, count-rate-dependent shifts or digitizer saturation. The calibration should be checked at the start and end of a long measurement and after any change in gain, shaping or detector bias.

## Dead time and live time in the MCA

An MCA has finite conversion time per pulse. During conversion, new pulses may be rejected; the MCA's live-time clock corrects the spectrum by extending the acquisition time, but pile-up can still distort the spectrum. Modern MCAs report live time and dead-time percentage, and a high dead-time fraction ($>10$–20% in many spectroscopy setups) warns that the spectrum shape may be distorted by pile-up and that count rates should be reduced. Live-time correction scales peak areas but does not restore counts lost to pile-up or pulse pile-up rejection.

## Calibration hierarchy

A complete chain runs from primary standards (certified activity sources with traceable calibration) through a working detector calibration (efficiency vs. energy, energy scale, resolution) to daily quality-control checks (check source peak position, FWHM and count rate). The chain must be documented; an uncalibrated detector cannot produce a defensible activity. In this course, synthetic calibration peaks are provided so the algebra can be practiced. They are not a substitute for a real calibration certificate or a qualified metrology program.

## Derivation: calibration and live-time correction

A linear MCA maps pulse height to channel number with $E=a+bc$. With two reference peaks $(c_1,E_1)$ and $(c_2,E_2)$, subtracting the equations eliminates $a$:

$$E_2-E_1=b(c_2-c_1),$$

so $b=(E_2-E_1)/(c_2-c_1)$ and $a=E_1-bc_1$. The gain $b$ is usually expressed in keV/channel; the offset $a$ can be negative because channel zero is not necessarily zero energy. A third peak provides a residual check. If the residual is larger than the peak-centroid uncertainty, the system is nonlinear or the gain drifted during the measurement.

Live-time correction follows from the dead-time model. If the MCA accumulates for live time $t_{\mathrm{live}}$ and the real elapsed time is $t_{\mathrm{real}}$, the live-time fraction is $t_{\mathrm{live}}/t_{\mathrm{real}}$. Peak areas are scaled by $t_{\mathrm{real}}/t_{\mathrm{live}}$ to estimate the rate that would have been recorded with no dead time, provided the losses are non-paralyzable and the spectrum shape is unchanged. Pile-up rejection can remove events that would otherwise appear as sum peaks, so live-time correction alone does not guarantee an undistorted spectrum.

## Fully worked example

A synthetic MCA has a known 122 keV peak at channel 512 and a known 1332 keV peak at channel 2048. Then

$$b=\frac{1332-122}{2048-512}=\frac{1210}{1536}=0.78776\ \mathrm{keV/channel},$$

$$a=122-0.78776(512)=-281.333\ \mathrm{keV}.$$

An unknown peak at channel 1024 gives $E=-281.333+0.78776(1024)=525.333$ keV. If the peak centroid is uncertain by 2 channels, the energy uncertainty from calibration alone is $2(0.78776)=1.58$ keV, which is comparable to a modest HPGe FWHM; centroid fitting and calibration uncertainty both matter. A third line at 661.7 keV should fall at channel $(661.7+281.333)/0.78776=1197.1$, and a measured centroid of 1203 would indicate a gain error of about 0.70% (5.9 channels, or 4.64 keV).

For a source counted for 600 s real time with 540 s live time, the live-time correction factor is $600/540=1.111$. A peak area of 10,000 counts corresponds to a corrected area of 11,111 counts. If the dead time were instead paralyzable, the same scaling would not necessarily recover the true rate, because the live-time clock and the pulse-processing losses would follow a different model.

## Regimes and model breakdown

The linear calibration is valid only over the digitizer's linear range and for a stable gain. It fails near saturation, after a gain change, or when the detector's charge collection depends on interaction position. Short shaping times reduce pile-up but increase ballistic deficit and noise; long shaping improves resolution but limits rate. Pulse-shape discrimination requires a digitizer with enough sampling bandwidth and a stable trigger, and its separation degrades when the pulse height is low. The lab's two calibration peaks at channels 510 and 1600, and the unknown at 1140, exercise the same two-point algebra with a different gain. The practice items `mca-energy-linear`, `mca-channel-for-energy` and `live-time-pileup` isolate the calibration and live-time corrections.
