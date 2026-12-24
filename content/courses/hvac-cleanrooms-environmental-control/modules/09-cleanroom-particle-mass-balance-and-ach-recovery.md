# Well-Mixed Cleanroom Particle Mass Balance, Steady-State Concentration & ACH Recovery Half-Time

## Learning aims

Selecting an H14 HEPA filter guarantees clean air *exiting the filter face*, yet cleanrooms are occupied by technicians, motors, sliding doors, and moving equipment that continuously shed thousands to millions of airborne particles per minute. Cleanroom classification therefore depends on a dynamic balance between internal particle generation, outdoor make-up air penetration, recirculated HEPA filtration, and gravitational surface deposition. This module derives the time-dependent well-mixed cleanroom particle mass balance ODE, solves for steady-state airborne concentration ($C_{\mathrm{ss}} = G / (Q \eta)$), derives transient exponential particle decay, **recovery half-time ($t_{1/2}$)**, and **100:1 recovery time ($t_{100}$)**, and diagnoses how short-circuiting airflow (mixing factor $K_{\mathrm{mix}} < 1$) degrades real cleanroom purge performance.

## Control-volume particle conservation in a well-mixed cleanroom

Consider a non-unidirectional (turbulently mixed) cleanroom of interior volume $V$ ($\mathrm{m^3}$) containing spatially uniform airborne particle number concentration $C(t)$ ($\mathrm{particles/m^3}$ for a target size threshold such as $d \ge 0.5\ \mu\mathrm{m}$). Air enters through two filtered streams:
- Filtered **recirculation flow** $Q_r$ ($\mathrm{m^3/s}$) drawn from the room at concentration $C(t)$ and returned through HEPA filters of effective efficiency $\eta_r$ at concentration $(1 - \eta_r) C(t)$;
- Filtered **outdoor make-up air** $Q_{\mathrm{OA}}$ ($\mathrm{m^3/s}$) entering from ambient concentration $C_o$ through outdoor HEPA/pre-filter efficiency $\eta_o$ at concentration $(1 - \eta_o) C_o$, balanced by room exhaust plus exfiltration $Q_{\mathrm{exh}} = Q_{\mathrm{OA}}$ leaving at room concentration $C(t)$.

Inside the room, personnel and equipment generate particles at total rate $G$ ($\mathrm{particles/s}$), while gravitational settling and wall diffusion deposit particles onto surfaces at first-order loss rate $k_d V C(t)$ (where $k_d$ has units $\mathrm{s^{-1}}$, typically small for $0.5\ \mu\mathrm{m}$ aerosols: $k_d \approx 0.1\text{ to }0.5\ \mathrm{h^{-1}}$).

Writing total particle number conservation $V \frac{dC}{dt} = \text{sources} - \text{sinks}$:

$$
V \frac{dC}{dt} = G + Q_{\mathrm{OA}}(1 - \eta_o) C_o + Q_r(1 - \eta_r) C - Q_r C - Q_{\mathrm{OA}} C - k_d V C.
$$

Canceling $Q_r C$ on the right-hand side simplifies the governing linear first-order ODE cleanly:

$$
V \frac{dC}{dt} = G + Q_{\mathrm{OA}}(1 - \eta_o) C_o - \left(Q_r \eta_r + Q_{\mathrm{OA}} + k_d V\right) C.
$$

Look closely at the removal coefficient: outdoor make-up air removes room particles at rate $Q_{\mathrm{OA}} C$ (independent of $\eta_o$, because the exhaust leaves directly outdoors!), whereas recirculated air removes particles at rate $Q_r \eta_r C$ (only the fraction caught by the HEPA filter is permanently removed).

## Derivation: steady-state concentration, exponential decay, and recovery times

### 1. Steady-state airborne particle concentration ($C_{\mathrm{ss}}$)

Setting $dC/dt = 0$ yields the exact steady-state concentration:

$$
C_{\mathrm{ss}} = \frac{G + Q_{\mathrm{OA}}(1 - \eta_o) C_o}{Q_r \eta_r + Q_{\mathrm{OA}} + k_d V}.
$$

