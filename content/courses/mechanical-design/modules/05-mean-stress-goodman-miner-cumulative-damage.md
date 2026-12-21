# High-Cycle Fatigue II: Mean Stress Criteria and Palmgren–Miner Cumulative Damage

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational load-spectrum certification or structural life-extension guarantee.

## 1. Fluctuating Stress Components and Mean-Stress Sensitivity

Most shafts, bolts, springs, and pressure-bearing brackets cycle around a nonzero steady stress rather than undergoing purely reversed loading. Any constant-amplitude stress waveform between $\sigma_{\min}$ and $\sigma_{\max}$ decomposes uniquely into a mean stress $\sigma_m$, an alternating amplitude $\sigma_a$, and a dimensionless stress ratio $R$:

$$\sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2}, \qquad \sigma_a = \frac{\sigma_{\max} - \sigma_{\min}}{2}, \qquad R = \frac{\sigma_{\min}}{\sigma_{\max}}.$$

Tensile mean stress ($\sigma_m > 0$) props microscopic crack faces open over a larger fraction of each cycle and sharply depresses permissible alternating stress below $S_e$; conversely, moderate compressive mean stress ($\sigma_m < 0$, such as shot-peened or carburized cases) suppresses crack opening. For notched ductile components, conservative design practice multiplies both nominal components by $K_f$ ($\sigma_a = K_f\sigma_{a,\text{nom}}$, $\sigma_m = K_f\sigma_{m,\text{nom}}$) unless localized first-cycle notch yielding truncates $\sigma_m$ (the residual-stress method).

## 2. Classical Mean-Stress Envelopes and Langer First-Cycle Yield

Plotting permissible $(\sigma_m, \sigma_a)$ pairs in the first quadrant ($\sigma_m \ge 0$) defines three canonical fatigue boundaries plus a static yielding cutoff:

1. **Modified Goodman (conservative linear engineering standard):** Joins $(0, S_e)$ to $(S_{ut}, 0)$ linearly:
   $$\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}} = \frac{1}{n_f}.$$
2. **Gerber Parabolic Locus (median experimental trend for ductile metals):** Joins $(0, S_e)$ to $(S_{ut}, 0)$ with zero horizontal slope at $\sigma_m = 0$:
   $$\frac{n_G\,\sigma_a}{S_e} + \left(\frac{n_G\,\sigma_m}{S_{ut}}\right)^2 = 1.$$
3. **Soderberg Locus (strict yield-bounded linear line):** Joins $(0, S_e)$ directly to $(S_y, 0)$ so static yielding is automatically precluded, though often overly conservative for ductile steels.
4. **Langer First-Cycle Yield Line:** Connects $(0, S_y)$ to $(S_y, 0)$ via $\sigma_a + \sigma_m = S_y / n_y$, catching static yielding at high mean stress where Goodman or Gerber still sit below $1$.

## 3. First-Principles Derivation

### A. Unified Mean-Stress Criteria and Closed-Form Safety Factors

Every classical tensile-mean fatigue criterion can be derived from a single two-parameter power-law boundary linking pure reversed endurance ($0, S_e$) to static failure ($S_{\text{ref}}, 0$):

$$\frac{n\,\sigma_a}{S_e} + \left(\frac{n\,\sigma_m}{S_{\text{ref}}}\right)^p = 1,$$

where $(p = 1, S_{\text{ref}} = S_{ut})$ gives **Modified Goodman**, $(p = 2, S_{\text{ref}} = S_{ut})$ gives **Gerber**, and $(p = 1, S_{\text{ref}} = S_y)$ gives **Soderberg**. Solving along a radial load line of fixed slope $r = \sigma_a / \sigma_m$ (proportional scaling of both $\sigma_a$ and $\sigma_m$ by safety factor $n$):

- **Modified Goodman ($p = 1, S_{\text{ref}} = S_{ut}$):**
  $$n_f = \left(\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}}\right)^{-1}.$$
  Setting $n_f = 1$ and replacing $S_e$ with a finite-life fully reversed strength $\sigma_{\text{rev}}$ yields the **Goodman equivalent reversed stress** for entering the $R = -1$ Basquin $S$–$N$ curve:
  $$\frac{\sigma_a}{\sigma_{\text{rev}}} + \frac{\sigma_m}{S_{ut}} = 1 \implies \sigma_{\text{rev}} = \frac{\sigma_a}{1 - \sigma_m / S_{ut}} \quad (\sigma_m < S_{ut}).$$
