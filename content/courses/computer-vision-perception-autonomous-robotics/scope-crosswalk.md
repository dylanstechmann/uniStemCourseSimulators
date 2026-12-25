# Scope Crosswalk

## Included quantitative scope

- Pinhole camera projection, homogeneous intrinsic matrix $K$, sensor pixel pitch and ground sampling distance, field of view, and Brown-Conrady radial lens distortion.
- Extrinsic rigid transformations $SE(3)$ (composition, inversion, hand-eye $A X = X B$ formulation), planar homography estimation, reprojection RMSE, and ArUco/fiducial angular lever-arm extrapolation error on robotic lab decks.
- Two-view epipolar geometry, essential matrix $E = [\mathbf{t}]_\times R$, fundamental matrix $F = K_2^{-T} E K_1^{-1}$, point-to-epipolar-line distance, Hartley isotropic normalization, cheirality checks, and stereo image rectification.
- Rectified stereo disparity triangulation ($z = f B / d$), quadratic depth uncertainty ($\delta z = z^2 \delta d / (f B)$), baseline-occlusion working range, and sub-pixel disparity estimation.
- 2D discrete convolution, separable Gaussian speedup, Sobel gradient magnitude and orientation, Canny hysteresis, intensity-weighted centroid localization, and parabolic sub-pixel peak interpolation for microplate wells and pipette tips.
- Harris corner structure tensor, Lowe descriptor ratio screening, RANSAC outlier iteration bounds ($N = \ln(1 - p) / \ln(1 - w^s)$), and Perspective-n-Point (PnP) 6-DoF pose estimation.
- Image-based visual servoing (IBVS) point-feature interaction matrix $L_s$, continuous exponential convergence, discrete sampled stability limits ($0 < \lambda T_s < 2$), and depth-estimate bias destabilization.
- Recursive Bayes filtering, Extended Kalman Filter (EKF) prediction and measurement update, precision addition, open-loop random-walk covariance drift, and Mahalanobis $\chi^2$ innovation gating.
- Pose-graph SLAM factor optimization, sparse Gauss-Newton information matrices, loop-closure variance reduction, condition-number improvement, and robust Huber loss weighting.
- Binary occupancy grids in log-odds form, clamping for dynamic workcells, Minkowski-sum configuration-space (C-space) obstacle inflation, and narrow-corridor passability margins.
- Graph search (Dijkstra, A*, admissible and consistent heuristics, weighted A* suboptimality bounds) and planar manipulator reachability annuli and Jacobian manipulability.
- Sampling-based motion planning (PRM, RRT, RRT* rewiring radius), narrow-passage sampling probability, swept-edge collision-checking step sizes, trapezoidal trajectory time-scaling under velocity/acceleration/torque limits, and open-hardware lab-arm BOM amortization.
- Synthetic camera-calibration, stereo depth-error, and RANSAC/RRT benchmark virtual labs, optional synthetic autonomous lab-deck capstone audit, cumulative perception-to-grasp error-budget synthesis, and calibration identifiability and occlusion case analysis.

## Explicitly excluded or deferred scope

- Physical robot ISO-10218 or ISO/TS 15066 collaborative-robot safety certification, safety-rated monitored stop / force-limiting validation, hardware E-stop wiring, and live industrial actuator authorization.
- Clinical laboratory automation validation (CLIA, CAP, FDA 21 CFR Part 11, IVD diagnostic liquid-handling release), biosafety containment verification, and pharmaceutical GMP qualification.
- Real-time GPU deep-learning object detection training, dense neural radiance fields, commercial vendor hardware procurement quotes, and live robot-controller firmware execution.
- Summative graded examinations, protected assessment keys, university academic credit, HR credentialing, and qualified human subject-matter review.

## Comparator read-status honesty

All seven link-only comparators and references in `content/sources/registry.json` (`cvpr-mit-6-801`, `cvpr-mit-6-801-syllabus`, `cvpr-mit-16-410`, `cvpr-mit-16-410-syllabus`, `cvpr-mit-2-12`, `cvpr-opencv-docs`, and `cvpr-nist-robotics`) were URL-checked on 2026-12-25 (`url-checked-not-imported`). No external prose, syllabus excerpts, problem sets, figures, or experimental datasets were imported or treated as equivalent.

## Prerequisite alignment

Builds directly on Linear Algebra (`linear-algebra`), Programming (`programming`), and Robotics & Mechatronics (`robotics-mechatronics`), with Machine Learning for Autonomous Science (`machine-learning-autonomous-science`), Optics, Photonics & Microscopy (`optics-photonics-microscopy`), and Feedback Control (`feedback-control`) recommended for deeper statistical learning, optical imaging, and closed-loop control context. Developed as a personal hobby and learning open-source STEM package with substantial AI assistance; all materials remain strictly original, unreviewed, and formative-only.
