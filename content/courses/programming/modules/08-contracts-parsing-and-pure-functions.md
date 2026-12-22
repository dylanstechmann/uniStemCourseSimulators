# Input contracts, parsing and pure scientific functions

**Status:** original formative instruction with substantial AI assistance. Every record and numerical parameter below is synthetic. This lesson extends the compact data-structures reading by turning an informal calculation into an explicit, testable interface. No learner code is executed by the course server.

## Learning objectives

1. Trace a small function through valid inputs, conversions and its return value.
2. Classify malformed, missing and nonfinite inputs using a stated contract.
3. Separate parsing, scientific calculation and report production without mutating raw records.

## The contract comes before the implementation

A scientific function needs more than a descriptive name. Its contract states what its arguments represent, which units they use, which values are allowed, what it returns and how failure is communicated. For a concentration derived from a synthetic mass measurement, define `concentration_mg_per_ml(mass_mg, volume_ml)` as a map $c : \mathcal{D} \to [0, \infty)$ on the explicit finite real domain

$$
\mathcal{D} = \left\{(m, V) \in \mathbb{R}^2 : 0 \le m < \infty,\; 0 < V < \infty,\; \frac{m}{V} < \infty\right\}, \qquad c(m, V) = \frac{m}{V}.
$$

Both arguments must be finite real numbers; mass is nonnegative ($m \ge 0$) and volume is strictly positive ($V > 0$). The result is mass divided by volume in $\text{mg/mL}$. A blank string is not a measured zero, and infinity ($\pm\infty$) is not a very large valid observation.

This domain reflects this exercise, rather than a universal rule about laboratory records. Some instruments report negative blank-corrected signals. Such a signal would need a different contract, with its meaning and conversion documented. Rejecting an observation and declaring a phenomenon physically impossible are different decisions. Good software makes the selected rule visible so that it can be evaluated and changed intentionally.

The following original implementation checks its domain before division. Python booleans are rejected even though they behave like integers in several numeric operations. This makes accidental flags harder to treat as measurements. The function accepts Python integers and floats only; supporting `Decimal`, array scalars or quantities would require another explicit interface.

```python
import math

def concentration_mg_per_ml(mass_mg, volume_ml):
    for value in (mass_mg, volume_ml):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("expected a Python real measurement")
        if not math.isfinite(value):
            raise ValueError("measurement must be finite")
    if mass_mg < 0 or volume_ml <= 0:
        raise ValueError("outside concentration domain")
    result = mass_mg / volume_ml
    if not math.isfinite(result):
        raise ValueError("result exceeds supported numeric range")
    return result
```

These checks do not establish measurement accuracy. They establish a predictable computational domain. A valid concentration can still be biased by a faulty balance, incorrect volume metadata or the wrong unit label. Testing division cannot validate the experimental system.

## Parsing is a separate boundary

A CSV reader normally supplies strings, so a parsing stage must distinguish an absent token from a number. It can strip surrounding whitespace, reject a blank field and then attempt numeric conversion. Tokens such as `nan` can convert successfully to floats, which is why conversion success is followed by a finite-value check. Catch the expected conversion error and attach the row identifier. Do not catch every exception and silently substitute zero: that would erase both missingness and programming failures.

Preserve the original token beside the parsed value in an audit record. At the parsing boundary, volume normalization applies an explicit unit-conversion factor $\gamma_u$ indexed by the validated unit label $u \in \{\text{uL}, \text{mL}\}$:

$$
V_{\text{mL}} = \gamma_u\,V_{\text{raw}}, \qquad \gamma_{\text{uL}} = 10^{-3}\;\frac{\text{mL}}{\mu\text{L}}, \qquad \gamma_{\text{mL}} = 1.
$$

For this example, a raw volume of `500` with unit `uL` becomes $0.500\;\text{mL}$ via division by $1000$. A volume of `0.500` with unit `mL` already has the desired scale. Unknown unit labels are quarantined rather than guessed. Unit conversion happens once at the boundary, and the computational function receives values in the units promised by its name.

Separate three stages: parse and validate a record; calculate using a pure function; serialize a report. A pure function returns a value based on its arguments without altering the original record, reading another file or choosing a global calibration invisibly. It can be called twice with the same inputs and checked against the same result. File access and timestamps belong in the surrounding pipeline, where they can be inspected independently.

## Worked example

A synthetic record reports mass $m = 1.5\;\text{mg}$ and volume $V_{\text{raw}} = 500\;\mu\text{L}$. Convert volume to $V = 0.5\;\text{mL}$, then calculate $c = 1.5 / 0.5 = 3\;\text{mg/mL}$. The equivalent record in $\text{mL}$ must give the same answer. Scaling invariants provide independent functional checks:

$$
c(\alpha m, \alpha V) = c(m, V), \qquad c(\alpha m, V) = \alpha\,c(m, V) \qquad (\forall\,\alpha > 0).
$$

Scaling both mass and volume by $\alpha = 2$ gives $3 / 1 = 3\;\text{mg/mL}$, while scaling only mass by $\alpha = 2$ doubles the result to $6\;\text{mg/mL}$; these are useful tests because they check the meaning of the calculation rather than copying its internal statements.

Suppose a six-row file has two valid records, one blank mass, one zero volume, one `nan` mass and one unknown unit. Every incoming row must be accounted for in an exact partition ledger:

$$
N_{\text{total}} = N_{\text{accepted}} + \sum_{r} N_{\text{quarantined},r} \implies 6 = 2 + (1 + 1 + 1 + 1).
$$

