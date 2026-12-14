# Organometallics & Transition-Metal Cross-Coupling Catalysis

**Module:** 10 (`organic-chemistry-2-10`) | **Scope:** Theoretical & synthetic organometallic electron counting and catalytic cycles (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/), [MIT OCW 5.43](https://ocw.mit.edu/courses/5-43-advanced-organic-chemistry-spring-2007/pages/syllabus/), and [UCI Chem 51C](https://open.uci.edu/courses/chem_51c_organic_chemistry.html).

## 1. Tolman 16- and 18-Electron Counting & Formal Oxidation States

Transition-metal catalysis relies on shuttling a metal center cleanly between coordinatively saturated **18-electron** (octahedral/trigonal-bipyramidal/tetrahedral closed-shell) and coordinatively unsaturated **16-electron** (square-planar $d^8$, e.g., $\text{Pd(II)}, \text{Rh(I)}, \text{Pt(II)}$) intermediates capable of binding substrates. Under the **ionic (donor-pair) electron-counting formalism**:

1. Assign anionic **X-type** ligands ($\text{Cl}^-, \text{Br}^-, \text{I}^-, \text{R}^-, \text{Ar}^-, \text{H}^-, \text{OR}^-$) a formal $-1$ charge and count each as a **$2e^-$ donor**.
2. Assign neutral **L-type** ligands ($\text{PR}_3, \text{CO}, \text{NHC}, \text{alkene}\ \eta^2, \text{solv}$) a $0$ charge and count each as a **$2e^-$ donor** (polyhapto $\eta^5\text{-Cp}^-$ is a $6e^-$ LX$_2$ anionic donor).
3. Deduce the metal formal oxidation state $m$ from overall complex charge $q = m - n_X$, find its remaining $d$-electron count $d = \text{Group} - m$ (e.g., $\text{Pd}$ is Group $10$: $\text{Pd}(0)$ is $d^{10}$, $\text{Pd(II)}$ is $d^8$), and sum:
   $$N_e = d + 2(n_X + n_L).$$

For example, the classic cross-coupling intermediate $[\text{Pd}(\text{PPh}_3)_2(\text{Ar})(\text{Br})]$ has two X-type ligands ($\text{Ar}^-, \text{Br}^-$) and two L-type ligands ($\text{PPh}_3$), zero net charge, so $\text{Pd}$ is $\text{Pd(II)}$ ($d^8$) and $N_e = 8 + 2(2 + 2) = 16\text{ e}^-$ (square-planar $d^8$).

## 2. Elementary Organometallic Catalytic Steps

Every homogeneous cross-coupling cycle composes four elementary transformations with exact rules for $\Delta N_e$ and $\Delta \text{Ox}$:

| Elementary step | $\Delta N_e$ | $\Delta \text{Ox}$ | $\Delta$ Coordination number | Key mechanistic requirement |
| --- | --- | --- | --- | --- |
| **Oxidative addition** ($\text{M}^n + \text{R–X} \to \text{R–M}^{n+2}\text{–X}$) | $+2$ | $+2$ | $+2$ | Requires $\le 16\text{ e}^-$ metal and $\ge 2$ available oxidation states; $\text{Ar–I} > \text{Ar–Br} \gg \text{Ar–Cl}$ |
| **Transmetalation** ($\text{R–M–X} + \text{R}'\text{–M}' \to \text{R–M–R}' + \text{M}'\text{–X}$) | $0$ | $0$ | $0$ | Activated by base ($\text{OH}^-/\text{F}^-$ for Suzuki boronic acids) or soft Sn/Zn/Mg transfer |
| **Migratory insertion** ($\text{M–R} + \eta^2\text{-alkene} \to \text{M–C–C–R}$) | $-2$ | $0$ | $-1$ | Requires *cis* orientation of $\text{M–R}$ and bound alkene (*syn* addition) |
| **$\beta$-Hydride elimination** ($\text{M–C–C–H} \to \text{M–H} + \text{alkene}$) | $+2$ | $0$ | $+1$ | Requires *syn*-coplanar $\beta$-C–H and an empty coordination site ($\le 16\text{ e}^-$) |
| **Reductive elimination** ($\text{R–M}^{n+2}\text{–R}' \to \text{M}^n + \text{R–R}'$) | $-2$ | $-2$ | $-2$ | Forms $\text{C–C}$ or $\text{C–N}$ bond; requires *cis* coupling partners; favored by bulky ligands |

## 3. Canonical Pd-Catalyzed Cycles & Turnover Accounting

- **Suzuki–Miyaura Coupling ($\text{Ar–X} + \text{R}'\text{–B(OH)}_2 \to \text{Ar–R}'$):** $\text{Pd(0)}L_2$ ($14\text{ e}^-$) undergoes oxidative addition of $\text{Ar–X}$ to square-planar $\text{Pd(II)}$ ($16\text{ e}^-$). Exogenous base converts the neutral boronic acid into a nucleophilic four-coordinate boronate $[\text{R}'\text{B(OH)}_3]^-$ (or forms $\text{Ar–Pd–OH}$), enabling stereoretentive transmetalation to $[\text{Ar–Pd(II)(R}')L_2]$ ($16\text{ e}^-$), followed by reductive elimination to regenerate $\text{Pd(0)}L_2$.
- **Mizoroki–Heck Coupling ($\text{Ar–X} + \text{H}_2\text{C=CH–EWG} \to \text{Ar–CH=CH–EWG}$):** After oxidative addition, the alkene coordinates and undergoes *syn* migratory insertion, internal $\text{C–C}$ bond rotation, and *syn* $\beta$-hydride elimination to release the $(E)$-alkene and $\text{H–Pd(II)–X}$, which base reductively eliminates ($\text{HX}$) back to $\text{Pd(0)}$.
- **Buchwald–Hartwig Amination ($\text{Ar–X} + \text{HNR}_2 \to \text{Ar–NR}_2$):** Coordinates the amine to $\text{Ar–Pd(II)–X}$, deprotonates with alkoxide/carbonate base to form an amido complex $[\text{Ar–Pd(II)(NR}_2)L]$, and undergoes C–N reductive elimination accelerated by sterically demanding dialkylbiaryl phosphine ligands.

