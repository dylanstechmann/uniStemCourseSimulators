# Spectroscopic constraints and product identity

## Learning objectives

1. Combine formula and stipulated signal patterns as structural constraints.
2. Calculate integration and simple splitting under a declared first-order NMR model.
3. Distinguish compatible identity evidence, amount calibration and stereochemical information.

## Start with independent constraints

An analytical signal is an observation filtered through a measurement model. Formula information, vibrational features, proton environments and chromatographic behavior can constrain different aspects of a structure. Agreement among them can strengthen a candidate assignment, but each has ambiguity and possible interference. A single peak is rarely a complete molecular identity or purity certificate.

Take a synthetic candidate with formula $\mathrm{C_4H_8O_2}$. Its degree of unsaturation (IHD) is

$$
\mathrm{IHD} = \frac{2C + 2 + N - H - X}{2} = \frac{2(4) + 2 - 8}{2} = 1.
$$

That is compatible with one carbonyl, one ring or one alkene, subject to bonding and the rest of the evidence. Formula alone does not locate the oxygens or distinguish an ester from a carboxylic acid. It also does not describe how much material is present in a sample.

In infrared (IR) spectroscopy, a stretching bond is modeled to first order as a harmonic oscillator obeying Hooke's law, so the vibrational wavenumber $\tilde{\nu}$ increases with bond force constant $k$ and decreases with reduced mass $\mu$:

$$
\tilde{\nu} = \frac{1}{2\pi c}\sqrt{\frac{k}{\mu}}, \qquad \mu = \frac{m_1 m_2}{m_1 + m_2}.
$$

Double bonds (larger $k$, such as $\mathrm{C{=}O}$) and light-atom stretches (small $\mu$, such as $\mathrm{O{-}H}$) therefore absorb in distinct diagnostic regions. Suppose a constructed infrared observation is declared compatible with a carbonyl and lacks a clearly resolved broad acid O–H feature under the supplied observation model. This supports some candidates over others but does not prove that no O–H species exists below detection or in an overlapping region. The lesson deliberately provides qualitative synthetic observations rather than tabulated actual frequency thresholds.

## A proton-environment model

Now stipulate three proton signal groups with integral ratio 3:2:3, and assign a singlet, quartet and triplet respectively. The middle group is independently described as an oxygen-adjacent methylene in the selected model. These observations are compatible with the connectivity CH₃–C(=O)–O–CH₂–CH₃, an ethyl ester. The displayed connectivity is a candidate explanation, not a uniquely identified real sample.

The left methyl has three equivalent hydrogens and no adjacent proton-bearing carbon across the carbonyl, giving a simple singlet in the restricted model. The methylene has two equivalent hydrogens coupled to three neighboring equivalent methyl hydrogens, giving a quartet. The terminal methyl has three equivalent hydrogens coupled to two neighboring methylene hydrogens, giving a triplet. The summed proton count is eight, matching the formula.

In $^1\mathrm{H}$ NMR spectroscopy, a proton's chemical shift $\delta$ (in $\mathrm{ppm}$) normalizes the frequency offset from tetramethylsilane (TMS) by the spectrometer's operating frequency $\nu_0$, making $\delta$ field-independent while spin–spin coupling constants $J$ (in $\mathrm{Hz}$) remain direct frequency splittings:

$$
\delta\ (\mathrm{ppm}) = \frac{\nu_{\mathrm{sample}} - \nu_{\mathrm{TMS}}}{\nu_0} \times 10^6, \qquad \Delta\nu_{\mathrm{split}} = J\ (\mathrm{Hz}).
$$