The declared policy accepts $N_{\text{accepted}} = 2$ rows and quarantines $4$ with distinct reasons. Computing a mean requires reporting both the accepted count and the exclusions. A report that says only “mean concentration 3” hides whether that value came from two observations or all six. Its denominator is part of the evidence.

For a separate synthetic affine calibration $y = b_0 + k_1 c$ with baseline $b_0 = 0.4\;\text{AU}$ and sensitivity slope $k_1 = 2\;\text{AU/(mg/mL)}$, inverting a reading $y = 2.4\;\text{AU}$ yields

$$
c = \frac{y - b_0}{k_1} = \frac{2.4 - 0.4}{2} = 1\;\text{mg/mL}.
$$

Applying this correction before parsing, or forgetting the baseline $b_0$, changes the scientific meaning even if the code runs without exceptions.

## Extension: contract for a finite-stock replay

Use the Earth, Moon and Mars extension in the [habitat audit lab](../../agriculture-construction-habitats/labs/habitat-audit-lab.md). A useful replay has three boundaries: the exact source bytes, the table admitted to calculation, and the report produced by the calculation. A file can have the expected fields and still be the wrong input for an archived replay. A precisely identified file can also fail a semantic check.

The reference SHA-256 of the distributed CSV is `ec984419617fc72127f8889967b484be6713ad871fa2a2be1d29d64f276fa6f1`. It refers to the file as distributed, including its line endings. Work from a copy when making changes.

In each six-hour interval $k$ for a given site, the finite-stock ledger advances stock $S_k$ with arrivals $A_k$, demand $D_k$, and reserve floor $S_{\text{floor}}$ via a pure state recurrence:

$$
S_{k+1} = \max\!\bigl(S_{\text{floor}},\; S_k + A_k - D_k\bigr), \qquad U_k = \max\!\bigl(0,\; D_k - (S_k + A_k - S_{\text{floor}})\bigr),
$$

where $U_k$ is the unmet demand in interval $k$ and total unmet demand across the horizon is $U_{\text{tot}} = \sum_k U_k$.

Write a contract for this fixture before implementing it:

1. Identify the file by a SHA-256 digest of its exact bytes. In a verification run, compare with a digest held independently of the incoming file. Then parse the same bytes you hashed under the declared UTF-8 and CSV rules.
2. Require the expected columns and exactly one row for every `(site, start_h)` combination in the exercise. Within each site check the three contiguous six-hour intervals. A missing first `initial_l` and a populated later one both violate the start-state contract. Require finite, nonnegative quantities in the four water amount columns wherever values are required.
3. Build a sorted, validated sequence. Make the ledger recurrence a pure function of that sequence and a named scenario choice. Record the policy for equality at the reserve floor and the time convention for first events. Preserve temperature missingness as a status. Distinguish an unobserved quantity from the explicit zero arrivals in the data.
4. Return per-site results in a documented order, along with the input digest, parser and model version, and scenario choice. An event time can be absent if the event never occurs in the modeled horizon. The first event at hour zero would be a different value.

Trace the following cases. State where execution stops and whether any numeric ledger should be produced.

| Input | Expected behavior |
| --- | --- |
| Correct bytes and expected digest | Validate and replay. A repeated replay with the same rules returns the same values. |
| All rows present, reordered before submission with the original expected digest | Reject at the identity check. If separately accepted as a new source with its own digest, sorting yields the same numeric ledger with different source provenance. |
| Second lunar row repeated, correctly hashed as a new file | Fail the uniqueness check for `(moon, 6)`. |
| Third Mars row's reclaimed-arrival token is blank, correctly hashed as a new file | Fail quantity validation. This cannot be reported as the baseline with $0\;\text{L}$ reclaimed. |
| Unchanged bytes replayed under the no-spare choice | Same source digest. The lunar final-interval assumption changes and the report records that choice. |

For a self-check, sketch a receipt for the baseline and for the no-spare branch. Both reference the same source digest and should show $12\;\text{L}$ and $20\;\text{L}$ lunar unmet demand respectively. A storage timestamp is optional metadata outside the reproducible values. Changing a byte tests identity checking. A duplicated row tests input semantics even when the file's digest was computed correctly. An independent hand calculation tests the model. Each check establishes a different part of the claim.

The same distinctions apply to offline drone telemetry, simulation bundles, renderer exports and cataloged research artifacts. A byte digest identifies content relative to a reference. A separate validation rule and an independently calculated expectation are needed to interpret it. This exercise uses original data and adapts no problem from [MIT OCW 2.086, Fall 2014](https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/pages/calendar/). Unit IV provides a numerical state-evolution comparison. The file identity and audit rules here are local extensions, while the ODE solver sequence is covered separately in this package.

## Common mistakes

Treating a missing token as zero changes the data. Mutating a raw dictionary in place makes later stages depend on call order. Dividing before checking volume can produce an exception without useful row context. Accepting every successful float conversion admits nonfinite values. Repeating unit conversion in two stages produces a thousand-fold ($10^3$) error. Recording only a cleaned file without exclusion reasons prevents reconstruction of the selected observations.

## Limits of this lesson

This is a small Python contract, not a general type system or a validated laboratory pipeline. Huge integers, decimal rounding, arrays, file encodings and physical quantity libraries require additional design. Selected choice questions assess tracing and decisions; numeric answers assess stated calculations. They do not execute or grade a learner's implementation, error handling or written explanation. Qualified code and subject review remain absent. The official [Python CSV documentation](https://docs.python.org/3/library/csv.html) is a link-only reference for reader behavior; its examples are not imported. The original function and synthetic records are CC BY 4.0 instructional content.
