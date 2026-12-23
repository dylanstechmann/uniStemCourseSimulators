# Oxygen transfer and consumption

Oxygen must cross a gas–liquid interface before dissolved oxygen can reach a cell. A vessel may contain abundant oxygen in its headspace and still have a low dissolved concentration if transfer is slow or cellular uptake is rapid. Keeping transfer, uptake, and dissolved concentration as separate quantities makes that limitation visible.

## Transfer depends on the concentration gap

Under two-film mass-transfer theory, the liquid-side film typically controls transfer for sparingly soluble oxygen. A common well-mixed estimate of the volumetric oxygen transfer rate is

$$
\begin{aligned}
\mathrm{OTR} &= k_L a\,(C^* - C), \\[4pt]
C^* &= \frac{p_{\mathrm{O}_2}}{H_{\mathrm{O}_2}},
\end{aligned}
$$

where $C$ is the bulk dissolved-oxygen concentration and $C^*$ is the equilibrium saturation concentration set by Henry's law for the specified oxygen partial pressure $p_{\mathrm{O}_2}$, total pressure, temperature, and medium composition (via Henry's constant $H_{\mathrm{O}_2}$). The volumetric mass-transfer coefficient $k_L a$ is the product of the liquid-side film coefficient $k_L$ ($\mathrm{m\,h^{-1}}$) and the gas–liquid interfacial area per unit liquid volume $a$ ($\mathrm{m^2\,m^{-3}} = \mathrm{m^{-1}}$), so $k_L a$ has units of inverse time ($\mathrm{h^{-1}}$). Multiplying $k_L a$ by a concentration difference gives amount per volume per time ($\mathrm{mmol\,L^{-1}\,h^{-1}}$). The difference $C^* - C$ is the concentration driving force: transfer slows as the liquid approaches equilibrium and is zero in this model when $C = C^*$.

The equation is a compact model, not a direct measure of oxygen delivery to every cell. $C^*$ depends on the gas and liquid conditions, and $k_L a$ depends on vessel geometry, fluid properties, and operating conditions. A reported coefficient is meaningful only with its units, measurement conditions, and method. It should not be treated as a universal vessel constant.

## Cellular uptake is a separate demand

Let $q_{\mathrm{O}_2}$ be the specific oxygen uptake rate per viable cell and $X_v$ the viable-cell concentration. The volumetric oxygen uptake rate is

$$
\mathrm{OUR} = q_{\mathrm{O}_2} X_v.
$$

Consistent amount, volume, and time units are essential before comparing $\mathrm{OUR}$ against $\mathrm{OTR}$. For example, converting a specific uptake in $\mathrm{mol\,(cell\cdot s)^{-1}}$ and a viable density in $\mathrm{cells\,mL^{-1}}$ into $\mathrm{mmol\,(L\cdot h)^{-1}}$ requires three explicit scale factors:

$$
\mathrm{OUR}\ \left[\mathrm{mmol\,L^{-1}\,h^{-1}}\right]
  = q_{\mathrm{O}_2}\ \left[\mathrm{mol\,cell^{-1}\,s^{-1}}\right]
    \times X_v\ \left[\mathrm{cells\,mL^{-1}}\right]
    \times 10^3\ \frac{\mathrm{mL}}{\mathrm{L}}
    \times 3600\ \frac{\mathrm{s}}{\mathrm{h}}
    \times 10^3\ \frac{\mathrm{mmol}}{\mathrm{mol}}.
$$

Total cell count cannot replace viable-cell concentration unless the uptake convention explicitly accounts for viability. The specific rate may also change with cell state, substrate, temperature, and dissolved oxygen; a fixed value is a stated modeling assumption.

## A dissolved-oxygen balance connects them

For a constant-volume, well-mixed liquid with constant parameters and no other oxygen sources or sinks, the transient dissolved-oxygen balance is

$$
\frac{\mathrm{d}C}{\mathrm{d}t} = k_L a\,(C^* - C) - q_{\mathrm{O}_2} X_v = \mathrm{OTR} - \mathrm{OUR}.
$$

If transfer exceeds uptake ($\mathrm{OTR} > \mathrm{OUR}$), $C$ rises in this idealized model; if uptake exceeds transfer ($\mathrm{OTR} < \mathrm{OUR}$), $C$ falls. Over an interval where $k_L a$, $C^*$, and $\mathrm{OUR}$ are held constant, this linear first-order ODE integrates directly to a steady state $C_{\mathrm{ss}}$ with relaxation time constant $\tau_{\mathrm{O}_2} = 1/(k_L a)$:

$$
\begin{aligned}
\frac{\mathrm{d}C}{\mathrm{d}t} + k_L a\,C &= k_L a\,C^* - \mathrm{OUR}
  \implies C_{\mathrm{ss}} = C^* - \frac{\mathrm{OUR}}{k_L a}, \\[6pt]
C(t) &= C_{\mathrm{ss}} + \left(C(0) - C_{\mathrm{ss}}\right) e^{-k_L a\,t}.
\end{aligned}
$$

The formal steady value $C_{\mathrm{ss}}$ must be physically plausible and high enough for the intended analysis; matching the rates at near-zero (or mathematically negative) dissolved oxygen does not establish that cells have adequate oxygen.

For a chosen target $C_{\mathrm{target}}$, the simple steady-state feasibility check and implied upper bound on viable cell density are

$$
\begin{aligned}
k_L a\,(C^* - C_{\mathrm{target}}) &\ge q_{\mathrm{O}_2} X_v, \\[6pt]
X_{v,\max} &= \frac{k_L a\,(C^* - C_{\mathrm{target}})}{q_{\mathrm{O}_2}}.
\end{aligned}
$$

The left side is transfer capacity at that chosen target, not the maximum transfer rate at zero dissolved oxygen. Equality leaves no allowance for variation in uptake, measurement error, or spatial differences, so it is a boundary calculation rather than evidence of robust operation.

**Worked example.** A synthetic culture has $X_v = 2 \times 10^6\ \mathrm{viable\ cells/mL}$ and a stipulated uptake rate of $q_{\mathrm{O}_2} = 1 \times 10^{-16}\ \mathrm{mol/(cell\cdot s)}$. Converting to $2 \times 10^9\ \mathrm{cells/L}$ gives:

$$
\begin{aligned}
\mathrm{OUR} &= \left(1 \times 10^{-16}\ \mathrm{mol\,cell^{-1}\,s^{-1}}\right)\left(2 \times 10^9\ \mathrm{cells\,L^{-1}}\right)
              = 2 \times 10^{-7}\ \mathrm{mol\,L^{-1}\,s^{-1}} \\[4pt]
             &= \left(2 \times 10^{-7}\right)(3600\ \mathrm{s\,h^{-1}})(1000\ \mathrm{mmol\,mol^{-1}})
              = 0.72\ \mathrm{mmol/(L\cdot h)}.
\end{aligned}
$$

In a second synthetic example, $k_L a = 10\ \mathrm{h^{-1}}$, $C^* = 0.20\ \mathrm{mmol/L}$, and $C = 0.10\ \mathrm{mmol/L}$ are paired with $\mathrm{OUR} = 1.50\ \mathrm{mmol/(L\cdot h)}$:

$$
\begin{aligned}
\mathrm{OTR} &= 10\ \mathrm{h^{-1}}\,(0.20 - 0.10)\ \mathrm{mmol/L} = 1.00\ \mathrm{mmol/(L\cdot h)}, \\[4pt]
\frac{\mathrm{d}C}{\mathrm{d}t} &= \mathrm{OTR} - \mathrm{OUR} = 1.00 - 1.50 = -0.50\ \mathrm{mmol/(L\cdot h)}, \\[4pt]
C_{\mathrm{ss}} &= C^* - \frac{\mathrm{OUR}}{k_L a} = 0.20 - \frac{1.50}{10} = 0.05\ \mathrm{mmol/L}.
\end{aligned}
$$

Because $\mathrm{d}C/\mathrm{d}t = -0.50\ \mathrm{mmol/(L\cdot h)} < 0$, the assumed bulk concentration is declining, not at steady state; at $C_{\mathrm{target}} = 0.10\ \mathrm{mmol/L}$, a target capacity of $1.00\ \mathrm{mmol/(L\cdot h)}$ with $q_{\mathrm{O}_2} = 1.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}$ supports at most $X_{v,\max} = 1.00 / (1.0 \times 10^{-10}) = 1.0 \times 10^{10}\ \mathrm{cells/L}$. These values illustrate unit conversion and a first-order balance; they are not operating recommendations.

## What a bulk estimate can miss

