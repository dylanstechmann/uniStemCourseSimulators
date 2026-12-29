# Chain-Growth & Controlled Radical Polymerization: ATRP/RAFT Kinetics & Kinetic Chain Length

## Learning aims

Whereas step-growth polymerization links functional groups gradually across the entire monomer pool, **chain-growth polymerization** grows high-molar-mass chains rapidly from rare active centers—typically carbon radicals—within seconds of reaction onset. Photo-crosslinking of GelMA and PEGDA bioinks inside SLA/DLP vat bioprinters, thermal curing of poly(methyl methacrylate), and precision synthesis of thermoresponsive PNIPAM or zwitterionic antifouling brushes all depend on radical chain-growth kinetics. Understanding how initiation, propagation, termination, and chain transfer control both polymerization speed $R_p$ and degree of polymerization $\bar{X}_n$ is essential for balancing cure speed against radical toxicity, viscosity buildup, and polymer architecture.

This module derives the quasi-steady-state approximation (QSSA) for conventional free-radical polymerization (FRP), quantifies the inverse trade-off between rate $R_p \propto [I]^{1/2}$ and kinetic chain length $\nu \propto [I]^{-1/2}$, applies the **Mayo equation** for chain transfer, explains the diffusion-controlled **Trommsdorff–Norrish autoacceleration (gel effect)**, and formulates modern **controlled radical polymerization (CRP)** techniques—Reversible Addition–Fragmentation Chain Transfer (**RAFT**) and Atom-Transfer Radical Polymerization (**ATRP**) driven by the persistent radical effect—that deliver narrow dispersity ($Đ < 1.2$) and living block-copolymer macromers. All kinetic constants and concentrations are `synthetic-original` computational teaching models from an AI-assisted personal hobby/learning STEM project; they remain unreviewed, formative-only, strictly non-clinical, and non-GMP.

## Elementary free-radical steps and the quasi-steady-state approximation

Conventional free-radical polymerization proceeds through four kinetic elementary steps:

1. **Initiation:** Thermal or photochemical cleavage of initiator $I$ with rate constant $k_d$ and cage escape efficiency $f \in (0, 1)$ generates two primary radicals ($I \xrightarrow{k_d} 2 R\cdot$), which add to monomer $M$ at overall initiation rate $R_i = 2 f k_d [I]$.
2. **Propagation:** Active macroradicals $M_n\cdot$ add monomer successively ($M_n\cdot + M \xrightarrow{k_p} M_{n+1}\cdot$) at total monomer consumption rate $R_p = k_p [M] [M\cdot]$, where $[M\cdot] = \sum_n [M_n\cdot]$ is total active radical concentration.
3. **Bimolecular termination:** Two macroradicals destroy each other either by **combination** ($M_n\cdot + M_m\cdot \xrightarrow{k_{tc}} P_{n+m}$, joining two radicals into one dead chain) or **disproportionation** ($M_n\cdot + M_m\cdot \xrightarrow{k_{td}} P_n + P_m$, transferring a $\beta$-hydrogen to yield two dead chains). With $k_t = k_{tc} + k_{td}$ defined by $-d[M\cdot]/dt = 2 k_t [M\cdot]^2$, the termination rate of radicals is $R_t = 2 k_t [M\cdot]^2$.
4. **Chain transfer:** An active radical abstracts an atom from solvent, monomer, initiator, or an added thiol chain-transfer agent $S$ ($M_n\cdot + S \xrightarrow{k_{tr,S}} P_n + S\cdot$), terminating the growing polymer chain without reducing total radical count (provided $S\cdot$ reinitiates rapidly).

## Derivation: QSSA rate law, kinetic chain length, Mayo transfer & CRP living control

### 1. Steady-state radical concentration, $R_p$, and kinetic chain length $\nu$

Because radical lifetimes are typically $0.1\text{–}5\ \mathrm{s}$ while polymerization lasts minutes to hours, total radical concentration quickly reaches a **quasi-steady state** where radical generation balances bimolecular radical destruction ($R_i = R_t$):

$$
2 f k_d [I] = 2 k_t [M\cdot]^2 \implies [M\cdot] = \sqrt{\frac{f k_d [I]}{k_t}}.
$$

Substituting $[M\cdot]$ into $R_p = k_p [M] [M\cdot]$ gives the classic free-radical propagation rate law:

$$
R_p = k_p [M] \sqrt{\frac{f k_d [I]}{k_t}}.
$$

The **kinetic chain length** $\nu$ measures the average number of monomer units polymerized per active radical initiated before termination:

$$
\nu = \frac{R_p}{R_i} = \frac{k_p [M] [M\cdot]}{2 k_t [M\cdot]^2} = \frac{k_p [M]}{2 \sqrt{f k_d k_t [I]}}.
$$

