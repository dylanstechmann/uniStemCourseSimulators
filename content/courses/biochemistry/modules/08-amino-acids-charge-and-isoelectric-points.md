# Amino acids, charge and pH: titration, isoelectric points and the charge of a protein

A protein's behavior in solution depends strongly on its electric charge, and that charge comes almost entirely from a few kinds of side chains and the two ends of the chain, each of which gains or loses a proton depending on the $\mathrm{pH}$. Charge decides whether a protein dissolves or precipitates, which way it moves in an electric field, whether it binds to a charged surface or to another protein, and how it buffers a solution. This lesson turns the acid–base chemistry of the general chemistry and organic chemistry courses into the bookkeeping biochemists use: fractional protonation, the isoelectric point and the net charge of an amino acid or a protein at a given $\mathrm{pH}$. All $\mathrm{p}K_a$ values and the protein composition are synthetic and typical.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the protonation state and the net charge of an amino acid or a short chain at a given $\mathrm{pH}$ from its $\mathrm{p}K_a$ values.
2. Calculate the isoelectric point of amino acids with and without an ionizable side chain.
3. Predict how a protein's net charge changes with $\mathrm{pH}$ and what that implies for solubility, migration and binding to an ion-exchange resin.

## Ionizable groups

An amino acid has an $\alpha$-carboxyl group ($\mathrm{p}K_a \approx 2.3$) and an $\alpha$-amino group ($\mathrm{p}K_a \approx 9.7$) that are both free in the isolated amino acid. In a chain these become the C-terminus and N-terminus ($\mathrm{p}K_a \approx 3.5$ and $8.0$, shifted because of the neighboring peptide bond), and the backbone itself is neutral across the physiological $\mathrm{pH}$ range. The side chains that ionize are aspartate and glutamate ($\mathrm{p}K_a \approx 4$), histidine ($\approx 6$), cysteine ($\approx 8.3$), tyrosine ($\approx 10$), lysine ($\approx 10.5$) and arginine ($\approx 12.5$). Values in a folded protein can differ by several units because burial and neighboring charges change the local environment.

From the Henderson–Hasselbalch relation $\mathrm{pH} = \mathrm{p}K_a + \log_{10}([\mathrm{A}^-]/[\mathrm{HA}])$, for an acidic group ($\mathrm{HA} \rightleftharpoons \mathrm{H}^+ + \mathrm{A}^-$) the fraction deprotonated (charged, $-1$) and for a basic group ($\mathrm{BH}^+ \rightleftharpoons \mathrm{H}^+ + \mathrm{B}$) the fraction protonated (charged, $+1$) at a given $\mathrm{pH}$ are

$$
\begin{aligned}
f(\mathrm{A}^-) &= \frac{[\mathrm{A}^-]}{[\mathrm{HA}] + [\mathrm{A}^-]} = \frac{1}{1 + 10^{\mathrm{p}K_a - \mathrm{pH}}}, \\
f(\mathrm{BH}^+) &= \frac{[\mathrm{BH}^+]}{[\mathrm{BH}^+] + [\mathrm{B}]} = \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_a}} = 1 - \frac{1}{1 + 10^{\mathrm{p}K_a - \mathrm{pH}}}.
\end{aligned}
$$

At $\mathrm{pH} = \mathrm{p}K_a$ each fraction is exactly $0.5$. Thirty-fold or more from the $\mathrm{p}K_a$ ($|\mathrm{pH} - \mathrm{p}K_a| \ge 1.5$), the group is essentially fully in one form.

**Synthetic values at $\mathrm{pH}\;7.4$:** evaluating representative side chains gives

$$
\begin{aligned}
\text{Lysine }(\mathrm{p}K_a = 10.5): &\quad f(\mathrm{BH}^+) = \frac{1}{1 + 10^{7.4 - 10.5}} = \frac{1}{1 + 10^{-3.1}} = 0.9992 \;(99.92\%,\; q \approx +1), \\
\text{Histidine }(\mathrm{p}K_a = 6.0): &\quad \frac{[\mathrm{B}]}{[\mathrm{BH}^+]} = 10^{7.4 - 6.0} = 10^{1.4} \approx 25, \qquad f(\mathrm{BH}^+) = \frac{1}{1 + 10^{1.4}} = 0.038 \;(3.8\%), \\
\text{Asp / Glu }(\mathrm{p}K_a = 4.1): &\quad f(\mathrm{A}^-) = \frac{1}{1 + 10^{4.1 - 7.4}} = \frac{1}{1 + 10^{-3.3}} = 0.9995 \;(99.95\%,\; q \approx -1).
\end{aligned}
$$

