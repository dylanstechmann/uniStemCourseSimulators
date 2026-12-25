"""Regenerative Medicine 0.3.0 package validation, link-only provenance, CSV & independent recalculations."""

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

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/regenerative-medicine"
CID = "regenerative-medicine"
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
    "regenmed-mit-ocw-2-787j-syllabus",
    "regenmed-mit-ocw-2-787j-calendar",
    "regenmed-mit-ocw-20-441j-syllabus",
    "regenmed-mit-ocw-3-051j-syllabus",
    "regenmed-mit-ocw-20-430j-syllabus",
    "regenmed-nibib-tissue-engineering",
    "regenmed-openstax-ap2e-ch4",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def l_max_um(d_um2_s: float, c0: float, c_crit: float, q: float) -> float:
    return math.sqrt(2.0 * d_um2_s * (c0 - c_crit) / q)


def e_net_kpa(e0: float, k_deg: float, t: float, e_neo_max: float, k_neo: float) -> float:
    return e0 * math.exp(-k_deg * t) + e_neo_max * (1.0 - math.exp(-k_neo * t))


def lam_vegf_um(d_um2_s: float, k_s: float) -> float:
    return math.sqrt(d_um2_s / k_s)


def tau_w_pa(mu_mpa_s: float, q_mm3_s: float, r_mm: float) -> float:
    return (4.0 * (mu_mpa_s * 1e-3) * q_mm3_s) / (math.pi * (r_mm**3))


def occ(c_nm: float, kd_nm: float) -> float:
    return c_nm / (c_nm + kd_nm)


