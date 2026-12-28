"""Computational Mechanics, Finite Element Analysis (FEA), CFD & Multiphysics Simulation 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant/structured grading,
KaTeX/plain-text/worked-example formatting checks, and non-PE / non-safety-certification tests.
"""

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
from courselab.symbolic import SymbolicExpressionError, equivalent
from courselab.units import parse_unit
from courselab.variants import resolve_variant
try:
    from tests.content._symbolic_graph_helpers import (
        assert_structured_rubric_items,
        assert_symbolic_and_graph_items,
    )
except ModuleNotFoundError:
    from _symbolic_graph_helpers import (
        assert_structured_rubric_items,
        assert_symbolic_and_graph_items,
    )

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/computational-mechanics-fem-cfd-multiphysics"
CID = "computational-mechanics-fem-cfd-multiphysics"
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

ALLOWED_CMFC_SOURCES = {
    "cmfc-mit-2-092",
    "cmfc-mit-2-092-syl",
    "cmfc-mit-2-094",
    "cmfc-mit-2-094-syl",
    "cmfc-mit-2-29",
    "cmfc-mit-16-920j",
    "cmfc-nist-acmd",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_capstone_kwargs(**overrides: float) -> tuple[dict[str, float], set[str]]:
    b = dict(
        u_bulk=2.40,
        rho=998.0,
        mu=0.00089,
        D_h=0.012,
        dx_mm=0.60,
        dy_wall_um=4.0,
        dt_ms=0.15,
        c_f=0.0060,
        skew_max=0.45,
        q_flux_kW_m2=240.0,
        h_conv=5000.0,
        t_wall_mm=4.0,
        k_solid=120.0,
        T_bulk=305.0,
        T_ref=295.0,
        E_MPa=110000.0,
        nu=0.34,
        alpha_ppm=17.0,
        p_cool_MPa=1.20,
        span_mm=24.0,
        sigma_y_MPa=210.0,
        elem_aspect=2.0,
        elem_order=2.0,
        r_grid=2.0,
        f_fine=102.80,
        f_med=101.60,
        f_coarse=96.80,
        F_s=1.25,
        n_dofs_M=1.20,
        solver_exp=1.15,
        t_ref_min=180.0,
        n_nodes=2.0,
        par_eff=0.85,
        n_cases_yr=120.0,
        lic_ann_CU=0.0,
        hw_cap_CU=24000.0,
        r_disc=0.06,
        life_yr=5.0,
        node_hr_CU=4.0,
    )
    b.update(overrides)

    reynolds = b["rho"] * b["u_bulk"] * b["D_h"] / b["mu"]
    tau_w = 0.5 * b["c_f"] * b["rho"] * b["u_bulk"] ** 2
    u_tau = math.sqrt(tau_w / b["rho"])
    y_plus = b["rho"] * u_tau * (b["dy_wall_um"] * 1e-6) / b["mu"]
    cfl = b["u_bulk"] * b["dt_ms"] / b["dx_mm"]

    q_w = b["q_flux_kW_m2"] * 1e3
    t_m = b["t_wall_mm"] * 1e-3
    biot = b["h_conv"] * t_m / b["k_solid"]
    t_int = b["T_bulk"] + q_w / b["h_conv"]
    t_max = t_int + q_w * t_m / b["k_solid"]
    dt_grad = t_max - t_int
    dt_mean = 0.5 * (t_max + t_int) - b["T_ref"]

    alpha = b["alpha_ppm"] * 1e-6
    sig_th_b = b["E_MPa"] * alpha * dt_grad / (2.0 * (1.0 - b["nu"]))
    sig_th_m = 0.40 * b["E_MPa"] * alpha * dt_mean / (1.0 - b["nu"])
    sig_p = 0.5 * b["p_cool_MPa"] * (b["span_mm"] / b["t_wall_mm"]) ** 2
    sig_vm = sig_th_m + sig_th_b + sig_p
    sf_y = b["sigma_y_MPa"] / sig_vm
    if int(b["elem_order"]) == 1:
        r_fe_pct = (
            100.0
            * (1.0 - b["nu"] ** 2)
            / (1.0 + 0.5 * (1.0 - b["nu"]) * b["elem_aspect"] ** 2)
        )
    else:
        r_fe_pct = 100.0

    e32 = b["f_coarse"] - b["f_med"]
    e21 = b["f_med"] - b["f_fine"]
    r_conv = e21 / e32
    p_obs = math.log(abs(e32 / e21)) / math.log(b["r_grid"])
    r_p = b["r_grid"] ** p_obs
    f_ext = b["f_fine"] + (b["f_fine"] - b["f_med"]) / (r_p - 1.0)
    gci_fine_pct = (
        100.0 * b["F_s"] * abs(b["f_fine"] - b["f_med"]) / (abs(b["f_fine"]) * (r_p - 1.0))
    )

    t_wall_h = (b["t_ref_min"] * (b["n_dofs_M"] ** b["solver_exp"])) / (
        60.0 * b["n_nodes"] * b["par_eff"]
    )
    crf = (
        b["r_disc"]
        * ((1.0 + b["r_disc"]) ** b["life_yr"])
        / (((1.0 + b["r_disc"]) ** b["life_yr"]) - 1.0)
    )
    c_fix = b["hw_cap_CU"] * crf + b["lic_ann_CU"]
    c_run = b["n_nodes"] * t_wall_h * b["node_hr_CU"]
    lcps = c_fix / b["n_cases_yr"] + c_run

    fails: set[str] = set()
    if y_plus > 1.00 or cfl > 0.80 or b["skew_max"] > 0.80:
        fails.add("cfd_numerics")
    if t_max > 420.0 or t_int > 365.0:
        fails.add("cht_thermal")
    if sf_y < 1.50 or r_fe_pct < 90.0:
        fails.add("thermo_structural")
    if not (0.0 < r_conv < 1.0) or p_obs < 1.50 or gci_fine_pct > 2.50:
        fails.add("vv_gci")
    if t_wall_h > 8.00 or lcps > 120.0:
        fails.add("compute_econ")

    return {
        "Re": reynolds,
        "tau_w": tau_w,
        "u_tau": u_tau,
        "y_plus": y_plus,
        "cfl": cfl,
        "Bi": biot,
        "T_int": t_int,
        "T_max": t_max,
        "dT_grad": dt_grad,
        "dT_mean": dt_mean,
        "sig_th_b": sig_th_b,
        "sig_th_m": sig_th_m,
        "sig_p": sig_p,
        "sig_vm": sig_vm,
        "SF_y": sf_y,
        "R_fe_pct": r_fe_pct,
        "R_conv": r_conv,
        "p_obs": p_obs,
        "f_ext": f_ext,
        "gci_fine_pct": gci_fine_pct,
        "t_wall_h": t_wall_h,
        "crf": crf,
        "C_fix": c_fix,
        "C_run": c_run,
        "lcps": lcps,
    }, fails


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    return eval_capstone_kwargs(
        u_bulk=float(row["u_bulk_m_s"]),
        rho=float(row["rho_kg_m3"]),
        mu=float(row["mu_Pa_s"]),
        D_h=float(row["D_h_m"]),
        dx_mm=float(row["dx_mm"]),
        dy_wall_um=float(row["dy_wall_um"]),
        dt_ms=float(row["dt_ms"]),
        c_f=float(row["c_f"]),
        skew_max=float(row["skew_max"]),
        q_flux_kW_m2=float(row["q_flux_kW_m2"]),
        h_conv=float(row["h_conv_W_m2K"]),
        t_wall_mm=float(row["t_wall_mm"]),
        k_solid=float(row["k_solid_W_mK"]),
        T_bulk=float(row["T_bulk_K"]),
        T_ref=float(row["T_ref_K"]),
        E_MPa=float(row["E_MPa"]),
        nu=float(row["nu"]),
        alpha_ppm=float(row["alpha_ppm_K"]),
        p_cool_MPa=float(row["p_cool_MPa"]),
        span_mm=float(row["span_mm"]),
        sigma_y_MPa=float(row["sigma_y_MPa"]),
        elem_aspect=float(row["elem_aspect"]),
        elem_order=float(row["elem_order"]),
        r_grid=float(row["r_grid"]),
        f_fine=float(row["f_fine_MPa"]),
        f_med=float(row["f_med_MPa"]),
        f_coarse=float(row["f_coarse_MPa"]),
        F_s=float(row["F_s"]),
        n_dofs_M=float(row["n_dofs_M"]),
        solver_exp=float(row["solver_exp"]),
        t_ref_min=float(row["t_ref_min"]),
        n_nodes=float(row["n_nodes"]),
        par_eff=float(row["par_eff"]),
        n_cases_yr=float(row["n_cases_yr"]),
        lic_ann_CU=float(row["lic_ann_CU"]),
        hw_cap_CU=float(row["hw_cap_CU"]),
        r_disc=float(row["r_disc"]),
        life_yr=float(row["life_yr"]),
        node_hr_CU=float(row["node_hr_CU"]),
    )


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "bar_strain_u":
        q0, length_m, ea = p
        return (q0**2 * length_m**3) / (6.0 * ea)
    if family == "stepped_bar_u3":
        load_n, e_mpa, a1, l1, a2, l2 = p
        return load_n * (l1 / (e_mpa * a1) + l2 / (e_mpa * a2))
    if family == "plane_strain_d11":
        e_mpa, nu = p
        return e_mpa * (1.0 - nu) / ((1.0 + nu) * (1.0 - 2.0 * nu))
    if family == "von_mises_2d":
        sx, sy, txy = p
        return math.sqrt(sx**2 - sx * sy + sy**2 + 3.0 * txy**2)
    if family == "q4_recovery_pct":
        nu, ar = p
        return 100.0 * (1.0 - nu**2) / (1.0 + 0.5 * (1.0 - nu) * ar**2)
    if family == "q4_stiff_inflation":
        nu, ar = p
        return (1.0 + 0.5 * (1.0 - nu) * ar**2) / (1.0 - nu**2)
    if family == "cg_iter":
        kappa, eps = p
        s = math.sqrt(kappa)
        return math.log(eps / 2.0) / math.log((s - 1.0) / (s + 1.0))
    if family == "bar_freq_consistent":
        e_mpa, rho, length_m = p
        c = math.sqrt(e_mpa * 1e6 / rho)
        return math.sqrt(3.0) * c / (2.0 * math.pi * length_m)
    if family == "inflation_h":
        dy1, g, n_layers = p
        return dy1 * (g**n_layers - 1.0) / (g - 1.0)
    if family == "wall_dy1_um":
        rho, mu, u_bulk, cf, yplus = p
        u_tau = u_bulk * math.sqrt(cf / 2.0)
        return (mu * yplus / (rho * u_tau)) * 1e6
    if family == "cht_tmax":
        t_b, q_w, h_c, t_w, k_s = p
        return t_b + q_w * (1.0 / h_c + t_w / k_s)
    if family == "biaxial_th_stress":
        e_mpa, nu, appm, dt_k = p
        return e_mpa * (appm * 1e-6) * dt_k / (1.0 - nu)
    if family == "gci_pct":
        r_g, f1, f2, f3, f_s = p
        p_obs = math.log(abs((f3 - f2) / (f2 - f1))) / math.log(r_g)
        return 100.0 * f_s * abs(f1 - f2) / (abs(f1) * (r_g**p_obs - 1.0))
    if family == "crf_ann":
        cap, rate, years = p
        crf = rate * ((1.0 + rate) ** years) / (((1.0 + rate) ** years) - 1.0)
        return cap * crf
    if family == "cap_metric":
        key, kwargs = p
        metrics, _ = eval_capstone_kwargs(**kwargs)
        return metrics[key]
    raise AssertionError(f"Unknown calc family: {family}")


R_AR2 = calc("q4_recovery_pct", [0.30, 2.0]) / 100.0
R_AR1 = calc("q4_recovery_pct", [0.30, 1.0]) / 100.0

NUM_CASES = [
    (f"{CID}-1:bar-exact-strain-energy", "bar_strain_u", [6000.0, 2.0, 4.0e6]),
    (f"{CID}-1:galerkin-1elem-tip-temp", "exact", [80.0 / 20.0]),
    (f"{CID}-1:galerkin-relative-energy-error-pct", "exact", [100.0 * math.sqrt(60.0 / 240.0)]),
    (f"{CID}-1:p1-l2-refinement-error-mm", "exact", [6.40 / 16.0]),
    (f"{CID}-2:stepped-bar-tip-displacement", "stepped_bar_u3", [40000.0, 200000.0, 400.0, 500.0, 200.0, 500.0]),
    (f"{CID}-2:truss-global-kxx-kn-mm", "exact", [50.0 * 0.80**2]),
    (f"{CID}-2:1d-fin-robin-tip-temp", "exact", [(2.50 * 400.0 + 2.50 * 300.0) / 5.00]),
    (f"{CID}-2:penalty-dirichlet-leakage-um", "exact", [(5000.0 / 1001000.0) * 1000.0]),
    (f"{CID}-3:cst-triangle-area-mm2", "exact", [0.5 * 40.0 * 30.0]),
    (f"{CID}-3:rect-q4-jacobian-det", "exact", [6.0 * 4.0]),
    (f"{CID}-3:trapezoid-q4-center-jacobian", "exact", [4.5 * 3.0]),
    (f"{CID}-3:gauss-2pt-quartic-estimate", "exact", [2.0 * (1.0 + 1.0 + 2.0)]),
    (f"{CID}-4:plane-strain-d11-modulus", "plane_strain_d11", [200000.0, 0.30]),
    (f"{CID}-4:plane-stress-von-mises-mpa", "von_mises_2d", [120.0, -40.0, 50.0]),
    (f"{CID}-4:q4-shear-locking-recovery-pct", "q4_recovery_pct", [0.30, 3.0]),
    (f"{CID}-4:lame-volumetric-shear-ratio", "exact", [2.0 * 0.495 / (1.0 - 2.0 * 0.495)]),
    (f"{CID}-5:elliptic-condition-number-scaling", "exact", [25000.0 * 4.0]),
    (f"{CID}-5:cg-iteration-bound-k100", "cg_iter", [100.0, 1.0e-4]),
    (f"{CID}-5:consistent-mass-bar-freq-hz", "bar_freq_consistent", [200000.0, 7850.0, 1.0]),
    (f"{CID}-5:cantilever-buckling-load-kn", "exact", [2.486 * 400000.0 / 4.0 / 1000.0]),
    (f"{CID}-6:fvm-1d-flux-conservation-w", "exact", [15.0 + 40000.0 * 0.020 * 0.050]),
    (f"{CID}-6:nonortho-overrelaxed-conductance", "exact", [50.0 * (0.040 / 0.800) / 0.020]),
    (f"{CID}-6:triangle-equiangle-skewness", "exact", [max((120.0 - 60.0) / 120.0, (60.0 - 20.0) / 60.0)]),
    (f"{CID}-6:inflation-layer-stack-mm", "inflation_h", [0.020, 1.20, 10]),
    (f"{CID}-7:cell-peclet-number", "exact", [0.250 * 4.0e-3 / 2.0e-4]),
    (f"{CID}-7:central-diff-max-dx-mm", "exact", [(2.0 * 1.60e-4 / 0.400) * 1000.0]),
    (f"{CID}-7:upwind-1d-num-diffusivity", "exact", [0.5 * 0.600 * 5.0e-3]),
    (f"{CID}-7:skew-2d-false-diffusion", "exact", [1.00 * 0.010 / (2.0 * math.sqrt(2.0))]),
    (f"{CID}-8:explicit-cfl-max-dt-ms", "exact", [(2.0e-3 / 4.00) * 1000.0]),
    (f"{CID}-8:explicit-1d-ftcs-diffusion-dt-ms", "exact", [((0.500e-3) ** 2 / (2.0 * 1.0e-4)) * 1000.0]),
    (f"{CID}-8:backward-euler-nyquist-amp", "exact", [1.0 / 9.0]),
    (f"{CID}-8:crank-nicolson-nyquist-amp", "exact", [-19.0 / 21.0]),
    (f"{CID}-9:simple-velocity-correction", "exact", [(0.010 / 2.50) * 40.0]),
    (f"{CID}-9:simple-pressure-underrelax", "exact", [101200.0 + 0.30 * 450.0]),
    (f"{CID}-9:rhie-chow-checkerboard-vel", "exact", [5.0e-5 * (100.0 / 0.010)]),
    (f"{CID}-9:continuity-mass-source-kg-s", "exact", [1000.0 * 0.0050 * 0.20]),
    (f"{CID}-10:wall-resolved-dy1-um", "wall_dy1_um", [998.0, 8.90e-4, 2.00, 0.0050, 1.0]),
    (f"{CID}-10:k-epsilon-eddy-viscosity", "exact", [0.090 * 0.400**2 / 2.40]),
    (f"{CID}-10:log-law-uplus-y50", "exact", [(1.0 / 0.41) * math.log(50.0) + 5.20]),
    (f"{CID}-10:kolmogorov-scale-um", "exact", [0.100 * (10000.0 ** (-0.75)) * 1e6]),
    (f"{CID}-11:cht-peak-wall-temp-k", "cht_tmax", [300.0, 200000.0, 5000.0, 0.0050, 100.0]),
    (f"{CID}-11:biaxial-thermoelastic-stress-mpa", "biaxial_th_stress", [70000.0, 0.30, 23.0, 50.0]),
    (f"{CID}-11:fsi-added-mass-wet-freq-hz", "exact", [120.0 / math.sqrt(1.0 + 1000.0 / 2700.0)]),
    (f"{CID}-11:viv-reduced-velocity", "exact", [1.80 / (15.0 * 0.025)]),
    (f"{CID}-12:mms-manufactured-source", "exact", [20.0 * 20.0]),
    (f"{CID}-12:gci-observed-order-p", "exact", [math.log(4.80 / 1.20) / math.log(2.0)]),
    (f"{CID}-12:richardson-extrapolated-stress", "exact", [102.80 + 1.20 / 3.0]),
    (f"{CID}-12:roache-gci-fine-pct", "gci_pct", [2.0, 102.80, 101.60, 96.80, 1.25]),
    (f"{CID}-13:lab-mg6-gci-pct", "gci_pct", [2.0, 164.00, 161.50, 151.50, 1.25]),
    (f"{CID}-13:lab-te6-stress-mpa", "biaxial_th_stress", [115000.0, 0.320, 16.0, 60.0]),
    (f"{CID}-14:crf-annualized-hpc-bom", "crf_ann", [24000.0, 0.060, 5]),
    (f"{CID}-14:gum-thermoelastic-uncertainty-pct", "exact", [math.sqrt(4.0 + 9.0 + 36.0)]),
    (f"{CID}-15:capstone-rmp1-von-mises-mpa", "cap_metric", ["sig_vm", {}]),
    (f"{CID}-15:capstone-rmp1-lcps", "cap_metric", ["lcps", {}]),
    (f"{CID}-16:synthesis-fouling-sfy", "cap_metric", ["SF_y", {"q_flux_kW_m2": 280.0, "h_conv": 2400.0}]),
    (f"{CID}-16:synthesis-3d-amg-walltime-mult", "exact", [8.0**1.15]),
    (f"{CID}-17:case-q4-stiffness-inflation", "q4_stiff_inflation", [0.30, 2.0]),
    (f"{CID}-17:case-p-refinement-snr", "exact", [abs(1.0 - R_AR2) / 0.080]),
]

VARIANT_CASES = [
    (f"{CID}-1:bar-exact-strain-energy", "q-02", "bar_strain_u", [6000.0, 3.0, 4.0e6]),
    (f"{CID}-2:stepped-bar-tip-displacement", "q-02", "stepped_bar_u3", [60000.0, 200000.0, 400.0, 500.0, 200.0, 500.0]),
    (f"{CID}-3:cst-triangle-area-mm2", "q-02", "exact", [0.5 * 50.0 * 40.0]),
    (f"{CID}-4:plane-strain-d11-modulus", "q-02", "plane_strain_d11", [100.0, 0.49]),
    (f"{CID}-5:elliptic-condition-number-scaling", "q-02", "exact", [25000.0 * 16.0]),
    (f"{CID}-6:fvm-1d-flux-conservation-w", "q-02", "exact", [15.0 + 60000.0 * 0.020 * 0.050]),
    (f"{CID}-7:cell-peclet-number", "q-02", "exact", [0.250 * 1.60e-3 / 2.0e-4]),
    (f"{CID}-8:explicit-cfl-max-dt-ms", "q-02", "exact", [(2.0e-3 / 10.0) * 1000.0]),
    (f"{CID}-9:simple-velocity-correction", "q-02", "exact", [(0.010 / 2.50) * 75.0]),
    (f"{CID}-10:wall-resolved-dy1-um", "q-02", "wall_dy1_um", [998.0, 8.90e-4, 4.00, 0.0050, 1.0]),
    (f"{CID}-11:cht-peak-wall-temp-k", "q-02", "cht_tmax", [300.0, 200000.0, 2500.0, 0.0050, 100.0]),
    (f"{CID}-12:mms-manufactured-source", "q-02", "exact", [35.0 * 20.0]),
    (f"{CID}-13:lab-mg6-gci-pct", "q-02", "gci_pct", [2.0, 89.87, 88.97, 85.37, 1.25]),
    (f"{CID}-14:crf-annualized-hpc-bom", "q-02", "crf_ann", [36000.0, 0.050, 6]),
    (
        f"{CID}-15:capstone-rmp1-von-mises-mpa",
        "q-02",
        "cap_metric",
        ["sig_vm", {"h_conv": 6000.0, "k_solid": 160.0}],
    ),
    (
        f"{CID}-16:synthesis-fouling-sfy",
        "q-02",
        "cap_metric",
        ["SF_y", {"q_flux_kW_m2": 280.0, "h_conv": 3200.0}],
    ),
    (f"{CID}-17:case-q4-stiffness-inflation", "q-02", "q4_stiff_inflation", [0.30, 3.0]),
]

DI_CASES = [
    (f"{CID}-1:p2-h1-convergence-audit", "h1_err_refined_pct", "exact", [0.840 / 4.0]),
    (f"{CID}-2:consistent-triangular-load-audit", "f2_consistent_n", "exact", [1200.0 * 1.50 / 3.0]),
    (f"{CID}-3:tapered-q4-corner-jacobian-audit", "det_j_corner", "exact", [2.00 * 3.00]),
    (f"{CID}-4:plane-strain-out-of-plane-stress-audit", "sigma_zz_mpa", "exact", [0.30 * 200.0]),
    (f"{CID}-5:amg-preconditioning-speedup-audit", "cg_iter_reduction", "exact", [math.sqrt(10000.0 / 4.0)]),
    (f"{CID}-6:fvm-mass-imbalance-audit", "mass_imbalance_pct", "exact", [100.0 * 0.012 / 2.400]),
    (f"{CID}-7:upwind-diffusivity-ratio-tvd-audit", "eff_diff_ratio", "exact", [1.0 + 6.0 / 2.0]),
    (f"{CID}-8:3d-explicit-diffusion-stiffness-audit", "dt_max_3d_ms", "exact", [((0.250e-3) ** 2 / (6.0 * 1.0e-4)) * 1000.0]),
    (f"{CID}-9:simple-vs-piso-relaxation-audit", "alpha_p_heuristic", "exact", [0.30]),
    (f"{CID}-10:dns-reynolds-scaling-buffer-audit", "dns_cell_mult", "exact", [10.0**2.25]),
    (f"{CID}-11:cht-biot-fsi-stability-audit", "wall_biot", "exact", [5000.0 * 0.005 / 100.0]),
    (f"{CID}-12:convergence-ratio-vv-distinction-audit", "r_conv_ratio", "exact", [(192.0 - 195.0) / (180.0 - 192.0)]),
    (f"{CID}-13:lab-cp5-instability-excess-audit", "cp5_excess_pct", "exact", [100.0 * (0.003640 - 0.001400) / 0.001400]),
    (f"{CID}-14:gum-temp-variance-share-audit", "temp_var_share_pct", "exact", [100.0 * 36.0 / 49.0]),
    (f"{CID}-15:capstone-pmp1-locking-trap-audit", "pmp1_rfe_pct", "cap_metric", ["R_fe_pct", {"elem_order": 1.0, "elem_aspect": 5.0}]),
    (f"{CID}-16:synthesis-cooling-restore-floor-audit", "h_min_restore", "exact", [280000.0 / 60.0]),
    (f"{CID}-17:case-h-refinement-snr-audit", "snr_h_ref", "exact", [abs(R_AR1 - R_AR2) / 0.050]),
]

STRUCTURED_QIDS = (
    f"{CID}-13:lab-reconciliation-structured",
    f"{CID}-14:bom-econ-gum-structured",
    f"{CID}-15:capstone-audit-structured",
    f"{CID}-16:synthesis-pareto-structured",
    f"{CID}-17:case-identifiability-scope-structured",
)


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_and_outcomes_match_question_bank():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    links = {
        o["id"]: set(o.get("course_outcome_ids", [])) for o in MANIFEST["lesson_objectives"]
    }
    outcomes = {o["id"] for o in MANIFEST["outcomes"]}
    covered_outcomes: set[str] = set()
    for assessment in MANIFEST["assessments"]:
        assert set(assessment["question_ids"]) <= set(BANK), assessment["id"]
        assert assessment["points"] == sum(
            BANK[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]
        assessed = {
            oc
            for qid in assessment["question_ids"]
            for oid in BANK[qid]["objective_ids"]
            for oc in links.get(oid, set())
        }
        claimed = set(assessment["objective_ids"]) & outcomes
        assert claimed == assessed, assessment["id"]
        covered_outcomes |= claimed
    assert covered_outcomes == outcomes


def test_package_structure_provenance_sources_units_katex_and_non_pe_scope():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "Computational Mechanics, Finite Element Analysis (FEA), CFD & Multiphysics Simulation"
    )
    assert MANIFEST["domain"] == "Mechanical & Computational Engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "linear-algebra",
        "differential-equations",
        "numerical-methods",
        "mechanics-of-materials",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "fluid-mechanics",
        "heat-mass-transfer",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert sum(1 for p in COURSE.rglob("*") if p.is_file()) == 30

    # Backticked prerequisite course IDs in syllabus.md
    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.1." in syllabus_text
    for prereq_id in (
        MANIFEST["prerequisites"]["course_ids"]
        + MANIFEST["prerequisites"]["recommended_course_ids"]
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id
    for wk in range(1, 15):
        assert f"| {wk} |" in syllabus_text

    # Capstone guide is Lesson 15 in Week 13
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert f"{CID}-15" in week13["lesson_ids"]

    all_lo_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    assert all(
        o["course_outcome_ids"] and set(o["course_outcome_ids"]) <= outcome_ids
        for o in MANIFEST["lesson_objectives"]
    )

    lesson_ids = set()
    guides = []
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        assert "*" not in lesson["worked_example"], lesson["id"]
        assert len(re.findall(r"\w+", lesson["worked_example"])) >= 35, lesson["id"]
        if lesson["reading"].startswith("assignments/") and "project guide" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(text.split()) >= 1100, lesson["reading"]
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert all(line == "$$" for line in text.splitlines() if "$$" in line), lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= ALLOWED_CMFC_SOURCES

    assert len(guides) == 1
    assert guides[0]["id"] == f"{CID}-15"
    assert guides[0]["reading"] == "assignments/capstone-multiphysics-verification-audit-guide.md"

    # Exact 118 questions and type breakdown
    assert len(BANK) == 118
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
    } == {
        "numeric": 58,
        "symbolic": 2,
        "graph": 2,
        "single_choice": 17,
        "multiple_select": 17,
        "data_interpretation": 17,
        "structured": 5,
    }
    assert len(NUM_CASES) == 58
    assert len(VARIANT_CASES) == 17
    assert len(DI_CASES) == 17

    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    # Units valid, multiple_select has false distractor, symbolic vars literally in prompt
    for qid, q in BANK.items():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), qid
        elif q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert re.search(rf"\b{re.escape(var)}\b", q["prompt"]), (qid, var)
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                assert spec["answer"] + spec["tolerance"] < 100.0, qid
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (qid, v["id"])
        elif q["type"] == "data_interpretation":
            for fs in q["solution_spec"]["field_specs"]:
                if fs["type"] == "numeric":
                    parse_unit(fs["unit"])
                    if fs["unit"] == "%" and fs["answer"] < 100.0:
                        assert fs["answer"] + fs["tolerance"] < 100.0, (qid, fs["id"])
        elif q["type"] == "structured":
            assert len(q["response_fields"]) == 4, qid

    # 80 retrieval cards with plain-text fronts, 6 Case Studio prompts
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
        assert "$" not in card["front"], card["id"]
        assert "*" not in card["front"], card["id"]
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }
    assert all(c["mode"] == "self-assessment" for c in CASES)
    assert all(crit["points"] == 0 for c in CASES for crit in c["rubric"])

    # Source provenance: ONLY vetted link-only cmfc-* IDs and all 7 used
    assert len(SOURCE_MAP["modules"]) == 17
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == ALLOWED_CMFC_SOURCES
    for sid in sorted(used_sources):
        assert sid in REGISTRY
        src = REGISTRY[sid]
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["imported_assets"] == [] and src["checksum"] is None
        expected_mods = set(src["mapped_modules"])
        actual_mods = {m["id"] for m in MANIFEST["modules"] if sid in m["source_ids"]}
        assert expected_mods <= actual_mods, (sid, actual_mods, expected_mods)

    # All 5 CSVs registered in learner_resources
    assert set(MANIFEST["learner_resources"]) == {
        "labs/mesh-refinement-gci-synthetic.csv",
        "labs/cfl-peclet-stability-synthetic.csv",
        "labs/thermo-elastic-benchmark-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    }

    # Validate JSON schemas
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

    # Explicit non-PE / non-ASME / non-flight-certification disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-multiphysics-verification-audit-guide.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "synthetic-original",
        "asme",
        "bpvc",
        "faa",
        "easa",
        "flight",
        "pe",
        "credit",
        "credentialing",
        "hobby",
    ):
        assert term in scope_text, term

    # LF-only endings, zero raw E-notation, zero long floats across entire package
    raw_exp = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk_json(obj, path_label):
        if isinstance(obj, str):
            assert not raw_exp.search(obj), (path_label, obj)
            assert not long_dec.search(obj), (path_label, obj)
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                walk_json(item, f"{path_label}[{idx}]")
        elif isinstance(obj, dict):
            for key, val in obj.items():
                if key not in skip_keys:
                    walk_json(val, f"{path_label}.{key}")

    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert b"\r" not in path.read_bytes(), path
    for path in sorted(COURSE.rglob("*.md")):
        prose = "".join(
            part
            for part in code_span.split(path.read_text(encoding="utf-8"))
            if not code_span.fullmatch(part)
        )
        assert not raw_exp.search(prose), path
        assert not long_dec.search(prose), path
    for path in sorted(COURSE.rglob("*.json")):
        walk_json(json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    raw_item = BANK[qid]
    item = resolve_variant(raw_item, "base") if "randomization" in raw_item else raw_item
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_variant_recompute_and_grade(
    qid: str, vid: str, family: str, params: list
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade_with_negative_perturbation(
    qid: str, fid: str, family: str, params: list
):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = format_numeric(expected, other["unit"])
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    wrong_high = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    wrong_low = expected - max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_high, spec["unit"])})
    ).correct, (qid, fid)
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_low, spec["unit"])})
    ).correct, (qid, fid)


