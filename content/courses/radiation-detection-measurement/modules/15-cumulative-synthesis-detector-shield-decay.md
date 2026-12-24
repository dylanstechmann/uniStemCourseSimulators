# Cumulative Synthesis: Detector-Shield-Decay-Heat Coupling & Model Identifiability

## One chain from source to count rate

A complete measurement chain links source activity to detector counts through several multiplicative and nonlinear steps. For a gamma line, the expected full-energy peak count rate is

$$m_{\mathrm{peak}} = A \, P_\gamma \, T_{\mathrm{shield}}(E) \, \varepsilon_{\mathrm{peak}}(E) \, F_{\mathrm{geo}} \, F_{\mathrm{dead}},$$

where $T_{\mathrm{shield}}(E) = B(E,\mu x)\exp(-\mu(E)x)$ is the shield transmission including any buildup factor, $\varepsilon_{\mathrm{peak}}$ is the intrinsic peak efficiency, $F_{\mathrm{geo}}$ is the geometry factor and $F_{\mathrm{dead}}$ is the live-time correction. Each factor depends on energy, geometry and count rate; none should be treated as a universal constant. A useful check is dimensional: the product must yield counts per second, and each factor must be dimensionless or carry compatible units.

## Decay-heat proxy

A gamma-emitting source also deposits energy, and a synthetic decay-heat proxy can be constructed as

$$P_{\mathrm{proxy}} = S \, A \, E_\gamma \, 1.602 \times 10^{-13}\ \mathrm{J/MeV} \times N_\gamma,$$

where $N_\gamma$ is the mean number of gammas of energy $E_\gamma$ per decay and $S = 1.0 \times 10^{12}$ is an explicitly arbitrary synthetic station scale chosen so that the audit proxy falls in the watt range. This proxy is not a real thermal-hydraulic decay-heat calculation; it is a bookkeeping link that lets a detection model be compared with a thermal margin. For an ex-core integration audit, the chain runs from activity and spectrum to shield transmission and detector count rate, then to a decay-heat proxy and a cladding/coolant margin proxy. Each link introduces its own idealization.

## Why scalar observations are non-identifiable

Suppose a measurement gives one peak count rate and one transmission value. The count rate is proportional to $A \varepsilon T_{\mathrm{shield}}$. Doubling $A$ and halving $\varepsilon$ leaves the count rate unchanged. The transmission is $B\exp(-\mu x)$; at a single thickness $x$, many combinations of $\mu$ and $B$ reproduce the same transmission. Adding a decay-heat proxy proportional to $A E_\gamma$ can constrain $A$ only if $E_\gamma$ and the gamma multiplicity are known and the proxy is independently calibrated. Without additional measurements, these parameters form a degenerate manifold.

Breaking the degeneracy requires orthogonal probes: multiple gamma lines with different energies constrain the efficiency curve and shield transmission simultaneously; multiple thicknesses constrain $\mu$ and $B$; a calibrated source of known activity constrains absolute efficiency; varying live time or source distance checks dead time and geometry. Each probe adds information but also uncertainty. A model is identifiable only if the number and quality of independent observations exceed the number of free parameters and the sensitivity matrix is well conditioned.

## Synthesis audit and model limits

The capstone asks learners to screen synthetic candidates against thresholds for count rate, efficiency-corrected activity, shield transmission, MDA and decay-heat proxy. Passing a screen means the synthetic model satisfies an algebraic inequality, not that a real facility is safe or licensed. Key limitations include single-energy attenuation, idealized buildup, point geometry, constant efficiency, Gaussian statistics at low counts, and ignored temperature or aging effects. A defensible audit reports the model, the data provenance, the uncertainty budget and the limits of identifiability rather than a single pass/fail score.

## Fully worked chain with a perturbation

Use the synthetic rehearsal row R_DET_1: gross 1500 counts in 600 s, background 600 counts in 600 s, dead time 20 $\mu$s, efficiency 0.25, emission probability 0.85, shield thickness 8.0 cm, $\mu=0.196$ cm$^{-1}$, buildup 1.15, gamma energy 1.332 MeV, multiplicity 1 and station scale $1.0\times10^{12}$. The observed rates are $m_g=2.5$ cps and $m_b=1.0$ cps. Correcting separately gives $r_g=2.500125$ cps and $r_b=1.000020$ cps, hence $n=1.500105$ cps. The inferred efficiency-corrected activity is $A=1.500105/(0.25\times0.85)=7.05932$ Bq. The transmission is $T_B=1.15e^{-0.196(8.0)}=0.23973$, and the blank expectation is $\mu_b=r_bt_g=600.012$, $V=1200.024$, $L_d=116.68$, $\mathrm{MDA}=0.91514$ Bq. The heat proxy is $P=1.0\times10^{12}(7.05932)(1.332)(1)(1.602\times10^{-13})=1.5065$ W.

Now perturb the shield thickness by 0.5 cm. The new transmission is $1.15e^{-0.196(8.5)}=0.2176$, a 9.2% decrease. The shield-dependent net count rate, the inferred activity $A=n/(\varepsilon P_\gamma)$ and the activity-derived heat proxy all fall by the same factor if the source and efficiency are unchanged, because those screen quantities are proportional to $T_B$ in this convention. The MDA does not scale with $T_B$: it is set by the blank/counting conditions, background expectation, efficiency and emission probability. A lower sample transmission therefore moves the net rate and inferred activity closer to a fixed MDA and weakens detection significance; recompute the MDA only if the shield change also changes the blank or the counting conditions. By contrast, a 0.5 cm error in detector distance changes the geometric factor roughly as $1/d^2$, which can be a much larger effect at short distance. This comparison shows why the audit must report sensitivities, not just point values: the same 0.5 cm uncertainty has very different consequences depending on which length it affects.

## Propagating a chain uncertainty

For independent multiplicative factors, the relative variance of the final activity is the sum of the relative variances of the count rate, efficiency, emission probability, shield transmission and dead-time factor. If the transmission is $T_B=B e^{-\mu x}$, its relative sensitivity to $\mu$ is $-x\,\delta\mu$ and to $x$ is $-\mu\,\delta x$; the two cannot be separated from one transmission measurement. A 2% transmission uncertainty therefore propagates directly to a 2% activity uncertainty, while a 2% distance error at 10 cm can produce about a 4% geometric change. A defensible budget lists these terms separately and identifies which one dominates. If the dominant term is a shared calibration, improving counting statistics will not help.

## What the synthesis does and does not establish

The synthesis establishes that the arithmetic links are internally consistent and that the synthetic rows satisfy or fail stated inequalities. It does not establish that a real detector has the assumed efficiency, that a real shield follows a single exponential, that a real source has the assumed emission probability, or that a real facility is safe. Those claims require traceable calibration, independent review, radiation-transport validation and regulatory oversight. The course boundary is deliberate: the model is a teaching scaffold for reasoning about coupling and identifiability, not an operational tool.
