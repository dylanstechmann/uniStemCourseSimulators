"""Construction Engineering 0.5.0 package validation, link-only provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
import json
import math
import os
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/construction-engineering"
CID = "construction-engineering"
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
REGISTRY_PATH = Path(
    os.environ.get("COURSELAB_SOURCE_REGISTRY") or (ROOT / "content/sources/registry.json")
)
REGISTRY = {
    s["id"]: s for s in json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))["sources"]
}

EXPECTED_SOURCES = {
    "constreng-mit-ocw-1-050-fall-2004-syllabus",
    "constreng-mit-ocw-1-051-fall-2003-syllabus",
    "constreng-mit-ocw-1-051-fall-2003-notes",
    "constreng-mit-ocw-1-054-spring-2004-syllabus",
    "constreng-mit-ocw-1-361-fall-2004-syllabus",
    "constreng-mit-ocw-1-364-fall-2003-syllabus",
    "constreng-mit-ocw-1-040-spring-2009-syllabus",
    "constreng-mit-ocw-1-011-spring-2011-syllabus",
    "constreng-mit-ocw-1-020-spring-2008-syllabus",
    "constreng-mit-ocw-1-72-fall-2005-syllabus",
    "constreng-usgs-surface-runoff",
    "constreng-nist-tn1297-uncertainty",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def footing_qmax(b_m: float, p_kn: float, m_kn_m: float) -> float:
    e_m = m_kn_m / p_kn
    return (p_kn / (b_m * b_m)) * (1.0 + 6.0 * e_m / b_m)


def whitney_mn_kn_m(
    b_mm: float, d_mm: float, as_mm2: float, fc_mpa: float, fy_mpa: float
) -> float:
    a_mm = (as_mm2 * fy_mpa) / (0.85 * fc_mpa * b_mm)
    return as_mm2 * fy_mpa * (d_mm - a_mm / 2.0) * 1.0e-6


def rational_qp_m3_s(c_coeff: float, i_mm_h: float, area_ha: float) -> float:
    return (c_coeff * i_mm_h * area_ha) / 360.0


def consolidation_nc_mm(
    cc: float, h0_mm: float, e0: float, sig0_kpa: float, dsig_kpa: float
) -> float:
    return (cc * h0_mm / (1.0 + e0)) * math.log10((sig0_kpa + dsig_kpa) / sig0_kpa)


def pile_capacity(
    d_m: float,
    l1_m: float,
    cu1_kpa: float,
    alpha1: float,
    l2_m: float,
    cu2_kpa: float,
    alpha2: float,
    nc: float,
    cub_kpa: float,
) -> tuple[float, float, float]:
    perimeter = math.pi * d_m
    q_s = alpha1 * cu1_kpa * perimeter * l1_m + alpha2 * cu2_kpa * perimeter * l2_m
    q_b = nc * cub_kpa * math.pi * (d_m**2) / 4.0
    return q_s, q_b, q_s + q_b


def group_efficiency(m: int, n: int, d_m: float, s_m: float) -> float:
    theta = math.degrees(math.atan(d_m / s_m))
    return 1.0 - theta * ((n - 1) * m + (m - 1) * n) / (90.0 * m * n)


def negative_skin_friction(beta: float, sigma_v: float, d_m: float, l_n: float) -> float:
    return beta * sigma_v * math.pi * d_m * l_n


def group_settlement_2to1(
    q_g: float, b_g: float, z: float, cc: float, h_m: float, e0: float, s0: float
) -> float:
    dsig = q_g / ((b_g + z) ** 2)
    return (cc * h_m * 1000.0 / (1.0 + e0)) * math.log10((s0 + dsig) / s0)


def aggregate_volume(wc: float, water: float, air: float, gc: float = 3.15) -> float:
    cement = water / wc
    return 1.0 - water / 1000.0 - cement / (gc * 1000.0) - air


def fine_aggregate_mass(v_agg: float, f_fa: float, g_fa: float) -> float:
    return f_fa * v_agg * g_fa * 1000.0


def batch_cement_mass(volume: float, water: float, wc: float) -> float:
    return volume * water / wc


def maturity_index(history: list[tuple[float, float]], t0: float = -10.0) -> float:
    return sum((t - t0) * dt for t, dt in history)


def maturity_strength(m_index: float, s_u: float = 50.0, m_50: float = 8000.0) -> float:
    return s_u * m_index / (m_index + m_50)


def eval_facility_candidate(row: dict[str, str]) -> dict[str, float]:
    mu = float(row["wu_kn_m"]) * (float(row["span_m"]) ** 2) / 8.0
    mn = whitney_mn_kn_m(
        float(row["b_mm"]),
        float(row["d_mm"]),
        float(row["as_mm2"]),
        float(row["fc_mpa"]),
        float(row["fy_mpa"]),
    )
    dcr = mu / (0.90 * mn)
    q_act = float(row["p_serv_kn"]) / (float(row["footing_b_m"]) ** 2)
    fs_bear = float(row["q_ult_kpa"]) / q_act
    sc_mm = consolidation_nc_mm(
        float(row["cc"]),
        float(row["h0_mm"]),
        float(row["e0"]),
        float(row["sig0_kpa"]),
        float(row["dsig_kpa"]),
    )
    u_eff = (1.0 - float(row["f_bridge"])) * float(row["u_cav"]) + float(row["f_bridge"]) * float(
        row["u_stud"]
    )
    qp = rational_qp_m3_s(
        float(row["c_runoff"]), float(row["i_mm_h"]), float(row["area_ha"])
    )
    eta_q = qp / float(row["q_cap_m3_s"])
    return {
        "mu": mu,
        "mn": mn,
        "dcr": dcr,
        "fs_bear": fs_bear,
        "sc_mm": sc_mm,
        "u_eff": u_eff,
        "qp": qp,
        "eta_q": eta_q,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/structural-site-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/modular-facility-rehearsal.csv")}

    ce02 = traces["CE02"]
    ce03 = traces["CE03"]
    r1 = eval_facility_candidate(reh["R_MOD_1"])
    r2 = eval_facility_candidate(reh["R_MOD_2"])

    fe5 = (math.pi**2) * 200000.0 / (90.0**2)
    fcr5 = (0.658 ** (345.0 / fe5)) * 345.0

    c8_comp = (0.90 * 1.80 + 0.35 * 1.20) / 3.00
    s_scs8 = 25400.0 / 80.0 - 254.0

    rcav9 = 0.12 + 0.012 / 0.16 + 0.140 / 0.035 + 0.020 / 0.10 + 0.04
    rstud9 = 0.12 + 0.012 / 0.16 + 0.140 / 0.14 + 0.020 / 0.10 + 0.04

    ka2_d = (1.0 - math.sin(math.radians(32.0))) / (1.0 + math.sin(math.radians(32.0)))
    b3_d, p3_d = math.radians(26.0), math.radians(34.0)
    a4_d = 0.80 * (0.003 / (0.003 + 0.005)) * 560.0
    jp5_d = 4.0 * (60.0**2 + 80.0**2)
    m5_d = 120.0 * 200.0
    cpi12_d = 320000.0 / 360000.0
    spi12_d = 320000.0 / 400000.0

    return {
        f"{CID}-1:factored-moment": ((1.2 * 10.5 + 1.6 * 6.0) * (8.0**2) / 8.0, "kN*m"),
        f"{CID}-1:seismic-base-shear": (0.140 * 1800.0, "kN"),
        f"{CID}-1:fosm-reliability-index": (
            (260.0 - 150.0) / math.sqrt((260.0 * 0.10) ** 2 + (150.0 * 0.20) ** 2),
            "",
        ),
        f"{CID}-2:effective-stress": (3.0 * 18.0 + 2.0 * (20.0 - 9.81), ""),
        f"{CID}-2:terzaghi-qult": (
            12.0 * 25.1 * 1.3 + (18.5 * 1.2) * 12.7 + 0.5 * 18.5 * 2.5 * 9.7 * 0.8,
            "",
        ),
        f"{CID}-2:rankine-active-overturning": (
            (1.0 / 6.0) * ka2_d * 18.0 * (4.0**3) * 5.0,
            "kN*m",
        ),
        f"{CID}-3:two-branch-consolidation": (
            (0.045 * 4000.0 / 1.90) * math.log10(135.0 / 90.0)
            + (0.36 * 4000.0 / 1.90) * math.log10(180.0 / 135.0),
            "mm",
        ),
        f"{CID}-3:consolidation-t90": (0.848 * (2.0**2) / 2.40, ""),
        f"{CID}-3:infinite-slope-ru-fs": (
            8.0 / (19.5 * 3.50 * math.sin(b3_d) * math.cos(b3_d))
            + (1.0 - 0.25 / (math.cos(b3_d) ** 2)) * (math.tan(p3_d) / math.tan(b3_d)),
            "",
        ),
        f"{CID}-4:whitney-mn": (whitney_mn_kn_m(300.0, 520.0, 1500.0, 35.0, 420.0), "kN*m"),
        f"{CID}-4:rc-shear-vn": (
            (0.17 * math.sqrt(35.0) * 300.0 * 520.0 + 142.0 * 420.0 * 520.0 / 200.0) * 1.0e-3,
            "kN",
        ),
        f"{CID}-4:tension-controlled-mn-max": (
            0.85 * 35.0 * 350.0 * a4_d * (560.0 - a4_d / 2.0) * 1.0e-6,
            "kN*m",
        ),
        f"{CID}-5:column-pn": (fcr5 * 5800.0 * 1.0e-3, "kN"),
        f"{CID}-5:bolt-tearout": (1.2 * 25.0 * 10.0 * 450.0 * 1.0e-3, "kN"),
        f"{CID}-5:eccentric-bolt-shear": (
            math.hypot(120.0 / 4.0 + m5_d * 60.0 / jp5_d, m5_d * 80.0 / jp5_d),
            "kN",
        ),
        f"{CID}-6:gel-space-ratio": ((0.68 * 0.80) / (0.32 * 0.80 + 0.44), ""),
        f"{CID}-6:adiabatic-rise": ((380.0 * 400.0 * 0.80) / (2400.0 * 0.90), "K"),
        f"{CID}-6:fickian-chloride-initiation": ((50.0**2) / (4.0 * 30.0 * (0.8134**2)), ""),
        f"{CID}-7:bank-from-compacted": (2200.0 * (18.7 / 17.0), ""),
        f"{CID}-7:overhaul-moment": (1400.0 * (520.0 - 150.0) / 1000.0, ""),
        f"{CID}-7:limit-economic-haul": (150.0 + (4.20 * 1.25 + 1.65) / 0.015, "m"),
        f"{CID}-8:rational-qp": (rational_qp_m3_s(c8_comp, 72.0, 3.00), "m^3/s"),
        f"{CID}-8:scs-runoff-depth": (((90.0 - 0.2 * s_scs8) ** 2) / (90.0 + 0.8 * s_scs8), "mm"),
        f"{CID}-8:detention-orifice-weir-rate": (
            0.950
            - (
                0.60 * 0.040 * math.sqrt(2.0 * 9.81 * 1.60)
                + 1.70 * 1.50 * ((1.60 - 1.20) ** 1.5)
            ),
            "m^3/s",
        ),
        f"{CID}-9:parallel-ueff": (0.85 * (1.0 / rcav9) + 0.15 * (1.0 / rstud9), "W/(m^2*K)"),
        f"{CID}-9:ach-vent-load": (1206.0 * (0.50 * 300.0 / 3600.0) * 30.0, "W"),
        f"{CID}-9:transient-co2-dilution": (
            420.0 + ((0.144 / (0.80 * 200.0)) * 1.0e6) * (1.0 - math.exp(-0.80 * 1.50)),
            "",
        ),
        f"{CID}-10:rss-tolerance": (math.sqrt(3.0 * (3.0**2) + 4.0**2 + 2.0**2), "mm"),
        f"{CID}-10:sling-tension": ((1.15 * 120.0) / (2.0 * (3.0 / 5.0)), "kN"),
        f"{CID}-10:crane-max-pick-radius": ((4800.0 / 1.50 - 90.0 * 8.00) / 140.0, "m"),
        f"{CID}-11:cpm-total-float": (7.0, ""),
        f"{CID}-11:cpm-crash-cost": (180.0, ""),
        f"{CID}-11:parallel-branch-crash-cost": (2.0 * 70.0 + (70.0 + 60.0) + 160.0, ""),
        f"{CID}-12:darcy-headloss": (0.020 * (240.0 / 0.100) * (2.0**2) / (2.0 * 9.81), "m"),
        f"{CID}-12:feeder-vdrop": (2.0 * 40.0 * 120.0 * 0.80e-3, "V"),
        f"{CID}-12:evm-composite-eac": (
            360000.0 + (800000.0 - 320000.0) / (cpi12_d * spi12_d),
            "",
        ),
        f"{CID}-13:ce02-qmax": (
            footing_qmax(
                float(ce02["footing_width_b_m"]),
                float(ce02["applied_load_p_kn"]),
                float(ce02["applied_moment_m_kn_m"]),
            ),
            "",
        ),
        f"{CID}-13:ce03-beam-mn": (
            whitney_mn_kn_m(
                float(ce03["beam_b_mm"]),
                float(ce03["beam_d_mm"]),
                float(ce03["steel_area_as_mm2"]),
                float(ce03["concrete_fc_mpa"]),
                float(ce03["steel_fy_mpa"]),
            ),
            "kN*m",
        ),
        f"{CID}-14:coupled-pad-widen": (300.0 / (450.0 / (2.25**2)), ""),
        f"{CID}-14:ext-thermal-break": (0.85 / 5.00 + 0.15 / 2.00, "W/(m^2*K)"),
        f"{CID}-project-guide:rehearsal-dcr": (r1["dcr"], ""),
        f"{CID}-project-guide:rehearsal-settlement": (r2["sc_mm"], "mm"),
        f"{CID}-15:discrim-qmin": ((562.5 / 6.25) * (1.0 - 6.0 * (140.625 / 562.5) / 2.50), ""),
        f"{CID}-15:discrim-cv-ratio": ((4.00**2) / (2.00**2), ""),
        f"{CID}-16:pile-ultimate-capacity": (
            pile_capacity(0.60, 10.0, 45.0, 0.55, 6.0, 90.0, 0.45, 9.0, 90.0)[2],
            "",
        ),
        f"{CID}-16:group-efficiency": (group_efficiency(3, 3, 0.60, 1.80), ""),
        f"{CID}-16:negative-skin-friction": (
            negative_skin_friction(0.25, 40.0, 0.60, 4.0),
            "",
        ),
        f"{CID}-16:group-settlement-2to1": (
            group_settlement_2to1(1800.0, 4.2, 6.0, 0.30, 12.0, 0.80, 160.0),
            "",
        ),
        f"{CID}-16:net-pile-capacity": (
            pile_capacity(0.60, 10.0, 45.0, 0.55, 6.0, 90.0, 0.45, 9.0, 90.0)[2]
            - negative_skin_friction(0.25, 40.0, 0.60, 4.0),
            "",
        ),
        f"{CID}-17:aggregate-absolute-volume": (aggregate_volume(0.45, 180.0, 0.06), ""),
        f"{CID}-17:fine-aggregate-mass": (
            fine_aggregate_mass(aggregate_volume(0.45, 180.0, 0.06), 0.40, 2.65),
            "",
        ),
        f"{CID}-17:batch-cement-mass": (batch_cement_mass(0.75, 180.0, 0.45), ""),
        f"{CID}-17:maturity-index": (
            maturity_index([(20.0, 24.0), (10.0, 24.0), (25.0, 24.0)]),
            "",
        ),
        f"{CID}-17:maturity-strength": (
            maturity_strength(maturity_index([(20.0, 24.0), (10.0, 24.0), (25.0, 24.0)])),
            "",
        ),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/structural-site-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/modular-facility-rehearsal.csv")}
    ce06 = traces["CE06"]
    r2 = eval_facility_candidate(reh["R_MOD_2"])
    fe5_v = (math.pi**2) * 200000.0 / (125.0**2)
    c8_comp = (0.90 * 1.80 + 0.35 * 1.20) / 3.00
    rcav9 = 0.12 + 0.012 / 0.16 + 0.140 / 0.035 + 0.020 / 0.10 + 0.04
    rstud9 = 0.12 + 0.012 / 0.16 + 0.140 / 0.14 + 0.020 / 0.10 + 0.04
    return {
        (f"{CID}-1:factored-moment", "v1"): ((1.2 * 12.0 + 1.6 * 7.5) * (6.0**2) / 8.0, "kN*m"),
        (f"{CID}-2:effective-stress", "v1"): (2.0 * 18.0 + 3.0 * (20.0 - 9.81), ""),
        (f"{CID}-3:two-branch-consolidation", "v1"): (
            (0.045 * 3800.0 / 1.90) * math.log10(135.0 / 90.0)
            + (0.36 * 3800.0 / 1.90) * math.log10(180.0 / 135.0),
            "mm",
        ),
        (f"{CID}-4:whitney-mn", "v1"): (whitney_mn_kn_m(300.0, 520.0, 1200.0, 35.0, 420.0), "kN*m"),
        (f"{CID}-5:column-pn", "v1"): (0.877 * fe5_v * 5800.0 * 1.0e-3, "kN"),
        (f"{CID}-6:gel-space-ratio", "v1"): ((0.68 * 0.80) / (0.32 * 0.80 + 0.56), ""),
        (f"{CID}-7:bank-from-compacted", "v1"): (2500.0 * (18.7 / 17.0), ""),
        (f"{CID}-8:rational-qp", "v1"): (rational_qp_m3_s(c8_comp, 90.0, 3.00), "m^3/s"),
        (f"{CID}-9:parallel-ueff", "v1"): (0.80 * (1.0 / rcav9) + 0.20 * (1.0 / rstud9), "W/(m^2*K)"),
        (f"{CID}-10:rss-tolerance", "v1"): (math.sqrt(4.0 * (3.0**2) + 4.0**2 + 2.0**2), "mm"),
        (f"{CID}-11:cpm-total-float", "v1"): (5.0, ""),
        (f"{CID}-12:darcy-headloss", "v1"): (
            0.020 * (240.0 / 0.125) * ((2.0 * (0.100 / 0.125) ** 2) ** 2) / (2.0 * 9.81),
            "m",
        ),
        (f"{CID}-13:ce02-qmax", "v1"): (
            footing_qmax(
                float(ce06["footing_width_b_m"]),
                float(ce06["applied_load_p_kn"]),
                float(ce06["applied_moment_m_kn_m"]),
            ),
            "",
        ),
        (f"{CID}-14:coupled-pad-widen", "v1"): (300.0 / (450.0 / (2.50**2)), ""),
        (f"{CID}-project-guide:rehearsal-dcr", "v1"): (r2["dcr"], ""),
        (f"{CID}-15:discrim-qmin", "v1"): ((625.0 / 6.25) * (1.0 - 6.0 * (125.0 / 625.0) / 2.50), ""),
        (f"{CID}-16:pile-ultimate-capacity", "v1"): (
            pile_capacity(0.50, 10.0, 40.0, 0.55, 8.0, 85.0, 0.45, 9.0, 85.0)[2],
            "",
        ),
        (f"{CID}-16:pile-ultimate-capacity", "v2"): (
            pile_capacity(0.70, 12.0, 50.0, 0.50, 8.0, 95.0, 0.45, 9.0, 95.0)[2],
            "",
        ),
        (f"{CID}-16:group-efficiency", "v1"): (group_efficiency(4, 4, 0.60, 1.80), ""),
        (f"{CID}-16:group-efficiency", "v2"): (group_efficiency(3, 3, 0.60, 2.40), ""),
        (f"{CID}-16:negative-skin-friction", "v1"): (
            negative_skin_friction(0.30, 35.0, 0.50, 5.0),
            "",
        ),
        (f"{CID}-16:negative-skin-friction", "v2"): (
            negative_skin_friction(0.20, 50.0, 0.60, 6.0),
            "",
        ),
        (f"{CID}-16:group-settlement-2to1", "v1"): (
            group_settlement_2to1(2400.0, 4.8, 6.0, 0.30, 12.0, 0.80, 160.0),
            "",
        ),
        (f"{CID}-16:group-settlement-2to1", "v2"): (
            group_settlement_2to1(1500.0, 3.6, 6.0, 0.30, 12.0, 0.80, 160.0),
            "",
        ),
        (f"{CID}-16:net-pile-capacity", "v1"): (898.0, ""),
        (f"{CID}-16:net-pile-capacity", "v2"): (1310.0, ""),
        (f"{CID}-17:aggregate-absolute-volume", "v1"): (
            aggregate_volume(0.40, 180.0, 0.05),
            "",
        ),
        (f"{CID}-17:aggregate-absolute-volume", "v2"): (
            aggregate_volume(0.50, 200.0, 0.07),
            "",
        ),
        (f"{CID}-17:fine-aggregate-mass", "v1"): (
            fine_aggregate_mass(aggregate_volume(0.40, 180.0, 0.05), 0.38, 2.62),
            "",
        ),
        (f"{CID}-17:fine-aggregate-mass", "v2"): (
            fine_aggregate_mass(aggregate_volume(0.50, 200.0, 0.07), 0.42, 2.68),
            "",
        ),
        (f"{CID}-17:batch-cement-mass", "v1"): (batch_cement_mass(0.80, 180.0, 0.45), ""),
        (f"{CID}-17:batch-cement-mass", "v2"): (batch_cement_mass(0.60, 200.0, 0.50), ""),
        (f"{CID}-17:maturity-index", "v1"): (
            maturity_index([(15.0, 24.0), (25.0, 24.0), (20.0, 24.0)]),
            "",
        ),
        (f"{CID}-17:maturity-index", "v2"): (
            maturity_index([(8.0, 24.0), (20.0, 24.0), (28.0, 24.0)]),
            "",
        ),
        (f"{CID}-17:maturity-strength", "v1"): (maturity_strength(5040.0), ""),
        (f"{CID}-17:maturity-strength", "v2"): (maturity_strength(12000.0), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/structural-site-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/modular-facility-rehearsal.csv")}
    ce04, ce06 = traces["CE04"], traces["CE06"]
    r1, r2 = eval_facility_candidate(reh["R_MOD_1"]), eval_facility_candidate(reh["R_MOD_2"])

    fs_dry3 = math.tan(math.radians(32.0)) / math.tan(math.radians(22.0))
    a4 = (1500.0 * 420.0) / (0.85 * 35.0 * 300.0)
    c4 = a4 / 0.80
    fe5_s = (math.pi**2) * 200000.0 / (150.0**2)
    aw8 = (1.00 + 2.0 * 0.40) * 0.40
    pw8 = 1.00 + 2.0 * 0.40 * math.sqrt(5.0)
    rh8 = aw8 / pw8
    qcap8 = (1.0 / 0.030) * (rh8 ** (2.0 / 3.0)) * (0.010**0.5) * aw8
    tsling10 = (1.15 * 120.0) / (2.0 * (3.0 / 5.0))

    return {
        f"{CID}-1:load-path-table": {
            "trib_w": 3.60 * 3.00,
            "dcr": (1.2 * 10.8 + 1.6 * 7.2) * (6.0**2) / 8.0 / 135.0,
            "uplift": "0",
        },
        f"{CID}-2:footing-eccentricity": {
            "ecc": 180.0 / 600.0,
            "qmax": footing_qmax(2.50, 600.0, 180.0),
            "kern": "0",
        },
        f"{CID}-3:slope-seepage-table": {
            "fs_dry": fs_dry3,
            "fs_seep": (9.81 / 19.62) * fs_dry3,
            "stability": "0",
        },
        f"{CID}-4:rc-ductility-table": {
            "eps_t": 0.003 * (520.0 - c4) / c4,
            "rho_b": 0.85 * 0.80 * (35.0 / 420.0) * (0.003 / (0.003 + 420.0 / 200000.0)),
            "ductile": "0",
        },
        f"{CID}-5:slender-column-table": {
            "fe_mpa": fe5_s,
            "fcr_mpa": 0.877 * fe5_s,
            "upgrade": "0",
        },
        f"{CID}-6:hydration-durability-table": {
            "fc_mpa": 95.0 / (8.0**0.44),
            "sig_res": 0.50 * 18000.0 * 1.0e-5 * 25.0,
            "cover_scale": "0",
        },
        f"{CID}-7:mass-haul-table": {
            "loose_vol": 1500.0 * (17.0 / 13.6),
            "qb_rate": (60.0 * 0.80 / 12.0) * 15.0 / (17.0 / 13.6),
            "ordinate": "0",
        },
        f"{CID}-8:manning-swale-table": {
            "rh_m": rh8,
            "qcap": qcap8,
            "detention": "0",
        },
        f"{CID}-9:dewpoint-plane-table": {
            "t_plane": 21.0 - (4.195 / 4.435) * 30.0,
            "ev_kpa": 0.50 * 0.6108 * math.exp((17.27 * 21.0) / (21.0 + 237.3)),
            "cond_risk": "0",
        },
        f"{CID}-10:rigging-crane-table": {
            "f_comp": tsling10 * 0.800,
            "fs_tip": 4200.0 / (138.0 * 16.0 + 80.0 * 7.50),
            "bias_rule": "0",
        },
        f"{CID}-11:float-distinction-table": {
            "tf_x": 3.0,
            "ff_x": 0.0,
            "shared_float": "0",
        },
        f"{CID}-12:evm-table": {
            "cpi": 200000.0 / 250000.0,
            "eac": 600000.0 / 0.800,
            "evm_trap": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "ce04_qmax": footing_qmax(
                float(ce04["footing_width_b_m"]),
                float(ce04["applied_load_p_kn"]),
                float(ce04["applied_moment_m_kn_m"]),
            ),
            "ce04_qp": rational_qp_m3_s(
                float(ce04["runoff_coeff_c"]),
                float(ce04["rainfall_i_mm_h"]),
                float(ce04["catchment_area_ha"]),
            ),
            "ce06_mn": whitney_mn_kn_m(
                float(ce06["beam_b_mm"]),
                float(ce06["beam_d_mm"]),
                float(ce06["steel_area_as_mm2"]),
                float(ce06["concrete_fc_mpa"]),
                float(ce06["steel_fy_mpa"]),
            ),
            "ce04_diag": "0",
        },
        f"{CID}-14:coupled-layout-table": {
            "qp_s1": rational_qp_m3_s(0.90, 72.0, 0.060),
            "qcond_s2": 0.28 * 790.0 * 25.0,
            "tradeoff": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_fs": r1["fs_bear"],
            "r1_ueff": r1["u_eff"],
            "r2_etaq": r2["eta_q"],
            "decision": "0",
        },
        f"{CID}-15:model-identifiability": {
            "p_rec": (2.50**2) * 0.5 * (144.0 + 36.0),
            "m_rec": (2.50**3) * (144.0 - 36.0) / 12.0,
            "ident": "0",
        },
        f"{CID}-16:pile-group-audit-table": {
            "shaft_kn": pile_capacity(0.60, 10.0, 45.0, 0.55, 6.0, 90.0, 0.45, 9.0, 90.0)[0],
            "group_capacity_kn": 0.727 * 9 * 1153.6,
            "net_capacity_kn": pile_capacity(0.60, 10.0, 45.0, 0.55, 6.0, 90.0, 0.45, 9.0, 90.0)[2]
            - negative_skin_friction(0.25, 40.0, 0.60, 4.0),
            "settlement_control": "0",
        },
        f"{CID}-17:batch-maturity-table": {
            "v_agg_m3": aggregate_volume(0.45, 180.0, 0.06),
            "m_fa_kg": fine_aggregate_mass(aggregate_volume(0.45, 180.0, 0.06), 0.40, 2.65),
            "maturity_degh": maturity_index([(20.0, 24.0), (10.0, 24.0), (25.0, 24.0)]),
            "maturity_limit": "0",
        },
    }


def test_construction_engineering_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.5.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert len(MANIFEST["modules"]) == 18 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 7 and len(MANIFEST["lesson_objectives"]) == 54
    assert len(BANK) == 138 and len(CARDS) == 84 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 4
    assert sum(1 for q in BANK.values() if q.get("randomization", {}).get("seeded")) == 26
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 36
    assert len(SOURCE_MAP["modules"]) == 18
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    assert {m["module_id"] for m in SOURCE_MAP["modules"]} == {m["id"] for m in MANIFEST["modules"]}
    for sid in EXPECTED_SOURCES:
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
            {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())},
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
    for term in ("pe stamp", "osha", "unreviewed", "formative-only", "human dosing"):
        assert term in scope_text

    # Ensure no clinical/operational recipe leaks into instructional module text
    all_readings = "\n".join(
        p.read_text(encoding="utf-8").casefold()
        for p in sorted((COURSE / "modules").glob("*.md"))
    )
    for forbidden in (r"\bfda\s+approval\b", r"\bclinical\s+trial\b", r"\bdosing\s+regimen\b", r"\bweld\s+at\s+\d+\s*a\b"):
        assert not re.search(forbidden, all_readings), forbidden


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_construction_engineering_numeric_items_recompute_and_grade(
    qid: str, expected: tuple[float, str]
):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_construction_engineering_variant_items_recompute_and_grade(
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
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_construction_engineering_data_interpretation_items_recompute_and_grade(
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


def test_construction_engineering_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_construction_engineering_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/structural-site-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"footing-sweep", "beam-hydrology-sweep"}

    for row in traces:
        q_calc = footing_qmax(
            float(row["footing_width_b_m"]),
            float(row["applied_load_p_kn"]),
            float(row["applied_moment_m_kn_m"]),
        )
        if row["evidence_status"] == "capacity-demand-mismatch":
            assert abs(float(row["reported_qmax_kpa"]) - q_calc) > 50.0
        else:
            assert float(row["reported_qmax_kpa"]) == pytest.approx(q_calc, abs=0.05)

        if row["evidence_status"] == "hydrology-channel-unrecorded":
            assert row["runoff_coeff_c"] == "" and row["measured_peak_q_m3_s"] == ""
        else:
            qp_calc = rational_qp_m3_s(
                float(row["runoff_coeff_c"]),
                float(row["rainfall_i_mm_h"]),
                float(row["catchment_area_ha"]),
            )
            assert float(row["measured_peak_q_m3_s"]) == pytest.approx(qp_calc, abs=0.001)

    for row in load_csv("assignments/modular-facility-rehearsal.csv"):
        m = eval_facility_candidate(row)
        passes = (
            m["dcr"] <= 0.85
            and m["fs_bear"] >= 3.00
            and m["sc_mm"] <= 25.0
            and m["u_eff"] <= 0.300
            and m["eta_q"] <= 0.80
        )
        assert passes is (row["candidate_id"] == "R_MOD_1")

    project_passing = []
    pf2_fails = []
    for row in load_csv("assessment-specs/modular-facility-candidates.csv"):
        m = eval_facility_candidate(row)
        checks = {
            "dcr": m["dcr"] <= 0.90,
            "fs_bear": m["fs_bear"] >= 2.80,
            "sc_mm": m["sc_mm"] <= 30.0,
            "u_eff": m["u_eff"] <= 0.350,
            "eta_q": m["eta_q"] <= 0.85,
        }
        if all(checks.values()):
            project_passing.append(row["candidate_id"])
        if row["candidate_id"] == "P_F2":
            pf2_fails = [k for k, ok in checks.items() if not ok]
    assert project_passing == ["P_F1", "P_F4"]
    assert pf2_fails == ["fs_bear"]

    guide = (COURSE / "assignments/modular-facility-audit-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_F1", "P_F2", "P_F3", "P_F4"):
        assert cid in guide
    assert "2.500" in guide


def test_construction_engineering_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-9:symbolic-composite-wall-thermal-resistance",
                "(L1 * k2 + L2 * k1) / (k1 * k2)",
                "(L1 + L2) / (k1 + k2)",
            ),
            (
                f"{CID}-10:symbolic-crane-overturning-moment",
                "d_arm * W",
                "W / d_arm",
            ),
            (
                f"{CID}-16:symbolic-downdrag",
                "p * L_n * sigma_v * beta",
                "beta * sigma_v * p / L_n",
            ),
            (
                f"{CID}-17:symbolic-maturity-strength",
                "M * S_u / (M + M_50)",
                "S_u * M_50 / (M + M_50)",
            ),
        ],
        (
            f"{CID}-9:graph-conductive-heat-flux-vs-insulation-thickness",
            f"{CID}-11:graph-cpm-duration-vs-bottleneck-delay",
            f"{CID}-16:graph-group-settlement-vs-width",
            f"{CID}-17:graph-maturity-strength",
        ),
    )


def test_construction_engineering_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:structural-site-trace-audit-structured",
            f"{CID}-15:load-path-identifiability-structured",
            f"{CID}-16:structured-pile-group-audit",
            f"{CID}-17:structured-batch-maturity-audit",
        ),
    )