- **Gerber Parabola ($p = 2, S_{\text{ref}} = S_{ut}$):** Writing $A = (\sigma_m / S_{ut})^2$ and $B = \sigma_a / S_e$ gives the quadratic $A\,n_G^2 + B\,n_G - 1 = 0$. Taking the unique positive root:
  $$n_G = \frac{-B + \sqrt{B^2 + 4A}}{2A} = \frac{1}{2}\left(\frac{S_{ut}}{\sigma_m}\right)^2 \frac{\sigma_a}{S_e}\left\{-1 + \sqrt{1 + \left(\frac{2\,\sigma_m\,S_e}{S_{ut}\,\sigma_a}\right)^2}\right\}.$$
  Because $(n\sigma_m / S_{ut})^2 < (n\sigma_m / S_{ut})$ on $(0, 1)$, Gerber always lies strictly above Goodman ($n_G > n_f$ for $\sigma_m > 0$); Gerber tracks experimental *medians*, whereas Goodman bounds lower-scatter design limits.
- **Soderberg ($p = 1, S_{\text{ref}} = S_y$):** $n_S = (\sigma_a/S_e + \sigma_m/S_y)^{-1}$. Because $S_y < S_{ut}$, we have the strict ordering $n_S < n_f < n_G$ for every stress state with $\sigma_m > 0$.

### B. Exact Goodman–Langer First-Cycle Yield Crossover

Because Modified Goodman intercepts the horizontal axis at $S_{ut} > S_y$, high-mean-stress states can fall safely inside the Goodman triangle yet exceed $S_y$ on the very first load peak ($\sigma_{\max} = \sigma_a + \sigma_m > S_y$). Solving the Goodman boundary and Langer yield line simultaneously locates the exact transition vertex $(\sigma_m^*, \sigma_a^*)$:

$$\frac{\sigma_a^*}{S_e} + \frac{\sigma_m^*}{S_{ut}} = 1, \qquad \sigma_a^* + \sigma_m^* = S_y.$$

Substituting $\sigma_a^* = S_y - \sigma_m^*$ into the Goodman equation and clearing denominators:

$$\frac{S_y - \sigma_m^*}{S_e} + \frac{\sigma_m^*}{S_{ut}} = 1 \implies \sigma_m^*\left(\frac{1}{S_e} - \frac{1}{S_{ut}}\right) = \frac{S_y}{S_e} - 1 = \frac{S_y - S_e}{S_e},$$

$$\sigma_m^* = \frac{S_{ut}\,(S_y - S_e)}{S_{ut} - S_e}, \qquad \sigma_a^* = S_y - \sigma_m^* = \frac{S_e\,(S_{ut} - S_y)}{S_{ut} - S_e}.$$

Dividing $\sigma_a^*$ by $\sigma_m^*$ defines the **critical load-line slope** $r^* = \frac{\sigma_a^*}{\sigma_m^*} = \frac{S_e(S_{ut} - S_y)}{S_{ut}(S_y - S_e)}$. Whenever an operating load path has $\sigma_a / \sigma_m < r^*$ (high static mean, small ripple), first-cycle Langer yielding ($n_y = S_y / (\sigma_a + \sigma_m)$) governs before infinite-life fatigue ($n_y < n_f$); whenever $\sigma_a / \sigma_m > r^*$, Modified Goodman fatigue governs ($n_f < n_y$).

### C. Palmgren–Miner Linear Damage Accumulation and Sequence Breakdown

Real service histories mix idle, cruise, and overload stress blocks $(\sigma_{\text{rev},i}, n_i)$. To derive the **Palmgren–Miner rule** from fracture-mechanics first principles, suppose damage is indexed by a growing dominant crack length $a$ obeying Paris propagation $da/dN = C(Y\Delta\sigma_i\sqrt{\pi a})^m$ with constant $m \neq 2$ and zero interaction between blocks. Integrating across block $i$ advances the transformed crack variable $\Phi(a) = a^{1 - m/2}$ linearly with cycle count:

$$\Delta \Phi_i = -\left(\frac{m}{2} - 1\right) C\,(Y\,\Delta\sigma_i\,\sqrt{\pi})^m\,n_i.$$

Under constant-amplitude cycling at stress level $i$ alone, failure requires $N_i$ cycles to bridge $\Phi(a_i) - \Phi(a_c) = \left(\frac{m}{2} - 1\right) C(Y\Delta\sigma_i\sqrt{\pi})^m N_i$. Dividing $\Delta\Phi_i$ by total crack-growth capacity $[\Phi(a_i) - \Phi(a_c)]$ cancels all geometry and stress constants identically:

$$\frac{-\Delta\Phi_i}{\Phi(a_i) - \Phi(a_c)} = \frac{n_i}{N_i} \implies D = \sum_{i=1}^{k} \frac{n_i}{N_i} = 1 \quad \text{at fracture}.$$