def krogh_drop(q: float, d_o2: float, r_c: float, r_k: float) -> float:
    return (q / (4.0 * d_o2)) * (2.0 * (r_k**2) * math.log(r_k / r_c) - (r_k**2 - r_c**2))


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/regen-construct-traces.csv")}
    rehearsal = {
        r["candidate_id"]: r for r in load_csv("assignments/regen-construct-rehearsal.csv")
    }

    rc02 = traces["RC02"]
    rc03 = traces["RC03"]
    ra = rehearsal["RC_ALPHA"]

    rc03_lmax = l_max_um(
        float(rc03["diffusivity_um2_s"]),
        float(rc03["c_surface_mol_m3"]),
        float(rc03["c_crit_mol_m3"]),
        float(rc03["q_cell_mol_m3_s"]),
    )
    rc03_gamma = (float(rc03["slab_half_thickness_um"]) / rc03_lmax) ** 2

    rc02_enet = e_net_kpa(
        float(rc02["e_scaffold_initial_kpa"]),
        float(rc02["k_deg_per_day"]),
        float(rc02["time_days"]),
        float(rc02["e_neotissue_max_kpa"]),
        float(rc02["k_neo_per_day"]),
    )
    ra_lmax = l_max_um(
        float(ra["diffusivity_um2_s"]),
        float(ra["c_surface_mol_m3"]),
        float(ra["c_crit_mol_m3"]),
        float(ra["q_cell_mol_m3_s"]),
    )
    ra_enet = e_net_kpa(
        float(ra["e_scaffold_initial_kpa"]),
        float(ra["k_deg_per_day"]),
        float(ra["time_days"]),
        float(ra["e_neotissue_max_kpa"]),
        float(ra["k_neo_per_day"]),
    )

    t_min_2 = math.log((0.150 * 120.0) / (0.050 * 75.0)) / (0.150 - 0.050)
    phi_3 = 150.0 * math.sqrt(0.500 / 1800.0)
    alpha_13 = (6.0 * 1800.0 * 0.180) / (0.036 * (500.0**2))
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if 1.0 - 3.0 * (mid**2) + 2.0 * (mid**3) > alpha_13:
            lo = mid
        else:
            hi = mid
    xi_13 = 0.5 * (lo + hi)

    return {
        f"{CID}-1:fibrotic-gain": ((0.80 * 0.50 * 1.25) / (0.40 * 0.25), ""),
        f"{CID}-1:hyperplasia-recovery": (math.log(5.0) / 0.5365, ""),
        f"{CID}-1:deep-deriv-calc": ((12.0 / 0.250) + (8.00 - 12.0 / 0.250) * math.exp(-0.250 * 4.00), ""),
        f"{CID}-2:gibson-ashby-modulus": (2500.0 * ((1.0 - 0.85) ** 2), ""),
        f"{CID}-2:dip-time-days": (math.log((0.100 * 90.0) / (0.050 * 45.0)) / (0.100 - 0.050), ""),
        f"{CID}-2:deep-deriv-calc": (e_net_kpa(120.0, 0.150, t_min_2, 75.0, 0.050), ""),
        f"{CID}-3:planar-lmax": (l_max_um(1800.0, 0.22, 0.02, 0.016), ""),
        f"{CID}-3:thiele-effectiveness": (100.0 * math.sqrt(0.80 / 2000.0), ""),
        f"{CID}-3:deep-deriv-calc": (math.tanh(phi_3) / phi_3, ""),
        f"{CID}-4:vegf-lambda": (lam_vegf_um(72.0, 0.0020), "μm"),
        f"{CID}-4:poiseuille-ratio": ((16.0 / 8.0) ** 4, ""),
        f"{CID}-4:deep-deriv-calc": ((60.0**3 - 50.0**3) ** (1.0 / 3.0), ""),
        f"{CID}-5:m2-m1-ratio": ((0.30 + 0.40 * 0.20) / (0.10 + 0.60 * 0.20), ""),
        f"{CID}-5:capsule-flux-fraction": (0.050 / (0.050 + 90.0 / 600.0), ""),
        f"{CID}-5:deep-deriv-calc": ((720.0 / 24.0) * (1.0 / 0.300 - 1.0), ""),
        f"{CID}-6:cylindrical-wall-shear": (tau_w_pa(0.90, 8.00, 0.250), "Pa"),
        f"{CID}-6:sls-storage-modulus": (15.0 + 25.0 * (4.0 / 5.0), ""),
        f"{CID}-6:deep-deriv-calc": ((((1.00e-6) ** 3) / 0.0400) ** 0.25 * 1.0e6, ""),
        f"{CID}-7:diffusive-wash-scale": ((1500.0 / 50.0) ** 2, ""),
        f"{CID}-7:dna-clearance-time": (math.log(1.0 / 0.020) / 0.400, "h"),
        f"{CID}-7:deep-deriv-calc": ((math.log(1.0 / 0.600) / 0.050) - (math.log(1.0 / 0.020) / 0.600), ""),
        f"{CID}-8:power-law-shear-rate": (((3.0 * 0.40 + 1.0) / (4.0 * 0.40)) * (4.0 * 5.00 / (math.pi * (0.250**3))), ""),
        f"{CID}-8:nozzle-pressure-drop": ((2.0 * 12.0 * 420.0 / 0.200) / 1000.0, ""),
        f"{CID}-8:deep-deriv-calc": ((1050.0 * 9.81 * (0.00200**2)) / (4.0 * 0.000400), ""),
        f"{CID}-9:higuchi-release": (0.120 * math.sqrt(9.00), ""),
        f"{CID}-9:steady-receptor-occupancy": (occ(9.00 / (0.200 * 3.00), 10.0), ""),
        f"{CID}-9:deep-deriv-calc": (1.0 / math.cosh(math.sqrt((0.0020 * (400.0**2)) / 80.0)), ""),
        f"{CID}-10:hepatic-well-stirred": ((15.0 * 20.0) / (15.0 + 20.0), ""),
        f"{CID}-10:renal-starling-gfr": (0.300 * ((50.0 - 10.0) - (25.0 - 0.0)), ""),
        f"{CID}-10:deep-deriv-calc": ((20.0 * (1.0 - math.exp(-40.0 / 20.0))) - ((20.0 * 40.0) / (20.0 + 40.0)), ""),
        f"{CID}-11:cable-velocity-scaling": (45.0 / math.sqrt(9.00), ""),
        f"{CID}-11:axon-space-constant": (math.sqrt((0.000450 * 2000.0) / (2.0 * 100.0)) * 10000.0, ""),
        f"{CID}-11:deep-deriv-calc": (20.0 * math.exp(-0.0350 / math.sqrt(4.00e5 / 1.60e8)), ""),
        f"{CID}-12:rc03-hypoxia-number": (rc03_gamma, ""),
        f"{CID}-12:rc02-net-modulus": (rc02_enet, ""),
        f"{CID}-13:organoid-rcrit": (math.sqrt(6.0 * 1600.0 * (0.20 - 0.02) / 0.012), ""),
        f"{CID}-13:viable-volume-fraction": (1.0 - (0.600**3), ""),
        f"{CID}-13:deep-deriv-calc": (500.0 * (1.0 - xi_13), ""),
        f"{CID}-project-guide:rehearsal-lmax": (ra_lmax, ""),
        f"{CID}-project-guide:rehearsal-enet": (ra_enet, ""),
        f"{CID}-14:pinhole-permeability": (0.995 * 10.0 + 0.0050 * 8000.0, ""),
        f"{CID}-14:shrinkage-density-inflation": (320.0 / (0.800**2), ""),
        f"{CID}-15:synthorgan-krogh-drop": (krogh_drop(0.020, 1800.0, 30.0, 120.0), ""),
        f"{CID}-15:shear-radius-fix": (tau_w_pa(0.85, 1.333, 0.150), ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/regen-construct-traces.csv")}
    rehearsal = {
        r["candidate_id"]: r for r in load_csv("assignments/regen-construct-rehearsal.csv")
    }
    rc06 = traces["RC06"]
    rb = rehearsal["RC_BETA"]
    rc06_lmax = l_max_um(
        float(rc06["diffusivity_um2_s"]),
        float(rc06["c_surface_mol_m3"]),
        float(rc06["c_crit_mol_m3"]),
        float(rc06["q_cell_mol_m3_s"]),
    )
    rb_lmax = l_max_um(
        float(rb["diffusivity_um2_s"]),
        float(rb["c_surface_mol_m3"]),
        float(rb["c_crit_mol_m3"]),
        float(rb["q_cell_mol_m3_s"]),
    )
    return {
        (f"{CID}-1:fibrotic-gain", "alt-1"): ((0.90 * 0.60 * 1.50) / (0.45 * 0.30), ""),
        (f"{CID}-2:gibson-ashby-modulus", "alt-1"): (3000.0 * ((1.0 - 0.80) ** 2), ""),
        (f"{CID}-3:planar-lmax", "alt-1"): (l_max_um(2200.0, 0.20, 0.02, 0.022), ""),
        (f"{CID}-4:vegf-lambda", "alt-1"): (lam_vegf_um(81.0, 0.0025), "μm"),
        (f"{CID}-5:m2-m1-ratio", "alt-1"): ((0.35 + 0.50 * 0.10) / (0.15 + 0.50 * 0.10), ""),
        (f"{CID}-6:cylindrical-wall-shear", "alt-1"): (tau_w_pa(0.85, 10.0, 0.250), "Pa"),
        (f"{CID}-7:diffusive-wash-scale", "alt-1"): ((1000.0 / 50.0) ** 2, ""),
        (f"{CID}-8:power-law-shear-rate", "alt-1"): (((3.0 * 0.50 + 1.0) / (4.0 * 0.50)) * (4.0 * 6.00 / (math.pi * (0.250**3))), ""),
        (f"{CID}-9:higuchi-release", "alt-1"): (0.080 * math.sqrt(16.0), ""),
        (f"{CID}-10:hepatic-well-stirred", "alt-1"): ((10.0 * 30.0) / (10.0 + 30.0), ""),
        (f"{CID}-11:cable-velocity-scaling", "alt-1"): (48.0 / math.sqrt(16.0), ""),
        (f"{CID}-12:rc03-hypoxia-number", "alt-1"): ((float(rc06["slab_half_thickness_um"]) / rc06_lmax) ** 2, ""),
        (f"{CID}-13:organoid-rcrit", "alt-1"): (math.sqrt(6.0 * 1800.0 * (0.22 - 0.02) / 0.024), ""),
        (f"{CID}-project-guide:rehearsal-lmax", "alt-1"): (rb_lmax, ""),
        (f"{CID}-14:pinhole-permeability", "alt-1"): (0.990 * 12.0 + 0.010 * 6000.0, ""),
        (f"{CID}-15:synthorgan-krogh-drop", "alt-1"): (krogh_drop(0.016, 2000.0, 25.0, 100.0), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/regen-construct-traces.csv")}
    rehearsal = {
        r["candidate_id"]: r for r in load_csv("assignments/regen-construct-rehearsal.csv")
    }
    rc04, rc05 = traces["RC04"], traces["RC05"]
    ra, rb = rehearsal["RC_ALPHA"], rehearsal["RC_BETA"]

    return {
        f"{CID}-1:scar-partition-table": {"lambda_crit": 2.0, "s_star": 0.80, "regime": "0"},
        f"{CID}-2:remodeling-trajectory-table": {
            "e_scaf": 80.0 * math.exp(-0.060 * 20.0),
            "e_neo": 60.0 * (1.0 - math.exp(-0.050 * 20.0)),
            "e_net": e_net_kpa(80.0, 0.060, 20.0, 60.0, 0.050),
            "porosity_effect": "0",
        },
        f"{CID}-3:krogh-cylinder-table": {
            "delta_c": krogh_drop(0.020, 2000.0, 20.0, 80.0),
            "c_outer": 0.200 - krogh_drop(0.020, 2000.0, 20.0, 80.0),
            "geom_ratio": "0",
        },
        f"{CID}-4:sprouting-kinetics-table": {
            "rel_conc": math.exp(-1.0),
            "cell_grad": 20.0 / 200.0,
            "ingress_h": 500.0 / 10.0,
            "dll4_role": "0",
        },
        f"{CID}-5:encapsulation-audit-table": {
            "delta_cap": 7.50 / 0.050,
            "r_total": (60.0 / 2000.0) + (150.0 / 750.0),
            "m2_pitfall": "0",
        },
        f"{CID}-6:bioreactor-flow-table": {
            "tau_plate": (6.0 * 0.85e-3 * 25.0) / (10.0 * (0.500**2)),
            "cyl_ratio": 8.0,
            "deborah_interp": "0",
        },
        f"{CID}-7:decm-tradeoff-table": {
            "f_gag": math.exp(-0.050 * 6.908),
            "e_decm": 50.0 * math.exp(-0.010 * 6.908) + 80.0 * (math.exp(-0.050 * 6.908) ** 2),
            "selectivity": "0",
        },
        f"{CID}-8:printability-viability-table": {
            "tau_w": 250.0,
            "v_shear": math.exp(-0.0025 * (250.0 - 150.0) * 0.400),
            "v_total": math.exp(-0.0025 * (250.0 - 150.0) * 0.400) * 0.900,
            "slumping_criterion": "0",
        },
        f"{CID}-9:depot-comparison-table": {
            "c_ss": 8.00 / (0.250 * 2.00),
            "tau_ss": 4.0,
            "higuchi_rate": 0.100 / (2.0 * math.sqrt(4.00)),
            "occupancy_scaling": "0",
        },
        f"{CID}-10:organ-module-comparison": {
            "cl_pt": 10.0 * (1.0 - math.exp(-1.0)),
            "filtered_load": 24.0,
            "fe_x": (24.0 - 18.0) / 24.0,
            "flow_limit": "0",
        },
        f"{CID}-11:cardiac-clamping-table": {
            "eps_stiff": (0.75 * 20.0 * 0.80) / (0.75 * 16.0 + 0.25 * 352.0),
            "eps_soft": (0.75 * 20.0 * 0.80) / (0.75 * 16.0 + 0.25 * 16.0),
            "reentry_cm": 25.0 * 0.200,
            "myelin_scaling": "0",
        },
        f"{CID}-12:lab-reconciliation": {
            "rc04_enet": e_net_kpa(
                float(rc04["e_scaffold_initial_kpa"]),
                float(rc04["k_deg_per_day"]),
                float(rc04["time_days"]),
                float(rc04["e_neotissue_max_kpa"]),
                float(rc04["k_neo_per_day"]),
            ),
            "rc05_lmax": l_max_um(
                float(rc05["diffusivity_um2_s"]),
                float(rc05["c_surface_mol_m3"]),
                float(rc05["c_crit_mol_m3"]),
                float(rc05["q_cell_mol_m3_s"]),
            ),
            "rc05_enet": e_net_kpa(
                float(rc05["e_scaffold_initial_kpa"]),
                float(rc05["k_deg_per_day"]),
                float(rc05["time_days"]),
                float(rc05["e_neotissue_max_kpa"]),
                float(rc05["k_neo_per_day"]),
            ),
            "rc05_diag": "0",
        },
        f"{CID}-13:organoid-rim-table": {
            "r_nec": 0.500 * 424.264,
            "h_rim": 0.500 * 424.264,
            "f_viable": 1.0 - 0.500**3,
            "rim_paradox": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "alpha_tau": tau_w_pa(float(ra["viscosity_mpa_s"]), float(ra["flow_mm3_s"]), float(ra["channel_radius_mm"])),
            "alpha_occ": occ(float(ra["c_eff_nm"]), float(ra["kd_nm"])),
            "beta_enet": e_net_kpa(
                float(rb["e_scaffold_initial_kpa"]),
                float(rb["k_deg_per_day"]),
                float(rb["time_days"]),
                float(rb["e_neotissue_max_kpa"]),
                float(rb["k_neo_per_day"]),
            ),
            "beta_vegf": lam_vegf_um(float(rb["vegf_diff_um2_s"]), float(rb["vegf_decay_per_s"])),
            "decision": "0",
        },
        f"{CID}-14:surrogate-ppv-table": {
            "ppv": (0.88 * 0.25) / (0.88 * 0.25 + 0.20 * 0.75),
            "teer_app": 1.0 / (0.990 / 1000.0 + 0.010 / 10.0),
            "endpoint_lesson": "0",
        },
        f"{CID}-15:model-identifiability": {
            "ratio_dq": (200.0**2) / (2.0 * 0.180),
            "cl_ws": (8.00 * 16.0) / (8.00 + 16.0),
            "ident_check": "0",
        },
    }


def test_regenerative_medicine_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["stem-cell-biology", "biomaterials", "physiology"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["bioreactors"]

    assert len(MANIFEST["modules"]) == 16 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 48
    assert len(BANK) == 112 and len(CARDS) == 76 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert len(SOURCE_MAP["modules"]) == 16
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    variant_count = sum(1 for q in BANK.values() if "randomization" in q)
    assert variant_count == 16

    obj_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    card_covered = {oid for c in CARDS for oid in c["objective_ids"]}
    assert card_covered == obj_ids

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
    for term in ("dosing", "clinical", "fda/ema", "gmp", "commercialization", "unreviewed", "formative-only"):
        assert term in scope_text

    # Ensure no R4-prohibited positive dosing/trial/regulatory claims appear in any reading
    forbidden = re.compile(
        r"\b(?:mg/kg|phase\s+(?:i|ii|iii)|fda[- ]approved|clinical\s+efficacy|patient\s+dosage)\b",
        re.IGNORECASE,
    )
    for md in list((COURSE / "modules").glob("*.md")) + list((COURSE / "labs").glob("*.md")) + list((COURSE / "assignments").glob("*.md")):
        assert not forbidden.search(md.read_text(encoding="utf-8")), md.name


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_regenerative_medicine_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0, unit)
    assert not grade(item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_regenerative_medicine_variant_items_recompute_and_grade(
    key: tuple[str, str], expected: tuple[float, str]
):
    qid, vid = key
    val, unit = expected
    base = BANK[qid]
    variant = next(v for v in base["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in base.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


def test_regenerative_medicine_choice_items_grade():
    for item in BANK.values():
        if item["type"] in {"single_choice", "multiple_select"}:
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, item["id"]
            if item["type"] == "multiple_select":
                assert 1 <= len(ans) < len(item["options"]), item["id"]
            wrong = (
                (ans + 1) % len(item["options"])
                if item["type"] == "single_choice"
                else [i for i in range(len(item["options"])) if i not in ans][:1]
            )
            assert not grade(item, AttemptRequest(response=wrong)).correct, item["id"]


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_regenerative_medicine_data_interpretation_items_recompute_and_grade(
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


def test_regenerative_medicine_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/regen-construct-traces.csv")
    assert len(traces) == 6
    rc05 = next(r for r in traces if r["record_id"] == "RC05")
    assert rc05["vegf_diff_um2_s"] == "" and rc05["vegf_decay_per_s"] == ""
    assert rc05["evidence_status"] == "vegf-channel-unrecorded"

    rc01 = next(r for r in traces if r["record_id"] == "RC01")
    rc02 = next(r for r in traces if r["record_id"] == "RC02")
    assert rc01["cohort_group"] == rc02["cohort_group"] == "chemistry-alpha-trajectory"

    for r in load_csv("assignments/regen-construct-rehearsal.csv"):
        lm = l_max_um(float(r["diffusivity_um2_s"]), float(r["c_surface_mol_m3"]), float(r["c_crit_mol_m3"]), float(r["q_cell_mol_m3_s"]))
        en = e_net_kpa(float(r["e_scaffold_initial_kpa"]), float(r["k_deg_per_day"]), float(r["time_days"]), float(r["e_neotissue_max_kpa"]), float(r["k_neo_per_day"]))
        lv = lam_vegf_um(float(r["vegf_diff_um2_s"]), float(r["vegf_decay_per_s"]))
        tw = tau_w_pa(float(r["viscosity_mpa_s"]), float(r["flow_mm3_s"]), float(r["channel_radius_mm"]))
        th = occ(float(r["c_eff_nm"]), float(r["kd_nm"]))
        passes = lm >= 220.0 and en >= 45.0 and lv >= 160.0 and (0.10 <= tw <= 1.20) and th >= 0.55
        assert passes is (r["candidate_id"] == "RC_ALPHA")

    passing = []
    for r in load_csv("assessment-specs/regen-construct-candidates.csv"):
        lm = l_max_um(float(r["diffusivity_um2_s"]), float(r["c_surface_mol_m3"]), float(r["c_crit_mol_m3"]), float(r["q_cell_mol_m3_s"]))
        en = e_net_kpa(float(r["e_scaffold_initial_kpa"]), float(r["k_deg_per_day"]), float(r["time_days"]), float(r["e_neotissue_max_kpa"]), float(r["k_neo_per_day"]))
        lv = lam_vegf_um(float(r["vegf_diff_um2_s"]), float(r["vegf_decay_per_s"]))
        tw = tau_w_pa(float(r["viscosity_mpa_s"]), float(r["flow_mm3_s"]), float(r["channel_radius_mm"]))
        th = occ(float(r["c_eff_nm"]), float(r["kd_nm"]))
        if lm >= 200.0 and en >= 40.0 and lv >= 150.0 and (0.10 <= tw <= 1.20) and th >= 0.50:
            passing.append(r["candidate_id"])
    assert passing == ["PC_A", "PC_D"]

    guide = (COURSE / "assignments/regen-construct-audit-project-guide.md").read_text(encoding="utf-8")
    assert "PC_A" in guide and "PC_D" in guide
    assert "PC_B" in guide and "161.81" in guide


def test_regenerative_medicine_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-3:symbolic-krogh-diffusion-radius-squared",
            "(4 * C_0 * D) / R_o2",
            "2 * D * C_0 / R_o2",
        ),
        (
            f"{CID}-2:symbolic-scaffold-cell-seeding-density",
            "(V_susp / A_scaf) * rho_c",
            "V_susp * A_scaf / rho_c",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic" and item["points"] == 2
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True
        assert canonical_res.score == pytest.approx(item["points"]), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True
        assert equiv_res.score == pytest.approx(item["points"]), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.score == 0
        assert disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        f"{CID}-3:graph-avascular-oxygen-profile-vs-depth",
        f"{CID}-3:graph-max-slab-thickness-vs-o2-consumption",
    ):
        item = BANK[qid]
        assert item["type"] == "graph" and item["points"] == 3
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == pytest.approx(obs[p["id"]]["x"], abs=p["x_tolerance"]), (qid, p["id"])
            mean_y = sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"])
            assert p["y"] == pytest.approx(mean_y, abs=max(p["y_tolerance"], 1e-9)), (qid, p["id"])

        full_resp = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        full_res = grade(item, AttemptRequest(response=full_resp))
        assert full_res.correct is True
        assert full_res.score == pytest.approx(item["points"])
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        one_wrong_resp = {
            **full_resp,
            f"{first['id']}_x": str(first["x"] + max(first["x_tolerance"], 1.0) * 10 + 100.0),
            f"{first['id']}_y": str(first["y"] + max(first["y_tolerance"], 1.0) * 10 + 100.0),
        }
        partial_res = grade(item, AttemptRequest(response=one_wrong_resp))
        assert partial_res.correct is False
        assert 0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        wrong_resp = {
            **{f"{p['id']}_x": str(p["x"] + max(p["x_tolerance"], 1.0) * 10 + 100.0) for p in pts},
            **{f"{p['id']}_y": str(p["y"] + max(p["y_tolerance"], 1.0) * 10 + 100.0) for p in pts},
        }
        wrong_res = grade(item, AttemptRequest(response=wrong_resp))
        assert wrong_res.correct is False
        assert wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "graph_coordinates_incorrect"
