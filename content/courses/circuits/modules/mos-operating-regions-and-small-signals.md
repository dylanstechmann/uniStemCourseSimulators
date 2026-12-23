# MOS operating regions and small-signal amplification

The op-amp abstraction hides internal device behavior. An elementary transistor stage makes operating-region checks visible and shows why a small-signal gain is a conclusion near a valid bias point. This original reading uses a prescribed ideal n-channel MOS model and a resistive drain load. It does not specify a real transistor, fabrication process or hardware build.

## Declare the stage and coefficient convention

Ground the source ($V_S = 0$), prescribe gate voltage $V_G$, and connect a drain resistor $R_D$ between the drain node $V_D$ and a positive supply $V_{DD}$. Gate current is identically zero ($I_G = 0$) in this ideal static model. Define the overdrive voltage $V_{ov} = V_G - V_{th}$ and choose a positive transconductance coefficient $\kappa > 0$. The piecewise device law and the external resistive load line are

$$
\begin{aligned}
I_D &= \frac{V_{DD} - V_D}{R_D} \qquad &&(\text{drain load line}), \\
I_D &= \begin{cases}
0, & V_G \le V_{th} \;\;(\text{cutoff}), \\
\kappa\left(V_{ov} V_D - \dfrac{1}{2}\,V_D^2\right), & V_{ov} > 0,\; 0 \le V_D < V_{ov} \;\;(\text{triode}), \\
\dfrac{1}{2}\,\kappa V_{ov}^2, & V_{ov} > 0,\; V_D \ge V_{ov} \;\;(\text{saturation}).
\end{cases}
\end{aligned}
$$

The factor $\frac{1}{2}$ is part of this declared coefficient convention; another textbook or device parameter definition may absorb it. These selected laws omit body effects, channel-length modulation, subthreshold leakage, capacitance and many other physical properties. Note that **saturation** here names the pinch-off transistor operating region ($V_D \ge V_{ov}$), not a clipped op-amp output rail. Always solve a candidate branch together with the drain load line and verify its defining inequality afterward.

## Worked saturated bias and local gain

Use $V_{DD} = 10\,\mathrm{V}$, $R_D = 2\,\mathrm{k\Omega}$, $V_G = 3\,\mathrm{V}$, $V_{th} = 1\,\mathrm{V}$ and $\kappa = 1\,\mathrm{mA/V}^2$. The overdrive is $V_{ov} = 3 - 1 = 2\,\mathrm{V}$. Testing the saturation hypothesis gives

$$
\begin{aligned}
I_D &= \frac{1}{2}\,\kappa V_{ov}^2 = \frac{1}{2}\left(1\,\frac{\mathrm{mA}}{\mathrm{V}^2}\right)(2\,\mathrm{V})^2 = 2\,\mathrm{mA}, \\
V_D &= V_{DD} - R_D I_D = 10\,\mathrm{V} - (2\,\mathrm{k\Omega})(2\,\mathrm{mA}) = 6\,\mathrm{V} \ge V_{ov} = 2\,\mathrm{V}.
\end{aligned}
$$

Because $V_D = 6\,\mathrm{V} \ge 2\,\mathrm{V}$, the saturation hypothesis is confirmed. Differentiating the saturation law and load line at this bias point yields the small-signal transconductance $g_m$ and inverting voltage gain:

$$
\begin{aligned}
g_m &= \left.\frac{\partial I_D}{\partial V_G}\right|_Q = \kappa V_{ov} = \left(1\,\frac{\mathrm{mA}}{\mathrm{V}^2}\right)(2\,\mathrm{V}) = 2\,\mathrm{mS}, \\
A_v &= \left.\frac{dV_D}{dV_G}\right|_Q = -R_D\,\frac{dI_D}{dV_G} = -g_m R_D = -(2\,\mathrm{mS})(2\,\mathrm{k\Omega}) = -4.
\end{aligned}
$$

