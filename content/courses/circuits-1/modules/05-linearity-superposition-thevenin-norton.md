# Linearity, Superposition, and Thevenin/Norton Equivalents with Dependent Sources

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Homogeneity, Additivity, and Superposition

A circuit composed exclusively of linear resistors, linear dependent sources (VCCS, VCVS, CCCS, CCVS), and independent voltage or current sources obeys a linear operator system $\mathcal{L}\mathbf{x} = \mathbf{u}$, where $\mathbf{x}$ collects all unknown node voltages and branch currents and $\mathbf{u}$ collects all independent source excitations. Linearity means the operator $\mathcal{L}$ satisfies two axioms for every scalar $\alpha \in \mathbb{R}$ and admissible states $\mathbf{x}_1, \mathbf{x}_2$:
- **Homogeneity (scaling):** $\mathcal{L}(\alpha \mathbf{x}) = \alpha \mathcal{L}(\mathbf{x})$.
- **Additivity:** $\mathcal{L}(\mathbf{x}_1 + \mathbf{x}_2) = \mathcal{L}(\mathbf{x}_1) + \mathcal{L}(\mathbf{x}_2)$.

By the **superposition theorem**, whenever $\mathcal{L}$ is invertible, every node voltage and branch current in a multi-source linear network equals the algebraic sum of partial responses obtained by activating one independent source at a time while zeroing all other independent sources (replacing an independent voltage source with a $0\text{ V}$ short circuit and an independent current source with a $0\text{ A}$ open circuit). Crucially, **dependent sources must never be zeroed** during superposition: they belong to the internal linear operator $\mathcal{L}$ rather than the external forcing vector $\mathbf{u}$.

## 2. Thevenin and Norton Port Equivalents

When interest focuses on how an arbitrary linear subnetwork $\mathcal{N}$ interacts with a changing load attached across a single two-terminal port $(a, b)$, **Thévenin's theorem** and **Norton's theorem** collapse the entire interior of $\mathcal{N}$ into two scalar parameters capturing its exact affine terminal $v$–$i$ characteristic:

$$v_{ab} = V_{\text{th}} - R_{\text{th}}\,i_{ab} \qquad \Longleftrightarrow \qquad i_{ab} = I_N - \frac{v_{ab}}{R_N},$$

where $i_{ab}$ is defined exiting terminal $a$ into the external load (and returning into terminal $b$), $V_{\text{th}} = v_{\text{oc}}$ is the open-circuit port voltage ($i_{ab} = 0$), $I_N = i_{\text{sc}}$ is the short-circuit port current ($v_{ab} = 0$), and $R_{\text{th}} = R_N = V_{\text{th}} / I_N$ whenever $I_N \neq 0$.

Three complementary methods determine $R_{\text{th}}$:
1. **Zero-source passive reduction** (valid *only* when zero dependent sources exist inside $\mathcal{N}$): kill all independent sources and reduce the remaining resistors by series/parallel or $\Delta$–Y rules.
2. **Open-circuit / short-circuit ratio**: solve $v_{\text{oc}}$ and $i_{\text{sc}}$ separately and compute $R_{\text{th}} = v_{\text{oc}} / i_{\text{sc}}$ (fails if $v_{\text{oc}} = i_{\text{sc}} = 0$, e.g., a purely controlled active one-port with no independent sources).
3. **External test-source excitation** (universal): zero all internal independent sources while keeping every dependent source active, drive port $(a, b)$ with a test voltage $v_t$ (or test current $i_t$ entering terminal $a$), solve for $i_t$ (or $v_t$), and evaluate $R_{\text{th}} = v_t / i_t$.

## 3. First-Principles Derivation: Operator Superposition, Quadratic Power Non-Superposition, and Test-Source Port Equivalence

### 3.1 Operator Linearity Proof of Superposition and Quadratic Power Cross-Terms

Write the complete Modified Nodal Analysis system for a linear network driven by $K$ independent sources as

$$\mathbf{M}\mathbf{x} = \sum_{k=1}^{K} \mathbf{u}^{(k)},$$

where $\mathbf{M}$ encodes all resistor conductances, topological constraints, and linear dependent-source couplings, while $\mathbf{u}^{(k)}$ contains only the $k$-th independent source (with all other independent sources set to zero). Assuming $\mathbf{M}$ is invertible ($\det(\mathbf{M}) \neq 0$), multiplying both sides by $\mathbf{M}^{-1}$ and invoking linearity of matrix multiplication yields:

