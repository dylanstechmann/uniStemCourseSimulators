# Poisson Counting Statistics, Uncertainty Propagation & Background Subtraction

## Counts are random variables

Radioactive decay and detection are stochastic. If the expected number of counts in a fixed interval is $\mu$, the observed count $N$ follows a Poisson distribution with mean and variance both equal to $\mu$:

$$P(N) = \frac{\mu^N e^{-\mu}}{N!}, \qquad \sigma_N = \sqrt{\mu} \approx \sqrt{N}.$$

The relative standard uncertainty of a single gross count is therefore $1/\sqrt{N}$. To reach 1% relative precision in a background-free count, about $10^4$ counts are needed; 0.1% requires $10^6$. Counting time must be planned from the expected count rate, not chosen arbitrarily.

For a count rate $m = N/t$ with fixed counting time $t$, $\sigma_m = \sqrt{N}/t = \sqrt{m/t}$. If the counting time itself is uncertain (live-time measurement), that uncertainty must be propagated separately. The uncertainty in $t$ is usually small compared with counting statistics but can dominate at very high rates where dead-time corrections are large.

## Background subtraction with unequal times

Routine measurements subtract a background count $N_b$ acquired for time $t_b$ from a gross count $N_g$ acquired for time $t_g$:

$$r = \frac{N_g}{t_g} - \frac{N_b}{t_b}, \qquad \sigma_r = \sqrt{\frac{N_g}{t_g^2} + \frac{N_b}{t_b^2}}.$$

The variance adds because the two measurements are independent. Notice that a long gross count does not help if the background is poorly known. For a fixed total time $T=t_g+t_b$, minimizing the net-rate variance gives $t_g/t_b=\sqrt{\rho_g/\rho_b}$, where $\rho_g$ and $\rho_b$ are the expected observed gross and blank rates. Because the gross stream contains the signal, $\rho_g\ge\rho_b$ and the optimal gross time is at least the blank time. As the signal becomes small compared with the background, the optimum approaches equal times; counting the blank longer than the gross is not optimal for this variance model.

For a net count $N_{\mathrm{net}} = N_g - (t_g/t_b)N_b$, the variance is $N_g + (t_g/t_b)^2 N_b$, which is larger than $N_g$ because the scaled background has been multiplied by $t_g/t_b$. This is why net counts alone are not enough to quote an uncertainty.

## Propagation through efficiency

Activity inferred from a net gross peak count rate is

$$A = \frac{r}{\varepsilon P_\gamma},$$

where $\varepsilon$ is the full-energy-peak efficiency for the measurement geometry and $P_\gamma$ is the gamma emission probability per decay. Relative uncertainties add in quadrature:

$$\left(\frac{\sigma_A}{A}\right)^2 = \left(\frac{\sigma_r}{r}\right)^2 + \left(\frac{\sigma_\varepsilon}{\varepsilon}\right)^2 + \left(\frac{\sigma_{P_\gamma}}{P_\gamma}\right)^2 + \left(\frac{\sigma_t}{t}\right)^2.$$

In many counting labs, calibration uncertainty ($\sigma_\varepsilon/\varepsilon \sim 2$–5%) dominates counting statistics once a peak has a few thousand counts. Reporting only the Poisson term therefore overstates precision. Correlated terms, such as a shared calibration source affecting several results, must not be treated as independent.

## When Poisson fails

The Poisson model assumes independent, rare events with constant rate. It fails when the detector dead time is significant, when the source decays appreciably during counting, when background drifts, or when the reported count is a difference of correlated quantities. It also fails for very short intervals or for sources so strong that pile-up changes the spectrum. Later readings address dead time and detection limits; this reading provides the statistical baseline for those corrections.

## Practical reporting rule

Quote the net rate, counting time, background treatment, efficiency and emission probability used in the conversion, and the combined uncertainty. If a confidence interval is given, state the coverage factor. Do not present a bare activity value with no uncertainty budget: even a formative synthetic exercise should preserve the distinguishability between counting noise and calibration bias.

## Derivation: variance of a scaled difference

