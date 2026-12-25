# HVAC & Cleanroom Architecture Selection, Airflow Metrology & Combined Uncertainty Budgets

## Learning aims

Selecting an environmental control architecture for a laboratory or cleanroom requires balancing five competing engineering dimensions simultaneously: particulate cleanliness, chemical or biological hazard containment, humidity stability, electrical/thermal energy intensity, and commissioning measurability. Even after selecting a strong architecture, field verification depends on physical sensors—Pitot-static traverses, differential pressure manometers, balometer flow hoods, chilled-mirror hygrometers, and optical particle counters—each contributing finite measurement uncertainty that propagates nonlinearly into energy and pressure guarantees. This module constructs a multi-constraint HVAC architecture selection matrix, formalizes the airflow and particle metrology hierarchy, derives combined quadrature uncertainty budgets for envelope heat loss, cubic fan shaft power ($P \propto Q^3$), and quadratic orifice pressure cascades ($\Delta P \propto (\Delta Q / A_{\mathrm{crack}})^2$), and identifies dominant variance drivers to guide metrology investments.

## Multi-constraint HVAC & cleanroom architecture selection

No single mechanical layout fits every building program. Engineers screen candidate architectures across four orthogonal operational axes:

| Architecture | Recirculation & Filtration | Heat Recovery Isolation | Humidity / Reheat Risk | Ideal Educational Use Case |
|---|---|---|---|---|
| **Recirculating HEPA AHU + DOAS + ERV** | High recirculation ($80\%\text{–}90\%$) through ceiling HEPA; decoupled outdoor air | Membrane ERV on clean general exhaust | Low reheat; DOAS handles outdoor latent load cleanly | Positive-pressure electronics, optics, or dry cleanrooms without toxic fumes |
| **100% Once-Through VAV MUA + Run-Around Glycol** | Zero recirculation; VAV fume-hood exhaust tracking | Zero-leakage liquid glycol loop ($\varepsilon_s \approx 0.50$) | Moderate reheat unless DOAS/desiccant paired | Negative-pressure chemistry or hazardous-vapor labs requiring strict non-cross-contamination |
| **Host-Lab Conditioning + Modular FFU Mini-Environment** | Local EC HEPA FFUs inside compact enclosure; host lab handles base load | Host building ERV handles general ventilation | Enclosure requires local moisture-tight seams & SMER-matched dehumidifier | Academic prototyping, microfluidics, or benchtop clean assembly minimizing volume & cost |
| **CAV Single-Path Chilled-Water AHU (No ERV)** | Fixed airflow regardless of sash or occupancy | None | Severe overcooling-reheat penalty at low SHR / part load | Legacy baseline; high energy penalty, poor modern benchmark |

Notice the cardinal engineering rule linking architecture to hazard boundaries: **never pair a rotary enthalpy wheel or direct air-to-air membrane ERV with hazardous fume-hood or infectious containment exhaust**, because even $1\%$ carryover defeats containment isolation. Similarly, never place a **positive-pressure** HEPA clean bench over volatile toxic chemicals or biohazards, because positive pressure blows contaminants straight into the operator's breathing zone!

## Derivation: airflow metrology, Poisson particle statistics, and quadrature uncertainty budgets

### 1. Primary Pitot-static velocity measurement and Poisson particle-count noise

In a calibrated straight duct traverse, a Pitot-static tube measures velocity pressure $\Delta P_{\mathrm{dyn}} = P_{\mathrm{tot}} - P_{\mathrm{stat}} = \frac{1}{2}\rho v^2$, yielding local duct airspeed directly:

$$
v = \sqrt{\frac{2\,\Delta P_{\mathrm{dyn}}}{\rho}}.
$$

Notice the measurement sensitivity at low speeds: because $\Delta P_{\mathrm{dyn}} \propto v^2$, halving velocity cuts velocity pressure by $4\times$! At $v = 6.0\ \mathrm{m/s}$, $\Delta P_{\mathrm{dyn}} = 21.6\ \mathrm{Pa}$ (easy to measure to $\pm 1\%$), whereas at $v = 1.5\ \mathrm{m/s}$, $\Delta P_{\mathrm{dyn}}$ falls to just $1.35\ \mathrm{Pa}$—where manometer zero-drift ($\pm 0.2\ \mathrm{Pa}$) creates huge relative velocity error, motivating thermal anemometers or calibrated flow hoods at low diffuser velocities.

