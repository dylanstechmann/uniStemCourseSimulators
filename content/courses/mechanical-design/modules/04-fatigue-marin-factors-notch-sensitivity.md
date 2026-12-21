# High-Cycle Fatigue I: S–N Basquin Curves, Marin Factors, and Notch Sensitivity

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational heat-treatment recipe or qualified aerospace/automotive fatigue life sign-off.

## 1. Rotary-Bending Endurance Limit and S–N Regimes

Machines fail far more frequently by cyclic fatigue at nominal stresses below static yield $S_y$ than by single-cycle overload. In R. R. Moore rotating-beam testing, mirror-polished $d_0 = 7.62\text{ mm}$ specimens experience completely reversed sinusoidal bending ($\sigma_m = 0, R = -1$). For wrought carbon and low-alloy steels with ultimate tensile strength $S_{ut} \le 1400\text{ MPa}$, the median laboratory endurance limit at $N = 10^6$ cycles scales closely as $S_e' \approx 0.50\,S_{ut}$; above $1400\text{ MPa}$, non-metallic inclusion sensitivity caps $S_e' \approx 700\text{ MPa}$ because microcrack nucleation from inclusions dominates matrix strength.

Nonferrous face-centered cubic metals—aluminum, copper, and magnesium alloys—lack interstitial strain-aging dislocation pinning and therefore display **no horizontal endurance knee**; their fatigue strength continues decaying gradually past $10^7$ cycles and is typically quoted as a finite fatigue strength $S_f$ at $5 \times 10^8$ cycles.

## 2. Marin Endurance Modifying Factors

Real shafts, gears, and connecting rods are larger, rougher, sometimes loaded axially or torsionally, run at elevated temperatures, and demand far higher survival reliability than a $50\%$ laboratory median. Joseph Marin's multiplicative model reduces $S_e'$ to the component's corrected endurance limit $S_e$:

$$S_e = k_a\,k_b\,k_c\,k_d\,k_e\,S_e'.$$

- **Surface factor $k_a = a\,S_{ut}^b$ ($S_{ut}$ in MPa):** Empirical surface-roughness correlations use $a = 1.58, b = -0.085$ (ground), $a = 4.51, b = -0.265$ (machined or cold-drawn), $a = 57.7, b = -0.718$ (hot-rolled), and $a = 272, b = -0.995$ (as-forged), showing why high-strength steels suffer steep penalties if left rough.
- **Size factor $k_b$:** For rotating circular shafts in bending or torsion, $k_b = (d / 7.62)^{-0.107}$ for $7.62 \le d \le 51\text{ mm}$ and $k_b = 1.51\,d^{-0.157}$ for $51 < d \le 254\text{ mm}$; for pure axial loading, stress is uniform across the section so $k_b = 1.0$.
- **Load factor $k_c$:** $k_c = 1.0$ (bending), $0.85$ (axial—penalizing both full-volume uniform stress and unavoidable load-eccentricity alignment errors), and $0.59$ (pure torsion, reflecting distortion-energy shear yield $1/\sqrt{3} \approx 0.577$).
- **Temperature factor $k_d$:** Near $1.0$ at ambient temperatures for steels, dropping steadily above $350\,^\circ\text{C}$ as thermal activation eases dislocation glide.
- **Reliability factor $k_e$:** Shifts from the $50\%$ median downward to target survival probability $R$ ($1.000$ at $50\%$, $0.897$ at $90\%$, $0.868$ at $95\%$, $0.814$ at $99\%$, and $0.702$ at $99.99\%$).

## 3. First-Principles Derivation

### A. Statistical Stressed-Volume Scaling and Multiplicative Marin Structure

Why do Marin factors multiply rather than add, and why does diameter reduce bending endurance as $d^{-0.107}$? Fatigue crack initiation obeys **weakest-link extreme-value statistics** over independent surface/subsurface defect mechanisms (surface micro-scratches, stressed volume, multiaxial stress state, thermal softening, and statistical scatter). If each mechanism independently scales local effective crack-nucleation threshold stress by a dimensionless factor $k_j$, their combined threshold is the product $S_e = \left(\prod_j k_j\right) S_e'$.

