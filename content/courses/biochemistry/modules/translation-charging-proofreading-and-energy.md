# Translation, charging, proofreading and energy

## Separate the information and chemical tasks

The existing protein and enzyme readings develop molecular recognition and catalysis. Translation combines those principles with a directional template and activated chemical substrates. The ribosome reads an $\mathrm{mRNA}$ in the $5' \to 3'$ direction and extends a polypeptide from its amino terminus ($\mathrm{N}$-terminus) toward its carboxyl terminus ($\mathrm{C}$-terminus). Codon recognition, attachment of an amino acid to its $\mathrm{tRNA}$ and peptide-bond formation are different operations. An appropriate anticodon can deliver an incorrectly charged amino acid; correct codon pairing alone cannot prove correct side-chain assignment.

An aminoacyl-$\mathrm{tRNA}$ synthetase selects substrates and couples amino-acid activation to $\mathrm{ATP}$ cleavage into $\mathrm{AMP}$ plus pyrophosphate ($\mathrm{PP_i}$), followed by aminoacyl transfer and exergonic pyrophosphate hydrolysis:

$$
\begin{aligned}
\text{Activation:} &\quad \mathrm{AA} + \mathrm{ATP} \longrightarrow \text{Aminoacyl-AMP} + \mathrm{PP_i}, \\
\text{Transfer:} &\quad \text{Aminoacyl-AMP} + \mathrm{tRNA} \longrightarrow \text{Aminoacyl-tRNA} + \mathrm{AMP}, \\
\mathrm{PP_i}\text{ hydrolysis:} &\quad \mathrm{PP_i} + \mathrm{H_2O} \longrightarrow 2\,\mathrm{P_i}, \\
\text{Charging ledger:} &\quad 1\;\mathrm{ATP\ molecule} \longrightarrow 1\;\mathrm{AMP} + 2\,\mathrm{P_i} \equiv 2\;\text{high-energy phosphate equivalents}.
\end{aligned}
$$

Subsequent pyrophosphate hydrolysis makes the overall process strongly directed under suitable cellular conditions. $\mathrm{ATP}$-to-$\mathrm{AMP}$ charging is conventionally counted as two high-energy phosphate equivalents when regeneration through that hydrolysis ledger is included. It consumes one $\mathrm{ATP}$ molecule per charging event, not two $\mathrm{ATP}$ molecules.

## The ribosome uses an activated ester

The aminoacyl-$\mathrm{tRNA}$ ester carries chemical activation into translation. During elongation, the amino group on the incoming aminoacyl-$\mathrm{tRNA}$ attacks the ester-linked peptidyl chain, transferring the chain to the incoming $\mathrm{tRNA}$. Ribosomal $\mathrm{RNA}$ contributes to the catalytic center. $\mathrm{ATP}$ is not directly cleaved at that peptide-transfer step; charging supplied the activation earlier. $\mathrm{GTP}$-dependent delivery/selection and translocation provide additional kinetic and directional control.

A minimal bookkeeping convention assigns $2\;\mathrm{GTP}$ hydrolyses per elongation addition after the first residue (one for delivery/selection and one for translocation), plus a separately declared overhead $O$ (in $\mathrm{GTP}$ equivalents) for initiation, termination, and recycling. For a polypeptide of $N$ residues:

$$
\begin{aligned}
N_{\mathrm{bonds}} &= N - 1 \qquad (\text{peptide bonds; stop codon signals release, not a residue}), \\
N_{\mathrm{ATP}} &= N \quad \bigl(\text{charging equivalents } E_{\mathrm{charge}} = 2N\bigr), \\
N_{\mathrm{GTP,elong}} &= 2(N - 1), \qquad N_{\mathrm{GTP,tot}} = 2(N - 1) + O, \\
E_{\mathrm{total}}(N, O) &= 2N + 2(N - 1) + O = 4N - 2 + O \quad (\text{high-energy phosphate equivalents}).
\end{aligned}
$$

Initiation, termination, recycling, scanning and quality-control costs depend on the biological system and chosen boundary. We therefore state overhead $O$ separately rather than presenting one universal translation price.

## Derive a complete stipulated cost

For a fictional $N = 40$-residue product with one successful charging per residue, no rejected substrates or retries, two elongation $\mathrm{GTP}$ per addition after the first, and a separately stipulated overhead $O = 4\;\mathrm{GTP}$ per completed product:

$$
\begin{aligned}
N_{\mathrm{bonds}} &= 40 - 1 = 39\;\text{peptide bonds}, \\
N_{\mathrm{ATP}} &= 40\;\mathrm{ATP\ molecules} \implies E_{\mathrm{charge}} = 2(40) = 80\;\sim\mathrm{P\ equivalents}, \\
N_{\mathrm{GTP,elong}} &= 2(40 - 1) = 78\;\mathrm{GTP}, \qquad N_{\mathrm{GTP,tot}} = 78 + 4 = 82\;\mathrm{GTP\ molecules}, \\
E_{\mathrm{total}} &= 80 + 78 + 4 = 162\;\text{high-energy phosphate equivalents}.
\end{aligned}
$$

