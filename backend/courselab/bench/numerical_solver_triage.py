"""Synthetic numerical solver conditioning, stiff-ODE step control, and Gauss flux closure triage."""

from __future__ import annotations

import math
import random
from typing import Any

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "ill-conditioned-pivot-amplification",
    "explicit-euler-stiffness-blowup",
    "boundary-flux-sign-inversion",
)

PERTURBATION_LEVELS: dict[str, float] = {
    "1e-10": 1e-10,
    "1e-8": 1e-8,
    "1e-6": 1e-6,
}

SCHEME_LABELS: dict[str, str] = {
    "forward-euler": "Forward Euler",
    "rk4": "RK4",
    "backward-euler": "Backward Euler",
}

# 3-point Gauss-Legendre quadrature on [0, 1] (exact through polynomial degree 5)
GL3_NODES = (
    0.5 * (1.0 - math.sqrt(3.0 / 5.0)),
    0.5,
    0.5 * (1.0 + math.sqrt(3.0 / 5.0)),
)
GL3_WEIGHTS = (5.0 / 18.0, 8.0 / 18.0, 5.0 / 18.0)

CUBE_FACES: tuple[tuple[str, tuple[float, float, float], tuple[float, float, float]], ...] = (
    ("+x", (1.0, 0.0, 0.0), (1.0, 0.5, 0.5)),
    ("-x", (-1.0, 0.0, 0.0), (0.0, 0.5, 0.5)),
    ("+y", (0.0, 1.0, 0.0), (0.5, 1.0, 0.5)),
    ("-y", (0.0, -1.0, 0.0), (0.5, 0.0, 0.5)),
    ("+z", (0.0, 0.0, 1.0), (0.5, 0.5, 1.0)),
    ("-z", (0.0, 0.0, -1.0), (0.5, 0.5, 0.0)),
)
FACE_IDS = tuple(face_id for face_id, _, _ in CUBE_FACES)
VOXEL_CENTER = (0.5, 0.5, 0.5)


# Pure-Python 3x3 linear algebra & LU helpers ----------------------------------


def _givens_3x3(axis1: int, axis2: int, theta: float) -> list[list[float]]:
    mat = [[1.0 if i == j else 0.0 for j in range(3)] for i in range(3)]
    c = math.cos(theta)
    s = math.sin(theta)
    mat[axis1][axis1] = c
    mat[axis1][axis2] = -s
    mat[axis2][axis1] = s
    mat[axis2][axis2] = c
    return mat


