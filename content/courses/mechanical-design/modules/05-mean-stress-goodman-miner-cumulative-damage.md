# High-Cycle Fatigue II: Mean Stress Criteria and Palmgren–Miner Cumulative Damage

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational load-spectrum certification or structural life-extension guarantee.

## 1. Fluctuating Stress Components and Mean-Stress Sensitivity

Most shafts, bolts, springs, and pressure vessels oscillate around a nonzero mean stress $\sigma_m = (\sigma_{\max} + \sigma_{\min})/2$ with alternating amplitude $\sigma_a = |\sigma_{\max} - \sigma_{\min}|/2$. Tensile mean stress ($\sigma_m > 0$) holds microcracks open and sharply lowers the permissible alternating amplitude below $S_e$, whereas moderate compressive mean stress (such as shot-peened surfaces) tends to retard crack opening. When stress concentrations $K_f$ act on ductile notched parts, standard conservative practice scales both $\sigma_{a,\text{nom}}$ and $\sigma_{m,\text{nom}}$ by $K_f$ unless local notch yielding truncates $\sigma_m$.

## 2. Goodman, Gerber, Soderberg, and Langer Yield Envelopes

Plotting safe pairs $(\sigma_m, \sigma_a)$ in the first quadrant yields three classical fatigue loci plus a mandatory static yield boundary:

1. **Modified Goodman (linear, conservative design standard):** Connects $(\sigma_m = 0, \sigma_a = S_e)$ to $(S_{ut}, 0)$:
   $$\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}} = \frac{1}{n_f} \implies n_f = \left(\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}}\right)^{-1}.$$
   It also maps any $(\sigma_m, \sigma_a)$ pair to an equivalent fully reversed stress $\sigma_{\text{rev}} = \frac{\sigma_a}{1 - \sigma_m / S_{ut}}$ for finite-life Basquin evaluation.
2. **Gerber Parabolic Locus (median experimental fit for ductile steels):** Connects $(0, S_e)$ to $(S_{ut}, 0)$ parabolically:
   $$\frac{n_G\,\sigma_a}{S_e} + \left(\frac{n_G\,\sigma_m}{S_{ut}}\right)^2 = 1.$$
   Because Gerber models median test data rather than lower bounds, it predicts higher allowable loads than Goodman ($n_G > n_f$ for $\sigma_m > 0$).
3. **Soderberg Locus (ultra-conservative):** Connects $(0, S_e)$ directly to $(S_y, 0)$ so fatigue and yield cannot both be violated, though it is often overly restrictive for ductile alloys.
4. **Langer First-Cycle Yield Line:** Because Modified Goodman and Gerber extend to $S_{ut}$ rather than $S_y$, a component with high $\sigma_m$ and small $\sigma_a$ can yield on the very first load cycle while still falling below the Goodman line! Checking **Langer yield** guarantees static safety:
   $$n_y = \frac{S_y}{\sigma_a + \sigma_m}.$$

## 3. Palmgren–Miner Linear Cumulative Damage

Components rarely experience constant stress amplitude throughout service. If a part endures $n_i$ cycles at fully reversed (or Goodman-equivalent) stress level $\sigma_{\text{rev},i}$ whose constant-amplitude S–N life is $N_i$, the **Palmgren–Miner linear damage rule** estimates cumulative damage fraction $D$ and predicts failure when:

$$D = \sum_{i=1}^{k} \frac{n_i}{N_i} \ge 1.$$

Miner's rule is algebraically clean and scales easily to repeating duty-cycle blocks ($B = 1 / \sum (n_{i,\text{block}} / N_i)$ blocks to failure). However, it ignores *load-sequence effects*: a few high-amplitude overloads can generate compressive crack-tip residual stresses that slow subsequent low-amplitude growth, or conversely nucleate microcracks early so that low-amplitude cycles below $S_e$ still propagate damage ($D$ at real test failure typically scatters between $0.5$ and $2.0$).

## 4. Worked Example: Goodman, Langer, and Block Damage

Consider a notched steel bracket ($K_f = 1.40$, $S_e = 250\text{ MPa}$, $S_{ut} = 720\text{ MPa}$, $S_y = 520\text{ MPa}$) under nominal $\sigma_{a,\text{nom}} = 100\text{ MPa}$ and $\sigma_{m,\text{nom}} = 80\text{ MPa}$:

1. **Notch-scaled stresses:** $\sigma_a = 1.40 \times 100 = 140\text{ MPa}$, $\sigma_m = 1.40 \times 80 = 112\text{ MPa}$.
2. **Modified Goodman factor:** $n_f = \left(\frac{140}{250} + \frac{112}{720}\right)^{-1} = (0.5600 + 0.1556)^{-1} = 1.398$.
3. **Langer first-cycle yield check:** $n_y = \frac{520}{140 + 112} = 2.063$. Both checks exceed unity, with fatigue governing.

## 5. Model Assumptions and Scope Boundaries

Goodman/Gerber relations assume tensile or zero mean stress ($\sigma_m \ge 0$; for $\sigma_m < 0$, Goodman conservatively caps credit at $\sigma_a \le S_e$). Miner's rule neglects overload plasticity sequencing and corrosive environmental acceleration. All synthetic examples are purely educational and provide no operational life certification.
