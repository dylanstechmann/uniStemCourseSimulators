# Biomaterial Cyclic Fatigue, Basquin-Goodman Life, and Miner Damage Accumulation

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Stress Concentrations, Notch Sensitivity, and Cyclic Load Parameters

Load-bearing biomedical flexures, orthopedic testing fixtures, peristaltic pump linkages, and cardiovascular valve-tester struts endure $10^6$ to $10^9$ cyclic load reversals during synthetic endurance testing. Under constant-amplitude cyclic loading oscillating between $\sigma_{\min}$ and $\sigma_{\max}$, designers decompose the stress waveform into **alternating amplitude** $\sigma_a$, **mean stress** $\sigma_m$, **stress range** $\Delta\sigma$, and **stress ratio** $R$:

$$\sigma_a = \frac{\sigma_{\max} - \sigma_{\min}}{2}, \qquad \sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2}, \qquad \Delta\sigma = 2\,\sigma_a, \qquad R = \frac{\sigma_{\min}}{\sigma_{\max}}.$$

Geometric discontinuities—fillets, laser-cut slots, fastener holes, or strut junctions—elevate nominal elastic stress by the theoretical stress-concentration factor $K_t = \sigma_{\text{peak}} / \sigma_{\text{nom}}$. Because localized micro-plasticity and grain-scale stress-gradient averaging partially relieve peak stresses in ductile alloys, cyclic fatigue life scales with the **fatigue notch factor** $K_f$:

$$K_f = 1 + q\left(K_t - 1\right), \qquad q = \frac{1}{1 + \sqrt{a_N / \rho}},$$

where $q \in [0, 1]$ is Peterson's material notch sensitivity, $\rho$ is the notch root radius, and $a_N$ is Neuber's characteristic material length (smaller in high-strength brittle alloys, driving $q \to 1$, and larger in annealed ductile steels or titanium, keeping $q$ lower at sharp micro-notches).

## 2. First-Principles Derivation: Basquin S–N, Modified Goodman, Palmgren–Miner, and Paris Crack Growth

### 2.1 Basquin High-Cycle Power Law and Modified Goodman Mean-Stress Criterion

In the high-cycle fatigue regime ($10^3 \le N_f \le 10^7$ cycles) where macroscopic strains remain elastic, empirical log–log stress-life curves obey **Basquin's power law** for fully reversed ($R = -1$, $\sigma_m = 0$) loading:

$$\sigma_{\text{rev}} = \sigma_f'\,(2 N_f)^b \implies \ln\sigma_{\text{rev}} = \ln\sigma_f' + b\ln(2 N_f),$$

where $2 N_f$ counts load reversals to failure, $\sigma_f'$ is the fatigue strength coefficient (typically near the true fracture stress), and $b < 0$ is the Basquin slope exponent (commonly $-0.12 \le b \le -0.05$ for metallic biomaterials). Solving explicitly for cycle life yields $N_f = \frac{1}{2}(\sigma_{\text{rev}} / \sigma_f')^{1/b}$. Because $|1/b| \approx 10\text{–}20$, a mere $10\%$ rise in cyclic stress cuts fatigue life by roughly $1.10^{-10} \approx 0.39$ to $1.10^{-15} \approx 0.24$—a factor of $2.5\times$ to $4\times$!

When a positive tensile mean stress ($\sigma_m > 0$) superposes on $\sigma_a$, microcracks stay propped open across a larger fraction of each cycle, accelerating crack initiation and lowering allowable alternating amplitude. Connecting the two boundary intercepts on the $(\sigma_m, \sigma_a)$ Haigh diagram—pure alternating endurance limit $(0, \sigma_e)$ and static tensile fracture $(\sigma_u, 0)$—by a straight interaction line yields the **modified Goodman criterion** with fatigue safety factor $n_f$ (applying $K_f$ to the alternating component):

$$\frac{K_f\,\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_u} = \frac{1}{n_f} \implies n_f = \left(\frac{K_f\,\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_u}\right)^{-1}.$$