Thus at $\mathrm{pH}\;7.4$ a lysine side chain carries essentially $+1$, only about one histidine in $26$ carries a positive charge, and an aspartate or glutamate side chain carries essentially $-1$.

## Net charge and the isoelectric point

Under the independent-group approximation, the net charge $Z(\mathrm{pH})$ of an amino acid or polypeptide is the sum of fractional positive charges minus fractional negative charges across all ionizable groups:

$$
Z(\mathrm{pH}) = \sum_{b\,\in\,\text{bases}} \frac{N_b}{1 + 10^{\mathrm{pH} - \mathrm{p}K_{a,b}}} - \sum_{a\,\in\,\text{acids}} \frac{N_a}{1 + 10^{\mathrm{p}K_{a,a} - \mathrm{pH}}}.
$$

For alanine, which has only the two backbone groups ($\mathrm{p}K_{a1} = 2.34$, $\mathrm{p}K_{a2} = 9.69$), the net charge at $\mathrm{pH}\;7.4$ is

$$
Z_{\mathrm{Ala}}(7.4) = \frac{1}{1 + 10^{7.4 - 9.69}} - \frac{1}{1 + 10^{2.34 - 7.4}} = 0.9949 - 1.0000 = -0.0051,
$$

essentially neutral as a zwitterion ($-\mathrm{COO}^-$ and $-\mathrm{NH}_3^+$).

The **isoelectric point ($\mathrm{pI}$)** is the $\mathrm{pH}$ at which $Z(\mathrm{pI}) = 0$. For an amino acid whose dominant microstates step across $+1$, $0$, and $-1$ with well-separated $\mathrm{p}K_a$ values, equating the residual $+1$ and $-1$ populations around the neutral zwitterion gives the average of the two $\mathrm{p}K_a$ values bracketing the neutral species:

$$
\begin{aligned}
\mathrm{pI} &= \frac{\mathrm{p}K_{a,\mathrm{low}} + \mathrm{p}K_{a,\mathrm{high}}}{2}, \\
\text{Alanine }(2.34,\; 9.69): &\quad \mathrm{pI} = \frac{2.34 + 9.69}{2} = 6.015, \\
\text{Glutamate }(2.2,\; 4.25,\; 9.67): &\quad \mathrm{pI} = \frac{2.2 + 4.25}{2} = 3.225, \\
\text{Lysine }(2.18,\; 8.95,\; 10.53): &\quad \mathrm{pI} = \frac{8.95 + 10.53}{2} = 9.74, \\
\text{Histidine }(1.82,\; 6.0,\; 9.17): &\quad \mathrm{pI} = \frac{6.0 + 9.17}{2} = 7.585.
\end{aligned}
$$

With an acidic side chain, the bracketing $\mathrm{p}K_a$ values are the $\alpha$-carboxyl and the side chain; with a basic side chain, they are the $\alpha$-amino and the side chain. At $\mathrm{pH}\;7.4$, lysine carries a net charge of

$$
Z_{\mathrm{Lys}}(7.4) = \frac{1}{1 + 10^{7.4 - 8.95}} + \frac{1}{1 + 10^{7.4 - 10.53}} - \frac{1}{1 + 10^{2.18 - 7.4}} = 0.973 + 0.999 - 1.000 = +0.97.
$$

## The charge of a protein

A protein's net charge is the same sum over all its ionizable groups. **Synthetic protein:** $12$ lysine or arginine residues (counted at $\mathrm{p}K_a = 10.5$), $10$ aspartate or glutamate residues ($\mathrm{p}K_a = 4.1$), $4$ histidines ($\mathrm{p}K_a = 6.0$), and the two termini ($\mathrm{p}K_a = 8.0$ for N-terminus and $3.5$ for C-terminus). Evaluating $Z(\mathrm{pH})$ at $\mathrm{pH}\;7.4$ and $\mathrm{pH}\;6.0$:

$$
\begin{aligned}
Z(7.4) &= 12(0.9992) + 4(0.0383) + 1(0.7992) - 10(0.9995) - 1(0.9999) \\
&\approx 11.99 + 0.15 + 0.80 - 10.00 - 1.00 \approx +1.9, \\
Z(6.0) &= 12(1.000) + 4(0.500) + 1(0.990) - 10(0.988) - 1(0.997) \\
&\approx 12.00 + 2.00 + 0.99 - 9.88 - 1.00 \approx +4.1.
\end{aligned}
$$

At $\mathrm{pH}\;7.4$ the net charge is $+1.9$: the basic residues contribute about $+12$, the acidic ones $-10$, the histidines $+0.15$, and the termini nearly cancel. Lowering the $\mathrm{pH}$ to $6.0$ makes the histidines half protonated and raises the net charge to $+4.1$. Because $Z(\mathrm{pH})$ decreases monotonically as $\mathrm{pH}$ rises ($dZ/d\mathrm{pH} < 0$), this basic protein reaches zero charge near $\mathrm{pH}\;9.5$, which is its $\mathrm{pI}$.

