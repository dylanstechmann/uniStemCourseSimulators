# Cell-state transitions as a Markov chain: transition matrices, the eigenvalue 1 and how fast a population settles

Cell populations are mixtures of states, such as proliferating and quiescent, stem-like and committed, or healthy and senescent, and cells move between states over time. If each cell's chance of switching in the next interval depends only on its current state, the population's composition evolves by repeated multiplication by a transition matrix. Linear algebra then answers two questions directly: what mixture the population settles to, and how fast it approaches that limit. This lesson builds a two-state synthetic model, finds its stationary distribution as the eigenvector for eigenvalue $\lambda_1 = 1$, and extracts its convergence rate from the second eigenvalue $\lambda_2$.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write a transition matrix for a two-state Markov chain and propagate a population distribution forward in time.
2. Compute the stationary distribution as the eigenvector for eigenvalue $1$ and interpret it.
3. Use the second eigenvalue to determine how fast the population approaches the stationary distribution and evaluate the model's assumptions.

## The transition matrix

**Synthetic model:** each day, a proliferating cell (state $A$) becomes quiescent (state $B$) with switching probability $\alpha = 0.2$, and a quiescent cell re-enters proliferation with switching probability $\beta = 0.1$. Represent the population fractions as a column vector $\mathbf{p}_n = [p_A(n), p_B(n)]^\top$ with $p_A(n) + p_B(n) = 1$. One day later, the distribution updates via $\mathbf{p}_{n+1} = M\mathbf{p}_n$, where the column-stochastic transition matrix is

$$
M = \begin{bmatrix}1 - \alpha & \beta \\ \alpha & 1 - \beta\end{bmatrix}
=
\begin{bmatrix}1 - 0.2 & 0.1 \\ 0.2 & 1 - 0.1\end{bmatrix}
=
\begin{bmatrix}0.8 & 0.1 \\ 0.2 & 0.9\end{bmatrix}.
$$

Every entry of $M$ is nonnegative and each column sums to $1$ ($\mathbf{1}^\top M = \mathbf{1}^\top$, where $\mathbf{1} = (1, 1)^\top$), which guarantees conservation of total probability at every step: $\mathbf{1}^\top\mathbf{p}_{n+1} = \mathbf{1}^\top M\mathbf{p}_n = \mathbf{1}^\top\mathbf{p}_n = 1$. Starting with all cells proliferating, $\mathbf{p}_0 = (1, 0)^\top$, repeated matrix multiplication gives

$$
\mathbf{p}_1 = M\mathbf{p}_0 = \begin{bmatrix}0.80 \\ 0.20\end{bmatrix},
\qquad
\mathbf{p}_2 = M\mathbf{p}_1 = \begin{bmatrix}0.8 & 0.1 \\ 0.2 & 0.9\end{bmatrix}\begin{bmatrix}0.80 \\ 0.20\end{bmatrix} = \begin{bmatrix}0.660 \\ 0.340\end{bmatrix},
\qquad
\mathbf{p}_n = M^n\mathbf{p}_0.
$$

This model ignores cell division and death; it tracks the fractions in each state as a conserved mixture. Adding differential growth or death changes the matrix entries (so columns no longer sum to $1$) without changing the underlying eigenmode method.

## The stationary distribution

A distribution $\boldsymbol{\pi} = (\pi_A, \pi_B)^\top$ that no longer changes under the daily update satisfies the fixed-point eigenvector equation

$$
M\boldsymbol{\pi} = \boldsymbol{\pi} \iff (M - I)\boldsymbol{\pi} = \mathbf{0}, \qquad \pi_A + \pi_B = 1.
$$

Thus $\boldsymbol{\pi}$ is a normalized right eigenvector of $M$ with eigenvalue $\lambda_1 = 1$. Because $\mathbf{1}^\top(M - I) = \mathbf{0}^\top$, the rows of $M - I$ are linearly dependent, proving that $\lambda_1 = 1$ is always an eigenvalue of every column-stochastic matrix. For two states, $(M - I)\boldsymbol{\pi} = \mathbf{0}$ reduces to detailed balance of probability flows between states $A$ and $B$:

$$
\begin{bmatrix}-\alpha & \beta \\ \alpha & -\beta\end{bmatrix}\begin{bmatrix}\pi_A \\ \pi_B\end{bmatrix} = \begin{bmatrix}0 \\ 0\end{bmatrix}
\implies \alpha\pi_A = \beta\pi_B \implies 0.2\pi_A = 0.1\pi_B.
$$

Imposing $\pi_A + \pi_B = 1$ yields the unique stationary distribution:

$$
\pi_A = \frac{\beta}{\alpha + \beta} = \frac{0.1}{0.2 + 0.1} = \frac{1}{3} \approx 0.3333,
\qquad
\pi_B = \frac{\alpha}{\alpha + \beta} = \frac{0.2}{0.2 + 0.1} = \frac{2}{3} \approx 0.6667.
$$

In the long run one third of cells proliferate, regardless of the starting mixture $\mathbf{p}_0$. Individual cells keep switching between states; only the population fractions are stationary. Moreover, $\boldsymbol{\pi}$ depends solely on the ratio $\beta/\alpha$: halving both switching probabilities leaves $\boldsymbol{\pi}$ unchanged while slowing the approach to equilibrium.

## How fast: the second eigenvalue