A molecule count of $40\;\mathrm{ATP}$ plus $82\;\mathrm{GTP}$ ($122$ nucleoside triphosphates) is not the same number as $162$ phosphate equivalents. Report both with their definitions. A different overhead, failed initiation, stalled chains or proofreading cycle would change the cost. The model does not include amino-acid biosynthesis or all nucleotide-regeneration and maintenance pathways, so it is not a whole-cell energy budget.

## Recognition and editing as conditional filters

Some synthetases use editing to reject substrates that are difficult to distinguish at activation alone. Think of a first selection step followed by a conditional editing step as two sequential survival filters with input fractions $p_c$ (correct) and $p_w = 1 - p_c$ (incorrect), survival probabilities $(s_{1c}, s_{1w})$ at filter $1$, and conditional survival probabilities $(s_{2c}, s_{2w})$ at filter $2$. The accepted-output error fraction $e_{\mathrm{out}}$ normalizes by total accepted output, not by initial attempts:

$$
\begin{aligned}
A_c &= p_c\,s_{1c}\,s_{2c}, \qquad A_w = p_w\,s_{1w}\,s_{2w}, \qquad A_{\mathrm{tot}} = A_c + A_w, \\
e_{\mathrm{2\text{-}filter}} &= \frac{A_w}{A_c + A_w}, \qquad e_{\mathrm{1\text{-}filter}} = \frac{p_w\,s_{1w}}{p_c\,s_{1c} + p_w\,s_{1w}}.
\end{aligned}
$$

This mathematical illustration does not assert independence of real molecular events or universal rate constants.

Stipulating $p_c = 0.9$, $p_w = 0.1$, $(s_{1c}, s_{1w}) = (0.8, 0.01)$, and $(s_{2c}, s_{2w}) = (0.9, 0.1)$ gives

$$
\begin{aligned}
A_c &= 0.9 \times 0.8 \times 0.9 = 0.648, \qquad A_w = 0.1 \times 0.01 \times 0.1 = 0.0001, \\
A_{\mathrm{tot}} &= 0.648 + 0.0001 = 0.6481, \\
e_{\mathrm{2\text{-}filter}} &= \frac{0.0001}{0.6481} = \frac{1}{6481} \approx 0.00015430, \\
e_{\mathrm{1\text{-}filter}} &= \frac{0.1 \times 0.01}{0.9 \times 0.8 + 0.1 \times 0.01} = \frac{0.001}{0.720 + 0.001} = \frac{1}{721} \approx 0.001387, \\
\text{Improvement factor} &= \frac{e_{\mathrm{1\text{-}filter}}}{e_{\mathrm{2\text{-}filter}}} = \frac{6481}{721} \approx 8.989.
\end{aligned}
$$

Dividing the incorrect output ($0.0001$) by all original attempts ($1$) would answer a different question. The improvement factor ($6481/721 \approx 8.99$) is close to, but not exactly, a factor of $10$ because the second filter also rejects $10\%$ of correct survivors, changing the accepted-output denominator. Editing can consume substrates and energy, and a failed event may be retried. More selective output is not automatically free or faster output. Directly transferring these toy probabilities to an enzyme requires additional kinetic evidence.

## Evidence and transfer tasks

Comparing a $10$-residue chain against the $40$-residue chain under the same $O = 4\;\mathrm{GTP}$ overhead shows how fixed overhead inflates the per-residue cost of short peptides:

$$
\begin{aligned}
N = 10,\; O = 4: &\quad E_{\mathrm{total}} = 2(10) + 2(9) + 4 = 20 + 18 + 4 = 42\;\sim\mathrm{P\ equiv} \quad (9\;\text{peptide bonds}), \\
\text{Cost per residue:} &\quad \frac{E_{\mathrm{total}}(N, O)}{N} = 4 + \frac{O - 2}{N} = \begin{cases}
4.20\;\sim\mathrm{P/residue}, & N = 10, \\
4.05\;\sim\mathrm{P/residue}, & N = 40.
\end{cases}
\end{aligned}
$$

Derive the general $N$ expression and explain the overhead's effect on short versus long products. Then reproduce the $40$-residue rehearsal and conditional-filter fractions without rounding intermediate outputs.

Draw a causal diagram with possible errors at charging, codon recognition, translocation and release. Explain which measurements would distinguish an incorrect amino acid on the correct anticodon from a codon-mispairing event, and why total protein accumulation also depends on degradation. Link back to Cell Biology for gene-expression and turnover evidence rather than silently duplicating its full sequence. Retain diagrams, calculations and a limitations ledger locally. MIT OCW 7.05 Spring 2020 lectures 17–18 guide the link-only scope comparison. Every exercise is original and AI-assisted; no source sequence, figure, problem or experiment is imported. Detailed initiation systems, ribosome structures and real error-rate measurements remain selective or deferred.
