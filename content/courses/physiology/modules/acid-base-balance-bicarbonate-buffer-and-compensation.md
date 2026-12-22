# Acid–base balance: the bicarbonate buffer, ventilation and the kidney

Metabolism produces acid and carbon dioxide continuously, yet the $\mathrm{pH}$ of arterial blood stays within a narrow band around $7.40$. Two organs share the work: the lungs control how much $\mathrm{CO}_2$ leaves, and the kidney controls how much bicarbonate is reclaimed and how much new bicarbonate is generated. This lesson turns that division of labour into one equation—the Henderson–Hasselbalch relation—and uses it to analyze disturbances, ventilatory and renal compensation, and the slow daily acid ledger that the kidney must balance. It builds on the [alveolar ventilation relation](11-respiratory-mechanics-and-gas-exchange.md), the [loop-gain relation](08-homeostasis-balance-and-feedback-gain.md), and the [buffer chemistry](../../general-chemistry-2/modules/01-acid-base-equilibria-and-buffers.md) of General Chemistry II.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute pH from bicarbonate concentration and P_CO₂ with the Henderson–Hasselbalch relation, and predict the direction and size of a change from the logarithm of the ratio.
2. Classify a disturbance as respiratory or metabolic from the term that moved, and calculate the ventilation change, the compensated pH and the loop gain of a compensation.
3. Use a daily acid ledger and the filtered bicarbonate load to show how the slow renal term can drift when net acid excretion falls short.
4. Use electroneutrality (the anion gap) and the CO₂ Fick balance to read ion and gas data without over-interpreting them.

## One buffer, two controlled terms

Carbon dioxide dissolves in plasma water and hydrates to carbonic acid, which rapidly dissociates; the enzyme carbonic anhydrase accelerates the hydration step inside erythrocytes and renal tubular cells:

$$
\mathrm{CO}_2\;\text{(dissolved)} + \mathrm{H}_2\mathrm{O} \;\rightleftharpoons\; \mathrm{H}_2\mathrm{CO}_3 \;\rightleftharpoons\; \mathrm{H}^+ + \mathrm{HCO}_3^-.
$$

Combining the hydration and dissociation equilibria into one effective acid constant $\mathrm{p}K' = 6.1$ and applying Henry's law for dissolved $\mathrm{CO}_2$ ($[\mathrm{CO}_2]_{\mathrm{diss}} = \alpha P_{\mathrm{CO}_2}$, with $\alpha = 0.03\;\mathrm{mmol\cdot L^{-1}\cdot mmHg^{-1}}$ at $37\;{^\circ\mathrm{C}}$) yields the **Henderson–Hasselbalch equation**:

$$
\begin{aligned}
\mathrm{pH} &= \mathrm{p}K' + \log_{10}\!\left(\frac{[\mathrm{HCO}_3^-]}{\alpha P_{\mathrm{CO}_2}}\right) = 6.1 + \log_{10}\!\left(\frac{[\mathrm{HCO}_3^-]}{0.03\,P_{\mathrm{CO}_2}}\right), \\
[\mathrm{H}^+] &= 10^{-\mathrm{pH}}\;\mathrm{mol/L} = 10^{9 - \mathrm{pH}}\;\mathrm{nmol/L}.
\end{aligned}
$$

Here $[\mathrm{HCO}_3^-]$ is in $\mathrm{mmol/L}$ and $P_{\mathrm{CO}_2}$ is in $\mathrm{mmHg}$, using standard round textbook constants. At synthetic baseline $[\mathrm{HCO}_3^-] = 24\;\mathrm{mmol/L}$ and $P_{\mathrm{CO}_2} = 40\;\mathrm{mmHg}$:

$$
\begin{aligned}
\alpha P_{\mathrm{CO}_2} &= (0.03)(40) = 1.2\;\mathrm{mmol/L}, \qquad \frac{[\mathrm{HCO}_3^-]}{\alpha P_{\mathrm{CO}_2}} = \frac{24}{1.2} = 20, \\
\mathrm{pH} &= 6.1 + \log_{10}(20) = 7.401 \approx 7.40, \qquad [\mathrm{H}^+] = 10^{9 - 7.401} \approx 39.7\;\mathrm{nmol/L}.
\end{aligned}
$$