Quantitative catalyst efficiency is measured by **Turnover Number (TON)** and **Turnover Frequency (TOF)**:

$$\text{TON} = \frac{n_{\text{product}}}{n_{\text{catalyst}}} = \frac{Y_{\text{frac}}}{x_{\text{cat}}}, \qquad \text{TOF} = \frac{\text{TON}}{t_{\text{reaction}}},$$

where $Y_{\text{frac}} = n_{\text{product}}/n_{\text{substrate},0}$ is fractional conversion/yield and $x_{\text{cat}} = n_{\text{catalyst}}/n_{\text{substrate},0}$ is catalyst mole fraction (e.g., $0.5\text{ mol\%} \implies x_{\text{cat}} = 0.005$).

## 4. Worked Numerical Example

Evaluate synthetic cross-coupling model **SynthPd-10**:

1. **Electron Counting:** Consider the active Suzuki precatalyst intermediate $[\text{Pd}(\text{P}^t\text{Bu}_3)(\text{Ph})(\text{Br})]$ (monoligated 3-coordinate T-shaped complex): $\text{Ph}^-$ and $\text{Br}^-$ are two X-type ligands ($-2$ total, so $\text{Pd(II)}$ is $d^8$), and $\text{P}^t\text{Bu}_3$ is one L-type ligand. Thus $N_e = 8 + 2(2 + 1) = 14\text{ e}^-$. Adding a second phosphine forms $16\text{ e}^-$ $[\text{Pd}(\text{P}^t\text{Bu}_3)_2(\text{Ph})(\text{Br})]$.
2. **Oxidative Addition Change:** Starting from $14\text{ e}^-$ $\text{Pd(0)}L_2$ ($d^{10} + 4 = 14\text{ e}^-$), oxidative addition of iodobenzene yields $16\text{ e}^-$ $[\text{Pd(II)}L_2(\text{Ph})(\text{I})]$ ($\Delta N_e = +2$, $\Delta \text{Ox} = +2$).
3. **TON and TOF Accounting:** Suppose $25.0\text{ mmol}$ of aryl bromide reacts with $0.20\text{ mol\%}$ $\text{Pd}$ catalyst ($n_{\text{cat}} = 0.0020 \times 25.0 = 0.050\text{ mmol}$) over $5.0\text{ h}$ to yield $22.5\text{ mmol}$ of biaryl ($90.0\%$ yield):
   $$\text{TON} = \frac{22.5}{0.050} = 450, \qquad \text{TOF} = \frac{450}{5.0\text{ h}} = 90.0\text{ h}^{-1} = 0.0250\text{ s}^{-1}.$$

## 5. Assumptions and Scope Boundaries

Electron counting uses the formal ionic convention; neutral covalent-counting gives identical total electron counts but does not isolate formal oxidation state. TON and TOF assume uniform catalyst activity without ligand leaching, Pd-black aggregation, or off-cycle deactivation. All parameters are synthetic models with zero pyrophoric ligand-handling or air-free Schlenk procedures.
