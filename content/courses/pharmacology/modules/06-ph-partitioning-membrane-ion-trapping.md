# pH-Partitioning, Henderson–Hasselbalch Ionization, and Ion Trapping

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Ionization Equilibria and Lipophilic Partitioning

Most small-molecule pharmacological probes are ionizable weak monoprotic acids ($\text{HA} \rightleftharpoons \text{H}^+ + \text{A}^-$) or weak bases ($\text{BH}^+ \rightleftharpoons \text{H}^+ + \text{B}$). Because uncharged molecules shed their aqueous hydration shells far more readily than permanently charged ions, the neutral fraction $f_{\text{un}}$ controls both octanol-water distribution ($\log D_{\text{pH}}$) and passive diffusive flux across hydrophobic lipid bilayers. Whenever a barrier separates two aqueous chambers maintained at different $\text{pH}$ values, selective permeability of the neutral species drives asymmetric steady-state solute accumulation known as **transmembrane ion trapping**.

## 2. First-Principles Derivation: Henderson–Hasselbalch, Ion Trapping, and Effective Permeability

### 2.1 Weak Acid and Weak Base Ionization Mass Balance

Begin with the thermodynamic acid dissociation equilibrium constant $K_a$ for a weak monoprotic acid ($\text{HA} \rightleftharpoons \text{H}^+ + \text{A}^-$) and for the protonated conjugate acid of a weak monoprotic base ($\text{BH}^+ \rightleftharpoons \text{H}^+ + \text{B}$):

$$\text{Weak acid: } K_a = \frac{[\text{H}^+][\text{A}^-]}{[\text{HA}]}, \qquad \text{Weak base: } K_a = \frac{[\text{H}^+][\text{B}]}{[\text{BH}^+]}.$$

Taking $-\log_{10}$ of both sides and defining $\text{pH} = -\log_{10}[\text{H}^+]$ and $\text{p}K_a = -\log_{10} K_a$ yields the **Henderson–Hasselbalch equations**:

$$\text{Weak acid: } \frac{[\text{A}^-]}{[\text{HA}]} = 10^{\text{pH} - \text{p}K_a}, \qquad \text{Weak base: } \frac{[\text{BH}^+]}{[\text{B}]} = 10^{\text{p}K_a - \text{pH}}.$$

Enforcing total aqueous solute conservation ($C = [\text{HA}] + [\text{A}^-]$ for an acid; $C = [\text{B}] + [\text{BH}^+]$ for a base) gives the exact **unionized (neutral) fraction** $f_{\text{un}}(\text{pH})$ and ionized fraction $f_{\text{ion}}(\text{pH}) = 1 - f_{\text{un}}(\text{pH})$:

$$f_{\text{un,acid}}(\text{pH}) = \frac{[\text{HA}]}{[\text{HA}] + [\text{A}^-]} = \frac{1}{1 + 10^{\text{pH} - \text{p}K_a}}, \qquad f_{\text{un,base}}(\text{pH}) = \frac{[\text{B}]}{[\text{B}] + [\text{BH}^+]} = \frac{1}{1 + 10^{\text{p}K_a - \text{pH}}}.$$

At $\text{pH} = \text{p}K_a$, exactly $50\%$ of solute is unionized ($f_{\text{un}} = 0.50$). Each $1.0$-unit shift toward the ionizing direction raises the ionized-to-neutral ratio ten-fold. For an organic-aqueous biphasic equilibrium in which only the neutral form partitions into octanol with intrinsic partition coefficient $P = [\text{un}]_{\text{oct}}/[\text{un}]_{\text{aq}}$, the apparent distribution coefficient $D_{\text{pH}} = [\text{un}]_{\text{oct}} / C_{\text{aq}} = P\,f_{\text{un}}(\text{pH})$ obeys:

$$\log D_{\text{pH}} = \log P + \log_{10}\!\left(f_{\text{un}}(\text{pH})\right) = \begin{cases} \log P - \log_{10}\!\left(1 + 10^{\text{pH} - \text{p}K_a}\right) & \text{(weak acid)}, \\ \log P - \log_{10}\!\left(1 + 10^{\text{p}K_a - \text{pH}}\right) & \text{(weak base)}. \end{cases}$$

In the strongly ionized regime ($|\text{pH} - \text{p}K_a| \ge 2$), $\log D_{\text{pH}}$ declines linearly with unit slope, $\log D_{\text{pH}} \approx \log P - |\text{pH} - \text{p}K_a|$, until finite ion-pair partitioning $P_{\text{ion}}$ sets a lower floor.

### 2.2 Steady-State Membrane Ion-Trapping Ratio Across a $\Delta\text{pH}$ Gradient

Consider a planar lipid membrane separating two well-mixed, buffered aqueous chambers—Chamber 1 at $\text{pH}_1$ and Chamber 2 at $\text{pH}_2$—with zero transmembrane voltage ($\Delta \psi = 0$). By Fick's first law across a homogeneous barrier of thickness $h$, the net passive diffusive flux $J$ from Chamber 1 to Chamber 2 sums independent neutral and ionized permeation pathways:

$$J = P_u\left([\text{un}]_1 - [\text{un}]_2\right) + P_i\left([\text{ion}]_1 - [\text{ion}]_2\right),$$

where $P_u = D_u K_{m,u}/h$ and $P_i = D_i K_{m,i}/h$ are the intrinsic membrane permeabilities of the unionized and ionized forms (typically $P_i \ll P_u$).

First take the **ideal pH-partitioning limit** ($P_i = 0$, strictly impermeable to ions). At passive steady state ($J = 0$), neutral concentrations must equalize across the membrane:

$$[\text{un}]_1 = [\text{un}]_2 \implies f_{\text{un},1}\,C_1 = f_{\text{un},2}\,C_2 \implies \frac{C_2}{C_1} = \frac{f_{\text{un},1}}{f_{\text{un},2}}.$$

Substituting the Henderson–Hasselbalch fractions produces the exact **ideal ion-trapping accumulation ratios**:

$$\text{Weak acid: } \frac{C_2}{C_1} = \frac{1 + 10^{\text{pH}_2 - \text{p}K_a}}{1 + 10^{\text{pH}_1 - \text{p}K_a}}, \qquad \text{Weak base: } \frac{C_2}{C_1} = \frac{1 + 10^{\text{p}K_a - \text{pH}_2}}{1 + 10^{\text{p}K_a - \text{pH}_1}}.$$

Therefore, without any active ATP-consuming pump, **weak acids accumulate on the more alkaline (higher-$\text{pH}$) side** and **weak bases accumulate on the more acidic (lower-$\text{pH}$) side**, fueled indirectly by the proton-motive maintenance of $\Delta\text{pH} = \text{pH}_2 - \text{pH}_1$. When both chambers lie far into the ionized regime ($|\text{pH}_i - \text{p}K_a| \gg 1$), the ideal trapping ratio approaches $10^{|\Delta\text{pH}|}$—a $100$-fold gradient across $\Delta\text{pH} = 2.0$.

### 2.3 Effective Permeability $P_{\text{eff}}(\text{pH})$, Finite Ion Leak, and Boundary-Layer Series Resistance

Rewrite the total unidirectional flux out of a chamber at $\text{pH}$ by expressing $[\text{un}] = f_{\text{un}} C$ and $[\text{ion}] = (1 - f_{\text{un}}) C$:

$$J_{1\to 2} = \left[P_u\,f_{\text{un}}(\text{pH}_1) + P_i\left(1 - f_{\text{un}}(\text{pH}_1)\right)\right] C_1 \equiv P_{\text{eff}}(\text{pH}_1)\,C_1.$$

Thus the **pH-dependent effective membrane permeability** is the ionization-weighted average:

$$P_{\text{eff}}(\text{pH}) = P_u\,f_{\text{un}}(\text{pH}) + P_i\left(1 - f_{\text{un}}(\text{pH})\right) = P_u\!\left[f_{\text{un}}(\text{pH}) + \frac{P_i}{P_u}\left(1 - f_{\text{un}}(\text{pH})\right)\right].$$

Setting net steady-state flux $J = P_{\text{eff}}(\text{pH}_1) C_1 - P_{\text{eff}}(\text{pH}_2) C_2 = 0$ generalizes the accumulation ratio to arbitrary finite ion leak ratio $\varepsilon = P_i / P_u > 0$:

$$\frac{C_2}{C_1} = \frac{P_{\text{eff}}(\text{pH}_1)}{P_{\text{eff}}(\text{pH}_2)} = \frac{f_{\text{un},1} + \varepsilon(1 - f_{\text{un},1})}{f_{\text{un},2} + \varepsilon(1 - f_{\text{un},2})}.$$

This exact formula demonstrates why real membranes never generate infinite trapping gradients: as $f_{\text{un},2} \to 0$, the denominator bottoms out at $\varepsilon = P_i / P_u$, capping total trapping strictly below $C_2 / C_1 < P_u / P_i$. Even a tiny $1\%$ ion permeability leak ($\varepsilon = 0.01$) caps maximum accumulation below $100$-fold regardless of how large $\Delta\text{pH}$ becomes.

Furthermore, in real unstirred aqueous media, solute must traverse an **unstirred aqueous boundary layer (ABL)** of permeability $P_{\text{ABL}} = D_{\text{aq}} / \delta_{\text{ABL}}$ in series with the lipid membrane. Adding transport resistances in series gives apparent overall permeability:

$$\frac{1}{P_{\text{app}}(\text{pH})} = \frac{1}{P_{\text{ABL}}} + \frac{1}{P_{\text{eff}}(\text{pH})} \implies P_{\text{app}}(\text{pH}) = \frac{P_{\text{ABL}}\,P_{\text{eff}}(\text{pH})}{P_{\text{ABL}} + P_{\text{eff}}(\text{pH})}.$$

For highly lipophilic solutes ($P_u \gg P_{\text{ABL}}$), aqueous diffusion limits transport near the neutral plateau, shifting the apparent half-maximal permeability $\text{pH}_{\text{app}}$ away from $\text{p}K_a$ by roughly $\Delta\text{pH}_{\text{shift}} \approx \log_{10}(P_u / P_{\text{ABL}})$—a classic experimental artifact in synthetic PAMPA membrane assays.

## 3. Quantitative Scaling & Regime Comparison

| Ionization / Transport Regime | Governing Parameter Condition | $f_{\text{un}}$ & $P_{\text{eff}}(\text{pH})$ Scaling | Trapping Ratio $C_2/C_1$ Behavior | Key Diagnostic Signature |
| --- | --- | --- | --- | --- |
| Neutral plateau (acid $\text{pH} \ll \text{p}K_a$; base $\text{pH} \gg \text{p}K_a$) | $|\text{pH} - \text{p}K_a| \ge 2$ on neutral side | $f_{\text{un}} \approx 1$, $P_{\text{eff}} \approx P_u$ | $C_2/C_1 \approx 1$ if both sides neutral | $\log D_{\text{pH}} \approx \log P$ (flat plateau) |
| Buffering transition zone | $\text{pH} = \text{p}K_a$ | $f_{\text{un}} = 0.50$, $\log D = \log P - 0.301$ | Sensitive to small $\Delta\text{pH}$ shifts | Inflection point of ideal membrane permeability |
| Ideal ion-trapping regime | $P_i = 0$, ionized in Chamber 2 | $P_{\text{eff}} = P_u f_{\text{un}}$ | $C_2/C_1 = f_{\text{un},1}/f_{\text{un},2} \to 10^{|\Delta\text{pH}|}$ | Acid traps on alkaline side; base traps on acidic side |
| Finite ion-leak cap | $f_{\text{un},2} \ll P_i/P_u \ll 1$ | $P_{\text{eff},2} \approx P_i$ | $C_2/C_1 \le P_u / P_i$ (hard ceiling) | Trapping ratio saturates despite widening $\Delta\text{pH}$ |
| Boundary-layer limited | $P_u f_{\text{un}} \gg P_{\text{ABL}}$ | $P_{\text{app}} \approx P_{\text{ABL}}$ (constant) | Apparent $\text{pH}$ inflection shifts by $\log_{10}(P_u/P_{\text{ABL}})$ | Stirring speed increases $P_{\text{app}}$ for lipophilic probes |
| Electrostatic coupling ($\Delta\psi \neq 0$) | Charged species + membrane voltage | Nernst–Planck / GHK flux | Cations concentrate on negative-voltage side | Trapping ratio shifts even when $\Delta\text{pH} = 0$ |