Inspect the stark structural tension exposed by comparing $R_p$ and $\nu$: **doubling $[I]$ speeds up $R_p$ by $\sqrt{2}$ while shrinking kinetic chain length $\nu$ by $1/\sqrt{2}$!** Furthermore, in the absence of chain transfer, dead polymer degree of polymerization depends directly on the termination mechanism: pure combination joins two growing radicals into one polymer molecule ($\bar{X}_n = 2\nu$, ideal dispersity $Đ = 1.5$), whereas pure disproportionation yields one dead chain per radical ($\bar{X}_n = \nu$, ideal dispersity $Đ = 2.0$).

### 2. Mayo chain-transfer equation

When chain transfer to additive $S$ (rate $R_{tr,S} = k_{tr,S}[M\cdot][S]$) competes with bimolecular termination, the total number of dead chains formed per unit time rises, so inverse degree of polymerization sums all chain-stopping pathways—yielding the **Mayo equation**:

$$
\frac{1}{\bar{X}_n} = \frac{1}{\bar{X}_{n,0}} + C_S \frac{[S]}{[M]}, \qquad C_S = \frac{k_{tr,S}}{k_p},
$$

where $\bar{X}_{n,0}$ is the transfer-free chain length and $C_S$ is the dimensionless chain-transfer constant. Thiols exhibit large $C_S$ values ($0.01\text{–}10$) and are deliberately dosed into hydrogel prepolymers to moderate kinetic chain length or switch polymerization from chain-growth acrylate homopolymerization into step-growth thiol–ene click networks!

### 3. Controlled radical polymerization: RAFT and ATRP

Conventional FRP yields broad dispersities ($Đ \ge 1.5\text{–}2.0$) and cannot synthesize clean block copolymers because each chain lives for barely one second and dies permanently. **Controlled radical polymerization (CRP)** suppresses bimolecular termination by locking $> 99.9\%$ of chains in a **dormant** state that exchanges rapidly and reversibly with a tiny pool ($[R\cdot] \sim 10^{-8}\ \mathrm{M}$) of active growing radicals:

- **RAFT (Reversible Addition–Fragmentation Chain Transfer):** A thiocarbonylthio chain-transfer agent (CTA) shuttles the active radical rapidly among all growing chains via degenerative addition–fragmentation. Because nearly every chain originates from a CTA molecule (when $[CTA]_0 \gg [I]_0$), targeted molar mass grows strictly linearly with conversion $p$:
  $$
  M_n = M_{\mathrm{CTA}} + M_0 \frac{[M]_0}{[CTA]_0} p, \qquad Đ \approx 1 + \frac{1}{\bar{X}_n} \quad (\text{ideal Poisson limit}).
  $$
- **ATRP (Atom-Transfer Radical Polymerization):** A transition-metal activator complex (such as $\mathrm{Cu^I/L}$) reversibly abstracts a halogen atom $X$ from dormant alkyl halide $R\text{-}X$ to form active radical $R\cdot$ and deactivator $\mathrm{Cu^{II}X/L}$ with equilibrium constant $K_{\mathrm{ATRP}} = k_{\mathrm{act}} / k_{\mathrm{deact}}$:
  $$
  [R\cdot] = K_{\mathrm{ATRP}} [R\text{-}X] \frac{[\mathrm{Cu^I}]}{[\mathrm{Cu^{II}}]}.
  $$
  Crucially, ATRP self-regulates via the **persistent radical effect (PRE)**: early irreversible radical-radical coupling consumes a tiny fraction of $R\cdot$ while leaving behind excess deactivator $\mathrm{Cu^{II}}$, which shifts equilibrium strongly toward the dormant side, drives $[R\cdot]$ down to nanomolar levels, and lets all chains grow synchronously!

## Fully worked example

Evaluate five synthetic free-radical and controlled-radical polymerization benchmarks:

1. **Steady-state free-radical propagation rate $R_p$ ($k_p = 400.0\ \mathrm{L/(mol\cdot s)}$, $[M] = 2.50\ \mathrm{mol/L}$, $f = 0.600$, $k_d = 1.50 \times 10^{-5}\ \mathrm{s^{-1}}$, $k_t = 3.60 \times 10^7\ \mathrm{L/(mol\cdot s)}$) at $[I] = 0.0100\ \mathrm{mol/L}$ vs. $0.0400\ \mathrm{mol/L}$:**
   At $[I] = 0.0100\ \mathrm{mol/L}$:
   $$
   [M\cdot] = \sqrt{\frac{(0.600)(1.50 \times 10^{-5})(0.0100)}{3.60 \times 10^7}} = \sqrt{\frac{9.00 \times 10^{-8}}{3.60 \times 10^7}} = \sqrt{2.50 \times 10^{-15}} = 5.00 \times 10^{-8}\ \mathrm{mol/L},
   $$
   $$
   R_p = (400.0)(2.50)(5.00 \times 10^{-8}) = 5.00 \times 10^{-5}\ \mathrm{mol/(L\cdot s)} = 0.0500\ \mathrm{mM/s}.
   $$
   Quadrupling initiator to $[I] = 0.0400\ \mathrm{mol/L}$ doubles $[M\cdot]$ to $1.00 \times 10^{-7}\ \mathrm{mol/L}$ and doubles $R_p$ to $0.1000\ \mathrm{mM/s}$.