$$\mathbf{x} = \mathbf{M}^{-1}\left(\sum_{k=1}^{K} \mathbf{u}^{(k)}\right) = \sum_{k=1}^{K} \mathbf{M}^{-1}\mathbf{u}^{(k)} = \sum_{k=1}^{K} \mathbf{x}^{(k)},$$

where $\mathbf{x}^{(k)} \equiv \mathbf{M}^{-1}\mathbf{u}^{(k)}$ is precisely the solution obtained when only independent source $k$ is active and all dependent sources remain embedded inside $\mathbf{M}$.

Now evaluate the instantaneous power dissipated in a linear load resistor $R$ carrying total superposed current $i = i^{(1)} + i^{(2)}$ from two independent sources:

$$p = R\,i^2 = R\left(i^{(1)} + i^{(2)}\right)^2 = \underbrace{R\left(i^{(1)}\right)^2}_{p^{(1)}} + \underbrace{R\left(i^{(2)}\right)^2}_{p^{(2)}} + 2 R\,i^{(1)} i^{(2)}.$$

Because the quadratic functional $i \mapsto R i^2$ is **nonlinear**, the total power differs from the sum of partial powers $p^{(1)} + p^{(2)}$ by the **interference cross-term** $2 R\,i^{(1)} i^{(2)}$. Whenever $i^{(1)}$ and $i^{(2)}$ flow in the same direction, $p > p^{(1)} + p^{(2)}$ (for equal partial currents $i^{(1)} = i^{(2)}$, total power is $4 p^{(1)}$, not $2 p^{(1)}$); whenever they oppose, $p < p^{(1)} + p^{(2)}$ (and can even vanish completely if $i^{(1)} = -i^{(2)}$ while $p^{(1)} = p^{(2)} > 0$!). Always superpose linear currents or voltages first, and compute power *last* from the total response.

### 3.2 Port-Equivalence Proof of Thévenin's and Norton's Theorems via Test-Source Superposition

Connect an arbitrary (possibly even nonlinear!) external load $\mathcal{N}_{\text{ext}}$ across port $(a, b)$ of an invertible linear network $\mathcal{N}$ that may contain any combination of resistors, independent sources, and linear dependent sources (with the sole requirement that no dependent source inside $\mathcal{N}$ is controlled by a variable inside $\mathcal{N}_{\text{ext}}$, and vice versa). Suppose in the coupled equilibrium the load draws port current $i_{ab}$ out of terminal $a$ (equivalently injecting $i_{\text{ext}} = -i_{ab}$ into terminal $a$) and develops terminal voltage $v_{ab}$.

1. **Substitution step:** By the uniqueness of the solution inside $\mathcal{N}$, replacing the external load $\mathcal{N}_{\text{ext}}$ with an ideal independent current source forcing current $i_{\text{ext}} = -i_{ab}$ into terminal $a$ (and extracting $-i_{ab}$ from terminal $b$) preserves every voltage and current inside $\mathcal{N}$, including $v_{ab}$.
2. **Two-group superposition step:** Now $\mathcal{N}$ is a linear network driven by two distinct sets of independent sources: (i) all original internal independent sources inside $\mathcal{N}$, and (ii) the single external current source $i_{\text{ext}}$ at port $(a, b)$. Applying the superposition theorem proven in Section 3.1 decomposes $v_{ab}$ cleanly into two partial responses:
   $$v_{ab} = v_{ab}^{(\text{int})} + v_{ab}^{(\text{ext})}.$$
   - With $i_{\text{ext}} = 0$ (external current source replaced by an open circuit) and all internal independent sources active, the port is literally open-circuited, so $v_{ab}^{(\text{int})} \equiv v_{\text{oc}} = V_{\text{th}}$.
   - With all internal independent sources zeroed (and all dependent sources kept active inside $\mathbf{M}$) and the external test current $i_t = i_{\text{ext}}$ injected into terminal $a$, homogeneity of the linear operator $\mathbf{M}^{-1}$ guarantees that $v_{ab}^{(\text{ext})}$ is strictly proportional to $i_t$:
     $$v_{ab}^{(\text{ext})} = R_{\text{th}}\,i_t, \qquad R_{\text{th}} \equiv \left.\frac{v_t}{i_t}\right|_{\text{indep}=0}.$$
