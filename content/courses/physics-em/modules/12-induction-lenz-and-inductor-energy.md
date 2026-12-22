# Induction, Lenz signs and inductor energy

## Learning objectives

1. Calculate signed flux-linkage changes with an explicit contour and normal.
2. Compare stationary-loop induction with a restricted motional-emf model.
3. Balance electrical, magnetic and mechanical energy in declared resistive or RL systems.

## Choose orientation before assigning a sign

Magnetic flux through an oriented open surface $S$ bounded by a closed contour $\partial S$ is the surface integral $\Phi_B = \iint_S \mathbf{B} \cdot \hat{\mathbf{n}}\,dA$. For a flat loop of area $A$ in a uniform field, $\Phi_B = \mathbf{B} \cdot (A\hat{\mathbf{n}}) = B_n A$, whose sign is fixed by the chosen unit normal $\hat{\mathbf{n}}$. A tilted loop requires the normal component $B\cos\theta$. For $N$ identical turns, total flux linkage is $\Lambda = N\Phi_B$, and Faraday's law binds the signed emf around $\partial S$ (oriented by the right-hand rule relative to $\hat{\mathbf{n}}$) to the time derivative of $\Lambda$:

$$
\Phi_B(t) = \iint_S \mathbf{B}(t) \cdot \hat{\mathbf{n}}\,dA,
\qquad
\Lambda(t) = N\Phi_B(t),
\qquad
\mathcal{E}(t) = -\frac{d\Lambda}{dt} = -N\,\frac{d\Phi_B}{dt}.
$$

Stipulate a stationary synthetic $N = 20$-turn flat loop with single-turn area $A = 0.0030\,\mathrm{m}^2$, surface normal $\hat{\mathbf{n}} = +\hat{\mathbf{z}}$, and positive circulation counterclockwise as viewed from $+z$. Let the uniform magnetic field be $B_z(t) = 0.10 + 0.020\,t^2\,\mathrm{T}$ (with $t$ in seconds). Evaluating flux, linkage, and signed emf at $t = 3\,\mathrm{s}$ gives

$$
\begin{aligned}
B_z(3) &= 0.10 + 0.020(3)^2 = 0.28\,\mathrm{T}, \\
\Phi_B(3) &= B_z(3)\,A = (0.28\,\mathrm{T})(0.0030\,\mathrm{m}^2) = 0.000840\,\mathrm{Wb} = 840\,\mu\mathrm{Wb}, \\
\Lambda(3) &= N\Phi_B(3) = 20(0.000840\,\mathrm{Wb}) = 0.01680\,\mathrm{Wb\cdot turn}, \\
\left.\frac{dB_z}{dt}\right|_{t=3} &= 0.040\,t\Big|_{t=3} = 0.120\,\mathrm{T/s}, \\
\mathcal{E}(3) &= -N A\left.\frac{dB_z}{dt}\right|_{t=3} = -20(0.0030\,\mathrm{m}^2)(0.120\,\mathrm{T/s}) = -0.00720\,\mathrm{V} = -7.20\,\mathrm{mV}.
\end{aligned}
$$

If the positive contour direction is reversed, its associated area normal $\hat{\mathbf{n}}$ reverses too, and the reported sign of $\mathcal{E}$ flips consistently. The physical opposition never depends on arbitrarily renaming the positive orientation.

## Lenz describes a change

For a closed resistive loop under these assumptions, $\mathcal{E} < 0$ drives a clockwise current as viewed from $+z$. By the right-hand rule, that induced current produces an induced magnetic field pointing in $-\hat{\mathbf{z}}$, opposing the *increase* in $+z$ flux. Lenz's rule governs opposition to the *change* in flux, not automatically to the present field: a decreasing positive flux ($dB_z/dt < 0$) would yield $\mathcal{E} > 0$ and a counterclockwise current generating a $+\hat{\mathbf{z}}$ field to resist the decrease.

An open loop develops an induced emf without sustaining a circulating conduction current. Calculating a current waveform requires a closed conductive path with declared resistance and self-inductance; dividing $\mathcal{E}(t)$ by $R$ alone implicitly assumes that any inductive transient $L\,di/dt$ is negligible.

## Motion can produce an emf

