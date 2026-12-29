# Open-Hardware RF Test Bench: NanoVNA, SDR, Attenuators & Shielded Enclosure BOM Economics

## Learning aims

Professional $40\ \mathrm{GHz}$ metrology VNAs and certified $10\ \mathrm{m}$ semi-anechoic EMC test chambers cost hundreds of thousands to millions of currency units—far out of reach for university teaching laboratories, student CubeSat teams, and personal hobbyists! Fortunately, open-hardware RF instrumentation has revolutionized benchtop electromagnetics learning: a modern **NanoVNA / LiteVNA**, a wideband **$6\ \mathrm{GHz}$ software-defined radio (SDR)**, a precision SMA SOLT calibration kit, fixed coaxial **attenuator pads** ($10$–$30\ \mathrm{dB}$), a directional coupler, H/E near-field EMC sniffer probes, and a machined **shielded aluminum enclosure** let students measure real $S_{11}$, tune stubs, verify cascaded LNA noise floors, and hunt PCB ground-loop hot spots directly on a desktop! Yet assembling a bench still requires disciplined engineering economics and measurement uncertainty governance. Should a lab own an open-hardware RF test bench or rent shared external test-lab hours? And which physical measurement dominates error in a Friis link budget or resonant-coil characterization? This module builds annualized lifecycle economics in arbitrary **synthetic unitless currency ($\mathrm{CU}$)** using the **Capital Recovery Factor ($\mathrm{CRF}$)**, **Levelized Cost per Experimental Run ($\mathrm{LCER}$)**, and make-versus-buy breakeven volume ($N_{\mathrm{BE}}$), paired with analytical **GUM (Guide to the Expression of Uncertainty in Measurement) quadrature uncertainty budgets** and strict **pre-compliance versus regulatory certification** boundaries.

## Open-hardware RF bench BOM architecture and synthetic CU amortization

To keep open-source educational exercises transparent and free of fluctuating vendor pricing or exchange rates, all capital and operating budgets use **synthetic unitless currency ($\mathrm{CU}$)**. A well-balanced educational S-band / VHF-UHF RF bench BOM cleanly separates upfront capital hardware (two-port vector network analyzer, wideband SDR transceiver/spectrum receiver, SMA/N-type torque wrench and SOLT calibration kit, $10\ \mathrm{dB}$ / $20\ \mathrm{dB}$ / $30\ \mathrm{dB}$ fixed power attenuators, directional coupler, calibrated noise source, near-field magnetic/electric probe set, and gasketed aluminum shielded test box) from recurring fixed annual maintenance (replacement worn SMA savers, annual calibration verification checks) and variable per-run consumables (PCB test coupons, solder, coaxial pigtails, EMI gasket tape).

Pause to highlight the dual RF engineering role of **fixed coaxial attenuators** ($10$–$30\ \mathrm{dB}$) on every open-hardware bench: first, they protect sensitive NanoVNA and SDR front-ends ($+0\ \mathrm{dBm}$ to $+10\ \mathrm{dBm}$ damage ceilings!) from accidental overdrive; second, as proven in Module 5, a matched $A\ \mathrm{dB}$ attenuator pad improves source/load return loss by **$2A\ \mathrm{dB}$**, dramatically suppressing cable-reflection ripple during scalar measurements!

Annualizing upfront capital $C_{\mathrm{cap}}$ ($\mathrm{CU}$) over useful bench service life $N$ (years) at annual discount rate $r$ (fraction per year) applies the **Capital Recovery Factor ($\mathrm{CRF}$)**:

$$
\mathrm{CRF}(r, N) = \frac{r\,(1 + r)^N}{(1 + r)^N - 1}, \qquad C_{\mathrm{ann}} = C_{\mathrm{cap}}\,\mathrm{CRF}(r, N).
$$

Adding fixed annual fixture and calibration upkeep $C_{\mathrm{maint}}$ yields total fixed annual cost $C_{\mathrm{fix}} = C_{\mathrm{ann}} + C_{\mathrm{maint}}$. Dividing $C_{\mathrm{fix}}$ across $N_{\mathrm{runs}}$ experimental campaigns per year and adding variable per-run consumable cost $c_{\mathrm{var}}$ ($\mathrm{CU/run}$) produces the **Levelized Cost per Experimental Run ($\mathrm{LCER}$)**:

$$
\mathrm{LCER} = \frac{C_{\mathrm{ann}} + C_{\mathrm{maint}}}{N_{\mathrm{runs}}} + c_{\mathrm{var}} \quad \left(\mathrm{CU/run}\right).
$$

Comparing in-house $\mathrm{LCER}$ against an external shared-laboratory rental fee $p_{\mathrm{ext}}$ ($\mathrm{CU/run}$, with $p_{\mathrm{ext}} > c_{\mathrm{var}}$) immediately solves for the **make-versus-buy breakeven utilization** $N_{\mathrm{BE}}$:

$$
N_{\mathrm{BE}} = \frac{C_{\mathrm{ann}} + C_{\mathrm{maint}}}{p_{\mathrm{ext}} - c_{\mathrm{var}}}.
$$

Below $N_{\mathrm{BE}}$ runs per year, amortizing an underutilized bench costs more per experiment than renting external lab time; above $N_{\mathrm{BE}}$, in-house open-hardware ownership slashes unit cost rapidly toward $c_{\mathrm{var}}$ while giving learners unlimited hands-on iteration!

## Derivation: GUM quadrature uncertainty budgets and elasticity variance ranking

RF link budgets, antenna measurements, and waveguide calculations routinely combine independent measured inputs $(x_1, x_2, \dots, x_m)$ carrying relative standard uncertainties $u_{r,i} = u(x_i)/|x_i|$ (in $\%$ or fraction) inside multiplicative power laws $y = K \prod_{i=1}^m x_i^{s_i}$. Taking natural logarithms $\ln y = \ln K + \sum_i s_i \ln x_i$ exposes exact dimensionless **logarithmic sensitivity elasticities** $s_i = \partial \ln y / \partial \ln x_i$. Under first-order **GUM quadrature propagation** for uncorrelated inputs, combined relative standard uncertainty $u_r(y)$ and each input's **fractional variance share** $w_i$ obey:

$$
u_r(y) = \sqrt{\sum_{i=1}^m \left(s_i\,u_{r,i}\right)^2}, \qquad w_i\ (\%) = 100\,\frac{\left(s_i\,u_{r,i}\right)^2}{\sum_{j=1}^m \left(s_j\,u_{r,j}\right)^2}.
$$

### 1. Friis free-space received power uncertainty budget ($P_r = P_t G_t G_r (\lambda / (4\pi R))^2$)

At a synthesizer-locked carrier frequency (negligible wavelength uncertainty $u_r(\lambda) \approx 0$), taking logarithms gives $\ln P_r = \text{const} + \ln P_t + \ln G_t + \ln G_r - 2\ln R$, revealing exact elasticities:

$$
s_{P_t} = +1.0, \qquad s_{G_t} = +1.0, \qquad s_{G_r} = +1.0, \qquad s_R = -2.0,
$$

$$
u_r(P_r) = \sqrt{u_r(P_t)^2 + u_r(G_t)^2 + u_r(G_r)^2 + \left[-2.0\,u_r(R)\right]^2}.
$$

Examine the power of squared elasticity weighting: even though range $R$ is often measured to tighter nominal percentage precision ($\pm 3.0\%$) than antenna gains ($\pm 4.0\%$), range enters **squared** ($|s_R| = 2.0 \implies s_R^2 = 4\times$ variance amplification per percent squared!). Consequently, improving range measurement with a simple laser rangefinder slashes total link-budget uncertainty far more effectively than purchasing an ultra-expensive power meter!

### 2. Correlated errors and pre-compliance versus accredited EMC boundaries

When two inputs share a common calibration source—for example, calibrating both $G_t$ and $G_r$ against the same reference horn (creating positive covariance $u_{ij} > 0$)—first-order GUM must include explicit cross-covariance terms $+2 s_i s_j u_{ij}$ (otherwise quadrature underestimates true uncertainty!). Equally critical is regulatory honesty: an open-hardware NanoVNA, SDR, and near-field probe kit is an extraordinary **educational pre-compliance debugging instrument** for catching PCB slot antennas and return-path hot spots early, yet it **NEVER** substitutes for accredited semi-anechoic chambers, calibrated LISN networks, or legal **FCC / CISPR / CE / MIL-STD-461** compliance certification!

## Fully worked example

Evaluate open-hardware RF bench amortization, make-versus-buy breakeven volume, and the Friis link-budget GUM quadrature uncertainty ranking.

