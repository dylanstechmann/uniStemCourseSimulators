# Capacitance, dielectrics and energy boundaries

## Learning objectives

1. Calculate geometry-based capacitance, charge and stored energy with consistent scales.
2. Distinguish isolated-charge and fixed-voltage dielectric changes.
3. Check source work, mechanical energy transfer and the limits of an ideal capacitor model.

## A geometry and a boundary condition

Capacitance relates conductor charge magnitude $Q$ to potential difference $V$ under a specified geometry and dielectric response. For an ideal parallel-plate model of plate area $A$, separation $d$, uniform gap field, and negligible edge fringing filled with a linear isotropic dielectric of permittivity $\varepsilon = \kappa\varepsilon_0$,

$$
C_0 = \frac{\varepsilon_0 A}{d}, \qquad C = \kappa C_0 = \frac{\kappa\varepsilon_0 A}{d}.
$$

This relation requires the stated plate area, separation, and permittivity; it is not a universal formula for every electrode shape or a direct identification of a biological membrane's molecular structure.

Stipulate a synthetic vacuum gap with $\varepsilon_0 = 8.854 \times 10^{-12}\,\mathrm{F/m}$, area $A = 0.0020\,\mathrm{m}^2$, and separation $d = 0.0010\,\mathrm{m}$. Fully filling the fixed gap with a linear dielectric of relative permittivity $\kappa = 4$ scales the capacitance fourfold:

$$
\begin{aligned}
C_0 &= \frac{\left(8.854 \times 10^{-12}\,\mathrm{F/m}\right)\left(0.0020\,\mathrm{m}^2\right)}{0.0010\,\mathrm{m}} = 1.7708 \times 10^{-11}\,\mathrm{F} = 17.708\,\mathrm{pF}, \\
C &= \kappa C_0 = 4(17.708\,\mathrm{pF}) = 70.832\,\mathrm{pF}.
\end{aligned}
$$

These parameters are invented teaching values rather than measured properties of a named material.