In ultra-clean spaces, optical particle counters (OPCs) count discrete stochastic particle arrivals $N_{\mathrm{cnt}} = C\,V_{\mathrm{sample}}$ inside sampled air volume $V_{\mathrm{sample}}$. Because rare independent particle arrivals follow a **Poisson distribution** with standard deviation $\sigma_N = \sqrt{N_{\mathrm{cnt}}}$, the relative statistical counting uncertainty is

$$
u_r(C) = \frac{\sqrt{N_{\mathrm{cnt}}}}{N_{\mathrm{cnt}}} = \frac{1}{\sqrt{N_{\mathrm{cnt}}}}.
$$

Sampling only $0.01\ \mathrm{m^3}$ ($10\ \mathrm{L}$) inside a $1000\ \mathrm{particles/m^3}$ cleanroom yields just $N_{\mathrm{cnt}} = 10$ counts—a massive $\pm 31.6\%$ statistical uncertainty! Achieving $\pm 5\%$ counting precision requires $N_{\mathrm{cnt}} \ge 400$ counts ($V_{\mathrm{sample}} \ge 0.40\ \mathrm{m^3}$).

### 2. Combined quadrature uncertainty propagation and variance shares

For any smooth multiplicative physical model $Y = c\,X_1^{a_1} X_2^{a_2} \cdots X_m^{a_m}$ driven by independent relative standard uncertainties $u_r(X_i) = u(X_i)/|X_i|$, first-order Taylor expansion (GUM law of propagation of uncertainty) gives combined relative uncertainty and individual fractional variance shares $s_i$:

$$
u_r(Y) = \sqrt{\sum_{i=1}^{m} a_i^2\,u_r(X_i)^2}, \qquad s_i = \frac{a_i^2\,u_r(X_i)^2}{u_r(Y)^2}.
$$

Apply this universal law to three cornerstone HVAC and cleanroom design relations:

1. **Envelope conductive heat loss** $\dot{Q}_{\mathrm{cond}} = U A \Delta T$ (all exponents $|a_i| = 1$):
   $$
   u_r(\dot{Q}_{\mathrm{cond}}) = \sqrt{u_r(U)^2 + u_r(A)^2 + u_r(\Delta T)^2}.
   $$

2. **Cubic fan electrical power on a fixed quadratic duct network** $P_{\mathrm{elec}} = K_{\mathrm{sys}} Q^3 / \eta_{\mathrm{tot}}$ (exponent $a_Q = 3$, $a_K = 1$, $a_\eta = -1$):
   $$
   u_r(P_{\mathrm{elec}}) = \sqrt{9\,u_r(Q)^2 + u_r(K_{\mathrm{sys}})^2 + u_r(\eta_{\mathrm{tot}})^2}.
   $$
   The coefficient **$9$** in front of $u_r(Q)^2$ means a seemingly modest $\pm 4\%$ airflow measurement uncertainty generates a $\pm 12\%$ power uncertainty all by itself!

3. **Differential pressure across a room crack orifice** $\Delta P = \frac{1}{2}\rho \left(\frac{\Delta Q}{C_d A_{\mathrm{crack}}}\right)^2$ (exponents $a_{\Delta Q} = 2$, $a_A = -2$, $a_{C_d} = -2$, $a_\rho = 1$):
   $$
   u_r(\Delta P) = \sqrt{4\,u_r(\Delta Q)^2 + 4\,u_r(A_{\mathrm{crack}})^2 + 4\,u_r(C_d)^2 + u_r(\rho)^2}.
   $$
   Moreover, remember that $\Delta Q = Q_{\mathrm{sup}} - Q_{\mathrm{exh}}$ is the **small difference of two large flows**! If $Q_{\mathrm{sup}} = 1.00 \pm 0.03\ \mathrm{m^3/s}$ and $Q_{\mathrm{exh}} = 0.92 \pm 0.03\ \mathrm{m^3/s}$ (both measured to a respectable $\pm 3\%$), the absolute uncertainty in their difference $\Delta Q = 0.080\ \mathrm{m^3/s}$ is $\sqrt{0.03^2 + 0.03^2} = 0.0424\ \mathrm{m^3/s}$—an astonishing **$\pm 53\%$ relative uncertainty in $\Delta Q$**! That subtraction-amplification law explains why cleanroom engineers NEVER rely on open-loop supply/exhaust flow subtraction alone and instead close a direct feedback loop on a calibrated room differential pressure transducer!

