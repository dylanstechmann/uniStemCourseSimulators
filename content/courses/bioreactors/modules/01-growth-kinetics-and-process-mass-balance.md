# Growth kinetics and process mass balance

Cell growth is a rate, while viable cell concentration is a state. A reactor balance connects the state to growth, loss, and any material entering or leaving. Keeping those quantities distinct makes an exponential-growth estimate useful without treating one fitted rate as a permanent property of a cell line.

## Exponential growth over a valid interval

During an interval with approximately constant specific growth rate $\mu$ and negligible death, viable cell concentration $X_v$ follows a first-order linear ordinary differential equation. Separating variables and integrating from $X_v(0) = X_{v,0}$ at $t = 0$ to $X_v(t)$ at time $t$ yields the exponential trajectory and its log-linear form:

$$
\begin{aligned}
\frac{\mathrm{d}X_v}{\mathrm{d}t} &= \mu X_v
  \implies \int_{X_{v,0}}^{X_v(t)} \frac{\mathrm{d}X'}{X'} = \int_0^t \mu\,\mathrm{d}t', \\[6pt]
\ln\!\left(\frac{X_v(t)}{X_{v,0}}\right) &= \mu t
  \iff X_v(t) = X_{v,0}\,e^{\mu t}.
\end{aligned}
$$

The units of $\mu$ are inverse time (such as $\mathrm{h^{-1}}$). Solving the log-linear relation between any two observations $X_v(t_1)$ and $X_v(t_2)$ inside the exponential phase gives the interval-specific rate, while setting $X_v(t_d) = 2 X_{v,0}$ defines the doubling time $t_d$:

$$
\begin{aligned}
\mu &= \frac{1}{t_2 - t_1}\ln\!\left(\frac{X_v(t_2)}{X_v(t_1)}\right)
     = \frac{1}{t}\ln\!\left(\frac{X_v(t)}{X_{v,0}}\right), \\[6pt]
\frac{X_v(t_d)}{X_{v,0}} &= 2 = e^{\mu t_d}
  \implies t_d = \frac{\ln 2}{\mu}, \qquad \mu = \frac{\ln 2}{t_d}.
\end{aligned}
$$

A plot of $\ln X_v$ against time is approximately linear over the fitted interval, and its slope estimates $\mu$.

**Worked example.** If viable concentration rises from $0.5 \times 10^6$ to $2.0 \times 10^6\ \mathrm{cells/mL}$ over $48\ \mathrm{h}$, the fold increase is four, giving:

$$
\begin{aligned}
\mu &= \frac{\ln(2.0 / 0.5)}{48\ \mathrm{h}}
     = \frac{\ln 4}{48\ \mathrm{h}}
     = \frac{2\ln 2}{48\ \mathrm{h}}
     \approx 0.0289\ \mathrm{h^{-1}}, \\[6pt]
t_d &= \frac{\ln 2}{\mu}
     = \frac{48\ \mathrm{h}}{2}
     = 24\ \mathrm{h}.
\end{aligned}
$$

This estimate describes that measured interval and its culture conditions; it is not a universal rate for that cell line.

Real cultures move through lag, exponential, nutrient-limited, stationary, and decline phases. Nutrient depletion, oxygen limitation, waste accumulation, pH, density, passage history, and media exchange can change growth or viability. If death is material, observed viable-count change reflects both growth and loss; a single exponential growth model can then misattribute the net rate.

## Count, concentration, and volume

Let $X_v$ be viable cells per volume and $V$ the culture volume. The total viable cell number is $N_v = X_v V$. Differentiating $N_v$ by the product rule shows why concentration and total count diverge whenever volume changes:

$$
\frac{\mathrm{d}N_v}{\mathrm{d}t}
  = \frac{\mathrm{d}(X_v V)}{\mathrm{d}t}
  = V\frac{\mathrm{d}X_v}{\mathrm{d}t} + X_v\frac{\mathrm{d}V}{\mathrm{d}t}.
$$

Concentration can remain unchanged while total count increases if volume grows, and a concentration measurement alone does not give total biomass or the total number of cells. Record volume and distinguish viable from total counts.

For a well-mixed vessel with inlet flow $F_{\mathrm{in}}$ carrying viable concentration $X_{v,\mathrm{in}}$, outlet flow $F_{\mathrm{out}}$ carrying $X_v$, specific growth rate $\mu$, and first-order death or loss rate $k_d$, the general control-volume balance is

$$
\begin{aligned}
\text{accumulation} &= \text{inlet} - \text{outlet} + \text{growth} - \text{loss}, \\[6pt]
\frac{\mathrm{d}N_v}{\mathrm{d}t} = \frac{\mathrm{d}(X_v V)}{\mathrm{d}t}
  &= F_{\mathrm{in}} X_{v,\mathrm{in}} - F_{\mathrm{out}} X_v + \mu X_v V - k_d X_v V.
\end{aligned}
$$

In a batch with fixed volume ($\mathrm{d}V/\mathrm{d}t = 0$) and no inlet or outlet ($F_{\mathrm{in}} = F_{\mathrm{out}} = 0$), the viable-cell balance simplifies to a net rate $\mu_{\mathrm{net}} = \mu - k_d$:

$$
\frac{\mathrm{d}N_v}{\mathrm{d}t} = (\mu - k_d) N_v
  \implies N_v(t) = N_{v,0}\,e^{(\mu - k_d)t}.
$$

If death is negligible, $k_d \approx 0$ and the balance reduces to the exponential model. In a fed or perfused vessel, flows also change total cell number and concentration; those cases require the corresponding inlet, outlet, and volume terms rather than the batch equation.

