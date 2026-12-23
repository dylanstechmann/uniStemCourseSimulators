# Mixing, shear, and scale-up

When a stirred culture moves to a larger vessel, the volume, flow paths, and distance between the impeller and vessel wall all change. Geometric similarity keeps selected shape ratios fixed, but it does not keep fluid motion or the cell environment identical. Scale-up therefore begins by identifying the process outcome that must be protected, then choosing measurements and a comparison criterion that speak to it.

## One criterion cannot preserve every condition

Four standard hydrodynamic quantities describe different parts of the stirred-vessel environment for an impeller of diameter $D$ turning at rotational frequency $N$ ($\mathrm{rev\,s^{-1}}$) in liquid of volume $V$, density $\rho$, and dynamic viscosity $\mu_f$:

$$
\begin{aligned}
u_{\mathrm{tip}} &= \pi N D && \text{(impeller tip speed, }\mathrm{m\,s^{-1}}\text{)}, \\[4pt]
P &= N_p\,\rho N^3 D^5, \qquad \frac{P}{V} = \frac{N_p\,\rho N^3 D^5}{V} && \text{(turbulent power and power per volume, }\mathrm{W\,m^{-3}}\text{)}, \\[4pt]
\mathrm{Re} &= \frac{\rho N D^2}{\mu_f} && \text{(impeller Reynolds number, dimensionless)}, \\[4pt]
t_{\mathrm{mix}} &= \frac{\theta_m}{N} && \text{(turbulent mixing time, }\mathrm{s}\text{)}.
\end{aligned}
$$

- **Impeller tip speed**, $u_{\mathrm{tip}} = \pi N D$, is the speed at the impeller edge, where $N$ is rotations per time and $D$ is impeller diameter. It can be relevant to local velocity and stress near the impeller, but says little by itself about how quickly the whole vessel mixes.
- **Power per volume**, $P/V$, is a bulk energy-input measure. It is often used to compare mixing intensity, but the same average input does not imply the same local dissipation, gas dispersion, or oxygen transfer.
- **Reynolds number**, $\mathrm{Re} = \rho N D^2/\mu_f$, compares inertial and viscous effects for density $\rho$ and dynamic viscosity $\mu_f$. It helps identify a flow regime (typically turbulent for $\mathrm{Re} \gtrsim 10^4$); equal Reynolds number alone does not imply equal gas transfer or cell exposure. For example, a vessel with $\rho = 1000\ \mathrm{kg\,m^{-3}}$, $N = 0.80\ \mathrm{s^{-1}}$, $D = 0.10\ \mathrm{m}$, and $\mu_f = 0.001\ \mathrm{Pa\cdot s}$ gives $\mathrm{Re} = (1000)(0.80)(0.10)^2 / 0.001 = 8{,}000$.
- **Mixing time**, $t_{\mathrm{mix}}$, describes how long a tracer or concentration difference takes to fall within a stated tolerance ($\theta_m = N t_{\mathrm{mix}}$ is approximately constant only in fully turbulent, geometrically similar vessels). Its value depends on where the tracer is introduced and observed, the tolerance, and the measurement method.

For geometrically similar vessels with a fixed impeller-to-vessel ratio ($D/T = \text{const}$, $H/T = \text{const}$), liquid volume scales with the cube of a characteristic linear scale factor $\lambda$:

$$
\lambda = \frac{D_2}{D_1} = \left(\frac{V_2}{V_1}\right)^{1/3}, \qquad V \propto D^3.
$$

Substituting $V \propto D^3$ into the turbulent power relation (with constant $\rho$, $\mu_f$, $N_p$, and $\theta_m$) reveals that every transport metric scales with a distinct pair of exponents on $N$ and $D$:

$$
\begin{aligned}
\frac{(P/V)_2}{(P/V)_1} &= \left(\frac{N_2}{N_1}\right)^3 \lambda^2, &
\frac{u_{\mathrm{tip},2}}{u_{\mathrm{tip},1}} &= \left(\frac{N_2}{N_1}\right) \lambda, \\[6pt]
\frac{\mathrm{Re}_2}{\mathrm{Re}_1} &= \left(\frac{N_2}{N_1}\right) \lambda^2, &
\frac{t_{\mathrm{mix},2}}{t_{\mathrm{mix},1}} &= \left(\frac{N_2}{N_1}\right)^{-1}.
\end{aligned}
$$

Because these four relations demand incompatible speed laws ($N_2/N_1 = \lambda^{-2/3}$ for constant $P/V$, $\lambda^{-1}$ for constant tip speed, $\lambda^{-2}$ for constant $\mathrm{Re}$, and $1$ for constant mixing time), no single rotational speed $N_2$ can keep more than one criterion invariant when $\lambda > 1$.

