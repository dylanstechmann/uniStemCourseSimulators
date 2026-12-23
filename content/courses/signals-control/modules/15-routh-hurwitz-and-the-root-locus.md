# Closed-loop poles as the gain changes: Routh–Hurwitz and the root locus

The feedback lesson showed that closing a loop replaces the plant's poles with the roots of $1 + G(s) = 0$. With a proportional controller of gain $K$, the open loop is $L(s) = K G(s)$, so the closed-loop poles trace paths in the complex $s$-plane as $K$ varies. This lesson answers two questions about that motion without factoring a polynomial at every gain. The **Routh–Hurwitz criterion** determines the exact gain range for which every closed-loop pole lies in the open left half-plane. The **root locus** sketches where the poles travel as $K$ increases from $0$ to $\infty$. All plants and numbers are synthetic teaching models.

The undergraduate [MIT OCW 2.004 Dynamics and Control II (Spring 2008) calendar](https://www.ocw.mit.edu/courses/2-004-dynamics-and-control-ii-spring-2008/pages/calendar/) spends lectures 25–29 on Routh–Hurwitz stability and root-locus development, directly after closed-loop steady-state error and before Bode plots. This lesson follows that placement within the local feedback week and uses 2.004 as a scope comparator only. It reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Build a Routh array for a closed-loop characteristic polynomial, find the range of proportional gain that keeps the loop stable, and count right-half-plane poles from sign changes.
2. Sketch a root locus from its construction rules (start and end points, real-axis segments, asymptotes and centroid, breakaway point, imaginary-axis crossing) and read gains from it.
3. Connect the stability limit to the gain margin, and state what these polynomial methods cannot handle, including time delay.

## The characteristic polynomial with a gain

Take the synthetic third-order plant $G(s) = \frac{1}{(s + 1)(s + 2)(s + 3)}$—representing three cascaded first-order lags (such as a heater, vessel wall, and sensor)—under proportional gain $K$ and unity negative feedback. Clearing the denominator of $1 + K G(s) = 0$ yields the closed-loop characteristic polynomial:

$$
\begin{aligned}
1 + \frac{K}{(s + 1)(s + 2)(s + 3)} &= 0, \\
(s + 1)(s + 2)(s + 3) + K &= s^3 + 6s^2 + 11s + (6 + K) = 0.
\end{aligned}
$$

At $K = 0$, the closed-loop poles coincide with the open-loop poles $s = -1, -2, -3$. As $K$ increases, only the constant coefficient $6 + K$ changes, yet all three roots move.

A quick necessary check needs no array: for a real-coefficient polynomial to have all roots strictly in the left half-plane, **every coefficient must be nonzero and share the same sign**. Here $1 > 0$, $6 > 0$, $11 > 0$, and $6 + K > 0$ require $K > -6$. Beyond second order, however, all-positive coefficients are necessary but **not sufficient**: a cubic with strictly positive coefficients can still possess a complex-conjugate pair of unstable right-half-plane roots.

## The Routh array

For a general cubic $a_3 s^3 + a_2 s^2 + a_1 s + a_0$ ($a_3 > 0$), forming the Routh array gives the exact stability condition $a_2 a_1 - a_3 a_0 > 0$ alongside $a_2 > 0$ and $a_0 > 0$:

| Row | First column | Second column |
| --- | --- | --- |
| $s^3$ | $a_3 = 1$ | $a_1 = 11$ |
| $s^2$ | $a_2 = 6$ | $a_0 = 6 + K$ |
| $s^1$ | $\dfrac{a_2 a_1 - a_3 a_0}{a_2} = \dfrac{66 - (6 + K)}{6} = \dfrac{60 - K}{6}$ | $0$ |
| $s^0$ | $a_0 = 6 + K$ | |

By the **Routh–Hurwitz criterion**, when no first-column entry vanishes, the **number of sign changes in the first column equals the number of open right-half-plane roots**. All roots lie in $\Re(s) < 0$ if and only if every first-column entry is strictly positive:

$$
\frac{60 - K}{6} > 0 \quad \text{and} \quad 6 + K > 0 \implies -6 < K < 60, \qquad \text{or } \mathbf{0 < K < 60} \text{ for positive gain}.
$$

Checking three representative gains illustrates stability, instability, and the marginal crossing:

- At $K = 10$, the first column is $(1,\,6,\,8.33,\,16)$: zero sign changes, so the closed loop is asymptotically stable.
- At $K = 100$, the first column is $(1,\,6,\,-6.67,\,106)$: two sign changes ($+6 \to -6.67 \to +106$), indicating **two right-half-plane poles**.
- At $K = 60$, the $s^1$ row vanishes identically. Forming the even **auxiliary polynomial** from the preceding $s^2$ row locates the pure imaginary crossing roots directly:

$$
A(s) = 6s^2 + (6 + 60) = 6s^2 + 66 = 0 \implies s = \pm j\sqrt{11} \approx \pm j\,3.32\,\mathrm{rad/s}.
$$

Thus at $K = 60$ the loop is marginally stable and oscillates at $\omega = \sqrt{11} \approx 3.32\,\mathrm{rad/s}$.

## Sketching the root locus

The **root locus** is the set of all $s \in \mathbb{C}$ satisfying $1 + K G(s) = 0$ for $K > 0$, equivalently the **angle and magnitude conditions**:

$$
\angle G(s) = (2\ell + 1)\pi \quad (\ell \in \mathbb{Z}), \qquad K = \frac{1}{|G(s)|}.
$$

Five construction rules sketch the locus of $G(s) = \frac{1}{(s + 1)(s + 2)(s + 3)}$ without numerical root finding:

1. **Start and end.** There are $n = 3$ open-loop poles ($-1, -2, -3$) and $m = 0$ finite zeros. The $3$ branches start at the open-loop poles ($K = 0$) and all $n - m = 3$ branches travel to infinity as $K \to \infty$.
2. **Real-axis segments.** A point on the real axis belongs to the locus iff an **odd** number of real open-loop poles and zeros lie to its right. Here that selects $(-2, -1)$ and $(-\infty, -3)$.
3. **Asymptotes and centroid.** The $n - m = 3$ infinite branches approach straight lines intersecting the real axis at the **centroid** $\sigma_a$ with angles $\theta_\ell$:

$$
\begin{aligned}
\sigma_a &= \frac{\sum p_k - \sum z_i}{n - m} = \frac{(-1) + (-2) + (-3) - 0}{3} = \mathbf{-2}, \\
\theta_\ell &= \frac{(2\ell + 1)\cdot 180^\circ}{n - m} = \pm 60^\circ,\; 180^\circ \qquad (\ell = 0, 1, 2).
\end{aligned}
$$

4. **Breakaway point.** On $(-2, -1)$, two branches collide and depart into the complex plane where $K(s) = -(s + 1)(s + 2)(s + 3) = -(s^3 + 6s^2 + 11s + 6)$ attains a local maximum:

$$
\begin{aligned}
\frac{dK}{ds} &= -(3s^2 + 12s + 11) = 0 \implies s = \frac{-12 \pm \sqrt{144 - 132}}{6} = -2 \pm \frac{1}{\sqrt{3}}, \\
s_b &= -2 + \frac{1}{\sqrt{3}} = \mathbf{-1.423} \in (-2, -1), \qquad K_b = K(s_b) = \frac{2}{3\sqrt{3}} = \mathbf{0.385}.
\end{aligned}
$$

   At $K = 0.385$, the two dominant poles coincide at $s = -1.423$ (critically damped).
5. **Imaginary-axis crossing.** From the Routh auxiliary polynomial above, the two complex branches cross the imaginary axis at $s = \pm j\sqrt{11} \approx \pm j\,3.32$ when $K = 60$.

Putting all five pieces together: as $K$ increases from $0$, the poles from $-1$ and $-2$ move toward one another, meet at $s = -1.423$ ($K = 0.385$), split into a complex-conjugate pair bending toward the $\pm 60^\circ$ asymptotes, and cross into the right half-plane at $K = 60$. Meanwhile, the third pole moves monotonically leftward from $-3$ toward $-\infty$.

## Reading a design gain from the locus

Constant damping ratio $\zeta$ corresponds to a ray in the left half-plane making angle $\beta = \arccos\zeta$ with the negative real axis. For $\zeta = 0.5$, $\beta = \arccos(0.5) = 60^\circ$. Intersecting that ray with the complex locus branch yields

$$
K \approx \mathbf{8.00}, \qquad s_{1,2} = -0.917 \pm j\,1.588, \qquad s_3 = -4.17, \qquad s_1 + s_2 + s_3 = -6.
$$

Because the real pole at $-4.17$ is roughly $4.5$ times farther left than the complex pair's real part ($-0.917$), the complex pair dominates the transient, giving approximately $16\%$ step overshoot from the second-order formula. Notice the root-sum invariance check: by Vieta's formula, $s_1 + s_2 + s_3 = -a_2 = -6$ for every value of $K$.

## Stability limit and gain margin

The Routh gain limit $K_{\max} = 60$ connects directly to the frequency-domain gain margin at any nominal gain $K_0 \in (0, 60)$:

$$
\begin{aligned}
\mathrm{GM} &= \frac{60}{K_0} \qquad \bigl(\text{for } K_0 = 10:\; \mathrm{GM} = 6 \implies 20\log_{10} 6 \approx 15.6\,\mathrm{dB}\bigr), \\
\bigl|G(j\sqrt{11})\bigr| &= \frac{1}{\sqrt{1^2 + 11}\,\sqrt{2^2 + 11}\,\sqrt{3^2 + 11}} = \frac{1}{\sqrt{12}\cdot\sqrt{15}\cdot\sqrt{20}} = \frac{1}{\sqrt{3600}} = \frac{1}{60}.
\end{aligned}
$$

At $\omega_{\mathrm{pc}} = \sqrt{11}\,\mathrm{rad/s}$, $\angle G(j\sqrt{11}) = -\arctan(\sqrt{11}) - \arctan(\sqrt{11}/2) - \arctan(\sqrt{11}/3) = -180^\circ$ and $|K G(j\sqrt{11})| = 1$ precisely when $K = 60$, confirming full agreement between Routh–Hurwitz and Bode margin analysis.

## Common mistakes

- Treating all-positive coefficients as proof of stability for third- and higher-order polynomials.
- Counting negative entries rather than **sign changes** in the Routh first column.
- Placing real-axis locus segments to the left of an even number of poles and zeros.
- Computing the centroid from poles only when the open loop also has finite zeros.
- Reading the breakaway gain $K_b$ as a stability limit; it marks where poles become complex, not where they become unstable.
- Applying Routh–Hurwitz directly to a loop containing a pure time delay, whose characteristic equation is transcendental rather than polynomial.

## Worked example

**Problem.** For the same plant $G(s) = \frac{1}{(s + 1)(s + 2)(s + 3)}$ with proportional gain $K_0 = 20$, determine whether the closed loop is stable, compute its gain margin, and compare its dominant poles with the $\zeta = 0.5$ design.

**Step 1: Routh first column.** Substituting $K = 20$ into the array gives

$$
a_3 = 1, \qquad a_2 = 6, \qquad b_1 = \frac{66 - 26}{6} = \frac{40}{6} = 6.67, \qquad a_0 = 6 + 20 = 26.
$$

All four entries are strictly positive (zero sign changes), so the closed loop is asymptotically stable.

**Step 2: gain margin.**

$$
\mathrm{GM} = \frac{60}{20} = \mathbf{3}, \qquad \mathrm{GM}_{\mathrm{dB}} = 20\log_{10}(3) \approx 9.5\,\mathrm{dB}.
$$

**Step 3: position along the root locus.** Since $K_0 = 20$ lies well above the $\zeta = 0.5$ gain of $8.00$, the complex pair has moved further along its branch toward the imaginary axis (smaller damping angle $\beta > 60^\circ$), reducing damping $\zeta$ and increasing step overshoot relative to the $\zeta = 0.5$ design. Raising $K$ buys speed and smaller steady-state error at the cost of damping and stability margin.

## Limits of this lesson

All plants and numbers are synthetic, and the analysis assumes a linear, time-invariant, rational model with proportional control and no actuator saturation. A pure time delay $e^{-sT}$ makes the characteristic equation transcendental ($D(s) + K N(s) e^{-sT} = 0$). Routh–Hurwitz cannot then be applied directly, and the frequency/delay-margin analysis of the margins lesson is needed (a Padé approximation would be only an approximation). Root-locus rules give a geometric sketch rather than exact pole coordinates; precise numerical values here come from solving the polynomial. A model that is stable for a gain range says nothing about unmodeled dynamics, and nothing here is a controller setting or a statement about any real device.