## Fully worked example

Conduct a metrology and quadrature uncertainty audit for a synthetic cleanroom AHU and duct traverse.

1. **Pitot-static duct traverse velocity:** A calibrated Pitot-static probe in standard air ($\rho = 1.20\ \mathrm{kg/m^3}$) reads mean dynamic pressure $\Delta P_{\mathrm{dyn}} = 29.40\ \mathrm{Pa}$. Mean duct velocity is
   $$
   v = \sqrt{\frac{2 \times 29.40}{1.20}} = \sqrt{49.00} = 7.00\ \mathrm{m/s}.
   $$
   With duct area $A = 0.40\ \mathrm{m^2}$, measured flow is $Q = 2.80\ \mathrm{m^3/s}$.

2. **Cubic fan power combined uncertainty and dominant variance driver:** Suppose a commissioning team predicts fan power using $P = K_{\mathrm{sys}} Q^3 / \eta_{\mathrm{tot}}$ with independent relative uncertainties $u_r(Q) = 4.0\%$, $u_r(K_{\mathrm{sys}}) = 3.0\%$, and $u_r(\eta_{\mathrm{tot}}) = 2.5\%$. Combining in quadrature:
   $$
   u_r(P) = \sqrt{9(4.0)^2 + (3.0)^2 + (2.5)^2} = \sqrt{144.0 + 9.0 + 6.25} = \sqrt{159.25} = 12.62\%.
   $$
   Compute the fractional variance share of airflow measurement $Q$:
   $$
   s_Q = \frac{144.0}{159.25} = 0.9042 \quad (90.42\%\text{ of total variance!}).
   $$
   Upgrading the fan-efficiency estimate from $2.5\%$ to $0.5\%$ barely budges $u_r(P)$ (from $12.62\%$ down to $12.38\%$), whereas halving airflow measurement uncertainty from $4.0\%$ to $2.0\%$ slashes $u_r(P)$ from $12.62\%$ down to $\sqrt{36 + 9 + 6.25} = 7.16\%$!

3. **Orifice cascade uncertainty budget:** For a closed room with $u_r(\Delta Q) = 5.0\%$, $u_r(A_{\mathrm{crack}}) = 8.0\%$, $u_r(C_d) = 3.0\%$, and $u_r(\rho) = 1.0\%$:
   $$
   u_r(\Delta P) = \sqrt{4(5.0)^2 + 4(8.0)^2 + 4(3.0)^2 + (1.0)^2} = \sqrt{100 + 256 + 36 + 1} = \sqrt{393} = 19.82\%.
   $$
   Door-crack geometry uncertainty $u_r(A_{\mathrm{crack}})$ alone drives $256 / 393 = 65.1\%$ of differential-pressure prediction variance—reinforcing why direct room manometers and adjustable relief dampers are mandatory in real cleanrooms.

4. **OPC Poisson counting check:** Counting $N_{\mathrm{cnt}} = 64$ particles in a $0.050\ \mathrm{m^3}$ sample gives $C = 1280\ \mathrm{m^{-3}}$ with statistical relative uncertainty $1/\sqrt{64} = 12.5\%$ ($\pm 160\ \mathrm{m^{-3}}$ at $1\sigma$).

## Regimes, correlated errors, and scope boundaries

Independent quadrature propagation underestimates true error whenever **correlated systematic uncertainties** act simultaneously: for example, an uncalibrated barometric/temperature sensor biasing air density $\rho$ shifts *both* Pitot velocity ($v \propto \rho^{-1/2}$) and mass flow ($\dot{m} = \rho A v \propto \rho^{+1/2}$) together, while shared calibration drift across identical duct anemometers fails to cancel when computing $\Delta Q = Q_{\mathrm{sup}} - Q_{\mathrm{exh}}$. Moreover, first-order linearization loses accuracy when relative uncertainties exceed $20\%$, where Monte Carlo sampling over physical bounds is preferred. All architecture matrices and uncertainty budgets here are synthetic educational tools and do not constitute PE mechanical design reviews, NEBB/TABB balancing certificates, or ISO 14644 qualification protocols.
