# Computer Vision, 3D Perception, SLAM & Motion Planning for Autonomous Labs & Robotics

Version: 0.2.0.

## Course description

First-principles computer vision, 3D perception, SLAM, and motion planning for autonomous laboratories and robotics linking pinhole camera projection, intrinsic calibration and radial lens distortion, extrinsic rigid transforms $SE(3)$, planar homography and ArUco fiducial lab-deck registration, epipolar geometry, essential and fundamental matrices and stereo rectification, stereo disparity triangulation and quadratic depth uncertainty, image filtering, spatial gradients and sub-pixel edge/centroid localization for microplate and pipette tips, feature descriptors, RANSAC outlier iteration bounds and PnP 6-DoF pose estimation, image-based visual servoing (IBVS) interaction matrix and closed-loop gain stability, Bayes filtering, Extended Kalman Filter (EKF) localization and covariance drift, pose-graph SLAM, loop closure and information-matrix conditioning, occupancy grids, log-odds sensor fusion and configuration-space (C-space) obstacle inflation, graph search (Dijkstra, A*, admissible heuristics) and kinematic reachability, sampling-based motion planning (PRM, RRT/RRT*) and collision-clearance margins, synthetic virtual labs, trajectory time-scaling under velocity/torque bounds and open-hardware lab-arm error/BOM economics, cumulative perception-to-grasp error-budget synthesis, and calibration identifiability and occlusion case analysis. Original, unreviewed, and formative-only.

## Status and scope

This is a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is an original, unreviewed, formative-only partial course package (maturity: partial) and provides no university credit, academic credential, HR credentialing, or semester equivalency. All geometry, perception, calibration, and planning records are synthetic-original teaching models; all third-party sources are link-only. It is strictly non-operational and does not grant physical robot ISO-10218 safety certification, collaborative robot force-limiting clearance, live actuator authorization, clinical laboratory automation approval, or regulatory validation.

## Prerequisites

Linear Algebra (`linear-algebra`), Programming (`programming`), and Robotics & Mechatronics (`robotics-mechatronics`); recommended Machine Learning for Autonomous Science (`machine-learning-autonomous-science`), Optics, Photonics & Microscopy (`optics-photonics-microscopy`), and Feedback Control (`feedback-control`).

## 14-week schedule

| Week | Topics | Lessons | Assessments |
|---|---|---|---|
| 1 | Pinhole camera projection, intrinsics K & radial lens distortion | Pinhole Camera Projection, Intrinsic Matrix K & Radial Lens Distortion | computer-vision-perception-autonomous-robotics-1-practice |
| 2 | Extrinsic rigid transforms SE(3), planar homography & ArUco fiducials | Extrinsic Rigid Transforms SE(3), Planar Homography & ArUco Fiducial Lab-Deck Registration | computer-vision-perception-autonomous-robotics-2-practice |
| 3 | Epipolar geometry, essential/fundamental matrices & stereo rectification | Epipolar Geometry, Essential & Fundamental Matrices & Stereo Rectification | computer-vision-perception-autonomous-robotics-3-practice |
| 4 | Stereo disparity triangulation & quadratic depth uncertainty | Stereo Disparity Triangulation & Quadratic Depth Uncertainty Scaling | computer-vision-perception-autonomous-robotics-4-practice |
| 5 | Image filtering, gradients & sub-pixel labware localization | Image Filtering, Spatial Gradients & Sub-Pixel Edge/Centroid Localization for Labware | computer-vision-perception-autonomous-robotics-5-practice |
| 6 | Feature descriptors, RANSAC outlier bounds & PnP 6-DoF pose | Feature Descriptors, RANSAC Outlier Iteration Bounds & PnP 6-DoF Pose Estimation | computer-vision-perception-autonomous-robotics-6-practice |
| 7 | Image-based visual servoing (IBVS) interaction matrix & gain stability | Image-Based Visual Servoing (IBVS), Interaction Matrix & Closed-Loop Gain Stability | computer-vision-perception-autonomous-robotics-7-practice |
| 8 | Bayes filtering, Extended Kalman Filter (EKF) & covariance drift | Bayes Filtering, Extended Kalman Filter (EKF) Localization & Covariance Drift | computer-vision-perception-autonomous-robotics-8-practice |
| 9 | Pose-graph SLAM, loop closure & information-matrix conditioning | Pose-Graph SLAM, Loop Closure & Information-Matrix Conditioning | computer-vision-perception-autonomous-robotics-9-practice |
| 10 | Occupancy grids, log-odds fusion & C-space obstacle inflation | Occupancy Grids, Log-Odds Sensor Fusion & Configuration-Space (C-Space) Obstacle Inflation | computer-vision-perception-autonomous-robotics-10-practice |
| 11 | Graph search (Dijkstra, A*, heuristics) & kinematic reachability | Graph Search (Dijkstra, A*, Admissible Heuristics) & Manipulator Kinematic Reachability | computer-vision-perception-autonomous-robotics-11-practice |
| 12 | Sampling-based motion planning (PRM, RRT/RRT*) & synthetic perception virtual lab | Sampling-Based Motion Planning (PRM, RRT/RRT*) & Collision-Clearance Margins; Virtual Lab: Synthetic Camera Calibration, Stereo Error & RANSAC/RRT Benchmark Reconciliation | computer-vision-perception-autonomous-robotics-12-practice, computer-vision-perception-autonomous-robotics-13-lab |
| 13 | Trajectory time-scaling & lab-arm BOM economics plus capstone project guide | Trajectory Time-Scaling Under Velocity/Torque Bounds & Open-Hardware Lab-Arm Error/BOM Economics; Capstone Project Guide: Synthetic Autonomous Lab-Deck Vision, Stereo & Motion-Planning Audit | computer-vision-perception-autonomous-robotics-14-practice, computer-vision-perception-autonomous-robotics-project-rehearsal-practice |
| 14 | Cumulative perception-to-grasp synthesis, calibration identifiability & capstone case | Cumulative Synthesis: Coupled Perception-to-Grasp Error Budget & Motion-Timing Balance; Case Analysis: Calibration Identifiability, Occlusion Failure Modes & Non-Operational Scope Audit | computer-vision-perception-autonomous-robotics-16-practice, computer-vision-perception-autonomous-robotics-17-practice, computer-vision-perception-autonomous-robotics-integrative-project, computer-vision-perception-autonomous-robotics-case |

