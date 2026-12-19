# Polymer Biophysics: Freely Jointed vs. Worm-Like Chain & Entropic Elasticity

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Freely Jointed Chain (FJC) vs. Worm-Like Chain (WLC)

Biopolymers—double-stranded DNA (dsDNA), single-stranded nucleic acids, unfolded polypeptides, and actin filaments—span orders of magnitude in bending stiffness. Two canonical statistical-mechanical models frame their conformations:

1. **Freely Jointed Chain (FJC):** Models a chain of contour length $L$ as $N$ rigid links of Kuhn length $b_K$ ($L = N b_K$) joined by frictionless hinges ($\langle \hat{t}_i \cdot \hat{t}_j \rangle = \delta_{ij}$), giving $\langle R^2 \rangle_{\text{FJC}} = N b_K^2 = b_K L$. At small extensions ($x \ll L$), stretching restricts conformational entropy ($\Delta F = -T\Delta S$), yielding an entropic Hookean spring $k_{\text{FJC}} = \frac{3 k_B T}{b_K L}$ whose tension *increases* with temperature—opposite to an enthalpic metal wire.
2. **Worm-Like Chain (WLC):** Models a continuously bendable inextensible rod of contour length $L$ and bending rigidity $\kappa$ ($\text{J}\cdot\text{m}$ or $\text{pN}\cdot\text{nm}^2$) with bending energy:
   $$E_{\text{bend}} = \frac{\kappa}{2} \int_0^L \left|\frac{d\hat{t}}{ds}\right|^2 ds.$$
   Thermal noise decorrelates unit tangents exponentially over the **persistence length** $L_p$:
   $$\langle \hat{t}(s) \cdot \hat{t}(s') \rangle = \exp\!\left(-\frac{|s - s'|}{L_p}\right), \qquad L_p = \frac{\kappa}{k_B T}.$$
   Physiological dsDNA has $L_p \approx 50\text{ nm}$ ($b_K \approx 100\text{ nm}$), F-actin reaches $15\text{–}17\ \mu\text{m}$, and microtubules reach millimeters.

## 2. First-Principles Derivation: Kratky–Porod Integral & High-Force Bending Modes

### 2.1 Exact Double-Integral Derivation of Kratky–Porod $\langle R^2 \rangle_{\text{WLC}}$
Writing the end-to-end vector as $\mathbf{R} = \int_0^L \hat{t}(s)\,ds$ and taking the thermal expectation of $\mathbf{R}\cdot\mathbf{R}$ yields a symmetric double integral over $[0, L]^2$:

$$\langle R^2 \rangle_{\text{WLC}} = \int_0^L ds \int_0^L ds'\, \langle \hat{t}(s)\cdot\hat{t}(s') \rangle = 2 \int_0^L ds \int_0^s ds'\, e^{-(s - s')/L_p}.$$

Evaluating the inner integral via $u = s - s'$ gives $\int_0^s e^{-u/L_p}\,du = L_p(1 - e^{-s/L_p})$. Integrating over $s \in [0, L]$ yields:

$$\langle R^2 \rangle_{\text{WLC}} = 2 L_p \int_0^L \left(1 - e^{-s/L_p}\right) ds = 2 L_p \left[s + L_p e^{-s/L_p}\right]_0^L = 2 L_p L \left[1 - \frac{L_p}{L}\left(1 - e^{-L/L_p}\right)\right].$$

Checking both limits verifies physical consistency:
- **Flexible limit ($L \gg L_p$):** $\langle R^2 \rangle_{\text{WLC}} \to 2 L_p L$, proving exact mapping to an FJC with Kuhn length $b_K = 2 L_p$.
- **Rigid-rod limit ($L \ll L_p$):** Expanding $e^{-\varepsilon} = 1 - \varepsilon + \frac{1}{2}\varepsilon^2 - \frac{1}{6}\varepsilon^3 + \cdots$ ($\varepsilon = L/L_p$) gives $\langle R^2 \rangle_{\text{WLC}} = L^2\left(1 - \frac{L}{3 L_p} + \cdots\right) \to L^2$.

### 2.2 Transverse Bending Fourier Modes and High-Force Asymptotic Scaling
Under strong axial tension $F \gg k_B T / L_p$ along $\hat{z}$, tangent fluctuations $\mathbf{t}_\perp(s) = (t_x, t_y)$ stay small ($|\mathbf{t}_\perp| \ll 1$), so $t_z = \sqrt{1 - |\mathbf{t}_\perp|^2} \approx 1 - \frac{1}{2}|\mathbf{t}_\perp|^2$ and $x \approx L - \frac{1}{2}\int_0^L |\mathbf{t}_\perp|^2 ds$. The effective Hamiltonian $H = E_{\text{bend}} - F x$ becomes quadratic:

$$H + F L \approx \frac{1}{2} \int_0^L \left[\kappa \left|\frac{d\mathbf{t}_\perp}{ds}\right|^2 + F |\mathbf{t}_\perp|^2\right] ds.$$

Expand each transverse polarization $\alpha \in \{x, y\}$ in orthonormal bending modes $q_n = n\pi / L$ ($n = 1, 2, \dots$) with free-end boundary conditions ($t'_\alpha(0) = t'_\alpha(L) = 0$):

$$t_\alpha(s) = \sqrt{\frac{2}{L}} \sum_{n=1}^{\infty} a_{\alpha,n} \cos(q_n s) \implies H + F L = \frac{1}{2} \sum_{\alpha \in \{x, y\}} \sum_{n=1}^{\infty} \left(\kappa q_n^2 + F\right) a_{\alpha,n}^2.$$

By equipartition ($\frac{1}{2}(\kappa q_n^2 + F)\langle a_{\alpha,n}^2 \rangle = \frac{1}{2}k_B T$), every bending mode carries variance $\langle a_{\alpha,n}^2 \rangle = \frac{k_B T}{\kappa q_n^2 + F}$. Summing both transverse polarizations gives the fractional extension deficit:

$$1 - \frac{\langle x \rangle}{L} = \frac{1}{2L} \int_0^L \langle t_x^2 + t_y^2 \rangle\,ds = \frac{1}{L} \sum_{n=1}^{\infty} \frac{k_B T}{\kappa q_n^2 + F}.$$

In the long-chain continuum limit ($L \gg \sqrt{\kappa/F}$, $dn = \frac{L}{\pi}\,dq$):

$$1 - \frac{\langle x \rangle}{L} \approx \frac{1}{\pi} \int_0^{\infty} \frac{k_B T}{\kappa q^2 + F}\,dq = \frac{k_B T}{\pi \sqrt{\kappa F}} \left[\arctan\!\left(q\sqrt{\frac{\kappa}{F}}\right)\right]_0^{\infty} = \frac{k_B T}{2\sqrt{\kappa F}} = \sqrt{\frac{k_B T}{4 F L_p}},$$

using $\kappa = k_B T L_p$. Inverting yields the inverse-square WLC divergence $F \approx \frac{k_B T}{4 L_p (1 - x/L)^2}$, distinct from the $(1 - x/L)^{-1}$ FJC high-force law because continuous short-wavelength bending modes resist alignment down to the thermal deflection scale $\sqrt{\kappa / F}$.

## 3. Marko–Siggia Entropic Force–Extension Interpolation

Interpolating between low-force linear elasticity ($F \approx \frac{3 k_B T}{2 L_p} \frac{x}{L}$, obtained by expanding $\frac{1}{4(1-u)^2} - \frac{1}{4} + u = \frac{3}{2}u + \frac{3}{4}u^2 + \cdots$ for $u = x/L \ll 1$) and the derived high-force $(1 - x/L)^{-2}$ asymptote gives the **Marko–Siggia WLC formula** (accurate to within $\sim 10\%$ across the entire force range):

$$F(x) = \frac{k_B T}{L_p}\left[\frac{1}{4(1 - x/L)^2} - \frac{1}{4} + \frac{x}{L}\right], \qquad \tilde{f} \equiv \frac{F L_p}{k_B T}.$$

Physically, tension introduces a force-dependent deflection length $\ell_F = \sqrt{\kappa / F} = L_p / \sqrt{\tilde{f}}$: bending modes shorter than $\ell_F$ remain thermally excited while longer modes are pulled straight. For dsDNA ($L_p = 50\text{ nm}$ at $298\text{ K}$), $k_B T / L_p \approx 0.0823\text{ pN}$, so nonlinear stiffening ($\tilde{f} \gg 1$) already governs by $F \sim 1\text{ pN}$.

## 4. Quantitative Scaling & Regime Comparison

