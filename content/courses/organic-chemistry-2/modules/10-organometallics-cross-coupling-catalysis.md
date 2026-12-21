# Organometallics & Transition-Metal Cross-Coupling Catalysis

**Module:** 10 (`organic-chemistry-2-10`) | **Scope:** Theoretical & synthetic organometallic electron counting and catalytic cycles (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/), [MIT OCW 5.43](https://ocw.mit.edu/courses/5-43-advanced-organic-chemistry-spring-2007/pages/syllabus/), and [UCI Chem 51C](https://open.uci.edu/courses/chem_51c_organic_chemistry.html).

## 1. Tolman 16- and 18-Electron Counting & Formal Oxidation States

Transition-metal catalysis relies on shuttling a metal center cleanly between coordinatively saturated **18-electron** (octahedral/trigonal-bipyramidal/tetrahedral closed-shell) and coordinatively unsaturated **16-electron** (square-planar $d^8$, e.g., $\text{Pd(II)}, \text{Rh(I)}, \text{Pt(II)}$) intermediates capable of binding substrates. Under the **ionic (donor-pair) electron-counting formalism**:

1. Assign anionic **X-type** ligands ($\text{Cl}^-, \text{Br}^-, \text{I}^-, \text{R}^-, \text{Ar}^-, \text{H}^-, \text{OR}^-$) a formal $-1$ charge and count each as a **$2e^-$ donor**.
2. Assign neutral **L-type** ligands ($\text{PR}_3, \text{CO}, \text{NHC}, \text{alkene}\ \eta^2, \text{solv}$) a $0$ charge and count each as a **$2e^-$ donor** (polyhapto $\eta^5\text{-Cp}^-$ is a $6e^-$ $\text{LX}_2$ anionic donor).
3. Deduce the metal formal oxidation state $m$ from overall complex charge $q = m - n_X$, find its remaining $d$-electron count $d = \text{Group} - m$ (e.g., $\text{Pd}$ is Group $10$: $\text{Pd}(0)$ is $d^{10}$, $\text{Pd(II)}$ is $d^8$), and sum:
   $$N_e = d + 2(n_X + n_L).$$

For example, the classic cross-coupling intermediate $[\text{Pd}(\text{PPh}_3)_2(\text{Ar})(\text{Br})]$ has two X-type ligands ($\text{Ar}^-, \text{Br}^-$) and two L-type ligands ($\text{PPh}_3$), zero net charge, so $\text{Pd}$ is $\text{Pd(II)}$ ($d^8$) and $N_e = 8 + 2(2 + 2) = 16\text{ e}^-$ (square-planar $d^8$).

## 2. First-Principles Derivation: Ligand-Field 16/18e Basis, Energetic Span Model & Deactivating-Catalyst TON

### 2.1 Orbital-Counting Origin of the 18-Electron and Square-Planar 16-Electron Rules

A $d$-block transition metal provides nine valence atomic orbitals: one $ns$, three $np$, and five $(n-1)d$ orbitals. Combining these nine metal orbitals with $M$ ligand $\sigma$-donor lone pairs generates $M$ bonding $\sigma_{\text{ML}}$ orbitals, $M$ antibonding $\sigma^*_{\text{ML}}$ orbitals, and $9 - M$ nonbonding (or $\pi$-backbonding) metal $d$-orbitals. Filling all bonding and nonbonding orbitals while leaving all antibonding $\sigma^*_{\text{ML}}$ orbitals strictly empty accommodates $2M + 2(9 - M) = 18$ valence electrons regardless of coordination number $M$.

Why do late transition-metal $d^8$ complexes ($\text{Pd(II)}, \text{Rh(I)}, \text{Pt(II)}$) break the 18-electron rule and prefer **16-electron square-planar** geometries? In $D_{4h}$ square-planar symmetry with ligands placed along the $\pm x$ and $\pm y$ axes, the $d_{x^2 - y^2}$ orbital points directly into all four ligand lone pairs, elevating its $\sigma^*_{x^2 - y^2}$ antibonding level far above the remaining four $d$-orbitals ($d_{xz}, d_{yz}, d_{z^2}, d_{xy}$) while leaving the perpendicular $p_z$ orbital nonbonding and high in energy. Filling four ligand $\sigma$-bonding pairs ($8e^-$) plus four lower $d$-orbitals ($8e^-$) yields a strongly stabilized **16-electron** closed shell—leaving an accessible axial vacant site for substrate coordination and elementary turnover!

### 2.2 Kozuch–Shaik Energetic Span Model Linking Cycle Barriers to TOF

In a multi-step catalytic cycle (such as Suzuki–Miyaura or Heck coupling), macroscopic **Turnover Frequency ($\text{TOF}$)** is generally **not** determined solely by the highest single transition state relative to its immediate preceding intermediate. Applying Eyring transition-state theory across a closed steady-state catalytic cycle with intermediates $I_i$ and transition states $T_j$ (and net exergonic cycle free energy $\Delta G_r < 0$) yields the **Kozuch–Shaik Energetic Span equation**:

$$\text{TOF} = \frac{k_B T}{h}\,\exp\!\left(-\frac{\delta E}{R T}\right),$$

where the **energetic span** $\delta E$ is the maximum free-energy climb from the **TOF-determining intermediate ($I_{\text{TDI}}$)** to the **TOF-determining transition state ($T_{\text{TDTS}}$)**:

$$\delta E = \begin{cases} T_{\text{TDTS}} - I_{\text{TDI}}, & \text{if } T_{\text{TDTS}} \text{ appears after } I_{\text{TDI}}, \\ T_{\text{TDTS}} - I_{\text{TDI}} + \Delta G_r, & \text{if } T_{\text{TDTS}} \text{ appears before } I_{\text{TDI}}. \end{cases}$$

Evaluating the Eyring prefactor $k_B T / h = 6.212 \times 10^{12}\text{ s}^{-1}$ at $298.15\text{ K}$ shows how steeply catalytic activity depends on $\delta E$: lowering $\delta E$ by just $10\text{ kJ/mol}$ (from $95$ to $85\text{ kJ/mol}$) raises $\text{TOF}$ by $\exp(10 / 2.47896) = 56.5$-fold (from $0.51\text{ h}^{-1}$ to $28.7\text{ h}^{-1}$), while raising temperature to $353.15\text{ K}$ elevates $\text{TOF}$ at $\delta E = 95\text{ kJ/mol}$ from $0.51\text{ h}^{-1}$ to $235\text{ h}^{-1}$. Notice also the **ligand electronic/steric Sabatier trade-off**: electron-rich phosphines lower the oxidative addition barrier ($\rho > 0$ for $\text{Ar–X}$), whereas sterically bulky phosphines (large Tolman cone angle $\theta$) favor monoligated $12e^-$ $\text{Pd(0)}L$ dissociation and accelerate steric-relief reductive elimination—explaining why modern dialkylbiaryl ligands minimize $\delta E$ across the entire cycle rather than optimizing one step alone.

### 2.3 First-Order Catalyst Deactivation and Finite Cumulative $\text{TON}(t)$

Ideal turnover accounting ($\text{TON} = \text{TOF}_0 \cdot t$) assumes infinite catalyst lifetime. In realistic homogeneous cycles, active catalyst concentration $[\text{Pd}]_{\text{act}}(t)$ decays via irreversible aggregation (Pd-black formation) or ligand oxidation with an effective first-order deactivation rate constant $k_d$:

$$[\text{Pd}]_{\text{act}}(t) = [\text{Pd}]_0\, e^{-k_d t} \implies \text{TOF}_{\text{inst}}(t) = \text{TOF}_0\, e^{-k_d t}.$$

Integrating instantaneous turnover frequency over reaction duration $t$ yields the exact cumulative **Turnover Number** achieved by time $t$:

$$\text{TON}(t) = \int_0^t \text{TOF}_0\, e^{-k_d \tau}\, d\tau = \frac{\text{TOF}_0}{k_d}\left(1 - e^{-k_d t}\right), \qquad \text{TON}_{\max} = \lim_{t \to \infty} \text{TON}(t) = \frac{\text{TOF}_0}{k_d}.$$

For example, a synthetic Pd catalyst with $\text{TOF}_0 = 120.0\text{ h}^{-1}$ and $k_d = 0.250\text{ h}^{-1}$ has a hard ceiling $\text{TON}_{\max} = 480.0$; after $t = 6.00\text{ h}$ ($k_d t = 1.50$), it delivers $\text{TON}(6.00\text{ h}) = 480.0(1 - e^{-1.50}) = 372.9$ turnovers—nearly half the naive constant-rate prediction ($720$)—and lowering catalyst loading below $1/\text{TON}_{\max}$ guarantees incomplete conversion regardless of reaction time.

## 3. Elementary Organometallic Steps & Canonical Pd Cross-Coupling Cycles

Every homogeneous cross-coupling cycle composes elementary transformations with exact rules for $\Delta N_e$ and $\Delta\text{Ox}$:

| Elementary step | $\Delta N_e$ | $\Delta \text{Ox}$ | $\Delta$ Coordination number | Key mechanistic requirement |
| --- | --- | --- | --- | --- |
| **Oxidative addition** ($\text{M}^n + \text{R–X} \to \text{R–M}^{n+2}\text{–X}$) | $+2$ | $+2$ | $+2$ | Requires $\le 16\text{ e}^-$ metal and $\ge 2$ available oxidation states; $\text{Ar–I} > \text{Ar–Br} \gg \text{Ar–Cl}$ |
| **Transmetalation** ($\text{R–M–X} + \text{R}'\text{–M}' \to \text{R–M–R}' + \text{M}'\text{–X}$) | $0$ | $0$ | $0$ | Activated by base ($\text{OH}^-/\text{F}^-$ for Suzuki boronic acids) or soft Sn/Zn/Mg transfer |
| **Migratory insertion** ($\text{M–R} + \eta^2\text{-alkene} \to \text{M–C–C–R}$) | $-2$ | $0$ | $-1$ | Requires *cis* orientation of $\text{M–R}$ and bound alkene (*syn* addition) |
| **$\beta$-Hydride elimination** ($\text{M–C–C–H} \to \text{M–H} + \text{alkene}$) | $+2$ | $0$ | $+1$ | Requires *syn*-coplanar $\beta$-C–H and an empty coordination site ($\le 16\text{ e}^-$) |
| **Reductive elimination** ($\text{R–M}^{n+2}\text{–R}' \to \text{M}^n + \text{R–R}'$) | $-2$ | $-2$ | $-2$ | Forms $\text{C–C}$ or $\text{C–N}$ bond; requires *cis* coupling partners; favored by bulky ligands |

- **Suzuki–Miyaura Coupling ($\text{Ar–X} + \text{R}'\text{–B(OH)}_2 \to \text{Ar–R}'$):** $\text{Pd(0)}L_2$ ($14\text{ e}^-$) undergoes oxidative addition of $\text{Ar–X}$ to square-planar $\text{Pd(II)}$ ($16\text{ e}^-$). Exogenous base converts the neutral boronic acid into a nucleophilic four-coordinate boronate $[\text{R}'\text{B(OH)}_3]^-$ (or forms $\text{Ar–Pd–OH}$), enabling stereoretentive transmetalation to $[\text{Ar–Pd(II)(R}')L_2]$ ($16\text{ e}^-$), followed by reductive elimination to regenerate $\text{Pd(0)}L_2$.
- **Mizoroki–Heck Coupling ($\text{Ar–X} + \text{H}_2\text{C=CH–EWG} \to \text{Ar–CH=CH–EWG}$):** After oxidative addition, the alkene coordinates and undergoes *syn* migratory insertion, internal $\text{C–C}$ bond rotation, and *syn* $\beta$-hydride elimination to release the $(E)$-alkene and $\text{H–Pd(II)–X}$, which base reductively eliminates ($\text{HX}$) back to $\text{Pd(0)}$.
- **Buchwald–Hartwig Amination ($\text{Ar–X} + \text{HNR}_2 \to \text{Ar–NR}_2$):** Coordinates the amine to $\text{Ar–Pd(II)–X}$, deprotonates with alkoxide/carbonate base to form an amido complex $[\text{Ar–Pd(II)(NR}_2)L]$, and undergoes C–N reductive elimination accelerated by sterically demanding dialkylbiaryl phosphine ligands.