This derivation exposes *precisely* why Miner's rule breaks down under real variable-amplitude spectra:
1. **Different final crack lengths $a_{c,i}$:** High-stress blocks have smaller $a_c \propto \sigma_i^{-2}$ than low-stress blocks, so a late overload triggers fracture before $D$ reaches $1$.
2. **Crack-nucleation vs. propagation separation (High–Low vs. Low–High):** A high-stress block applied *first* nucleates microcracks early, allowing subsequent low-stress cycles—even cycles below the original uncracked endurance limit $S_e$—to propagate them, yielding failure at $D \approx 0.5\text{–}0.8$ (non-conservative!). Conversely, in sharp notches or cracks, occasional tensile overloads leave compressive plastic zones that retard subsequent low-stress growth (low–high coaxing or overload retardation), pushing failure sums to $D \approx 1.3\text{–}2.5$.

## 4. Quantitative Scaling & Regime Comparison

| Criterion / Damage Model | Stress / Spectrum Regime | Mathematical Formula | Practical Conservatism & Failure Mode |
| --- | --- | --- | --- |
| Modified Goodman + Langer | Tensile mean ($\sigma_m \ge 0$), ductile design | $n_f = (\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}})^{-1}$, $n_y = \frac{S_y}{\sigma_a + \sigma_m}$ | Standard conservative lower bound; check $r$ vs. $r^*$ |
| Gerber parabola + Langer | Tensile mean, median ductile steel data | $\frac{n_G\sigma_a}{S_e} + (\frac{n_G\sigma_m}{S_{ut}})^2 = 1$ | Non-conservative for design without extra margin |
| Soderberg line | Yield-intolerant ductile components | $n_S = (\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_y})^{-1}$ | Always below Langer yield; conservative penalty |
| Compressive mean ($\sigma_m < 0$) | Shot-peened / interference-clamped parts | Conservative cap $\sigma_a \le S_e / n_f$ (plus compressive yield) | Avoids over-crediting beneficial mean compression |
| Palmgren–Miner linear sum | Multi-block repeating duty spectra | $D = \sum n_i / N_i = 1$; blocks $B = 1 / D_{\text{block}}$ | Empirical failure scatters $D \in [0.5, 2.0]$ by sequence |

## 5. Worked Example: Goodman, Gerber, Soderberg, Langer, and Crossover Check

Consider a notched steel bracket ($K_f = 1.40$, $S_e = 250\text{ MPa}$, $S_{ut} = 720\text{ MPa}$, $S_y = 520\text{ MPa}$) subjected to nominal $\sigma_{a,\text{nom}} = 100\text{ MPa}$ and $\sigma_{m,\text{nom}} = 80\text{ MPa}$:

1. **Notch-scaled stresses:** $\sigma_a = 1.40(100) = 140\text{ MPa}$ and $\sigma_m = 1.40(80) = 112\text{ MPa}$ (slope $r = 140 / 112 = 1.25$).
2. **Mean-stress fatigue factors:**
   - **Modified Goodman:** $n_f = \left(\frac{140}{250} + \frac{112}{720}\right)^{-1} = (0.5600 + 0.1556)^{-1} = 1.398$.
   - **Gerber:** With $A = (112/720)^2 = 0.02420$ and $B = 0.5600$, $n_G = \frac{-0.5600 + \sqrt{0.5600^2 + 4(0.02420)}}{2(0.02420)} = 1.666$.
   - **Soderberg:** $n_S = \left(\frac{140}{250} + \frac{112}{520}\right)^{-1} = (0.5600 + 0.2154)^{-1} = 1.290$.
3. **Langer yield and crossover verification:** $n_y = \frac{520}{140 + 112} = 2.063$, and the Goodman–Langer transition sits at $\sigma_m^* = \frac{720(520 - 250)}{720 - 250} = 413.6\text{ MPa}$ ($r^* = 106.4 / 413.6 = 0.257 < 1.25$), confirming fatigue governs cleanly over first-cycle yield.

## 6. Model Breakdown & Field/Tribology Confounders

1. **Rainflow cycle counting on irregular histories:** Real vehicle or wind-turbine stress traces are non-sinusoidal; naïve peak-to-valley counting misses large closed hysteresis loops, so rainflow counting is required before assembling $(\sigma_{a,i}, \sigma_{m,i})$ blocks for Miner's sum.
2. **Mean-stress relaxation from local notch plasticity:** Applying $K_f$ uniformly to $\sigma_m$ is conservative, whereas high static mean stress can locally yield a notch root and relax $\sigma_m$ downward on subsequent cycles—or invert the sign if an occasional compressive spike occurs.
3. **Sub-endurance damage in high–low spectra:** Once an overload block initiates a short crack, subsequent cycles at $0.7\text{–}0.9\,S_e$ no longer contribute $n_i / \infty = 0$ damage; Haibach's modified Miner curve extends the Basquin slope past $10^6$ cycles at flatter slope $2b - 1$ to guard against this failure mode.
4. **Fretting and corrosive mean-stress amplification:** In corrosive media or fretting contacts, static tensile mean stress promotes stress-corrosion cracking and accelerates Stage I crack growth far faster than dry Goodman lines predict.

All synthetic stress histories and alloy properties are strictly educational models and provide no operational load-spectrum certification or structural life-extension guarantee.
