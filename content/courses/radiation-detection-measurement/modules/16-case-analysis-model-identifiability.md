# Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Counting Systems

## Setting up a discrimination problem

Consider two competing models of a synthetic counting system. Each model predicts a count rate as a function of controllable variables such as shield thickness, source-detector distance or gamma energy. Both models may be calibrated to match a single observation exactly. The question is not which model is true in an absolute sense, but whether the available observations can distinguish them above measurement uncertainty.

For example, model D1 might assume a narrow-beam attenuation coefficient $\mu_1$ and buildup factor $B_1 = 1$, while model D2 assumes a slightly larger $\mu_2$ and a buildup $B_2 > 1$. At a single thickness $x_0$, both satisfy $B_1 e^{-\mu_1 x_0} = B_2 e^{-\mu_2 x_0}$. The equality defines a curve in parameter space, not a unique pair. A second thickness $x_1$ predicts different transmissions:

$$T_1(x_1) - T_2(x_1) = e^{-\mu_1 x_1} - B_2 e^{-\mu_2 x_1}.$$

If this difference is smaller than the combined measurement uncertainty, the experiment cannot discriminate the models, even if the difference is mathematically nonzero. The design task is to choose $x_1$ (or another probe) where the predicted difference is maximized relative to uncertainty.

## Sensitivity and identifiability

A local sensitivity matrix $J_{ij} = \partial y_i / \partial \theta_j$ maps parameter changes to observable changes. If two parameters have proportional columns, they are locally unidentifiable from those observations. For a single count rate depending on activity $A$, efficiency $\varepsilon$ and transmission $T$, the log-sensitivities are all equal to one: a fractional change in any factor produces the same fractional change in the count rate. The Jacobian is rank-deficient. Adding a second observable with different sensitivities, such as a transmission measurement that depends on $\mu x$ but not on $A$, can restore rank if the sensitivities are independent.

Nonlinear models can be locally identifiable but practically unidentifiable because the sensitivity is small or because the parameter range is constrained. For instance, an efficiency curve extrapolated beyond the calibration energies may be mathematically determined by a quadratic fit but highly uncertain in practice. A good analysis distinguishes structural identifiability (can the parameters be determined with perfect data?) from practical identifiability (can they be determined with the actual noise and calibration uncertainty?).

## Designing orthogonal probes

Useful probes include: measuring the same source at two or more detector distances to separate geometry from intrinsic efficiency; measuring with two or more absorber thicknesses to separate $\mu$ and buildup; using multiple gamma lines of known relative emission probability to check the efficiency curve; swapping in a calibrated source to fix absolute efficiency; and varying count rate to test dead-time models. Each probe should be chosen to change the sensitivity direction, not merely to add more data of the same kind. Repeating a measurement at the same condition reduces random noise but does not resolve a systematic degeneracy.

## Case deliverable

In the course case, learners analyze synthetic datasets in which several parameter sets reproduce the same gross count rate and the same single-thickness transmission. They must compute the quantitative separation between competing models at a second thickness or energy, assess whether the separation exceeds the stated uncertainty, and propose the smallest set of additional measurements that would make the parameters identifiable. They must also state which conclusions remain valid under model ambiguity—for example, an upper bound on activity consistent with all models—and which require stronger assumptions. All models and data are synthetic and formative; no real detector calibration or radiological decision is implied.

## A fully worked discrimination example

Suppose model D1 predicts transmission $T_1(x)=e^{-0.20x}$ and model D2 predicts $T_2(x)=1.15e^{-0.196x}$. At $x=1$ cm, $T_1=0.8187$ and $T_2=0.9453$, a difference of 0.1266, or 13.4% of the D2 value. At $x=2$ cm, $T_1=0.6703$ and $T_2=0.7771$, a difference of 0.1067, or 13.7% of D2. At $x=8$ cm, $T_1=0.2019$ and $T_2=0.2397$, a difference of 0.0378, or 15.8% of D2. Because $T_2/T_1=1.15e^{0.004x}>1$ for every $x>0$, there is no positive-thickness crossing. The absolute separation tends to zero only asymptotically as $x\to\infty$, while the relative separation continues to grow. With a fixed absolute uncertainty of 0.010 in transmission, the separations at 1, 2 and 8 cm are 12.7, 10.7 and 3.8 standard deviations, so the thin measurement is the strongest of the three. With a 10% relative uncertainty, all three relative separations exceed 10%; with a 15% relative uncertainty, only the 8 cm point does. The design should therefore match thickness to the actual uncertainty model: fixed absolute uncertainty favors the thinner slab, whereas fixed relative uncertainty favors a thicker slab. There is no finite crossing thickness, and a thicker slab is not universally better. Repeating a measurement at one thickness does not break the parameter degeneracy.

For a count-rate model $m=A\varepsilon T$, a single measurement has a Jacobian row proportional to $(1,1,1)$ in fractional coordinates, so it cannot separate a 10% increase in $A$ from a 10% increase in $\varepsilon$. A transmission measurement adds a row with zero activity sensitivity and nonzero $\mu x$ sensitivity, reducing the null space. A second gamma line adds an energy-dependent efficiency row. If the rows are nearly collinear, the matrix is ill-conditioned and small noise produces large parameter errors. The condition number of the scaled sensitivity matrix is a practical diagnostic: a very large condition number means the experiment is not identifiable in practice even if the model is structurally identifiable.

## Case decision matrix

A defensible case answer can be organized as a matrix with rows for each candidate model and columns for each observable. For each cell, state the predicted value, its uncertainty and whether the model is consistent. Then list the parameter combinations that remain degenerate and the next measurement that would break the degeneracy. For the synthetic counting case, a typical conclusion is: the single-thickness data are consistent with a family of $(\mu,B)$ pairs; the second thickness rejects at least one family member; the activity is bounded but not uniquely determined unless efficiency is calibrated; and the heat proxy adds a constraint only under the arbitrary scale assumption. The answer should not claim a unique source or a safety conclusion from synthetic data.

## Limits of the case method

Model discrimination is not the same as model validation. A model can be distinguishable from a competitor and still be wrong. The observations may share a systematic error that shifts all models similarly, and the uncertainty model may itself be misspecified. A conservative case analysis reports the set of models that remain consistent, the observations that would falsify them, and the assumptions that are not testable with the available data. In this course, all datasets are synthetic and the exercise is formative; real source identification, calibration traceability and radiological decisions require independent standards, laboratory validation and qualified review.
