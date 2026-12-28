# Verification & Validation: Method of Manufactured Solutions (MMS), Richardson Extrapolation & Grid Convergence Index (GCI)

## Learning aims

A visually crisp 3D stress plot or colorful CFD velocity streamline is scientifically worthless until two orthogonal questions are answered quantitatively: **Verification** (*"Are we solving the mathematical equations right?"*) and **Validation** (*"Are we solving the right mathematical equations for physical reality?"*)! Conflating the two—for example, tuning a turbulence constant on a coarse unconverged mesh until it accidentally matches one wind-tunnel data point—produces catastrophic cancellation of discretization error against modeling error that collapses the moment geometry or flow speed changes!

Anchored in ASME V&V 20 and Roache's grid-convergence methodology, this module separates **code verification**, **solution verification**, and **physical validation**, implements the **Method of Manufactured Solutions (MMS)** to test whether a solver reproduces its exact formal convergence order $p$, derives **three-grid monotonic convergence classification ($R_{\mathrm{conv}}$)**, **observed order of accuracy ($p_{\mathrm{obs}}$)**, and **Richardson continuum extrapolation ($f_{\mathrm{ext}}$)**, and quantifies fine-grid discretization uncertainty using the **Grid Convergence Index ($\mathrm{GCI}_{\mathrm{fine}}$)** while flagging when re-entrant singularities or oscillatory grids break the asymptotic range.

## Verification versus validation and the Method of Manufactured Solutions (MMS)

Modern computational science enforces a strict three-tier hierarchy before any simulation informs an engineering decision:

1. **Code Verification:** Mathematical confirmation that the solver source code contains zero bugs in discretization, boundary assembly, or linear algebra and achieves its theoretical formal order of accuracy $p$ as $h \to 0$. Because exact analytical solutions rarely exist for complex nonlinear 3D PDEs, code verification deploys the **Method of Manufactured Solutions (MMS)**! Instead of trying to solve $\mathcal{L}(u) = f$ for $u$, work **backwards**:
   - Choose a smooth, nontrivial, infinitely differentiable analytical **manufactured function** $u_M(x, y, z, t)$ (never a low-degree polynomial that the element reproduces trivially—use trigonometric, exponential, or mixed polynomials with non-zero higher derivatives!).
   - Apply the exact continuous PDE operator $\mathcal{L}$ analytically to manufacture the exact matching source term $f_M = \mathcal{L}(u_M)$ and exact boundary values $g_M = u_M|_{\partial\Omega}$.
   - Feed $f_M$ and $g_M$ into the FEA/CFD code on a sequence of refined meshes ($h_3 > h_2 > h_1$) and confirm that the exact numerical error $\|u_h - u_M\|$ decays strictly as $C h^p$! Notice that $u_M$ does NOT need to represent a physically realizable experiment—MMS is a pure mathematical audit of code correctness!
2. **Solution Verification:** Quantitative estimation of numerical discretization, iterative, and round-off errors on a specific engineering problem whose exact solution is unknown—accomplished via iterative residual tightening and systematic three-grid **Richardson extrapolation / GCI**!
3. **Physical Validation:** Quantitative comparison of **verified** simulation outputs (carrying explicit numerical GCI error bars $u_{\mathrm{num}}$ plus input parameter uncertainty $u_{\mathrm{input}}$) against independent experimental benchmark measurements (carrying experimental uncertainty $u_{\mathrm{exp}}$), separating modeling error from numerical discretization error!

| V&V Activity | Core Question Answered | Primary Quantitative Tool | Requires Physical Experiment? |
|---|---|---|---|
| **Code Verification** | Does the software implement the PDE bug-free? | Method of Manufactured Solutions (MMS), exact $O(h^p)$ check | No (pure mathematics) |
| **Solution Verification** | How large is the numerical error on this mesh? | Iterative residual check + 3-grid Richardson / GCI | No (grid refinement study) |
| **Physical Validation** | Does the mathematical model represent reality? | Comparison error $E = S - D$ vs. combined $u_{\mathrm{val}}$ | **Yes** (independent benchmark data) |

## Derivation: three-grid convergence ratio, Richardson extrapolation, and Roache GCI

Assume a target engineering functional $f(h)$ (such as peak von Mises stress, drag coefficient, or Nusselt number) lies inside the smooth **asymptotic convergence range** on three systematically refined grids with uniform refinement ratio $r_g = h_2 / h_1 = h_3 / h_2 > 1$ (fine $h_1 <$ medium $h_2 <$ coarse $h_3$):

