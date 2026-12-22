# Prokaryotic regulatory circuits: negative and positive control

An operon links regulatory DNA and coding regions so that a cell can coordinate expression with its environment. The *lac* system illustrates two distinct inputs to transcription: a repressor provides negative control, while CAP–cAMP provides positive activation. Reading the system as a small circuit lets us predict expression for a set of conditions and then design a comparison that distinguishes an operator mutation from a change in a diffusible regulator. The examples are synthetic and conceptual, not laboratory instructions.

## The lac operon integrates two signals

When lactose is absent, the LacI repressor binds the *lac* operator ($O$) and reduces transcription from the *lac* promoter. When lactose is available, its isomer allolactose binds LacI and lowers LacI's affinity for the operator. This is **negative inducible control**: an inhibitor of transcription is relieved by the inducer. Repression is strong rather than perfectly absolute, so predictions should distinguish basal from high expression.

Glucose provides a second, independent input. Low glucose raises intracellular cAMP, which binds CAP so the CAP–cAMP complex binds near the promoter and stimulates RNA polymerase recruitment. High glucose lowers cAMP and removes this positive activation. Treating LacI occupancy and CAP–cAMP activation as multiplicative thermodynamic regulation factors (with free active repressor concentration $R_{\text{free}}$, repressor–operator dissociation constant $K_R$, active CAP–cAMP concentration $A$, activator dissociation constant $K_A$, and activation fold factor $\omega > 1$) gives a quantitative circuit model for relative transcription rate $v$:

$$
v = v_0 \cdot \underbrace{\frac{1}{1 + R_{\text{free}} / K_R}}_{\text{negative control (LacI)}} \cdot \underbrace{\frac{1 + \omega\,(A / K_A)}{1 + A / K_A}}_{\text{positive control (CAP--cAMP)}}.
$$

Thus high output ($v \approx \omega v_0$) requires **both** $R_{\text{free}} \ll K_R$ (lactose present, relieving repression) **and** $A \gg K_A$ (low glucose, supplying positive activation). When lactose is present with high glucose ($R_{\text{free}} \ll K_R$, $A \ll K_A$), output remains near the unactivated basal-to-moderate level $v \approx v_0 \ll \omega v_0$. For wild-type regulatory DNA, the four-state logic table is:

| Lactose | Glucose | LacI at operator | CAP activation | Expected lac expression |
|---|---|---|---|---|
| absent | high | bound ($R_{\text{free}} \gg K_R$) | low ($A \ll K_A$) | very low |
| absent | low | bound ($R_{\text{free}} \gg K_R$) | high ($A \gg K_A$) | very low |
| present | high | mostly unbound ($R_{\text{free}} \ll K_R$) | low ($A \ll K_A$) | basal to moderate |
| present | low | mostly unbound ($R_{\text{free}} \ll K_R$) | high ($A \gg K_A$) | high |

The two-control model explains why adding lactose does not by itself produce maximal expression. The repressor and activator act at different regulatory sites, and relieving negative control cannot substitute for positive activation.

## Regulatory mutations act in distinct ways

Mutations in *trans*-acting regulators versus *cis*-acting DNA sites enter the circuit equation differently:

$$
\begin{aligned}
\text{\textit{lacI}}^- \text{ (loss of repressor):}\quad & R_{\text{free}} = 0 \implies v = v_0 \cdot \frac{1 + \omega\,(A / K_A)}{1 + A / K_A}\quad (\text{rescued in \textit{trans} by }\text{\textit{lacI}}^+), \\
\text{\textit{lacO}}^c \text{ (constitutive operator):}\quad & K_R \to \infty \text{ on the linked DNA only}\quad (\text{dominant in \textit{cis}, not rescued by }\text{\textit{lacI}}^+), \\
\text{\textit{lacI}}^s \text{ (superrepressor):}\quad & R_{\text{free}} \gg K_R \text{ regardless of lactose}\quad (\text{dominant in \textit{trans}}).
\end{aligned}
$$

A loss-of-function mutation in `lacI` removes or weakens the repressor. It eliminates lactose dependence, but it does not supply CAP activation: with high glucose ($A \ll K_A$), a `lacI−` cell therefore remains below the high-expression state. By contrast, a constitutive operator allele (`lacOᶜ`) alters a DNA binding site and affects transcription of the linked structural genes in **cis**; in a partial diploid (`lacI⁺ lacOᶜ lacZ⁺ / lacI⁺ lacO⁺ lacZ⁻`), supplying wild-type `lacI⁺` on a separate DNA molecule represses the `lacO⁺` copy but does not repair the mutated `lacOᶜ` site. A superrepressor allele (`lacIˢ`) that cannot bind allolactose has the opposite logic: it keeps both operators repressed even when lactose is present. These predictions assume the promoter and structural genes are functional.