The [OpenStax dielectric section](https://openstax.org/books/university-physics-volume-2/pages/8-4-capacitor-with-a-dielectric) provides a link-only reference for the distinction between fixed free charge and fixed voltage. No worked problem, image, or material-property table is imported. The independent numerical construction here uses the same general physical relations with explicitly supplied values and conditions.

## Charge and energy before the change

At an initial potential difference $V_0 = 6.0\,\mathrm{V}$, the vacuum capacitor stores free plate charge magnitude $Q_0$ and electrostatic energy $U_0$:

$$
\begin{aligned}
Q_0 &= C_0 V_0 = (17.708\,\mathrm{pF})(6.0\,\mathrm{V}) = 106.248\,\mathrm{pC}, \\
U_0 &= \frac{1}{2} C_0 V_0^2 = \frac{Q_0^2}{2 C_0} = \frac{1}{2} Q_0 V_0 = \frac{1}{2}(17.708\,\mathrm{pF})(6.0\,\mathrm{V})^2 = 318.744\,\mathrm{pJ}.
\end{aligned}
$$

The three equivalent forms describe the same equilibrium state whenever $Q = C V$. Mixing $Q$ from one state with $V$ or $C$ from another produces an inconsistent energy calculation.

Positive and negative plates carry equal opposite free charges $+Q_0$ and $-Q_0$ in this ideal two-conductor construction. $Q$ is the magnitude on one plate, not the net charge on the combined capacitor (which is zero). A strong electric field across the gap coexists with zero total net charge, paralleling the earlier distinction between closed-surface flux balance and local field strength.

## Isolated free charge

First consider a process after the capacitor is electrically isolated, with no leakage or conducting path, so free plate charge remains constant ($Q_f = Q_0$) while dielectric polarization increases capacitance from $C_0$ to $C = \kappa C_0$. Holding $Q$ fixed and using $U = Q^2/(2C)$ gives

$$
\begin{aligned}
V_f &= \frac{Q_0}{C} = \frac{Q_0}{\kappa C_0} = \frac{V_0}{\kappa} = \frac{6.0\,\mathrm{V}}{4} = 1.5\,\mathrm{V}, \\
U_f &= \frac{Q_0^2}{2 C} = \frac{U_0}{\kappa} = \frac{318.744\,\mathrm{pJ}}{4} = 79.686\,\mathrm{pJ}, \\
\Delta U &= U_f - U_0 = 79.686\,\mathrm{pJ} - 318.744\,\mathrm{pJ} = -239.058\,\mathrm{pJ}.
\end{aligned}
$$

That energy reduction ($239.058\,\mathrm{pJ}$) does not mean energy vanished. A complete process must account for mechanical transfer, dielectric polarization response, and any losses. Under an ideal quasistatic lossless insertion model ($W_{\mathrm{source}} = 0$), electrostatic attraction pulls the dielectric slab into the gap, transferring $W_{\mathrm{mech}} = -\Delta U = 239.058\,\mathrm{pJ}$ mechanically out of the electrical subsystem. This lesson specifies endpoint states rather than a real insertion mechanism or apparatus procedure. If leakage or time-dependent dielectric loss occurs, the isolated-free-charge assumption no longer suffices.

The potential difference drops because bound surface charges on the polarized dielectric partially screen the gap field ($E = E_0/\kappa$) for the same free plate charge. Dielectric polarization introduces bound charge effects, not an extra arbitrary free-charge inventory; a polarized dielectric remains electrically neutral overall and is not a conductor.

## Voltage held by an ideal source

Now consider a separate process in which an ideal constant-voltage source holds $V = V_0 = 6.0\,\mathrm{V}$ fixed during the same fourfold capacitance increase. Holding $V$ fixed and using $Q = C V$ and $U = \frac{1}{2}CV^2$, additional free charge $\Delta Q = Q_f - Q_0$ flows onto the plates from the source:

$$
\begin{aligned}
Q_f &= C V_0 = \kappa Q_0 = (70.832\,\mathrm{pF})(6.0\,\mathrm{V}) = 424.992\,\mathrm{pC}, \\
\Delta Q &= Q_f - Q_0 = (\kappa - 1)Q_0 = 318.744\,\mathrm{pC}, \\
U_f &= \frac{1}{2} C V_0^2 = \kappa U_0 = \frac{1}{2}(70.832\,\mathrm{pF})(6.0\,\mathrm{V})^2 = 1274.976\,\mathrm{pJ}, \\
\Delta U &= U_f - U_0 = (\kappa - 1)U_0 = 956.232\,\mathrm{pJ}.
\end{aligned}
$$

Applying the isolated-charge voltage formula here would describe the wrong boundary condition. Accounting for the electrical work supplied by the ideal source at constant voltage $V_0$ closes the energy ledger:

$$
\begin{aligned}
W_{\mathrm{source}} &= V_0\,\Delta Q = (6.0\,\mathrm{V})(318.744\,\mathrm{pC}) = 1912.464\,\mathrm{pJ}, \\
W_{\mathrm{source}} &= \Delta U + W_{\mathrm{mech}} \implies W_{\mathrm{mech}} = W_{\mathrm{source}} - \Delta U = 1912.464\,\mathrm{pJ} - 956.232\,\mathrm{pJ} = 956.232\,\mathrm{pJ}.
\end{aligned}
$$

In this ideal quasistatic lossless boundary, exactly half of the source work increases stored field energy ($\Delta U = 956.232\,\mathrm{pJ}$) and the remaining half ($W_{\mathrm{mech}} = 956.232\,\mathrm{pJ}$) is transferred mechanically as the slab is drawn in. Comparing only capacitor energy endpoints cannot determine total source work; any series resistor, rapid switching, or dielectric dissipation adds extra loss terms.

The signs depend on whether work is counted into the capacitor system or out of the electrical subsystem. Always keep an explicit written ledger: $W_{\mathrm{source}} = \Delta U + W_{\mathrm{mech}} + E_{\mathrm{loss}}$. Calling every energy term simply "work" without stating the system boundary obscures an otherwise straightforward conservation check.

## Network and material limits

For independent ideal capacitors without extra intermediate-node charge, connection rules follow directly from voltage equality (parallel) or plate-charge equality (series):

$$
C_{\mathrm{parallel}} = \sum_i C_i \quad (\text{shared } V,\; Q = \sum_i Q_i),
\qquad
\frac{1}{C_{\mathrm{series}}} = \sum_i \frac{1}{C_i} \quad (\text{shared } Q,\; V = \sum_i V_i).
$$

These rules follow from their electrical constraints; never select them merely from a drawing's visual spacing.

Real dielectric response can depend on frequency, electric field, temperature, and history, so a measured capacitance is an effective parameter over a stated operating range. Here $\kappa$ is linear and constant, with no breakdown, leakage, or loss model. Extrapolating these endpoints to a high-field device or tissue requires information not supplied here.

## Worked example

First compute vacuum $C_0 = \varepsilon_0 A/d = 17.708\,\mathrm{pF}$, then initial $Q_0 = 106.248\,\mathrm{pC}$ and $U_0 = 318.744\,\mathrm{pJ}$ at $V_0 = 6.0\,\mathrm{V}$. For the isolated process hold $Q$ fixed, obtaining $V_f = 1.5\,\mathrm{V}$ and $U_f = 79.686\,\mathrm{pJ}$ ($\Delta U = -239.058\,\mathrm{pJ}$). For the separate fixed-voltage process hold $V = 6.0\,\mathrm{V}$ fixed, obtaining $Q_f = 424.992\,\mathrm{pC}$, $U_f = 1274.976\,\mathrm{pJ}$, $W_{\mathrm{source}} = 1912.464\,\mathrm{pJ}$, and $W_{\mathrm{mech}} = 956.232\,\mathrm{pJ}$. Always include source work before interpreting an energy difference.

## Common mistakes

Do not hold both free charge $Q$ and voltage $V$ fixed when capacitance $C$ changes. Do not confuse the pair's zero net charge with one plate's charge magnitude $Q$, or stored-energy increase $\Delta U$ with total source work $W_{\mathrm{source}}$. State dielectric extent, geometry, and the electrical boundary condition before applying any formula.

## Limits of this lesson

All geometry and parameters are synthetic. Uniform fields, ideal conductors, linear polarization, and lossless endpoint balances are restricted models, not a real material specification or handling procedure. No third-party teaching asset was copied. Original instruction has substantial AI assistance. Workload, subject-matter, and accessibility review remain outstanding; the course stays partial, unreviewed and formative-only.
