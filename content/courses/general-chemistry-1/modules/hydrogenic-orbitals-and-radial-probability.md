# Hydrogenic orbitals and radial probability

## What this model describes

The earlier atom reading counts electrons and photons; the configuration primer explains trends without calculating an orbital probability. Here a single electron moves in an ideal point-nucleus Coulomb field. Electron–electron repulsion, finite nuclear size, relativity and environmental interactions are omitted. Those omissions matter: a hydrogenic formula cannot be applied to a many-electron atom merely by inserting its atomic number. We use normalized scales $E^*$ and $a^*$, so energy, length and probability can be audited without importing a table of measured spectra. A positive integer $Z$ is the nuclear-charge parameter of this model, not a fitted shielding correction.

A stationary orbital $\psi(\mathbf{r})$ is a spatial amplitude. Its squared modulus $|\psi(\mathbf{r})|^2$ gives probability density per unit volume, not the trajectory of a small particle. Multiplying an entire orbital by $-1$ changes no density ($|-\psi|^2 = |\psi|^2$). Relative signs in a superposition can change interference, however, which is why amplitude and probability cannot be exchanged in bonding arguments. A negative amplitude is not a negative probability. A spherical orbital density still produces a nonuniform probability of finding the electron at different radii because concentric spherical shells of thickness $\mathrm{d}r$ have volume $4\pi r^2\,\mathrm{d}r$.

## Quantum numbers, counts and nodes

The bound-state quantum numbers, subshell/shell capacities, and node counts satisfy exact integer rules:

$$
n \in \{1, 2, 3, \dots\}, \qquad \ell \in \{0, 1, \dots, n - 1\}, \qquad m_\ell \in \{-\ell, \dots, +\ell\},
$$

$$
N_{\mathrm{orb}}(n) = \sum_{\ell = 0}^{n - 1} (2\ell + 1) = n^2, \qquad N_{\mathrm{cap}}(n) = 2n^2, \qquad N_{\mathrm{radial}} = n - \ell - 1, \qquad N_{\mathrm{angular}} = \ell.
$$

For a specified $\ell$ there are $2\ell + 1$ spatial orbitals. Summing those counts at fixed $n$ gives $n^2$ orbitals and, after allowing two opposite spin states per orbital, capacity $2n^2$. Capacity is a counting statement, not the ground-state filling order of every real atom. A hydrogenic orbital has $\ell$ angular nodes and $n - \ell - 1$ radial nodes, excluding the origin and asymptotic vanishing. Thus a $3p$ orbital ($n = 3$, $\ell = 1$) has $3 - 1 - 1 = 1$ radial node and $1$ angular node; the $p$ subshell has $2(1) + 1 = 3$ orbitals. These counts distinguish one orbital, a subshell and an entire shell.

In this ideal model, bound energies are negative relative to a separated electron and nucleus ($E = 0$ at $n \to \infty$), fixing both emission photon energies and ionization energies in normalized scale $E^*$:

$$
\frac{E_n}{E^*} = -\frac{Z^2}{n^2}, \qquad \Delta E_{n_{\mathrm{high}} \to n_{\mathrm{low}}} = E_{n_{\mathrm{high}}} - E_{n_{\mathrm{low}}} = Z^2\!\left(\frac{1}{n_{\mathrm{low}}^2} - \frac{1}{n_{\mathrm{high}}^2}\right) E^*, \qquad I_n = 0 - E_n = \frac{Z^2 E^*}{n^2}.
$$

An emission from $n_{\mathrm{high}}$ to $n_{\mathrm{low}}$ releases positive photon energy $\Delta E_{n_{\mathrm{high}} \to n_{\mathrm{low}}}$, while ionization from level $n$ requires $I_n = Z^2 E^* / n^2$. Photon energy is a difference of levels, not the absolute value of whichever level happens to appear first. No physical wavelength follows until $E^*$ and the electromagnetic conversion constants are specified consistently.

## Derive the radial measure

Let $r$ denote distance in normalized units $a^*$. Multiplying the squared $1s$ amplitude $|\psi_{1s}(r)|^2 = (Z^3 / \pi) e^{-2Zr}$ by the spherical-shell surface factor $4\pi r^2$ gives the normalized radial probability density $p(r) = 4\pi r^2 |\psi_{1s}(r)|^2$ per unit normalized radius:

$$
p(r) = 4 Z^3 r^2 e^{-2Zr} \quad (r \ge 0), \qquad \int_{0}^{\infty} p(r)\,\mathrm{d}r = 4 Z^3 \cdot \frac{2!}{(2Z)^3} = 1.
$$

The factor $r^2$ comes from spherical-shell volume. The volumetric density $|\psi_{1s}(r)|^2$ is largest at the origin ($r = 0$), whereas $p(0) = 0$ and $p(r)$ attains its single peak at the modal radius $r_{\mathrm{mode}}$. Differentiating $\ln p(r)$ away from $r = 0$ establishes the mode, while integrating $r\,p(r)$ yields the mean radius $\langle r \rangle$:

$$
\frac{\mathrm{d}}{\mathrm{d}r}\ln p(r) = \frac{2}{r} - 2Z = 0 \implies r_{\mathrm{mode}} = \frac{1}{Z}, \qquad \langle r \rangle = \int_{0}^{\infty} r\,p(r)\,\mathrm{d}r = 4 Z^3 \cdot \frac{3!}{(2Z)^4} = \frac{3}{2Z}.
$$

The mean radius $3/(2Z)$ exceeds the mode $1/Z$ because the exponential tail pulls the expectation value outward; the two summaries answer different questions and are compatible. Integrating $p(r)$ by parts twice from $0$ to $R$ yields the cumulative radial probability:

$$
P(r \le R) = \int_{0}^{R} 4 Z^3 r^2 e^{-2Zr}\,\mathrm{d}r = 1 - e^{-2ZR}\!\left(1 + 2ZR + 2Z^2 R^2\right).
$$

Check the endpoints and derivative: $P(0) = 1 - 1(1) = 0$, $\lim_{R \to \infty} P(r \le R) = 1$, and differentiating with respect to $R$ recovers $\mathrm{d}P / \mathrm{d}R = 4 Z^3 R^2 e^{-2ZR} = p(R)$. A cumulative probability must stay between $0$ and $1$ and increase monotonically with $R$. Those checks catch an omitted shell-volume factor more effectively than extra displayed decimals.

## Separate worked example

For $Z = 1$, the $1s$ mode is $r_{\mathrm{mode}} = 1\,a^*$ and the mean radius is $\langle r \rangle = 1.5\,a^*$. Evaluating the cumulative integral at the modal radius $R = 1/Z$ yields a $Z$-independent constant because $ZR = 1$:

$$
P\!\left(r \le \frac{1}{Z}\right) = 1 - e^{-2}\!\left(1 + 2 + 2\right) = 1 - 5e^{-2} \approx 0.323324.
$$

A $4 \to 2$ transition for $Z = 1$ emits $\Delta E = (1/4 - 1/16)E^* = 3E^*/16$; ionizing from $n = 2$ requires $I_2 = E^*/4$. Thus the emission and ionization energies differ even though they both involve the second level. For a $4d$ orbital ($n = 4$, $\ell = 2$), radial nodes equal $4 - 2 - 1 = 1$ and angular nodes equal $\ell = 2$; the whole $d$ subshell contains $2(2) + 1 = 5$ spatial orbitals, and the $n = 4$ shell capacity is $2(4)^2 = 32$.

## Rehearsal and interpretation

Use $Z = 2$, a $3 \to 2$ transition, and the $1s$ radial distribution. Derive the positive photon energy, the $n = 2$ ionization energy, the mode and mean radius, and the probability inside the modal radius. The emission is $2^2(1/4 - 1/9)E^* = 5E^*/9$ and ionization requires $2^2 E^*/2^2 = E^*$. The radial mode and mean are $r_{\mathrm{mode}} = 0.5\,a^*$ and $\langle r \rangle = 0.75\,a^*$, but the probability inside the mode is still $1 - 5e^{-2} \approx 0.323324$. Scaling the radius by $1/Z$ changes the physical length while retaining this dimensionless cumulative probability. This is a model scaling result, not evidence that all atomic sizes can be predicted this way.

Explain separately what happens when a global orbital sign changes ($\psi \to -\psi$), and when two amplitudes with different relative signs are combined. Retain derivations, a normalized radial plot and a count table locally. Selected browser checkpoints do not evaluate the plot or derivation. The source-map comparison uses MIT OCW 5.111SC Fall 2014 Unit I as a link-only scope reference; all examples here are original and AI-assisted. General many-electron wavefunctions, spectroscopy corrections and measured atomic properties remain outside this bounded foundation.
