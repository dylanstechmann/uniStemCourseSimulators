# A washout curve: semilog slopes, background and model checks

The course case gives a concentration sensor reporting $C(t) = C_0 e^{-kt}$ after washout. It asks how a semilog plot estimates $k$, what units $k$ has and why observations might depart from a straight line. This capstone connects those questions to derivatives, logarithms, accumulation and numerical uncertainty. It also distinguishes an additive sensor background from a sum of decay processes. Every concentration, rate and observation here is synthetic. The models establish no clearance rate, biological mechanism or operating protocol for a real system.

## Learning objectives

1. Estimate exponential decay rates from dimensionless logarithms and interpret their units.
2. Diagnose how background offsets and mixed rates change a semilog curve.
3. Specify independent checks while separating descriptive fit from mechanism.

## Logarithms turn a ratio into a slope

For a strictly positive monoexponential decay $C(t) = C_0 e^{-kt}$ ($C_0 > 0$, $k > 0$), divide by the positive reference scale $C_0$ before taking the natural logarithm so that the argument of $\ln$ is strictly dimensionless:

$$
\frac{C(t)}{C_0} = e^{-kt} \implies \ln\!\left(\frac{C(t)}{C_0}\right) = -kt.
$$

Plotting $\ln(C / C_0)$ against time $t$ yields a straight line of slope $-k$ passing through the origin when $C_0 = C(0)$. Dividing instead by any other positive reference concentration $C_{\text{ref}}$ shifts the vertical intercept to $\ln(C_0 / C_{\text{ref}})$ while leaving the slope $-k$ invariant. Because the product $kt$ must be dimensionless, $k$ carries inverse-time units (e.g., $\mathrm{h}^{-1}$).

For the synthetic curve $C(t) = 20e^{-0.1t}$ with $t$ in hours, the fractional decay rate is $k = 0.1\,\mathrm{h}^{-1}$. Differentiating gives $C'(t) = -k C(t) = -2e^{-0.1t}$, so at $t = 10\,\mathrm{h}$:

$$
C(10) = \frac{20}{e} \approx 7.357589,
\qquad
C'(10) = -\frac{2}{e} \approx -0.735759\,\text{concentration units/h}.
$$

The instantaneous concentration rate $C'(t)$ is not $k$ itself: $|C'(t)| = k C(t)$ decays alongside $C(t)$ even though the fractional rate $-C'(t)/C(t) = k$ remains constant.

If a plot uses base-$10$ logarithms, the change-of-base identity gives

$$
\log_{10}\!\left(\frac{C(t)}{C_0}\right) = \frac{\ln(C(t)/C_0)}{\ln 10} = -\frac{k}{\ln 10}\,t.
$$

For $k = 0.1\,\mathrm{h}^{-1}$, the base-$10$ slope is $-0.1 / \ln 10 \approx -0.043429\,\mathrm{h}^{-1}$. Multiply the magnitude of a base-$10$ slope by $\ln 10 \approx 2.3026$ to recover $k$; reading a $\log_{10}$ slope directly as $k$ underestimates $k$ by a factor of $\ln 10$. Always report the logarithm base and time unit alongside any fitted slope.

## Half-life and accumulation answer different questions

The half-life $t_{1/2}$ is the interval required for $C(t)$ to halve, solving $C(t_{1/2}) / C_0 = \tfrac{1}{2}$:

$$
e^{-k t_{1/2}} = \frac{1}{2} \implies t_{1/2} = \frac{\ln 2}{k}.
$$

For $k = 0.1\,\mathrm{h}^{-1}$, $t_{1/2} = \frac{\ln 2}{0.1} \approx 6.931472\,\mathrm{h}$, identical for every successive halving under pure monoexponential decay. Meanwhile, the concentration–time accumulation over $[0, T]$ is the definite integral

$$
\int_0^T C_0 e^{-kt}\,dt = \left[-\frac{C_0}{k}e^{-kt}\right]_0^T = \frac{C_0}{k}\left(1 - e^{-kT}\right).
$$

On $[0, 20]$ hours with $C_0 = 20$ and $k = 0.1\,\mathrm{h}^{-1}$, this integral equals $200(1 - e^{-2}) \approx 172.932943\,\text{concentration-unit hours}$. This area under the concentration curve does not represent an amount of substance removed unless a separate physical relation (such as a known constant flow rate or fixed volume) supplies the conversion factor.

From any two exact positive concentrations $C_1 = C(t_1)$ and $C_2 = C(t_2)$ ($t_2 > t_1$), solving the ratio yields the endpoint rate estimator

$$
k = \frac{\ln(C_1 / C_2)}{t_2 - t_1}.
$$

Two points determine an apparent rate $k$ uniquely, so they can never test whether decay was monoexponential between $t_1$ and $t_2$. Intermediate observations test linearity on the semilog plot, and held-out observations test predictive accuracy after model choices are fixed.

## An additive background bends the semilog curve

Suppose the sensor adds a constant positive offset $B$ to the true signal, reporting $Y(t) = C(t) + B$ with $B = 2$ concentration units. Then $Y(0) = 20 + 2 = 22$ and $Y(20) = 20e^{-2} + 2 \approx 4.706706$. Because logarithms are nonlinear, $\ln(C + B) \ne \ln C + \ln B$; taking logs of uncorrected $Y$ mixes the offset into the apparent rate:

$$
k_{\text{app}} = \frac{\ln(Y(0) / Y(20))}{20} = \frac{\ln(22 / 4.706706)}{20} \approx 0.077103\,\mathrm{h}^{-1} < 0.1\,\mathrm{h}^{-1}.
$$

