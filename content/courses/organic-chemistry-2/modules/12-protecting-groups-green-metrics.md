# Protecting-Group Orthogonality, Chemoselective FGI & Quantitative Synthesis Metrics

**Module:** 12 (`organic-chemistry-2-12`) | **Scope:** Theoretical & synthetic protecting-group logic and mass-efficiency accounting (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [UCI Chem 51C](https://open.uci.edu/courses/chem_51c_organic_chemistry.html).

## 1. Protecting-Group Orthogonality Matrices

In multifunctional organic synthesis, two functional groups may share overlapping nucleophilic or electrophilic reactivity (for instance, an alcohol $-\text{OH}$ quenching a Grignard reagent intended for a ketone, or an amine competing during an ester coupling). When chemoselective reagents cannot differentiate two groups directly, a **protecting group (PG)** temporarily masks one group, survives all intervening transformations, and cleaves selectively without disturbing other protecting groups or product bonds.

Two protecting groups are **orthogonal** when each can be installed and removed using a distinct chemical trigger (acid, base, fluoride, hydrogenolysis, or oxidation/reduction) that leaves the other untouched:

| Functional group | Protecting group | Stable toward | Selective cleavage trigger |
| --- | --- | --- | --- |
| Alcohol ($\text{–OH}$) | **TBS** (*tert*-butyldimethylsilyl ether) | Strong bases, organometallics, hydrides, mild oxidants | Fluoride ($\text{Bu}_4\text{NF}$ / $\text{HF}\cdot\text{py}$) or strong acid |
| Alcohol ($\text{–OH}$) | **Bn** (benzyl ether) | Strong acids, strong bases, hydrides, fluoride | Catalytic hydrogenolysis ($\text{H}_2/\text{Pd}$) or oxidative $\text{DDQ}$ (for PMB) |
| Aldehyde/Ketone | **1,3-Dioxolane** (cyclic acetal) | Strong bases, $\text{LiAlH}_4$, Grignards, Wittig ylides | Aqueous Brønsted acid ($\text{H}_3\text{O}^+$) |
| Amine ($\text{–NH}_2$) | **Boc** (*tert*-butyloxycarbonyl carbamate) | Bases, catalytic hydrogenolysis, nucleophiles | Strong anhydrous acid (e.g., $\text{TFA}$) |
| Amine ($\text{–NH}_2$) | **Fmoc** (fluorenylmethyloxycarbonyl) | Strong acids (orthogonal to Boc), mild oxidants | Mild secondary amine base (piperidine, $E1\text{cB}$) |
| Amine ($\text{–NH}_2$) | **Cbz** (benzyloxycarbonyl) | Acid (mild), base, nucleophiles | Hydrogenolysis ($\text{H}_2/\text{Pd}$) |

Consider a tri-functional target bearing a ketone, a secondary alcohol, and a primary amine. Masking the ketone as a **cyclic acetal** (acid-labile), the alcohol as a **TBS ether** (fluoride-labile), and the amine as an **Fmoc carbamate** (base-labile) creates a three-way orthogonal set: each mask can be removed in any desired order. By contrast, pairing an acid-labile THP ether with an acid-labile Boc carbamate lacks clean orthogonality because acidic cleavage removes both simultaneously.

## 2. First-Principles Derivation: RME–AE Factorization, Exact Multistep PMI Propagation & Protecting-Group Break-Even

### 2.1 Exact Algebraic Decomposition Linking $\text{AE}$, Yield, Stoichiometric Excess & $\text{RME}$

Start from the four core single-step green-chemistry mass metrics:

$$Y_{\text{overall}} = \prod_{i=1}^{N} y_i, \qquad \text{AE} = \frac{MW_{\text{target}}}{\sum_{j} \nu_j MW_j}, \qquad \text{RME} = \frac{m_{\text{product}}}{\sum_{j} m_{\text{reactant},j}}, \qquad \text{PMI} = \frac{m_{\text{total inputs}}}{m_{\text{product}}} = E\text{-factor} + 1.$$

How do $\text{AE}$ (pure stoichiometry) and $\text{RME}$ (actual isolated mass efficiency) connect algebraically? For a reaction with limiting reagent mass $m_1 = n_1 MW_1$, actual molar yield $y = n_{\text{prod}} / n_1$, and total actual reactant mass $\sum_j m_j = n_1 \sum_j \alpha_j \nu_j MW_j$ (where $\alpha_j \ge 1$ is the molar excess factor of reactant $j$), define the **Stoichiometric Factor ($\text{SF}$)** as the ratio of actual reactant mass charged to the exact stoichiometric mass required:

$$\text{SF} \equiv \frac{\sum_{j} m_{\text{reactant},j}}{n_1 \sum_{j} \nu_j MW_j} \ge 1.$$

Substituting $m_{\text{product}} = y\, n_1 MW_{\text{target}}$ directly into the definition of $\text{RME}$ yields an exact multiplicative factorization:

$$\text{RME} = \frac{y\, n_1 MW_{\text{target}}}{\text{SF} \cdot n_1 \sum_{j} \nu_j MW_j} = \frac{\text{AE} \cdot y}{\text{SF}}.$$

This identity reveals why $\text{AE}$ is strictly an upper bound on $\text{RME}$: if a reaction has $\text{AE} = 65.0\%$, molar yield $y = 0.85$, and a $30\%$ excess-reagent charge ($\text{SF} = 1.30$), then $\text{RME} = 65.0\% \times 0.85 / 1.30 = 42.5\%$. Moreover, adding solvent and workup mass $m_{\text{aux}}$ connects $\text{PMI}$ directly to $\text{RME}$:

$$\text{PMI} = \frac{1}{\text{RME}} + \frac{m_{\text{aux}}}{m_{\text{product}}}.$$

Even if $\text{RME}$ approaches $100\%$ ($1/\text{RME} = 1.0$), typical organic solvent and purification ratios ($m_{\text{aux}} / m_{\text{product}} \approx 15\text{–}30$) dominate total route waste completely.

### 2.2 Exact Multistep Linear PMI Propagation (No Double-Counting Intermediates!)

A pervasive error in synthesis accounting is simply adding single-step PMIs ($\text{PMI}_1 + \text{PMI}_2 + \dots + \text{PMI}_N$) across a multistep route. That shortcut commits **two simultaneous mass-balance errors**: it double-counts every isolated intermediate $I_i$ (which appears both as product of Step $i$ and as reactant input of Step $i+1$), AND it ignores the exponential amplification of upstream waste caused by downstream yield losses!

Derive the exact cumulative route $\text{PMI}_{\text{route}}$ for a linear $N$-step sequence $A \xrightarrow{1} I_1 \xrightarrow{2} I_2 \cdots \xrightarrow{N} P$ producing final mass $m_N$ of target $P$. In Step $i$, producing intermediate mass $m_i$ consumes upstream intermediate mass $m_{i-1}$ (for $i \ge 2$) plus fresh external inputs $m_{\text{fresh},i}$ (reagents, catalysts, solvents, workup media). By definition, Step $i$'s standalone PMI is $\text{PMI}_i = (m_{i-1} + m_{\text{fresh},i})/m_i$ (with $m_0 = 0$ so Step 1's inputs are entirely fresh: $m_{\text{fresh},1} = \text{PMI}_1 m_1$). Therefore, the fresh external mass added in Step $i$ is:

$$m_{\text{fresh},1} = \text{PMI}_1\, m_1, \qquad m_{\text{fresh},i} = \text{PMI}_i\, m_i - m_{i-1} = \left(\text{PMI}_i - \frac{m_{i-1}}{m_i}\right) m_i \qquad (i \ge 2).$$

Summing strictly **fresh external inputs** across all $N$ steps and dividing by final product mass $m_N$ yields the exact recursive multistep PMI law:

$$\text{PMI}_{\text{route}} = \frac{1}{m_N}\sum_{i=1}^{N} m_{\text{fresh},i} = \text{PMI}_1\frac{m_1}{m_N} + \sum_{i=2}^{N}\left(\text{PMI}_i - \frac{m_{i-1}}{m_i}\right)\frac{m_i}{m_N}.$$

For a two-step sequence $A \xrightarrow{1} B \xrightarrow{2} C$ with $\text{PMI}_1 = 12.0$, standalone $\text{PMI}_2 = 18.75$, and Step 2 mass-consumption ratio $m_B / m_C = 1.25$ (meaning $1.00\text{ kg}$ of $B$ plus $14.0\text{ kg}$ fresh inputs yields $0.800\text{ kg}$ of $C$):

$$\text{PMI}_{\text{route}} = 12.0(1.25) + (18.75 - 1.25) = 15.0 + 17.5 = 32.5,$$

exceeding the naive sum $12.0 + 18.75 = 30.75$. Across longer routes with uniform molar yield $y = 0.80$ (and constant molecular weight, $m_{i-1}/m_i = 1/y = 1.25$) and modest per-step $\text{PMI}_{\text{step}} = 10.0$, the geometric downstream amplification factor $(1/y)^{N-i}$ drives $\text{PMI}_{\text{route}}$ to $52.9$ at $N = 4$, $102.3$ at $N = 6$, and $179.6$ at $N = 8$—more than double the naive additive estimate ($80$)!

### 2.3 Protecting-Group Yield and Mass-Efficiency Break-Even Condition

Every protecting-group loop inserts two non-skeleton steps (installation at yield $y_{\text{PG}}$ and cleavage at yield $y_{\text{dePG}}$) around a target transformation of yield $y_{\text{prot}}$, plus stoichiometric reagent waste that carries zero target atoms ($\text{AE}_{\text{PG+dePG}} = 0\%$ skeleton gain). Bypassing protection with a direct, chemoselective transformation of yield $y_{\text{direct}}$ outperforms the protected sequence in overall yield whenever:

$$y_{\text{direct}} > y_{\text{PG}}\cdot y_{\text{prot}}\cdot y_{\text{dePG}}.$$

For example, even if protection ($y_{\text{PG}} = 0.88$), protected coupling ($y_{\text{prot}} = 0.90$), and deprotection ($y_{\text{dePG}} = 0.88$) are all individually high-yielding, their combined yield is only $0.88 \times 0.90 \times 0.88 = 0.697$ ($69.7\%$). Any direct protecting-group-free chemoselective reaction achieving $> 70\%$ yield delivers **both** higher material yield **and** dramatically lower cumulative $\text{PMI}$ by eliminating two entire solvent/purification cycles.

## 3. Quantitative Scaling and Regime Comparison

The table below compares stoichiometric metrics ($\text{AE}$, $\text{RME}$) and exact multistep linear PMI amplification (at uniform $y = 0.80$ and standalone $\text{PMI}_{\text{step}} = 10.0$) across route lengths:

| Synthetic metric / route length | Step count / stoichiometry | Naive additive estimate | Exact mass-balance metric | Dominant waste or loss driver |
| --- | --- | ---: | ---: | --- |
| Diels–Alder cycloaddition | 1 step (addition) | — | $\text{AE} = 100.0\%$ | Zero stoichiometric byproduct |
| Wittig olefination ($\text{Ph}_3\text{P=O}$ loss) | 1 step (elimination) | — | $\text{AE} = 39.31\%$ | Heavy phosphine oxide byproduct ($278.3\text{ g/mol}$) |
| 2-Step linear ($y = 0.80$, $\text{PMI}_{\text{step}} = 10$) | $Y_{\text{overall}} = 0.640$ | $\sum\text{PMI}_i = 20.0$ | $\text{PMI}_{\text{route}} = 21.25$ | Step 1 amplified by $1.25\times$ |
| 4-Step linear ($y = 0.80$, $\text{PMI}_{\text{step}} = 10$) | $Y_{\text{overall}} = 0.410$ | $\sum\text{PMI}_i = 40.0$ | $\text{PMI}_{\text{route}} = 52.89$ | Early-step amplification ($1.95\times$) |
| 6-Step linear ($y = 0.80$, $\text{PMI}_{\text{step}} = 10$) | $Y_{\text{overall}} = 0.262$ | $\sum\text{PMI}_i = 60.0$ | $\text{PMI}_{\text{route}} = 102.33$ | Early-step amplification ($3.05\times$) |
| 8-Step linear ($y = 0.80$, $\text{PMI}_{\text{step}} = 10$) | $Y_{\text{overall}} = 0.168$ | $\sum\text{PMI}_i = 80.0$ | $\text{PMI}_{\text{route}} = 179.58$ | Early-step amplification ($4.77\times$) |

Notice the strategic synthesis rule that drops straight out of this table: **place protecting-group loops, low-yielding steps, and high-PMI steps as late as possible—or eliminate them entirely via chemoselective catalysis and convergent coupling**—because upstream waste multiplies by every subsequent yield loss.

## 4. Worked Numerical Example

Compare synthetic olefination and multistep route accounting **SynthMetric-12**:

1. **Atom Economy Contrast (Diels–Alder vs. Wittig):**
   - Synthetic Diels–Alder: diene ($MW = 68.12\text{ g/mol}$) + dienophile ($MW = 98.06\text{ g/mol}$) $\to$ bicyclic adduct ($MW = 166.18\text{ g/mol}$). Every atom is retained: $\text{AE} = (166.18 / 166.18) \times 100\% = 100.0\%$.
   - Synthetic Wittig olefination producing alkene ($MW = 180.25\text{ g/mol}$) alongside $\text{Ph}_3\text{P=O}$ ($MW = 278.28\text{ g/mol}$) from aldehyde ($MW = 106.12\text{ g/mol}$) + ylide ($MW = 352.41\text{ g/mol}$):
     $$\text{AE} = \frac{180.25}{106.12 + 352.41} \times 100\% = \frac{180.25}{458.53} \times 100\% = 39.31\%.$$
2. **RME and PMI Accounting:** Suppose a synthetic coupling consumes $1.20\text{ kg}$ of substrate + $1.80\text{ kg}$ of coupling partner + $22.0\text{ kg}$ of total solvent/workup media to isolate $1.25\text{ kg}$ of target product:
   $$\text{RME} = \frac{1.25}{1.20 + 1.80} \times 100\% = 41.67\%, \qquad \text{PMI} = \frac{1.20 + 1.80 + 22.0}{1.25} = \frac{25.0}{1.25} = 20.0,$$
   giving an $E$-factor of $20.0 - 1 = 19.0$.
3. **Protecting-Group Step Penalty:** Replacing a 2-step TBS protection/deprotection ($y = 0.88$ each) with a direct chemoselective step increases overall yield across the sequence by a factor of $1 / (0.88)^2 = 1.2913$ ($+29.1\%$ more product).

## 5. Model Breakdown and Experimental Confounders

Idealized protecting-group orthogonality matrices and mass-balance metrics break down under four practical confounders:

- **Incomplete orthogonality and protecting-group migration:** In real polyhydroxylated scaffolds (e.g., carbohydrates or polyketides), silyl (TBS) and acyl protecting groups can migrate intramolecularly to adjacent free hydroxyls under basic or fluoride conditions, while catalytic hydrogenolysis ($\text{H}_2/\text{Pd}$) intended to cleave a Bn or Cbz group simultaneously reduces unprotected alkenes, alkynes, aryl halides, and nitro groups.
- **Hidden chromatographic and workup solvent mass:** Published single-step laboratory yields frequently omit purification eluent volumes and aqueous wash streams; in early discovery-style routes, chromatographic eluent alone can account for $60\text{–}85\%$ of true $\text{PMI}$, making reaction-vessel-only $\text{PMI}$ dramatically underreport waste.
- **Mass-blindness to hazard and energy intensity:** Both $\text{PMI}$ and $E$-factor weight $1\text{ kg}$ of benign water identically to $1\text{ kg}$ of toxic or ozone-depleting solvent, and ignore thermal energy required for solvent distillation or cryogenic cooling—requiring complementary life-cycle or environmental-quotient metrics beyond raw mass ratios.
- **Telescoped steps and solvent-recovery credits:** Running two reactions sequentially without intermediate isolation ("telescoping") collapses workup mass dramatically relative to isolated-intermediate multistep $\text{PMI}$, while closed-loop solvent recycling reduces net waste mass nonlinearly once recovery efficiency exceeds $80\%$.

## 6. Assumptions and Scope Boundaries

$\text{AE}$ and $\text{RME}$ evaluate single-pass stoichiometry without solvent recycling credits; $\text{PMI}$ treats all unrecovered solvent as input mass unless closed-loop recovery fractions are explicitly specified. All routes and metrics are synthetic mass-balance models with zero wet-lab solvent-handling, purification, or disposal procedures.