The bulk balance assumes mixing is fast enough that one concentration represents the liquid. Cells can experience gradients near bubbles, feed points, dense aggregates, or poorly mixed regions, and the bulk probe has its own location, response time, and calibration uncertainty. Gas flow and agitation can alter transfer while also changing bubbles, foam, shear, and product attributes. A dissolved-oxygen trace therefore needs context about probe location and response, sampling interval, culture state, and the conditions under which $k_L a$ and $q_{\mathrm{O}_2}$ were estimated. A favorable bulk calculation alone does not establish local oxygen sufficiency or process performance.

## Extension: a finite-stock dissolved-oxygen budget

Download the synthetic ledger [oxygen-budget.csv](/api/v1/courses/bioreactors/resources/labs/oxygen-budget.csv). Every number in it is invented for this exercise; the rows are bookkeeping records, not measurements of any real vessel, cell line or process. The reference SHA-256 of the distributed CSV is `988b130b86f2b9feaf4576a0c7b1dccc248147a3a663a320fa88c06f6563f82f`. It refers to the file as distributed, including its line endings. Work from a copy when making changes.

Three vessels — `alpha`, `beta` and `gamma` — each report three contiguous 30-minute intervals from minute 0 to minute 90. Only each vessel's first row carries `initial_mg`; after that, the previous closing stock is the next opening stock. `transfer_mg` is the modeled oxygen transferred into the liquid over the interval and `demand_mg` is the modeled cellular demand over the same interval. `probe_state` describes the probe record, not the liquid: `recorded` rows carry a validated reading and the one `unvalidated` row carries none, so a missing reading is an evidence gap, never a measured zero.

Replay each vessel with this discrete-time recurrence, with arrivals credited at the start of each interval $n \in \{1, 2, 3\}$ and no headspace credit in this exercise. Writing $S_{n-1}$ for opening stock, $T_n$ for interval transfer, and $U_n$ for interval demand:

$$
\begin{aligned}
A_n &= S_{n-1} + T_n &&\text{(available stock)}, \\[4pt]
D_n &= \min(A_n,\, U_n), \qquad M_n = U_n - D_n &&\text{(delivered and unmet demand)}, \\[4pt]
S_n &= A_n - D_n = \max(S_{n-1} + T_n - U_n,\, 0) &&\text{(closing stock)}, \\[4pt]
S_{n-1} + T_n &= D_n + S_n &&\text{(interval mass-conservation identity)}.
\end{aligned}
$$

1. Available stock = opening stock + transfer ($A_n = S_{n-1} + T_n$).
2. Delivered = the smaller of available stock and demand ($D_n = \min(A_n, U_n)$). Unmet = demand − delivered ($M_n = U_n - D_n$).
3. Closing stock = available stock − delivered ($S_n = A_n - D_n$). Mark the first interval end at which $S_n < 3.0\ \mathrm{mg}$, strictly below this exercise's $3.0\ \mathrm{mg}$ analysis floor.
4. Check that opening + transfer = delivered + closing at every interval, and keep the floor crossing separate from the first unmet interval ($M_n > 0$).

The $3.0\ \mathrm{mg}$ floor is a stated analysis threshold for this exercise only. It is not a control interlock, a validated process limit or a claim about any real culture.

Work two rows by hand before replaying the rest. Beta's middle interval opens at $4.5\ \mathrm{mg}$, receives $0.8\ \mathrm{mg}$ and closes at $4.5 + 0.8 - 2.9 =$ **2.4 mg**, the first closing below the floor, at minute 60. Gamma's middle interval opens at $4.5\ \mathrm{mg}$, receives $0.4\ \mathrm{mg}$ and faces a $5.0\ \mathrm{mg}$ demand: $4.9\ \mathrm{mg}$ is delivered, **0.1 mg is unmet**, and the stock closes at $0.0\ \mathrm{mg}$, so gamma's first floor crossing and first unmet interval are the same interval. Both balances close: $5.3 = 2.9 + 2.4$ and $4.9 = 4.9 + 0.0$.

### Self-check

| Replay | Closing stock at 30, 60, 90 min (mg) | First below 3.0 mg | First unmet | Total unmet (mg) |
| --- | --- | --- | --- | --- |
| alpha | 7.5, 6.2, 5.0 | none in 90 min | none | 0 |
| beta | 4.5, 2.4, 1.5 | 60 min | none | 0 |
| gamma | 4.5, 0.0, 0.3 | 60 min | 60 min | 0.1 |
| gamma, minute-30 sparge removed | 4.5, 0.0, 0.3 | 60 min | 60 min | 0.5 |

