# Modular Prefabrication Tolerance Stacks, Rigging Sling Tension, and Crane Stability Margins

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no crane-lift permit, OSHA rigging plan, or operational lifting SOP.

## 1. Worst-Case vs. Root-Sum-Square Tolerance Accumulation

Modular construction fabricates wall cassettes, volumetric pods, and steel frames off-site for rapid assembly onto pre-poured foundations. When $n$ component dimensions $x_i$ with symmetric tolerances $\pm \Delta_i$ stack along a fit-up gap $G$, two bounding accumulation laws apply:

$$\Delta_{\text{WC}} = \sum_{i=1}^{n} |\Delta_i|, \qquad \Delta_{\text{RSS}} = \sqrt{\sum_{i=1}^{n} \Delta_i^2}.$$

Worst-case stacking assumes every part hits its extreme limit simultaneously in the same sign; statistical root-sum-square (RSS) stacking assumes independent zero-mean variations scaled identically (e.g., $\pm 3\sigma_i$). Systematic calibration bias (thermal jig expansion or foundation anchor offset) violates zero-mean independence and adds **linearly** to $\Delta_{\text{RSS}}$.

## 2. Bridle Sling Tension Amplification and Crane Tipping Equilibrium

Lifting a prefabricated module of static weight $W$ and dynamic inertial factor $a_{\text{dyn}}$ ($W_{\text{dyn}} = (1 + a_{\text{dyn}})W$) on a symmetric two-leg bridle sling inclined at angle $\theta$ above horizontal ($\sin\theta = H_s / L_s$) satisfies vertical equilibrium $2 T_{\text{sling}}\sin\theta = W_{\text{dyn}}$:

$$T_{\text{sling}} = \frac{W_{\text{dyn}}}{2 \sin\theta} = \frac{W_{\text{dyn}} L_s}{2 H_s}, \qquad F_{\text{comp}} = T_{\text{sling}}\cos\theta = \frac{W_{\text{dyn}}}{2 \tan\theta}.$$

As $\theta$ drops from $60^\circ$ to $30^\circ$ to $15^\circ$, leg tension jumps from $0.577 W_{\text{dyn}}$ to $1.000 W_{\text{dyn}}$ to $1.932 W_{\text{dyn}}$ while inward horizontal roof compression $F_{\text{comp}}$ surges nearly fourfold. Meanwhile, crane overturning stability about the outrigger tipping fulcrum compares counterweight plus chassis stabilizing moment $M_{\text{stab}}$ against lifted-load plus boom dead-weight overturning moment:

$$M_{\text{OT}} = W_{\text{dyn}} r_{\text{boom}} + W_{\text{boom}} r_b, \qquad \text{FS}_{\text{tip}} = \frac{M_{\text{stab}}}{M_{\text{OT}}}.$$

At wide radii, crane capacity is governed by $1 / r_{\text{boom}}$ tipping stability rather than structural boom strength.

## 3. First-Principles Derivation: Correlated Tolerance Variance, Asymmetric Sling Equilibrium, and Crane Tipping Hyperbola

### 3.1 Variance Propagation, Correlation Penalty, and Process Capability in Modular Stacks

Express the assembly closing gap as a linear function $G = G_0 + \sum_{i=1}^{n} a_i X_i$, where $a_i = \pm 1$ are sensitivity signs and each dimensional error $X_i$ has mean bias $b_i$, standard deviation $\sigma_i$, and pairwise correlation coefficient $\rho_{ij} = \text{Cov}(X_i, X_j)/(\sigma_i \sigma_j)$. Taking expectation and variance of the linear combination yields the exact statistical accumulation law:

$$\mu_G - G_0 = \sum_{i=1}^{n} a_i b_i, \qquad \sigma_{\text{tot}}^2 = \text{Var}(G) = \sum_{i=1}^{n} a_i^2 \sigma_i^2 + 2 \sum_{1 \le i < j \le n} a_i a_j \rho_{ij} \sigma_i \sigma_j.$$

Three fundamental regimes emerge directly from this identity:
1. **Uncorrelated zero-mean fabrication ($b_i = 0, \rho_{ij} = 0$):** the covariance sum vanishes, giving $\sigma_{\text{tot}} = \sqrt{\sum \sigma_i^2}$. Setting $\Delta_i = k \sigma_i$ (typically $k = 3$ for $99.73\%$ Gaussian yield) proves $\Delta_{\text{RSS}} = \sqrt{\sum \Delta_i^2}$. For $n$ equal modules ($\Delta_i = \Delta$), $\Delta_{\text{RSS}} / \Delta_{\text{WC}} = 1 / \sqrt{n}$, so RSS trims joint allowances increasingly as module count grows.
2. **Perfectly correlated systematic drift ($\rho_{ij} = +1$ with common signs, e.g., uniform thermal expansion $\alpha_T \Delta T L_i$ or common jig wear):** the variance becomes a perfect square $\left(\sum \sigma_i\right)^2$, collapsing $\sigma_{\text{tot}}$ back to linear worst-case stacking $\sum \sigma_i$!
3. **Hybrid bias plus random scatter and capability index:** non-zero mean bias adds linearly to $k \sigma_{\text{tot}}$, yielding combined allowance $|\sum a_i b_i| + k\sigma_{\text{tot}}$ and process capability $C_{pk} = \frac{\Delta_{\text{allow}} - |\mu_{\text{bias}}|}{3\sigma_{\text{tot}}}$.