Three consequences follow:

- **Solubility** is usually lowest near the $\mathrm{pI}$, because molecules with $Z \approx 0$ repel each other least and aggregate or precipitate more readily.
- **Migration:** a protein with $Z > 0$ ($\mathrm{pH} < \mathrm{pI}$) moves toward the negative electrode (cathode) in an electric field, and a negatively charged protein ($Z < 0$, $\mathrm{pH} > \mathrm{pI}$) moves toward the positive electrode (anode). Isoelectric focusing exploits this by letting proteins migrate in a $\mathrm{pH}$ gradient until each reaches $\mathrm{pH} = \mathrm{pI}$.
- **Ion exchange:** at $\mathrm{pH} > \mathrm{pI}$ a protein is net negative and binds a positively charged **anion-exchange resin**; at $\mathrm{pH} < \mathrm{pI}$ it is net positive and binds a negatively charged **cation-exchange resin**. Raising the salt concentration releases it.

## Buffering

For a single titratable group of total concentration $C_T$, the buffer capacity $\beta$—the amount of strong base required per unit $\mathrm{pH}$ shift—is maximized precisely at $\mathrm{pH} = \mathrm{p}K_a$:

$$
\beta = \frac{dC_b}{d\mathrm{pH}} = 2.303\,C_T\,\frac{K_a[\mathrm{H}^+]}{\bigl(K_a + [\mathrm{H}^+]\bigr)^2} = 2.303\,C_T\,f(\mathrm{A}^-)\bigl[1 - f(\mathrm{A}^-)\bigr], \qquad \beta_{\max} = 0.576\,C_T\;\text{ at }\;\mathrm{pH} = \mathrm{p}K_a.
$$

A group resists $\mathrm{pH}$ changes most effectively within about $\pm 1\;\mathrm{pH}$ unit of its $\mathrm{p}K_a$, where both forms are present in comparable amounts. Histidine side chains, with a $\mathrm{p}K_a$ near neutral $\mathrm{pH}$, are the main buffering groups of proteins at physiological $\mathrm{pH}$, which is one reason hemoglobin, rich in histidine, is an important buffer of blood.

## Common mistakes

- Using the $\mathrm{p}K_a$ of the wrong group, or averaging the wrong two $\mathrm{p}K_a$ values, for the $\mathrm{pI}$ of an amino acid with an ionizable side chain.
- Mixing the two fraction formulas, so that an acid's charged fraction is computed with the base formula.
- Treating a $\mathrm{p}K_a$ from a table as fixed inside a folded protein.
- Assuming that a protein with zero net charge ($Z = 0$) has no charged groups.
- Expecting maximum solubility at the $\mathrm{pI}$.
- Expecting a protein to bind a cation-exchange resin above its $\mathrm{pI}$.

## Worked example

**Problem.** A synthetic protein has $\mathrm{pI} = 5.0$. At $\mathrm{pH}\;8.0$, what is the sign of its net charge, in which direction does it move in an electric field, and which type of ion-exchange resin binds it at that $\mathrm{pH}$?

**Step 1: sign.** Because $\mathrm{pH} = 8.0 > \mathrm{pI} = 5.0$, ionizable groups are on average more deprotonated than at the $\mathrm{pI}$, so $Z(8.0) < 0$ (net negative).

$$
\begin{aligned}
\mathrm{pH} = 8.0 > \mathrm{pI} = 5.0 &\implies Z < 0 \implies \text{migrates to anode } (+),\;\text{binds anion-exchange resin } (+), \\
\mathrm{pH} = 3.0 < \mathrm{pI} = 5.0 &\implies Z > 0 \implies \text{migrates to cathode } (-),\;\text{binds cation-exchange resin } (-).
\end{aligned}
$$

**Step 2: migration.** A negatively charged protein moves toward the positive electrode.

**Step 3: resin.** A net negative protein binds an anion-exchange resin, which carries positive groups. At $\mathrm{pH}\;3.0$ (below the $\mathrm{pI}$) the same protein would be net positive and would bind a cation-exchange resin instead.

**Step 4: caution.** Only the net charge is known. Local patches of the opposite charge can still mediate binding, so the prediction is a first guide that experiments confirm.

## Limits of this lesson

All $\mathrm{p}K_a$ values are typical textbook-level values and the protein composition is synthetic. Interactions between nearby groups, ionic strength, temperature and burial shift real $\mathrm{p}K_a$ values, and a simple sum of independent groups cannot capture them. The lesson gives no laboratory protocol.