Comparing rival Haigh loci highlights key conservatism bounds:
- **Soderberg line** ($\frac{K_f\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_y} = \frac{1}{n_f}$): replaces ultimate strength $\sigma_u$ with yield strength $\sigma_y$; unconditionally prevents first-cycle yielding, though often overly conservative for ductile titanium and stainless steels.
- **Gerber parabola** ($\frac{K_f\sigma_a}{\sigma_e} + \left(\frac{\sigma_m}{\sigma_u}\right)^2 = \frac{1}{n_f}$): tracks the median of ductile metallic data well, whereas Goodman acts as a conservative lower envelope for tensile mean stress ($\sigma_m > 0$) and must be paired with an explicit static yield check $K_f\sigma_a + \sigma_m < \sigma_y$.
- **Equivalent fully reversed stress ($\sigma_{\text{eq}}$):** Projecting $(\sigma_m, K_f\sigma_a)$ back to the vertical $\sigma_m = 0$ axis along a line radiating from $(\sigma_u, 0)$ yields the finite-life Basquin input:
  $$\sigma_{\text{eq}} = \frac{K_f\,\sigma_a}{1 - \sigma_m / \sigma_u}, \qquad N_f = \frac{1}{2}\left(\frac{\sigma_{\text{eq}}}{\sigma_f'}\right)^{1/b}.$$

### 2.2 Palmgren–Miner Linear Cumulative Damage and Spectrum Equivalence

Real biomedical instruments encounter multi-level duty cycles (resting baseline cycles interrupted by high-force actuation bursts). Suppose a loading block applies $n_i$ cycles at stress state $(\sigma_{a,i}, \sigma_{m,i})$ whose constant-amplitude life is $N_i$. Assuming each cycle consumes a state-independent fraction $1/N_i$ of total fatigue capacity (linear energy-absorption hypothesis), the **Palmgren–Miner damage sum** accumulates linearly across $k$ blocks:

$$D = \sum_{i=1}^k \frac{n_i}{N_i} = 1 \quad \text{(nominal failure)}, \qquad D \le D_{\text{crit}} \quad \text{(design limit)}.$$

Substituting Basquin's relation $N_i = \frac{1}{2}(\sigma_{\text{eq},i} / \sigma_f')^{1/b}$ into Miner's rule maps a variable-amplitude histogram of total cycles $N_{\text{tot}} = \sum_{i=1}^k n_i$ onto a single constant-amplitude equivalent stress $\sigma_{\text{eq,hist}}$:

$$\sum_{i=1}^k \frac{n_i}{N_i} = \frac{N_{\text{tot}}}{N_{\text{eq}}} \implies \sigma_{\text{eq,hist}} = \left(\frac{1}{N_{\text{tot}}}\sum_{i=1}^k n_i\,\sigma_{\text{eq},i}^{-1/b}\right)^{-b}.$$

Because $-1/b \gg 1$, high-stress overload bursts dominate the weighted average even when they occupy a tiny fraction of total cycles. Because Miner's linear sum ignores load-sequence interactions (such as compressive crack-tip retardation following overloads or accelerated microcrack opening after high-low sequences), precision design codes frequently cap $D_{\text{crit}}$ at $0.25\text{–}0.50$.

### 2.3 Paris-Law Linear-Elastic Fracture Mechanics (LEFM) Crack-Growth Integration

Stress-life Basquin–Goodman models assume initially flaw-free parts. Whenever laser cutting, additive manufacturing, or surface machining introduces pre-existing microcracks of initial depth $a_i$, damage-tolerant design integrates **Paris' crack-growth law** across the linear stable-propagation regime (Region II above threshold $\Delta K_{\text{th}}$ and below fracture toughness $K_{Ic}$):

$$\frac{da}{dN} = C\,(\Delta K)^m, \qquad \Delta K = Y\,\Delta\sigma\,\sqrt{\pi a},$$

where $Y$ is the dimensionless crack-geometry factor ($Y \approx 1.12$ for a shallow edge flaw), $\Delta\sigma = \sigma_{\max} - \sigma_{\min}$ (for $R \ge 0$), and $(C, m)$ are material constants ($m \approx 2.5\text{–}4.0$ for structural metals). Unstable fast fracture triggers once peak stress intensity reaches $K_{Ic}$, defining the **critical crack length** $a_c$:

$$Y\,\sigma_{\max}\sqrt{\pi a_c} = K_{Ic} \implies a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\,\sigma_{\max}}\right)^2.$$

