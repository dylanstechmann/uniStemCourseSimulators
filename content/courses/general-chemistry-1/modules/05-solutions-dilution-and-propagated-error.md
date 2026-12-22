# Making solutions you can trust: mass, molarity, dilution and propagated error

Almost every wet-lab result rests on solutions someone made by weighing and diluting. A concentration error there passes silently into every downstream number, from enzyme rates to cell responses. This lesson treats solution preparation as a calculation with units and uncertainty: converting between mass and moles, diluting stocks with $C_1 V_1 = C_2 V_2$, planning serial dilutions, and estimating how small errors in each step combine.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate the mass of solute needed for a target molar concentration and convert between mass and molar concentration units.
2. Plan single and serial dilutions with $C_1 V_1 = C_2 V_2$ and compute the resulting concentrations.
3. Check a preparation's dimensions, purity correction and propagated uncertainty, and identify the step that dominates the error.

## From moles to grams

Molarity is moles of solute per liter of solution, $c = n / V$. Multiplying by solution volume $V$ and molar mass $M$ yields the pure solute mass $m$, and dividing by fractional purity $p$ ($0 < p \le 1$) gives the reagent mass to weigh:

$$
c = \frac{n}{V}, \qquad m = c \cdot V \cdot M, \qquad m_{\mathrm{weighed}} = \frac{m}{p}.
$$

To make $500\ \mathrm{mL}$ ($0.500\ \mathrm{L}$) of $150\ \mathrm{mM}$ ($0.15\ \mathrm{mol/L}$) sodium chloride ($M = 58.44\ \mathrm{g/mol}$):

$$
m = \left(0.15\ \frac{\mathrm{mol}}{\mathrm{L}}\right)(0.5\ \mathrm{L})\!\left(58.44\ \frac{\mathrm{g}}{\mathrm{mol}}\right) = 4.383\ \mathrm{g}.
$$

Writing the units at each step shows immediately whether the answer is a mass: $(\mathrm{mol/L})(\mathrm{L})(\mathrm{g/mol}) = \mathrm{g}$.

Two corrections are common. If the reagent is $98\%$ pure by mass ($p = 0.98$), weigh $m / p = 4.383 / 0.98 = 4.472\ \mathrm{g}$. If the reagent is a hydrate, use the molar mass of the hydrate, not of the anhydrous salt, since the water is part of what you weigh.

## Mass concentration and molarity

Many biological reagents are specified in mass concentration $\rho_{\mathrm{mass}}$ (for example, $\mathrm{mg/mL} = \mathrm{g/L}$). To convert to molar concentration $c$, divide by molar mass $M$:

$$
c = \frac{\rho_{\mathrm{mass}}}{M} = \frac{4.5\ \mathrm{g/L}}{180.16\ \mathrm{g/mol}} = 2.50 \times 10^{-2}\ \mathrm{mol/L} = 25.0\ \mathrm{mM}.
$$

Here $4.5\ \mathrm{mg/mL}$ of glucose ($M = 180.16\ \mathrm{g/mol}$) converts directly to $25.0\ \mathrm{mM}$. The reverse conversion multiplies by $M$ ($\rho_{\mathrm{mass}} = c M$). For proteins the molar mass is large, so a modest $\mathrm{mg/mL}$ concentration is a small molar concentration, which matters when comparing with binding constants given in molar units.

## Dilution

Diluting conserves the moles of solute ($n_1 = n_2$), so $C_1 V_1 = C_2 V_2$. Solving for the required stock volume $V_1$ gives:

$$
C_1 V_1 = C_2 V_2 \implies V_1 = \frac{C_2 V_2}{C_1} = \frac{(0.15\ \mathrm{M})(0.200\ \mathrm{L})}{5.0\ \mathrm{M}} = 6.0 \times 10^{-3}\ \mathrm{L} = 6.0\ \mathrm{mL}.
$$

To make $200\ \mathrm{mL}$ of $150\ \mathrm{mM}$ from a $5\ \mathrm{M}$ stock, take $6.0\ \mathrm{mL}$ of stock and make it up to $200\ \mathrm{mL}$ total. "Made up to" matters: the solvent added is the total volume minus the stock volume, not the total volume itself.

## Serial dilution

When the final concentration is far below the stock, one-step dilution would require a volume too small to pipette accurately. A serial dilution repeats a fixed dilution factor $D$ across $k$ consecutive transfers:

$$
C_k = C_0 \prod_{j=1}^{k} \frac{V_{\mathrm{transfer},j}}{V_{\mathrm{total},j}} = \frac{C_0}{D^k}.
$$