Two controlled changes complete the exercise. Removing gamma's minute-30 sparge (the $0.4\ \mathrm{mg}$ transfer) leaves $4.5\ \mathrm{mg}$ available against the same $5.0\ \mathrm{mg}$ demand: total unmet demand rises from $0.1$ to **0.5 mg** while every closing stock is unchanged, because the shortfall is absorbed by the unmet column rather than by the stock. Ignoring beta's unvalidated probe record changes no closing stock at all: the ledger balances from the stated transfer and demand columns, and the flag marks evidence availability, not a numeric value. Report the stock ledger and the evidence status together.

### Spheroid critical radius

A separate synthetic table models oxygen inside a spherical cellular aggregate of radius $R$ with uniform zero-order volumetric uptake $\mathcal{U}$ and isotropic Fickian diffusion $D$ from the outer surface. At steady state with radial symmetry, the spherical diffusion–reaction equation and boundary conditions integrate in closed form:

$$
\begin{aligned}
\frac{D}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\!\left(r^2 \frac{\mathrm{d}c}{\mathrm{d}r}\right) &= \mathcal{U},
  \qquad \left.\frac{\mathrm{d}c}{\mathrm{d}r}\right|_{r=0} = 0, \qquad c(R) = c_{\mathrm{bulk}}, \\[6pt]
\frac{\mathrm{d}c}{\mathrm{d}r} &= \frac{\mathcal{U}}{3D}\,r
  \implies c(r) = c_{\mathrm{bulk}} - \frac{\mathcal{U}}{6D}\left(R^2 - r^2\right).
\end{aligned}
$$

Evaluating at the center ($r = 0$) gives $c(0) = c_{\mathrm{bulk}} - \frac{\mathcal{U} R^2}{6D}$. Under this zero-order model the center concentration stays above a modeled floor $c_{\mathrm{min}}$ ($c(0) > c_{\mathrm{min}}$) only while the radius is strictly below the critical radius:

$$
c(0) \ge c_{\mathrm{min}}
  \iff \frac{\mathcal{U} R^2}{6D} \le c_{\mathrm{bulk}} - c_{\mathrm{min}}
  \iff R \le R_{\mathrm{crit}} = \sqrt{\frac{6 D\,(c_{\mathrm{bulk}} - c_{\mathrm{min}})}{\text{uptake}}},
$$

with the diffusivity $D$ in $\mathrm{mm^2/h}$ and the concentrations and uptake in consistent $\mathrm{mg/L}$ and $\mathrm{mg/(L\cdot h)}$ units. All four rows are invented.

| Spheroid | D (mm²/h) | Uptake (mg/L/h) | c_bulk (mg/L) | c_min (mg/L) | R (mm) | R_crit (mm) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| s1 | 0.020 | 0.012 | 0.20 | 0.06 | 1.5 | 1.183 |
| s2 | 0.018 | 0.024 | 0.18 | 0.05 | 0.9 | 0.765 |
| s3 | 0.015 | 0.030 | 0.15 | 0.05 | 0.5 | 0.548 |
| s4 | 0.012 | 0.012 | 0.12 | 0.04 | 0.7 | 0.693 |

Only s3 has a radius below its critical radius (0.5 < 0.548), so only s3's center stays above its modeled floor; s4 clears its critical radius by the smallest margin ($0.7 - 0.693 = 0.007\ \mathrm{mm}$). Recompute each critical radius by hand before trusting the classification. This closed-form estimate does not establish that any real spheroid is oxygenated or necrotic; a validated measurement or a finer transport model is required before any such claim.

The same interval-ledger shape carries the water inventory in the [habitat audit lab](../../agriculture-construction-habitats/labs/habitat-audit-lab.md) ([site comparison](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-7)). The [replay contract exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) turns such a recurrence into a pure function with explicit input checks ([programming-8](#/course/programming/lesson/programming-8)), and the [paired evidence exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) separates the covered denominator from the reported mean ([statistics-9](#/course/statistics/lesson/statistics-9)). These are separate synthetic exercises and no data crosses between them.

## Common mistakes

- Comparing $\mathrm{OTR}$ and $\mathrm{OUR}$ before converting them to the same volume, amount, and time units.
- Using $C^*$ in place of the actual driving force $C^* - C$.
- Treating a negative $\mathrm{OTR} - \mathrm{OUR}$ as a steady state; it predicts a falling dissolved concentration in this model.
- Assuming a bulk probe reports every cell's oxygen environment or that $k_L a$ and $q_{\mathrm{O}_2}$ stay fixed across conditions.