3. **Affine synthesis:** Substituting $i_t = i_{\text{ext}} = -i_{ab}$ yields the exact **Thévenin port law** for every possible external load:
   $$v_{ab} = V_{\text{th}} - R_{\text{th}}\,i_{ab}.$$
   Whenever $R_{\text{th}} \neq 0$, solving for $i_{ab}$ produces the dual **Norton port law** $i_{ab} = V_{\text{th}}/R_{\text{th}} - v_{ab}/R_{\text{th}} = I_N - v_{ab}/R_N$. Repeating the proof by substituting an independent voltage source $v_{\text{ext}} = v_{ab}$ directly proves Norton's theorem even in the degenerate case $R_{\text{th}} \to \infty$ (pure current source where Thévenin does not exist), while the current-source substitution covers $R_{\text{th}} = 0$ (pure voltage source where Norton does not exist).

### 3.3 Dependent-Source Port Impedance and Negative Resistance

Why can $R_{\text{th}} = v_t / i_t$ become zero or strictly **negative** when dependent sources reside inside $\mathcal{N}$? Recall from Section 4.1 of Module 3 that for a passive network with zero independent sources, Tellegen's theorem requires the test source's delivered power to equal total internal resistor dissipation: $v_t i_t = \sum G_b v_b^2 > 0$, forcing $R_{\text{th}} = v_t / i_t > 0$. Once active dependent sources are present, however, Tellegen's theorem becomes

$$v_t i_t = \sum_{b \in \text{resistors}} G_b v_b^2 + \sum_{d \in \text{dependent}} p_d.$$

If internal controlled-source feedback supplies more power than internal resistors dissipate ($\sum p_d < -\sum G_b v_b^2$), then $v_t i_t < 0$, meaning a positive test voltage $v_t > 0$ causes current $i_t < 0$ to flow *out* of terminal $a$ back into the test source, giving $R_{\text{th}} = v_t / i_t < 0$! Far from being a mathematical error, negative incremental port resistance models active negative-impedance converters (NICs) and oscillator energy-replenishment stages—and warns that connecting a passive load with $R_L < |R_{\text{th}}|$ creates a destabilizing negative total loop resistance.

## 4. Quantitative Scaling and Regime Comparison

| One-Port Class | $(V_{\text{th}}, R_{\text{th}}, I_N)$ Existence | Valid $R_{\text{th}}$ Method | Port $v_{ab}(i_{ab})$ Behavior | Physical / Stability Interpretation |
| --- | --- | --- | --- | --- |
| Passive linear network | $R_{\text{th}} > 0$; both Thévenin & Norton exist | All three (passive reduction, $v_{\text{oc}}/i_{\text{sc}}$, $v_t/i_t$) | Strictly downward-sloping line ($dv_{ab}/di_{ab} = -R_{\text{th}} < 0$) | Unconditionally passive; dissipates net energy at port |
| Ideal voltage port | $R_{\text{th}} = 0$; Thévenin only ($I_N \to \infty$) | Test current $i_t \implies v_t = 0$ | Horizontal line $v_{ab} = V_{\text{th}}$ | Regulated voltage rail; cannot be short-circuited |
| Ideal current port | $R_{\text{th}} \to \infty$; Norton only ($V_{\text{th}} \to \infty$) | Test voltage $v_t \implies i_t = 0$ | Vertical line $i_{ab} = I_N$ | Constant-current driver; cannot be open-circuited |
| Active feedback ($0 < R_{\text{th}} < R_{\text{passive}}$) | Both exist; $R_{\text{th}} > 0$ | $v_{\text{oc}}/i_{\text{sc}}$ or $v_t/i_t$ (never passive reduction!) | Flatter downward slope | Active buffering lowers output impedance |
| Pure dependent network (no indep. sources) | $V_{\text{th}} = 0$, $I_N = 0$, finite $R_{\text{th}}$ | Test source $v_t/i_t$ *only* ($v_{\text{oc}}/i_{\text{sc}} = 0/0$) | Line through origin $v_{ab} = -R_{\text{th}} i_{ab}$ | Active impedance synthesizer (e.g., gyrator / NIC) |
| Active negative resistance ($R_{\text{th}} < 0$) | Both exist algebraically | Test source $v_t/i_t$ or $v_{\text{oc}}/i_{\text{sc}}$ | Upward-sloping line ($dv_{ab}/di_{ab} > 0$) | Delivers energy into port; unstable if $R_L + R_{\text{th}} \le 0$ |

