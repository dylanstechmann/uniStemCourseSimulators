# Addition of Angular Momenta and Clebsch–Gordan Coupling

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.5.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Why Coupled Bases Appear

When two independent angular-momentum subsystems—two spins, an orbital angular momentum and a spin, or two orbiting particles—are described together, the state space is the tensor product $\mathcal{H}_1 \otimes \mathcal{H}_2$. If subsystem 1 has angular-momentum quantum number $j_1$ and subsystem 2 has $j_2$, the **uncoupled basis** consists of the product kets $|j_1, m_1\rangle \otimes |j_2, m_2\rangle$, where $m_1 \in \{-j_1, \ldots, j_1\}$ and $m_2 \in \{-j_2, \ldots, j_2\}$. This basis diagonalizes the four mutually commuting operators

$$\hat{J}_1^2,\quad \hat{J}_2^2,\quad \hat{J}_{1z},\quad \hat{J}_{2z},$$

and its dimension is $(2j_1+1)(2j_2+1)$. The uncoupled basis is natural when the subsystems interact weakly with each other and with separate external fields, because each $m_i$ is a good projection quantum number.

Most physical interactions—spin–orbit coupling, exchange interactions, hyperfine coupling, and total magnetic responses—depend on the **total angular momentum**

$$\hat{\mathbf{J}} = \hat{\mathbf{J}}_1 + \hat{\mathbf{J}}_2, \qquad \hat{J}^2 = \hat{J}_1^2 + \hat{J}_2^2 + 2\,\hat{\mathbf{J}}_1\cdot\hat{\mathbf{J}}_2.$$

Because $\hat{\mathbf{J}}_1\cdot\hat{\mathbf{J}}_2$ is not diagonal in the uncoupled basis, a Hamiltonian built from $\hat{J}^2$ is easier to diagonalize in the **coupled basis** $|j_1, j_2; j, m\rangle$, which diagonalizes

$$\hat{J}_1^2,\quad \hat{J}_2^2,\quad \hat{J}^2,\quad \hat{J}_z.$$

The total projection $m = m_1 + m_2$ is conserved by the coupling, so only product states with the same sum $m_1+m_2$ mix. The possible total quantum numbers follow the triangle rule

$$|j_1 - j_2| \le j \le j_1 + j_2,$$

with $j$ advancing in integer steps. The coupled-basis dimension count reproduces the product-space dimension exactly:

$$\sum_{j=|j_1-j_2|}^{j_1+j_2} (2j+1) = (2j_1+1)(2j_2+1).$$

For two spin-$1/2$ particles this reads $3 + 1 = 4$; for $\ell = 1$ coupled to $s = 1/2$ it reads $4 + 2 = 6$; and for two spin-$1$ particles it reads $5 + 3 + 1 = 9$. For $j_1 = 2$ and $j_2 = 3/2$, the allowed total quantum numbers are $j = 1/2, 3/2, 5/2, 7/2$ with dimensions $2, 4, 6, 8$, and $2 + 4 + 6 + 8 = 20 = 5 \times 4$, matching $(2j_1+1)(2j_2+1)$. The general sum rule is therefore a practical bookkeeping check on any coupling calculation.

## 2. Clebsch–Gordan Expansion and Orthogonality

Each coupled state is a linear combination of product states with the same total projection:

$$|j_1, j_2; j, m\rangle = \sum_{m_1 + m_2 = m} C^{j_1 j_2 j}_{m_1 m_2}\, |j_1, m_1\rangle \otimes |j_2, m_2\rangle.$$

The coefficients $C^{j_1 j_2 j}_{m_1 m_2} = \langle j_1, m_1; j_2, m_2 | j_1, j_2; j, m\rangle$ are the **Clebsch–Gordan (CG) coefficients**. They depend only on the angular-momentum algebra, not on the radial wavefunctions or interaction strengths. By convention they are chosen real, and the highest-weight state is fixed by

$$|j_1, j_2; j_1+j_2, j_1+j_2\rangle = |j_1, j_1\rangle \otimes |j_2, j_2\rangle.$$

Lower-weight states are generated with the total lowering operator $\hat{J}_- = \hat{J}_{1-} + \hat{J}_{2-}$ and then orthogonalized against the states belonging to smaller $j$. This construction fixes the relative signs of the coefficients.

Three checks should accompany every CG expansion. First, **normalization**: for each coupled state,

$$\sum_{m_1+m_2=m} \left|C^{j_1 j_2 j}_{m_1 m_2}\right|^2 = 1.$$

Second, **orthogonality**: coupled states with different $(j,m)$ are orthogonal, and states with the same $j$ but different $m$ are automatically orthogonal because they have different total projection. Third, **completeness**: the coupled states span the same tensor-product space as the product states, so the total count of orthonormal states must agree.