In a HEPA-filtered cleanroom where both recirculation and make-up air pass through terminal ceiling HEPA filters of common efficiency $\eta$ (so total clean supply flow is $Q = Q_r + Q_{\mathrm{OA}}$, outdoor penetration $Q_{\mathrm{OA}}(1 - \eta)C_o \ll G$, and surface deposition $k_d V \ll Q\eta$), the balance reduces to the iconic cleanroom design equation:

$$
C_{\mathrm{ss}} = \frac{G}{Q\,\eta}.
$$

This compact rational law reveals the fundamental lever of cleanroom engineering: at fixed personnel gowning and generation rate $G$, cutting steady-state concentration by $2\times$ requires either doubling supply airflow $Q$ (which incurs an $8\times$ fan-power penalty under cubic affinity laws!) or reducing internal generation $G$ by $2\times$ through superior bunny-suit gowning, stricter behavioral protocols, or enclosing the process inside a smaller mini-environment!

### 2. Transient burst decay, effective ACH, and recovery times

Suppose a brief disturbance (such as a door opening or aerosol challenge test) raises room concentration to $C_0$ at $t = 0$, after which generation drops to $G = 0$ and filtered supply air enters particle-free. Dividing the ODE by $V$ defines the **air-change rate** $\mathrm{ACH} = Q / V$ (expressed in $\mathrm{h^{-1}}$ when $Q$ is in $\mathrm{m^3/h}$, or $\mathrm{s^{-1}}$ in SI) and the **effective removal rate** $N_{\mathrm{eff}} = \mathrm{ACH}\,\eta + k_d$:

$$
\frac{dC}{dt} = -N_{\mathrm{eff}}\,C \implies C(t) = C_0\,\exp(-N_{\mathrm{eff}}\,t).
$$

Solving for the **recovery half-time** $t_{1/2}$ (time for concentration to drop by $50\%$, $C / C_0 = 0.5$) and the standard **100:1 (two-decade) recovery time** $t_{100}$ ($C / C_0 = 0.01$):

$$
t_{1/2} = \frac{\ln 2}{N_{\mathrm{eff}}} \approx \frac{0.69315}{N_{\mathrm{eff}}}, \qquad t_{100} = \frac{\ln 100}{N_{\mathrm{eff}}} \approx \frac{4.60517}{N_{\mathrm{eff}}}.
$$

When $N_{\mathrm{eff}}$ is expressed in air changes per hour ($\mathrm{h^{-1}}$), multiplying by $60\ \mathrm{min/h}$ gives recovery times directly in minutes:

$$
t_{1/2,\mathrm{min}} = \frac{60 \ln 2}{N_{\mathrm{eff,h^{-1}}}} = \frac{41.589}{N_{\mathrm{eff,h^{-1}}}}, \qquad t_{100,\mathrm{min}} = \frac{60 \ln 100}{N_{\mathrm{eff,h^{-1}}}} = \frac{276.31}{N_{\mathrm{eff,h^{-1}}}}.
$$

For example, a cleanroom operating at $\mathrm{ACH} = 20\ \mathrm{h^{-1}}$ with intact H14 HEPA filtration ($\eta = 0.99995$, $k_d \approx 0$) achieves $t_{1/2} = 2.08\ \mathrm{min}$ and $100:1$ recovery in $13.82\ \mathrm{min}$.

### 3. Non-ideal mixing factor ($K_{\mathrm{mix}}$)

Real rooms rarely achieve instant perfect mixing. If ceiling diffusers sit directly adjacent to ceiling return grilles, clean air short-circuits straight back into the return duct without sweeping workbenches, leaving stagnant corner eddies. Introducing the empirical **ventilation mixing factor** $K_{\mathrm{mix}} \in (0, 1]$ (typically $0.5\text{ to }0.8$ for ceiling-supply/ceiling-return layouts, rising toward $0.9\text{ to }1.0$ for ceiling-supply/low-wall-return layouts) replaces $N_{\mathrm{eff}}$ with $K_{\mathrm{mix}} N_{\mathrm{eff}}$:

$$
C(t) = C_0\,\exp(-K_{\mathrm{mix}}\,N_{\mathrm{eff}}\,t), \qquad t_{100} = \frac{\ln 100}{K_{\mathrm{mix}}\,N_{\mathrm{eff}}}.
$$

Poor diffuser placement with $K_{\mathrm{mix}} = 0.50$ **doubles** the required recovery time—wasting half of the fan electricity spent moving clean air!