Two properties make this buffer biologically effective. Because $\mathrm{p}K' = 6.1$ sits $1.3$ units below $7.4$, a closed bicarbonate beaker would buffer poorly at physiological $\mathrm{pH}$. In vivo, however, the buffer is **open**: pulmonary ventilation independently regulates $P_{\mathrm{CO}_2}$ while the kidney regulates $[\mathrm{HCO}_3^-]$. Moreover, because $\mathrm{pH}$ depends solely on the **ratio** $[\mathrm{HCO}_3^-] / (\alpha P_{\mathrm{CO}_2})$, scaling both terms identically leaves $\mathrm{pH}$ invariant, whereas doubling $P_{\mathrm{CO}_2}$ alone shifts $\mathrm{pH}$ by $-\log_{10} 2$:

$$
\Delta\mathrm{pH}\bigl(P_{\mathrm{CO}_2} \to 2 P_{\mathrm{CO}_2}\bigr) = -\log_{10}(2) \approx -0.30, \qquad \mathrm{pH}(48,\;80) = 6.1 + \log_{10}\!\left(\frac{48}{2.4}\right) = \mathrm{pH}(24,\;40).
$$

## Four primary disturbances

A primary disturbance is named for whichever term in the ratio shifts first.

| Primary change | Name | Typical cause in the model |
| --- | --- | --- |
| $P_{\mathrm{CO}_2}$ rises | respiratory acidosis | alveolar ventilation too low for the $\mathrm{CO}_2$ produced |
| $P_{\mathrm{CO}_2}$ falls | respiratory alkalosis | alveolar ventilation too high |
| $[\mathrm{HCO}_3^-]$ falls | metabolic acidosis | added acid consumes bicarbonate, or bicarbonate is lost |
| $[\mathrm{HCO}_3^-]$ rises | metabolic alkalosis | acid is lost or base is added |

The respiratory term links directly to the [alveolar relation](11-respiratory-mechanics-and-gas-exchange.md), $P_{A\mathrm{CO}_2} \approx 0.863\,\dot{V}_{\mathrm{CO}_2}/\dot{V}_A$. If alveolar ventilation drops to $60\%$ of baseline at fixed $\dot{V}_{\mathrm{CO}_2}$ while $[\mathrm{HCO}_3^-] = 24\;\mathrm{mmol/L}$ remains unchanged, $\mathrm{pH}$ falls within minutes:

$$
\begin{aligned}
P_{\mathrm{CO}_2}' &= \frac{40}{0.6} = 66.7\;\mathrm{mmHg}, \qquad \alpha P_{\mathrm{CO}_2}' = (0.03)(66.7) = 2.0\;\mathrm{mmol/L}, \\
\frac{[\mathrm{HCO}_3^-]}{\alpha P_{\mathrm{CO}_2}'} &= \frac{24}{2.0} = 12 \implies \mathrm{pH} = 6.1 + \log_{10}(12) = 7.18.
\end{aligned}
$$

**The same $\mathrm{pH}$ can come from different disturbances.** Compare acute respiratory acidosis ($[\mathrm{HCO}_3^-] = 24$, $P_{\mathrm{CO}_2} = 80$) with uncompensated metabolic acidosis ($[\mathrm{HCO}_3^-] = 12$, $P_{\mathrm{CO}_2} = 40$):

$$
\frac{24}{0.03 \times 80} = \frac{24}{2.4} = 10, \qquad \frac{12}{0.03 \times 40} = \frac{12}{1.2} = 10 \implies \mathrm{pH} = 6.1 + \log_{10}(10) = 7.10.
$$

Both produce identical $\mathrm{pH} = 7.10$; therefore $\mathrm{pH}$ alone never identifies the disturbance without at least a second measured variable ($P_{\mathrm{CO}_2}$ or $[\mathrm{HCO}_3^-]$).

## Compensation moves the other term

Compensation does not remove the primary cause; it moves the *other* controlled term in the same direction to steer the ratio back toward $20$. In the metabolic acidosis above ($[\mathrm{HCO}_3^-] = 12\;\mathrm{mmol/L}$), hyperventilation lowers $P_{\mathrm{CO}_2}$ from $40$ to $28\;\mathrm{mmHg}$ (at $\dot{V}_{\mathrm{CO}_2} = 200\;\mathrm{mL/min}$):

$$
\begin{aligned}
\frac{[\mathrm{HCO}_3^-]}{\alpha P_{\mathrm{CO}_2}} &= \frac{12}{(0.03)(28)} = \frac{12}{0.84} = 14.3 \implies \mathrm{pH}_{\mathrm{comp}} = 6.1 + \log_{10}(14.3) = 7.255, \\
\dot{V}_{A,0} &= 0.863\,\frac{200}{40} = 4.32\;\mathrm{L/min} \longrightarrow \dot{V}_{A,\mathrm{comp}} = 0.863\,\frac{200}{28} = 6.16\;\mathrm{L/min} \quad (+43\%).
\end{aligned}
$$

The compensated $\mathrm{pH}$ ($7.255$) improves substantially over $7.100$ without returning fully to $7.401$—the classic residual error of proportional negative feedback from the [loop-gain relation](08-homeostasis-balance-and-feedback-gain.md):

$$
\begin{aligned}
d &= 7.401 - 7.100 = 0.301, \qquad e = 7.401 - 7.255 = 0.146, \\
G &= \frac{d}{e} - 1 = \frac{0.301}{0.146} - 1 = 1.06, \qquad \text{fraction removed} = 1 - \frac{e}{d} = 0.51 \quad (51\%).
\end{aligned}
$$

Higher gain shrinks residual error $e$ but cannot drive it to zero in a proportional loop.

The two organs also act on sharply different timescales: ventilation alters $P_{\mathrm{CO}_2}$ within minutes, whereas renal bicarbonate handling adjusts $[\mathrm{HCO}_3^-]$ over days. Comparing acute versus chronic respiratory acidosis at $P_{\mathrm{CO}_2} = 60\;\mathrm{mmHg}$ ($\alpha P_{\mathrm{CO}_2} = 1.8\;\mathrm{mmol/L}$):

$$
\begin{aligned}
\text{Acute }([\mathrm{HCO}_3^-] = 24\;\mathrm{mmol/L}):&\quad \mathrm{pH} = 6.1 + \log_{10}\!\left(\frac{24}{1.8}\right) = 7.22, \\
\text{Chronic }([\mathrm{HCO}_3^-] = 30\;\mathrm{mmol/L}):&\quad \frac{30}{1.8} = 16.7 \implies \mathrm{pH} = 6.1 + \log_{10}(16.7) = 7.32.
\end{aligned}
$$

## The kidney as a ledger

Because the renal term governs a total body pool of bicarbonate, it is analyzed directly as a daily molar ledger with two coupled requirements: reclaiming filtered bicarbonate and excreting daily non-volatile acid.

**Reclaiming filtered bicarbonate.** At $\mathrm{GFR} = 180\;\mathrm{L/day}$ and $[\mathrm{HCO}_3^-] = 24\;\mathrm{mmol/L}$, a $1\%$ reabsorption shortfall leaks substantial base—the same conservation structure as [clearance and tubular handling](06-renal-clearance-and-tubular-handling.md):

$$
\dot{F}_{\mathrm{HCO}_3^-} = (180\;\mathrm{L/day})(24\;\mathrm{mmol/L}) = 4320\;\mathrm{mmol/day}, \qquad 0.01\,\dot{F}_{\mathrm{HCO}_3^-} = 43.2\;\mathrm{mmol/day}.
$$

**Excreting the daily acid load.** Suppose metabolic production generates $\dot{H}_{\mathrm{prod}} = 70\;\mathrm{mmol/day}$ of non-volatile acid while net acid excretion (titratable acid plus $\mathrm{NH}_4^+$ minus excreted $\mathrm{HCO}_3^-$) is only $\mathrm{NAE} = 60\;\mathrm{mmol/day}$. Spreading the $10\;\mathrm{mmol/day}$ shortfall across a simplified $V_{\mathrm{ECF}} = 14\;\mathrm{L}$ extracellular bicarbonate pool (omitting intracellular and bone buffers) over $7\;\mathrm{days}$ gives

$$
\begin{aligned}
\frac{\Delta [\mathrm{HCO}_3^-]}{\Delta t} &= -\frac{\dot{H}_{\mathrm{prod}} - \mathrm{NAE}}{V_{\mathrm{ECF}}} = -\frac{70 - 60}{14} = -\frac{10}{14} = -0.71\;\mathrm{mmol\cdot L^{-1}\cdot day^{-1}}, \\
[\mathrm{HCO}_3^-]\,(\text{day }7) &= 24 - 7\left(\frac{10}{14}\right) = 24 - 5 = 19\;\mathrm{mmol/L}, \\
\mathrm{pH}\,(\text{day }7,\; P_{\mathrm{CO}_2} = 40) &= 6.1 + \log_{10}\!\left(\frac{19}{1.2}\right) = 7.30.
\end{aligned}
$$

A modest daily mismatch that is barely perceptible in $24\;\mathrm{h}$ becomes unmistakable over a week. This is a reserve problem of the kind analyzed in [compensation and reserve](14-compensation-and-reserve.md): a normal bicarbonate concentration confirms that the daily ledger currently balances, not how much renal reserve was used to balance it. General textbook statements that kidney function declines on average with age belong in that reserve framework; no age-related figure is cited or used here.

## Reading ion data: the anion gap

Macroscopic electroneutrality in plasma requires total cation charge density to equal total anion charge density ($\sum \text{cations} = \sum \text{anions}$). Grouping measured electrolytes ($\mathrm{Na}^+, \mathrm{Cl}^-, \mathrm{HCO}_3^-$) separately from unmeasured cations ($\mathrm{UC}$) and unmeasured anions ($\mathrm{UA}$) defines the **anion gap** ($\mathrm{AG}$):

$$
\begin{aligned}
[\mathrm{Na}^+] + \mathrm{UC} &= [\mathrm{Cl}^-] + [\mathrm{HCO}_3^-] + \mathrm{UA}, \\
\mathrm{AG} &= [\mathrm{Na}^+] - [\mathrm{Cl}^-] - [\mathrm{HCO}_3^-] = \mathrm{UA} - \mathrm{UC}.
\end{aligned}
$$

Comparing baseline synthetic plasma ($[\mathrm{Na}^+] = 140$, $[\mathrm{Cl}^-] = 104$, $[\mathrm{HCO}_3^-] = 24\;\mathrm{mmol/L}$) with two distinct metabolic acidoses at $[\mathrm{HCO}_3^-] = 12\;\mathrm{mmol/L}$:

$$
\begin{aligned}
\text{Baseline:}&\quad \mathrm{AG} = 140 - 104 - 24 = 12\;\mathrm{mmol/L}, \\
\text{Added unmeasured acid anion }([\mathrm{Cl}^-] = 104):&\quad \mathrm{AG} = 140 - 104 - 12 = 24\;\mathrm{mmol/L}, \\
\text{Hyperchloremic replacement }([\mathrm{Cl}^-] = 116):&\quad \mathrm{AG} = 140 - 116 - 12 = 12\;\mathrm{mmol/L}.
\end{aligned}
$$

When an added acid supplies its own unmeasured conjugate anion, $\mathrm{AG}$ climbs from $12$ to $24$; when $\mathrm{Cl}^-$ replaces lost $\mathrm{HCO}_3^-$ mole-for-mole, $\mathrm{AG}$ stays unchanged at $12$. The anion gap is strictly an electroneutrality ledger, not a measurement of $\mathrm{pH}$ or of any single diagnosis, and it contains no information about $P_{\mathrm{CO}_2}$.

## Carrying CO₂ and the Fick balance for CO₂

Blood transports $\mathrm{CO}_2$ predominantly as dissolved bicarbonate ($\mathrm{HCO}_3^-$), with smaller fractions physically dissolved and bound to proteins as carbamino compounds. Deoxygenated hemoglobin binds more $\mathrm{H}^+$ and $\mathrm{CO}_2$, so $\mathrm{O}_2$ unloading in systemic capillaries promotes $\mathrm{CO}_2$ uptake (**Haldane effect**), while lower $\mathrm{pH}$ and higher $P_{\mathrm{CO}_2}$ promote $\mathrm{O}_2$ unloading (**Bohr effect**, noted in the [biochemistry lesson on binding](../../biochemistry/modules/07-binding-equilibria-and-cooperativity.md)). Both are reciprocal thermodynamic faces of allosteric linkage.

Applying the steady-state Fick mass balance to whole-body $\mathrm{CO}_2$ elimination at cardiac output $\dot{Q} = 5\;\mathrm{L/min}$:

$$
\begin{aligned}
\dot{V}_{\mathrm{CO}_2} &= \dot{Q}\,(C_{v\mathrm{CO}_2} - C_{a\mathrm{CO}_2}) \implies C_{v\mathrm{CO}_2} - C_{a\mathrm{CO}_2} = \frac{\dot{V}_{\mathrm{CO}_2}}{\dot{Q}}, \\
\dot{V}_{\mathrm{CO}_2} = 200\;\mathrm{mL/min}:&\quad C_{v\mathrm{CO}_2} - C_{a\mathrm{CO}_2} = \frac{200}{5} = 40\;\mathrm{mL/L}, \\
\dot{V}_{\mathrm{CO}_2} = 250\;\mathrm{mL/min}:&\quad C_{v\mathrm{CO}_2} - C_{a\mathrm{CO}_2} = \frac{250}{5} = 50\;\mathrm{mL/L}.
\end{aligned}
$$

## Common mistakes

- Treating $\mathrm{p}K' = 6.1$ as evidence that plasma bicarbonate buffers weakly at $\mathrm{pH}\;7.4$, forgetting that the physiological system is open with independent regulation of both terms.
- Reading a normal $\mathrm{pH}$ as a normal acid–base state when offsetting changes in $[\mathrm{HCO}_3^-]$ and $P_{\mathrm{CO}_2}$ preserve their ratio.
- Assuming identical $\mathrm{pH}$ implies the same primary disturbance.
- Calling compensation a cure or expecting proportional compensation to restore $\mathrm{pH}$ completely to $7.40$.
- Treating $\mathrm{pH}$ as linear: a drop of $0.30$ units doubles $[\mathrm{H}^+]$, rather than raising it by $30\%$.
- Reading the anion gap as a direct measure of $\mathrm{pH}$.

## Worked example

**Problem.** A synthetic person starting at $[\mathrm{HCO}_3^-] = 24\;\mathrm{mmol/L}$ and $P_{\mathrm{CO}_2} = 40\;\mathrm{mmHg}$ ($\mathrm{pH}_0 = 7.401$) experiences a metabolic acid load lowering $[\mathrm{HCO}_3^-]$ to $15\;\mathrm{mmol/L}$, then compensates by hyperventilating to $P_{\mathrm{CO}_2} = 30\;\mathrm{mmHg}$. Find the uncompensated $\mathrm{pH}$, compensated $\mathrm{pH}$, loop gain $G$, and fraction of deviation removed.

**Step 1–4: uncompensated state, compensated state, proportional loop gain, and interpretation.**

$$
\begin{aligned}
\text{Uncompensated }(P_{\mathrm{CO}_2} = 40):&\quad \frac{15}{1.2} = 12.5 \implies \mathrm{pH} = 6.1 + \log_{10}(12.5) = 7.197, \\
&\quad d = 7.401 - 7.197 = 0.204, \\
\text{Compensated }(P_{\mathrm{CO}_2} = 30):&\quad \alpha P_{\mathrm{CO}_2} = (0.03)(30) = 0.90\;\mathrm{mmol/L}, \quad \frac{15}{0.90} = 16.7, \\
&\quad \mathrm{pH} = 6.1 + 1.222 = 7.322, \qquad e = 7.401 - 7.322 = 0.079, \\
\text{Loop gain:}&\quad G = \frac{d}{e} - 1 = \frac{0.204}{0.079} - 1 = 1.58, \qquad 1 - \frac{0.079}{0.204} = 0.61 \quad (61\%).
\end{aligned}
$$

The residual $0.079\;\mathrm{pH}$ error is the built-in steady-state offset of proportional ventilatory control rather than a failure to respond, and pulmonary compensation alone cannot replenish depleted bicarbonate.

## Limits of this lesson

All values are synthetic and round. The bicarbonate buffer is modeled as a single plasma compartment; non-bicarbonate buffers (hemoglobin, plasma proteins, phosphate, bone) and full blood $\mathrm{CO}_2$ dissociation curves are omitted. The daily acid ledger uses one extracellular volume and invented excretion rates, the loop gain summarizes a nonlinear chemoreceptor control with one scalar, and the baseline anion gap is a round teaching figure. The lesson explains reasoning about acid–base data and gives no medical advice.
