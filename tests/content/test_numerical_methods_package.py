"""Numerical Methods 0.5.0 package validation, provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/numerical-methods"
CID = "numerical-methods"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))[
    "cards"
]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}
CURRICULUM = json.loads((ROOT / "content/curriculum-map.json").read_text(encoding="utf-8"))


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_solver_candidate(row: dict[str, str]) -> dict[str, float]:
    dx = float(row["domain_length_m"]) / float(row["num_intervals"])
    pe = float(row["velocity_m_s"]) * dx / float(row["diffusivity_m2_s"])
    fo = float(row["diffusivity_m2_s"]) * float(row["dt_s"]) / (dx**2)
    kappa = float(row["cg_kappa"])
    k_cg = float(row["cg_iters"])
    rho_cg = 2.0 * ((math.sqrt(kappa) - 1.0) / (math.sqrt(kappa) + 1.0)) ** k_cg
    edisc = float(row["error_const_c"]) * (dx**2)
    wtot = float(row["num_steps"]) * float(row["flops_per_step"])
    return {"dx": dx, "pe": pe, "fo": fo, "rho_cg": rho_cg, "edisc": edisc, "wtot": wtot}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def _rk4_step(func, t0: float, y0: float, h: float) -> float:
    k1 = func(t0, y0)
    k2 = func(t0 + 0.5 * h, y0 + 0.5 * h * k1)
    k3 = func(t0 + 0.5 * h, y0 + 0.5 * h * k2)
    k4 = func(t0 + h, y0 + h * k3)
    return y0 + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


def _fixed_point_cube_root(offset: float) -> float:
    x = 1.5
    for _ in range(100):
        x = (offset + x) ** (1.0 / 3.0)
    return x


def _grid_edges(rows: int, cols: int) -> set[tuple[int, int]]:
    def vid(r: int, c: int) -> int:
        return r * cols + c + 1

    edges: set[tuple[int, int]] = set()
    for r in range(rows):
        for c in range(cols):
            if r + 1 < rows:
                edges.add(tuple(sorted((vid(r, c), vid(r + 1, c)))))
            if c + 1 < cols:
                edges.add(tuple(sorted((vid(r, c), vid(r, c + 1)))))
    return edges


def _fill_edges(n: int, edges: set[tuple[int, int]], order: list[int] | None = None) -> int:
    active = {frozenset(edge) for edge in edges}
    fill = 0
    for vertex in order if order is not None else range(1, n + 1):
        neighbors = sorted({u for edge in active if vertex in edge for u in edge if u != vertex})
        for i, a in enumerate(neighbors):
            for b in neighbors[i + 1 :]:
                key = frozenset((a, b))
                if key not in active:
                    active.add(key)
                    fill += 1
        active = {edge for edge in active if vertex not in edge}
    return fill


def _matvec(matrix: list[list[float]], vector: list[float]) -> list[float]:
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def _dot(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _norm(a: list[float]) -> float:
    return math.sqrt(_dot(a, a))


def _arnoldi_first_h21(matrix: list[list[float]], q1: list[float]) -> tuple[float, float]:
    w = _matvec(matrix, q1)
    h11 = _dot(q1, w)
    perp = [wi - h11 * q1i for wi, q1i in zip(w, q1)]
    return h11, _norm(perp)


def _solve_linear(matrix: list[list[float]], rhs: list[float]) -> list[float]:
    size = len(matrix)
    aug = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(size):
        pivot = max(range(col, size), key=lambda row: abs(aug[row][col]))
        aug[col], aug[pivot] = aug[pivot], aug[col]
        diag = aug[col][col]
        aug[col] = [value / diag for value in aug[col]]
        for row in range(size):
            if row != col:
                factor = aug[row][col]
                aug[row] = [a - factor * b for a, b in zip(aug[row], aug[col])]
    return [aug[row][-1] for row in range(size)]


def _gmres_ls_residual(hessenberg: list[list[float]], g: list[float]) -> float:
    cols = len(hessenberg[0])
    normal = [
        [
            sum(hessenberg[row][i] * hessenberg[row][j] for row in range(len(hessenberg)))
            for j in range(cols)
        ]
        for i in range(cols)
    ]
    rhs = [
        sum(hessenberg[row][i] * g[row] for row in range(len(hessenberg)))
        for i in range(cols)
    ]
    y = _solve_linear(normal, rhs)
    residual = [
        g[row] - sum(hessenberg[row][col] * y[col] for col in range(cols))
        for row in range(len(hessenberg))
    ]
    return _norm(residual)


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/solver-convergence-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pde-solver-rehearsal.csv")}

    # L1
    ulp100 = (2.0 ** (6 - 52)) * 1e14
    cond1 = 5000.0 / math.sqrt(5000.0**2 + 1.0)
    cancel1 = ((1.0000040 + 1.0) / 4.0e-6) * (2.0**-53) * 1.0e10

    # L2
    bisect2 = math.ceil(math.log2(2.5 / 1.0e-5))
    r_fp2 = _fixed_point_cube_root(4.0)
    gprime2 = (1.0 / 3.0) * ((4.0 + r_fp2) ** (-2.0 / 3.0))
    st0 = 0.7000
    st1 = math.cos(st0)
    st2 = math.cos(st1)
    steff2 = st0 - ((st1 - st0) ** 2) / (st2 - 2.0 * st1 + st0)

    # L3
    x1_3 = 2.0 - (2.0**3 - 10.0) / (3.0 * 2.0**2)
    x2_3 = x1_3 - (x1_3**3 - 10.0) / (3.0 * x1_3**2)
    sec2_3 = 3.0 - 2.0 * (3.0 - 2.0) / (2.0 - (-3.0))
    mn1_3 = 2.60 - 3.0 * (2.60 - 2.0) / (2.60 + 1.0)
    mn2_3 = mn1_3 - 3.0 * (mn1_3 - 2.0) / (mn1_3 + 1.0)

    # L4
    flops_lu4 = (2.0 / 3.0) * (600.0**3) / 1.0e8
    chol33_4 = math.sqrt(21.0 - 4.0 - 4.0)
    pert4 = 100.0 * (max(10.0 + 9.0, 9.0 + 8.0) * max(8.0 + 9.0, 9.0 + 10.0)) * 5.0e-4

    # L5
    k_a5 = math.sqrt(2.0 + (2.0e-4) ** 2) / 2.0e-4
    ey5 = math.sqrt(0.40**2 + 0.30**2)
    pinv5 = math.hypot(14.0 / 4.0, -6.0 / 2.5)

    # L6
    rho_j6 = 2.0 / 5.0
    cg_b6 = 2.0 * ((11.0 / 13.0) ** 12)
    cg_k6 = math.ceil(
        math.log(1.0e-4 / 2.0) / math.log((math.sqrt(100.0) - 1.0) / (math.sqrt(100.0) + 1.0))
    )

    # L7
    dd7 = (6.0 - 3.0) / 3.0
    cheb7 = 2.0 ** (-5)
    cheb_rem7 = ((2.0**6) / math.factorial(6)) * (2.0 * ((3.0 / 4.0) ** 6)) * 100.0

    # L8
    m1_8 = (-24.0 * 4.0 - 12.0) / 15.0
    hm8 = (5.0 / 384.0) * (0.05**4) * 16.0 * 1e4
    m1_c8 = -30.0 / 1.5
    m0_c8 = 6.0 - 0.5 * m1_c8
    bend8 = 2.0 * (0.5 / 3.0) * (m0_c8**2 + m0_c8 * m1_c8 + m1_c8**2)

    # L9
    rich9 = (4.0 * 2.1540 - 2.1720) / 3.0
    xg1, xg2 = 2.0 - 1.0 / math.sqrt(3.0), 2.0 + 1.0 / math.sqrt(3.0)
    gauss9 = (xg1**3 - 2.0 * xg1) + (xg2**3 - 2.0 * xg2)
    fdiff9 = 2.0 * math.sqrt(12.0 * 1.5e-16) * 1.0e8

    # L10
    rk4_10 = _rk4_step(lambda t, y: -y + 2.0 * t, 0.0, 1.0, 0.20)
    hnew10 = 0.90 * 0.10 * ((1.0e-6 / 3.2e-5) ** (1.0 / 5.0))
    gron10 = (0.40 * (0.050**2) / 1.50) * (math.exp(1.50 * 2.0) - 1.0) * 100.0

    # L11
    be11 = 1.0 / (1.0 + 49.0)
    tr11 = (1.0 - 20.0) / (1.0 + 20.0)
    bdf2_r11 = 1.0 / math.sqrt(3.0 - 2.0 * (-24.0))

    # L12
    sd12 = ((19.0 - 1.0) / (19.0 + 1.0)) ** 2
    bfgs12 = 2.0 + 1.0 / 3.0
    alpha_ex12 = (3.0**2 + 9.0**2) / (1.0 * ((-3.0) ** 2) + 9.0 * ((-9.0) ** 2))
    armijo12 = 2.0 * (1.0 - 0.20) * alpha_ex12

    # L13
    nm02, nm03 = traces["NM02"], traces["NM03"]
    nm02_p = math.log(float(nm02["error_coarse"]) / float(nm02["error_fine"])) / math.log(2.0)
    nm03_cg = (
        2.0
        * ((math.sqrt(float(nm03["cg_kappa"])) - 1.0) / (math.sqrt(float(nm03["cg_kappa"])) + 1.0))
        ** float(nm03["cg_iters"])
        * 100.0
    )

    # L14
    alias14 = abs(215.0 - 2.0 * 120.0)
    fft14 = 2048.0 / 11.0

    # L15 (project guide)
    r1m = eval_solver_candidate(reh["R_SOLVER_1"])

    # L16 (lesson 15)
    pois15 = 4.0 * (120.0**2) / (math.pi**2)
    dt_ftcs15 = (0.50 * (0.020**2)) / 4.0e-4

    # L17 (lesson 16)
    e1_16 = 2.0 * (0.025**2)
    e2_16 = 800.0 * (0.025**4)

    return {
        f"{CID}-1:ulp-spacing-bin64": (ulp100, ""),
        f"{CID}-1:rel-cond-number": (cond1, ""),
        f"{CID}-1:backward-error-forward-bound": (cancel1, ""),
        f"{CID}-2:bisection-steps": (bisect2, ""),
        f"{CID}-2:fixed-point-deriv": (gprime2, ""),
        f"{CID}-2:steffensen-first-iterate": (steff2, ""),
        f"{CID}-3:newton-two-steps": (x2_3, ""),
        f"{CID}-3:secant-step": (sec2_3, ""),
        f"{CID}-3:modified-newton-mult-root": (mn2_3, ""),
        f"{CID}-4:lu-flops-scale": (flops_lu4, ""),
        f"{CID}-4:cholesky-diag": (chol33_4, ""),
        f"{CID}-4:matrix-perturbation-bound": (pert4, ""),
        f"{CID}-5:normal-eq-cond": (k_a5, ""),
        f"{CID}-5:eckart-young-frob": (ey5, ""),
        f"{CID}-5:pseudoinverse-min-norm": (pinv5, ""),
        f"{CID}-6:jacobi-spectral-radius": (rho_j6, ""),
        f"{CID}-6:cg-energy-bound": (cg_b6, ""),
        f"{CID}-6:cg-steps-for-tolerance": (cg_k6, ""),
        f"{CID}-7:divided-diff-cubic": (dd7, ""),
        f"{CID}-7:chebyshev-monic-bound": (cheb7, ""),
        f"{CID}-7:chebyshev-remainder-bound": (cheb_rem7, ""),
        f"{CID}-8:natural-spline-m1": (m1_8, ""),
        f"{CID}-8:hall-meyer-bound": (hm8, ""),
        f"{CID}-8:clamped-spline-bending-energy": (bend8, ""),
        f"{CID}-9:richardson-deriv": (rich9, ""),
        f"{CID}-9:gauss-2pt-cubic": (gauss9, ""),
        f"{CID}-9:forward-diff-hopt-error": (fdiff9, ""),
        f"{CID}-10:rk4-single-step": (rk4_10, ""),
        f"{CID}-10:adaptive-step-update": (hnew10, ""),
        f"{CID}-10:gronwall-global-error-bound": (gron10, ""),
        f"{CID}-11:be-amplification": (be11, ""),
        f"{CID}-11:trapezoidal-ringing": (tr11, ""),
        f"{CID}-11:bdf2-stiff-root": (bdf2_r11, ""),
        f"{CID}-12:steepest-descent-ratio": (sd12, ""),
        f"{CID}-12:bfgs-hessian-entry": (bfgs12, ""),
        f"{CID}-12:armijo-backtracking-alpha": (armijo12, ""),
        f"{CID}-13:nm02-emp-order": (nm02_p, ""),
        f"{CID}-13:nm03-cg-bound": (nm03_cg, ""),
        f"{CID}-14:aliasing-freq": (alias14, "Hz"),
        f"{CID}-14:fft-speedup-ratio": (fft14, ""),
        f"{CID}-project-guide:rehearsal-r1-fo": (r1m["fo"], ""),
        f"{CID}-project-guide:rehearsal-r1-rho-cg": (r1m["rho_cg"] * 1e5, ""),
        f"{CID}-15:poisson-kappa": (pois15, ""),
        f"{CID}-15:ftcs-dt-max": (dt_ftcs15, "s"),
        f"{CID}-16:degen-m1-fine": (e1_16 * 1e3, ""),
        f"{CID}-16:degen-ratio": (e1_16 / e2_16, ""),
        # L17 sparse storage, elimination fill, symbolic fill
        f"{CID}-17:csc-storage-slots": (2.0 * 14.0 + 6.0 + 1.0, ""),
        f"{CID}-17:grid-natural-fill": (_fill_edges(9, _grid_edges(3, 3)), ""),
        f"{CID}-17:nnz-cholesky-factor": (
            9.0 + len(_grid_edges(3, 3)) + _fill_edges(9, _grid_edges(3, 3)),
            "",
        ),
        f"{CID}-17:grid-bandwidth": (12.0, ""),
        # L18 Arnoldi/GMRES
        f"{CID}-18:arnoldi-subdiagonal": (
            _arnoldi_first_h21([[4.0, 1.0, 0.0], [-1.0, 3.0, 1.0], [0.0, -1.0, 2.0]], [1.0, 0.0, 0.0])[1],
            "",
        ),
        f"{CID}-18:gmres-one-step-residual": (1.0 * 1.0 / math.hypot(4.0, 1.0), ""),
        f"{CID}-18:gmres-restart-cycles": (math.ceil(150.0 / 20.0), ""),
        f"{CID}-18:gmres-restart-contraction": (0.40**4, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/solver-convergence-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pde-solver-rehearsal.csv")}

    r_fp2v = _fixed_point_cube_root(7.0)
    x1_3v = 2.5 - (2.5**3 - 15.0) / (3.0 * 2.5**2)
    x2_3v = x1_3v - (x1_3v**3 - 15.0) / (3.0 * x1_3v**2)
    xg1v = 2.0 * (1.0 - 1.0 / math.sqrt(3.0))
    xg2v = 2.0 * (1.0 + 1.0 / math.sqrt(3.0))
    nm06 = traces["NM06"]
    r2m = eval_solver_candidate(reh["R_SOLVER_2"])

    return {
        (f"{CID}-1:ulp-spacing-bin64", "ulp-02"): ((2.0 ** (9 - 52)) * 1e13, ""),
        (f"{CID}-1:rel-cond-number", "cond-02"): (200.0 / math.sqrt(200.0**2 + 1.0), ""),
        (f"{CID}-2:bisection-steps", "bisect-02"): (math.ceil(math.log2(4.0 / 5.0e-5)), ""),
        (f"{CID}-2:fixed-point-deriv", "fp-02"): ((1.0 / 3.0) * ((7.0 + r_fp2v) ** (-2.0 / 3.0)), ""),
        (f"{CID}-3:newton-two-steps", "newton-02"): (x2_3v, ""),
        (f"{CID}-3:secant-step", "secant-02"): (4.0 - 5.0 * (4.0 - 3.0) / (5.0 - (-2.0)), ""),
        (f"{CID}-4:lu-flops-scale", "lu-02"): ((2.0 / 3.0) * (900.0**3) / 1.0e8, ""),
        (f"{CID}-4:cholesky-diag", "chol-02"): (math.sqrt(14.0 - 1.0 - 1.0), ""),
        (f"{CID}-5:normal-eq-cond", "qr-02"): (math.sqrt(2.0 + (5.0e-4) ** 2) / 5.0e-4, ""),
        (f"{CID}-5:eckart-young-frob", "svd-02"): (math.sqrt(0.60**2 + 0.80**2), ""),
        (f"{CID}-6:jacobi-spectral-radius", "jac-02"): (3.0 / 8.0, ""),
        (f"{CID}-6:cg-energy-bound", "cg-02"): (2.0 * ((14.0 / 16.0) ** 16), ""),
        (f"{CID}-7:divided-diff-cubic", "dd-02"): (2.0, ""),
        (f"{CID}-7:chebyshev-monic-bound", "cheb-02"): (2.0 ** (-6), ""),
        (f"{CID}-8:natural-spline-m1", "spline-02"): (-1.2, ""),
        (f"{CID}-8:hall-meyer-bound", "hm-02"): ((5.0 / 384.0) * (0.10**4) * 16.0 * 1e4, ""),
        (f"{CID}-9:richardson-deriv", "rich-02"): ((4.0 * 3.4120 - 3.4480) / 3.0, ""),
        (f"{CID}-9:gauss-2pt-cubic", "gauss-02"): (2.0 * ((xg1v**2 + 3.0) + (xg2v**2 + 3.0)), ""),
        (f"{CID}-10:rk4-single-step", "rk4-02"): (_rk4_step(lambda t, y: -2.0 * y + t, 0.0, 2.0, 0.20), ""),
        (f"{CID}-10:adaptive-step-update", "adapt-02"): (0.85 * 0.16 * ((1.0e-5 / 1.6e-4) ** 0.25), ""),
        (f"{CID}-11:be-amplification", "be-02"): (1.0 / (1.0 + 99.0), ""),
        (f"{CID}-11:trapezoidal-ringing", "tr-02"): ((1.0 - 50.0) / (1.0 + 50.0), ""),
        (f"{CID}-12:steepest-descent-ratio", "sd-02"): (((9.0 - 1.0) / (9.0 + 1.0)) ** 2, ""),
        (f"{CID}-12:bfgs-hessian-entry", "bfgs-02"): (4.0 + 4.0 / 5.0, ""),
        (f"{CID}-13:nm02-emp-order", "nm06-order"): (
            math.log(float(nm06["error_coarse"]) / float(nm06["error_fine"])) / math.log(2.0),
            "",
        ),
        (f"{CID}-13:nm03-cg-bound", "nm06-cg"): (
            2.0
            * ((math.sqrt(float(nm06["cg_kappa"])) - 1.0) / (math.sqrt(float(nm06["cg_kappa"])) + 1.0))
            ** float(nm06["cg_iters"])
            * 100.0,
            "",
        ),
        (f"{CID}-14:aliasing-freq", "alias-02"): (abs(170.0 - 2.0 * 100.0), "Hz"),
        (f"{CID}-14:fft-speedup-ratio", "fft-02"): (8192.0 / 13.0, ""),
        (f"{CID}-project-guide:rehearsal-r1-fo", "r2-fo"): (r2m["fo"], ""),
        (f"{CID}-project-guide:rehearsal-r1-rho-cg", "r2-rho-cg"): (r2m["rho_cg"] * 100.0, ""),
        (f"{CID}-15:poisson-kappa", "pois-02"): (4.0 * (200.0**2) / (math.pi**2), ""),
        (f"{CID}-15:ftcs-dt-max", "ftcs-02"): ((0.50 * (0.010**2)) / 2.5e-4, "s"),
        (f"{CID}-16:degen-m1-fine", "m1-02"): (1.0 * (0.020**2) * 1e3, ""),
        (f"{CID}-16:degen-ratio", "ratio-02"): ((1.0 * (0.020**2)) / (625.0 * (0.020**4)), ""),
        (f"{CID}-17:csc-storage-slots", "csc-02"): (2.0 * 21.0 + 8.0 + 1.0, ""),
        (f"{CID}-17:grid-natural-fill", "fill-02"): (_fill_edges(8, _grid_edges(2, 4)), ""),
        (f"{CID}-17:nnz-cholesky-factor", "nnz-02"): (
            8.0 + len(_grid_edges(2, 4)) + _fill_edges(8, _grid_edges(2, 4)),
            "",
        ),
        (f"{CID}-17:grid-bandwidth", "bw-02"): (20.0, ""),
        (f"{CID}-18:arnoldi-subdiagonal", "arnoldi-02"): (
            _arnoldi_first_h21([[5.0, 2.0, 0.0], [-2.0, 4.0, 1.0], [0.0, -1.0, 3.0]], [1.0, 0.0, 0.0])[1],
            "",
        ),
        (f"{CID}-18:gmres-one-step-residual", "gmres-02"): (1.0 * 4.0 / math.hypot(3.0, 4.0), ""),
        (f"{CID}-18:gmres-restart-cycles", "restart-02"): (math.ceil(120.0 / 25.0), ""),
        (f"{CID}-18:gmres-restart-contraction", "restart-contract-02"): (0.20**3, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/solver-convergence-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pde-solver-rehearsal.csv")}

    vieta_x1 = -1000.0 - math.sqrt(1000.0**2 - 1.0)
    ax0 = 1.20
    ax1 = (3.0 - ax0) ** (1.0 / 3.0)
    ax2 = (3.0 - ax1) ** (1.0 / 3.0)
    r3 = 10.0 ** (1.0 / 3.0)
    x1_n3 = 2.0 - (2.0**3 - 10.0) / 12.0
    m1_8 = (-24.0 * 4.0 - 12.0) / 15.0
    m2_8 = (12.0 - m1_8) / 4.0
    trap9 = 0.5 * (0.0 + 0.25 + 1.0 + 2.25 + 2.0)
    f1_12 = 3.0**2 + 1.2**2 - 10.0
    f2_12 = 3.0 - 1.2 - 2.0
    dx1_12 = (-f1_12 - 2.4 * f2_12) / 8.4
    dx2_12 = dx1_12 + f2_12
    nm04, nm06 = traces["NM04"], traces["NM06"]
    r1m = eval_solver_candidate(reh["R_SOLVER_1"])
    r2m = eval_solver_candidate(reh["R_SOLVER_2"])

    return {
        f"{CID}-1:cancellation-vieta-table": {
            "rat_1e5": 1.0e5 / (math.sqrt(1.0e8 + 1.0) + 1.0e4),
            "vieta_x2_1e4": (1.0 / vieta_x1) * 1e4,
            "digits_lost": math.log10(2.0 * (1.0e4**2)),
            "stability_diag": "0",
        },
        f"{CID}-2:aitken-multiplicity-table": {
            "aitken_val": ax0 - ((ax1 - ax0) ** 2) / (ax2 - 2.0 * ax1 + ax0),
            "mult_err_1e5": ((6.0 * 1.0e-15 / 12.0) ** (1.0 / 3.0)) * 1e5,
            "conv_sign": "0",
        },
        f"{CID}-3:newton-convergence-table": {
            "cn_val": 1.0 / r3,
            "e2_pred_1e5": (1.0 / r3) * ((x1_n3 - r3) ** 2) * 1e5,
            "eff_choice": "0",
        },
        f"{CID}-4:growth-factor-table": {
            "rho_nopiv": abs(1.0 - 2.0e4) / 2.0,
            "rho_piv": 1.0,
            "u22_piv": 2.0 - 1.0e-4,
            "piv_diag": "0",
        },
        f"{CID}-5:householder-tsvd-table": {
            "v1_entry": 16.0,
            "x_tsvd_norm": math.sqrt((2.0 / 10.0) ** 2 + (1.0 / 2.0) ** 2),
            "x_full_norm": math.sqrt((2.0 / 10.0) ** 2 + (1.0 / 2.0) ** 2 + (0.01 / 1.0e-4) ** 2),
            "qr_vs_norm": "0",
        },
        f"{CID}-6:iter-eigen-table": {
            "gs_rho": (2.0 / 5.0) ** 2,
            "omega_opt": 2.0 / (1.0 + math.sqrt(1.0 - 0.60**2)),
            "rayleigh_mu": (12.0 + 3.0 * (0.2**2)) / (1.0 + 0.2**2),
            "rq_order": "0",
        },
        f"{CID}-7:chebyshev-error-table": {
            "x0_cheb": math.cos(math.pi / 10.0),
            "exp_bound_1e3": (math.e / (120.0 * 16.0)) * 1e3,
            "rescaled_om4": 2.0 * ((6.0 / 4.0) ** 4),
            "runge_diag": "0",
        },
        f"{CID}-8:spline-eval-table": {
            "m2_val": m2_8,
            "s0_mid": (m1_8 / 6.0) * (0.5**3) + (2.0 - m1_8 / 6.0) * 0.5,
            "s1_mid": (
                (m1_8 / 6.0) * (0.5**3)
                + (m2_8 / 6.0) * (0.5**3)
                + (2.0 - m1_8 / 6.0) * 0.5
                + (0.0 - m2_8 / 6.0) * 0.5
            ),
            "bc_diag": "0",
        },
        f"{CID}-9:diff-quad-table": {
            "hopt_1e5": ((3.0 * 1.0e-15 / 24.0) ** (1.0 / 3.0)) * 1e5,
            "trap_t4": trap9,
            "trap_err": trap9 - 8.0 / 3.0,
            "gauss_deg": "0",
        },
        f"{CID}-10:rk-stability-table": {
            "r_heun": 1.0 - 0.60 + 0.5 * (0.60**2),
            "r_rk4_m2": 1.0 - 2.0 + 2.0 - 4.0 / 3.0 + 16.0 / 24.0,
            "hmax_rk4": 2.78529356 / 40.0,
            "lte_global": "0",
        },
        f"{CID}-11:stiff-solvers-table": {
            "stiff_ratio": 800.0 / 0.4,
            "fe_hmax": 2.0 / 800.0,
            "be_y1": (-1.0 + math.sqrt(1.0 + 4.0 * 0.25)) / (2.0 * 0.25),
            "l_stable_diag": "0",
        },
        f"{CID}-12:multivar-newton-table": {
            "j_det": -8.4,
            "x1_next": 3.0 + dx1_12,
            "x2_next": 1.2 + dx2_12,
            "curv_diag": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "nm04_p": math.log(float(nm04["error_coarse"]) / float(nm04["error_fine"])) / math.log(2.0),
            "nm04_be": 1.0 / (1.0 + float(nm04["stiff_lambda_dt"])),
            "nm06_be": 1.0 / (1.0 + float(nm06["stiff_lambda_dt"])),
            "nm04_diag": "0",
        },
        f"{CID}-14:dft-parseval-table": {
            "uhat_1": 4.0,
            "nyq_hz": 125.0,
            "spec_d2_mult": -36.0,
            "gibbs_diag": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_pe": r1m["pe"],
            "r2_pe": r2m["pe"],
            "r1_edisc_1e3": r1m["edisc"] * 1e3,
            "r2_wtot_1e9": r2m["wtot"] / 1e9,
            "decision": "0",
        },
        f"{CID}-15:pde-stability-table": {
            "pe_h": 0.90 * 0.012 / 6.0e-3,
            "cfl_sigma": 0.90 * 0.010 / 0.012,
            "vn_gpi": 1.0 - 4.0 * 0.40,
            "lax_diag": "0",
        },
        f"{CID}-16:error-budget-table": {
            "e2_fine_1e4": 800.0 * (0.025**4) * 1e4,
            "rf64_1e9": 1.8e7 * (2.0 ** (-53)) * 1e9,
            "rf32_val": 1.8e7 * (2.0 ** (-24)),
            "mms_probe": "0",
        },
        f"{CID}-17:ordering-fill-table": {
            "nnz_l_4x4_amd": 16.0 + 24.0 + 18.0,
            "fill_ratio_4x4": 27.0 / 18.0,
            "rcm_fill_avoided_ladder": 16.0 - 4.0,
            "ordering_diag": "0",
        },
        f"{CID}-18:cg-gmres-comparison-table": {
            "gmres_k2_residual": _gmres_ls_residual(
                [[4.0, -1.0], [1.0, 3.0], [0.0, 1.0]], [1.0, 0.0, 0.0]
            ),
            "cg_bound_k2": 2.0
            * ((math.sqrt(3.6408) - 1.0) / (math.sqrt(3.6408) + 1.0)) ** 2,
            "gmres_cg_ratio_k2": _gmres_ls_residual(
                [[4.0, -1.0], [1.0, 3.0], [0.0, 1.0]], [1.0, 0.0, 0.0]
            )
            / (
                2.0
                * ((math.sqrt(3.6408) - 1.0) / (math.sqrt(3.6408) + 1.0)) ** 2
            ),
            "cg_validity_diag": "0",
        },
    }


def test_numerical_methods_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.5.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["programming", "calculus-2", "linear-algebra"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["statistics"]
    assert len(MANIFEST["modules"]) == 19 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 57
    assert len(BANK) == 141 and len(CARDS) == 88 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 3
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 42

    expected_sources = {
        "numerical-methods-ref-mit-2086",
        "numerical-methods-ref-mit-2086-syllabus",
        "numerical-methods-ref-mit-2086-readings",
        "numerical-methods-ref-mit-18-335j",
        "numerical-methods-ref-mit-18-335j-syllabus",
        "numerical-methods-ref-mit-18-330",
        "numerical-methods-ref-mit-18-330-syllabus",
        "numerical-methods-ref-mit-18-085",
        "numerical-methods-ref-mit-18-085-syllabus",
        "numerical-methods-ref-nist-dlmf-ch3",
        "numerical-methods-ref-libretexts-scicomp",
    }
    mapped_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert mapped_sources == expected_sources

    catalog_ids = {node["id"] for node in CURRICULUM["catalog_only"]}
    if CID not in catalog_ids:
        for sid in expected_sources:
            src = REGISTRY[sid]
            assert src["reuse_mode"] in {"link-only-comparator", "link-only-reference"}
            assert src["imported_assets"] == [] and src["checksum"] is None
            assert src["permissions"] == {
                "linking": True,
                "quotation": False,
                "adaptation": False,
                "redistribution": False,
            }
            assert src["mapped_courses"] == [CID]

    q_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8"))
    reg = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1", Resource.from_contents(q_schema)
    )
    for schema_name, doc in [
        ("course.schema.json", MANIFEST),
        (
            "question-bank.schema.json",
            {
                "schema_version": "1.0",
                "course_id": CID,
                "license": "CC-BY-4.0",
                "questions": list(BANK.values()),
            },
        ),
    ]:
        jsonschema.Draft202012Validator(
            json.loads((ROOT / "content/schemas" / schema_name).read_text(encoding="utf-8")),
            registry=reg,
        ).validate(doc)

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("unreviewed", "formative-only", "do-178c", "fda", "dosing"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|patient dosing|clinical trial protocol|phase [123] trial|"
        r"fda clearance granted|ema marketing authorization|ind filing recipe|nda submission recipe)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not control_chars.search(raw), f"Control character in {path}"
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


def test_numerical_methods_numeric_completeness():
    actual_numeric = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric
    actual_variants = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_variant_map()) == actual_variants
    actual_di = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_numerical_methods_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_numerical_methods_variant_items_recompute_and_grade(
    key: tuple[str, str], expected: tuple[float, str]
):
    qid, vid = key
    val, unit = expected
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_numerical_methods_data_interpretation_items_recompute_and_grade(
    qid: str, expected_fields: dict[str, object]
):
    item = BANK[qid]
    response: dict[str, str] = {}
    for spec in item["solution_spec"]["field_specs"]:
        fid = spec["id"]
        exp = expected_fields[fid]
        if spec["type"] == "single_choice":
            assert str(spec["answer"]) == exp
            response[fid] = str(exp)
        else:
            assert spec["answer"] == pytest.approx(float(exp), abs=spec["tolerance"])
            response[fid] = f"{float(exp):.12g}"
    assert grade(item, AttemptRequest(response=response)).correct, qid
    first_fid = next(iter(response))
    bad = "1" if response[first_fid] == "0" else "9.99e8"
    assert not grade(item, AttemptRequest(response={**response, first_fid: bad})).correct


def test_numerical_methods_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_numerical_methods_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/solver-convergence-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"grid-sweep", "stiff-sweep"}

    for row in traces:
        p_emp = math.log(float(row["error_coarse"]) / float(row["error_fine"])) / math.log(2.0)
        assert p_emp == pytest.approx(float(row["measured_order"]), abs=1e-3)
        if row["evidence_status"] == "order-degradation-mismatch":
            assert abs(float(row["theoretical_order"]) - p_emp) > 1.5
        else:
            assert p_emp == pytest.approx(float(row["theoretical_order"]), abs=1e-3)
        kappa = float(row["cg_kappa"])
        k_cg = float(row["cg_iters"])
        rho_cg = 2.0 * ((math.sqrt(kappa) - 1.0) / (math.sqrt(kappa) + 1.0)) ** k_cg
        assert rho_cg == pytest.approx(float(row["cg_bound_ratio"]), rel=1e-4)
        if row["record_id"] != "NM05":
            be_pred = 1.0 / (1.0 + float(row["stiff_lambda_dt"]))
            assert be_pred == pytest.approx(float(row["measured_be_amp"]), abs=1e-4)

    nm05 = next(r for r in traces if r["record_id"] == "NM05")
    assert nm05["measured_be_amp"] == ""
    assert nm05["evidence_status"] == "stiff-channel-unrecorded"

    for row in load_csv("assignments/pde-solver-rehearsal.csv"):
        m = eval_solver_candidate(row)
        passes = (
            m["pe"] <= 2.00
            and m["fo"] <= 0.500
            and m["rho_cg"] <= 1.00e-4
            and m["edisc"] <= 2.50e-3
            and m["wtot"] <= 5.00e9
        )
        assert passes is (row["candidate_id"] == "R_SOLVER_1")

    project_passing = []
    for row in load_csv("assessment-specs/pde-solver-candidates.csv"):
        m = eval_solver_candidate(row)
        passes = (
            m["pe"] <= 2.00
            and m["fo"] <= 0.500
            and m["rho_cg"] <= 1.00e-4
            and m["edisc"] <= 2.50e-3
            and m["wtot"] <= 5.00e9
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_NM1", "P_NM4"]

    guide = (COURSE / "assignments/pde-solver-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_NM1", "P_NM2", "P_NM3", "P_NM4"):
        assert cid in guide
    assert "0.640" in guide


def test_numerical_methods_sparse_storage_fill_and_arnoldi_gmres_arithmetic():
    edges33 = _grid_edges(3, 3)
    edges24 = _grid_edges(2, 4)
    assert len(edges33) == 12 and len(edges24) == 10
    assert _fill_edges(9, edges33) == 8
    assert _fill_edges(8, edges24) == 9
    assert _fill_edges(10, _grid_edges(2, 5)) == 16
    assert _fill_edges(16, _grid_edges(4, 4)) == 27
    assert _fill_edges(9, edges33, [1, 3, 7, 9, 2, 4, 5, 6, 8]) == 5
    assert 9 + len(edges33) + _fill_edges(9, edges33) == 29
    assert 9 + len(edges33) + 5 == 26
    assert 4 * 4 + len(_grid_edges(4, 4)) + 18 == 58
    assert BANK[f"{CID}-17:csc-storage-slots"]["solution_spec"]["answer"] == 35
    assert BANK[f"{CID}-17:nnz-cholesky-factor"]["solution_spec"]["answer"] == 29
    assert BANK[f"{CID}-17:grid-natural-fill"]["solution_spec"]["answer"] == 8
    symbolic = BANK[f"{CID}-17:csc-storage-expression"]["solution_spec"]
    assert symbolic["expression"] == "2 * nnz + n + 1"

    matrix = [[4.0, 1.0, 0.0], [-1.0, 3.0, 1.0], [0.0, -1.0, 2.0]]
    h11, h21 = _arnoldi_first_h21(matrix, [1.0, 0.0, 0.0])
    assert h11 == pytest.approx(4.0) and h21 == pytest.approx(1.0)
    assert BANK[f"{CID}-18:arnoldi-subdiagonal"]["solution_spec"]["answer"] == pytest.approx(1.0)
    assert BANK[f"{CID}-18:gmres-one-step-residual"]["solution_spec"]["answer"] == pytest.approx(
        1.0 / math.sqrt(17.0), abs=1e-4
    )
    assert _gmres_ls_residual([[4.0, -1.0], [1.0, 3.0], [0.0, 1.0]], [1.0, 0.0, 0.0]) == pytest.approx(
        1.0 / math.sqrt(186.0), abs=1e-6
    )
    assert BANK[f"{CID}-18:gmres-restart-cycles"]["solution_spec"]["answer"] == 8
    assert BANK[f"{CID}-18:gmres-restart-contraction"]["solution_spec"]["answer"] == pytest.approx(0.0256)


def test_numerical_methods_structured_items_grade():
    structured = [q for q in BANK.values() if q["type"] == "structured"]
    assert len(structured) == 3
    for item in structured:
        response = {spec["id"]: str(spec["answer"]) for spec in item["solution_spec"]["field_specs"]}
        assert grade(item, AttemptRequest(response=response)).correct, item["id"]
        first = next(iter(response))
        field = next(f for f in item["response_fields"] if f["id"] == first)
        bad = str((int(response[first]) + 1) % len(field["options"]))
        assert not grade(item, AttemptRequest(response={**response, first: bad})).correct, item["id"]