| Polymer Regime | Dimensionless Criterion | End-to-End / Force–Extension Law | Representative Biopolymer |
| --- | --- | --- | --- |
| Rigid rod | $L / L_p \ll 1$ | $\langle R^2 \rangle \approx L^2(1 - L/(3 L_p))$ | Short dsDNA ($10\text{ nm}$), microtubules |
| Semiflexible crossover | $L / L_p \sim 1\text{–}10$ | Full Kratky–Porod finite-$L$ expression | F-actin ($\sim 10\ \mu\text{m}$), chromatin |
| Flexible ideal coil | $L / L_p \gg 1$ | $\langle R^2 \rangle \approx 2 L_p L = b_K L$ | Long genomic dsDNA, unfolded chains |
| Low-force Hookean | $\tilde{f} \ll 1$ | $F \approx \frac{3 k_B T}{2 L_p}\frac{x}{L}$ (entropic spring) | dsDNA at $F < 0.05\text{ pN}$ |
| High-force WLC | $\tilde{f} \gg 1,\; F \ll K_0$ | $1 - x/L \approx \sqrt{k_B T / (4 F L_p)}$ | dsDNA at $F \approx 0.5\text{–}10\text{ pN}$ |
| High-force FJC contrast | $F b_K / (k_B T) \gg 1$ | $1 - x/L \approx k_B T / (F b_K)$ | ssDNA / discrete-link polymers |
| Extensible backbone | $F \gtrsim 10\text{–}20\text{ pN}$ | $x/L \approx 1 - \sqrt{k_B T / (4 F L_p)} + F/K_0$ | dsDNA ($K_0 \approx 1000\text{ pN}$) below $65\text{ pN}$ |

## 5. Worked Example: Synthetic Polymer Extension & Stiffness Comparison

Consider a synthetic inextensible WLC construct `SynthPolymer-3` with $L = 300\text{ nm}$ and $L_p = 50.0\text{ nm}$ at $T = 298.0\text{ K}$ ($k_B T = 4.114\text{ pN}\cdot\text{nm}$).

1. **Bending rigidity and Kuhn length:** $\kappa = k_B T L_p = 205.7\text{ pN}\cdot\text{nm}^2$; equivalent Kuhn length $b_K = 2 L_p = 100.0\text{ nm}$ ($N = 3.0$).
2. **Exact Kratky–Porod RMS size ($L/L_p = 6.0$):**
   $$\langle R^2 \rangle = 2(50.0)(300)\left[1 - \frac{1}{6}(1 - e^{-6})\right] = 25012\text{ nm}^2 \implies R_{\text{rms}} = 158.15\text{ nm},$$
   showing a $9.5\%$ finite-length correction relative to $\sqrt{2 L_p L} = 173.2\text{ nm}$.
3. **Marko–Siggia vs. Fourier asymptotic at $x = 240\text{ nm}$ ($x/L = 0.80$):**
   $$F = \frac{4.114}{50.0}\left[\frac{1}{4(0.20)^2} - 0.25 + 0.80\right] = 0.08228 \times 6.80 = 0.5595\text{ pN}.$$
   The high-force asymptotic gives $1 - x/L = \sqrt{4.114 / (4 \times 0.5595 \times 50.0)} = 0.1917$ (within $4.2\%$ of $0.200$ at $\tilde{f} = 6.80$). At $x/L = 0.90$, $(1 - x/L)^{-2}$ quadruples, raising $F$ to $2.110\text{ pN}$.

## 6. Model Breakdown, Experimental Confounders, and Non-Operational Disclaimers

### Model Breakdown & Experimental Confounders
- **Enthalpic backbone stretching and overstretching:** Above $10\text{–}15\text{ pN}$, dsDNA stretches enthalpically ($+F/K_0$, $K_0 \sim 1000\text{ pN}$) and undergoes a cooperative B–S overstretching transition near $65\text{ pN}$ that elongates $L$ by $\sim 70\%$.
- **Electrostatic stiffening (Odijk–Skolnick–Fixman):** Lowering monovalent salt expands $\lambda_D$, adding an electrostatic rigidity $\Delta L_p^{\text{el}} \propto \lambda_D^2 / \ell_B$ that stiffens charged polymers below $10\text{ mM}$ salt.
- **Excluded volume and short-tether clamping:** Self-avoiding coils swell as $R_{\text{rms}} \propto L^{3/5}$ in good solvent, while bead surface attachment geometry and rotational offsets bias fitted $L_p$ downward in short tethers ($L/L_p \lesssim 10$).
- **Sequence bends and secondary structure:** Intrinsic A-tract curvature or base-paired hairpins create force plateaus and sawtooth jumps absent from homogeneous WLC theory.

All constructs and values are synthetic teaching models; no experimental pulling protocol or diagnostic interpretation is provided.