Not all prokaryotic control is inducible. In the *trp* operon, tryptophan acts as a **corepressor**: binding tryptophan converts inactive apo-TrpR into active holo-repressor $R_{\text{active}}(T) = R_{\text{tot}}\,\frac{T / K_T}{1 + T / K_T}$, which binds the *trp* operator and reduces biosynthetic transcription:

$$
v_{\text{trp}}(T) = \frac{v_{\max}}{1 + R_{\text{active}}(T) / K_O}.
$$

This is **negative repressible control**. The contrast is clear: lactose relieves a repressor when a catabolic substrate is available ($d v_{\text{lac}}/dL > 0$), whereas tryptophan activates a repressor when an anabolic end product is abundant ($d v_{\text{trp}}/dT < 0$). Additional mechanisms such as transcriptional attenuation add layers to some operons, but are outside this short unit.

## Turn the circuit into a controlled test

To test whether a mutation alters lactose response, compare matched wild-type and candidate-mutant regulatory genotypes across a $2 \times 2$ factorial design: lactose absent ($L = 0$) or present ($L = 1$), crossed with high glucose ($G = \text{high}$) or low glucose ($G = \text{low}$). Denoting normalized promoter-reporter output by $Y(L, G)$, two orthogonal fold-change contrasts separate repressor control from CAP activation:

$$
\mathrm{FC}_{\text{lac}} = \frac{Y(1, G_{\text{low}})}{Y(0, G_{\text{low}})}, \qquad \mathrm{FC}_{\text{CAP}} = \frac{Y(1, G_{\text{low}})}{Y(1, G_{\text{high}})}.
$$

Use the same promoter-linked reporter and cell background across all four conditions. A promoterless reporter measures background signal; a constitutive reporter or justified cell-density normalization controls for global growth or measurement-scale shifts; and a known responsive construct serves as a positive control. Verify the genotype and operator sequence directly, because a reporter shift alone does not identify which regulatory element changed.

The contrasts separate competing hypotheses cleanly:

- Wild type exhibits both $\mathrm{FC}_{\text{lac}} \gg 1$ and $\mathrm{FC}_{\text{CAP}} \gg 1$.
- A `lacI−` mutant collapses lactose inducibility ($\mathrm{FC}_{\text{lac}} \approx 1$) while retaining glucose sensitivity through CAP ($\mathrm{FC}_{\text{CAP}} \gg 1$), and providing `lacI⁺` in *trans* restores $\mathrm{FC}_{\text{lac}} \gg 1$.
- A `lacOᶜ` reporter collapses $\mathrm{FC}_{\text{lac}} \approx 1$ only on the DNA molecule carrying the operator mutation; adding functional `lacI⁺` in *trans* fails to restore repression.
- If every reporter—including the constitutive control—shifts together across conditions, altered cell growth or global expression may explain the result. Even a clean reporter response establishes regulation of that construct in the tested context, not the entire native chromosome or a phenotype in every environment.

## Worked example

For wild-type cells with lactose present and low glucose, allolactose reduces LacI binding ($R_{\text{free}} \ll K_R$) while high cAMP activates CAP ($A \gg K_A$), so *lac* expression reaches its high state ($v \approx \omega v_0$). With lactose present and high glucose, LacI is still mostly released, yet CAP activation is weak ($A \ll K_A$), so expression stays at the basal-to-moderate level ($v \approx v_0$). A `lacI−` mutant under high glucose likewise stays near $v_0$ and does not reach the high-output state merely because repression is absent. A $2 \times 2$ lactose/glucose comparison paired with an operator-mutant construct, a `lacI⁺` *trans* test, and a matched constitutive control tests those predictions without conflating the two signals.

## Common reasoning errors

- Saying lactose activates *lac* transcription by itself, without accounting for glucose and CAP.
- Calling the *lac* repressor a positive regulator because its binding state changes after lactose is added.
- Expecting a *trans*-acting repressor on a plasmid to repair a mutated operator in *cis*.
- Treating a constitutive `lacI` mutant as insensitive to every environmental control (forgetting CAP–cAMP glucose control).
- Inferring native chromosome behavior from one reporter construct without checking copy number, context and normalization.

## Limits of this lesson

The circuit is a simplified teaching model with synthetic examples. It does not develop transcriptional attenuation, sigma-factor networks, phage switch circuits, or genome-wide bacterial regulation. The course is partial, unreviewed and formative-only; no prediction here is evidence about a real organism.
