# Frames, calibration and position uncertainty

**Status:** original formative instruction with substantial AI assistance. Every dimension, reference and error below is synthetic. This lesson extends the compact frame reading with an explicit convention that can be checked through a chain of transformations. It supplies no procedure for operating a physical robot.

## Learning objectives

1. Transform a point between labeled planar frames and invert the transformation.
2. Separate geometric calibration errors from encoder resolution and repeatability.
3. Propagate small translation and orientation uncertainties under explicit assumptions.

## A coordinate pair needs a frame

A target at (0.04,0.02) m has no operational meaning until its frame is named. It might be measured from a plate corner, a camera origin or the robot base. Use p_P for coordinates in plate frame P and p_B for coordinates in base frame B. The transform T_BP maps coordinates from P into B. Define it by p_B=R_BP p_P+t_BP, where t_BP is the plate origin expressed in B and R_BP describes plate-axis directions expressed in B.

For a planar rotation φ, R has rows [cosφ,−sinφ] and [sinφ,cosφ]. Rotation preserves distances and orientation when detR=+1. A matrix with orthogonal columns and determinant −1 describes a reflection, not the rigid rotation assumed here. Checking determinant and orthogonality helps identify a mirrored calibration or mixed axis convention, although those checks alone cannot identify the correct physical frame.

In homogeneous coordinates, append one to the point and use a three-by-three matrix with R in its upper-left block, t in its final column and bottom row [0,0,1]. Direction vectors use homogeneous final entry zero, so translation does not apply to them. This distinction matters when transforming a velocity direction instead of a target position. Applying a point transform indiscriminately to both adds a false translational velocity.

## Compose by matching the frame labels

If a camera C reports a plate point and transforms T_BC and T_CP are known, then T_BP=T_BC T_CP. Apply the rightmost mapping first. Inverting the chain reverses its order: T_PB=T_PC T_CB. Multiplication is associative but generally not commutative. A program that stores unlabeled matrices can multiply valid arrays in the wrong order while producing plausible coordinates.

For a single mapping, p_P=R_BPᵀ(p_B−t_BP). The inverse translation is −R_BPᵀt_BP, rather than simply −t_BP. Rotation and translation must both change their expressed frame. A round-trip test maps a known plate point into B and back, checking that the original coordinates are recovered. It checks algebraic consistency, not whether the measured calibration corresponds to the actual plate placement.

An original text map makes the convention explicit:

```text
plate coordinates p_P --T_CP--> camera coordinates p_C --T_BC--> base coordinates p_B
```

Read the map from left to right for a point's journey. The corresponding matrix product acts right to left on the column vector. The arrows describe coordinate mappings, not a physical motion of the plate. This verbal description is intended to accompany the text map; assistive-technology review remains outstanding.

## Calibration and repetition answer different questions

Repeatedly reaching the same wrong point can show repeatability without accuracy. Encoder counts can be fine while a plate origin is displaced by several millimeters. A tool offset also changes the point whose position is being controlled. The wrist frame origin and the tip are distinct; rotating a fixed tool offset changes its base-frame contribution.

Calibration needs independently supplied references that constrain the intended unknowns. A single planar point cannot separately determine arbitrary rotation and translation. Two distinct point correspondences can constrain a proper planar rigid mapping in an ideal noiseless setting. Nearly coincident references give weak orientation information, because a small positional perturbation can greatly alter the short baseline's angle. Real fitting requires multiple checks and a suitable error model.

## Small orientation error grows with lever arm

For a point r meters from the plate origin, small orientation error δφ in radians causes a tangential position error approximately rδφ. An error near the origin can be small while an error near the far corner is much larger. The sign and direction depend on the point, so orientation error should not always be treated as a scalar translation added identically to every target.

If one translation component has standard uncertainty u_t and the corresponding orientation-induced component has standard uncertainty u_r, independence permits u=√(u_t²+u_r²). This is a standard uncertainty, not a worst-case bound. For bounded magnitudes, a conservative scalar sum can be appropriate instead. Correlated errors require covariance terms; more repeated measurements do not eliminate a shared calibration bias.

## Worked example

A synthetic plate is rotated 90° counterclockwise relative to B, with origin t_BP=(0.30,0.10) m. The point p_P=(0.04,0.02) m rotates to (−0.02,0.04), then translates to p_B=(0.28,0.14) m. Subtracting t and applying Rᵀ returns (0.04,0.02). Translating before rotating as though the translation were expressed in P would give a different answer and violate the stated convention.

