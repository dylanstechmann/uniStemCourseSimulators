# Carboxylic Acid Derivatives, Leaving-Group $\text{p}K_a$ Ladders & Transacylation Equilibria

**Module:** 8 (`organic-chemistry-2-8`) | **Scope:** Theoretical & synthetic acyl-transfer kinetics and equilibria (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [OpenStax 21.1](https://openstax.org/books/organic-chemistry/pages/21-1-naming-carboxylic-acid-derivatives).

## 1. Nucleophilic Acyl Substitution & Tetrahedral-Intermediate Partitioning

Carboxylic acid derivatives ($\text{R–C(=O)–Y}$) react with nucleophiles ($\text{Nu}^-$ or $\text{NuH}$) via a two-step **addition–elimination** sequence passing through an $sp^3$ **tetrahedral intermediate** $\text{R–C(O}^-\text{)(Nu)(Y)}$. Because both the incoming nucleophile $\text{Nu}$ and the resident group $\text{Y}$ can depart from the tetrahedral intermediate, the overall rate and thermodynamic feasibility are governed by two coupled factors: (i) ground-state resonance stabilization of the acyl derivative and (ii) the **leaving-group $\text{p}K_a$ ladder** determining tetrahedral collapse partitioning.

| Acyl derivative | Leaving group ($\text{HY}$) | Conjugate acid $\text{p}K_a(\text{HY})$ | Relative reactivity (basic acyl transfer) |
| --- | --- | --- | --- |
| Acyl chloride ($\text{RCOCl}$) | $\text{Cl}^-$ ($\text{HCl}$) | $-7$ | Highest |
| Acid anhydride ($\text{(RCO)}_2\text{O}$) | $\text{RCO}_2^-$ ($\text{RCO}_2\text{H}$) | $4.8$ | High |
| Thioester ($\text{RCOSR}'$) | $\text{R}'\text{S}^-$ ($\text{R}'\text{SH}$) | $10$ | Moderate–high |
| Ester ($\text{RCO}_2\text{R}'$) | $\text{R}'\text{O}^-$ ($\text{R}'\text{OH}$) | $16$ | Moderate |
| Amide ($\text{RCONR}'_2$) | $\text{R}'_2\text{N}^-$ ($\text{R}'_2\text{NH}$) | $38$ | Lowest |
| Carboxylate ($\text{RCO}_2^-$) | $\text{O}^{2-}$ (unprotonated) | $>40$ | Inert to anionic $\text{Nu}^-$ |

Notice why reactivity drops precipitously down the ladder:
1. **Leaving-Group Basicity:** In the tetrahedral intermediate, the better leaving group (weaker base, **lower $\text{p}K_a(\text{HY})$**) departs preferentially. Under a Brønsted linear free-energy model with leaving-group sensitivity $\beta_{\text{lg}}$ (typically $0.3\text{–}0.6$):
   $$\log_{10}\!\left(\frac{k_{\text{elim},Y}}{k_{\text{elim},Nu}}\right) = \beta_{\text{lg}}\left(\text{p}K_{a,\text{NuH}} - \text{p}K_{a,\text{YH}}\right).$$
   Thus, an alkoxide ($\text{p}K_a \approx 16$) attacking an acyl chloride ($\text{p}K_a(\text{HCl}) = -7$) faces $\Delta\text{p}K_a = 23$, making $\text{Cl}^-$ expulsion essentially irreversible; conversely, $\text{Cl}^-$ attacking an ester almost always re-expels $\text{Cl}^-$ back to reactants!
2. **Ground-State Resonance ($n_Y \to \pi^*_{C=O}$):** Nitrogen lone-pair donation into $\pi^*_{C=O}$ stabilizes planar amides by roughly $70\text{–}85\text{ kJ/mol}$ (creating a high $\text{C–N}$ rotational barrier and reduced carbonyl electrophilicity), whereas $\text{Cl}$ ($3p$–$2p$ mismatch) and $\text{SR}$ ($3p$–$2p$ mismatch) provide far weaker $\pi$-donation.

## 2. Thermodynamically Downhill vs. Uphill Transacylation & Activation

Converting a less reactive acyl derivative to a more reactive one—such as converting a carboxylic acid ($\text{p}K_a(\text{OH}^-) \approx 15.7$) directly into an amide with a neutral amine—cannot proceed by simple nucleophilic addition-elimination because deprotonation yields an unreactive carboxylate salt ($\text{RCO}_2^- + \text{R}'\text{NH}_3^+$) with $\Delta G^\circ > 0$ for unactivated dehydration. Synthetic peptide/amide coupling overcomes this barrier by converting the hydroxyl into a **good leaving group** ($\text{p}K_a \approx 4\text{–}7$, e.g., $O$-acylisourea or HOBt/HOAt active ester, or acyl chloride), rendering amine attack thermodynamically downhill.

In contrast, **Fischer esterification** ($\text{RCO}_2\text{H} + \text{R}'\text{OH} \rightleftharpoons \text{RCO}_2\text{R}' + \text{H}_2\text{O}$) is nearly thermoneutral ($\Delta G^\circ \approx -3\text{ to }+2\text{ kJ/mol}$, $K_{\text{eq}} \approx 1\text{–}4$):

$$K_{\text{eq}} = \frac{[\text{ester}][\text{H}_2\text{O}]}{[\text{acid}][\text{alcohol}]}.$$

When starting with initial acid concentration $C_A$, alcohol concentration $C_B$, and zero initial ester/water, solving the mass-action quadratic $(x^2)/((C_A - x)(C_B - x)) = K_{\text{eq}}$ determines the equilibrium conversion $x / C_A$:

$$(K_{\text{eq}} - 1)x^2 - K_{\text{eq}}(C_A + C_B)x + K_{\text{eq}}C_A C_B = 0.$$

Driving conversion above $90\%$ requires either large stoichiometric excess of alcohol ($C_B \gg C_A$) or continuous removal of $\text{H}_2\text{O}$, whereas **basic saponification** ($\text{RCO}_2\text{R}' + \text{OH}^- \to \text{RCO}_2^- + \text{R}'\text{OH}$) is irreversible because final carboxylate deprotonation ($\text{p}K_a \approx 4.8$ vs. alcohol $\text{p}K_a \approx 16$) releases $\Delta\text{p}K_a \approx 11$ units ($\approx 63\text{ kJ/mol}$).

## 3. Worked Numerical Example

Analyze synthetic acyl-transfer system **SynthAcyl-8** at $T = 298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **Tetrahedral Partitioning Ratio:** Suppose a phenoxide nucleophile ($\text{p}K_{a,\text{ArOH}} = 10.0$) adds to a trifluoroethyl ester ($\text{p}K_{a,\text{CF}_3\text{CH}_2\text{OH}} = 12.4$) vs. an ethyl ester ($\text{p}K_{a,\text{EtOH}} = 16.0$) with Brønsted sensitivity $\beta_{\text{lg}} = 0.50$. For the ethyl ester:
   $$\log_{10}\!\left(\frac{k_{\text{elim,EtO}}}{k_{\text{elim,ArO}}}\right) = 0.50(10.0 - 16.0) = -3.00 \implies \frac{k_{\text{fwd}}}{k_{\text{rev}}} = 10^{-3.00} = 1.00 \times 10^{-3}$$
   (meaning $99.9\%$ collapses back to starting ethyl ester!). For the trifluoroethyl ester, $\Delta\text{p}K_a = 10.0 - 12.4 = -2.4 \implies k_{\text{fwd}}/k_{\text{rev}} = 10^{-1.20} = 0.0631$.
2. **Fischer Esterification Equilibrium Conversion:** With $C_A = 1.00\text{ M}$ carboxylic acid, $C_B = 3.00\text{ M}$ alcohol, and $K_{\text{eq}} = 4.00$:
   $$3x^2 - 16.0x + 12.0 = 0 \implies x = \frac{16.0 - \sqrt{256.0 - 144.0}}{6} = \frac{16.0 - 10.5830}{6} = 0.9028\text{ M},$$
   corresponding to $90.3\%$ conversion of the limiting carboxylic acid.

## 4. Assumptions and Scope Boundaries

The leaving-group $\text{p}K_a$ ladder applies to uncatalyzed/anionic tetrahedral intermediates; general-acid or general-base catalysis can shift effective $\beta_{\text{lg}}$ and proton-transfer timing. Fischer esterification mass-action assumes constant activity coefficients across molar concentrations. All parameters are synthetic theoretical models without wet-lab coupling protocols.
