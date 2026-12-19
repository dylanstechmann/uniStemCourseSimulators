# Case Analysis: Model Discrimination and Parameter Identifiability in Synthetic Structural Tests

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Scalar Degeneracy and Non-Uniqueness in Structural Measurements

A single scalar test outcome rarely uniquely identifies all underlying mechanical parameters of a model. Recognizing **parameter non-uniqueness** protects engineers against over-interpreting limited bench measurements:
- **Buckling $(E, K)$ degeneracy:** Measuring a single critical load $P_{\text{cr}} = \frac{\pi^2 E I}{(K L)^2}$ constrains only the ratio $E / K^2$, not $E$ and effective-length factor $K$ individually. A stiff steel strut with partially pinned ends can match the exact $P_{\text{cr}}$ of a more compliant alloy with partially clamped ends.
- **Combined-load axial/bending degeneracy:** A single axial strain gauge at $y = +c$ records $\varepsilon_0 = \frac{P}{EA} - \frac{M c}{E I}$, which admits infinitely many $(P, M)$ pairs producing the identical scalar reading.
- **Rosette missing-channel degeneracy:** Two orthogonal gauges $(\varepsilon_0, \varepsilon_{90})$ cannot determine shear strain $\gamma_{xy}$ or principal orientation $\theta_p$; substituting zero for a broken $45^\circ$ gauge creates a spurious non-zero shear distortion $\gamma_{xy} = -(\varepsilon_0 + \varepsilon_{90})$.
- **Beam deflection $(E, I, \text{shear})$ degeneracy:** A single midspan deflection $\delta$ constrains only effective bending rigidity $EI$ in Euler-Bernoulli theory, masking Timoshenko shear compliance $G A / f_s$ until span-to-depth ratio $L/h$ is varied.

## 2. Designing Orthogonal Perturbations to Break Degeneracies

Each degeneracy is broken cleanly by an **orthogonal measurement or perturbation** that shifts sensitivity ratios across competing hypotheses:
1. **Breaking $(E, K)$ buckling degeneracy:** Measure axial elongation $\delta = \frac{P L}{E A}$ or three-point bending deflection $\delta = \frac{P L^3}{48 E I}$ in the linear pre-buckling regime (which depends on $E$ and is independent of column end-fixity $K$), or vary unsupported column length $L$ across two spans.
2. **Separating axial load $P$ from bending moment $M$:** Mount paired back-to-back strain gauges at $y = +c$ and $y = -c$ on a symmetric section. Their mean $\frac{1}{2}(\varepsilon_{\text{top}} + \varepsilon_{\text{bot}}) = \frac{P}{E A}$ isolates axial force, while their half-difference $\frac{1}{2}(\varepsilon_{\text{bot}} - \varepsilon_{\text{top}}) = \frac{M c}{E I}$ isolates bending moment cleanly.
3. **Separating flexural curvature from transverse shear compliance:** Test beams at two distinct span-to-depth ratios ($L/h = 4$ vs. $L/h = 16$). Because bending deflection scales as $(L/h)^3$ while shear deflection scales as $(L/h)^1$, plotting $\delta / (P L)$ versus $(L/h)^2$ yields flexural slope $1/(4 E b)$ and shear intercept $f_s / (G A)$.

## 3. Worked Example: Resolving Buckling $(E, K)$ Non-Uniqueness

Two candidate structural models describe an unknown tubular strut ($A = 1200\text{ mm}^2$, $I = 4.00 \times 10^{-7}\text{ m}^4$, $L = 2.50\text{ m}$):
- **Model A:** Steel stiffness ($E_A = 200.0\text{ GPa}$) with ideal pin ends ($K_A = 1.00$).
- **Model B:** Composite alloy ($E_B = 128.0\text{ GPa}$) with partially restrained ends ($K_B = 0.80$).

1. **Identical buckling load:** Because $E_A / K_A^2 = 200.0 / 1.00^2 = 200.0\text{ GPa}$ and $E_B / K_B^2 = 128.0 / 0.80^2 = 200.0\text{ GPa}$, both models predict the exact same Euler critical load:
   $$P_{\text{cr}} = \frac{\pi^2 (2.00 \times 10^{11})(4.00 \times 10^{-7})}{2.50^2} = 126.33\text{ kN}.$$
2. **Orthogonal axial-tension probe ($P_{\text{ax}} = 100.0\text{ kN}$):**
   $$\delta_A = \frac{100{,}000 \times 2.50}{2.00 \times 10^{11} \times 1.20 \times 10^{-3}} = 1.042\text{ mm}, \qquad \delta_B = \frac{100{,}000 \times 2.50}{1.28 \times 10^{11} \times 1.20 \times 10^{-3}} = 1.628\text{ mm}.$$
   Measuring axial extension splits the two models by $56.3\%$, uniquely identifying $E$ and subsequently recovering $K$ from $P_{\text{cr}}$.

## 4. Scope Boundaries

Mathematical identifiability proves only whether parameters are separable within a stated algebraic model class. It establishes no laboratory accreditation, ASTM certification, ASME/AISC code compliance, or clinical/medical device qualification.