Treating $Y$ as constant across $[a_i, a_c]$, separating variables $a^{-m/2}\,da = C\,(Y\,\Delta\sigma\,\sqrt{\pi})^m\,dN$ and integrating from $(N = 0, a = a_i)$ to $(N = N_p, a = a_c)$ for $m \neq 2$ yields the closed-form **Paris crack-propagation life**:

$$\int_{a_i}^{a_c} a^{-m/2}\,da = \left[\frac{a^{1 - m/2}}{1 - m/2}\right]_{a_i}^{a_c} = C\,(Y\,\Delta\sigma\,\sqrt{\pi})^m\,N_p,$$

$$N_p = \frac{a_i^{1 - m/2} - a_c^{1 - m/2}}{C\,(m/2 - 1)\,(Y\,\Delta\sigma\,\sqrt{\pi})^m} \qquad (m > 2).$$

Look closely at the exponent $1 - m/2 < 0$ when $m > 2$ (for example, $m = 3 \implies a^{-1/2}$): whenever $a_c \gg a_i$, $a_i^{1 - m/2} \gg a_c^{1 - m/2}$, so crack-propagation life is governed overwhelmingly by the *initial* flaw detection threshold $a_i$ rather than final toughness $a_c$! Cutting $a_i$ in half via tighter non-destructive inspection or electropolishing lengthens $N_p$ by $2^{m/2 - 1}$ ($1.41\times$ for $m=3$, $2.0\times$ for $m=4$), whereas doubling $a_c$ adds negligible extra life because the crack spends almost its entire life growing slowly near $a_i$.

## 3. Quantitative Scaling & Regime Comparison Table

| Fatigue / Fracture Regime | Controlling Scaling Law | Governing Criterion | Validity Window | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| High-cycle Basquin S–N | $N_f \propto \sigma_{\text{eq}}^{1/b}$ ($|1/b| \approx 10\text{–}20$) | $\sigma_{\text{eq}} = \sigma_f'(2N_f)^b$ | Macro-elastic ($N_f \gtrsim 10^4$), smooth or mild notch | Small stress underestimates cause decade-level life errors |
| Modified Goodman mean stress | Linear $(\sigma_a/\sigma_e) + (\sigma_m/\sigma_u)$ | $n_f = \left(\frac{K_f\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_u}\right)^{-1}$ | $\sigma_m \ge 0$; pair with static yield $K_f\sigma_a + \sigma_m < \sigma_y$ | Ignoring tensile residual stress lowers true $n_f$ |
| Palmgren–Miner spectrum | Linear sum $D = \sum n_i / N_i$ | $D \le D_{\text{crit}}$ ($0.25\text{–}1.0$) | Stationary random spectra without severe load-order spikes | High-low block sequence fails below $D = 1$ |
| Paris-law crack growth ($m > 2$) | $N_p \propto \Delta\sigma^{-m}\,a_i^{1 - m/2}$ | $\frac{da}{dN} = C(Y\Delta\sigma\sqrt{\pi a})^m$ | Small-scale yielding; $\Delta K_{\text{th}} < \Delta K < K_{Ic}$ | Undetected micro-notch ($a_i$ larger than assumed) |
| Threshold non-propagation | $\Delta K \le \Delta K_{\text{th}}$ | $a_{\max} < \frac{1}{\pi}\left(\frac{\Delta K_{\text{th}}}{Y\Delta\sigma}\right)^2$ | Ultra-high cycles ($>10^8$), crack-arrest sizing | Short-crack Kitagawa–Takahashi effect grows below $\Delta K_{\text{th}}$ |

