# Data structures, units, and reproducible code

Scientific code is easier to trust when its inputs, assumptions and outputs are explicit. A data structure should preserve how a measurement was obtained, not just its numeric value. A vector can store repeated measurements, while a record or dictionary can keep each value beside its sample, treatment, donor, batch and unit. If those fields are separated or their order is unclear, a correct formula can still produce a mislabeled result.

## Put units and validity in the data contract

A data contract states what inputs a function accepts and what its result means. It should specify units, allowed ranges, shape, missing-value rules and transformations. Formally, a concentration calculation maps a strictly bounded input domain to a nonnegative physical quantity:

$$
c(m, V) = \frac{m}{V}, \qquad (m, V) \in \mathcal{D} = \left\{(m, V) \in \mathbb{R}^2 : 0 \le m < \infty,\; 0 < V < \infty\right\}.
$$

Missing is not zero: replacing an absent measurement with zero changes the dataset and its meaning. If $k$ missing entries out of $n$ observations are silently replaced with $0$ while the $n - k$ observed entries have sample mean $\bar{x}_{\text{obs}}$, the corrupted mean shifts systematically by

$$
\bar{x}_{\text{imputed}} = \frac{1}{n}\sum_{i=1}^{n-k} x_i = \left(1 - \frac{k}{n}\right)\bar{x}_{\text{obs}}, \qquad \Delta\bar{x} = \bar{x}_{\text{imputed}} - \bar{x}_{\text{obs}} = -\frac{k}{n}\,\bar{x}_{\text{obs}}.
$$

Likewise, silently accepting a negative mass ($m < 0$), zero volume ($V = 0$) or unknown unit can turn a pipeline error into a plausible-looking number.

For example, suppose a sample contains $m = 1.5\;\text{mg}$ of material in $V_{\text{raw}} = 500\;\mu\text{L}$. Convert volume using the exact dimensional scaling factor $\gamma_{\mu\text{L}\to\text{mL}} = 10^{-3}\;\text{mL}/\mu\text{L}$ before dividing:

$$
V_{\text{mL}} = 500\;\mu\text{L} \times \frac{1\;\text{mL}}{1000\;\mu\text{L}} = 0.5\;\text{mL}, \qquad c = \frac{1.5\;\text{mg}}{0.5\;\text{mL}} = 3\;\text{mg/mL}.
$$

Dividing by the raw number $500$ would produce $0.003\;\text{mg}/\mu\text{L}$, a value off by a factor of $10^3$ if reported as $\text{mg/mL}$. Keeping the input unit beside each measurement makes that conversion visible and reviewable.

## Prefer small pure functions

A pure function has explicit inputs and returns an output without changing its arguments, reading hidden global state or printing in place of returning a result. Identical inputs then produce identical outputs, so a test can compare a hand-calculated case with the returned value. Parsing, validation, unit conversion and calculation can be separate steps composed as a deterministic pipeline,

$$
y = (f_{\text{calc}} \circ f_{\text{convert}} \circ f_{\text{validate}} \circ f_{\text{parse}})(r_{\text{raw}}),
$$

each with a narrow purpose and clear failure behavior. Moreover, concentration obeys scale-invariance (homogeneity of degree zero): for any positive factor $\alpha > 0$, $c(\alpha m, \alpha V) = (\alpha m)/(\alpha V) = c(m, V)$, which provides an independent algebraic invariant for testing.

For the example above, a concentration function could accept `mass_mg` and `volume_uL`, reject non-finite or out-of-range values, convert microlitres to millilitres, and return `mass_mg / volume_mL`. A hand-checkable test should confirm that $1.5\;\text{mg}$ and $500\;\mu\text{L}$ return $3\;\text{mg/mL}$. Separate tests should exercise zero volume, negative mass and missing input. The function should not modify the raw record or silently substitute a default.

## Preserve provenance

Keep raw input files unchanged and write cleaned or summarized data as a derived artifact. Record the input identity, code version, parameters, unit conversions and relevant software environment so another analyst can reproduce the path from observations to result. If a procedure uses randomness, record the seed and generator as part of that record; a seed helps reproduce a run but does not make an unsuitable method valid.

Use array or table axes deliberately. State whether rows are samples and columns are features — representing a data matrix as $X \in \mathbb{R}^{N \times P}$ with $N$ samples and $P$ features — and preserve identifiers when filtering or sorting. Shape checks (verifying $\operatorname{shape}(X) = (N, P)$ rather than $(P, N)$) can catch an accidental transpose whenever $N \ne P$, but they do not prove that sample labels align. Before reporting a summary, check row counts, rejected-record reasons, units and a few values against independent calculations.

These practices make a result auditable, not automatically correct. The example is a constructed unit conversion; it supplies no real assay data, validated protocol or evidence about biological samples. Later lessons develop explicit input contracts, parsing and testing in more detail.