Selection rules follow immediately. The projection rule $m_1 + m_2 = m$ forbids every product component whose projections do not sum to $m$. In addition, the ladder construction shows that $C^{j_1 j_2 j}_{m_1 m_2}$ vanishes unless $|j_1-j_2| \le j \le j_1+j_2$ and unless the triangle inequalities are satisfied by the three angular momenta involved. A frequent mistake is to assume that a coupled state with $j = j_1 + j_2$ is always a single product state; that is true only at the stretched weights $m = \pm j$.

## 3. Two Spin-1/2 Particles: Singlet and Triplet

The simplest nontrivial coupling combines two spin-$1/2$ particles, with $j_1 = j_2 = s = 1/2$. The allowed total spins are $S = 1$ (triplet, three states) and $S = 0$ (singlet, one state). Writing $|\uparrow\rangle$ and $|\downarrow\rangle$ for the single-particle $m_s = +1/2$ and $-1/2$ eigenstates, the normalized expansions are

$$|1, +1\rangle = |\uparrow\uparrow\rangle,$$

$$|1, 0\rangle = \frac{1}{\sqrt{2}}\left(|\uparrow\downarrow\rangle + |\downarrow\uparrow\rangle\right),$$

$$|1, -1\rangle = |\downarrow\downarrow\rangle,$$

$$|0, 0\rangle = \frac{1}{\sqrt{2}}\left(|\uparrow\downarrow\rangle - |\downarrow\uparrow\rangle\right).$$

The triplet states are symmetric under exchange of the two particles, while the singlet is antisymmetric. Normalization is immediate: each coefficient squared sums to $1/2 + 1/2 = 1$ for the mixed states and to $1$ for the stretched states. Orthogonality between $|1,0\rangle$ and $|0,0\rangle$ is also explicit:

$$\langle 1,0 | 0,0 \rangle = \frac{1}{2}\left(\langle\uparrow\downarrow|\uparrow\downarrow\rangle - \langle\downarrow\uparrow|\downarrow\uparrow\rangle\right) = \frac{1}{2}(1 - 1) = 0.$$

The total spin operator satisfies

$$\hat{\mathbf{S}}^2 = \hat{S}_1^2 + \hat{S}_2^2 + 2\hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2 = \frac{3}{2}\hbar^2 + 2\hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2.$$

Therefore the exchange operator combination $\hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2$ has eigenvalues $\hbar^2/4$ on the triplet ($S=1$) and $-3\hbar^2/4$ on the singlet ($S=0$). These two values are the algebraic origin of singlet–triplet energy shifts in exchange-coupled two-electron systems.

Measurement probabilities in the singlet are also instructive. Measuring the $z$-component of spin 1 alone yields $+\hbar/2$ with probability $1/2$ and $-\hbar/2$ with probability $1/2$, but the two particles are perfectly anti-correlated: the joint outcome $(+\hbar/2,+\hbar/2)$ has probability zero, and likewise for $(-\hbar/2,-\hbar/2)$. In the triplet state $|1,0\rangle$, the joint $z$-outcomes are likewise always opposite, while in $|1,+1\rangle$ both particles are certainly $+\hbar/2$. Distinguishing total-spin correlations from single-particle marginals is essential when interpreting coupled-basis measurement questions.

## 4. Coupling Orbital Angular Momentum $\ell = 1$ with Spin $s = 1/2$

For a $p$-electron with orbital angular momentum $\ell = 1$ and spin $s = 1/2$, the product space has dimension $(2\ell+1)(2s+1) = 3 \times 2 = 6$. The allowed total angular momenta are $j = 3/2$ (four states) and $j = 1/2$ (two states), and again $4 + 2 = 6$. The stretched state is fixed as

$$\left|\tfrac{3}{2}, \tfrac{3}{2}\right\rangle = |1,1\rangle \otimes |\uparrow\rangle.$$

Applying the total lowering operator $\hat{J}_- = \hat{L}_- + \hat{S}_-$ and normalizing gives

$$\left|\tfrac{3}{2}, \tfrac{1}{2}\right\rangle = \sqrt{\frac{2}{3}}\,|1,0\rangle\otimes|\uparrow\rangle + \sqrt{\frac{1}{3}}\,|1,1\rangle\otimes|\downarrow\rangle.$$

The orthogonal combination with the same $m = 1/2$ is the $j = 1/2$ state:

$$\left|\tfrac{1}{2}, \tfrac{1}{2}\right\rangle = \sqrt{\frac{1}{3}}\,|1,0\rangle\otimes|\uparrow\rangle - \sqrt{\frac{2}{3}}\,|1,1\rangle\otimes|\downarrow\rangle.$$

Checking orthogonality directly gives

$$\left\langle \tfrac{3}{2},\tfrac{1}{2} \middle| \tfrac{1}{2},\tfrac{1}{2} \right\rangle = \sqrt{\frac{2}{3}}\sqrt{\frac{1}{3}} - \sqrt{\frac{1}{3}}\sqrt{\frac{2}{3}} = 0,$$

and each state is normalized because $2/3 + 1/3 = 1$. The negative-sign states follow by symmetry:

$$\left|\tfrac{3}{2}, -\tfrac{1}{2}\right\rangle = \sqrt{\frac{2}{3}}\,|1,0\rangle\otimes|\downarrow\rangle + \sqrt{\frac{1}{3}}\,|1,-1\rangle\otimes|\uparrow\rangle,$$

$$\left|\tfrac{1}{2}, -\tfrac{1}{2}\right\rangle = \sqrt{\frac{1}{3}}\,|1,0\rangle\otimes|\downarrow\rangle - \sqrt{\frac{2}{3}}\,|1,-1\rangle\otimes|\uparrow\rangle,$$

$$\left|\tfrac{3}{2}, -\tfrac{3}{2}\right\rangle = |1,-1\rangle\otimes|\downarrow\rangle.$$

The absolute squares of the CG coefficients are the measurement probabilities in the uncoupled product basis. For $|j=3/2,m=1/2\rangle$, a measurement of $(L_z, S_z)$ returns $(0, +\hbar/2)$ with probability $2/3$ and $(+\hbar, -\hbar/2)$ with probability $1/3$; no other product outcome is possible because $m_\ell + m_s$ must equal $1/2$.

## 5. Matrix Elements and Expectation Values

Once an expansion is known, matrix elements in the coupled basis reduce to weighted sums of product-basis matrix elements. For $|j=3/2,m=1/2\rangle$,

$$\frac{\langle L_z\rangle}{\hbar} = \frac{2}{3}(0) + \frac{1}{3}(1) = \frac{1}{3}, \qquad \frac{\langle S_z\rangle}{\hbar} = \frac{2}{3}\left(\frac{1}{2}\right) + \frac{1}{3}\left(-\frac{1}{2}\right) = \frac{1}{6},$$

and their sum is $1/3 + 1/6 = 1/2 = m$, as required. For $|j=1/2,m=1/2\rangle$ the same calculation gives $\langle L_z\rangle/\hbar = 2/3$ and $\langle S_z\rangle/\hbar = -1/6$; the sum is again $+1/2$. Notice that a state of definite total $j$ and $m$ generally does **not** have definite $L_z$ or $S_z$; the projection is shared between orbital and spin degrees of freedom.

The operator $\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ is diagonal in the coupled basis. Using

$$2\hat{\mathbf{L}}\cdot\hat{\mathbf{S}} = \hat{J}^2 - \hat{L}^2 - \hat{S}^2,$$

one obtains

$$\frac{\langle \hat{\mathbf{L}}\cdot\hat{\mathbf{S}}\rangle}{\hbar^2} = \frac{1}{2}\left[j(j+1) - \ell(\ell+1) - s(s+1)\right].$$

For $\ell = 1$, $s = 1/2$, this equals $+1/2$ for $j = 3/2$ and $-1$ for $j = 1/2$. The degeneracy-weighted average over the six states is $(4)(1/2) + (2)(-1) = 0$, a useful check that the spin–orbit trace over a complete $\ell$ multiplet vanishes.

## 6. Worked Example: Expansions, Norms, Orthogonality, and Measurement Probabilities

Consider a synthetic $\ell = 1$, $s = 1/2$ system prepared in the coupled state

$$\left|\psi\right\rangle = \left|\tfrac{3}{2}, \tfrac{1}{2}\right\rangle = \sqrt{\frac{2}{3}}\,|1,0\rangle|\uparrow\rangle + \sqrt{\frac{1}{3}}\,|1,1\rangle|\downarrow\rangle.$$

Its normalization is $2/3 + 1/3 = 1$, and its overlap with the orthogonal $j = 1/2$ partner is $\sqrt{2/3}\sqrt{1/3} - \sqrt{1/3}\sqrt{2/3} = 0$. A measurement of $L_z$ yields $0$ with probability $2/3 \approx 0.667$ and $+\hbar$ with probability $1/3 \approx 0.333$, so $\langle L_z\rangle/\hbar = 1/3 \approx 0.333$. A measurement of $S_z$ yields $+\hbar/2$ with probability $2/3$ and $-\hbar/2$ with probability $1/3$, so $\langle S_z\rangle/\hbar = 1/6 \approx 0.167$; the two projections add to $0.333 + 0.167 = 0.500 = m$. For comparison, the two-spin singlet has $\langle \hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2\rangle/\hbar^2 = -3/4 = -0.75$, while the triplet has $+1/4 = 0.25$.

## 7. Model Limits and Scope Boundaries

The CG coefficients derived here are exact algebraic properties of the $SU(2)$ angular-momentum algebra under the standard phase convention. They apply to any two angular momenta regardless of whether the subsystems are orbital, spin, or isospin degrees of freedom, and they assume the two subsystems act in independent tensor-product spaces. Real atomic and nuclear systems can require configuration mixing, intermediate coupling, or identical-particle constraints that go beyond a single fixed-$j$ expansion. Hyperfine coupling to nuclear spin, external-field mixing of different $j$ manifolds, and multi-particle recoupling introduce additional coefficients and dynamical inputs not developed here. All numerical examples in this module are synthetic teaching calculations; they make no claim of experimental spectroscopy, device performance, or metrological validation.