$$
f(h) = f_{\mathrm{exact}} + C\,h^p + O\!\left(h^{p+1}\right).
$$

### 1. Monotonicity check ($R_{\mathrm{conv}}$) and observed order of accuracy ($p_{\mathrm{obs}}$)

Form the consecutive grid differences $\varepsilon_{32} = f_3 - f_2$ and $\varepsilon_{21} = f_2 - f_1$. Neglecting $O(h^{p+1})$ terms gives $\varepsilon_{21} = C h_1^p (r_g^p - 1)$ and $\varepsilon_{32} = C h_2^p (r_g^p - 1) = r_g^p\,\varepsilon_{21}$. Their **convergence ratio** $R_{\mathrm{conv}} = \varepsilon_{21} / \varepsilon_{32}$ immediately classifies grid behavior:
- **$0 < R_{\mathrm{conv}} < 1$:** **Monotonic convergence** (asymptotic Richardson extrapolation and GCI apply cleanly!).
- **$R_{\mathrm{conv}} < 0$:** **Oscillatory convergence** (solution alternates sign around limit; standard GCI does not directly apply without wider bracketing).
- **$R_{\mathrm{conv}} \ge 1$:** **Divergent refinement** (mesh is outside the asymptotic range OR a geometric corner stress singularity causes $f(h) \to \infty$ as $h \to 0$—Richardson extrapolation is strictly INVALID!).

When monotonic convergence holds ($0 < R_{\mathrm{conv}} < 1$), taking logarithms of $|\varepsilon_{32} / \varepsilon_{21}| = r_g^{p_{\mathrm{obs}}}$ yields the exact **observed order of accuracy** (for constant $r_g$):

$$
p_{\mathrm{obs}} = \frac{\ln\!\left(\left|\varepsilon_{32} / \varepsilon_{21}\right|\right)}{\ln(r_g)}.
$$

### 2. Richardson continuum extrapolation ($f_{\mathrm{ext}}$) and Grid Convergence Index ($\mathrm{GCI}_{\mathrm{fine}}$)

Eliminating the leading error constant $C$ between $f_1 = f_{\mathrm{exact}} + C h_1^p$ and $f_2 = f_{\mathrm{exact}} + C (r_g h_1)^p$ yields the higher-order **Richardson extrapolated continuum estimate** $f_{\mathrm{ext}}$:

$$
f_{\mathrm{ext}} = f_1 + \frac{f_1 - f_2}{r_g^{p_{\mathrm{obs}}} - 1}.
$$

Because $f_{\mathrm{ext}}$ cancels the leading $O(h^p)$ error term, the relative difference $|f_{\mathrm{ext}} - f_1| / |f_1| = |f_1 - f_2| / [|f_1|(r_g^{p_{\mathrm{obs}}} - 1)]$ estimates the fractional discretization error on the fine grid! Recognizing that higher-order truncated terms and imperfect asymptotic behavior mean raw Richardson error is only a $50\%$ confidence estimate, Patrick Roache multiplied it by a conservative **safety factor $F_s$** ($F_s = 1.25$ for verified three-grid studies; $F_s = 3.0$ for unverified two-grid studies where $p$ must be assumed!) to define the standardized **Grid Convergence Index ($\mathrm{GCI}_{\mathrm{fine}}$)**:

$$
\mathrm{GCI}_{\mathrm{fine}}\ (\%) = 100\,\frac{F_s\,|f_1 - f_2|}{|f_1|\left(r_g^{p_{\mathrm{obs}}} - 1\right)}.
$$

Always verify two subtle pitfalls before signing off a GCI table: (1) iterative solver residuals MUST be driven at least two orders of magnitude tighter than $|f_1 - f_2|$ so algebraic iteration error does not masquerade as mesh convergence, and (2) geometric refinement ratio should satisfy $r_g \ge 1.3$ so grid differences stay cleanly above round-off and iterative noise!

## Fully worked example

Execute an MMS source-term derivation alongside a complete three-grid monotonic Richardson extrapolation and Roache GCI audit, plus second-order $e_h \propto h^2$ convergence verification.

1. **Method of Manufactured Solutions (MMS) source term for 1D steady conduction:**
   Consider $-k\,u''(x) = f_M(x)$ with thermal conductivity $k = 20.0\ \mathrm{W/(m\cdot K)}$ and smooth manufactured temperature profile $u_M(x) = 10.0\,x(1 - x)\ \mathrm{K}$ on $[0, 1\ \mathrm{m}]$. Differentiating twice gives $u_M'(x) = 10.0(1 - 2x)$ and $u_M''(x) = -20.0\ \mathrm{K/m^2}$:

$$
f_M(x) = -k\,u_M''(x) = -(20.0)(-20.0) = +400.0\ \mathrm{W/m^3}.
$$

   *(Check variant: increasing conductivity to $k = 35.0\ \mathrm{W/(m\cdot K)}$ with the same manufactured profile yields $f_M = 700.0\ \mathrm{W/m^3}$.)* Feeding $f_M = 400.0\ \mathrm{W/m^3}$ and $u(0) = u(1) = 0$ into a linear $P_1$ FEA code must yield $L^2$ error decaying strictly at $O(h^2)$!

2. **Three-grid monotonicity ratio, observed order, Richardson extrapolation, and GCI:**
   Three uniformly refined meshes ($r_g = 2.00$) of the Capstone `R_MP_1` cold plate report peak von Mises stress $f_3 = 96.80\ \mathrm{MPa}$ (coarse), $f_2 = 101.60\ \mathrm{MPa}$ (medium), and $f_1 = 102.80\ \mathrm{MPa}$ (fine), with three-grid safety factor $F_s = 1.25$:
   - Consecutive differences: $\varepsilon_{32} = 96.80 - 101.60 = -4.80\ \mathrm{MPa}$, $\varepsilon_{21} = 101.60 - 102.80 = -1.20\ \mathrm{MPa}$.
   - Convergence ratio: $R_{\mathrm{conv}} = (-1.20)/(-4.80) = 0.2500 \in (0, 1)$ (strict monotonic convergence!).
   - Observed order of accuracy:

$$
p_{\mathrm{obs}} = \frac{\ln(|{-4.80}/{-1.20}|)}{\ln(2.00)} = \frac{\ln(4.00)}{\ln(2.00)} = 2.000\ (\text{exact 2nd order!}).
$$

   - Richardson extrapolated continuum stress:

$$
f_{\mathrm{ext}} = 102.80 + \frac{102.80 - 101.60}{2.00^{2.00} - 1} = 102.80 + \frac{1.20}{3.00} = 103.20\ \mathrm{MPa}.
$$

   - Fine-grid Roache Grid Convergence Index:

$$
\mathrm{GCI}_{\mathrm{fine}} = 100\,\frac{1.25 \times |102.80 - 101.60|}{102.80 \times (2.00^{2.00} - 1)} = 100\,\frac{1.50}{308.40} = 0.4864\%.
$$

3. **Asymptotic $O(h^2)$ discretization error scaling across $h = 1.0, 2.0, 4.0\ \mathrm{mm}$:**
   A second-order thermal FVM solver verified via MMS reports discretization error $e_h = C h^2$ with $C = 0.25\ \mathrm{K/mm^2}$, producing $e(1.0) = 0.25\ \mathrm{K}$, $e(2.0) = 1.00\ \mathrm{K}$, and $e(4.0) = 4.00\ \mathrm{K}$—a clean $4\times$ error drop per halving of $h$! And checking a companion three-grid stress triplet ($f_3 = 180.0$, $f_2 = 192.0$, $f_1 = 195.0\ \mathrm{MPa}$) gives $R_{\mathrm{conv}} = (-3.0)/(-12.0) = 0.2500$, confirming clean monotonic second-order behavior before trusting the fine-grid result.

## Regimes, assumptions, and non-operational scope boundaries

Richardson extrapolation and GCI strictly fail at unfilleted sharp re-entrant corners or point loads where linear elasticity predicts an infinite theoretical stress singularity ($R_{\mathrm{conv}} > 1$ as $h \to 0$, demonstrated directly in Virtual Lab row `MG5`, Module 13!), across moving shock discontinuities where TVD limiters drop locally to first order, and whenever unstructured remeshing changes grid topology non-uniformly without constant effective $r_g = (N_1/N_2)^{1/d}$. Crucially, achieving $\mathrm{GCI}_{\mathrm{fine}} < 0.5\%$ verifies ONLY numerical accuracy of the chosen equations—it NEVER validates missing physics! All V&V exercises in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no ASME V&V regulatory certification, no Professional Engineer (PE) design stamp, no ASME BPVC/nuclear approval, no FAA/EASA flight certification, no university academic credit, and no HR credentialing**.
