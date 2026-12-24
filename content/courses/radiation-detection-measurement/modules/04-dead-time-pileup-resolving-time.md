# Dead Time, Pile-Up & Resolving Time

## Why counting is not linear at high rate

Every detector and pulse-processing chain needs a finite time to recover after an event. If the measured rate is $m$ and the true event rate is $n$, the relation depends on whether the system is non-paralyzable or paralyzable. The dead time $\tau$ may be set by charge collection, PMT afterpulsing, shaping time, ADC conversion or discriminator rearticulation.

## Non-paralyzable model

In the non-paralyzable model, each recorded event disables the detector for a fixed $\tau$, and events arriving during that interval are ignored without extending the dead time. The live-time fraction is

$$\frac{m}{n} = \frac{1}{1 + n\tau}, \qquad m = \frac{n}{1 + n\tau}.$$

Solving for the true rate gives

$$n = \frac{m}{1 - m\tau}.$$

The correction is valid only for $m\tau < 1$; as $m\tau \to 1$, the inferred rate diverges, which signals breakdown of the model rather than infinite activity. The fractional count loss is $n - m = m^2\tau/(1 - m\tau)$ approximately $m^2\tau$ at low rate. For example, $m = 45{,}000$ s$^{-1}$ and $\tau = 20\,\mu$s gives $m\tau = 0.90$ and $n = 450{,}000$ s$^{-1}$: the detector is recording only one event in ten, and the correction is extremely sensitive to $\tau$.

## Paralyzable model

In the paralyzable model, every arriving event occupies the system for $\tau$, even if an event has already started the dead interval. The mean dead-time fraction approaches one at high rate and the observed rate peaks at $n = 1/\tau$:

$$m = n\exp(-n\tau).$$

The observed rate reaches a maximum of $1/(e\tau)$ at $n = 1/\tau$ and then decreases as the true rate rises. A counter operating beyond the peak may show lower count rate for a stronger source, so a rate-versus-activity curve that turns over is a diagnostic of paralysis. Distinguishing the two models requires two measurements with different $\tau$, a known calibrated source, or a split-source test.

## Pile-up and spectral distortion

Pile-up occurs when two events produce pulses close enough in time that the electronics treats them as one. For a rectangular pulse of width $\tau_s$ and Poisson events at rate $m$, the probability that an event has another within $\tau_s$ is approximately $2 m \tau_s$ at low rate, or $1 - \exp(-2m\tau_s)$ under a simple overlap model. Pile-up has two effects: it loses individual counts and shifts pulse heights upward, creating a high-energy continuum and false peaks. Short shaping times reduce pile-up but increase electronic noise and degrade energy resolution.

In gamma spectroscopy, triple-sum peaks appear when two cascade gammas are absorbed within the resolving time of the shaping amplifier. In counting, pile-up of background and signal events can mimic a high-energy photopeak, so a shift of the measured spectrum with rate is a warning sign.

## Diagnostics and reporting

Useful checks include measuring count rate versus distance or absorber thickness, measuring a short-lived source through several half-lives, and measuring the same source with two different shaping times. Dead-time correction must be applied to both gross and background counts when the background rate is non-negligible, and the associated uncertainty must be propagated. The correction is an inference from a model, not a calibration-free fact: report the assumed model, the adopted $\tau$, and the range of rates over which it was validated. In this course, rates and dead times are synthetic and do not represent an operational instrument.

## Derivation: live time and observed rate

For a non-paralyzable system, consider a long real time $T$ during which $nT$ events arrive. Each recorded event creates a dead interval $\tau$, and no new event is recorded while the system is dead. If $mT$ events are recorded, the total dead time is $mT\tau$, so the live time is $T-mT\tau=T(1-m\tau)$. The true event rate is the number of arrivals divided by real time, while the observed rate is the number recorded divided by real time:

$$m=\frac{\text{recorded}}{T},\qquad n=\frac{\text{arrivals}}{T}.$$

During the live time, arrivals occur at the true rate, so the recorded count is also $n\,T(1-m\tau)$. Equating the two expressions for the recorded count gives $m=n(1-m\tau)$, or

$$n=\frac{m}{1-m\tau}.$$

The same live-time argument explains why an MCA's live-time clock can restore peak areas when the dead time is non-paralyzable: the spectrum is accumulated only during live time, so scaling by real/live time corrects the number of events. It does not correct spectral distortion from pile-up, because piled-up events are recorded as one pulse with the wrong energy rather than simply omitted.

For a paralyzable system, every arrival starts a new dead interval even if one is already in progress. The probability that no event occurs in an interval of length $\tau$ is $e^{-n\tau}$, so the fraction of arrivals that are recorded is $e^{-n\tau}$ and $m=n e^{-n\tau}$. Differentiating shows that $m$ reaches a maximum $1/(e\tau)$ at $n=1/\tau$. A measured rate that decreases while the source is made stronger is therefore a signature of paralysis, not a detector that has become less sensitive.

## Fully worked example with gross and background

A synthetic counter observes 180,000 gross counts in 600 s and 60,000 background counts in 600 s, with $\tau=40\,\mu$s. The observed rates are $m_g=300$ cps and $m_b=100$ cps. Both products are below one: $m_g\tau=0.012$ and $m_b\tau=0.004$. Correcting separately gives

$$r_g=\frac{300}{1-0.012}=303.644\ \mathrm{cps},\qquad r_b=\frac{100}{1-0.004}=100.402\ \mathrm{cps},$$

so the corrected net rate is $203.242$ cps. Applying the factor only to the gross rate would give $303.644-100=203.644$ cps, a bias of about 0.4 cps; applying it to the net rate would give $203.242/(1-203.242\times40\times10^{-6})=204.91$ cps, a much larger error. At higher rates the discrepancy grows rapidly, which is why the convention must be stated explicitly.

The pile-up fraction for a 1 $\mu$s shaping time at $m=10{,}000$ cps is approximately $1-e^{-2m\tau_s}=1-e^{-0.02}=0.0198$, or about 2%. At 50,000 cps it is $1-e^{-0.10}=0.095$, nearly 10%. Those lost individual events also create sum pulses at higher energy, so a spectrum can show a false continuum even after live-time correction.

## Regimes and model breakdown

The non-paralyzable correction is valid only when $m\tau<1$ and when the dead time is approximately constant. It fails when the detector is paralyzable, when the dead time depends on pulse height or count rate, or when the electronics use pulse-pileup rejection that changes the effective live time. A correction factor near one is harmless; a factor of two or more should be treated as a warning that the model and the electronics need independent validation. In the lab, L5 deliberately violates $m\tau<1$ and must be flagged rather than corrected. The practice items `deadtime-nonparalyzable-*`, `pileup-fraction-*` and `paralyzable-turnover` exercise the three regimes.
