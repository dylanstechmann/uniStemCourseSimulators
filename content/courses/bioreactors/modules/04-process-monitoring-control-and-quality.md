# Process monitoring, control, and quality

A culture process connects inputs and operating conditions to cell state, then to the characteristics of the resulting cells, tissue, or product. Monitoring can help reveal that chain, but no single sensor or process setting proves quality. A useful measurement plan states what is observed, how trustworthy the observation is, which response it supports, and what evidence will be used to evaluate the output.

## Separate process conditions from product attributes

A **critical process parameter (CPP)** is a process condition whose variation may affect an important outcome. Agitation, gas composition or flow, feed, temperature, and pH control are examples of process conditions. A **critical quality attribute (CQA)** is a measurable property of the resulting product or function, such as identity, viability, potency, composition, or a tissue-specific mechanical response. The exact attributes depend on what the product is intended to do and how they can be measured.

The causal chain is useful for organizing evidence: an operating condition affects the environment; the environment affects cell behavior; cell behavior contributes to a product attribute. Intermediate measurements such as dissolved oxygen or viable-cell density can help explain a change, but they are not interchangeable with a final functional attribute. A process can meet a setpoint while a quality measure changes, and a quality result alone may not identify which process condition changed.

## Monitoring, control, and quality testing answer different questions

Monitoring records a process or sample over time. Control uses a measurement to adjust an input toward a target. Quality testing evaluates a defined sample against an attribute or criterion. A dissolved-oxygen control loop, for example, includes the liquid state, a probe and transmitter, a target, a controller, and an actuator such as a gas or agitation adjustment. Each part can contribute delay, bias, range limits, or failure. The controlled measurement is a feedback signal, not an independent confirmation that the culture experienced the reported value.

A simple measurement model decomposes an observed reading $y(t)$ into the true local state $C(t)$, systematic sensor bias $b(t)$, and zero-mean random measurement error $\epsilon(t)$ with variance $\sigma_\epsilon^2$:

$$
\begin{aligned}
y(t) &= C(t) + b(t) + \epsilon(t), \\[4pt]
\mathrm{MSE}(y) &= \mathbb{E}\!\left[(y - C)^2\right] = b^2 + \sigma_\epsilon^2.
\end{aligned}
$$

A standard feedback controller computes its control error from the measured signal rather than the unobserved true state:

$$
\begin{aligned}
e(t) &= C_{\mathrm{set}} - y(t) = (C_{\mathrm{set}} - C(t)) - b(t) - \epsilon(t), \\[4pt]
u(t) &= u_0 + K_p\,e(t) + K_i \int_0^t e(\tau)\,\mathrm{d}\tau + K_d\,\frac{\mathrm{d}e}{\mathrm{d}t}.
\end{aligned}
$$

When integral action drives the mean measured reading to the setpoint ($\mathbb{E}[y] \to C_{\mathrm{set}}$), the true culture state is offset by the negative of the sensor bias:

$$
C_{\mathrm{true}} \approx C_{\mathrm{set}} - b.
$$

If the probe drifts low ($b < 0$), the controller acts as if oxygen were lower than it is and drives true dissolved oxygen above $C_{\mathrm{set}}$; if it drifts high ($b > 0$), the controller under-supplies oxygen while displaying an on-target trace. That action can alter other process conditions while obscuring the original measurement problem. A reference check or an independent calibrated measurement can help distinguish probe drift from a true change, but the comparison must account for location, response time, and method uncertainty. Two instruments that share the same failure mode are not independent evidence.

Sampling needs its own design. State what is sampled, where and when it is collected, how it is handled, and whether it represents the vessel or batch. A point sensor can collect frequent readings at one location; a sample-based assay may be less frequent but measure a different attribute. Their time scales and uncertainty differ. Calibration status, range, response time, sampling interval, sample handling, and missing observations all affect what a trend can support. Sterile or aseptic sampling also requires an appropriate reviewed procedure; this reading is not one.

## Compare a trend with measurement variation

**Worked example.** A reference sample measured by the same assay each week for ten weeks stays within $\pm 2\%$ of a nominal value $R_0 = 100$ (an interval $[R_0(1 - \delta),\, R_0(1 + \delta)] = [98,\, 102]$), while batch titres fall from $T_0 = 100$ to $T_1 = 80$. Quantifying the fractional decline and comparing it to the reference tolerance scale $\delta = 0.02$:

$$
\begin{aligned}
\text{Reference envelope:} &\quad R_0(1 \pm \delta) = 100(1 \pm 0.02) = [98,\ 102], \\[4pt]
\text{Fractional titre decline:} &\quad \frac{T_0 - T_1}{T_0} = \frac{100 - 80}{100} = 0.20\ (20\%), \\[4pt]
\text{Signal-to-variation ratio:} &\quad \frac{(T_0 - T_1)/T_0}{\delta} = \frac{0.20}{0.02} = 10.
\end{aligned}
$$

The observed batch change is a $20\%$ decline, ten times the reference's $2\%$ deviation scale. That makes ordinary variation represented by this reference less plausible as the sole explanation, so the trend merits process investigation. It does not prove that the process caused the decline: the reference may not capture every sample-specific or assay failure mode, and the observation does not identify a cause. A stable control also does not prove that the process itself is stable.