Let $N_g$ and $N_b$ be independent Poisson counts with means $\mu_g$ and $\mu_b$. The net rate estimator is $\hat r=N_g/t_g-N_b/t_b$. Independence makes the variances add:

$$\operatorname{Var}(\hat r)=\frac{\mu_g}{t_g^2}+\frac{\mu_b}{t_b^2}.$$

Replacing the unknown means by the observed counts gives the usual estimated variance. If instead the net count is expressed in gross-interval units as $\hat S=N_g-(t_g/t_b)N_b$, its variance is

$$\operatorname{Var}(\hat S)=\mu_g+\left(\frac{t_g}{t_b}\right)^2\mu_b.$$

The factor $(t_g/t_b)^2$ is often forgotten. When the blank is counted for a shorter time than the gross measurement, each blank count is multiplied by a number greater than one, so the blank uncertainty is magnified. This is why a short background measurement can dominate a long sample count.

The same algebra gives the optimal time allocation for a fixed total time. Let $\rho_g$ and $\rho_b$ be the expected observed gross and blank rates, so $\mu_g=\rho_g t_g$ and $\mu_b=\rho_b t_b$. The variance of the net rate is then $\rho_g/t_g+\rho_b/t_b$. Minimizing this subject to $t_g+t_b=T$ gives $t_g/t_b=\sqrt{\rho_g/\rho_b}$, using rates rather than the unknown count expectations. Because the gross rate includes the signal, $\rho_g\ge\rho_b$, so $t_g\ge t_b$. When the signal is much smaller than the background, the ratio approaches one and the optimum is nearly equal times; it does not allocate more time to the background. A laboratory rule of thumb that always counts background for one tenth of the gross time is not generally optimal.

## Fully worked example with unequal times

A synthetic sample gives $N_g=8400$ counts in $t_g=300$ s and a blank gives $N_b=1500$ counts in $t_b=600$ s. This deliberately unequal split is not the optimized allocation; it isolates the variance calculation. The rates are $m_g=28.0$ cps and $m_b=2.5$ cps, so the net rate is $25.5$ cps. The rate variance is

$$\sigma_r^2=\frac{8400}{300^2}+\frac{1500}{600^2}=0.09333+0.004167=0.09750\ \mathrm{cps^2},$$

and $\sigma_r=0.312$ cps, or 1.22% of the net rate. If the blank had been counted for only 60 s at the same rate, the blank would contribute about 150 counts and its variance term would be $150/60^2=0.04167$ cps$^2$, ten times larger. The combined variance would then be 0.135 cps$^2$ and $\sigma_r=0.367$ cps, or 1.44% of the net rate. The example shows that the background time is not a formality.

The activity follows from $A=r/(\varepsilon P_\gamma)$. If $\varepsilon=0.18$ and $P_\gamma=0.90$, then $A=25.5/0.162=157.4$ Bq. With a 2.0% efficiency uncertainty and a 0.5% emission-probability uncertainty, the combined relative uncertainty is

$$\frac{\sigma_A}{A}=\sqrt{(0.0122)^2+(0.020)^2+(0.005)^2}=0.0240,$$

or 2.4%. Counting statistics no longer dominates; the efficiency calibration does. Reporting only 1.2% would be misleading.

## Regimes and model breakdown

The Poisson variance is appropriate for independent events at a constant rate. It underestimates uncertainty when background drifts during the count, when the source decays appreciably, when dead time is significant, or when counts are correlated by pile-up or live-time extension. For very large counts, the Gaussian approximation to the Poisson distribution is adequate for interval estimates; for small counts, exact intervals are preferable. The practice items `net-rate-sigma-unequal` and `background-variance` isolate the unequal-time variance, while `net-rate-snr` shows how the same variance controls detectability. The lab then applies the result to a realistic synthetic row with dead time.

A useful reporting check is to compare the background-subtracted rate with its own uncertainty before converting to activity. If the net rate is less than about three standard deviations, the result is at the edge of a detection claim and should be carried into the Currie analysis rather than presented as a precise activity. That handoff is the subject of module 12.
