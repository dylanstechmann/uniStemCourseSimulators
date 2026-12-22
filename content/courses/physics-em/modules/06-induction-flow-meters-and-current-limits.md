# Magnetic forces and induction at the bench: flow meters, induced voltages and keeping currents within limits

Magnetic fields act on moving charges, and changing magnetic fields create voltages. Both effects turn up in the laboratory: an electromagnetic flow meter measures how fast a conducting liquid moves by the voltage it generates, a switched magnetic field can induce unwanted voltages in nearby loops of wire, and any instrument that connects to cells or tissue needs its currents kept below a design limit. This lesson works through each with synthetic values.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate the magnetic force on a moving charge and the voltage across a conducting fluid flowing through a magnetic field.
2. Apply Faraday's law to compute the voltage induced in a coil by a changing magnetic field, and use Lenz's law to give its direction.
3. Use circuit measurements to design a current limit and to estimate a leakage current, relating both to a stated safety limit.

## The magnetic force on moving charge

A charge $q$ moving with velocity $\mathbf{v}$ through a magnetic field $\mathbf{B}$ feels the magnetic **Lorentz force**

$$
\mathbf{F}_B = q(\mathbf{v} \times \mathbf{B}), \qquad |\mathbf{F}_B| = |q|\,v\,B \quad (\mathbf{v} \perp \mathbf{B}), \qquad \mathbf{F}_B \cdot \mathbf{v} = 0.
$$

Because the force is perpendicular to both $\mathbf{v}$ and $\mathbf{B}$, it deflects the direction of motion without doing work on a free point charge. For a monovalent ion ($|q| = e = 1.602 \times 10^{-19}\,\mathrm{C}$) moving at $v = 0.5\,\mathrm{m/s}$ perpendicular to a $B = 1.5\,\mathrm{T}$ field,

$$
|\mathbf{F}_B| = \left(1.602 \times 10^{-19}\,\mathrm{C}\right)(0.5\,\mathrm{m/s})(1.5\,\mathrm{T}) \approx 1.2 \times 10^{-19}\,\mathrm{N}.
$$

This force is tiny compared with thermal collisions in solution, which is why static magnetic fields at these strengths do not appreciably steer individual ions in water.

## Electromagnetic flow measurement

In a conducting liquid flowing at mean velocity $v$ through a pipe of diameter $d$ in a perpendicular magnetic field $B$, positive and negative ions are deflected toward opposite pipe walls. Charge accumulates until the resulting transverse Hall-like electric field $E$ balances the magnetic force on every moving ion ($qE = qvB$). Integrating that uniform transverse field across the pipe diameter $d$ gives the open-circuit voltage between electrodes on opposite walls:

$$
\begin{aligned}
q E &= q v B \implies E = v B, \\
\mathcal{E} &= \int_0^d E\,dy = B d v.
\end{aligned}
$$

**Synthetic flow meter:** With $B = 0.1\,\mathrm{T}$, $d = 10\,\mathrm{mm} = 0.01\,\mathrm{m}$, and $v = 0.3\,\mathrm{m/s}$,

$$
\mathcal{E} = B d v = (0.1\,\mathrm{T})(0.01\,\mathrm{m})(0.3\,\mathrm{m/s}) = 3.0 \times 10^{-4}\,\mathrm{V} = 0.30\,\mathrm{mV}.
$$

The open-circuit voltage is linear in mean flow velocity $v$ and independent of the liquid's conductivity (as long as the liquid conducts well enough to establish the charge separation), which makes electromagnetic flow meters useful for culture medium and saline solutions. Because $\mathcal{E}$ is sub-millivolt, the amplifier must have a high input impedance to avoid voltage-divider loading (see the sensor-loading lesson in circuits).

## Faraday's law and Lenz's law

The voltage induced in a stationary coil of $N$ turns equals the negative time rate of change of magnetic flux through each turn. For a uniform field perpendicular to a flat loop of area $A$, $\Phi_B = B A$, and Faraday's law reads

$$
\mathcal{E} = -N\,\frac{d\Phi_B}{dt} = -N A\,\frac{dB}{dt}.
$$

The minus sign expresses **Lenz's law**: if the loop is closed, the induced current flows in the direction whose own magnetic field opposes the change in flux. For a synthetic coil of $N = 50$ turns and area $A = 2\,\mathrm{cm}^2 = 2 \times 10^{-4}\,\mathrm{m}^2$ in a field ramping at $dB/dt = 20\,\mathrm{T/s}$,

$$
|\mathcal{E}| = N A\left|\frac{dB}{dt}\right| = 50\left(2 \times 10^{-4}\,\mathrm{m}^2\right)(20\,\mathrm{T/s}) = 0.20\,\mathrm{V}.
$$

Rapidly switched fields, as in some imaging systems, induce unwanted voltages in any conducting loop in their path, including sensor cables; minimizing the enclosed loop area $A$ by keeping leads short and twisted directly reduces pickup.