2. **Kinetic chain length $\nu$ for the baseline $[I] = 0.0100\ \mathrm{mol/L}$ run:**
   Initiation rate $R_i = 2(0.600)(1.50 \times 10^{-5})(0.0100) = 1.80 \times 10^{-7}\ \mathrm{mol/(L\cdot s)}$, giving:
   $$
   \nu = \frac{R_p}{R_i} = \frac{5.00 \times 10^{-5}}{1.80 \times 10^{-7}} = 277.8.
   $$
   If termination occurs purely by disproportionation, $\bar{X}_n = 277.8$; if purely by combination, $\bar{X}_n = 555.6$.

3. **RAFT targeted molar mass ($[M]_0 = 2.00\ \mathrm{M}$, $M_0 = 100.0\ \mathrm{g/mol}$, $[CTA]_0 = 0.0100\ \mathrm{M}$, $M_{\mathrm{CTA}} = 300.0\ \mathrm{g/mol}$, $p = 0.800$):**
   $$
   M_n = 300.0 + (100.0)\!\left(\frac{2.00}{0.0100}\right)(0.800) = 300.0 + 16{,}000 = 16{,}300\ \mathrm{g/mol}.
   $$

4. **Mayo chain transfer ($\bar{X}_{n,0} = 1{,}000$, $C_S = 0.0200$, $[S]/[M] = 0.200$):**
   $$
   \frac{1}{\bar{X}_n} = \frac{1}{1{,}000} + (0.0200)(0.200) = 0.00100 + 0.00400 = 0.00500 \implies \bar{X}_n = 200.0.
   $$

5. **ATRP equilibrium active radical concentration ($K_{\mathrm{ATRP}} = 1.00 \times 10^{-7}$, $[R\text{-}X] = 0.0200\ \mathrm{M}$, $[\mathrm{Cu^I}]/[\mathrm{Cu^{II}}] = 5.00$):**
   $$
   [R\cdot] = (1.00 \times 10^{-7})(0.0200)(5.00) = 1.00 \times 10^{-8}\ \mathrm{M} = 10.00\ \mathrm{nM}.
   $$

## Regimes and model breakdown

Ideal steady-state radical kinetics break down dramatically in concentrated resins and photopolymerizable bioinks:

- **Trommsdorff–Norrish autoacceleration (gel effect):** Once bulk or concentrated-resin conversion passes $20\text{–}40\%$, polymer chains entangle and solution viscosity rises orders of magnitude. Bulky macroradicals can no longer diffuse together to terminate, slashing $k_t$ by $10^2\text{–}10^4\times$ while small monomer molecules still diffuse easily to radical tips ($k_p$ stays nearly constant). Because $R_p \propto k_t^{-1/2}$ and $\nu \propto k_t^{-1/2}$, both rate and molar mass surge abruptly—often triggering exothermic thermal runaway in thick vat resins!
- **Glass effect (vitrification cutoff):** At still higher conversion, if the polymerizing mixture's $T_g$ rises above reaction temperature, even small-monomer diffusion freezes ($k_p \to 0$) and polymerization stalls short of $100\%$ conversion, leaving cytotoxic unreacted acrylate monomer trapped inside printed parts unless post-cured thermally or washed thoroughly.
- **Oxygen inhibition and cytotoxicity of residual catalysts:** Ambient dissolved $\mathrm{O_2}$ rapidly converts carbon radicals into unreactive peroxyl radicals (analyzed quantitatively in Module 12), while residual copper catalysts from traditional ATRP are acutely cytotoxic unless reduced to ppm levels via photo-ATRP/ARGET-ATRP or replaced by metal-free PET-RAFT prior to cell contact.
- **Dead-chain accumulation in CRP:** Pushing RAFT or ATRP too fast (excess radical initiator or overly high $K_{\mathrm{ATRP}}$) elevates bimolecular termination, eroding end-group fidelity and broadening $Đ$ well above the ideal Poisson limit $1 + 1/\bar{X}_n$.

All rate constants, radical levels, and RAFT/ATRP recipes above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero ISO 10993 or cGMP claims.