If the volume grows by a factor of $100$, the length and impeller diameter grow by $\lambda = 100^{1/3} \approx 4.64$. Even with that simple geometry, choosing constant tip speed requires the larger vessel to turn more slowly than choosing constant power per volume. Under the idealized turbulent relation $P = N_p \rho N^3 D^5$ with the same power number $N_p$, constant $P/V$ instead gives $N \propto D^{-2/3}$. The two criteria therefore lead to different rotational speeds and different values of the other transport quantities.

**Worked comparison.** Suppose a geometrically similar vessel is scaled from $V_1 = 2\ \mathrm{L}$ to $V_2 = 200\ \mathrm{L}$, and fluid density and power number are treated as constant:

$$
\begin{aligned}
\lambda &= \left(\frac{200\ \mathrm{L}}{2\ \mathrm{L}}\right)^{1/3} = 100^{1/3} \approx 4.6416, \\[6pt]
\text{Constant tip speed:}\quad
  \frac{N_2}{N_1} &= \frac{1}{\lambda} = 100^{-1/3} \approx 0.2154, \qquad
  \frac{(P/V)_2}{(P/V)_1} = \lambda^{-1} \approx 0.2154, \\[6pt]
\text{Constant } P/V\text{:}\quad
  \frac{N_2}{N_1} &= \lambda^{-2/3} = 100^{-2/9} \approx 0.3594, \qquad
  \frac{u_{\mathrm{tip},2}}{u_{\mathrm{tip},1}} = \lambda^{1/3} = 100^{1/9} \approx 1.6681.
\end{aligned}
$$

At constant tip speed, the rotational-speed ratio is $N_2/N_1 = 1/\lambda \approx 0.215$, while mixing time grows by $\lambda \approx 4.64$. At constant $P/V$, the idealized ratio is $N_2/N_1 = \lambda^{-2/3} \approx 0.359$, so tip speed rises by $\lambda^{1/3} \approx 1.67$ and mixing time still grows by $\lambda^{2/3} \approx 2.78$. Neither comparison preserves all of tip speed, power per volume, Reynolds number, mixing time, gas transfer, and local stress. The assumptions are for comparing scaling rules, not selecting operating conditions.

## Connect vessel mixing to what cells experience

An average may hide a harmful local history. Cells and aggregates can pass repeatedly through regions with different dissolved oxygen, substrate, pH, or shear. A bulk dissolved-oxygen probe can show an acceptable average while a poorly mixed region experiences a different concentration. The cell response also has a time scale: comparing the vessel circulation or mixing time $t_{\mathrm{mix}}$ with the characteristic cellular depletion time $\tau_{\mathrm{O}_2}$ yields a dimensionless exposure ratio (Damköhler-type number):

$$
\tau_{\mathrm{O}_2} = \frac{C_{\mathrm{bulk}}}{\mathrm{OUR}},
\qquad
\mathrm{Da}_{\mathrm{mix}} = \frac{t_{\mathrm{mix}}}{\tau_{\mathrm{O}_2}} = \frac{\mathrm{OUR}\,t_{\mathrm{mix}}}{C_{\mathrm{bulk}}}.
$$

When $\mathrm{Da}_{\mathrm{mix}} \ll 1$, mixing refreshes fluid packets much faster than cells deplete oxygen; as $\mathrm{Da}_{\mathrm{mix}}$ approaches $1$, local excursions become severe even if the bulk average looks comfortable. Because a brief excursion may have a different effect from a prolonged one, the frequency and duration of gradients matter along with their magnitude.

A useful scale-up argument links the chosen criterion to an observable outcome. If oxygen limitation is suspected, combine oxygen-transfer and uptake estimates with measurements that can reveal spatial or transient changes. If mixing gradients are suspected, state the tracer, sampling locations, and mixing-time definition. If cell damage is suspected, pair an appropriate viability or function outcome with the relevant local-flow hypothesis. These comparisons can narrow a mechanism; one matching metric cannot prove that physiology will remain equivalent.

## Scale-down as a focused test

A smaller model can reproduce selected features of a large-vessel environment, such as repeated periods of oxygen limitation separated by better-mixed zones. The model should identify which feature it represents and which it omits. Matching the exposure time to the cell-response time, or matching a distribution of oxygen histories, may be more informative than matching geometric ratios alone. The match must be demonstrated with measurements or a validated representation; a small vessel is not automatically a valid scale-down model.

Compare conditions using replicated, predefined outcomes and record the uncertainty and operating context. A difference between scales supports a scale-sensitive effect under those tested conditions, but does not on its own identify the mechanism or predict every production vessel. Cell line, medium, gas composition, vessel geometry, probe location, and measurement delay can all affect the comparison. Real scale decisions require qualified process engineering and empirical validation; this reading supplies no vessel-specific recommendation.

## Common mistakes

- Treating geometric similarity as proof of dynamic or biological similarity.
- Assuming constant tip speed also preserves power per volume, Reynolds number, mixing time, or oxygen transfer.
- Reporting a mixing time without defining the tracer, locations, and tolerance.
- Inferring local cell exposure from a single bulk measurement or inferring a mechanism from one scale comparison.