### 3.2 General $n$-Leg and Asymmetric CG Sling Equilibrium

Consider a rigid prefabricated pod of dynamic weight $W_{\text{dyn}}$ suspended by $n$ identical sling legs at common angle $\theta$ above horizontal. If all $n$ legs share load symmetrically (e.g., $n = 2$ planar bridle or $n = 3$ statically determinate tripod whose three pick points surround the center of gravity), vertical equilibrium $n T \sin\theta = W_{\text{dyn}}$ yields:

$$T = \frac{W_{\text{dyn}}}{n \sin\theta} = \frac{W_{\text{dyn}}}{n} \csc\theta, \qquad \frac{dT}{d\theta} = -\frac{W_{\text{dyn}}}{n}\csc\theta\cot\theta.$$

The derivative diverges as $-\theta^{-2}$ for small angles, explaining why shallow slings ($\theta < 30^\circ$) exhibit extreme geometric sensitivity. Now relax symmetry on a 2-leg pick whose center of gravity (CG) lies horizontally at distances $d_1$ and $d_2$ from pick points 1 and 2 (span $d_1 + d_2$), with hook directly above the CG so sling angles satisfy $\tan\theta_1 / \tan\theta_2 = d_2 / d_1$:
- Horizontal balance: $T_1 \cos\theta_1 = T_2 \cos\theta_2 = F_{\text{comp}}$.
- Moment balance about pick point 2 (at common pick elevation): $T_1 \sin\theta_1 (d_1 + d_2) = W_{\text{dyn}} d_2$.
Solving simultaneously gives the exact off-center leg tensions:

$$T_1 = \frac{W_{\text{dyn}} d_2}{(d_1 + d_2)\sin\theta_1}, \qquad T_2 = \frac{W_{\text{dyn}} d_1}{(d_1 + d_2)\sin\theta_2}.$$

Thus the shorter, steeper leg closer to the CG carries the larger vertical share $d_2 / (d_1 + d_2)$! Moreover, for a rigid module lifted by a 4-leg bridle without equalizing sheaves, three points define a plane, making the 4-leg system statically indeterminate: minor sling-length mismatch ($2\text{–}5\text{ mm}$) can unload two opposing legs completely so only $n_{\text{eff}} = 2$ diagonal legs carry $100\%$ of $W_{\text{dyn}}$.

### 3.3 Crane Load-Moment Overturning Equilibrium and Capacity Hyperbola

Take moments about the leeward outrigger tipping fulcrum ($r = 0$) of a stationary crane carrying counterweight/chassis stabilizing moment $M_{\text{stab}} = M_{\text{cw}} + M_{\text{chassis}}$, boom weight $W_{\text{boom}}$ at CG radius $r_b$, lifted dynamic weight $W_{\text{dyn}}$ at hook radius $r_{\text{boom}}$, and optional lateral wind sail drag $F_{\text{wind}}$ at elevation $h_w$:

$$M_{\text{OT}} = W_{\text{dyn}} r_{\text{boom}} + W_{\text{boom}} r_b + F_{\text{wind}} h_w, \qquad \text{FS}_{\text{tip}} = \frac{M_{\text{stab}}}{M_{\text{OT}}} \ge \text{FS}_{\text{req}}.$$

Solving for maximum tipping-safe lifted weight $W_{\text{allow}}(r_{\text{boom}})$ (at $F_{\text{wind}} = 0$) or maximum allowable pick radius $r_{\text{boom},\max}$ for a fixed pod weight $W_{\text{dyn}}$ yields the hyperbolic crane-chart law:

$$W_{\text{allow}}(r_{\text{boom}}) = \frac{M_{\text{stab}}/\text{FS}_{\text{req}} - W_{\text{boom}} r_b}{r_{\text{boom}}}, \qquad r_{\text{boom},\max} = \frac{M_{\text{stab}}/\text{FS}_{\text{req}} - W_{\text{boom}} r_b}{W_{\text{dyn}}}.$$

At small radii, structural boom-buckling or winch-line limits cap capacity at a flat ceiling $W_{\text{struct}}$; beyond the crossover radius $r^* = (M_{\text{stab}}/\text{FS}_{\text{req}} - W_{\text{boom}} r_b) / W_{\text{struct}}$, tipping hyperbolically governs every pick.

## 4. Worked Example: Assembly Stack, Bridle Sling, and Tipping Radius