To derive the size exponent $k_b$, consider a Weibull weakest-link survival probability $R(V) = \exp\!\left[-\frac{V_{\text{eff}}}{V_0}\left(\frac{\sigma}{S_0}\right)^{m_W}\right]$, where $V_{\text{eff}}$ is the highly stressed volume experiencing at least $95\%$ of peak outer-fiber stress ($V_{95}$). In a rotating circular shaft of diameter $d$ and effective length $L$, the annulus $0.95(d/2) \le r \le d/2$ has volume:

$$V_{95,\text{rot}} = \frac{\pi}{4}\left[d^2 - (0.95\,d)^2\right] L = 0.0766\,d^2\,L.$$

Holding survival probability constant between a shaft of diameter $d$ and the baseline R. R. Moore specimen of diameter $d_0 = 7.62\text{ mm}$ at identical gauge length requires $V_{95}\sigma^{m_W} = V_{95,0}(S_e')^{m_W}$, which solves directly to:

$$k_b = \frac{\sigma}{S_e'} = \left(\frac{V_{95,0}}{V_{95}}\right)^{1/m_W} = \left(\frac{d}{d_0}\right)^{-2/m_W}.$$

Matching Shigley's empirical bending exponent $-0.107$ corresponds to an effective Weibull shape modulus $m_W \approx 2 / 0.107 \approx 18.7$, closely consistent with wrought-steel fatigue scatter ($\text{COV} \approx 1.2 / m_W \approx 6.5\text{–}8\%$). Equating $V_{95}$ for a *non-rotating* circular shaft (where only top and bottom $95\%$ arcs carry peak stress, $V_{95,\text{non-rot}} = 0.01046\,d^2 L$) to $V_{95,\text{rot}}$ gives the classic equivalent diameter $d_e = \sqrt{0.01046 / 0.0766}\,d = 0.370\,d$.

Similarly, modeling endurance scatter at fixed geometry as Gaussian with mean $\mu = S_e'$ and empirically observed coefficient of variation $\text{COV} = \sigma_S / \mu \approx 0.08$, achieving survival probability $R = 1 - \Phi(-z_R)$ requires lowering allowable stress by $z_R$ standard deviations:

$$k_e = 1 - 0.08\,z_R.$$

Checking $R = 90\%$ ($z_R = 1.2816$) gives $k_e = 1 - 0.08(1.2816) = 0.8975$, and $R = 99\%$ ($z_R = 2.3263$) gives $k_e = 1 - 0.08(2.3263) = 0.8139$—reproducing standard Marin reliability tables from first principles.

### B. Neuber–Peterson Fatigue Notch Sensitivity ($K_f = 1 + q(K_t - 1)$)

Elastic theory predicts stress peak $K_t\sigma_{\text{nom}}$ right at a notch root ($x = 0$), yet experimental notched fatigue limits $S_{e,\text{notched}} = S_e / K_f$ consistently reveal $1 \le K_f \le K_t$, with the gap largest for very sharp radii $r$ in ductile low-strength steels. Physically, a fatigue microcrack cannot propagate across a grain unless the stress averaged over a characteristic **microstructural support length** $\rho^*$ ahead of the notch root exceeds the smooth endurance limit.

Because the elastic stress ahead of a notch of root radius $r$ decays over distance $x$ roughly as $\sigma(x) \approx \sigma_{\text{nom}}\left[1 + \frac{K_t - 1}{\sqrt{1 + c\,x / r}}\right]$, averaging or evaluating $\sigma(x)$ at critical distance $x = \rho^*$ reduces the excess stress above $\sigma_{\text{nom}}$ by a dimensionless **notch sensitivity** $q \in [0, 1]$:

$$K_f = 1 + q\,(K_t - 1), \qquad K_{fs} = 1 + q_s\,(K_{ts} - 1).$$

Two classical analytical closures link $q$ to root radius $r$ and material length parameter:

1. **Neuber formulation** (with Neuber constant $\sqrt{a}$ in $\text{mm}^{1/2}$, decreasing as $S_{ut}$ increases):
   $$q = \frac{1}{1 + \dfrac{\sqrt{a}}{\sqrt{r}}}.$$
2. **Peterson linear-gradient formulation** (with Peterson length constant $a_P$ in mm, scaling roughly as $a_P \approx 0.0254\left(\frac{2070}{S_{ut}}\right)^{1.8}$ for wrought steels in MPa):
   $$q = \frac{1}{1 + \dfrac{a_P}{r}}.$$

Both proofs expose two critical engineering limits: as $r \to \infty$ (gentle large fillets), $q \to 1$ and $K_f \to K_t$ (steep-gradient relief disappears); as steel strength $S_{ut}$ rises, microstructural length $\sqrt{a}$ shrinks, pushing $q \to 1$ and making high-strength heat-treated steels far more notch-sensitive than mild steels.

### C. Basquin Finite-Life Power-Law Interpolation ($10^3$ to $10^6$ Cycles)

In the high-cycle finite-life band ($10^3 \le N \le 10^6$), log-log $S$–$N$ data follow a straight line anchored at two reference coordinates: low-cycle boundary $(N_1 = 10^3, S_1 = f\,S_{ut})$ (where $f \approx 0.77\text{–}0.90$ depends weakly on $S_{ut}$) and endurance knee $(N_2 = 10^6, S_2 = S_e)$. Writing the **Basquin power law** $S_f(N) = a\,N^b$ in base-10 logarithms:

$$\log_{10} S_f = \log_{10} a + b\,\log_{10} N.$$

Taking the slope between $\log_{10} N_1 = 3$ and $\log_{10} N_2 = 6$ determines the Basquin exponent $b$ immediately:

$$b = \frac{\log_{10} S_e - \log_{10}(f\,S_{ut})}{6 - 3} = -\frac{1}{3}\log_{10}\!\left(\frac{f\,S_{ut}}{S_e}\right).$$

Substituting $b$ back into the $N = 10^3$ anchor solves for the intercept $a$:

$$\log_{10} a = \log_{10}(f\,S_{ut}) - 3\,b = \log_{10}(f\,S_{ut}) + \log_{10}\!\left(\frac{f\,S_{ut}}{S_e}\right) = \log_{10}\!\left(\frac{(f\,S_{ut})^2}{S_e}\right) \implies a = \frac{(f\,S_{ut})^2}{S_e}.$$

Inverting $S_f(N) = a\,N^b$ yields finite life $N = (\sigma_a / a)^{1/b}$ for any fully reversed stress $\sigma_a \in (S_e, f\,S_{ut})$. Taking logarithmic differentials reveals the extreme sensitivity of fatigue life to stress accuracy:

$$\frac{dN}{N} = \frac{1}{b}\,\frac{d\sigma_a}{\sigma_a}.$$

Because typical steel Basquin slopes lie around $b \approx -0.08$ to $-0.12$ ($1/b \approx -8$ to $-12$), a seemingly modest $+10\%$ underestimate of local notched stress $\sigma_a = K_f\sigma_{\text{nom}}$ cuts predicted fatigue life by a factor of $1.10^{-10} \approx 0.39$—more than a $60\%$ collapse in cycles to failure.

## 4. Quantitative Scaling & Regime Comparison

| Fatigue Regime / Mechanism | Cycle / Parameter Range | Governing Equation | Practical Sensitivity / Limit |
| --- | --- | --- | --- |
| Low-cycle fatigue (LCF) | $N < 10^3$ cycles ($\varepsilon_p \gtrsim \varepsilon_e$) | Coffin–Manson strain-life $\frac{\Delta\varepsilon}{2} = \frac{\sigma_f'}{E}(2N)^b + \varepsilon_f'(2N)^c$ | Stress-based Basquin invalid once bulk yielding occurs |
| High-cycle finite life (HCF) | $10^3 \le N \le 10^6$ cycles | Basquin $S_f = a\,N^b$, $a = (f S_{ut})^2/S_e$, $b = -\frac{1}{3}\log_{10}(f S_{ut}/S_e)$ | $N \propto \sigma_a^{1/b}$ ($1/b \approx -8\text{ to }-12$) |
| Infinite-life steel plateau | $N > 10^6$, $S_{ut} \le 1400\text{ MPa}$ | $S_e = k_a k_b k_c k_d k_e (0.50\,S_{ut})$ | Nonferrous alloys lack knee; corrosion erases plateau |
| Surface finish penalty | Rough vs. ground ($k_a = a S_{ut}^b$) | Ground $b = -0.085$; machined $-0.265$; hot-rolled $-0.718$ | High-$S_{ut}$ steels lose $> 45\%$ endurance if left hot-rolled |
| Notch stress concentration | $r$ vs. Neuber $\sqrt{a}$ | $K_f = 1 + q(K_t - 1)$, $q = (1 + \sqrt{a/r})^{-1}$ | High-$S_{ut}$ or large-$r$ notches approach full $K_t$ |

## 5. Worked Example: Marin $S_e$, Neuber $K_f$, and Basquin Life

Consider a machined steel shaft ($S_{ut} = 700\text{ MPa}$, $S_e' = 350\text{ MPa}$, $d = 30.0\text{ mm}$) designed for $99\%$ reliability ($k_e = 0.814$) in ambient rotating bending ($k_c = k_d = 1.0$) with a shoulder fillet ($K_t = 2.20$, $q = 0.80$):

1. **Surface and size factors:** $k_a = 4.51 \times 700^{-0.265} = 0.7947$, and $k_b = (30.0 / 7.62)^{-0.107} = 0.8636$.
2. **Corrected endurance limit:** $S_e = 0.7947 \times 0.8636 \times 1.0 \times 1.0 \times 0.814 \times 350 = 195.5\text{ MPa}$.
3. **Fatigue stress concentration:** $K_f = 1 + 0.80(2.20 - 1) = 1.960$.
4. **Finite-life Basquin check ($f = 0.85$):** $f S_{ut} = 595.0\text{ MPa}$, giving $a = 595.0^2 / 195.5 = 1810.5\text{ MPa}$ and $b = -\frac{1}{3}\log_{10}(595.0 / 195.5) = -0.1611$. At a notched alternating stress $\sigma_a = 280\text{ MPa}$, predicted median finite life is $N = (280 / 1810.5)^{1/(-0.1611)} = 1.077 \times 10^5\text{ cycles}$.

## 6. Model Breakdown & Field/Tribology Confounders

1. **Corrosive environments and gigacycle subsurface initiation:** Salt spray, moisture, or acidic lubricants dissolve surface passivation films and completely eliminate the horizontal $10^6$-cycle steel endurance limit; even in dry air, very-high-cycle fatigue ($10^7\text{–}10^{10}$ cycles) can nucleate internal "fish-eye" cracks at subsurface inclusions below $S_e$.
2. **Surface residual stresses from machining, shot peening, or plating:** Aggressive grinding burns or chrome electroplating introduce tensile surface residual stresses that slash endurance by $30\text{–}50\%$, whereas controlled shot peening or case carburizing induces compressive residuals that raise apparent fatigue strength.
3. **Fretting fatigue at clamped interfaces:** Micrometer-amplitude rubbing inside splined hubs, bearing seats, or bolted laps generates abrasive debris and localized shear tractions that drop effective endurance strength to $20\text{–}40\%$ of smooth-bar $S_e$.
4. **Non-proportional multiaxial loading:** When principal stress axes rotate continuously over a cycle (out-of-phase bending and torsion), scalar von Mises alternating stress underpredicts slip-plane damage and critical-plane models (Findley or Fatemi–Socie) become necessary.

All material constants, Marin coefficients, and reliability factors in this reading are original synthetic instructional summaries and do not certify physical components.
