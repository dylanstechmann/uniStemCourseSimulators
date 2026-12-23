# Proper lead compensation and pole design

The root-locus reading changes a proportional gain. A dynamic compensator also modifies the loop's pole and zero structure. This original foundation constructs one proper lead controller by matching a declared closed-loop characteristic polynomial, then checks its steady-state tracking, frequency-domain phase boost and state realization. All times, signals and coefficients are normalized mathematical inputs, not controller settings for equipment.

## State the loop and controller form

Consider unity negative feedback around the Type-1 second-order plant $P(s) = \frac{1}{s(s + 2)}$ with a proper first-order lead compensator $C(s)$:

$$
P(s) = \frac{1}{s(s + 2)}, \qquad C(s) = K\,\frac{s + z}{s + p} \qquad (K > 0,\; p > z > 0).
$$

Because $p > z > 0$, the compensator pole is stable, its zero lies closer to the origin than its pole (producing positive phase lead), and its high-frequency gain remains finite ($\lim_{|s| \to \infty} C(s) = K$). Clearing denominators in $1 + C(s)P(s) = 0$ produces the cubic closed-loop characteristic polynomial:

$$
\begin{aligned}
1 + C(s)\,P(s) = 0 &\iff s(s + 2)(s + p) + K(s + z) = 0 \\
&\iff s^3 + (p + 2)s^2 + (2p + K)s + Kz = 0.
\end{aligned}
$$

Equating powers of $s$ to a desired monic cubic uniquely determines $(p, K, z)$, but coefficient matching is admissible only if the solution satisfies $K > 0$ and $p > z > 0$ and cancels no unexamined unstable internal mode. Not every stable target cubic yields an admissible lead compensator.

**Worked target:** Expand $(s + 3)(s^2 + 3s + 9) = s^3 + 6s^2 + 18s + 27$ and match coefficients:

$$
p + 2 = 6 \implies p = 4, \qquad 2p + K = 18 \implies K = 10, \qquad Kz = 27 \implies z = 2.7,
$$

which satisfies $p = 4 > z = 2.7 > 0$ and $K = 10 > 0$. These are original normalized examples, not a copied design exercise.

## Distinct rehearsal design

Choose the monic third-order target $(s + 4)(s^2 + 4s + 8) = s^3 + 8s^2 + 24s + 32$. Matching coefficients term by term solves for the admissible lead compensator:

$$
\begin{aligned}
p + 2 &= 8 \implies p = 6, \\
2p + K &= 24 \implies K = 24 - 12 = 12, \\
Kz &= 32 \implies z = \frac{32}{12} = \frac{8}{3}, \qquad \left(p = 6 > z = \frac{8}{3} > 0\right).
\end{aligned}
$$

Substituting $C(s) = 12\,\frac{s + 8/3}{s + 6}$ back into $s(s + 2)(s + p) + K(s + z)$ confirms $s(s + 2)(s + 6) + 12(s + 8/3) = s^3 + 8s^2 + 24s + 32 = (s + 4)(s^2 + 4s + 8)$, whose roots are the real pole $s_1 = -4$ and the complex pair $s_{2,3} = -2 \pm 2i$. Because every closed-loop pole has strictly negative real part, this exact linear closed-loop model is asymptotically stable.

Asymptotic stability of the nominal model does not establish robustness to parameter perturbations, transport delay, actuator limits, quantization or an unmodeled high-frequency pole. A pole-placement calculation for a declared nominal model and a validated operating guarantee are separate conclusions; recompute the closed-loop characteristic polynomial whenever the plant changes.

## Tracking has its own limit calculation

In unity negative feedback, the tracking error transform is $E(s) = \frac{R(s)}{1 + C(s)P(s)}$. Because $P(s)$ contains one pure integrator ($1/s$) and the closed loop is asymptotically stable, applying the final value theorem to a unit step ($R(s) = 1/s$) and a unit ramp ($R(s) = 1/s^2$) yields

$$
\begin{aligned}
e_{\mathrm{step}}(\infty) &= \lim_{s \to 0} s\,\frac{1/s}{1 + C(s)P(s)} = \lim_{s \to 0} \frac{1}{1 + C(s)P(s)} = 0, \\
K_v &= \lim_{s \to 0} s\,C(s)P(s) = \lim_{s \to 0} \frac{K(s + z)}{(s + 2)(s + p)} = \frac{Kz}{2p}, \\
e_{\mathrm{ramp}}(\infty) &= \lim_{s \to 0} s\,\frac{1/s^2}{1 + C(s)P(s)} = \frac{1}{K_v} = \frac{2p}{Kz}.
\end{aligned}
$$

Evaluating $K_v$ and $e_{\mathrm{ramp}}(\infty)$ for both designs:

- **Rehearsal** ($p = 6, K = 12, z = 8/3$): $K_v = \frac{12 \times (8/3)}{2 \times 6} = \frac{8}{3}$ and unit-ramp steady error $e_{\mathrm{ramp}}(\infty) = \frac{3}{8}$.
- **Worked design** ($p = 4, K = 10, z = 2.7$): $K_v = \frac{27}{8}$ and unit-ramp steady error $e_{\mathrm{ramp}}(\infty) = \frac{8}{27}$.