## Keeping currents within a limit

Any circuit that makes electrical contact with cells, tissue, or a person carries a risk if current exceeds a level appropriate for that application. Medical device standards set such limits for specific situations; this lesson uses a synthetic design limit of $I_{\mathrm{limit}} = 10\,\mu\mathrm{A} = 10^{-5}\,\mathrm{A}$ to demonstrate the circuit arithmetic, not to state what is safe for any real use.

**Current limiting.** If a stimulus circuit can apply at most $V_{\max} = 5\,\mathrm{V}$ across a series limiting resistor $R_{\mathrm{series}}$ and a variable load resistance $R_{\mathrm{load}} \ge 0$, the worst-case fault current occurs if $R_{\mathrm{load}} \to 0$. Enforcing $I \le I_{\mathrm{limit}}$ under that short-circuit fault requires

$$
I = \frac{V_{\max}}{R_{\mathrm{series}} + R_{\mathrm{load}}} \le \frac{V_{\max}}{R_{\mathrm{series}}} \le I_{\mathrm{limit}}
\implies
R_{\mathrm{series}} \ge \frac{V_{\max}}{I_{\mathrm{limit}}} = \frac{5\,\mathrm{V}}{10^{-5}\,\mathrm{A}} = 500\,\mathrm{k}\Omega.
$$

A design that relies on the tissue's own resistance to limit current fails when contact impedance drops, so the current bound must be enforced by the series circuit element.

**Measuring leakage.** A leakage current can be estimated by inserting a known sense resistor $R_{\mathrm{sense}}$ in the return path and measuring the voltage drop $V_{\mathrm{sense}}$ across it. With $V_{\mathrm{sense}} = 0.35\,\mathrm{V}$ across $R_{\mathrm{sense}} = 100\,\mathrm{k}\Omega = 10^5\,\Omega$,

$$
\begin{aligned}
I_{\mathrm{leak}} &= \frac{V_{\mathrm{sense}}}{R_{\mathrm{sense}}} = \frac{0.35\,\mathrm{V}}{10^5\,\Omega} = 3.5\,\mu\mathrm{A}, \\
\text{margin} &= \frac{I_{\mathrm{limit}}}{I_{\mathrm{leak}}} = \frac{10\,\mu\mathrm{A}}{3.5\,\mu\mathrm{A}} \approx 2.9\times.
\end{aligned}
$$

Because the measuring meter's own input resistance $R_{\mathrm{meter}}$ sits in parallel with $R_{\mathrm{sense}}$, the true combined resistance is $R_{\mathrm{eff}} = (R_{\mathrm{sense}}^{-1} + R_{\mathrm{meter}}^{-1})^{-1}$; keeping $R_{\mathrm{meter}} \gg R_{\mathrm{sense}}$ prevents the meter from under-reporting the leakage current.

## Common mistakes

- Using total pipe cross-sectional area $\pi d^2/4$ instead of pipe diameter $d$ in $\mathcal{E} = B d v$.
- Forgetting the turn count $N$ in Faraday's law $\mathcal{E} = -N\,d\Phi_B/dt$.
- Relying on an uncontrolled load or tissue resistance to limit fault current.
- Reading a sense voltage with a meter whose input resistance is comparable to $R_{\mathrm{sense}}$.

## Worked example

**Problem.** The synthetic flow meter above ($B = 0.1\,\mathrm{T}$, $d = 10\,\mathrm{mm}$) must resolve a velocity change of $\Delta v = 1\,\mathrm{mm/s} = 0.001\,\mathrm{m/s}$. What voltage change is that, and what does it imply for the amplifier?

**Step 1: voltage resolution.** Because $\mathcal{E} = B d v$ is linear in $v$,

$$
\Delta\mathcal{E} = B d\,\Delta v = (0.1\,\mathrm{T})(0.01\,\mathrm{m})(0.001\,\mathrm{m/s}) = 1.0 \times 10^{-6}\,\mathrm{V} = 1.0\,\mu\mathrm{V}.
$$

**Step 2: noise floor.** The amplifier's input-referred noise and drift must remain well below $1\,\mu\mathrm{V}$ over the measurement interval.

**Step 3: field-reversal offset cancellation.** Electrode half-cell offsets $V_{\mathrm{off}}$ and slow electrochemical drift easily exceed $1\,\mu\mathrm{V}$. Practical meters alternate the magnetic field between $+B$ and $-B$ and take half the difference of the two electrode readings:

$$
\begin{aligned}
V_+ &= V_{\mathrm{off}} + B d v, \qquad V_- = V_{\mathrm{off}} - B d v, \\
\frac{V_+ - V_-}{2} &= B d v.
\end{aligned}
$$

The flow signal reverses cleanly with the field, while quasistatic electrode offsets cancel out.

## Limits of this lesson

All values, including the current limit, are synthetic. The lesson is not guidance on electrical safety for any medical, laboratory or personal use; real limits come from the standards and risk analysis that apply to a specific device.