def test_choice_and_structured_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(
                item, AttemptRequest(response=(ans + 1) % len(item["options"]))
            ).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert wrong, qid
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
    assert_structured_rubric_items(BANK, STRUCTURED_QIDS)


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-2:symbolic-series-bar-stiffness",
                "1 / (L_1 / (E * A_1) + L_2 / (E * A_2))",
                "E * A_1 / L_1 + E * A_2 / L_2",
            ),
            (
                f"{CID}-7:symbolic-upwind-effective-diffusivity",
                "(2 * Gamma + u * dx) / 2",
                "Gamma + u * dx",
            ),
        ],
        (
            f"{CID}-4:graph-q4-shear-locking-vs-aspect",
            f"{CID}-12:graph-second-order-error-vs-h",
        ),
        symbolic_points=2.0,
        graph_points=3.0,
    )
    bar_spec = BANK[f"{CID}-2:symbolic-series-bar-stiffness"]["solution_spec"]
    with pytest.raises(SymbolicExpressionError):
        equivalent(
            "exp(E * A_1 / L_1)",
            bar_spec["expression"],
            bar_spec["variables"],
            bar_spec["assumptions"],
        )


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. Mesh-refinement GCI CSV
    mg = {r["run_id"]: r for r in load_csv("labs/mesh-refinement-gci-synthetic.csv")}
    assert len(mg) == 6
    assert all(r["data_status"] == "synthetic-original" for r in mg.values())
    assert mg["MG4"]["measured_gci_pct"] == ""
    for rid in ("MG1", "MG2", "MG3", "MG6"):
        row = mg[rid]
        gci = calc(
            "gci_pct",
            [
                float(row["r_grid"]),
                float(row["f_fine_MPa"]),
                float(row["f_med_MPa"]),
                float(row["f_coarse_MPa"]),
                float(row["F_s"]),
            ],
        )
        assert float(row["measured_gci_pct"]) == pytest.approx(gci, abs=0.001), rid
    mg5_rconv = (float(mg["MG5"]["f_med_MPa"]) - float(mg["MG5"]["f_fine_MPa"])) / (
        float(mg["MG5"]["f_coarse_MPa"]) - float(mg["MG5"]["f_med_MPa"])
    )
    assert mg5_rconv == pytest.approx(2.0, abs=1e-4)

    # 2. CFL / Peclet stability CSV
    cp = {r["run_id"]: r for r in load_csv("labs/cfl-peclet-stability-synthetic.csv")}
    assert len(cp) == 6
    assert all(r["data_status"] == "synthetic-original" for r in cp.values())
    assert cp["CP4"]["measured_gamma_eff_m2_s"] == ""
    for rid in ("CP1", "CP2", "CP3", "CP6"):
        row = cp[rid]
        u = float(row["u_m_s"])
        dx = float(row["dx_mm"]) * 1e-3
        dt = float(row["dt_ms"]) * 1e-3
        alpha = float(row["alpha_m2_s"])
        assert float(row["cfl"]) == pytest.approx(u * dt / dx, abs=1e-3), rid
        assert float(row["peclet"]) == pytest.approx(u * dx / alpha, abs=1e-3), rid
        assert float(row["measured_gamma_eff_m2_s"]) == pytest.approx(
            alpha + 0.5 * u * dx, abs=1e-6
        ), rid
    cp5 = cp["CP5"]
    cp5_pred = float(cp5["alpha_m2_s"]) + 0.5 * float(cp5["u_m_s"]) * float(cp5["dx_mm"]) * 1e-3
    assert float(cp5["cfl"]) > 1.0
    assert float(cp5["measured_gamma_eff_m2_s"]) == pytest.approx(cp5_pred * 2.60, abs=1e-5)

    # 3. Thermo-elastic benchmark CSV
    te = {r["run_id"]: r for r in load_csv("labs/thermo-elastic-benchmark-synthetic.csv")}
    assert len(te) == 6
    assert all(r["data_status"] == "synthetic-original" for r in te.values())
    assert te["TE4"]["measured_stress_MPa"] == ""
    for rid in ("TE1", "TE2", "TE3", "TE6"):
        row = te[rid]
        sig = calc(
            "biaxial_th_stress",
            [
                float(row["E_MPa"]),
                float(row["nu"]),
                float(row["alpha_ppm_K"]),
                float(row["delta_T_K"]),
            ],
        )
        assert float(row["measured_stress_MPa"]) == pytest.approx(sig, abs=0.01), rid
    te5 = te["TE5"]
    te5_exact = calc(
        "biaxial_th_stress",
        [
            float(te5["E_MPa"]),
            float(te5["nu"]),
            float(te5["alpha_ppm_K"]),
            float(te5["delta_T_K"]),
        ],
    )
    assert int(te5["elem_order"]) == 1
    assert float(te5["measured_stress_MPa"]) == pytest.approx(te5_exact * 2.50, abs=0.02)