**Synthetic balance example.** Suppose a fixed-volume batch contains $N_v = 2.0 \times 10^9\ \mathrm{viable\ cells}$, with $\mu = 0.030\ \mathrm{h^{-1}}$ and a stipulated loss rate $k_d = 0.005\ \mathrm{h^{-1}}$. With no cell flow, the net accumulation rate is

$$
\begin{aligned}
\frac{\mathrm{d}N_v}{\mathrm{d}t}
  &= (\mu - k_d) N_v
   = (0.030 - 0.005)\ \mathrm{h^{-1}} \times (2.0 \times 10^9\ \mathrm{viable\ cells}) \\[4pt]
  &= 0.025\ \mathrm{h^{-1}} \times (2.0 \times 10^9\ \mathrm{viable\ cells})
   = 5.0 \times 10^7\ \mathrm{viable\ cells/h}.
\end{aligned}
$$

The inputs are illustrative and the calculation assumes both rates remain constant over the interval.

## Substrate and product balances

For a well-mixed culture with substrate concentration $S$, product concentration $P$, feed flow $F_{\mathrm{in}}$, outlet flow $F_{\mathrm{out}}$, feed substrate concentration $S_{\mathrm{in}}$, feed product concentration $P_{\mathrm{in}}$, specific substrate uptake rate $q_S$, and specific product formation rate $q_P$, the total-amount balances are

$$
\begin{aligned}
\frac{\mathrm{d}(SV)}{\mathrm{d}t} &= F_{\mathrm{in}} S_{\mathrm{in}} - F_{\mathrm{out}} S - q_S X_v V, \\[6pt]
\frac{\mathrm{d}(PV)}{\mathrm{d}t} &= F_{\mathrm{in}} P_{\mathrm{in}} - F_{\mathrm{out}} P + q_P X_v V.
\end{aligned}
$$

The final term in the substrate equation is consumption by cells (negative sign), whereas the product equation has a positive generation term $+q_P X_v V$. Units provide an immediate consistency check:

$$
\underbrace{\left[\frac{\mathrm{d}(SV)}{\mathrm{d}t}\right]}_{\mathrm{mmol\,h^{-1}}}
  = \underbrace{[F_{\mathrm{in}} S_{\mathrm{in}}]}_{\mathrm{L\,h^{-1}} \cdot \mathrm{mmol\,L^{-1}}}
  - \underbrace{[F_{\mathrm{out}} S]}_{\mathrm{L\,h^{-1}} \cdot \mathrm{mmol\,L^{-1}}}
  - \underbrace{[q_S X_v V]}_{\mathrm{mmol\,cell^{-1}\,h^{-1}} \cdot \mathrm{cells\,L^{-1}} \cdot \mathrm{L}}.
$$

For a constant-volume batch with no flow ($F_{\mathrm{in}} = F_{\mathrm{out}} = 0$, $\mathrm{d}V/\mathrm{d}t = 0$), dividing by $V$ reduces these balances to cellular consumption and production alone: $\mathrm{d}S/\mathrm{d}t = -q_S X_v$ and $\mathrm{d}P/\mathrm{d}t = q_P X_v$. A full fed-batch or perfusion model must also account for changing volume and any cells or solutes in the streams.

## Estimate the rate from data

Choose observations from the interval where the exponential assumption is plausible, use the same viable-count method, and report the sampling times and culture conditions. With more than two points $\{(t_i, X_{v,i})\}_{i=1}^{n}$, fit $\ln X_v$ versus time over the stated interval by linear regression and examine residuals; a changing slope signals that one constant-$\mu$ model may not describe the full run. Replicate counts and uncertainty help distinguish a real change from measurement noise.

Do not mix base-10 logarithms with the natural-log formula without converting via the change-of-base identity:

$$
\ln z = (\ln 10)\,\log_{10} z \approx 2.303\,\log_{10} z,
\qquad
\mu = \frac{2.303\,\log_{10}(X_v(t)/X_{v,0})}{t}.
$$

Keep time units consistent. If $\mu$ is in $\mathrm{h^{-1}}$, $t$ must be in hours to make the exponent $\mu t$ dimensionless. Passage number, viable-cell definition, sampling losses, and volume changes belong in the process record when they affect interpretation.

## Common mistakes

- Calling a fitted $\mu$ a universal cell-line property instead of a condition- and interval-specific estimate.
- Fitting across lag, limitation, and decline phases with one exponential rate.
- Confusing total viable cells $N_v = X_v V$ with viable concentration $X_v$.
- Ignoring cell death $k_d$ when interpreting a viable-count slope $\mu_{\mathrm{net}} = \mu - k_d$.
- Omitting feed, bleed, or changing-volume terms from a non-batch balance.
- Using $\mu = \ln 2 / t_d$ with inconsistent time units or a base-10 logarithm.

## Check your model

Identify whether the question asks for concentration, total cell number, a specific rate, or a material balance. State the interval and assumptions before fitting. The public items preserve the two direct checks:

$$
\begin{aligned}
t_d = 30\ \mathrm{h}
  &\implies \mu = \frac{\ln 2}{30\ \mathrm{h}} \approx 0.0231\ \mathrm{h^{-1}}, \\[6pt]
\frac{X_v(24\ \mathrm{h})}{X_{v,0}} = \frac{1{,}280{,}000}{200{,}000} = 6.4
  &\implies \mu = \frac{\ln 6.4}{24\ \mathrm{h}} \approx 0.0773\ \mathrm{h^{-1}}, \qquad
  t_d = \frac{\ln 2}{\mu} \approx 8.96\ \mathrm{h}.
\end{aligned}
$$

These are formative calculations, not process recipes.
