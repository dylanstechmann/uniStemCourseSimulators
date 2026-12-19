# Retrosynthetic Disconnection Logic: Synthons, Umpolung & Convergent Scaling

**Module:** 13 (`organic-chemistry-2-13`) | **Scope:** Theoretical & synthetic route architecture and yield scaling (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/calendar/) and [MIT OCW 5.43](https://ocw.mit.edu/courses/5-43-advanced-organic-chemistry-spring-2007/pages/syllabus/).

## 1. Transforms ($\Rightarrow$), Synthons & Polarity Matching

**Retrosynthetic analysis** works backward from a target molecule ($\text{TM}$) to simpler commercially available starting materials via imaginary bond cleavages called **disconnections** (denoted by the double-shafted arrow $\Rightarrow$). Each disconnection corresponds in the forward direction to a reliable bond-forming reaction (**transform**), splitting the target into idealized charged fragments called **synthons**, which are then mapped onto real nucleophilic or electrophilic **synthetic equivalents**:

- A $\text{C–C}$ bond next to a hydroxyl ($\text{R–CH(OH)–R}'$) disconnects into an acyl/carbonyl electrophile synthon ($a^1$, $\text{R–CH=O}$) and a carbanion nucleophile synthon ($d^1$/$d^0$, $\text{R}'^-$), realized by Grignard addition ($\text{R}'\text{MgBr}$).
- A **functional group interconversion ($\text{FGI}$)** changes oxidation state or heteroatom identity (e.g., $\text{–CH}_2\text{OH} \Rightarrow \text{–CO}_2\text{Me}$) to enable an otherwise blocked disconnection.

Carbonyl oxygen imposes an alternating **donor ($d$)/acceptor ($a$)** polarity along a carbon chain:
- $C_1$ (carbonyl carbon) is naturally electrophilic (**$a^1$**).
- $C_2$ ($\alpha$-carbon, enolate) is naturally nucleophilic (**$d^2$**).
- $C_3$ ($\beta$-carbon of an $\alpha,\beta$-unsaturated carbonyl) is naturally electrophilic (**$a^3$**).

Combining natural polarities produces **consonant** difunctional targets: **1,3-difunctional** motifs (e.g., aldol $\beta$-hydroxyketones via $d^2 + a^1$; Claisen $\beta$-ketoesters) and **1,5-difunctional** motifs (e.g., Michael 1,5-diketones via $d^2 + a^3$).

## 2. Dissonant Patterns & Umpolung (Polarity Inversion)

By contrast, **1,2-difunctional** (e.g., $\alpha$-hydroxyketones, 1,2-diols) and **1,4-difunctional** (e.g., 1,4-diketones) targets exhibit **dissonant** polarity: joining two natural $a^1$ carbonyl carbons directly requires inverting one of them into an acyl anion synthon (**$d^1$**). This strategy is **umpolung** (polarity reversal):

1. **1,3-Dithiane Acyl Anion Equivalent (Corey–Seebach):** Converting an aldehyde $\text{RCHO}$ into a cyclic 1,3-dithiane lowers the $C_1$ $\text{C–H}$ $\text{p}K_a$ to $\sim 31$ (stabilized by two sulfur $3d/\sigma^*$ hyperconjugative acceptors), enabling deprotonation with alkyllithium to give a nucleophilic $d^1$ synthon that attacks alkyl halides ($a^0$), aldehydes ($a^1$), or epoxides ($a^2$), followed by dethioacetalization back to the ketone.
2. **Cyanide / NHC-Catalyzed Benzoin & Stetter Umpolung:** Cyanide ($\text{CN}^-$) or $N$-heterocyclic carbenes ($\text{NHC}$) add reversibly to an aldehyde to form the **Breslow intermediate** (an enaminol $d^1$ nucleophile) that attacks a second aldehyde (benzoin, 1,2-hydroxyketone) or a Michael acceptor (Stetter, 1,4-diketone).
3. **Three-Membered Ring Umpolung (Epoxides as $a^2$):** Opening an epoxide with an enolate ($d^2$) directly assembles a **1,4-difunctional** $\gamma$-hydroxyketone without multi-step functional group shuffling!

## 3. Quantitative Scaling: Linear vs. Convergent Synthesis

Route topology dictates material efficiency exponentially. Consider synthesizing a target requiring $N$ bond-forming steps, each proceeding at uniform fractional yield $y \in (0, 1)$:

- **Linear Route ($N$ sequential steps on a single backbone):**
  The **Longest Linear Sequence (LLS)** equals $N$, so overall yield from the initial starting material is:
  $$Y_{\text{lin}} = y^{N}, \qquad \text{Amplification factor } M_{\text{lin}} = y^{-N}.$$
- **Symmetric Convergent Route (two independent $k$-step branches coupled in $1$ final step, total $N = 2k + 1$ steps):**
  Each branch has length $k$, and the final convergent coupling combines both advanced fragments, giving $\text{LLS} = k + 1$:
  $$Y_{\text{conv,LLS}} = y^{k + 1}, \qquad \text{Yield gain ratio} = \frac{Y_{\text{conv,LLS}}}{Y_{\text{lin}}} = y^{k + 1 - N} = y^{-k}.$$

Even for a modest 7-step synthesis ($N = 7$, $y = 0.80$ per step), a **linear** route yields $0.80^7 = 0.2097$ ($21.0\%$, requiring $4.77\text{ mol}$ of starting material per mole of target), whereas a **convergent** $3 + 3 + 1$ route ($\text{LLS} = 4$) achieves $0.80^4 = 0.4096$ ($41.0\%$, nearly double the LLS yield!), while cutting cumulative solvent and intermediate-handling load dramatically. Conversely, solving for the minimum uniform per-step yield $y_{\min}$ required to retain target overall yield $Y_{\text{target}}$ across an $L$-step LLS gives:

$$y_{\min} = Y_{\text{target}}^{1/L}.$$

## 4. Worked Numerical Example

Evaluate synthetic retrosynthetic route comparison **SynthRetro-13**:

1. **Linear vs. Convergent Scaling:** Suppose a target requires $N = 9$ total transformations, each with uniform yield $y = 0.82$.
   - **9-step linear route:** $Y_{\text{lin}} = 0.82^9 = 0.1676$ ($16.8\%$), requiring $1 / 0.1676 = 5.966\text{ mol}$ of initial starting material per mole of target.
   - **Symmetric convergent route ($4 + 4 + 1$, $\text{LLS} = 5$):** $Y_{\text{conv,LLS}} = 0.82^5 = 0.3707$ ($37.1\%$), improving LLS yield by a factor of $0.3707 / 0.1676 = 2.212$ ($+121\%$).
2. **Minimum Step-Yield Target:** To achieve $Y_{\text{LLS}} \ge 0.500$ over an $\text{LLS} = 6$ sequence, every step must average at least:
   $$y_{\min} = 0.500^{1/6} = 0.8909\ (89.1\%\text{ per step}).$$
3. **Dissonant Disconnection Choice:** Disconnecting a 1,4-diketone at the $C_2\text{–}C_3$ bond pairs a natural $d^2$ enolate with a dissonant $a^2$ $\alpha$-halo ketone; disconnecting at $C_1\text{–}C_2$ pairs a Stetter $d^1$ acyl-anion equivalent with an $a^3$ enone.

## 5. Assumptions and Scope Boundaries

Convergent vs. linear scaling assumes uniform molar stoichiometry ($1:1$ fragment coupling without requiring large excesses of one branch) and comparable step yields between linear and convergent couplings. All disconnections and route trees are theoretical synthetic planning models without laboratory procedures.