Evaluate synthetic 3-module facade run `SynthMod-10` (three $\pm 3.0\text{ mm}$ panel bays, one $\pm 4.0\text{ mm}$ seal joint, one $\pm 2.0\text{ mm}$ anchor offset).

1. **Tolerance stack:** $\Delta_{\text{WC}} = 3(3.0) + 4.0 + 2.0 = 15.0\text{ mm}$ versus $\Delta_{\text{RSS}} = \sqrt{3(3.0^2) + 4.0^2 + 2.0^2} = \sqrt{47} = 6.856\text{ mm}$. Adding a systematic $+4.0\text{ mm}$ slab shrinkage bias raises the bound linearly to $4.0 + 6.856 = 10.86\text{ mm}$.
2. **Bridle sling tension and compression:** Lifting $W = 120.0\text{ kN}$ with $a_{\text{dyn}} = 0.15$ ($W_{\text{dyn}} = 138.0\text{ kN}$) on a 2-leg bridle ($L_s = 5.00\text{ m}, H_s = 3.00\text{ m} \implies \sin\theta = 0.600, \cos\theta = 0.800$) produces $T_{\text{sling}} = 138.0 / [2(0.600)] = 115.0\text{ kN}$ and inward compression $F_{\text{comp}} = 115.0(0.800) = 92.0\text{ kN}$. Halving headroom ($H_s = 1.50\text{ m}$) doubles $T_{\text{sling}}$ to $230.0\text{ kN}$.
3. **Crane tipping margin and max radius:** With $M_{\text{stab}} = 4200\text{ kN}\cdot\text{m}$, $W_{\text{boom}} = 80.0\text{ kN}$ at $r_b = 7.50\text{ m}$, and $W_{\text{dyn}} = 138.0\text{ kN}$ at $r_{\text{boom}} = 16.0\text{ m}$, $M_{\text{OT}} = 138.0(16.0) + 80.0(7.50) = 2808\text{ kN}\cdot\text{m}$ and $\text{FS}_{\text{tip}} = 4200 / 2808 = 1.496$. Holding $\text{FS}_{\text{req}} = 1.50$ limits radius to $r_{\text{boom},\max} = (4200/1.50 - 600)/138.0 = 15.94\text{ m}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Prefab / Rigging Regime | Controlling Criterion | Governing Scaling Law | Field Implication |
| --- | --- | --- | --- |
| Independent random stack | $\rho_{ij} = 0$, $b_i = 0$ | $\Delta_{\text{RSS}} = \sqrt{\sum \Delta_i^2} \propto \sqrt{n}$ | Justifies tighter modular joints as bay count rises |
| Systematic thermal/jig drift | $\rho_{ij} \to +1$ or $b_i \neq 0$ | $\Delta_{\text{tot}} = |\sum b_i| + \Delta_{\text{RSS}}$ | Bias adds linearly and defeats statistical cancellation |
| Steep vs. shallow bridle | $\theta = 60^\circ$ vs. $30^\circ$ vs. $15^\circ$ | $T = W_{\text{dyn}}/(2\sin\theta)$, $F_{\text{comp}} = W_{\text{dyn}}/(2\tan\theta)$ | Shallow slings explode both cable tension and roof buckling compression |
| Rigid 4-leg non-equalized pick | Geometric overdetermination | $n_{\text{eff}} = 2$ (not $4$) | Millimeter sling mismatch shifts full weight onto two diagonal legs |
| Large-radius crane lift | $r_{\text{boom}} > r^*$ | $W_{\text{allow}} \propto (M_{\text{stab}}/\text{FS} - W_b r_b)/r_{\text{boom}}$ | Doubling radius roughly halves tipping-safe load capacity |

## 6. Model Breakdown & Field Confounders

Statistical RSS stacks, static bridle equilibrium, and rigid-outrigger tipping formulas break down under four field confounders:
1. **Non-Gaussian truncated tolerances and sequential shimming:** Batch sorting or out-of-square steel jigs produce skewed or bimodal dimensional errors, while on-site shimming introduces human adjustment feedback absent from open-loop RSS.
2. **Boom elastic deflection and dynamic swing amplification:** Under heavy pick loads, lattice or telescopic booms deflect downward, increasing actual hook radius $r_{\text{boom}}$ beyond the unloaded chart value and amplifying $M_{\text{OT}}$ via $P$-$\Delta$ geometry.
3. **Outrigger ground bearing failure and wind sail area:** Even when $\text{FS}_{\text{tip}} > 1.5$, high concentrated outrigger pad reactions can punch through uncompacted trench backfill or buried utility vaults, while large volumetric pods catch gust drag $F_{\text{wind}} h_w$.
4. **Non-operational boundaries:** All dimensions, sling angles, and moments (`SynthMod-10`) are synthetic mechanical exercises; no OSHA rigging plan, crane-chart approval, or operational lifting SOP is implied.