Four successive $1{:}10$ dilutions ($D = 10$, $k = 4$) from $C_0 = 2.0\ \mathrm{mM}$ give $C_4 = 2.0 / 10^4\ \mathrm{mM} = 0.20\ \mu\mathrm{M}$. Each step multiplies the dilution factor; the total factor is $D^4 = 10{,}000$.

Serial dilutions also multiply errors, with a sharp mathematical distinction between independent random errors and directional systematic bias across $k$ identical steps:

$$
\left(\frac{\delta C_k}{C_k}\right)_{\mathrm{rand}} = \sqrt{k}\,\varepsilon_{\mathrm{step}} = \sqrt{4}\,(2\%) = 4\%, \qquad \left(\frac{\Delta C_k}{C_k}\right)_{\mathrm{sys}} = (1 + \varepsilon_{\mathrm{sys}})^k - 1 = (1.02)^4 - 1 \approx 8.2\%.
$$

If each step has an independent random relative error of $2\%$, errors add in quadrature, so four steps give about $4\%$. A systematic error, such as a pipette that always delivers $2\%$ too much, compounds multiplicatively instead to about $8.2\%$.

## Propagating uncertainty

Taking the logarithmic differential of $c = m / (V M)$ gives $\mathrm{d}(\ln c) = \mathrm{d}m/m - \mathrm{d}V/V - \mathrm{d}M/M$. For a product or quotient of independently measured quantities, relative uncertainties therefore add in quadrature:

$$
\left(\frac{\delta c}{c}\right)^2 \approx \left(\frac{\delta m}{m}\right)^2 + \left(\frac{\delta V}{V}\right)^2 + \left(\frac{\delta M}{M}\right)^2, \qquad \frac{\delta c}{c} \approx \sqrt{\left(\frac{\delta m}{m}\right)^2 + \left(\frac{\delta V}{V}\right)^2 + \left(\frac{\delta M}{M}\right)^2}.
$$

Weighing $0.010\ \mathrm{g}$ on a balance read to $\pm 0.001\ \mathrm{g}$ is a $10\%$ relative uncertainty, while weighing $1.000\ \mathrm{g}$ on the same balance is $0.1\%$. That is why it is often better to make a concentrated stock from a larger mass and dilute it than to weigh a tiny mass directly. Identify the largest relative error in the chain; improving any other step changes little because terms combine as squares.

## Common mistakes

- Using millimolar ($\mathrm{mM} = 10^{-3}\ \mathrm{mol/L}$) as if it were molar ($\mathrm{M}$), which produces masses a thousand times too large. Writing the unit at every step catches this.
- Adding the full target volume of solvent to the stock instead of making the solution up to that volume, which dilutes it slightly more than intended.
- Weighing an anhydrous molar mass for a hydrated reagent, which gives a solution that is too dilute by the mass fraction of water.
- Reusing one diluted intermediate for many days without checking stability, so that degradation adds an error the calculation does not show.

## Worked example

**Problem.** You need $50\ \mathrm{mL}$ of $2.0\ \mathrm{mM}$ of a compound with $M = 250.0\ \mathrm{g/mol}$, and your balance reads to $\pm 0.001\ \mathrm{g}$. Should you weigh it directly?

**Step 1: mass needed.** $m = (0.0020\ \mathrm{mol/L})(0.050\ \mathrm{L})(250.0\ \mathrm{g/mol}) = 0.025\ \mathrm{g}$.

**Step 2: weighing error.** $\delta m / m = 0.001 / 0.025 = 0.04$, a $4\%$ relative error before any other step.

**Step 3: alternative.** Make $50\ \mathrm{mL}$ of a $100\ \mathrm{mM}$ stock ($m_{\mathrm{stock}} = 1.250\ \mathrm{g}$, a $0.001/1.250 = 0.08\%$ weighing error) and dilute $1.0\ \mathrm{mL}$ of it to $50\ \mathrm{mL}$. If the pipette is good to $1\%$ and the flask to $0.2\%$, the combined relative uncertainty is

$$
\frac{\delta c}{c} \approx \sqrt{(0.08\%)^2 + (1\%)^2 + (0.2\%)^2} \approx 1.0\%,
$$

four times better than direct weighing. The calculation shows where the error lives.

## Limits of this lesson

All numbers are synthetic teaching values. The lesson ignores temperature effects on volume, nonideal solutions and activity, and the specific tolerances of any instrument; it is not a laboratory procedure.