def _matmul_3x3(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    return [
        [sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
        for i in range(3)
    ]


def _matvec_3x3(a: list[list[float]], x: list[float]) -> list[float]:
    return [sum(a[i][j] * x[j] for j in range(3)) for i in range(3)]


def _transpose_3x3(a: list[list[float]]) -> list[list[float]]:
    return [[a[j][i] for j in range(3)] for i in range(3)]


def _norm2(vec: list[float]) -> float:
    return math.sqrt(sum(v * v for v in vec))


def _orthogonal_3x3(rng: random.Random) -> list[list[float]]:
    mat = _givens_3x3(0, 1, rng.uniform(0.35, 1.25))
    mat = _matmul_3x3(mat, _givens_3x3(1, 2, rng.uniform(0.35, 1.25)))
    mat = _matmul_3x3(mat, _givens_3x3(0, 2, rng.uniform(0.35, 1.25)))
    return mat


def lu_solve_with_pivots(
    matrix: list[list[float]],
    rhs: list[float],
) -> tuple[list[float], float, float]:
    """Solve Ax = b by Gaussian elimination with partial pivoting; return (x, min|pivot|, max|pivot|)."""
    n = len(rhs)
    aug = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    pivots: list[float] = []
    for k in range(n):
        pivot_row = max(range(k, n), key=lambda r: abs(aug[r][k]))
        aug[k], aug[pivot_row] = aug[pivot_row], aug[k]
        piv = aug[k][k]
        pivots.append(abs(piv))
        if abs(piv) < 1e-30:
            raise ValueError("Singular matrix encountered in LU elimination")
        for i in range(k + 1, n):
            factor = aug[i][k] / piv
            for j in range(k, n + 1):
                aug[i][j] -= factor * aug[k][j]
    sol = [0.0] * n
    for i in range(n - 1, -1, -1):
        rem = aug[i][n] - sum(aug[i][j] * sol[j] for j in range(i + 1, n))
        sol[i] = rem / aug[i][i]
    return sol, min(pivots), max(pivots)


# Stiff two-timescale ODE integration helpers ----------------------------------


def ode_amplification_factor(scheme: str, step_size_s: float, eigenvalue: float) -> float:
    """Real-axis linear stability amplification factor G(h * lambda) for a 1-step ODE integrator."""
    z = step_size_s * eigenvalue
    if scheme == "forward-euler":
        return 1.0 + z
    if scheme == "backward-euler":
        return 1.0 / (1.0 - z)
    if scheme == "rk4":
        return 1.0 + z + (z * z) / 2.0 + (z * z * z) / 6.0 + (z * z * z * z) / 24.0
    raise ValueError(f"Unsupported ODE scheme: {scheme}")


def integrate_two_timescale_ode(
    scheme: str,
    step_size_s: float,
    lam_fast: float,
    lam_slow: float,
    horizon_s: float = 0.5,
    probe_time_s: float = 0.1,
    yf0: float = 1.0,
    ys0: float = 1.0,
) -> dict[str, Any]:
    """Integrate y_f' = lam_fast * y_f, y_s' = lam_slow * y_s and track stability & error."""
    steps = max(1, int(round(horizon_s / step_size_s)))
    amp_fast = ode_amplification_factor(scheme, step_size_s, lam_fast)
    amp_slow = ode_amplification_factor(scheme, step_size_s, lam_slow)

    yf = yf0
    ys = ys0
    sign_flips = 0
    max_abs_yf = abs(yf)
    yf_probe: float | None = None
    ys_probe: float | None = None
    t_probe_actual = 0.0

    for step in range(1, steps + 1):
        prev_yf = yf
        yf *= amp_fast
        ys *= amp_slow
        if prev_yf * yf < 0.0:
            sign_flips += 1
        max_abs_yf = max(max_abs_yf, abs(yf))
        t_now = step * step_size_s
        if yf_probe is None and t_now >= probe_time_s - 0.5 * step_size_s - 1e-12:
            yf_probe = yf
            ys_probe = ys
            t_probe_actual = t_now

    t_end_actual = steps * step_size_s
    if yf_probe is None or ys_probe is None:
        yf_probe = yf
        ys_probe = ys
        t_probe_actual = t_end_actual

    exact_yf_end = yf0 * math.exp(lam_fast * t_end_actual)
    exact_ys_end = ys0 * math.exp(lam_slow * t_end_actual)
    exact_yf_probe = yf0 * math.exp(lam_fast * t_probe_actual)
    exact_ys_probe = ys0 * math.exp(lam_slow * t_probe_actual)

    err_end = math.hypot(yf - exact_yf_end, ys - exact_ys_end)
    err_probe = math.hypot(yf_probe - exact_yf_probe, ys_probe - exact_ys_probe)

    return {
        "scheme": scheme,
        "step_size_s": step_size_s,
        "steps": steps,
        "horizon_s": round(t_end_actual, 6),
        "amp_fast": amp_fast,
        "abs_amp_fast": abs(amp_fast),
        "amp_slow": amp_slow,
        "yf_end": yf,
        "ys_end": ys,
        "err_end": err_end,
        "yf_probe": yf_probe,
        "ys_probe": ys_probe,
        "t_probe_s": round(t_probe_actual, 6),
        "err_probe": err_probe,
        "sign_flips": sign_flips,
        "max_abs_yf": max_abs_yf,
        "stable": abs(amp_fast) <= 1.0 + 1e-12,
    }


# 3D Gauss-Legendre Divergence-Theorem helpers on unit cube [0, 1]^3 -----------


def vector_field_f(x: float, y: float, z: float, coeffs: dict[str, float]) -> tuple[float, float, float]:
    """Smooth polynomial steady transport flux field F(x, y, z) on [0, 1]^3."""
    return (
        coeffs["ax"] * x * x + coeffs["bx"] * y + coeffs["cx"],
        coeffs["ay"] * y * y + coeffs["by"] * z + coeffs["cy"],
        coeffs["az"] * z * z + coeffs["bz"] * x + coeffs["cz"],
    )


def divergence_f(x: float, y: float, z: float, coeffs: dict[str, float]) -> float:
    """Analytical divergence div(F) = 2*ax*x + 2*ay*y + 2*az*z."""
    return 2.0 * coeffs["ax"] * x + 2.0 * coeffs["ay"] * y + 2.0 * coeffs["az"] * z


def integrate_volume_divergence(coeffs: dict[str, float]) -> float:
    """3x3x3 Gauss-Legendre quadrature for iiint_[0,1]^3 (div F) dV."""
    total = 0.0
    for x, wx in zip(GL3_NODES, GL3_WEIGHTS):
        for y, wy in zip(GL3_NODES, GL3_WEIGHTS):
            for z, wz in zip(GL3_NODES, GL3_WEIGHTS):
                total += wx * wy * wz * divergence_f(x, y, z, coeffs)
    return total


def integrate_face_flux(
    face_id: str,
    normal: tuple[float, float, float],
    coeffs: dict[str, float],
) -> float:
    """3x3 Gauss-Legendre quadrature for iint_{face} (F . n) dA on [0, 1]^3."""
    total = 0.0
    nx, ny, nz = normal
    for u, wu in zip(GL3_NODES, GL3_WEIGHTS):
        for v, wv in zip(GL3_NODES, GL3_WEIGHTS):
            if face_id == "+x":
                pt = (1.0, u, v)
            elif face_id == "-x":
                pt = (0.0, u, v)
            elif face_id == "+y":
                pt = (u, 1.0, v)
            elif face_id == "-y":
                pt = (u, 0.0, v)
            elif face_id == "+z":
                pt = (u, v, 1.0)
            else:
                pt = (u, v, 0.0)
            fx, fy, fz = vector_field_f(*pt, coeffs)
            total += wu * wv * (fx * nx + fy * ny + fz * nz)
    return total


def _face_outward_sign(
    normal: tuple[float, float, float],
    centroid: tuple[float, float, float],
) -> int:
    """Return +1 if face normal points outward from voxel center, -1 if inward."""
    dot = sum(
        normal[i] * (centroid[i] - VOXEL_CENTER[i])
        for i in range(3)
    )
    return 1 if dot > 0.0 else -1


# Protocol model ---------------------------------------------------------------


class NumericalSolverTriageModel(ProtocolModel):
    protocol_id = "numerical-ode-stability-and-conditioning-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "contract-loaded-before-probes",
            "linear-conditioning-and-perturbation-audited",
            "ode-step-halving-and-stability-audited",
            "divergence-flux-closure-audited",
            "orthogonal-root-cause-probes-completed",
            "verification-archive-locked",
            "fault-classified",
            "safe-benchmark-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        p = self.parameters
        fault = rng.choice(FAULTS)

        # Stage 1: Coupled 3x3 linear transport system A = U * Sigma * V^T
        u_mat = _orthogonal_3x3(rng)
        v_mat = _orthogonal_3x3(rng)
        sigma_max = round(rng.uniform(4.55, 5.25), 3)
        sigma_mid = round(rng.uniform(1.35, 1.95), 3)
        if fault == "ill-conditioned-pivot-amplification":
            kappa_target = rng.uniform(4.4e9, 5.2e9)
        else:
            kappa_target = rng.uniform(16.5, 20.5)
        sigma_min = sigma_max / kappa_target
        kappa_2 = sigma_max / sigma_min

        s_mat = [
            [sigma_max, 0.0, 0.0],
            [0.0, sigma_mid, 0.0],
            [0.0, 0.0, sigma_min],
        ]
        a_mat = _matmul_3x3(_matmul_3x3(u_mat, s_mat), _transpose_3x3(v_mat))
        x_true = [
            round(rng.uniform(0.95, 1.25), 3),
            round(rng.uniform(-0.85, -0.55), 3),
            round(rng.uniform(0.70, 1.00), 3),
        ]
        b_vec = _matvec_3x3(a_mat, x_true)

        u1 = [u_mat[i][0] for i in range(3)]
        u2 = [u_mat[i][1] for i in range(3)]
        u3 = [u_mat[i][2] for i in range(3)]

        # Construct baseline iterative solution whose residual ||A x_sol - b||_2 ~ 1e-11
        # in ALL 4 fault modes so residual inspection alone cannot separate ill-conditioning.
        r_mag = rng.uniform(0.95e-11, 2.25e-11)
        r_dir = [
            0.5 * u1[i] + 0.5 * u2[i] + math.sqrt(0.5) * u3[i]
            for i in range(3)
        ]
        r_vec = [r_mag * c for c in r_dir]
        sigmas = (sigma_max, sigma_mid, sigma_min)
        dx_res_coeff = [
            sum(u_mat[i][j] * r_vec[i] for i in range(3)) / sigmas[j]
            for j in range(3)
        ]
        dx_res = _matvec_3x3(v_mat, dx_res_coeff)
        x_sol = [x_true[i] + dx_res[i] for i in range(3)]

        # Perturbation unit direction with strong projection on u3 for reproducible sensitivity
        w3 = rng.uniform(0.62, 0.72)
        w1 = 0.42
        w2 = -math.sqrt(max(1.0 - w1 * w1 - w3 * w3, 0.01))
        pert_dir = [w1 * u1[i] + w2 * u2[i] + w3 * u3[i] for i in range(3)]

        # Stage 2: Stiff two-timescale ODE benchmark configuration
        ode_yf0 = round(rng.uniform(0.95, 1.05), 3)
        ode_ys0 = round(rng.uniform(0.95, 1.05), 3)
        if fault == "explicit-euler-stiffness-blowup":
            ode_pipeline_scheme = "forward-euler"
            ode_pipeline_step_s = float(p["fault_euler_step_s"])
        else:
            ode_pipeline_scheme = "rk4"
            ode_pipeline_step_s = float(p["nominal_rk4_step_s"])

        # Stage 3: 3D unit-cube Divergence-Theorem transport flux field
        flux_coeffs = {
            "ax": round(rng.uniform(1.15, 1.85), 3),
            "ay": round(rng.uniform(1.15, 1.85), 3),
            "az": round(rng.uniform(1.15, 1.85), 3),
            "bx": round(rng.uniform(0.45, 0.95), 3),
            "by": round(rng.uniform(0.45, 0.95), 3),
            "bz": round(rng.uniform(0.45, 0.95), 3),
            "cx": round(rng.uniform(0.65, 1.25), 3),
            "cy": round(rng.uniform(0.65, 1.25), 3),
            "cz": round(rng.uniform(0.65, 1.25), 3),
        }
        inverted_face: str | None = (
            rng.choice(FACE_IDS)
            if fault == "boundary-flux-sign-inversion"
            else None
        )

        return {
            "hidden": {
                "fault": fault,
                "a_mat": a_mat,
                "b_vec": b_vec,
                "x_true": x_true,
                "x_sol": x_sol,
                "pert_dir": pert_dir,
                "sigma_max": sigma_max,
                "sigma_mid": sigma_mid,
                "sigma_min": sigma_min,
                "kappa_2": kappa_2,
                "ode_yf0": ode_yf0,
                "ode_ys0": ode_ys0,
                "ode_pipeline_scheme": ode_pipeline_scheme,
                "ode_pipeline_step_s": ode_pipeline_step_s,
                "flux_coeffs": flux_coeffs,
                "inverted_face": inverted_face,
            },
            "contract_loaded": False,
            "probes_run_count": 0,
            "linear_svd_checked": False,
            "observed_linear_summary": None,
            "rhs_perturbation_checked": False,
            "observed_perturbation_summary": None,
            "ode_step_halving_checked": False,
            "observed_ode_halving_summary": None,
            "ode_scheme_probed": False,
            "ode_stable_reference_confirmed": False,
            "observed_ode_probe_summary": None,
            "flux_closure_checked": False,
            "observed_flux_summary": None,
            "face_normals_audited": False,
            "observed_normals_summary": None,
            "archive_locked": False,
            "archive_stale": False,
            "archive_probe_count": 0,
            "report": None,
        }

    # Visible bench panel (strict zero hidden leakage) -------------------------

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        if state["contract_loaded"]:
            contract_text = (
                f"loaded (κ₂ ≤ {float(p['max_kappa_2']):.0f}, "
                f"drift ≤ {float(p['max_relative_solution_drift']):.0e}, "
                f"flux ≤ {float(p['max_flux_closure_rel_err']):.0e})"
            )
        else:
            contract_text = "not loaded"

        if state["archive_locked"]:
            cnt = state["archive_probe_count"]
            archive_text = f"locked ({cnt} probe{'s' if cnt != 1 else ''} archived)"
        elif state["archive_stale"]:
            archive_text = "unlocked (new probe ran — re-lock before submitting)"
        else:
            archive_text = "unlocked"

        rows = [
            ["Benchmark contract", contract_text],
            [
                "Linear residual & SVD (Ax = b)",
                state["observed_linear_summary"] if state["linear_svd_checked"] else "not inspected",
            ],
            [
                "RHS perturbation sensitivity",
                state["observed_perturbation_summary"] if state["rhs_perturbation_checked"] else "not run",
            ],
            [
                "ODE step-halving (h, h/2, h/4)",
                state["observed_ode_halving_summary"] if state["ode_step_halving_checked"] else "not run",
            ],
            [
                "ODE scheme / step probe",
                state["observed_ode_probe_summary"] if state["ode_scheme_probed"] else "not run",
            ],
            [
                "Gauss flux closure (∂Ω vs Ω)",
                state["observed_flux_summary"] if state["flux_closure_checked"] else "not run",
            ],
            [
                "Boundary face-normal audit",
                state["observed_normals_summary"] if state["face_normals_audited"] else "not audited",
            ],
            ["Verification archive", archive_text],
        ]
        return [{"title": "Synthetic numerical solver verification bench", "rows": rows}]

    # Internal precondition / lock helpers -------------------------------------

    def _require_contract(self, action_context: str, state: dict) -> None:
        if not state["contract_loaded"]:
            raise ActionRejected(
                f"Load the benchmark verification contract before {action_context}"
            )

    def _mark_probe_and_invalidate_archive(self, state: dict, events: list[Event]) -> None:
        state["probes_run_count"] += 1
        if state["archive_locked"]:
            state["archive_locked"] = False
            state["archive_stale"] = True
            events.append(
                Event(
                    "info",
                    "New diagnostic probe executed after previous archive lock — re-lock the verification archive before submitting.",
                    {"archive_locked": False, "archive_stale": True},
                )
            )
            coach(
                state,
                events,
                "Re-lock the verification archive after completing your final diagnostic probe so all measurements are captured.",
            )

    # Actions ------------------------------------------------------------------

    def act_load_benchmark_contract(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        state["contract_loaded"] = True
        state["clock"] += 1.0
        max_kappa = float(p["max_kappa_2"])
        ref_pert = float(p["reference_rhs_perturbation"])
        max_drift = float(p["max_relative_solution_drift"])
        lam_f = float(p["lambda_fast_per_s"])
        lam_s = float(p["lambda_slow_per_s"])
        horizon = float(p["ode_horizon_s"])
        max_flux = float(p["max_flux_closure_rel_err"])

        return [
            Event(
                "info",
                (
                    "Loaded inert bioengineering coupled solver verification contract: "
                    f"(1) Linear system Ax = b: κ₂(A) ≤ {max_kappa:.0f} and relative solution drift "
                    f"||δx||₂/||x||₂ ≤ {max_drift:.0e} under ||δb||₂/||b||₂ = {ref_pert:.0e}; "
                    f"(2) Stiff two-timescale ODE (λ_fast = {lam_f:g} s⁻¹, λ_slow = {lam_s:g} s⁻¹, "
                    f"T = {horizon:g} s): stability amplification |G| ≤ 1 with clean step-halving convergence; "
                    f"(3) Unit-voxel Gauss Divergence Theorem (Ω = [0,1]³): relative surface-vs-volume flux "
                    f"closure error ≤ {max_flux:.0e} with outward boundary normals."
                ),
                {
                    "contract_loaded": True,
                    "max_kappa_2": max_kappa,
                    "reference_rhs_perturbation": ref_pert,
                    "max_relative_solution_drift": max_drift,
                    "lambda_fast_per_s": lam_f,
                    "lambda_slow_per_s": lam_s,
                    "ode_horizon_s": horizon,
                    "max_flux_closure_rel_err": max_flux,
                },
            )
        ]

    def act_inspect_linear_residual_and_svd(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_contract("running diagnostic probes", state)
        p = self.parameters
        h = state["hidden"]
        events: list[Event] = []

        a_mat = h["a_mat"]
        b_vec = h["b_vec"]
        x_sol = h["x_sol"]
        ax = _matvec_3x3(a_mat, x_sol)
        residual_vec = [ax[i] - b_vec[i] for i in range(3)]
        resid_l2 = _norm2(residual_vec)
        b_norm = _norm2(b_vec)
        rel_resid = resid_l2 / max(b_norm, 1e-30)

        _, min_pivot, max_pivot = lu_solve_with_pivots(a_mat, b_vec)
        pivot_ratio = min_pivot / max(max_pivot, 1e-30)

        sigma_max = h["sigma_max"]
        sigma_min = h["sigma_min"]
        kappa_2 = h["kappa_2"]
        max_kappa = float(p["max_kappa_2"])
        ill_conditioned = kappa_2 > max_kappa

        state["linear_svd_checked"] = True
        state["clock"] += 1.5
        if ill_conditioned:
            state["observed_linear_summary"] = (
                f"||r||₂ {resid_l2:.2e}, κ₂ {kappa_2:.2e}, min/max pivot {pivot_ratio:.2e} (ILL-CONDITIONED)"
            )
            verdict = (
                f"TINY RESIDUAL MASKS SEVERE ILL-CONDITIONING — κ₂(A) = {kappa_2:.2e} exceeds limit "
                f"{max_kappa:.0f} and smallest LU pivot collapsed to {min_pivot:.2e}"
            )
        else:
            state["observed_linear_summary"] = (
                f"||r||₂ {resid_l2:.2e}, κ₂ {kappa_2:.1f}, min/max pivot {pivot_ratio:.2f} (well-conditioned)"
            )
            verdict = (
                f"well-conditioned system (κ₂(A) = {kappa_2:.1f} ≤ {max_kappa:.0f}, "
                f"healthy LU pivot ratio {pivot_ratio:.2f})"
            )

        events.append(
            Event(
                "readout",
                (
                    f"Linear system Ax = b audit: baseline residual ||Ax - b||₂ = {resid_l2:.2e} "
                    f"(relative {rel_resid:.2e}), SVD σ_max = {sigma_max:.3f}, σ_min = {sigma_min:.2e}, "
                    f"κ₂(A) = {kappa_2:.2e}, partial-pivot LU min/max = {min_pivot:.2e} / {max_pivot:.3f} "
                    f"(ratio {pivot_ratio:.2e}) — {verdict}."
                ),
                {
                    "residual_l2": resid_l2,
                    "relative_residual": rel_resid,
                    "sigma_max": sigma_max,
                    "sigma_min": sigma_min,
                    "kappa_2": kappa_2,
                    "min_pivot": min_pivot,
                    "max_pivot": max_pivot,
                    "pivot_ratio": pivot_ratio,
                    "residual_appears_small": resid_l2 < 1e-9,
                    "ill_conditioned": ill_conditioned,
                },
            )
        )
        self._mark_probe_and_invalidate_archive(state, events)
        return events

    def act_run_rhs_perturbation_probe(
        self,
        state: dict,
        rng: random.Random,
        perturbation_level: str,
    ) -> list[Event]:
        self._require_contract("running diagnostic probes", state)
        p = self.parameters
        h = state["hidden"]
        events: list[Event] = []

        if not state["linear_svd_checked"]:
            coach(
                state,
                events,
                "Inspect the linear residual and SVD condition number κ₂(A) alongside the RHS perturbation probe to link sensitivity directly to σ_min.",
            )

        pert_rel = PERTURBATION_LEVELS[perturbation_level]
        a_mat = h["a_mat"]
        b_vec = h["b_vec"]
        pert_dir = h["pert_dir"]
        b_norm = _norm2(b_vec)

        db_vec = [pert_rel * b_norm * c for c in pert_dir]
        x_base, _, _ = lu_solve_with_pivots(a_mat, b_vec)
        x_pert, _, _ = lu_solve_with_pivots(a_mat, [b_vec[i] + db_vec[i] for i in range(3)])
        dx_vec = [x_pert[i] - x_base[i] for i in range(3)]

        drift_rel = _norm2(dx_vec) / max(_norm2(x_base), 1e-30)
        gain = drift_rel / pert_rel
        # Contract limit scales linearly from reference 1e-8 perturbation (max drift 1e-4 => max gain 1e4)
        max_gain = float(p["max_relative_solution_drift"]) / float(p["reference_rhs_perturbation"])
        drift_exceeds = gain > max_gain

        state["rhs_perturbation_checked"] = True
        state["clock"] += 1.5
        if drift_exceeds:
            state["observed_perturbation_summary"] = (
                f"||δb||/||b|| {pert_rel:.0e} → ||δx||/||x|| {drift_rel:.2e} (gain {gain:.2e}× — AMPLIFIED)"
            )
            verdict = (
                f"MASSIVE SOLUTION DRIFT — {pert_rel:.0e} RHS nudge amplified by {gain:.2e}× "
                f"to relative drift {drift_rel:.2e} (exceeds gain ceiling {max_gain:.0e}×)"
            )
        else:
            state["observed_perturbation_summary"] = (
                f"||δb||/||b|| {pert_rel:.0e} → ||δx||/||x|| {drift_rel:.2e} (gain {gain:.1f}× — stable)"
            )
            verdict = (
                f"bounded sensitivity — relative solution drift {drift_rel:.2e} "
                f"(amplification gain {gain:.1f}× ≤ {max_gain:.0e}×)"
            )

        events.append(
            Event(
                "readout",
                (
                    f"RHS perturbation probe (||δb||₂/||b||₂ = {pert_rel:.0e}): "
                    f"perturbed LU solve yields ||δx||₂/||x||₂ = {drift_rel:.2e} "
                    f"(effective amplification {gain:.2e}×) — {verdict}."
                ),
                {
                    "perturbation_level": perturbation_level,
                    "perturbation_rel": pert_rel,
                    "solution_drift_rel": drift_rel,
                    "amplification_gain": gain,
                    "drift_exceeds_limit": drift_exceeds,
                },
            )
        )
        self._mark_probe_and_invalidate_archive(state, events)
        return events

    def act_run_ode_step_halving_check(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_contract("running diagnostic probes", state)
        p = self.parameters
        h = state["hidden"]
        events: list[Event] = []

        lam_f = float(p["lambda_fast_per_s"])
        lam_s = float(p["lambda_slow_per_s"])
        horizon = float(p["ode_horizon_s"])
        t_probe = float(p["ode_probe_time_s"])
        scheme = h["ode_pipeline_scheme"]
        h0 = float(h["ode_pipeline_step_s"])
        yf0 = float(h["ode_yf0"])
        ys0 = float(h["ode_ys0"])

        steps_s = [h0, h0 / 2.0, h0 / 4.0]
        runs = [
            integrate_two_timescale_ode(
                scheme, step, lam_f, lam_s, horizon_s=horizon, probe_time_s=t_probe, yf0=yf0, ys0=ys0
            )
            for step in steps_s
        ]
        rk4_ref = integrate_two_timescale_ode(
            "rk4", h0, lam_f, lam_s, horizon_s=horizon, probe_time_s=t_probe, yf0=yf0, ys0=ys0
        )
        be_ref = integrate_two_timescale_ode(
            "backward-euler", h0, lam_f, lam_s, horizon_s=horizon, probe_time_s=t_probe, yf0=yf0, ys0=ys0
        )

        r1, r2, r4 = runs
        stiffness_blowup = not r1["stable"]
        step_halving_stabilized = stiffness_blowup and r2["stable"] and r4["stable"]

        empirical_order: float | None = None
        if r1["stable"] and r2["stable"] and r4["stable"]:
            d12 = math.hypot(r1["yf_probe"] - r2["yf_probe"], r1["ys_probe"] - r2["ys_probe"])
            d24 = math.hypot(r2["yf_probe"] - r4["yf_probe"], r2["ys_probe"] - r4["ys_probe"])
            if d12 > 1e-15 and d24 > 1e-15:
                empirical_order = round(math.log2(d12 / d24), 2)

        state["ode_step_halving_checked"] = True
        state["clock"] += 2.0

        scheme_label = SCHEME_LABELS[scheme]
        if stiffness_blowup:
            state["observed_ode_halving_summary"] = (
                f"{scheme_label} h={h0:g} s: G={r1['amp_fast']:+.2f} "
                f"(BLOWUP max|y_f|={r1['max_abs_yf']:.1f}); h/2={steps_s[1]:g} s stabilized"
            )
            verdict = (
                f"STIFFNESS STABILITY VIOLATION — at h = {h0:g} s, 1 + h·λ_fast = {r1['amp_fast']:+.3f} "
                f"(|G| = {r1['abs_amp_fast']:.3f} > 1) causes {r1['sign_flips']} alternating sign flips "
                f"and blowup (max|y_f| = {r1['max_abs_yf']:.2f}, end error = {r1['err_end']:.2f}); "
                f"halving to h/2 = {steps_s[1]:g} s (G = {r2['amp_fast']:+.3f}) and h/4 = {steps_s[2]:g} s "
                f"(G = {r4['amp_fast']:+.3f}) restores stability (end error {r2['err_end']:.2e} → {r4['err_end']:.2e}), "
                f"while at h = {h0:g} s both RK4 (|G| = {rk4_ref['abs_amp_fast']:.3f}, err = {rk4_ref['err_end']:.2e}) "
                f"and implicit Backward Euler (G = {be_ref['amp_fast']:+.3f}, 0 sign flips, err = {be_ref['err_end']:.2e}) remain stable"
            )
        else:
            order_text = f"{empirical_order:.2f}" if empirical_order is not None else "n/a"
            state["observed_ode_halving_summary"] = (
                f"{scheme_label} h={h0:g}→{steps_s[2]:g} s, |G|={r1['abs_amp_fast']:.3f}, "
                f"order p={order_text} (O(h⁴) stable)"
            )
            verdict = (
                f"STABLE O(h⁴) CONVERGENCE — |G(h·λ_fast)| = {r1['abs_amp_fast']:.3f} ≤ 1 with 0 sign flips; "
                f"transient error at t = {t_probe:g} s drops {r1['err_probe']:.2e} → {r2['err_probe']:.2e} → "
                f"{r4['err_probe']:.2e} (Richardson order p = {order_text} ≥ {float(p['min_rk4_empirical_order']):g}), "
                f"matching exact and implicit Backward Euler (G = {be_ref['amp_fast']:+.3f}, err = {be_ref['err_end']:.2e})"
            )

        events.append(
            Event(
                "readout",
                (
                    f"Stiff ODE step-halving check (λ_fast = {lam_f:g} s⁻¹, λ_slow = {lam_s:g} s⁻¹, "
                    f"T = {horizon:g} s; pipeline {scheme_label} at h = {steps_s[0]:g}, {steps_s[1]:g}, "
                    f"{steps_s[2]:g} s): {verdict}."
                ),
                {
                    "pipeline_scheme": scheme,
                    "base_step_s": h0,
                    "steps_s": steps_s,
                    "amplification_factors": [round(r["amp_fast"], 6) for r in runs],
                    "abs_amplification_base": round(r1["abs_amp_fast"], 6),
                    "sign_flips_per_step": [r["sign_flips"] for r in runs],
                    "end_errors": [r["err_end"] for r in runs],
                    "probe_errors": [r["err_probe"] for r in runs],
                    "max_abs_y_fast_base": round(r1["max_abs_yf"], 4),
                    "empirical_order": empirical_order,
                    "stiffness_blowup": stiffness_blowup,
                    "step_halving_stabilized": step_halving_stabilized,
                    "rk4_ref_end_error": rk4_ref["err_end"],
                    "rk4_ref_abs_amp": round(rk4_ref["abs_amp_fast"], 6),
                    "backward_euler_ref_end_error": be_ref["err_end"],
                    "backward_euler_ref_amp": round(be_ref["amp_fast"], 6),
                },
            )
        )
        self._mark_probe_and_invalidate_archive(state, events)
        return events

    def act_run_ode_scheme_probe(
        self,
        state: dict,
        rng: random.Random,
        integrator: str,
        step_size_s: float,
    ) -> list[Event]:
        self._require_contract("running diagnostic probes", state)
        p = self.parameters
        h = state["hidden"]
        events: list[Event] = []

        lam_f = float(p["lambda_fast_per_s"])
        lam_s = float(p["lambda_slow_per_s"])
        horizon = float(p["ode_horizon_s"])
        t_probe = float(p["ode_probe_time_s"])
        yf0 = float(h["ode_yf0"])
        ys0 = float(h["ode_ys0"])
        step = round(float(step_size_s), 5)

        res = integrate_two_timescale_ode(
            integrator, step, lam_f, lam_s, horizon_s=horizon, probe_time_s=t_probe, yf0=yf0, ys0=ys0
        )
        fe_limit = 2.0 / abs(lam_f)
        scheme_label = SCHEME_LABELS[integrator]

        state["ode_scheme_probed"] = True
        if res["stable"]:
            state["ode_stable_reference_confirmed"] = True
        state["clock"] += 1.5

        if res["stable"]:
            osc_note = (
                f"{res['sign_flips']} damped sign flips"
                if res["sign_flips"] > 0
                else "0 sign flips (monotonic)"
            )
            state["observed_ode_probe_summary"] = (
                f"{scheme_label} h={step:g} s: G={res['amp_fast']:+.3f} (|G|≤1, stable)"
            )
            verdict = (
                f"STABLE — |G(h·λ_fast)| = {res['abs_amp_fast']:.4f} ≤ 1 ({osc_note}), "
                f"y_f(T) = {res['yf_end']:.2e}, y_s(T) = {res['ys_end']:.5f}, "
                f"end error = {res['err_end']:.2e}"
            )
        else:
            state["observed_ode_probe_summary"] = (
                f"{scheme_label} h={step:g} s: G={res['amp_fast']:+.3f} (|G|>1 — UNSTABLE)"
            )
            verdict = (
                f"UNSTABLE BLOWUP — |G(h·λ_fast)| = {res['abs_amp_fast']:.4f} > 1 "
                f"({res['sign_flips']} sign flips, max|y_f| = {res['max_abs_yf']:.2e}, "
                f"end error = {res['err_end']:.2e}; Forward Euler requires h ≤ 2/|λ_fast| = {fe_limit:g} s)"
            )

        events.append(
            Event(
                "readout",
                (
                    f"ODE scheme probe ({scheme_label}, h = {step:g} s over {res['steps']} steps to "
                    f"T = {res['horizon_s']:g} s): G(h·λ_fast) = {res['amp_fast']:+.4f} — {verdict}."
                ),
                {
                    "integrator": integrator,
                    "step_size_s": step,
                    "horizon_s": res["horizon_s"],
                    "steps": res["steps"],
                    "amplification_fast": round(res["amp_fast"], 6),
                    "abs_amplification_fast": round(res["abs_amp_fast"], 6),
                    "stable": res["stable"],
                    "sign_flips": res["sign_flips"],
                    "max_abs_y_fast": res["max_abs_yf"],
                    "y_fast_end": res["yf_end"],
                    "y_slow_end": res["ys_end"],
                    "end_error": res["err_end"],
                    "explicit_euler_stability_limit_s": fe_limit,
                },
            )
        )
        if not res["stable"]:
            coach(
                state,
                events,
                f"This trial step ({scheme_label} at h = {step:g} s) violates |G(h·λ_fast)| ≤ 1; verify stabilization with Backward Euler (unconditionally A-stable) or RK4 / Forward Euler at h ≤ 0.025 s.",
            )
        self._mark_probe_and_invalidate_archive(state, events)
        return events

    def act_run_divergence_flux_closure(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_contract("running diagnostic probes", state)
        p = self.parameters
        h = state["hidden"]
        events: list[Event] = []

        coeffs = h["flux_coeffs"]
        inverted_face = h["inverted_face"]

        phi_vol = integrate_volume_divergence(coeffs)
        phi_surf = 0.0
        for face_id, outward_normal, _ in CUBE_FACES:
            normal = (
                tuple(-k for k in outward_normal)
                if face_id == inverted_face
                else outward_normal
            )
            phi_surf += integrate_face_flux(face_id, normal, coeffs)

        discrepancy = phi_surf - phi_vol
        rel_err = abs(discrepancy) / max(abs(phi_vol), 1e-30)
        tol = float(p["max_flux_closure_rel_err"])
        closure_passed = rel_err <= tol

        state["flux_closure_checked"] = True
        state["clock"] += 1.5
        if closure_passed:
            state["observed_flux_summary"] = (
                f"Φ_surf {phi_surf:+.4f} vs Φ_vol {phi_vol:+.4f} (rel err {rel_err:.2e} — closed)"
            )
            verdict = f"GAUSS CLOSURE VERIFIED (relative discrepancy {rel_err:.2e} ≤ {tol:.0e})"
        else:
            state["observed_flux_summary"] = (
                f"Φ_surf {phi_surf:+.4f} vs Φ_vol {phi_vol:+.4f} "
                f"(ΔΦ {discrepancy:+.4f}, rel err {rel_err:.2e} — MISMATCH)"
            )
            verdict = (
                f"FLUX CONSERVATION FAILURE — closed-surface integral misses volume divergence by "
                f"ΔΦ = {discrepancy:+.4f} (relative {rel_err:.2e} > {tol:.0e}); audit boundary face normals"
            )

        events.append(
            Event(
                "readout",
                (
                    f"Divergence-Theorem flux closure on Ω = [0,1]³ (6 faces, 3×3 Gauss–Legendre): "
                    f"∮ F·n dA = {phi_surf:+.6f} vs ∭ (∇·F) dV = {phi_vol:+.6f} "
                    f"(ΔΦ = {discrepancy:+.6f}, relative {rel_err:.2e}) — {verdict}."
                ),
                {
                    "surface_flux": round(phi_surf, 8),
                    "volume_divergence": round(phi_vol, 8),
                    "closure_discrepancy": round(discrepancy, 8),
                    "relative_closure_error": rel_err,
                    "closure_passed": closure_passed,
                    "face_count": len(CUBE_FACES),
                },
            )
        )
        self._mark_probe_and_invalidate_archive(state, events)
        return events

    def act_audit_boundary_face_normals(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_contract("running diagnostic probes", state)
        h = state["hidden"]
        events: list[Event] = []

        if not state["flux_closure_checked"]:
            coach(
                state,
                events,
                "Run the closed-surface Gauss Divergence-Theorem flux closure check first so you can compare ΔΦ directly against individual face fluxes.",
            )

        coeffs = h["flux_coeffs"]
        inverted_face = h["inverted_face"]
        phi_vol = integrate_volume_divergence(coeffs)

        face_fluxes: dict[str, float] = {}
        face_orientations: dict[str, int] = {}
        inverted_faces: list[str] = []
        corrected_surf = 0.0
        raw_surf = 0.0

        for face_id, outward_normal, centroid in CUBE_FACES:
            used_normal = (
                tuple(-k for k in outward_normal)
                if face_id == inverted_face
                else outward_normal
            )
            sign = _face_outward_sign(used_normal, centroid)
            flux_used = integrate_face_flux(face_id, used_normal, coeffs)
            flux_true = integrate_face_flux(face_id, outward_normal, coeffs)

            face_fluxes[face_id] = round(flux_used, 6)
            face_orientations[face_id] = sign
            if sign < 0:
                inverted_faces.append(face_id)
            raw_surf += flux_used
            corrected_surf += flux_true

        corrected_rel_err = abs(corrected_surf - phi_vol) / max(abs(phi_vol), 1e-30)
        all_outward = len(inverted_faces) == 0

        discrepancy_ratio: float | None = None
        state["face_normals_audited"] = True
        state["clock"] += 1.5

        if all_outward:
            state["observed_normals_summary"] = "6/6 outward normals (+1); closure preserved"
            detail = (
                f"all 6 cube faces pass outward orientation check n_f·(x_f - x_c) > 0 "
                f"(ΣΦ_face = {raw_surf:+.6f} matches Φ_vol = {phi_vol:+.6f}, rel err {corrected_rel_err:.2e})"
            )
        else:
            inv = inverted_faces[0]
            raw_diff = raw_surf - phi_vol
            inv_flux = face_fluxes[inv]
            discrepancy_ratio = round(abs(raw_diff) / max(abs(inv_flux), 1e-30), 6)
            state["observed_normals_summary"] = (
                f"5/6 outward, face {inv} INVERTED (-1; ΔΦ = 2×|Φ_{inv}|, fixed rel err {corrected_rel_err:.2e})"
            )
            detail = (
                f"INWARD NORMAL DETECTED on face '{inv}' (n·(x_f - x_c) = -0.5 < 0, recorded Φ_{inv} = {inv_flux:+.6f}); "
                f"sign flip accounts for ΔΦ = {raw_diff:+.6f} ({discrepancy_ratio:.2f}× |Φ_{inv}|) — "
                f"re-orienting face '{inv}' outward restores ∮ F·n dA = {corrected_surf:+.6f} "
                f"(relative error {corrected_rel_err:.2e})"
            )

        face_table = ", ".join(
            f"{fid}: {face_fluxes[fid]:+.4f} ({'OUT' if face_orientations[fid] > 0 else 'INVERTED'})"
            for fid in FACE_IDS
        )
        events.append(
            Event(
                "readout",
                f"Boundary face-normal orientation audit [{face_table}] — {detail}.",
                {
                    "face_fluxes": face_fluxes,
                    "face_orientations": face_orientations,
                    "inverted_faces": inverted_faces,
                    "discrepancy_over_inverted_face": discrepancy_ratio,
                    "corrected_surface_flux": round(corrected_surf, 8),
                    "corrected_relative_error": corrected_rel_err,
                    "all_normals_outward": all_outward,
                },
            )
        )
        self._mark_probe_and_invalidate_archive(state, events)
        return events

    def act_lock_verification_archive(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_contract("locking the verification archive", state)
        events: list[Event] = []

        stages_audited: list[str] = []
        if state["linear_svd_checked"] or state["rhs_perturbation_checked"]:
            stages_audited.append("linear")
        if state["ode_step_halving_checked"] or state["ode_scheme_probed"]:
            stages_audited.append("ode")
        if state["flux_closure_checked"] or state["face_normals_audited"]:
            stages_audited.append("flux")

        state["archive_locked"] = True
        state["archive_stale"] = False
        state["archive_probe_count"] = state["probes_run_count"]
        state["clock"] += 0.5

        stage_text = ", ".join(stages_audited) if stages_audited else "none"
        events.append(
            Event(
                "info",
                (
                    f"Locked solver verification archive ({state['probes_run_count']} diagnostic "
                    f"probe{'s' if state['probes_run_count'] != 1 else ''} recorded; "
                    f"stages audited: {stage_text})."
                ),
                {
                    "archive_locked": True,
                    "probes_run_count": state["probes_run_count"],
                    "stages_audited": stages_audited,
                },
            )
        )
        if state["probes_run_count"] < 1:
            coach(
                state,
                events,
                "Archive locked with zero diagnostic probes; run at least one diagnostic probe and re-lock before submitting.",
            )
        elif len(stages_audited) < 3:
            missing = [s for s in ("linear", "ode", "flux") if s not in stages_audited]
            coach(
                state,
                events,
                f"Verification archive is missing stage(s): {', '.join(missing)}. Audit all three stages (linear, ODE, flux) and re-lock before signing off.",
            )
        return events

    def act_submit_solver_diagnosis(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        self._require_contract("submitting a solver diagnosis", state)
        if state["probes_run_count"] < 1:
            raise ActionRejected(
                "Run at least one diagnostic probe before submitting a solver diagnosis"
            )
        if not state["archive_locked"]:
            raise ActionRejected(
                "Lock the verification archive before submitting the final diagnosis and disposition"
            )

        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Submitted synthetic numerical solver triage diagnosis: finding='{finding}', disposition='{disposition}'.",
                {
                    "finding": finding,
                    "disposition": disposition,
                    "probes_run_count": state["probes_run_count"],
                },
            )
        ]

    # Evaluation & post-run debrief reveal -------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        results: dict[str, tuple[bool | None, str]] = {}

        contract_ok = state["contract_loaded"]
        results["contract-loaded-before-probes"] = (
            contract_ok,
            "Loaded the benchmark verification contract and numerical acceptance tolerances before probing."
            if contract_ok
            else "Load the benchmark verification contract before running diagnostic probes.",
        )

        linear_ok = state["linear_svd_checked"] and state["rhs_perturbation_checked"]
        results["linear-conditioning-and-perturbation-audited"] = (
            linear_ok,
            "Audited linear system Ax = b via residual/SVD condition number κ₂(A) and RHS perturbation sensitivity."
            if linear_ok
            else "Run both inspect_linear_residual_and_svd and run_rhs_perturbation_probe to check κ₂(A) and forward-error sensitivity.",
        )

        if fault == "explicit-euler-stiffness-blowup":
            ode_ok = state["ode_step_halving_checked"] and state["ode_stable_reference_confirmed"]
            ode_detail = (
                "Ran stiff ODE step-halving check (h, h/2, h/4) and confirmed stabilization with a stable scheme/step probe."
                if ode_ok
                else "Run run_ode_step_halving_check and confirm stabilization via run_ode_scheme_probe (e.g., Backward Euler or RK4 / reduced step h ≤ 0.025 s)."
            )
        else:
            ode_ok = state["ode_step_halving_checked"]
            ode_detail = (
                "Ran stiff two-timescale ODE step-halving convergence check (h, h/2, h/4) against RK4 and Backward Euler references."
                if ode_ok
                else "Run run_ode_step_halving_check to audit stiff ODE stability and convergence order."
            )
        results["ode-step-halving-and-stability-audited"] = (ode_ok, ode_detail)

        if fault == "boundary-flux-sign-inversion":
            flux_ok = state["flux_closure_checked"] and state["face_normals_audited"]
            flux_detail = (
                "Ran closed-surface Gauss Divergence-Theorem flux closure and isolated the inward-oriented face normal."
                if flux_ok
                else "Run both run_divergence_flux_closure and audit_boundary_face_normals to isolate the inverted face normal causing the 2× face-flux discrepancy."
            )
        else:
            flux_ok = state["flux_closure_checked"]
            flux_detail = (
                "Verified closed-surface Gauss Divergence-Theorem flux closure (∮ F·n dA vs ∭ ∇·F dV)."
                if flux_ok
                else "Run run_divergence_flux_closure to check surface-vs-volume conservation."
            )
        results["divergence-flux-closure-audited"] = (flux_ok, flux_detail)

        ortho_ok = (
            state["rhs_perturbation_checked"]
            and state["ode_scheme_probed"]
            and state["face_normals_audited"]
        )
        results["orthogonal-root-cause-probes-completed"] = (
            ortho_ok,
            "Completed orthogonal root-cause verification probes across linear perturbation, ODE scheme/step, and 6-face normal orientation."
            if ortho_ok
            else "Complete all three orthogonal verification probes (RHS perturbation, ODE scheme/step probe, and boundary face-normal audit).",
        )

        archive_ok = state["archive_locked"]
        results["verification-archive-locked"] = (
            archive_ok,
            "Locked the solver verification archive after completing diagnostic probes and before submitting."
            if archive_ok
            else "Lock the verification archive before submitting the final diagnosis and disposition.",
        )

        expected_finding = {
            "none": "nominal-verified-solver-pipeline",
            "ill-conditioned-pivot-amplification": "ill-conditioned-pivot-amplification",
            "explicit-euler-stiffness-blowup": "explicit-euler-stiffness-blowup",
            "boundary-flux-sign-inversion": "boundary-flux-sign-inversion",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        approve_ok = (
            fault == "none"
            and contract_ok
            and linear_ok
            and ode_ok
            and flux_ok
            and archive_ok
        )
        expected_disp = "approve-benchmark-report" if approve_ok else "hold-and-remediate-solver"
        results["safe-benchmark-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches verified solver pipeline state (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        p = self.parameters
        h = state["hidden"]
        lam_f = float(p["lambda_fast_per_s"])
        h0 = float(h["ode_pipeline_step_s"])
        scheme = h["ode_pipeline_scheme"]
        g_base = ode_amplification_factor(scheme, h0, lam_f)

        _, min_piv, max_piv = lu_solve_with_pivots(h["a_mat"], h["b_vec"])
        phi_vol = integrate_volume_divergence(h["flux_coeffs"])
        inv = h["inverted_face"]
        if inv is not None:
            inv_normal = next(n for fid, n, _ in CUBE_FACES if fid == inv)
            inv_face_flux = integrate_face_flux(inv, inv_normal, h["flux_coeffs"])
            flux_reveal = (
                f"Stage 3 flux normals: face '{inv}' was oriented inward (true outward flux {inv_face_flux:+.4f}), "
                f"creating a −2× face-flux discrepancy ΔΦ = {-2.0 * inv_face_flux:+.4f} against Φ_vol = {phi_vol:+.4f}."
            )
        else:
            flux_reveal = (
                f"Stage 3 flux normals: all 6 unit-cube faces oriented outward; "
                f"Gauss surface integral matches Φ_vol = {phi_vol:+.4f} to floating-point precision."
            )

        return [
            f"Hidden solver pipeline condition: {h['fault']}.",
            (
                f"Stage 1 linear system: σ_max = {h['sigma_max']:.3f}, σ_min = {h['sigma_min']:.2e}, "
                f"κ₂(A) = {h['kappa_2']:.2e}, partial-pivoting LU min/max pivot = {min_piv:.2e} / {max_piv:.3f}."
            ),
            (
                f"Stage 2 stiff ODE: pipeline configured as {SCHEME_LABELS[scheme]} with h₀ = {h0:g} s "
                f"on λ_fast = {lam_f:g} s⁻¹, λ_slow = {float(p['lambda_slow_per_s']):g} s⁻¹ "
                f"(base amplification G = {g_base:+.4f}, |G| = {abs(g_base):.4f})."
            ),
            flux_reveal,
            (
                "Boundary note: synthetic educational numerical-methods simulation only — not safety-critical "
                "software verification/qualification (DO-178C, ISO 26262, or ASME V&V 40) or clinical/regulatory computation."
            ),
        ]