## Fully worked example

Evaluate a synthetic non-unidirectional laboratory cleanroom of volume $V = 60.0\ \mathrm{m^3}$ ($20\ \mathrm{m^2}$ floor, $3.0\ \mathrm{m}$ ceiling) supplied with $Q = 1200\ \mathrm{m^3/h} = 0.3333\ \mathrm{m^3/s}$ through intact terminal H14 HEPA filters ($\eta = 0.99995$, negligible deposition $k_d = 0$, ideal mixing $K_{\mathrm{mix}} = 1.00$). Two gowned technicians inside shed $d \ge 0.5\ \mu\mathrm{m}$ particles at combined rate $G = 800\ \mathrm{particles/s}$ ($48{,}000\ \mathrm{particles/min}$).

1. **Air-change rate and steady-state particle concentration:**
   $$
   \mathrm{ACH} = \frac{1200}{60.0} = 20.0\ \mathrm{h^{-1}}, \qquad N_{\mathrm{eff}} = 20.0 \times 0.99995 = 19.999\ \mathrm{h^{-1}}.
   $$
   $$
   C_{\mathrm{ss}} = \frac{G}{Q\,\eta} = \frac{800}{0.33333 \times 0.99995} = 2400.1\ \mathrm{particles/m^3}.
   $$
   This comfortably meets a synthetic teaching threshold of $3520\ \mathrm{particles/m^3}$.

2. **Transient burst recovery from $C_0 = 100{,}000\ \mathrm{m^{-3}}$ (matching Virtual Lab `P1`–`P3`):**
   - At $t = 3.0\ \mathrm{min} = 0.050\ \mathrm{h}$: $C(3) = 100{,}000\,\exp(-19.999 \times 0.050) = 36{,}789.8\ \mathrm{m^{-3}}$.
   - At $t = 6.0\ \mathrm{min} = 0.100\ \mathrm{h}$: $C(6) = 100{,}000\,\exp(-19.999 \times 0.100) = 13{,}534.9\ \mathrm{m^{-3}}$.
   - Recovery half-time and 100:1 recovery time:
     $$
     t_{1/2} = \frac{60 \ln 2}{19.999} = 2.0795\ \mathrm{min}, \qquad t_{100} = \frac{60 \ln 100}{19.999} = 13.816\ \mathrm{min}.
     $$

3. **Short-circuiting failure (Virtual Lab `P5`, $K_{\mathrm{mix}} = 0.55$ at $t = 12.0\ \mathrm{min}$):**
   Ideal well-mixed theory predicts $C_{\mathrm{ideal}}(12) = 100{,}000\,\exp(-19.999 \times 0.20) = 1831.9\ \mathrm{m^{-3}}$. With short-circuiting ($K_{\mathrm{mix}} = 0.55$), effective decay rate drops to $10.999\ \mathrm{h^{-1}}$ and measured concentration lingers at $C(12) = 100{,}000\,\exp(-10.999 \times 0.20) = 11{,}081.5\ \mathrm{m^{-3}}$—more than $6\times$ above ideal prediction, stretching $t_{100}$ from $13.8\ \mathrm{min}$ to $25.1\ \mathrm{min}$!

## Regimes, failure modes, and operational boundaries

The well-mixed CSTR cleanroom model breaks down under four real-world regimes: (i) **unidirectional (laminar) cleanrooms** (ISO-Class-5-like semiconductor bays or biosafety benches with $0.35\text{ to }0.45\ \mathrm{m/s}$ piston-flow downflow), where plug-flow sweeping purges particles in a single residence time $H/v \approx 7\ \mathrm{s}$ rather than exponential dilution; (ii) **localized point sources** positioned directly upstream of critical optics or wafers, where local plume concentration vastly exceeds room-average $C_{\mathrm{ss}}$; (iii) **burst shedding and door-opening pressure reversals**, which inject transient spikes from corridors; and (iv) **coarse particle settling ($d \ge 5\ \mu\mathrm{m}$)**, where $k_d$ becomes comparable to $\mathrm{ACH}$ and surfaces collect fallout that airborne counters miss. All particle models here are synthetic instructional calculations and do not provide ISO 14644-1/3 cleanroom certification or GMP aseptic validation.