The [OpenStax motional-emf section](https://openstax.org/books/university-physics-volume-2/pages/13-3-motional-emf) is a link-only reference for magnetic force in a moving conductor. Consider a separate ideal straight conducting bar of length $\ell = 0.20\,\mathrm{m}$ sliding at constant speed $v = 0.50\,\mathrm{m/s}$ perpendicular to a uniform magnetic field $B = 0.30\,\mathrm{T}$, oriented so $\mathbf{v} \times \mathbf{B}$ acts along the bar. Both the Lorentz-force balance in the open bar ($qE = qvB$) and the expanding-area flux derivative in a closed rail loop ($|\mathcal{E}| = \left|\frac{d}{dt}(B\ell x)\right|$) give the same motional emf:

$$
|\mathcal{E}| = B \ell v = (0.30\,\mathrm{T})(0.20\,\mathrm{m})(0.50\,\mathrm{m/s}) = 0.030\,\mathrm{V} = 30\,\mathrm{mV}.
$$

In an open moving bar, charge separation establishes a static electric field $E = vB$ balancing the magnetic force on carriers. In a moving-boundary closed loop, a consistent flux-change calculation must include the time-varying area $dA/dt = \ell v$ rather than differentiating $B$ alone.

Closing the bar onto ideal rails with total loop resistance $R = 10\,\Omega$ and negligible inductance yields a steady current $I$, a magnetic drag force $F_{\mathrm{drag}}$ opposing the motion, and an exact match between required external mechanical power and resistive Joule heating:

$$
\begin{aligned}
I &= \frac{|\mathcal{E}|}{R} = \frac{0.030\,\mathrm{V}}{10\,\Omega} = 3.0\,\mathrm{mA}, \\
F_{\mathrm{drag}} &= I \ell B = \left(3.0 \times 10^{-3}\,\mathrm{A}\right)(0.20\,\mathrm{m})(0.30\,\mathrm{T}) = 0.00018\,\mathrm{N}, \\
P_{\mathrm{mech}} &= F_{\mathrm{drag}}\,v = (0.00018\,\mathrm{N})(0.50\,\mathrm{m/s}) = 0.000090\,\mathrm{W} = 90\,\mu\mathrm{W}, \\
P_R &= I^2 R = \left(3.0 \times 10^{-3}\,\mathrm{A}\right)^2(10\,\Omega) = 90\,\mu\mathrm{W} = P_{\mathrm{mech}}.
\end{aligned}
$$

This power equality provides an independent energy check beyond the emf formula. The magnetic field mediates the conversion rather than serving as an energy reservoir; the external agent pushing the bar at speed $v$ supplies the energy in this restricted generator model. If loop inductance is significant, $\frac{d}{dt}\bigl(\frac{1}{2}LI^2\bigr)$ joins the power ledger.

## An inductor stores a current state

For an ideal linear inductor $L$ under the passive sign convention, terminal voltage and stored magnetic energy are

$$
v_L(t) = L\,\frac{di}{dt},
\qquad
U_L(I) = \int_0^I v_L\,i'\,dt = \int_0^I L i'\,di' = \frac{1}{2} L I^2.
$$

Finite voltage cannot change $i(t)$ instantaneously, making inductor current continuity the exact dual of capacitor voltage continuity under finite current. The sign of $v_L$ depends on the sign of $di/dt$ (whether current is rising or falling), not on a permanently fixed source polarity.

Stipulate a separate series RL network with ideal source $V_s = 2.0\,\mathrm{V}$, resistance $R = 20\,\Omega$, inductance $L = 0.040\,\mathrm{H}$, and initial current $i(0) = 0$. Solving the first-order ODE from rest gives

$$
\begin{aligned}
L\,\frac{di}{dt} + R i &= V_s, \qquad \tau = \frac{L}{R} = \frac{0.040\,\mathrm{H}}{20\,\Omega} = 0.0020\,\mathrm{s} = 2.0\,\mathrm{ms}, \\
i(t) &= \frac{V_s}{R}\left(1 - e^{-t/\tau}\right) = (0.10\,\mathrm{A})\left(1 - e^{-t / 2.0\,\mathrm{ms}}\right), \\
I_{\infty} &= \frac{V_s}{R} = 0.10\,\mathrm{A} = 100\,\mathrm{mA}, \\
U_L(\infty) &= \frac{1}{2} L I_{\infty}^2 = \frac{1}{2}(0.040\,\mathrm{H})(0.10\,\mathrm{A})^2 = 0.00020\,\mathrm{J} = 200\,\mu\mathrm{J}.
\end{aligned}
$$

Multiplying the loop equation $V_s = L\,di/dt + Ri$ by $i(t)$ and integrating over any finite time interval $[0, T]$ gives the exact RL energy ledger:

$$
\begin{aligned}
V_s\,i(t) &= \frac{d}{dt}\!\left(\frac{1}{2} L i^2\right) + i(t)^2 R, \\
\int_0^T V_s\,i(t)\,dt &= \frac{1}{2} L\,i(T)^2 + \int_0^T i(t)^2 R\,dt.
\end{aligned}
$$

Because the resistor continues dissipating power $I_\infty^2 R = 0.20\,\mathrm{W}$ indefinitely once current settles at $I_\infty$, total source work over a sustained drive grows without bound and is *not* bounded by the final stored magnetic energy $200\,\mu\mathrm{J}$. Comparing energy terms over an explicitly stated finite interval $[0, T]$ yields a well-defined check. Switching the source to a declared passive discharge loop produces a decaying current $i(t) = I_0 e^{-t/\tau}$; opening a real energized coil requires specifying the snubber or breakdown path rather than merely writing "open."

## Worked example

At $t = 3\,\mathrm{s}$, evaluate $B_z = 0.28\,\mathrm{T}$ and single-turn flux $\Phi_B = 840\,\mu\mathrm{Wb}$, then differentiate $B_z(t)$ to obtain signed emf $\mathcal{E} = -7.20\,\mathrm{mV}$ under the $+\hat{\mathbf{z}}$ normal and counterclockwise contour convention. For the separate moving bar, obtain $|\mathcal{E}| = 30\,\mathrm{mV}$, $I = 3.0\,\mathrm{mA}$, and verify $P_{\mathrm{mech}} = F_{\mathrm{drag}}v = 90\,\mu\mathrm{W} = I^2 R$. For the separate RL network, find $\tau = 2.0\,\mathrm{ms}$, steady current $100\,\mathrm{mA}$, and stored energy $200\,\mu\mathrm{J}$.

## Common mistakes

Do not omit turns $N$, confuse single-turn flux $\Phi_B$ with total linkage $N\Phi_B$, report a magnitude as a signed emf, or oppose the field itself rather than its change. Do not infer current from an open-loop emf, omit moving area from a flux derivative, or equate all sustained-source work to final inductor energy.

## Limits of this lesson

Every field, loop, bar, component, and motion is synthetic. Ideal uniform fields, frictionless rails, negligible inductance in one example, and linear inductance in another are supplied assumptions. No coil switching, hardware handling, or biological procedure is given. Original text uses no imported teaching asset and has substantial AI assistance. The package stays partial, unreviewed and formative-only.
