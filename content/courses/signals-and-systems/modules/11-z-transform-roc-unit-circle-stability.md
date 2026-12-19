# Z-Transform: Region of Convergence, Unit-Circle Stability, Partial Fractions, and Transfer Functions

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or control-certification claims.

## 1. Bilateral Z-Transform and Annular Regions of Convergence

The bilateral Z-transform maps a discrete-time sequence $x[n]$ onto the complex $z$-plane via $z = r e^{j\omega}$:

$$X(z) = \sum_{n=-\infty}^{\infty} x[n]\,z^{-n}, \qquad \text{ROC} = \left\{z \in \mathbb{C} : \sum_{n=-\infty}^{\infty} |x[n]|\,|z|^{-n} < \infty\right\}.$$

Evaluating $X(z)$ on the unit circle $z = e^{j\omega}$ ($|z| = 1$) recovers the DTFT whenever the unit circle lies inside the ROC. Analogous to vertical strips in the $s$-plane, Z-transform ROCs form **concentric rings (annuli)** centered at the origin containing no poles:
- Right-sided sequences have exterior ROCs $|z| > R_+$ extending outward from the outermost finite pole (possibly excluding $z = \infty$ if $x[n] \neq 0$ for some $n < 0$).
- Left-sided sequences have interior ROCs $|z| < R_-$ extending inward from the innermost nonzero pole (possibly excluding $z = 0$ if $x[n] \neq 0$ for some $n > 0$).
- Two-sided sequences require annular ROCs $R_1 < |z| < R_2$.

Specifically, the fundamental causal and anti-causal geometric pairs are:

$$a^n u[n] \longleftrightarrow \frac{1}{1 - a z^{-1}} \; (|z| > |a|), \qquad -a^n u[-n-1] \longleftrightarrow \frac{1}{1 - a z^{-1}} \; (|z| < |a|).$$

An LTI system is **BIBO stable** if and only if its ROC includes the unit circle $|z| = 1$. Therefore, **a causal rational DT LTI system is BIBO stable if and only if all of its poles lie strictly inside the unit circle ($|p_k| < 1$)**.

## 2. Difference Equations, Transfer Functions, and Partial-Fraction Inversion

Applying the time-shift property $\mathcal{Z}\{x[n - k]\} = z^{-k} X(z)$ to an LCCDE $\sum_{k=0}^N a_k y[n - k] = \sum_{m=0}^M b_m x[n - m]$ under initial rest produces the rational transfer function:

$$H(z) = \frac{Y(z)}{X(z)} = \frac{\sum_{m=0}^{M} b_m z^{-m}}{\sum_{k=0}^{N} a_k z^{-k}}.$$

To invert proper rational $H(z)$ (with $M < N$ after polynomial long division if needed), expand in $z^{-1}$:

$$H(z) = \sum_{k=1}^{N} \frac{A_k}{1 - p_k z^{-1}}, \qquad A_k = \left.(1 - p_k z^{-1}) H(z)\right|_{z = p_k},$$

matching each pole $p_k$ to causal $A_k p_k^n u[n]$ if $|z| > |p_k|$ lies inside the ROC, or anti-causal $-A_k p_k^n u[-n-1]$ if $|z| < |p_k|$ lies inside the ROC. For causal systems with all $|p_k| < 1$, DC gain equals $H(1)$ and steady-state step response matches $H(1)$.

## 3. Worked Example: Causal Partial Fractions, Two-Sided Inversion, and DC Gain

1. **Causal Partial-Fraction Inversion:** Let $H(z) = \frac{1 + 0.1 z^{-1}}{(1 - 0.5 z^{-1})(1 + 0.2 z^{-1})}$ with ROC $|z| > 0.5$. Evaluating residues in $z$:
   $$A_1 = \left.\frac{1 + 0.1 z^{-1}}{1 + 0.2 z^{-1}}\right|_{z=0.5} = \frac{1 + 0.2}{1 + 0.4} = \frac{6}{7}, \qquad A_2 = \left.\frac{1 + 0.1 z^{-1}}{1 - 0.5 z^{-1}}\right|_{z=-0.2} = \frac{1 - 0.5}{1 + 2.5} = \frac{1}{7}.$$
   Hence $h[n] = \frac{6}{7}(0.5)^n u[n] + \frac{1}{7}(-0.2)^n u[n]$, giving $h[2] = \frac{6}{7}(0.25) + \frac{1}{7}(0.04) = \frac{1.54}{7} = 0.220$.
2. **Two-Sided Annular ROC:** Let $X(z) = \frac{1}{1 - 0.4 z^{-1}} + \frac{1}{1 - 2.5 z^{-1}}$ with ROC $0.4 < |z| < 2.5$. Since the unit circle sits inside the annulus, $x[n] = 0.4^n u[n] - 2.5^n u[-n-1]$ is absolutely summable, with $x[1] = 0.4$ and $x[-1] = -2.5^{-1} = -0.4$.
3. **IIR DC Gain:** For $H(z) = \frac{0.2(1 + z^{-1})^2}{1 - 0.4 z^{-1} + 0.2 z^{-2}}$, $H(1) = \frac{0.2 \times 4}{1 - 0.4 + 0.2} = \frac{0.8}{0.8} = 1.0$.

## 4. Model Assumptions and Scope Boundaries

Repeated poles ($1/(1 - p z^{-1})^m$) introduce polynomial weights $\binom{n+m-1}{m-1} p^n u[n]$; always confirm pole multiplicity before applying simple-pole residue formulas. Unilateral initial-value shifts $\mathcal{Z}_+\{y[n-1]\} = z^{-1} Y_+(z) + y[-1]$ are required when nonzero initial memory is present.
