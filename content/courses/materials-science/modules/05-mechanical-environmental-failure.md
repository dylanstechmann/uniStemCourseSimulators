# Mechanical failure, environmental degradation and fracture links

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All components, stress–strain curves, flaws, environments and numerical values are synthetic fictional teaching models. They provide no fatigue-life prediction, fracture-life guarantee, corrosion-compatibility judgement or approval for real service.

## 1. Separating mechanical descriptors from component failure mechanisms

Failure analysis separates intrinsic material response under stated test conditions from component performance under geometry and constraint. **Stiffness** ($E$) measures elastic resistance to reversible strain; **strength** ($\sigma_y$ or $\sigma_{\text{UTS}}$) measures stress capacity against yielding or instability; **ductility** measures plastic elongation or area reduction before fracture; and **toughness** measures energy absorbed prior to fracture under a specified loading mode. Hardness is an indentation resistance metric that cannot substitute for fracture toughness. Full beam, torsion, and multiaxial stress derivations belong to Statics & Mechanics of Materials and are linked rather than duplicated here.

Under uniaxial tension, elastic energy stored per unit volume up to yield is the **modulus of resilience** $U_r = \sigma_y^2 / (2E)$, whereas the total area under an engineering stress–strain curve defines a tensile **toughness proxy** $U_T = \int_0^{\varepsilon_f} \sigma\,\mathrm{d}\varepsilon$. Model a fictional curve rising linearly to $200\text{ MPa}$ at strain $0.010$ followed by a flat plateau at $200\text{ MPa}$ from strain $0.010$ to $0.030$. Because $1\text{ MPa} \times 1 = 1\text{ MJ/m}^3$:

$$U_T = \frac{1}{2}(200)(0.010) + 200(0.030 - 0.010) = 1.0 + 4.0 = \mathbf{5.0\text{ MJ/m}^3}$$

This scalar proxy is valid only for smooth uniaxial tension at the declared rate and temperature; it does not predict notched impact energy or plane-strain fracture toughness $K_{Ic}$.

## 2. First-principles derivations: Griffith–Irwin fracture, fatigue, and creep

### A. Griffith energy balance and Irwin stress-intensity equivalence