Idealized turnover accounting defines:

$$\text{TON} = \frac{n_{\text{product}}}{n_{\text{catalyst}}} = \frac{Y_{\text{frac}}}{x_{\text{cat}}}, \qquad \text{TOF} = \frac{\text{TON}}{t_{\text{reaction}}},$$

where $Y_{\text{frac}} = n_{\text{product}}/n_{\text{substrate},0}$ and $x_{\text{cat}} = n_{\text{catalyst}}/n_{\text{substrate},0}$ (e.g., $0.5\text{ mol\%} \implies x_{\text{cat}} = 0.005$).

## 4. Quantitative Scaling and Regime Comparison

The table below benchmarks Kozuch–Shaik energetic-span $\text{TOF}$ scaling alongside finite-lifetime catalyst deactivation ($\text{TOF}_0 = 120.0\text{ h}^{-1}, k_d = 0.250\text{ h}^{-1}, \text{TON}_{\max} = 480$):

| Catalytic kinetics / deactivation regime | Parameters | Idealized / constant-rate metric | Exact energetic-span or deactivation metric | Practical implication |
| --- | --- | ---: | ---: | --- |
| Fast room-$T$ cycle ($\delta E = 75\text{ kJ/mol}$) | $T = 298.15\text{ K}$ | — | $\text{TOF} = 1.62 \times 10^{3}\text{ h}^{-1}$ | Completes in minutes at $0.1\text{ mol\%}$ |
| Moderate room-$T$ cycle ($\delta E = 85\text{ kJ/mol}$) | $T = 298.15\text{ K}$ | — | $\text{TOF} = 28.7\text{ h}^{-1}$ | Overnight coupling at $0.5\text{ mol\%}$ |
| High-barrier cycle ($\delta E = 95\text{ kJ/mol}$) | $T = 298.15 \to 353.15\text{ K}$ | — | $\text{TOF} = 0.51 \to 235\text{ h}^{-1}$ | Heating required ($460\times$ gain) |
| Deactivating catalyst ($t = 1.0\text{ h}$) | $k_d t = 0.25$ | Naive $\text{TON} = 120.0$ | Exact $\text{TON} = 106.2$ ($22.1\%$ of max) | Early linear regime approximates $\text{TOF}_0 t$ |
| Deactivating catalyst ($t = 6.0\text{ h}$) | $k_d t = 1.50$ | Naive $\text{TON} = 720.0$ | Exact $\text{TON} = 372.9$ ($77.7\%$ of max) | Deactivation halves apparent average TOF |
| Deactivating catalyst ($t \to \infty$) | $k_d t \gg 1$ | Naive $\text{TON} \to \infty$ | Ceiling $\text{TON}_{\max} = 480.0$ | Hard loading floor $x_{\text{cat}} > 0.21\text{ mol\%}$ |

