# Fuel-Cycle Mass Balance, Burnup & Waste Proxy

The fuel cycle is often treated as a separate course, but an integration capstone needs a mass ledger that connects reactor operation to feed, product, tails, and a waste proxy. This reading keeps the scope deliberately narrow: feed/product/tails mass balance, burnup, decay heat, and an activity proxy. It does not design an enrichment cascade, provide a reprocessing recipe, evaluate safeguards, or classify waste. Those are different technical and institutional systems.

## Feed, product, and tails

For a two-stream separation with feed mass $F$, product mass $P$, and tails mass $W$, conservation of mass gives

$$F=P+W.$$

Conservation of the isotope of interest gives

$$F x_f=P x_p+W x_w,$$

where $x_f$, $x_p$, and $x_w$ are the feed, product, and tails assays as fractions. Solving the two equations for the product mass gives

$$P=F\frac{x_f-x_w}{x_p-x_w},$$

and the tails mass is $W=F-P$. The equations are exact for a binary mixture with no losses. Real facilities have holdup, withdrawal losses, and multiple components, so the capstone treats the result as a mass-balance screen.

The feed factor for a desired product mass is

$$\frac{F}{P}=\frac{x_p-x_w}{x_f-x_w}.$$

This ratio is a useful measure of how much feed is required per unit product. It is not the separative work, which depends on the value function and the stage design. The capstone deliberately avoids separative work because it would drift into cascade design, which is outside the declared boundary.

A mass-balance closure residual is

$$\varepsilon_m=F-P-W.$$

For exact arithmetic, the residual is zero to floating-point precision. A nonzero residual larger than a declared tolerance indicates a transcription or unit error. The residual should be reported even when it is zero, because a silent zero is not evidence that the ledger was checked.

## Burnup and fuel consumption

Burnup is thermal energy per unit heavy-metal mass,

$$\mathrm{BU}=\frac{P_{\text{th}}\Delta t}{M_{\text{HM}}}.$$

The denominator is heavy metal, not total fuel mass. If the fuel includes oxygen or other non-metal mass, using total mass understates burnup. The capstone's synthetic data label heavy metal explicitly.

The approximate fissile mass consumed follows from the energy per fission. One MWd is $8.64\times10^{10}$ J. At about 200 MeV per fission, this is $2.697\times10^{21}$ fissions. For U-235, the mass per nucleus is about $3.903\times10^{-25}$ kg, so one MWd consumes about 1.052 g (0.001052 kg) of U-235 in a pure U-235 system. The result is a bookkeeping estimate, not a depletion calculation. It ignores conversion, parasitic capture, and the buildup of plutonium.

The integration study uses the estimate to check consistency. A fuel-cycle row that claims a burnup of 30 MWd/kgHM and a heavy-metal mass of 30 t implies 900,000 MWd. If the reported fissile consumption is about 947 kg, the order of magnitude is consistent with the simple estimate. If it is 9.47 t, the ledger is wrong by a factor of ten.

## Decay heat and activity proxy

After discharge, the fuel's decay heat and activity decrease with cooling time. A simple screening model treats the inventory as a single effective radionuclide with half-life $T_{1/2}$:

$$A(t)=A_0e^{-\ln2\,t/T_{1/2}}.$$

The decay-heat proxy is

$$P_{\text{proxy}}=A(t)E_{\text{decay}}N_{\text{decay}}\times1.602\times10^{-13}\ \text{W},$$

where $E_{\text{decay}}$ is in MeV and $N_{\text{decay}}$ is a multiplicity. The scale is arbitrary. The proxy is useful for comparing cooling times and inventories, not for predicting a real assembly's decay heat.

A waste proxy might be the activity per unit heavy metal,

$$a(t)=\frac{A(t)}{M_{\text{HM}}}.$$

Again, this is not a waste classification. Waste classification depends on radionuclide inventory, concentration limits, chemical form, packaging, and regulation. The capstone uses the proxy only to show how a mass balance and a decay model combine.

## The boundary between fuel cycle and reactor

