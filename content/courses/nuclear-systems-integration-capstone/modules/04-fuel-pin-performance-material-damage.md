# Fuel-Pin Performance & Material Damage

The fuel pin is the smallest unit where neutronics, thermal transport, and material degradation meet. A pin generates heat volumetrically, transfers it through a fuel matrix, a gap, and a cladding wall, and then into the coolant. At the same time, fast neutrons displace atoms in the cladding and fuel, and fission products change the fuel's dimensions and conductivity. This reading builds a steady-state radial conduction screen and a displacement-damage proxy. It does not attempt fuel-performance code validation.

## Radial conduction in series

For a steady-state cylindrical fuel pin with uniform volumetric heat generation, the temperature rise through each layer can be written as a thermal resistance multiplied by the linear heat rate. The coolant film gives

$$\Delta T_{\text{film}}=\frac{q'}{2\pi r_{\text{co}}h_{\text{film}}},$$

where $r_{\text{co}}$ is the cladding outer radius and $h_{\text{film}}$ is the convective coefficient based on the outer surface. The cladding wall gives

$$\Delta T_{\text{clad}}=\frac{q'\ln(r_{\text{co}}/r_{\text{ci}})}{2\pi k_{\text{clad}}},$$

where $r_{\text{ci}}$ is the cladding inner radius and $k_{\text{clad}}$ is the cladding thermal conductivity. The gap gives

$$\Delta T_{\text{gap}}=\frac{q'}{2\pi r_{\text{f}}h_{\text{gap}}},$$

where $r_{\text{f}}$ is the fuel outer radius and $h_{\text{gap}}$ is a gap conductance per unit area. The solid fuel gives

$$\Delta T_{\text{fuel}}=\frac{q'}{4\pi k_{\text{f}}},$$

for a uniform volumetric source with a zero-temperature-gradient boundary at the centerline. The centerline temperature is the sum:

$$T_{\text{cl}}=T_{\text{coolant}}+\Delta T_{\text{film}}+\Delta T_{\text{clad}}+\Delta T_{\text{gap}}+\Delta T_{\text{fuel}}.$$

The formula is a series-resistance model. Each term has the same units as a temperature because $q'$ has W/m and every denominator has W/(m·K). A common error is to use the fuel radius in the cladding term or the cladding radius in the gap term. The radii are not interchangeable; they encode the geometry of the heat flow.

The model assumes constant properties, perfect concentricity, no axial conduction, and no contact eccentricity. It also assumes that the gap conductance is known. In reality, gap conductance changes with burnup, fission-gas release, and pellet-cladding mechanical interaction. The capstone treats the gap as a declared input and varies it in sensitivity analysis.

## Linear heat rate and peaking

The linear heat rate is an average over a axial slice. A real pin has an axial cosine-like profile and a radial peaking factor. The capstone uses a declared `linear_heat_kW_m` as the local value at the screened elevation. It does not multiply by an implicit peaking factor unless that factor is listed in the ledger. This is a deliberate simplification: it prevents a student from hiding an extra factor inside a vague "hot spot" adjustment.

If a peak-to-average factor is supplied, it must be applied explicitly:

$$q'_{\text{peak}}=F_q q'_{\text{avg}}.$$

The resulting centerline temperature is then a peak estimate under the same radial model. The model still ignores azimuthal asymmetry and axial conduction, so the peak estimate is a screening value, not a design value.

## Displacement damage

Fast neutrons displace atoms from their lattice sites. A simple displacement-per-atom proxy is

$$\mathrm{dpa}=\Phi \sigma_d,$$

where $\Phi$ is the neutron fluence in particles per unit area and $\sigma_d$ is an effective displacement cross section in the same area units. If the fluence is given in n/cm² and the cross section in barns, convert the cross section with $1\ \text{barn}=10^{-24}\ \text{cm}^2$. The product is dimensionless. A more detailed model uses a damage energy and a Norgett-Robinson-Torrens factor, but the capstone does not need that fidelity.

Displacement damage is not the same as chemical damage. Helium production, hydrogen pickup, oxidation, and fission-product attack can degrade a material at doses where the dpa count alone looks modest. The capstone keeps those effects as qualitative review items, not as additional equations. The reason is that a quantitative proxy for one damage mode can create false confidence about another.

A swelling proxy might take the form

$$\frac{\Delta V}{V}=C\sqrt{\mathrm{dpa}},$$

with a declared coefficient $C$. The square-root dependence is a phenomenological fit, not a law. It is useful for showing that a small dpa uncertainty can produce a non-negligible dimensional uncertainty, but it cannot predict when a cladding will fail.

## Failure modes and review

Fuel-pin failure modes include centerline melting, cladding creep rupture, oxidation-driven wall thinning, hydride embrittlement, and pellet-cladding interaction. The capstone screens only the centerline temperature and a material-damage proxy. It explicitly excludes a failure criterion for the other modes. A candidate that passes the thermal screen can still be unacceptable for reasons the model does not represent.

The memo should therefore separate "screen passed" from "failure mode not evaluated." This is not pedantry. A design review that treats an unevaluated failure mode as acceptable because the thermal number is green is making an unsupported inference.

## Derivation

Consider a cylindrical shell of unit length with inner radius $r_i$ and outer radius $r_o$. Fourier's law in radial coordinates gives

$$q'=-2\pi r k\frac{dT}{dr}.$$

Separate variables and integrate from $r_i$ to $r_o$:

$$q'\int_{r_i}^{r_o}\frac{dr}{r}=-2\pi k\int_{T_i}^{T_o}dT.$$

The result is $q'\ln(r_o/r_i)=2\pi k(T_i-T_o)$, which rearranges to the cladding temperature drop. For the fuel, the heat generated inside radius $r$ is $q'(r/r_f)^2$ for a uniform source. Integrating Fourier's law from the centerline to the fuel surface gives the $q'/(4\pi k_f)$ term. The film and gap terms follow from Newton's law of cooling, $q''=h\Delta T$, with the appropriate area per unit length.

For displacement damage, the derivation is a counting argument. The number of displacements per atom is the number of displaced atoms per unit volume divided by the number of atoms per unit volume. For a thin target, the displacement rate is the neutron flux times a displacement cross section. Multiplying by irradiation time gives dpa. The approximation is that each neutron interaction produces a fixed effective number of stable displacements and that annealing is neglected.

## Fully worked example

A synthetic pin has $q'=18$ kW/m, coolant temperature 290 °C, $r_{\text{co}}=4.75$ mm, $r_{\text{ci}}=4.20$ mm, $k_{\text{clad}}=16$ W/(m·K), $h_{\text{gap}}=6000$ W/(m²·K), $r_{\text{f}}=4.10$ mm, $k_{\text{f}}=3.5$ W/(m·K), and $h_{\text{film}}=30000$ W/(m²·K). The temperature rises are:

$$\Delta T_{\text{film}}=\frac{18000}{2\pi(0.00475)(30000)}=20.10\ \text{K},$$

$$\Delta T_{\text{clad}}=\frac{18000\ln(4.75/4.20)}{2\pi(16)}=22.04\ \text{K},$$

$$\Delta T_{\text{gap}}=\frac{18000}{2\pi(0.00410)(6000)}=116.44\ \text{K},$$

$$\Delta T_{\text{fuel}}=\frac{18000}{4\pi(3.5)}=409.26\ \text{K}.$$

The sum is 567.84 K, so the centerline temperature is about 857.8 °C. The fuel term dominates, followed by the gap. A sensitivity study that halves the gap conductance adds about 116 K to the centerline, which is enough to cross a 900 °C screen. That is exactly the kind of finding the capstone wants: a screening conclusion that is sensitive to a poorly known interface parameter.

For damage, a fluence of $2.0\times10^{22}$ n/cm² and an effective displacement cross section of 3000 barns give

$$\mathrm{dpa}=2.0\times10^{22}\times3000\times10^{-24}=60.$$

With $C=0.01$, the swelling proxy is $0.01\sqrt{60}=0.07746$, or about 7.746% volumetric swelling. The number is small, but the exercise is about the bookkeeping and the stated limits, not about predicting a real cladding's life.

## Limits and review questions

The radial model is steady state and axisymmetric. It ignores axial conduction, azimuthal temperature variation, and temperature-dependent conductivity. The gap conductance is a declared constant. The dpa proxy ignores spectrum, annealing, and chemistry. The swelling proxy is illustrative. None of these models supports a fuel-qualification or licensing claim.

A reviewer should ask whether the centerline temperature used a peak or average linear heat rate, whether the gap conductance is consistent with the burnup state, whether the dpa cross section matches the neutron spectrum, and whether any unevaluated failure mode could dominate the conclusion. If the answer is "not evaluated," the memo must say so plainly.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-doe-material-science` — DOE Fundamentals Handbook — Material Science, Volume 1 (DOE-HDBK-1017/1-93), U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1017-93_VOL1.pdf
- `nsic-doe-thermodynamics-heat-transfer` — DOE Fundamentals Handbook — Thermodynamics, Heat Transfer, and Fluid Flow, Volume 1, U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1012-92_VOL1.pdf
- `nsic-iaea-nuclear-energy` — IAEA — What is Nuclear Energy? The Fundamentals of Nuclear Power, International Atomic Energy Agency. https://www.iaea.org/newscenter/news/what-is-nuclear-energy-the-fundamentals-of-nuclear-power