1. **Annualized open-hardware RF bench BOM charge ($C_{\mathrm{cap}} = 18{,}000\ \mathrm{CU}$, $r = 0.060$, $N = 8\ \mathrm{yr}$):**
   - Capital Recovery Factor:

$$
(1.060)^8 = 1.593848, \qquad \mathrm{CRF}(0.060, 8) = \frac{0.060 \times 1.593848}{1.593848 - 1} = 0.161036\ \mathrm{yr^{-1}}.
$$

   - Annualized capital charge:

$$
C_{\mathrm{ann}} = 18{,}000 \times 0.161036 = 2898.6\ \mathrm{CU/yr}.
$$

   *(Expanding to a $24{,}000\ \mathrm{CU}$ dual-port microwave/EMC teaching bench amortized at $r = 0.050$ over $N = 10\ \mathrm{yr}$ gives $\mathrm{CRF}(0.050, 10) = 0.129505$ and $C_{\mathrm{ann}} = 3108.1\ \mathrm{CU/yr}$.)*

2. **Levelized Cost per Experimental Run ($\mathrm{LCER}$) and breakeven utilization ($N_{\mathrm{BE}}$):**
   - Adding annual calibration-kit upkeep $C_{\mathrm{maint}} = 1200.0\ \mathrm{CU/yr}$ gives fixed annual cost $C_{\mathrm{fix}} = 2898.6 + 1200.0 = 4098.6\ \mathrm{CU/yr}$. With variable consumables $c_{\mathrm{var}} = 8.0\ \mathrm{CU/run}$ over $N_{\mathrm{runs}} = 150\ \mathrm{runs/yr}$:

$$
\mathrm{LCER} = \frac{4098.6}{150.0} + 8.0 = 27.32 + 8.0 = 35.32\ \mathrm{CU/run}.
$$

   - Against external shared RF lab rental fees of $p_{\mathrm{ext}} = 90.0\ \mathrm{CU/run}$, breakeven run volume is:

$$
N_{\mathrm{BE}} = \frac{4098.6}{90.0 - 8.0} = \frac{4098.6}{82.0} = 50.0\ \mathrm{runs/yr}.
$$

   At $150\ \mathrm{runs/yr}$ ($3\times$ breakeven), owning the open-hardware bench cuts per-experiment cost by more than $60\%$!

3. **GUM quadrature uncertainty budget and range variance share for Friis received power ($P_r \propto P_t G_t G_r / R^2$):**
   Given independent bench uncertainties $u_r(P_t) = 2.0\%$, $u_r(G_t) = 4.0\%$, $u_r(G_r) = 4.0\%$, and $u_r(R) = 3.0\%$:
   - Squared weighted variance terms:
     - Transmit power: $(1.0 \times 2.0)^2 = 4.00\ \%^2$.
     - TX antenna gain: $(1.0 \times 4.0)^2 = 16.00\ \%^2$.
     - RX antenna gain: $(1.0 \times 4.0)^2 = 16.00\ \%^2$.
     - Propagation range: $(-2.0 \times 3.0)^2 = 36.00\ \%^2$.
   - Combined relative standard uncertainty and fractional variance shares:

$$
u_r(P_r) = \sqrt{4.00 + 16.00 + 16.00 + 36.00} = \sqrt{72.00} = 8.485\%,
$$

$$
w_R = 100\,\frac{36.00}{72.00} = 50.00\%, \qquad w_{G_t} = w_{G_r} = 22.22\%, \qquad w_{P_t} = 5.56\%.
$$

   Range $R$ alone drives **$50.0\%$** of total received-power variance—making a laser rangefinder upgrade nearly $9\times$ more impactful than tightening transmitter power-sensor precision!

## Regimes, assumptions, and non-regulatory scope boundaries

Synthetic unitless currency ($\mathrm{CU}$) BOM models intentionally omit laboratory real-estate overhead, RF absorber room construction, institutional labor, and tax depreciation, and do NOT represent live commercial hardware vendor quotes. First-order GUM quadrature assumes small symmetric uncorrelated errors and requires Monte Carlo propagation or covariance matrices for near-threshold nonlinear circuits. All open-hardware bench concepts and economic figures in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational exercises (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no financial procurement advice, FCC/ITU RF transmitter authorization, CISPR/CE/MIL-STD-461 regulatory EMC compliance certification, medical-MRI SAR clearance, PE design stamp, university academic credit, or HR credentialing**.