Replicates and reference materials can describe parts of measurement variation, while repeated batches can show process variation. Do not treat the variation in a small set of readings as a universal tolerance. Preserve the raw observations and show the scale, units, time points, sample identity, and relevant uncertainty when presenting a trend. A summary statistic without its sampling and assay context can conceal a shift or a change in dispersion.

## Set response rules before interpreting a batch

Acceptance criteria should be specified before the results they judge and justified by the intended function, measurement capability, and observed variability. A useful plan identifies the attribute and method, the decision boundary, how uncertainty or missing data are handled, and what follow-up occurs when a result falls outside the boundary. Choosing a threshold after seeing a batch can make the result look acceptable without adding evidence. A process alarm threshold is also not automatically a product acceptance limit; the two answer different questions.

Traceable records connect the measurement to the decision: retain raw values, units, timestamps, instrument and calibration state, sample identity and handling, software or calculation version, alarms, operator actions, and documented deviations. Consistent records make it possible to separate an actual process change from a sensor, sampling, or analysis change. They also make later review possible without relying on memory or a plotted average alone.

## Reason about the sterile boundary

Tissue-culture process quality also depends on keeping a defined sterile boundary intact. A high-level boundary map asks which materials or interfaces connect the culture to its surroundings: media and feed inputs, the gas path, vessel connections, and sampling or harvest interfaces are distinct routes to consider. This map supports process-risk reasoning; it does not specify how to sterilize, connect, sample, or operate equipment.

In idealized first-order thermal inactivation kinetics, a homogeneous microbial population $N(t)$ decays with an Arrhenius temperature-dependent death rate $k_d(T)$, often parameterized by the decimal reduction time $D_T = (\ln 10)/k_d(T)$ and thermal resistance constant $z$ via an equivalent lethality integral $F_0$:

$$
\begin{aligned}
\frac{\mathrm{d}N}{\mathrm{d}t} &= -k_d(T)\,N, \qquad
  k_d(T) = A \exp\!\left(-\frac{E_d}{R_g T}\right) = \frac{\ln 10}{D_T}, \\[6pt]
\log_{10}\!\left(\frac{N_0}{N(t)}\right) &= L = \frac{1}{\ln 10}\int_0^t k_d(T(\tau))\,\mathrm{d}\tau
  = \frac{F_0}{D_{T_{\mathrm{ref}}}}, \qquad
  F_0 = \int_0^t 10^{(T(\tau) - T_{\mathrm{ref}})/z}\,\mathrm{d}\tau.
\end{aligned}
$$

A simplified log-reduction calculation illustrates why a number alone cannot establish sterility. If an abstract starting population is $N_0$ and a model assigns an $L\text{-}\log_{10}$ reduction, the modeled remainder is $N = N_0 \cdot 10^{-L}$. For a stipulated $N_0 = 1.2 \times 10^6$ and $L = 4$:

$$
N = N_0 \cdot 10^{-L}
  = (1.2 \times 10^6) \times 10^{-4}
  = 120\ \text{modeled survivors}.
$$

This is arithmetic on synthetic quantities, not a measured result or a validated sterilization condition. Real process claims require evidence about the defined process and its boundary; the calculation does not account for organism resistance, distribution, cold spots, or process variability.

Likewise, “no detection” in one tested sample describes that sample under that method and its detection limit. Under a simple independent-sampling model where each sample volume $V_{\mathrm{sample}}$ misses a randomly dispersed contaminant of bulk concentration $\lambda$ (or contaminated fraction $p$ across $n$ units), the probability of observing zero detections remains nonzero:

$$
P(\text{no detection in volume } V_{\mathrm{sample}}) = e^{-\lambda V_{\mathrm{sample}}},
\qquad
P(\text{no detection in } n \text{ units}) = (1 - p)^n.
$$

Thus a negative sample places only a probabilistic upper bound on what that assay and sample volume could have seen; it does not prove that every part of a vessel or batch is free of contamination. Evidence about boundary integrity and evidence about product attributes answer related but different questions: neither a sterility claim nor a favorable quality result follows from a single sensor, sample, or calculation. The examples here provide no laboratory protocol, process recipe, or real-process advice.

## Limits of a monitoring result

A sensor trend can identify a pattern, but it cannot by itself establish cause, product function, or batch acceptability. A reference sample bounds only the variation it represents. A successful control response does not repair missing or biased measurements. Quality conclusions need attribute-specific methods and evidence appropriate to the intended product, and process conclusions need comparisons that address plausible alternative explanations. The examples here use synthetic values for formative reasoning; they are not release criteria, validated control strategies, or regulatory guidance.

## Common mistakes

- Calling a process setting such as agitation a product quality attribute.
- Treating the value used by a feedback controller as independent confirmation of the true culture state.
- Assuming a stable assay reference proves that every sample or the process is stable.
- Choosing acceptance criteria after inspecting the batch they will judge.
- Reporting a trend without its units, sample context, calibration state, or measurement variation.
- Treating a log-reduction calculation or a no-detection result from one sample as proof that a whole process or batch is sterile.
