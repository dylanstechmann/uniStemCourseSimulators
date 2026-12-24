# Neutronics, Reactivity & Burnup

A nuclear system integration study needs a neutron ledger that is honest about its level of approximation. The goal is not to reproduce a lattice code. The goal is to connect multiplication, reactivity, and fuel depletion to the thermal and material ledgers in a way that a reviewer can audit. This reading develops a six-factor screening model, converts multiplication into reactivity, and relates power to burnup and fuel consumption. All examples are synthetic teaching values.

## The six-factor bridge

The six-factor formula writes the infinite multiplication factor as

$$k_\infty=\eta f p \varepsilon,$$

where $\eta$ is the fission-neutron yield per neutron absorbed in fuel, $f$ is the thermal utilization, $p$ is the resonance escape probability, and $\varepsilon$ is the fast-fission factor. A finite core adds fast and thermal non-leakage probabilities,

$$k_{\text{eff}}=k_\infty P_{\text{FNL}}P_{\text{TNL}}.$$

Each factor is a ratio, so each is dimensionless. The formula is a product of competing physics, not a sequence of independent knobs. Increasing enrichment tends to raise $\eta$ and $f$ but can change the resonance escape and leakage balance. Adding moderator can improve $p$ and thermal utilization while increasing leakage from a smaller core. The capstone uses the formula to show these trade-offs, not to certify a critical core.

For a first estimate, choose factors from a declared reference case and vary one at a time. Record the reference values, the perturbation, and the resulting change in $k_{\text{eff}}$. If a small change in one factor produces a large change in the conclusion, that factor deserves a better model or a wider uncertainty band. If the conclusion is insensitive, a coarse value may be adequate for the screening study.

## Reactivity and its units

Reactivity is defined by

$$\rho=\frac{k_{\text{eff}}-1}{k_{\text{eff}}}.$$

It is dimensionless, but reactor physics commonly reports it in percent, per cent mille (pcm), or dollars. One pcm is $10^{-5}$ in $\rho$. A dollar is $\rho/\beta_{\text{eff}}$, where $\beta_{\text{eff}}$ is the effective delayed-neutron fraction. A positive reactivity means the chain reaction tends to grow; a negative reactivity means it tends to decrease. The equation does not by itself say whether the growth is fast or slow, because the time scale depends on delayed neutrons, prompt generation time, and feedback.

A useful habit is to keep $k_{\text{eff}}$, $\rho$, pcm, and dollars in adjacent columns. Converting once and then using the converted value prevents unit drift. For example, $k_{\text{eff}}=1.0025$ gives $\rho=(1.0025-1)/1.0025=0.0024938$, or 249.38 pcm. If $\beta_{\text{eff}}=0.0065$, the same reactivity is 0.3837 dollars. The dollar value is not a safety limit; it is a normalized scale that helps compare cases with different delayed fractions.

## Burnup and fuel consumption

Burnup is the thermal energy released per unit mass of heavy metal,

$$\mathrm{BU}=\frac{P_{\text{th}}\Delta t}{M_{\text{HM}}}.$$

The usual engineering unit is megawatt-days per kilogram of heavy metal (MWd/kgHM). A core that produces 900,000 MWd of thermal energy from 30 t of heavy metal has a burnup of $900000/30000=30$ MWd/kgHM. That is a cycle-average value. It does not tell you the local burnup in a hot pin, the plutonium inventory, or the decay heat at discharge. Those require a depletion calculation and a cooling history.

Energy per fission provides a bridge from burnup to the number of fissions. Taking about 200 MeV per fission and $1.602\times10^{-13}$ J/MeV, one fission releases about $3.204\times10^{-11}$ J. One MWd is $8.64\times10^{10}$ J, so one MWd corresponds to about $2.697\times10^{21}$ fissions. Multiplying by the mass of uranium-235 per nucleus, about $235\times1.6605\times10^{-27}$ kg, gives roughly 1.05 g of U-235 consumed per MWd for a pure U-235 system. Real fuel includes U-238, plutonium, and parasitic captures, so this is a lower-bound bookkeeping estimate, not an inventory code.

The capstone uses the estimate to check orders of magnitude. If a claimed U-235 consumption is ten times the value implied by the declared burnup and heavy-metal mass, the ledger has a unit or definition error. It does not use the estimate to declare a fuel cycle feasible.

## Feedback and depletion proxies

Reactivity feedback couples the neutron ledger to the thermal and material ledgers. A negative fuel-temperature coefficient means that a temperature increase tends to reduce reactivity. A positive void coefficient means that increased void tends to increase reactivity. The sign and magnitude are design- and state-dependent. The capstone uses simple linear proxies,