Real brittle solids fracture at stresses two to three orders of magnitude below theoretical cohesive strength $\sigma_{\text{th}} \approx E / 10$ because microscopic flaws concentrate local stress. Griffith analyzed a large thin elastic plate (thickness $B$, effective modulus $E' = E$ in plane stress or $E/(1 - \nu^2)$ in plane strain) carrying remote tensile stress $\sigma$ and containing a sharp central through-crack of total length $2a$ (half-length $a$). Opening the crack relaxes elastic strain energy in an elliptical zone of area $\sim \pi a^2$ while creating two new free surfaces of total area $4 B a$ with specific surface energy $\gamma_s$. The total potential-energy change per unit thickness is:

$$\Pi(a) = -\frac{\pi \sigma^2 a^2}{E'} + 4 \gamma_s a$$

Crack propagation becomes energetically spontaneous when the mechanical **strain-energy release rate** $G \equiv -\frac{1}{2}\frac{\partial \Pi_{\text{el}}}{\partial a}$ reaches the surface creation resistance $2\gamma_s$ (equivalently $\mathrm{d}\Pi / \mathrm{d}a = 0$):

$$\frac{\mathrm{d}\Pi}{\mathrm{d}a} = -\frac{2\pi \sigma^2 a}{E'} + 4\gamma_s = 0 \implies \sigma_f = \sqrt{\frac{2 E' \gamma_s}{\pi a}}$$

For a fictional brittle glass plate under plane stress with $E = 70.0\text{ GPa}$ ($7.0 \times 10^{10}\text{ Pa}$), $\gamma_s = 1.00\text{ J/m}^2$, and central crack half-length $a = 50.0\,\mu\text{m}$ ($5.0 \times 10^{-5}\text{ m}$):

$$\sigma_f = \sqrt{\frac{2 \times 7.0 \times 10^{10} \times 1.00}{\pi \times 5.0 \times 10^{-5}}} = 2.9854 \times 10^7\text{ Pa} \approx \mathbf{29.85\text{ MPa}}$$

In metals and polymers, localized crack-tip plasticity absorbs far more work per unit area ($\gamma_p \gg \gamma_s$), motivating the Irwin–Orowan critical release rate $G_c = 2(\gamma_s + \gamma_p)$. Irwin connected this energy balance directly to the local Mode-I crack-tip singular stress field $\sigma_{ij}(r,\theta) = \frac{K_I}{\sqrt{2\pi r}} f_{ij}(\theta)$ via the **stress intensity factor** $K_I$:

$$K_I = Y \sigma \sqrt{\pi a}, \qquad G = \frac{K_I^2}{E'}, \qquad K_{Ic} = \sqrt{E' G_{Ic}}$$

Here $Y$ is a dimensionless geometry factor ($Y = 1.00$ for a central crack in an infinite plate; $Y \approx 1.12$ for a shallow edge crack). For fictional inputs $Y = 1.12$, $\sigma = 150\text{ MPa}$, and $a = 0.0020\text{ m}$:

$$K_I = 1.12 \times 150 \times \sqrt{\pi \times 0.0020} = \mathbf{13.317\dots\text{ MPa}\sqrt{\text{m}}}$$

Linear-elastic fracture mechanics (LEFM) remains valid only under **small-scale yielding**, where the crack-tip plastic-zone radius $r_p$ is much smaller than crack length $a$, remaining ligament $(W - a)$, and plate thickness $B$:

$$r_p \approx \frac{1}{2\pi}\left(\frac{K_I}{\sigma_y}\right)^2 \quad (\text{plane stress}), \qquad B,\ a \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2 \quad (\text{plane-strain constraint bound})$$

Thin sheets lose triaxial constraint and exhibit higher apparent toughness ($K_c > K_{Ic}$), while extensive yielding invalidates $K_I$ and requires elastic–plastic parameters ($J$-integral or CTOD).

### B. Cyclic fatigue: Palmgren–Miner accumulation and Paris crack growth

Repeated cyclic loading initiates and propagates cracks at stress amplitudes well below $\sigma_y$. For variable-amplitude blocks of $n_i$ applied cycles at stress level $i$ having modeled baseline cycles-to-failure $N_i$, the linear **Palmgren–Miner damage sum** is:

$$D = \sum_i \frac{n_i}{N_i}$$

With fictional $n_1 = 20{,}000$, $N_1 = 100{,}000$, $n_2 = 300{,}000$, and $N_2 = 1{,}000{,}000$, $D = 0.20 + 0.30 = \mathbf{0.50}$. Because $D$ ignores load-sequence overload retardation, residual stresses, and environment, $D < 1$ never guarantees survival and no safe-life prediction is made here.

Once a macroscopic crack exists, stable Stage-II cyclic propagation follows the empirical **Paris–Erdogan power law** driven by stress-intensity range $\Delta K = Y\,\Delta\sigma\sqrt{\pi a}$:

$$\frac{\mathrm{d}a}{\mathrm{d}N} = C (\Delta K)^m = C \left(Y\,\Delta\sigma\sqrt{\pi a}\right)^m$$

For constant $Y$, $\Delta\sigma$, and $m \ne 2$, separating variables and integrating from initial flaw size $a_0$ to critical flaw size $a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma_{\max}}\right)^2$ gives a conceptual propagation-cycle scaling:

$$N_{\text{prop}} = \frac{1}{C (Y\,\Delta\sigma\sqrt{\pi})^m \left(\frac{m}{2} - 1\right)}\left(\frac{1}{a_0^{\frac{m}{2} - 1}} - \frac{1}{a_c^{\frac{m}{2} - 1}}\right)$$

Because typically $m \approx 3\text{–}4$ in metals, $N_{\text{prop}}$ is dominated by initial flaw size $a_0$ and scales sharply with stress range ($\propto \Delta\sigma^{-m}$).

### C. Elevated-temperature creep constitutive scaling

At homologous temperatures $T / T_m \gtrsim 0.4$, sustained stress produces time-dependent plastic strain passing through primary (hardening-dominated), secondary (minimum steady-state rate $\dot{\varepsilon}_s$), and tertiary (necking/cavitation acceleration) stages. Steady-state creep combines a stress power law, grain-size scaling, and thermal activation:

$$\dot{\varepsilon}_s = A \left(\frac{\sigma}{G}\right)^n \left(\frac{b}{d}\right)^p \exp\!\left(-\frac{Q_c}{R T}\right)$$

Different microscopic transport paths govern distinct $(n, p, Q_c)$ regimes: dislocation-climb power-law creep ($n \approx 3\text{–}8$, $p = 0$, $Q_c \approx Q_{\text{lattice}}$), Nabarro–Herring lattice-diffusion creep ($n = 1$, $p = 2$, $Q_c \approx Q_{\text{lattice}}$), and Coble grain-boundary diffusion creep ($n = 1$, $p = 3$, $Q_c \approx Q_{\text{gb}}$). Estimating a secant rate $(\varepsilon_2 - \varepsilon_1)/(t_2 - t_1)$ from two sparse points cannot distinguish primary transient decay from true steady-state $\dot{\varepsilon}_s$ or predict rupture time.

## 3. Quantitative fracture, fatigue, creep, and environmental failure comparison

| Failure mechanism | Governing scaling relation | Dominant microstructural lever | Characteristic hazard | Key model validity limit |
| --- | --- | --- | --- | --- |
| Brittle fracture (Griffith / LEFM) | $\sigma_f = \sqrt{2 E' \gamma_s / (\pi a)}$; $K_I = Y\sigma\sqrt{\pi a}$ | Flaw size $a$, fracture toughness $K_{Ic}$ | Sudden unstable fast fracture | Fails when $r_p$ violates small-scale yielding |
| High-cycle fatigue (S–N / Miner) | $D = \sum n_i / N_i$ | Surface finish, notches, residual stress | Sub-yield crack initiation | Linear sum misses load-sequence effects |
| Fatigue crack propagation (Paris) | $\mathrm{d}a/\mathrm{d}N = C(\Delta K)^m$ | Initial flaw $a_0$, crack closure | Exponential acceleration as $a \to a_c$ | Invalid below threshold $\Delta K_{\text{th}}$ or near $K_{Ic}$ |
| Power-law dislocation creep | $\dot{\varepsilon}_s \propto \sigma^n \exp(-Q_L / RT)$ ($n = 3\text{–}8$) | Precipitates, solutes, high $T_m$ | Tertiary cavitation and rupture | Breaks down at high $\sigma$ (power-law breakdown) |
| Diffusional creep (N–H / Coble) | $\dot{\varepsilon}_s \propto \sigma d^{-2}$ or $\sigma d^{-3}$ | Large grain size $d$ suppresses rate | Fine grains worsen high-$T$ creep | Competes with grain-boundary sliding |
| Galvanic / localized corrosion | $i_a = i_c (A_c / A_a)$; conditional passivity | Film stability, chloride, shielded crevices | Pits act as sharp crack starters ($a_0$) | Passive films are conditional, never immune |

## 4. Environmental coupling, failure modes, and evidence limits

1. **Corrosion–mechanics synergy:** Galvanic coupling requires electronic contact plus an ionic electrolyte path, and a small anode paired with a large cathode amplifies local anodic dissolution dramatically (quantified in Lesson 13). Passivating oxide films reduce uniform attack under specific potential–pH windows, yet chloride breakdown (**pitting**) or occluded deposit/gasket chemistry (**crevice corrosion**) forms sharp local cavities that raise $K_I$ and seed stress-corrosion cracking (SCC) or corrosion fatigue.
2. **Missing flaw or cycle records remain unknown:** An uninspected component does not have $a = 0$; an untested cyclic spectrum does not have $D = 0$; and observing attack beneath a gasket supports a crevice-corrosion hypothesis rather than an automatic root-cause verdict.
3. **Strict non-operational boundaries:** Every toughness area, Miner index, stress intensity, creep rate, and corrosion scenario here is a fictional classroom audit. No fatigue testing procedure, fracture certification, real component-life prediction, standard-specific compliance, or material approval is provided.

The existing [MIT Classical Mechanics](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/) record is a prerequisite link only, and the [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) serves as a link-only materials comparator. Elastic–plastic fracture mechanics, full S–N statistical fitting, and experimental corrosion procedures are deferred.
