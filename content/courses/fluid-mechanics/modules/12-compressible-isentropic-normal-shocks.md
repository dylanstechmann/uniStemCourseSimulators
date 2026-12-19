# Compressible Flow: Acoustic Speed, Isentropic Area–Mach Relations, and Normal Shocks

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no propulsion-hardware testing or aerospace design-certification claims.

## 1. Acoustic Speed, Mach Number, and Stagnation Properties

When flow speed approaches or exceeds the speed of sound $c = \sqrt{(\partial p / \partial \rho)_s}$, density variations become dynamically coupled to velocity. For a calorically perfect ideal gas ($p = \rho R T$, constant specific heat ratio $\gamma = c_p / c_v$), isentropic speed of sound is $c = \sqrt{\gamma R T}$ and the local Mach number is $M = V / c$. Compressibility effects generally exceed $5\%$ once $M > 0.3$.

Bringing a steady, adiabatic flow to rest defines **stagnation enthalpy** $h_0 = h + V^2/2$ and **stagnation temperature** $T_0$:
$$\frac{T_0}{T} = 1 + \frac{\gamma - 1}{2} M^2.$$
Stagnation temperature remains strictly conserved across any steady adiabatic process—even across an irreversible shock wave! If the deceleration is also reversible (isentropic), stagnation pressure $p_0$ and density $\rho_0$ obey:
$$\frac{p_0}{p} = \left(1 + \frac{\gamma - 1}{2} M^2\right)^{\frac{\gamma}{\gamma - 1}}, \qquad \frac{\rho_0}{\rho} = \left(1 + \frac{\gamma - 1}{2} M^2\right)^{\frac{1}{\gamma - 1}}.$$

## 2. Quasi-1D Isentropic Nozzle Flow and Choking

Combining steady 1D continuity $\rho A V = \text{const}$, Euler momentum, and isentropic $dp/\rho = -V dV$ yields the area–velocity relation:
$$\frac{dA}{A} = (M^2 - 1)\frac{dV}{V}.$$
Subsonic flow ($M < 1$) accelerates in a converging passage ($dA < 0$), whereas supersonic flow ($M > 1$) requires a diverging passage ($dA > 0$) to accelerate further. Sonic conditions ($M = 1$) can occur only at a throat ($dA = 0$) of critical area $A^*$. Integrating mass conservation relative to the sonic throat gives the **isentropic area–Mach relation**:
$$\frac{A}{A^*} = \frac{1}{M}\left[\frac{2}{\gamma + 1}\left(1 + \frac{\gamma - 1}{2} M^2\right)\right]^{\frac{\gamma + 1}{2(\gamma - 1)}}.$$
Once a converging nozzle reaches backpressure $p_b / p_0 \le \left(\frac{2}{\gamma+1}\right)^{\gamma/(\gamma-1)}$ ($= 0.5283$ for $\gamma = 1.40$), the exit chokes at $M = 1$ and mass flow rate plateaus at its maximum choked value, insensitive to further downstream pressure reductions.

## 3. Normal Shock Waves

A **normal shock** is a thin, stationary, irreversible compression discontinuity across which supersonic flow ($M_1 > 1$) jumps abruptly to subsonic flow ($M_2 < 1$) while conserving mass, momentum, and total enthalpy ($T_{02} = T_{01}$):
$$M_2^2 = \frac{M_1^2 + \frac{2}{\gamma - 1}}{\frac{2\gamma}{\gamma - 1} M_1^2 - 1}, \qquad \frac{p_2}{p_1} = 1 + \frac{2\gamma}{\gamma + 1}(M_1^2 - 1).$$
Because viscous dissipation and thermal conduction inside the shock generate entropy ($\Delta s > 0$), stagnation pressure irreversibly drops ($p_{02} < p_{01}$):
$$\frac{p_{02}}{p_{01}} = \left[\frac{(\gamma + 1) M_1^2}{(\gamma - 1) M_1^2 + 2}\right]^{\frac{\gamma}{\gamma - 1}} \left[\frac{\gamma + 1}{2\gamma M_1^2 - (\gamma - 1)}\right]^{\frac{1}{\gamma - 1}}.$$
Second-Law entropy generation strictly forbids rarefaction shocks ($M_1 < 1 \to M_2 > 1$).

## 4. Worked Example: Isentropic Stagnation and Normal Shock Jump

Consider air ($\gamma = 1.40$) at $M_1 = 2.00$, static pressure $p_1 = 50.0\text{ kPa}$, and $T_1 = 250\text{ K}$ entering a normal shock:
1. **Upstream stagnation pressure:**
   $$p_{01} = 50.0\left(1 + 0.2 \times 2.00^2\right)^{3.5} = 50.0(1.80)^{3.5} = 391.2\text{ kPa}.$$
2. **Downstream Mach number:**
   $$M_2^2 = \frac{2.00^2 + 5.0}{7.0 \times 2.00^2 - 1.0} = \frac{9.0}{27.0} = \frac{1}{3} \implies M_2 = 0.5774.$$
3. **Stagnation pressure recovery:**
   $$\frac{p_{02}}{p_{01}} = \left(\frac{2.4 \times 4.0}{0.4 \times 4.0 + 2.0}\right)^{3.5}\left(\frac{2.4}{2.8 \times 4.0 - 0.4}\right)^{2.5} = (2.6667)^{3.5}(0.2222)^{2.5} = 0.7209,$$
   yielding $p_{02} = 0.7209 \times 391.2 = 282.0\text{ kPa}$ and static jump $p_2/p_1 = 1 + \frac{2.8}{2.4}(4 - 1) = 4.50$.

## 5. Model Assumptions and Scope Boundaries

Relations above assume steady, adiabatic, quasi-1D inviscid flow of a calorically perfect ideal gas without chemical dissociation, wall boundary-layer shock interaction, or real-gas compressibility departures. All numbers are synthetic instructional values.