The reactor ledger tracks power, burnup, and decay heat at shutdown. The fuel-cycle ledger tracks feed, product, tails, and the discharged inventory. The interface is the discharged fuel mass, its burnup, and its cooling time. If the reactor ledger reports 30 t of heavy metal at 30 MWd/kgHM, the fuel-cycle ledger must use the same 30 t and the same burnup. A mismatch is an integration error, even if each ledger is internally consistent.

The capstone's fuel-cycle CSV provides feed assays, product assays, tails assays, burnup, heavy-metal mass, specific activity, cooling time, half-life, and decay energy. The student computes product and tails mass, closure, burnup energy, activity after cooling, and a decay-heat proxy. The exercise does not ask for an enrichment cascade design or a repository performance assessment.

## Derivation

Start with the two conservation equations. Subtract $x_w$ times the total mass equation from the isotope equation:

$$F x_f-F x_w=P x_p+W x_w-(P+W)x_w=P(x_p-x_w).$$

Divide by $x_p-x_w$ to obtain the product mass. The tails mass follows from total mass conservation. The feed factor follows by dividing $F$ by $P$. The derivation assumes binary assays and no losses. If there are multiple isotopes, the same idea applies component by component, but the capstone does not attempt a multicomponent separation model.

For burnup, integrate constant thermal power over the irradiation time and divide by heavy-metal mass. For the fissile consumption estimate, divide the integrated energy by the energy per fission, multiply by the mass per nucleus, and convert units. For the activity proxy, integrate the radioactive decay law from the discharge activity. The exponential follows from the first-order decay equation $dA/dt=-\lambda A$.

## Fully worked example

A synthetic fuel-cycle row has $F=1000$ kg, $x_f=0.0071$, $x_p=0.045$, and $x_w=0.0025$. The product mass is

$$P=1000\frac{0.0071-0.0025}{0.045-0.0025}=108.235\ \text{kg}.$$

The tails mass is $W=1000-108.235=891.765$ kg, and the closure residual is zero. The feed factor is $1000/108.235=9.239$ kg feed per kg product. For a 100 kg product requirement, the feed would be 923.9 kg.

A 30 t heavy-metal core at 30 MWd/kgHM has 900,000 MWd of burnup energy. The approximate U-235 consumption is $900000\times0.001052=946.8$ kg. If the initial U-235 inventory was 1350 kg, the simple bookkeeping leaves about 403 kg. This is not a depletion prediction; it is a consistency check.

For the waste proxy, take a specific activity of $2.5\times10^9$ Bq/kg, 30 t of heavy metal, a 30-day cooling time, and a 30-day effective half-life. The activity at discharge is $2.5\times10^9\times30000=7.5\times10^{13}$ Bq. After one half-life, it is $3.75\times10^{13}$ Bq. With a 0.8 MeV decay energy and unit multiplicity, the decay-heat proxy is

$$3.75\times10^{13}\times0.8\times1.602\times10^{-13}=4.806\ \text{W}.$$

The number is synthetic and the scale is arbitrary. Its value is in the chain of unit conversions and the explicit cooling time.

## Limits and review questions

The mass balance is binary and lossless. The burnup estimate uses a single fission energy and a single fissile isotope. The activity proxy uses one effective half-life and an arbitrary decay energy. The waste proxy is not a classification. The capstone excludes cascade design, reprocessing, safeguards, weapons-related material, and repository performance.

A reviewer should ask whether the assays are mass fractions or atom fractions, whether the heavy-metal mass is consistent with the burnup denominator, whether the cooling time is measured from discharge, and whether the activity proxy is being presented as a classification. If the last answer is yes, the memo has crossed the boundary and must be corrected.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-doe-nuclear-physics-v1` — DOE Fundamentals Handbook — Nuclear Physics and Reactor Theory, Volume 1, U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL1.pdf
- `nsic-iaea-nuclear-energy` — IAEA — What is Nuclear Energy? The Fundamentals of Nuclear Power, International Atomic Energy Agency. https://www.iaea.org/newscenter/news/what-is-nuclear-energy-the-fundamentals-of-nuclear-power
- `nsic-nrc-reactor-concepts` — NRC Students — Nuclear Reactor Concepts, U.S. Nuclear Regulatory Commission. https://www.nrc.gov/reading-rm/basic-ref/students.html