## 4. Worked Example: Notched Flexure Goodman/Basquin Life and Paris Crack Propagation

Analyze a synthetic Ti-alloy flexural actuator linkage ($K_t = 1.50$, $q = 0.80$, $\sigma_e = 320\text{ MPa}$, $\sigma_u = 900\text{ MPa}$, $\sigma_f' = 1400\text{ MPa}$, $b = -0.095$) operating under $\sigma_a = 110\text{ MPa}$ and $\sigma_m = 180\text{ MPa}$:

1. **Fatigue notch factor and Goodman safety factor:**
   $$K_f = 1 + 0.80(1.50 - 1) = 1.40, \qquad n_f = \left(\frac{1.40 \times 110}{320} + \frac{180}{900}\right)^{-1} = (0.48125 + 0.20000)^{-1} = 1.468.$$
2. **Equivalent fully reversed stress and Basquin life:**
   $$\sigma_{\text{eq}} = \frac{1.40 \times 110}{1 - 180/900} = \frac{154.0}{0.800} = 192.5\text{ MPa}, \qquad N_f = \frac{1}{2}\left(\frac{192.5}{1400}\right)^{-1/0.095} = 5.88 \times 10^8\text{ cycles}.$$
3. **Damage-tolerant Paris-law audit:** Suppose an inspection limit permits an initial edge flaw $a_i = 0.20\text{ mm}$ ($2.00 \times 10^{-4}\text{ m}$) growing to $a_c = 3.20\text{ mm}$ ($3.20 \times 10^{-3}\text{ m}$) under $\Delta\sigma = 160\text{ MPa}$, $Y = 1.12$, $m = 3.00$, and $C = 1.00 \times 10^{-11}\text{ m}/(\text{cycle}\cdot(\text{MPa}\sqrt{\text{m}})^3)$. Since $m/2 - 1 = 0.50$, $a_i^{-0.5} - a_c^{-0.5} = 70.711 - 17.678 = 53.033\text{ m}^{-1/2}$, and $Y\Delta\sigma\sqrt{\pi} = 317.62\text{ MPa}\cdot\text{m}^{0.5}$:
   $$N_p = \frac{53.033}{(1.00 \times 10^{-11})(0.50)(317.62)^3} = 3.310 \times 10^5\text{ cycles} = 331.0\text{ kcycles}.$$
   Notice the stark contrast: an initially uncracked S–N estimate predicts $>10^8$ cycles, yet a $0.20\text{ mm}$ machining scratch cuts propagation life by three orders of magnitude!

## 5. Model Breakdown & Engineering Confounders

1. **Corrosion fatigue in physiological saline environments:** Aqueous chloride ions break down passive oxide layers at crack tips, eliminating the horizontal metallic endurance knee $\sigma_e$, accelerating $C$, and lowering $\Delta K_{\text{th}}$ compared to dry benchtop air tests.
2. **Short-crack anomalies and El Haddad breakdown:** For micro-flaws comparable to microstructural grain size ($a_i \lesssim 50\ \mu\text{m}$), cracks propagate faster than predicted by long-crack Paris curves because crack-wake closure has not yet developed.
3. **Multiaxial non-proportional loading and residual stresses:** Bending combined with out-of-phase torsion rotates principal stress axes each cycle, invalidating uniaxial Goodman projections; similarly, tensile laser-welding residual stresses add directly to $\sigma_m$ unless shot-peened or annealed.
4. **Superelastic and polymeric hysteresis:** Nitinol (NiTi) undergoes stress-induced martensitic phase transformation where strain-life ($\varepsilon$–$N$) rather than stress-life governs durability, while cyclic polymers suffer viscoelastic self-heating at elevated frequencies.

All structural fatigue and fracture models here are strictly pre-clinical benchtop teaching benchmarks and provide no implantable device endurance certification or regulatory submission evidence.
