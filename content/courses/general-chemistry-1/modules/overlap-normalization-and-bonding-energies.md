# Overlap normalization and bonding energies

## From a bond diagram to an amplitude model

Lewis structures, VSEPR, valence-bond hybrids and molecular-orbital occupancies answer related but different questions. The existing readings develop their introductory use. This companion supplies a small calculation behind orbital mixing: normalized combinations of two overlapping basis functions. It does not turn a two-level electronic model into a measured bond energy. Nuclear repulsion, other orbitals, electron repulsion and geometry optimization would be needed for that stronger statement.

Take real, individually normalized basis functions $\phi_A$ and $\phi_B$ ($\int \phi_A^2\,\mathrm{d}\tau = \int \phi_B^2\,\mathrm{d}\tau = 1$) with overlap integral $S$ satisfying $|S| < 1$ so the basis functions are linearly independent. Forming a trial amplitude $\psi = c_A \phi_A + c_B \phi_B$ requires full overlap-aware normalization:

$$
S = \int \phi_A(\mathbf{r})\,\phi_B(\mathbf{r})\,\mathrm{d}\tau \quad (|S| < 1), \qquad \int \psi^2\,\mathrm{d}\tau = c_A^2 + c_B^2 + 2 S c_A c_B = 1.
$$

The cross term $2 S c_A c_B$ is essential. Using $c_A = c_B = 1/\sqrt{2}$ without checking $S$ normalizes only the orthogonal case $S = 0$. Spatial probability density $\psi^2(\mathbf{r}) = c_A^2 \phi_A^2 + c_B^2 \phi_B^2 + 2 c_A c_B \phi_A \phi_B$ contains the same interference term point by point, while $S$ is its integral over all space.

For equivalent sites, setting $c_B = +c_A$ and $c_B = -c_A$ in the normalization condition yields two mutually orthogonal, symmetry-adapted combinations:

$$
\psi_+ = \frac{\phi_A + \phi_B}{\sqrt{2(1 + S)}}, \qquad \psi_- = \frac{\phi_A - \phi_B}{\sqrt{2(1 - S)}}, \qquad \int \psi_+ \psi_-\,\mathrm{d}\tau = \frac{1 - 1 + S - S}{2\sqrt{1 - S^2}} = 0.
$$

Their scalar product is zero under the stated equal-normalization and real-overlap assumptions. Their individual coefficients $c_+ = 1/\sqrt{2(1 + S)}$ and $c_- = 1/\sqrt{2(1 - S)}$ do not have equal magnitudes whenever $S \ne 0$. A minus sign is an amplitude phase choice; a zero from cancellation is a node of that combination, not a negative probability. Reversing the sign convention of one basis function ($\phi_B \to -\phi_B$) flips the signs of both $S$ and the off-diagonal Hamiltonian element $\beta$, leaving physical predictions unchanged when done consistently.

## Derive the energy equations

Let the diagonal Hamiltonian elements both equal $\alpha = \int \phi_A \hat{H} \phi_A\,\mathrm{d}\tau = \int \phi_B \hat{H} \phi_B\,\mathrm{d}\tau$ and the off-diagonal coupling element equal $\beta = \int \phi_A \hat{H} \phi_B\,\mathrm{d}\tau$. Projecting the stationary Schrödinger equation $\hat{H}\psi = E\psi$ onto $\phi_A$ and $\phi_B$ gives the $2 \times 2$ generalized eigenvalue system:

$$
\begin{pmatrix} \alpha & \beta \\ \beta & \alpha \end{pmatrix} \begin{pmatrix} c_A \\ c_B \end{pmatrix} = E \begin{pmatrix} 1 & S \\ S & 1 \end{pmatrix} \begin{pmatrix} c_A \\ c_B \end{pmatrix},
$$

$$
\alpha c_A + \beta c_B = E(c_A + S c_B), \qquad \beta c_A + \alpha c_B = E(S c_A + c_B).
$$

Substituting $c_B = c_A$ for the plus state and $c_B = -c_A$ for the minus state solves both projected equations directly, yielding the exact generalized eigenvalues and their shifts relative to the atomic site energy $\alpha$:

$$
E_+ = \frac{\alpha + \beta}{1 + S}, \qquad E_- = \frac{\alpha - \beta}{1 - S}, \qquad E_+ - \alpha = \frac{\beta - \alpha S}{1 + S}, \qquad E_- - \alpha = -\frac{\beta - \alpha S}{1 - S}.
$$