## Learning outcomes

- **computer-vision-perception-autonomous-robotics-outcome-1** (analyze): Formulate pinhole camera projection, intrinsic/extrinsic $SE(3)$ transformations, radial distortion models, planar homographies, epipolar constraints, and stereo disparity triangulation with quadratic depth-uncertainty bounds.
- **computer-vision-perception-autonomous-robotics-outcome-2** (apply): Apply spatial filtering, Sobel gradients, sub-pixel centroid/edge localization, feature descriptors, RANSAC outlier bounds, PnP 6-DoF pose estimation, and image-based visual servoing (IBVS) interaction matrices with discrete closed-loop stability checks.
- **computer-vision-perception-autonomous-robotics-outcome-3** (analyze): Evaluate recursive Bayes and Extended Kalman Filters (EKF), pose-graph SLAM loop-closure information conditioning, log-odds occupancy grids, and configuration-space (C-space) obstacle inflation for autonomous robotic workcells.
- **computer-vision-perception-autonomous-robotics-outcome-4** (evaluate): Analyze admissible graph search (Dijkstra, A*), manipulator kinematic reachability and manipulability, sampling-based planners (PRM, RRT/RRT*) with clearance margins, trapezoidal trajectory time-scaling under velocity/torque bounds, and open-hardware lab-arm BOM economics.
- **computer-vision-perception-autonomous-robotics-outcome-5** (evaluate): Reconcile synthetic camera-calibration, stereo depth-error, and RANSAC/RRT benchmark datasets against first-principles geometric models while preserving missing records and excluding physical regime breakdowns.
- **computer-vision-perception-autonomous-robotics-outcome-6** (create): Design and audit a synthetic autonomous lab-deck perception-to-grasp pipeline, diagnosing coupled sensitivity bottlenecks, calibration parameter identifiability, and occlusion failure modes while strictly separating teaching calculations from ISO-10218 safety certification, live actuator authorization, or clinical automation claims.

## Assessment and grading

All 19 assessments are formative or self-assessment (15 practice, 2 data-analysis practice including the synthetic virtual lab and capstone rehearsal, 1 optional ungraded project, and 1 ungraded case). Public practice solutions are released after an attempt. There are no summative grades, deadlines, late penalties, or protected exam keys.

## Readings and synthetic resources

Each of the 17 lessons has a rigorous original Markdown reading (`>= 1,100` words) with multi-line KaTeX derivations and fully worked examples, six to ten public practice items (118 total across numeric, symbolic, interactive graph, data-interpretation, structured, single-choice, and multiple-select formats, including 17 deterministic seeded variant sets), and four or five retrieval cards (80 total). Three synthetic CSV tables support the virtual lab (`labs/camera-calibration-reprojection-synthetic.csv`, `labs/stereo-disparity-depth-error-synthetic.csv`, and `labs/ransac-rrt-benchmark-synthetic.csv`), and two synthetic CSVs (`assignments/capstone-rehearsal.csv` and `assignments/capstone-candidates.csv`) plus a separate worked example support the optional capstone audit. All CSV rows are explicitly labeled `synthetic-original`.

## Library and accessibility notes

Equations are written in LaTeX with plain-text interpretations. No third-party figures or diagrams are imported. Accessibility review and assistive-technology verification of LaTeX and CSV tables are pending (`unreviewed`). Learners may inspect the synthetic CSVs with any plain-text editor, spreadsheet, or Python environment.

## Sources and comparator access

All seven comparator and reference sources are strictly link-only and registered in `content/sources/registry.json`: `cvpr-mit-6-801` (MIT OCW 6.801 — Machine Vision), `cvpr-mit-6-801-syllabus` (MIT OCW 6.801 Syllabus), `cvpr-mit-16-410` (MIT OCW 16.410 — Principles of Autonomy and Decision Making), `cvpr-mit-16-410-syllabus` (MIT OCW 16.410 Syllabus), `cvpr-mit-2-12` (MIT OCW 2.12 — Introduction to Robotics), `cvpr-opencv-docs` (OpenCV 4.x Documentation Portal), and `cvpr-nist-robotics` (NIST Intelligent Systems Division — Robotics & Perception). Access status logged on 2026-12-25: `url-checked-not-imported`. Link-only URLs do not imply endorsement, licensing, or course equivalence; zero third-party prose, figures, problem statements, or datasets were imported.