At r=0.10 m, orientation standard uncertainty 0.002 rad contributes 0.0002 m, or 0.2 mm, in its tangential component. Combining that component with independent translation standard uncertainty 0.3 mm gives approximately 0.360555 mm. If the same numbers were instead declared strict error bounds, their sum would be 0.5 mm. Neither value measures actual accuracy; both are conditional calculations from supplied synthetic assumptions.

## Extension: a survey replay with an aggregate-only receipt

Download the synthetic fix list [survey-replay.csv](/api/v1/courses/robotics/resources/labs/survey-replay.csv). Every coordinate is invented for this exercise; no row is a measured flight, survey or navigation record. The reference SHA-256 of the distributed CSV is `10a82ade8668a7ea20255b95b36038b3bed27004e33e17bd1ef610f028cc7279`. It refers to the file as distributed, including its line endings. Work from a copy when making changes.

Eight position fixes trace a synthetic corridor. Most fixes are 10 s apart; the step from the fourth to the fifth fix is 25 s. One fix carries `low-confidence`, which describes that fix's evidence status, not a coordinate value.

Replay the fixes and keep four quantities apart:

1. **Displacement** joins the first fix to the last: from (0.0, 0.0) m to (10.5, 0.9) m gives √(10.5² + 0.9²) ≈ **10.5385 m**.
2. **Path length** sums the seven segment lengths: 1.4318 + 1.5033 + 1.2649 + 2.9017 + 1.2369 + 1.1180 + 1.2369 ≈ **10.6936 m**. The path exceeds the displacement by ≈ 0.1551 m because the corridor turns.
3. **Duration between fixes** telescopes: t_last − t_first = 85 − 0 = **85 s**, identical to the sum of the seven between-fix intervals (10 + 10 + 10 + 25 + 10 + 10 + 10).
4. **Accumulated nominal intervals** are what a uniform-spacing assumption would report: 7 × 10 s = **70 s**, understating elapsed time by 15 s — the 25 s gap minus one nominal step.

Mean speeds inherit the distinction: path length over elapsed time gives ≈ 0.126 m/s, while displacement over the same 85 s gives ≈ 0.124 m/s. Neither is a velocity of anything; they are different summary statistics over the same invented fixes.

### Aggregate-only receipt

Write the replay receipt with counts, totals and timestamps only: eight fixes, one low-confidence fix, first fix at t = 0 s, last at t = 85 s, elapsed 85 s, path ≈ 10.6936 m, displacement ≈ 10.5385 m. The low-confidence fix stays in every aggregate — flagging evidence status never removes or re-weights a row — and the receipt republishes no per-fix coordinates and no corridor geometry beyond the fixture itself. A per-fix coordinate table inside a receipt would turn an aggregate summary into a redistribution of raw data.

### Self-check

| Quantity | Value |
| --- | ---: |
| Fixes / low-confidence | 8 / 1 |
| First / last timestamp | 0 s / 85 s |
| Between-fix interval sum / elapsed | 85 s / 85 s |
| Nominal uniform-duration total | 70 s |
| Path length / displacement | 10.6936 m / 10.5385 m |
| Path − displacement | ≈ 0.1551 m |
| Mean path speed / displacement rate | ≈ 0.126 m/s / ≈ 0.124 m/s |

This replay is bookkeeping over invented fixes. It establishes no navigation performance, safety envelope, localization accuracy or field-robot claim. The [replay contract exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) distinguishes duration between fixes from accumulated sampled intervals ([programming-8](#/course/programming/lesson/programming-8)), and the [paired evidence exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) keeps units and coverage explicit before any mean is reported ([statistics-9](#/course/statistics/lesson/statistics-9)). These are separate synthetic exercises and no data crosses between them.

## Common mistakes

Omitting frame labels, negating translation without rotating it, treating directions as points and confusing repeatability with calibration accuracy all change the interpretation. Using degrees in rδφ exaggerates the result. A perfectly invertible matrix can still describe an incorrect real calibration, so round-trip algebra is necessary evidence with limited scope.

## Limits of this lesson

The construction is planar and locally linear for uncertainty propagation. Camera projection, three-dimensional hand-eye calibration, covariance estimation and actual reference metrology need further work. Choices and numbers assess selected calculations, not a calibration implementation or physical accuracy. The [Modern Robotics transformation supplement](https://modernrobotics.northwestern.edu/nu-gm-book-resource/3-3-1-homogeneous-transformation-matrices/) is link-only. Original explanation, map and parameters are CC BY 4.0; no diagram or teaching asset was imported. Qualified review and workload measurement remain absent.