Always verify closed-loop stability before applying the final value theorem: the formal $s \to 0$ limit is never a valid settling argument for an unstable loop.

## Phase lead is frequency dependent

Evaluating the lead compensator phase $\phi_C(\omega) = \angle C(j\omega) = \arctan(\omega/z) - \arctan(\omega/p)$ and setting its derivative to zero locates the peak phase-boost frequency $\omega_{\max}$ and maximum boost $\phi_{\max}$:

$$
\begin{aligned}
\frac{d\phi_C}{d\omega} &= \frac{z}{z^2 + \omega^2} - \frac{p}{p^2 + \omega^2} = 0 \implies z(p^2 + \omega^2) = p(z^2 + \omega^2) \implies \omega_{\max} = \sqrt{pz}, \\
\tan\phi_{\max} &= \frac{\sqrt{p/z} - \sqrt{z/p}}{1 + 1} = \frac{p - z}{2\sqrt{pz}} \implies \sin\phi_{\max} = \frac{p - z}{p + z} > 0 \quad (p > z > 0).
\end{aligned}
$$

Evaluating at the rehearsal parameters ($p = 6$, $K = 12$, $z = 8/3$):

$$
\begin{aligned}
\omega_{\max} &= \sqrt{6 \times \frac{8}{3}} = \sqrt{16} = 4, \qquad \phi_{\max} = \arcsin\!\left(\frac{6 - 8/3}{6 + 8/3}\right) = \arcsin\!\left(\frac{5}{13}\right) \approx 22.619865^\circ, \\
|C(j4)| &= 12\sqrt{\frac{16 + 64/9}{16 + 36}} = 12\sqrt{\frac{208/9}{52}} = 8, \qquad |P(j4)| = \frac{1}{4\sqrt{4^2 + 2^2}} = \frac{1}{4\sqrt{20}}, \\
|L(j4)| &= |C(j4)\,P(j4)| = \frac{8}{4\sqrt{20}} = \frac{1}{\sqrt{5}} \approx 0.44721360.
\end{aligned}
$$

Because $|L(j4)| = 1/\sqrt{5} < 1$, the frequency of maximum controller phase boost ($\omega_{\max} = 4$) is **not** the open-loop unity-gain crossover frequency in this design. Phase margin must always be evaluated at the actual crossover where $|L(j\omega_{\mathrm{gc}})| = 1$ using unwrapped phase, never assumed equal to $\phi_{\max}$. A lead compensator raises high-frequency magnitude as well as phase and can push crossover into frequencies where unmodeled lags live.

## Proper response, state realization and verification

Writing a compatible one-state realization of $C(s)$ makes the internal controller state explicit. Letting $w$ obey $\dot{w} = -p w + e$ with output $u = K e + K(z - p)w$ reproduces the exact zero-initial-state transfer function:

$$
\begin{aligned}
\dot{w} &= -p\,w + e, \qquad u = K\,e + K(z - p)\,w, \\
C(s) &= \frac{U(s)}{E(s)} = K + \frac{K(z - p)}{s + p} = K\,\frac{s + z}{s + p}.
\end{aligned}
$$

Coupling this controller state with the two plant states ($\dot{x}_1 = x_2$, $\dot{x}_2 = -2x_2 + u$, $e = r - x_1$) yields the three-state homogeneous closed-loop matrix

$$
A_{\mathrm{cl}} = \begin{pmatrix} 0 & 1 & 0 \\ -K & -2 & K(z - p) \\ -1 & 0 & -p \end{pmatrix}, \qquad \det(sI - A_{\mathrm{cl}}) = s^3 + (p + 2)s^2 + (2p + K)s + Kz,
$$

confirming exact agreement between the state-space eigenvalues and the matched cubic without hidden cancellations. A nonzero initial controller state $w(0) \ne 0$ adds its own transient that zero-state transfer functions omit.

The finite pole $s = -p$ distinguishes this proper compensator from an ideal unbounded differentiator: its DC gain is $C(0) = Kz/p$, while its high-frequency gain saturates at $K$ rather than growing unboundedly. Even that finite gain boost ($K/(Kz/p) = p/z$) still amplifies high-frequency measurement noise, so a stable pole does not guarantee an acceptable noise or actuator-effort budget.

To verify a design numerically, implement the coupled differential equations directly, check the simulated time response against the target modes, and verify steady ramp error, equilibrium residuals, nonzero initial conditions and step-size refinement. Then perturb one documented plant parameter, recompute the closed-loop roots and tracking error, and record the comparison as a conditional model study rather than an unconditional robustness claim.

[MIT OCW 2.004 Spring 2008 calendar](https://ocw.mit.edu/courses/2-004-dynamics-and-control-ii-spring-2008/pages/calendar/) lectures 25–34 provide link-only root-locus/frequency scope; selected [16.30 Fall 2010 lecture topics](https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/pages/lecture-notes/) 2–4 support the classical-design connection. All controller examples and explanations here are original and AI-assisted, with no source problem, circuit, code or figure imported. General compensation synthesis, physical implementation, workload and qualified review remain open; the package stays partial and unreviewed.