Because $M$ is $2 \times 2$ with known eigenvalue $\lambda_1 = 1$, the trace identity $\lambda_1 + \lambda_2 = \operatorname{tr}(M)$ gives the second eigenvalue immediately:

$$
\lambda_2 = \operatorname{tr}(M) - 1 = (1 - \alpha) + (1 - \beta) - 1 = 1 - \alpha - \beta = 0.8 + 0.9 - 1 = 0.7.
$$

Its associated right eigenvector satisfies $(M - \lambda_2 I)\mathbf{v}_2 = \mathbf{0}$, which gives $\mathbf{v}_2 = (1, -1)^\top$ (zero sum, because deviations from $\boldsymbol{\pi}$ conserve total fraction). Writing any initial distribution as $\mathbf{p}_0 = \boldsymbol{\pi} + c_2\mathbf{v}_2$ with $c_2 = p_A(0) - \pi_A$, diagonalization $M = S\Lambda S^{-1}$ yields the exact $n$-day composition:

$$
\mathbf{p}_n = M^n(\boldsymbol{\pi} + c_2\mathbf{v}_2) = \boldsymbol{\pi} + c_2 \lambda_2^n \mathbf{v}_2 = \begin{bmatrix}\pi_A \\ \pi_B\end{bmatrix} + \left(p_A(0) - \pi_A\right)(0.7)^n\begin{bmatrix}1 \\ -1\end{bmatrix}.
$$

Each day multiplies the deviation $\mathbf{p}_n - \boldsymbol{\pi}$ by $\lambda_2 = 0.7$. Solving $|\lambda_2|^{t_{1/2}} = \frac{1}{2}$ and $|\lambda_2|^{t_{0.05}} = 0.05$ gives the relaxation half-time and $5\%$ settling time:

$$
t_{1/2} = \frac{\ln 2}{-\ln|\lambda_2|} = \frac{\ln 2}{-\ln 0.7} \approx 1.94\text{ days},
\qquad
t_{0.05} = \frac{\ln 0.05}{\ln 0.7} \approx 8.4\text{ days}.
$$

The spectral gap $1 - |\lambda_2| = \alpha + \beta$ controls the rate of convergence. The closer $\lambda_2$ is to $1$, the slower the approach: if switching were rare in both directions ($\alpha + \beta \ll 1$), then $\lambda_2 \approx 1$ and a perturbed population would take a long time to relax back to $\boldsymbol{\pi}$. If $|\lambda_2|$ were close to $0$, the population would reset almost immediately.

## Checking the model

The Markov assumption states that the next-step transition probability depends only on the current state, not on prior history: $P(X_{n+1} \mid X_n, X_{n-1}, \dots, X_0) = P(X_{n+1} \mid X_n)$. Real cells may exhibit memory: a cell that has just become quiescent may be less likely to re-enter the cell cycle than one quiescent for a week. Such non-Markovian dwell-time effects can be modeled by subdividing states (for example, "recently quiescent" and "long-term quiescent"), which enlarges the transition matrix $M$. Transition probabilities are estimated from data such as lineage tracking or time-lapse imaging, and different interval lengths yield different transition matrices (for example, a two-day step uses $M^2$, not $2M$), so the time step must always be stated explicitly.

## Common mistakes

- Writing the transition matrix with rows and columns swapped and multiplying on the wrong side; with column-vector populations $\mathbf{p}_{n+1} = M\mathbf{p}_n$, each column must sum to $1$.
- Treating the stationary distribution $\boldsymbol{\pi}$ as the state of an individual cell rather than the population fraction.
- Assuming a population at its stationary mix is static; individual cells continue switching at equal forward and backward fluxes ($\alpha\pi_A = \beta\pi_B$).
- Using a transition matrix estimated for one interval length directly on another interval without converting via matrix powers or a continuous-time generator.

## Worked example

**Problem.** A synthetic treatment doubles the re-entry probability to $\beta = 0.2$ per day while leaving exit at $\alpha = 0.2$ per day. What are the new stationary distribution, convergence factor $\lambda_2$, and deviation half-time?

**Step 1.** Form the new transition matrix $M_{\mathrm{treat}} = \begin{bmatrix}0.8 & 0.2 \\ 0.2 & 0.8\end{bmatrix}$ and solve for the stationary fraction:

$$
\pi_A = \frac{\beta}{\alpha + \beta} = \frac{0.2}{0.2 + 0.2} = 0.5, \qquad \pi_B = 1 - \pi_A = 0.5.
$$

**Step 2.** Compute the second eigenvalue from the trace:

$$
\lambda_2 = 1 - \alpha - \beta = 1 - 0.2 - 0.2 = 0.6,
$$

so deviations from steady state shrink by a factor of $0.6$ per day.

**Step 3.** Compute the new half-time:

$$
t_{1/2} = \frac{\ln 2}{-\ln 0.6} \approx 1.36\text{ days}.
$$

The population settles to an equal $50/50$ mixture of proliferating and quiescent cells, and faster than before ($1.36$ days versus $1.94$ days). The Markov model predicts state composition under fixed switching rates; whether the cells in each state are healthy lies outside the model.

## Limits of this lesson

All transition probabilities are synthetic. The model ignores division, death, spatial interaction, and dwell-time memory, and it does not describe any specific cell type or biological protocol.