def test_capstone_rehearsal_and_candidates_recalculate_and_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_MP_1", "R_MP_2"}
    assert all(r["data_status"] == "synthetic-original" for r in rehearsal.values())

    m1, f1 = eval_capstone_row(rehearsal["R_MP_1"])
    assert m1["y_plus"] == pytest.approx(0.5896, abs=0.002)
    assert m1["cfl"] == pytest.approx(0.6000, abs=0.002)
    assert m1["T_int"] == pytest.approx(353.00, abs=0.05)
    assert m1["T_max"] == pytest.approx(361.00, abs=0.05)
    assert m1["sig_vm"] == pytest.approx(103.20, abs=0.05)
    assert m1["SF_y"] == pytest.approx(2.035, abs=0.005)
    assert m1["gci_fine_pct"] == pytest.approx(0.4864, abs=0.002)
    assert m1["t_wall_h"] == pytest.approx(2.176, abs=0.005)
    assert m1["lcps"] == pytest.approx(64.89, abs=0.05)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_MP_2"])
    assert m2["y_plus"] == pytest.approx(2.3585, abs=0.005)
    assert m2["cfl"] == pytest.approx(1.4000, abs=0.005)
    assert m2["T_int"] == pytest.approx(375.00, abs=0.05)
    assert m2["sig_vm"] == pytest.approx(123.41, abs=0.05)
    assert m2["lcps"] == pytest.approx(258.64, abs=0.1)
    assert f2 == {"cfd_numerics", "cht_thermal", "compute_econ"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_MP_1", "P_MP_2", "P_MP_3", "P_MP_4"}
    assert all(r["data_status"] == "synthetic-original" for r in candidates.values())
    expected_fails = {
        "P_MP_1": {"thermo_structural"},
        "P_MP_2": set(),
        "P_MP_3": {"cfd_numerics", "thermo_structural", "vv_gci"},
        "P_MP_4": {"compute_econ"},
    }
    for cid, exp in expected_fails.items():
        metrics, fails = eval_capstone_row(candidates[cid])
        assert fails == exp, (cid, fails, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "0.5896",
        "353.00",
        "361.00",
        "103.20",
        "2.035",
        "0.4864",
        "2.176",
        "64.89",
        "2.3585",
        "375.00",
        "123.41",
        "258.64",
        "9.56",
        "90.17",
        "2.551",
        "53.06",
        "163.46",
        "9.6451",
        "13.631",
        "434.51",
    ):
        assert token in worked, token