$$\rho_{\text{feedback}}=\alpha_T(T-T_0)+\alpha_v(v-v_0),$$

with declared coefficients and reference states. The proxy is useful for sensitivity analysis, not for transient safety analysis. It cannot capture spatial effects, delayed feedback, or nonlinear mechanisms.

Depletion changes the fuel composition. A simple proxy tracks the fraction of initial fissile material consumed and the accumulation of a fictitious absorber. The proxy is deliberately not a real burnup chain. It shows that a reactivity reserve must be allocated over the cycle, and that the end-of-cycle state is not the beginning-of-cycle state. A reviewer should ask whether the reported excess reactivity is sufficient for the declared cycle and whether the depletion proxy is consistent with the burnup ledger.

## Derivation

Start from the definition of multiplication for an infinite medium. Each generation produces $k_\infty$ neutrons per neutron lost. The four factors represent the stages from fission yield to thermal absorption, and their product follows from multiplying the conditional probabilities. Adding leakage multiplies by the probability that a fast neutron is not lost during slowing down and the probability that a thermal neutron is not lost while diffusing. The result is the six-factor formula.

To derive the reactivity conversion, set $k_{\text{eff}}=1+\delta$. Then

$$\rho=\frac{1+\delta-1}{1+\delta}=\frac{\delta}{1+\delta}.$$

For small $\delta$, $\rho\approx\delta$. The exact form matters when $\delta$ is not small, but the sign and order of magnitude are clear. The pcm conversion multiplies by $10^5$, and the dollar conversion divides by $\beta_{\text{eff}}$. Each conversion is a definition, not a new physical model.

For burnup, divide the integrated thermal energy by the heavy-metal mass. The result is an average. To connect it to fissions, divide the energy by the energy per fission and multiply by the mass per nucleus. The chain of unit conversions is the derivation. The approximation enters when one assumes a single fission energy and ignores the actual isotopic mixture.

## Fully worked example

A synthetic core has $\eta=1.90$, $f=0.72$, $p=0.78$, $\varepsilon=1.04$, $P_{\text{FNL}}=0.96$, and $P_{\text{TNL}}=0.97$. The infinite multiplication is

$$k_\infty=1.90\times0.72\times0.78\times1.04=1.1097,$$

and the effective multiplication is

$$k_{\text{eff}}=1.1097\times0.96\times0.97=1.0334.$$

The reactivity is $\rho=(1.0334-1)/1.0334=0.032295$, or 3229.5 pcm. With $\beta_{\text{eff}}=0.0065$, that is 4.97 dollars. A 30 t heavy-metal core producing 900,000 MWd has a burnup of 30 MWd/kgHM. The approximate U-235 consumption is $900000\times0.001052=946.8$ kg. If the initial fuel contained 1350 kg of U-235, the simple bookkeeping leaves about 403 kg before accounting for conversion, tails, and parasitic capture. These are screening numbers, not a depletion prediction.

A feedback example uses $\alpha_T=-2.5$ pcm/K and a 40 K temperature rise. The reactivity change is $-100$ pcm. If the initial excess reactivity was 3229.5 pcm, the thermal feedback consumes about 3.1% of it. That comparison is useful for prioritizing which feedback deserves a better model.

## Limits and review questions

The six-factor model is a point or spatially collapsed approximation. It does not resolve flux shape, control-rod worth, or local peaking. The burnup estimate assumes a constant power and a single fission energy. The feedback proxy assumes linearity and a fixed reference state. None of these is adequate for licensing, operation, or safety analysis. The capstone uses them to practice integration and uncertainty accounting.

A reviewer should ask four questions. Which factor dominates the uncertainty in $k_{\text{eff}}$? Is the reactivity reported in a consistent unit? Does the burnup denominator use heavy metal rather than total fuel mass? Does the depletion proxy preserve mass and energy bookkeeping? If the answer to any question is unclear, the neutron ledger is not ready to support a design-review memo.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-doe-nuclear-physics-v1` — DOE Fundamentals Handbook — Nuclear Physics and Reactor Theory, Volume 1, U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL1.pdf
- `nsic-doe-reactor-theory-v2` — DOE Fundamentals Handbook — Nuclear Physics and Reactor Theory, Volume 2, U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL2.pdf
- `nsic-mit-ocw-22-02` — MIT OCW 22.02 — Introduction to Applied Nuclear Physics, Massachusetts Institute of Technology OpenCourseWare. https://ocw.mit.edu/courses/22-02-introduction-to-applied-nuclear-physics-spring-2012/