## 5. Worked Numerical Example

Evaluate synthetic cross-coupling model **SynthPd-10**:

1. **Electron Counting:** Consider the active Suzuki intermediate $[\text{Pd}(\text{P}^t\text{Bu}_3)(\text{Ph})(\text{Br})]$ (monoligated 3-coordinate T-shaped complex): $\text{Ph}^-$ and $\text{Br}^-$ are two X-type ligands ($-2$ total, so $\text{Pd(II)}$ is $d^8$), and $\text{P}^t\text{Bu}_3$ is one L-type ligand. Thus $N_e = 8 + 2(2 + 1) = 14\text{ e}^-$. Adding a second phosphine forms $16\text{ e}^-$ $[\text{Pd}(\text{P}^t\text{Bu}_3)_2(\text{Ph})(\text{Br})]$.
2. **Oxidative Addition Change:** Starting from $14\text{ e}^-$ $\text{Pd(0)}L_2$ ($d^{10} + 4 = 14\text{ e}^-$), oxidative addition of iodobenzene yields $16\text{ e}^-$ $[\text{Pd(II)}L_2(\text{Ph})(\text{I})]$ ($\Delta N_e = +2$, $\Delta \text{Ox} = +2$).
3. **TON and TOF Accounting:** Suppose $25.0\text{ mmol}$ of aryl bromide reacts with $0.20\text{ mol\%}$ $\text{Pd}$ catalyst ($n_{\text{cat}} = 0.0020 \times 25.0 = 0.050\text{ mmol}$) over $5.0\text{ h}$ to yield $22.5\text{ mmol}$ of biaryl ($90.0\%$ yield):
   $$\text{TON} = \frac{22.5}{0.050} = 450, \qquad \text{TOF} = \frac{450}{5.0\text{ h}} = 90.0\text{ h}^{-1} = 0.0250\text{ s}^{-1}.$$