Differentiating $\ln Y(t)$ twice exposes the exact mechanism of semilog flattening:

$$
\frac{d}{dt}\ln Y(t) = \frac{Y'(t)}{Y(t)} = \frac{-k C(t)}{C(t) + B},
$$

$$
\frac{d^2}{dt^2}\ln Y(t)
= \frac{-k C'(t)(C(t) + B) + k C(t) C'(t)}{(C(t) + B)^2}
= \frac{-k B C'(t)}{(C(t) + B)^2}
= \frac{k^2 B C(t)}{(C(t) + B)^2} > 0.
$$

At $t = 10\,\mathrm{h}$, the instantaneous semilog slope magnitude is $\frac{0.1(20e^{-1})}{20e^{-1} + 2} \approx 0.078627\,\mathrm{h}^{-1}$, and it shrinks toward $0$ as $C(t) \to 0$ relative to $B$. Because $\frac{d^2}{dt^2}\ln Y(t) > 0$ for all positive $B$ and $C$, the semilog trace is strictly concave up and flattens even though the underlying $C(t)$ is a pure single exponential. Subtracting an independently determined constant background $B$ before taking logarithms restores the exact straight line $\ln\bigl((Y - B)/C_0\bigr) = -kt$.

Background subtraction carries a real uncertainty price. If $B$ is estimated from noisy blank measurements, subtracting $\hat{B}$ injects a shared error into every time point, and late observations near the baseline can turn nonpositive ($Y - \hat{B} \le 0$), where the real logarithm is undefined. Silently dropping nonpositive points or adding an arbitrary floor biases the slope; report the blank estimate, its uncertainty, and the usable dynamic range explicitly.

## Several rates can also cause curvature

Now consider a synthetic biexponential mixture with zero background ($B = 0$):

$$
C_{\text{mix}}(t) = 12e^{-0.2t} + 8e^{-0.05t}.
$$

Its instantaneous fractional decay rate is a time-varying, concentration-weighted average of the fast rate $0.2\,\mathrm{h}^{-1}$ and the slow rate $0.05\,\mathrm{h}^{-1}$:

$$
k_{\text{inst}}(t) = -\frac{C_{\text{mix}}'(t)}{C_{\text{mix}}(t)}
= \frac{0.2\left(12e^{-0.2t}\right) + 0.05\left(8e^{-0.05t}\right)}{12e^{-0.2t} + 8e^{-0.05t}}.
$$

At $t = 10\,\mathrm{h}$, this evaluates to $k_{\text{inst}}(10) \approx 0.087615\,\mathrm{h}^{-1}$. Because the fast component decays four times as rapidly as the slow component, the late-time limit is $\lim_{t \to \infty} k_{\text{inst}}(t) = 0.05\,\mathrm{h}^{-1}$, producing an upward-curving semilog plot visually similar to an additive background. A flattening semilog curve therefore has multiple competing explanations: an additive offset, multi-compartment mixed rates, sensor lag, or model misspecification.

Curvature alone does not identify which explanation is correct. Independent blank measurements test for a constant offset $B$; known step inputs probe sensor linearity and lag; a wider time window distinguishes a persistent flat plateau $Y \to B$ from continued slow decay $C_{\text{mix}} \to 0$. These are conceptual diagnostic contrasts for a synthetic case, not a real laboratory protocol. Because higher-parameter models can easily overfit a short window, evaluate competing models on held-out observations reserved from parameter fitting.

## Worked example

At $t = 0$ and $t = 20\,\mathrm{h}$, subtracting the known blank $B = 2$ gives corrected concentrations $C(0) = 20$ and $C(20) = 2.706706$, recovering

$$
k = \frac{\ln(20 / 2.706706)}{20} = 0.100000\,\mathrm{h}^{-1}
$$

to the displayed precision. By contrast, extrapolating the uncorrected zero-background estimate $k_{\text{app}} = 0.077103\,\mathrm{h}^{-1}$ forward to a held-out time $t = 40\,\mathrm{h}$ predicts

$$
\hat{Y}_{\text{uncorr}}(40) = 22e^{-0.077103 \times 40} \approx 1.006958,
$$

whereas the actual constructed sensor output at $t = 40\,\mathrm{h}$ is

$$
Y(40) = 20e^{-0.1 \times 40} + 2 = 20e^{-4} + 2 \approx 2.366313.
$$

The severe discrepancy ($1.006958$ versus $2.366313$) exposes the failure of the zero-background model on held-out extrapolation. By itself, that failure falsifies the zero-background monoexponential assumption without proving that an additive constant is the unique cause—here only the known synthetic construction supplies that identification.

## Common mistakes

- Taking $\ln C$ of a dimensional quantity without specifying the reference scale $C_0$ that makes the ratio dimensionless.
- Confusing the absolute decay rate $C'(t)$ (concentration units per hour) with the fractional rate constant $k$ ($\mathrm{h}^{-1}$).
- Reading a $\log_{10}$ slope directly as $k$ without multiplying by $\ln 10$.
- Treating a two-point rate calculation as evidence that the underlying kinetics are monoexponential.
- Logging an uncorrected background offset or diagnosing a unique physical mechanism from semilog curvature alone.

## Limits of this lesson

All examples use positive synthetic model values and a known constant offset. Real measurements involve correlated noise, detection limits, calibration drift, and biological or process variability. The original course case remains a self-assessment checklist; no written capstone is graded and no instructor review is claimed.