The minus sign reflects inversion: raising $V_G$ increases $I_D$ and pulls $V_D$ downward across $R_D$. It is a local derivative, not a claim that every finite change follows the same linear rule. For a finite gate step $\Delta V_G = +0.1\,\mathrm{V}$ ($V_{ov} = 2.1\,\mathrm{V}$), comparing the linear prediction against the full quadratic law and checking the DC power ledger gives

$$
\begin{aligned}
V_{D,\mathrm{lin}} &= 6\,\mathrm{V} + (-4)(0.1\,\mathrm{V}) = 5.60\,\mathrm{V}, \\
V_{D,\mathrm{exact}} &= 10\,\mathrm{V} - (2\,\mathrm{k\Omega})\cdot\frac{1}{2}(1\,\mathrm{mA/V}^2)(2.1\,\mathrm{V})^2 = 10 - 4.41 = 5.59\,\mathrm{V} \ge 2.1\,\mathrm{V}, \\
P_{\mathrm{sup}} &= V_{DD} I_D = 20\,\mathrm{mW} = \underbrace{I_D^2 R_D}_{8\,\mathrm{mW}} + \underbrace{V_D I_D}_{12\,\mathrm{mW}}.
\end{aligned}
$$

Comparing the $0.01\,\mathrm{V}$ discrepancy as $\Delta V_G$ is halved tests quadratic curvature, while the bias power ledger ($20\,\mathrm{mW} = 8\,\mathrm{mW} + 12\,\mathrm{mW}$) closes independently of the small-signal gain calculation.

## Distinct rehearsal

Take $V_{DD} = 12\,\mathrm{V}$, $R_D = 3\,\mathrm{k\Omega}$, $V_G = 2.5\,\mathrm{V}$, $V_{th} = 1\,\mathrm{V}$ and $\kappa = 1\,\mathrm{mA/V}^2$, so $V_{ov} = 1.5\,\mathrm{V}$. Solving the saturation branch and verifying the region inequality gives

$$
\begin{aligned}
I_D &= \frac{1}{2}(1\,\mathrm{mA/V}^2)(1.5\,\mathrm{V})^2 = 1.125\,\mathrm{mA}, \\
V_D &= 12\,\mathrm{V} - (3\,\mathrm{k\Omega})(1.125\,\mathrm{mA}) = 8.625\,\mathrm{V} \ge V_{ov} = 1.5\,\mathrm{V}, \\
g_m &= \kappa V_{ov} = 1.5\,\mathrm{mS}, \qquad A_v = -g_m R_D = -(1.5\,\mathrm{mS})(3\,\mathrm{k\Omega}) = -4.5.
\end{aligned}
$$

Retain units when multiplying kilohms by millisiemens: $\mathrm{k\Omega} \cdot \mathrm{mS} = 10^3\,\Omega \cdot 10^{-3}\,\Omega^{-1} = 1$ (dimensionless). A static DC ratio such as $I_D/V_G$ or $V_D/V_G$ is not the local derivative $g_m$ or $A_v$. Whenever the device law or supply/load network changes, rederive the sensitivity rather than copying a familiar formula.

## Reject a branch that violates its own assumption

For a separate rehearsal perturbation set $V_G = 4\,\mathrm{V}$ while keeping $V_{DD} = 12\,\mathrm{V}$, $R_D = 3\,\mathrm{k\Omega}$, $V_{th} = 1\,\mathrm{V}$ and $\kappa = 1\,\mathrm{mA/V}^2$. Now $V_{ov} = 3\,\mathrm{V}$. Trying the saturation formula predicts $I_D = \frac{1}{2}(1)(3^2) = 4.5\,\mathrm{mA}$ and $V_D = 12 - 3(4.5) = -1.5\,\mathrm{V} < V_{ov}$, violating both $V_D \ge V_{ov}$ and the intended nonnegative drain domain. The saturation candidate must be rejected.

Solving the triode constitutive law jointly with the drain load line produces a quadratic equation in $V_D$:

$$
\begin{aligned}
\frac{12 - V_D}{3} &= (1)\left(3 V_D - \frac{1}{2}\,V_D^2\right) \implies 3 V_D^2 - 20 V_D + 24 = 0, \\
V_D &= \frac{20 \pm \sqrt{400 - 288}}{6} = \frac{10 \pm \sqrt{28}}{3}\,\mathrm{V}.
\end{aligned}
$$

Only the minus-sign root lies inside the triode domain $0 \le V_D < V_{ov} = 3\,\mathrm{V}$ (the plus-sign root $\approx 5.097\,\mathrm{V}$ exceeds $3\,\mathrm{V}$ and is inadmissible):

$$
\begin{aligned}
V_D &= \frac{10 - \sqrt{28}}{3}\,\mathrm{V} \approx 1.56949913\,\mathrm{V} \in [0, 3)\,\mathrm{V}, \\
I_D &= \frac{12 - V_D}{3}\,\mathrm{mA} \approx 3.47683362\,\mathrm{mA}.
\end{aligned}
$$

Verify both the original triode current equation and $0 \le V_D < 3\,\mathrm{V}$ directly; an unguarded solver must never pick the second real quadratic root merely because it is real.

In the triode branch, $I_D$ depends on both $V_G$ and $V_D$. Differentiating the load-line equality $(V_{DD} - V_D)/R_D = \kappa(V_{ov} V_D - \frac{1}{2} V_D^2)$ implicitly with respect to $V_G$ (using $dV_{ov}/dV_G = 1$) yields

$$
\begin{aligned}
-\frac{1}{R_D}\,\frac{dV_D}{dV_G} &= \kappa V_D + \kappa(V_{ov} - V_D)\,\frac{dV_D}{dV_G}, \\
\frac{dV_D}{dV_G} &= -\frac{R_D \kappa V_D}{1 + R_D \kappa (V_{ov} - V_D)}.
\end{aligned}
$$

This differs from $-g_m R_D$ because the triode channel exhibits nonzero drain-to-source conductance $g_{ds} = \partial I_D/\partial V_D = \kappa(V_{ov} - V_D)$, which shunts $R_D$ in the denominator. A valid local model must be linearized at the confirmed operating point and branch.

## A conditional input boundary

For the rehearsal network ($V_{DD} = 12\,\mathrm{V}$, $R_D = 3\,\mathrm{k\Omega}$, $\kappa = 1\,\mathrm{mA/V}^2$, $V_{th} = 1\,\mathrm{V}$), the boundary separating saturation from triode occurs exactly where $V_D = V_{ov}$. Substituting $I_D = \frac{1}{2}\kappa V_{ov}^2$ into the load line yields

$$
\begin{aligned}
V_{ov} &= V_{DD} - \frac{1}{2}\,R_D \kappa V_{ov}^2 \implies 1.5\,V_{ov}^2 + V_{ov} - 12 = 0, \\
V_{ov,\mathrm{crit}} &= \frac{-1 + \sqrt{1 + 72}}{3} = \frac{-1 + \sqrt{73}}{3}\,\mathrm{V} \approx 2.51466792\,\mathrm{V}, \\
V_{G,\mathrm{crit}} &= V_{th} + V_{ov,\mathrm{crit}} = 1 + \frac{-1 + \sqrt{73}}{3}\,\mathrm{V} \approx 3.51466792\,\mathrm{V}.
\end{aligned}
$$

This is a model branch boundary, not a real gate-voltage rating or guaranteed linear signal range.

The off and conducting states can illustrate a static inversion abstraction, but they do not establish logic thresholds, noise margins or complete CMOS/digital design. Those require additional definitions and evidence. The [MIT OCW 6.002 Spring 2007 calendar](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/calendar/) lectures 5 and 9–12 supply link-only MOS/large-signal/small-signal scope. All examples and text are original and AI-assisted; no manufacturer device data or source circuit is imported. Broader semiconductor/digital foundations, workload and qualified review remain open; the course stays partial and unreviewed.
