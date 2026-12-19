# Controlled-release kinetics: reservoirs, matrices, burst and release exponents

The [degradation and release lesson](05-degradation-and-release-time-scales.md) estimated how long a solute takes to diffuse out of a hydrogel and compared that time with a repair timeline. This lesson turns the time scale into a release profile. A delivery device can hold a drug behind a rate-limiting membrane, disperse it through a matrix, or tie its release to degradation, and each design gives a characteristic shape of cumulative release against time. Recognizing those shapes, and the assumptions behind the equations that produce them, is the first step in reading release data. All devices, solutes and data here are synthetic teaching examples. Nothing here is a formulation or clinical recommendation.

The undergraduate [MIT OCW 3.051J Materials for Biomedical Applications (Spring 2006) syllabus](https://ocw.mit.edu/courses/3-051j-materials-for-biomedical-applications-spring-2006/pages/syllabus/) lists drug delivery among its applications, and this course's scope crosswalk recorded it as outside the selected local strand. This lesson adds a bounded kinetic treatment within the local release week. It uses 3.051J as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate the constant release rate from a membrane-controlled reservoir, and identify when zero-order release ends.
2. Apply the Higuchi square-root model for a drug dispersed above its solubility in a matrix, and the early-time Fickian solution for a slab, including estimating a diffusion coefficient from a release fraction.
3. Compare zero-order, square-root and first-order profiles, fit a release exponent from two time points, and explain burst release and the limits of exponent-based mechanism claims.

## Reservoirs: steady membrane flux and zero-order release

In a reservoir device, the drug sits in a core, often as excess solid that keeps the inner solution saturated at $C_s$, behind a polymer membrane of thickness $h$. At steady state with a constant partition coefficient $K = C_m(0)/C_s$ at the inner membrane face and a perfect **sink** $C_m(h) = 0$ outside, integrating Fick's first law $J = -D\,dC_m/dx$ across $x \in [0, h]$ produces a linear membrane concentration profile and a constant release rate:

$$\frac{dM}{dt} = \frac{A D K C_s}{h}, \qquad t_{\text{lag}} = \frac{h^2}{6 D}$$

where $A$ is the membrane area, $D$ the drug's diffusion coefficient in the membrane, $K$ the membrane–core partition coefficient, and $t_{\text{lag}}$ the transient diffusion lag time required for an initially empty membrane to establish its linear gradient. Constant rate means **zero-order release**: the cumulative amount rises linearly in time.

**Synthetic example.** With $A = 2.0\text{ cm}^2$, $D = 1.0 \times 10^{-7}\text{ cm}^2/\text{s}$, $K = 0.50$, $C_s = 10\text{ mg/mL}$ and $h = 0.010\text{ cm}$, the rate is $1.0 \times 10^{-4}\text{ mg/s}$, or **0.36 mg/h** (with a brief membrane lag $t_{\text{lag}} = 0.010^2 / (6 \times 10^{-7}) = 167\text{ s} \approx 2.8\text{ min}$). A $50\text{ mg}$ load would sustain that rate for at most $50/0.36$ = **139 h**, about $5.8\text{ days}$. In practice the rate falls earlier, once the excess solid dissolves ($M_{\text{core}} \le V_{\text{core}} C_s$) and the core concentration drops below $C_s$. Release then becomes first-order. A time lag occurs at the start while an empty membrane fills, whereas a burst occurs if drug has already migrated into the membrane during storage.

## Matrices: first-principles Higuchi derivation and square-root release

Disperse the drug uniformly through a non-degrading planar polymer matrix at total loading $A_L \gg C_s$, where $C_s$ is drug solubility in the matrix. Drug near the surface dissolves and diffuses out first, establishing a moving depletion front at depth $x_f(t)$. Assuming a pseudo-steady linear concentration profile from $C_s$ at $x_f$ to $0$ at the sink surface ($x = 0$), the area-normalized release flux is $J = D C_s / x_f$. Advancing the front by $dx_f$ depletes the suspended excess $(A_L - C_s)$ plus half of the dissolved linear wedge ($\frac{1}{2}C_s$), so cumulative mass released per unit area is $Q(x_f) = (A_L - \frac{1}{2}C_s)\,x_f$. Equating $dQ/dt = J$ separates cleanly:

$$\left(A_L - \frac{C_s}{2}\right)\frac{dx_f}{dt} = \frac{D C_s}{x_f} \quad \Longrightarrow \quad x_f(t) = \sqrt{\frac{2 D C_s t}{2 A_L - C_s}}$$

Substituting $x_f(t)$ back into $Q(x_f)$ yields the **Higuchi equation** and, for a two-sided planar slab of total thickness $L$ (half-thickness $L/2$, total drug per face $Q_\infty = A_L L / 2$), the normalized fractional form $M_t/M_\infty = k_H t^{1/2}$:

$$Q(t) = \sqrt{D\left(2 A_L - C_s\right) C_s t}, \qquad \frac{M_t}{M_\infty} = \frac{Q(t)}{A_L (L/2)} = k_H t^{1/2}, \qquad k_H = \frac{2}{A_L L}\sqrt{D\left(2 A_L - C_s\right) C_s}$$

**Synthetic example.** With $A_L = 50\text{ mg/cm}^3$, $C_s = 2.0\text{ mg/cm}^3$ and $D = 1.0 \times 10^{-6}\text{ cm}^2/\text{s}$, Q is **4.12 mg/cm²** after one day and **8.23 mg/cm²** after four. Quadrupling the time only doubles the release. For a two-sided slab ($L = 0.20\text{ cm}$, $A_L = 40.0\text{ mg/cm}^3$, $C_s = 2.0\text{ mg/cm}^3$, $D = 1.5 \times 10^{-6}\text{ cm}^2/\text{s}$), half the total load per face is $Q_{50} = 2.00\text{ mg/cm}^2$, reached at $t_{50} = Q_{50}^2 / [D(2A_L - C_s)C_s] = 17,094\text{ s} \approx 4.75\text{ h}$. The model assumes $A_L \gg C_s$, a planar geometry, perfect sink conditions, a constant $D$ and a matrix that neither swells nor erodes. It stops applying as the front approaches the centre of the device.

**Dissolved drug in a slab.** If the drug is fully dissolved at a uniform initial concentration in a slab of thickness $L$ that releases from both faces, the exact Crank Fickian series has a simple early-time form (valid for $M_t/M_\infty \lesssim 0.6$):

$$\frac{M_t}{M_\infty} \approx 4\sqrt{\frac{D t}{\pi L^2}}$$

This again rises as $\sqrt{t}$. It can be inverted for $D$. If a synthetic $0.10\text{ cm}$ slab releases $20\%$ of its drug in $1.0\text{ h}$, then $D = \pi L^2 (0.20/4)^2 / t$ = **2.2 × 10⁻⁸ cm²/s**.

## First-order release and degradation-linked release

When the driving concentration falls in proportion to the drug remaining, or when release follows a first-order degradation as in the earlier lesson, the cumulative fraction is:

$$\frac{M_t}{M_\infty} = 1 - e^{-k t}$$

With $k = 0.10\text{ h}^{-1}$, 70% is released after 12 h and the half-time is 6.9 h. The rate is fastest at the start and decays exponentially.

## Recognizing the shape: Korsmeyer–Peppas release exponents

A common empirical summary fits the early data, up to about $60\%$ released, to the **Korsmeyer–Peppas power law**:

$$\frac{M_t}{M_\infty} = k t^n \quad \Longrightarrow \quad \ln\!\left(\frac{M_t}{M_\infty}\right) = \ln k + n \ln t$$

On log–log axes this is a straight line with slope $n$. Because diffusion geometry alters the surface-to-volume ratio as the depletion front retreats, the diagnostic exponent values depend explicitly on device geometry:

### Korsmeyer–Peppas transport exponent diagnostic table

Valid only over $M_t / M_\infty \le 0.60$ after subtracting any surface burst:

| Device geometry | Fickian diffusion ($n$) | Anomalous / non-Fickian coupled transport | Case-II relaxation / zero-order ($n$) | Super Case-II ($n$) | Key diagnostic caveat |
| --- | ---: | :---: | ---: | ---: | --- |
| Thin planar slab | $0.50$ | $0.50 < n < 1.00$ | $1.00$ | $> 1.00$ | Edge release violates 1D assumption unless width $\gg L$ |
| Long cylinder | $0.45$ | $0.45 < n < 0.89$ | $0.89$ | $> 0.89$ | Radial convergence lowers Fickian slope below $0.50$ |
| Sphere / microsphere | $0.43$ | $0.43 < n < 0.85$ | $0.85$ | $> 0.85$ | Polydisperse particle-size distributions depress apparent $n$ below $0.43$ |

**Synthetic example.** A slab releases $20\%$ at $1\text{ h}$ and $40\%$ at $4\text{ h}$. Then n = log(0.40/0.20)/log 4 = **0.50**, consistent with Fickian diffusion.

An exponent is a description, not a proof of mechanism. Different mechanisms can give similar exponents, burst release distorts the early points, and fitting beyond $60\%$ biases $n$ downward.

## Burst release

Many matrices release a large fraction in the first hour or so. Drug deposited at or near the surface during fabrication dissolves immediately, and porous or cracked matrices expose more drug than the ideal geometry assumes. A burst can be intended, as a rapid initial release, or an unwanted spike. In data, it appears as a non-zero intercept or as an early slope steeper than the √t trend predicts. Reporting the burst separately, and fitting the rest of the curve after it, avoids attributing a surface effect to bulk diffusion.

## Common mistakes

- Calling any declining-rate curve first-order; √t and exponential profiles differ and need a log or √t plot to tell apart.
- Assuming a reservoir is zero-order to the end; it is constant only while the core stays saturated and the outside stays a sink.
- Applying the Higuchi model when the loading is near or below the solubility.
- Fitting a release exponent to data above about 60% released, or including a burst.
- Treating n = 0.5 as proof of diffusion control in every geometry.
- Mixing hours and seconds when D is in cm²/s.

## Worked example

**Problem.** A synthetic reservoir has A = 3.0 cm², D = 5.0 × 10⁻⁸ cm²/s, K = 0.40, C_s = 8.0 mg/mL and h = 0.020 cm, with a sink outside. Find the release rate per hour, and decide which profile a second, matrix device follows if it releases 30% at 1 h and 45% at 3 h.

**Step 1: reservoir rate.** dM/dt = 3.0 × 5.0 × 10⁻⁸ × 0.40 × 8.0/0.020 = 2.4 × 10⁻⁵ mg/s = 0.0864 mg/h.

**Step 2: duration check.** At this rate, each milligram of releasable drug in the saturated regime lasts about 11.6 h, so a reservoir sized for weeks needs a large excess of solid drug.

**Step 3: matrix exponent.** n = log(0.45/0.30)/log 3 = 0.37. That is below 0.5, which for a slab suggests either a burst inflating the 1 h point or a geometry or distribution effect, not a cleaner Fickian process.

**Step 4: what to check.** Plot cumulative release against √t. If the line has a positive intercept, report the burst and refit the later points before inferring any mechanism.

## Limits of this lesson

All devices, solutes and data are synthetic. The models assume perfect sink conditions, constant diffusion and partition coefficients, ideal planar geometry and non-interacting solutes. Swelling, polymer erosion coupled to diffusion, drug–polymer binding, osmotic pumping, stimulus-responsive release, in vivo clearance and pharmacokinetics are not developed. Nothing here is a formulation, dosing schedule, release specification or clinical recommendation for any real drug or device. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