## 6. Model Breakdown and Experimental Confounders

Idealized monolithic 14/16-electron cycles and single-exponential deactivation kinetics break down under four physical confounders:

- **Off-cycle resting states and precatalyst induction periods:** Adding $\text{Pd(OAc)}_2$ or $\text{Pd}_2(\text{dba})_3$ does not inject active $\text{Pd(0)}L$ instantaneously; reduction of $\text{Pd(II)} \to \text{Pd(0)}$ and ligand exchange create sigmoidal induction lags, while strongly binding ligands or halide dimers trap catalyst in dormant off-cycle resting states that deepen $I_{\text{TDI}}$ and inflate $\delta E$.
- **$\beta$-Hydride elimination side pathways in $sp^3$ coupling:** When alkyl coupling partners ($\text{R–CH}_2\text{CH}_2\text{–M}$) enter transmetalation, fast *syn* $\beta$-hydride elimination competes directly with sluggish $sp^3$–$sp^2$ reductive elimination, diverting substrate into isomerized alkene and hydrodehalogenated $\text{Ar–H}$ byproducts unless sterically encumbered bidentate ligands block the open coordination site.
- **Protodeboronation and homocoupling mass-balance sinks:** Electron-deficient heteroaryl boronic acids (e.g., 2-pyridylboronic acids) undergo base-promoted C–B hydrolysis (protodeboronation) faster than transmetalation, while adventitious $\text{O}_2$ oxidizes $\text{Pd(0)}$ to peroxo species that homocouple boronic acids into symmetric biaryls—explaining catalytic mass-balance deficits even at full aryl halide consumption.
- **Homogeneous vs. Pd-nanoparticle ("cocktail") catalysis:** At elevated temperatures or ultra-low loadings ($< 0.01\text{ mol\%}$), soluble molecular $\text{Pd}$ complexes can leach into catalytically active $\text{Pd}_n$ nanoclusters, breaking simple first-order catalyst-loading proportionality.

## 7. Assumptions and Scope Boundaries

Electron counting uses the formal ionic convention; neutral covalent counting yields identical total electron counts without isolating formal oxidation state. Ideal TON/TOF assume uniform catalyst speciation unless deactivation $k_d$ is explicitly parameterized. All parameters are synthetic models with zero pyrophoric ligand-handling or air-free Schlenk procedures.