The familiar $n+1$ splitting rule arises from enumerating the $2^n$ spin configurations of $n$ equivalent spin-$1/2$ neighbors ($\alpha/\beta$), which gives $M = n + 1$ lines whose relative intensities follow binomial coefficients (Pascal's triangle):

$$
M = n + 1, \qquad I_k \propto \binom{n}{k} = \frac{n!}{k!(n-k)!} \quad (k = 0, 1, \dots, n).
$$

Thus $n = 2$ equivalent neighbors produce a $1{:}2{:}1$ triplet ($M = 3$) and $n = 3$ produce a $1{:}3{:}3{:}1$ quartet ($M = 4$). This rule assumes an appropriate first-order system ($\Delta\nu / J \gg 1$) of equivalent neighboring spin-one-half protons with the needed coupling simplifications. Nonequivalent neighbors, strong coupling and exchange can yield other patterns. An n+1 result is not a rule that every neighboring atom contributes one extra line, nor a universal explanation of every multiplet in a complex biomolecule.

Link-only references for the model distinctions are the OpenStax sections on [spin splitting](https://openstax.org/books/organic-chemistry/pages/13-6-spin-spin-splitting-in-1h-nmr-spectra) and [proton equivalence](https://openstax.org/books/organic-chemistry/pages/13-7-1h-nmr-spectroscopy-and-proton-equivalence). The candidate connectivity and reporting construction here are original teaching examples.

## Integration is conditional amount information

In the stated simple proton model, normalizing each signal integral $I_i$ against the total molecular proton integral gives the proton-count fraction:

$$
f_i = \frac{I_i}{\sum_j I_j} = \frac{N_{H,i}}{N_{H,\mathrm{tot}}}, \qquad f_1 = \frac{3}{3 + 2 + 3} = \frac{3}{8} = 0.375.
$$

The first integral contributes $3/8 = 0.375$ of the total integrated proton signal. This is not automatically the mole fraction of a separate component. All three groups belong to the selected single candidate molecule. Assigning a separate material amount to each signal without accounting for proton count would triple-count the same species.

Quantitative use of NMR integration needs suitable measurement and calibration assumptions. Relaxation, pulse conditions, overlap and baseline processing can change recorded areas. Likewise, a chromatographic detector's peak area becomes an amount only through a justified response relationship. Two peaks of equal area need not represent equal amounts if their end-to-end reporting factors differ.

For the later synthetic lab, assigned peak-specific gains describe reporting channels, not different intrinsic UV absorption of enantiomers in the same achiral environment. A calibration standard and a blank can identify the stipulated linear gains and offsets. Extrapolation beyond the calibrated range or ignoring coelution would require additional evidence. This distinction connects structure identification to the observation model rather than treating analytical output as a direct molecule counter.

## Identity, stereochemistry and purity differ

Two enantiomers can have the same ordinary NMR spectrum in an achiral environment. Those shared features do not imply that they are the same stereochemical configuration. A chiral separation or a suitably chiral observation can supply different information. Even then, retention order alone does not assign R/S or positive/negative rotation without a justified comparison to characterized material.

Optical rotation can constrain enantiomeric composition when the sample is known to contain only a matched enantiomeric pair and reference response is supplied at matching conditions. Zero rotation can also occur for a meso compound or other cancellation. A compatible spectrum, an amount estimate and an enantiomeric-excess result therefore address separate claims that should be supported separately.

In the preserved amide case, a new chromatographic peak could represent the proposed amide, hydrolysis product, activation intermediate or another component. A mass signal consistent with a formula still leaves constitutional-isomer ambiguity. A diagnostic structural observation and a material balance can help distinguish hypotheses. No combination supplied here establishes a real product or a complete analytical method.

## Worked example

Compute one unsaturation unit from C₄H₈O₂. Sum synthetic integrals 3+2+3=8 and normalize the first to 3/8. For the selected ethyl ester model, identify three equivalent neighboring methyl protons for the methylene quartet, then two methylene neighbors for the terminal methyl triplet. Check connectivity against the formula and the qualitative carbonyl observation. Finally state which claims remain unresolved: absolute configuration, complete purity and quantitative amount need their own evidence.

## Common mistakes

Do not turn a compatible signal into unique identity, a normalized intramolecular integral into component mole fraction, or achiral spectra into an enantiomer assignment. State the splitting and calibration assumptions and investigate overlapping or extra components before reporting amount or purity.

## Limits of this lesson

Formula and observations are constructed teaching data. No real spectrum, detector characterization or product certification is supplied. The lesson does not provide an instrument acquisition or synthesis procedure. Original instruction has substantial AI assistance and imports no figure or dataset. The course remains partial, unreviewed and formative-only.