## 4. Worked Example: Ion Trapping, $\log D$ Scaling, and Finite Ion-Leak Attenuation

Consider a synthetic weak base with $\text{p}K_a = 8.4$ and intrinsic $\log P = 3.00$ equilibrating across a passive barrier between Chamber 1 ($\text{pH}_1 = 7.4$) and Chamber 2 ($\text{pH}_2 = 5.4$).

1. **Unionized fractions and $\log D_{7.4}$:** In Chamber 1, $10^{8.4 - 7.4} = 10$, giving $f_{\text{un},1} = 1/(1 + 10) = 0.09091$ and:
   $$\log D_{7.4} = 3.00 + \log_{10}(1/11) = 3.00 - 1.0414 = 1.9586.$$
   In Chamber 2, $10^{8.4 - 5.4} = 1000$, giving $f_{\text{un},2} = 1/1001 = 0.0009990$.
2. **Ideal zero-leak trapping ratio ($P_i = 0$):**
   $$\frac{C_2}{C_1} = \frac{1 + 1000}{1 + 10} = \frac{1001}{11} = 91.0.$$
   The acidic chamber concentrates the weak base $91$-fold purely via passive ionization asymmetry.
3. **Finite ion-leak attenuation ($P_i / P_u = 0.0050$):** Now allow modest ionized permeability $\varepsilon = 0.0050$. The normalized effective permeabilities become:
   $$\frac{P_{\text{eff},1}}{P_u} = \frac{1}{11} + 0.0050\!\left(\frac{10}{11}\right) = 0.09545, \qquad \frac{P_{\text{eff},2}}{P_u} = \frac{1}{1001} + 0.0050\!\left(\frac{1000}{1001}\right) = 0.005994.$$
   The steady-state accumulation ratio drops sharply from $91.0$ to $0.09545 / 0.005994 = 15.92$—showing how a half-percent ion leak cuts extreme trapping by more than five-fold.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Polyprotic and zwitterionic solutes:** Ampholytes carrying both acidic and basic groups form neutral-net-charge zwitterions near their isoelectric point whose high dipole moments severely suppress bilayer permeability relative to simple monoprotic predictions.
- **Carrier-mediated influx/efflux and paracellular pores:** Active transporters (e.g., ATP-driven efflux pumps) and aqueous tight-junction channels bypass lipid solubility constraints entirely, breaking passive $P_{\text{eff}}(\text{pH})$ curves.
- **Membrane electrical potential ($\Delta\psi$):** Even small ionized permeability couples strongly to transmembrane potential ($z F \Delta\psi / (RT)$), biasing steady-state accumulation of cations into negatively polarized compartments independently of $\Delta\text{pH}$.
- **Surface microclimate pH and aqueous unstirred layers:** Negatively charged phospholipid headgroups attract protons, lowering interfacial $\text{pH}_{\text{surface}}$ below bulk $\text{pH}$ and shifting apparent $\text{p}K_a$ at the membrane interface.

All chambers and permeability calculations here are idealized physicochemical transport models with no clinical absorption or therapeutic administration assertions.