This is a generalized eigenvalue problem because the basis is nonorthogonal ($S \ne 0$); no general matrix solver is needed for these two substitutions. Merely diagonalizing the Hamiltonian as though its basis were orthogonal ($S = 0 \implies E_\pm = \alpha \pm \beta$) gives symmetric splittings and different answers. Notice that when $S > 0$ and $\beta - \alpha S < 0$, $0 < 1 - S < 1 + S$ guarantees $|E_- - \alpha| > |E_+ - \alpha|$: the antibonding level rises further above $\alpha$ than the bonding level falls below $\alpha$.

Whether the plus combination is lower depends on the stipulated matrix elements and overlap. Its name alone is not an energy calculation. In ordinary constructive examples with a chosen compatible basis convention, the lower combination has bonding character; an antibonding combination has a node and higher energy. A change in sign convention cannot itself change which physical state has lower energy.

## Separate worked example

Choose $S = 0$, $\alpha = -2E^*$, and $\beta = -E^*$. The two energies are $E_+ = -3E^*$ and $E_- = -E^*$, and each coefficient magnitude is $1/\sqrt{2}$. One electron placed in the lower state has electronic energy $E^*$ below a separated-site reference at $-2E^*$. Filling that state with two opposite-spin electrons gives $-6E^*$ in the independent-electron sum. The model does not include their mutual repulsion or a nuclear potential-energy curve, so this sum is not a dissociation energy.

Now inspect a nonorthogonal rehearsal with $S = 0.2$, $\alpha = -E^*$, and $\beta = -0.4E^*$:

$$
E_+ = \frac{-E^* - 0.4E^*}{1 + 0.2} = -\frac{7}{6} E^*, \qquad E_- = \frac{-E^* + 0.4E^*}{1 - 0.2} = -\frac{3}{4} E^*,
$$

$$
c_+ = \frac{1}{\sqrt{2(1 + 0.2)}} = \frac{1}{\sqrt{2.4}}, \qquad c_- = \frac{1}{\sqrt{2(1 - 0.2)}} = \frac{1}{\sqrt{1.6}}.
$$

Here $E_+ - \alpha = -E^*/6$ while $E_- - \alpha = +E^*/4$, displaying the nonorthogonal asymmetry directly. Substitution into the full normalization expression $c_A^2 + c_B^2 + 2 S c_A c_B$ gives $1$ for each state: $2(1/2.4) + 2(0.2)(1/2.4) = 2.4/2.4 = 1$ and $2(1/1.6) - 2(0.2)(1/1.6) = 1.6/1.6 = 1$. Check each energy by substituting its coefficients into both projected equations rather than checking only a memorized quotient.

## Occupancy and an honest energy ledger

For this stipulated two-level independent-electron model, use at most two opposite-spin electrons per spatial state. With $N_{\mathrm{lower}} = 2$ electrons in the lower state and $N_{\mathrm{upper}} = 1$ electron in the upper state, the total independent-electron energy sum and occupancy-based bond-order indicator are:

$$
E_{\mathrm{elec}} = N_{\mathrm{lower}} E_+ + N_{\mathrm{upper}} E_- = 2 E_+ + E_-, \qquad \mathrm{BO} = \frac{N_{\mathrm{lower}} - N_{\mathrm{upper}}}{2} = \frac{2 - 1}{2} = 0.5.
$$

The indicator is a selected model descriptor; it does not by itself predict a real bond length, reaction enthalpy or stability against all decomposition channels.

Track the reference state as explicitly as the molecular state. Comparing a three-electron sum against two one-electron atoms changes particle number and cannot define a valid binding difference. Even a particle-matched reference lacks the omitted nuclear and interaction terms. A useful calculation can be internally correct and physically incomplete.

## Evidence tasks and limits

Reproduce both rehearsal energies and normalizations, then compare the incorrect $S = 0$ calculation while holding $\alpha$ and $\beta$ fixed. Explain why that is a model change rather than rounding error. Sketch two amplitudes and their squared magnitudes; label the cross term, node and adopted phase convention. State what additional energy contributions and measured observables would be needed to investigate an actual diatomic molecule.

The linked MIT OCW 5.111SC Fall 2014 Unit II supports the bonding scope, while the local model and numbers are original AI-assisted instruction. The forthcoming open bonding report uses different overlap and matrix entries. Browser checks assess selected energies, exact occupancies and interpretations; amplitude drawings, proofs and full energy ledgers remain locally retained and ungraded. Broader molecular electronic-structure theory remains selective rather than implicitly covered by this small solvable system.