## 5. Worked Example: Thévenin Equivalent with Dependent Source

Consider a synthetic active one-port network between terminals $(a, b)$: an independent voltage source $V_s = 12.0\text{ V}$ drives $R_1 = 6.00\ \Omega$ into node $a$, resistor $R_2 = 12.0\ \Omega$ connects $a$ to $b$, and a VCCS of value $g_m v_a$ (with $g_m = 0.0500\text{ S}$) injects current *from* $b$ *into* node $a$, where $v_a = v_{ab}$.

1. **Open-circuit voltage $V_{\text{th}} = v_{ab}$ (at $i_{ab} = 0$):**
   Writing KCL leaving node $a$:
   $$\frac{v_{ab} - 12.0}{6.00} + \frac{v_{ab}}{12.0} - 0.0500\,v_{ab} = 0.$$
   Multiplying through by $12.0\ \Omega$ collects terms:
   $$2(v_{ab} - 12.0) + v_{ab} - 0.600\,v_{ab} = 0 \implies 2.40\,v_{ab} = 24.0 \implies V_{\text{th}} = 10.0\text{ V}.$$
2. **Test-source $R_{\text{th}}$ (kill $V_s \to 0\text{ V}$, keep VCCS active, apply $v_t$ at $a$–$b$):**
   KCL entering node $a$ from the test source equals currents leaving through $R_1, R_2$, minus VCCS injection:
   $$i_t = \frac{v_t}{6.00} + \frac{v_t}{12.0} - 0.0500\,v_t = v_t\left(\frac{1}{6.00} + \frac{1}{12.0} - 0.0500\right) = 0.200\,v_t,$$
   giving $R_{\text{th}} = v_t / i_t = 1 / 0.200 = 5.00\ \Omega$, and Norton current $I_N = V_{\text{th}} / R_{\text{th}} = 10.0 / 5.00 = 2.00\text{ A}$.
3. **Check active negative-resistance threshold:** Notice that without the VCCS ($g_m = 0$), passive resistance is $6.00 \parallel 12.0 = 4.00\ \Omega$; the VCCS *increases* $R_{\text{th}}$ here because positive current injection reduces net test current $i_t$! Raising $g_m$ to $0.250\text{ S}$ drives $G_{\text{port}} = 0.250 - 0.250 = 0$ ($R_{\text{th}} \to \infty$), and for $g_m > 0.250\text{ S}$ the port exhibits negative Thévenin resistance $R_{\text{th}} < 0$.

## 6. Model Breakdown, Bench Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Bench Confounders

1. **Non-superposition in nonlinear components:** Diodes, LEDs, varistors, and bipolar junctions obey exponential $i$–$v$ laws ($i = I_S(e^{v/V_T} - 1)$) that violate homogeneity and additivity; linear Thévenin reduction applies *only* to the linear network surrounding a nonlinear element (to construct a load-line equation) or to small-signal linearized increments around a DC bias point.
2. **Never hard-short a physical power rail to measure $I_N$:** Although $I_N = i_{\text{sc}}$ is exact in linear theory, physically shorting a real bench supply or battery triggers thermal current limiting, blown fuses, or destructive heating. Practical bench characterization extracts $(V_{\text{th}}, R_{\text{th}})$ safely from two distinct finite loads $(R_{L,1}, R_{L,2})$ via $R_{\text{th}} = \frac{V_{L,1} - V_{L,2}}{I_{L,2} - I_{L,1}}$.
3. **Internal power non-equivalence:** Thévenin and Norton equivalents preserve *only* external port $v_{ab}, i_{ab}$ and power delivered to the external load. Internal quiescent dissipation is not conserved—for instance, an open-circuited Norton equivalent dissipates $I_N^2 R_N$ continuously inside $R_N$ even when the original circuit draws zero quiescent power.
4. **Cross-port dependent coupling violation:** If a dependent source inside $\mathcal{N}$ senses a current or voltage inside the load $\mathcal{N}_{\text{ext}}$, the two subnetworks cannot be decoupled into an independent Thévenin port equivalent.

### 6.2 Scope Boundaries

All active one-port models above are linear, unconstrained synthetic teaching abstractions. Two-port $z/y/h/ABCD$ matrices, transistor small-signal biasing, physical oscillator startup design, UL/IEC short-circuit safety testing, and live mains probing are explicitly excluded.
