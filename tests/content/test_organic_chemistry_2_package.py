"""Organic Chemistry II 0.3.0 package validation, link-only provenance, CSV & independent recalculations."""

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
from courselab.variants import resolve_variant, variant_ids
from tests.content._symbolic_graph_helpers import assert_symbolic_and_graph_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/organic-chemistry-2"
CID = "organic-chemistry-2"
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

R_KJ = 8.31446e-3
RT_298 = R_KJ * 298.15
M_H = 1.007825
M_D = 2.014102
M_C = 12.000000


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def reduced_mass(m1: float, m2: float) -> float:
    return (m1 * m2) / (m1 + m2)


def huckel_gap_beta(n: int) -> float:
    k_h = n // 2
    k_l = k_h + 1
    return 2.0 * (math.cos(k_h * math.pi / (n + 1)) - math.cos(k_l * math.pi / (n + 1)))


def dbe(c: int, h: int, n: int, x: int) -> float:
    return c + 1.0 - h / 2.0 - x / 2.0 + n / 2.0


def fischer_x(ca: float, cb: float, keq: float) -> float:
    a = keq - 1.0
    b = -keq * (ca + cb)
    c = keq * ca * cb
    return (-b - math.sqrt(b * b - 4.0 * a * c)) / (2.0 * a)


def y_lls(step_yield: float, steps: int) -> float:
    return step_yield**steps


def atom_economy(mw_target: float, mw_reactants: float) -> float:
    return 100.0 * mw_target / mw_reactants


def pmi_val(total_input_kg: float, target_kg: float) -> float:
    return total_input_kg / target_kg


def ton_val(cat_yield: float, cat_mol_frac: float) -> float:
    return cat_yield / cat_mol_frac


def kinetic_selectivity(ddg_kj: float, temp_k: float = 298.15) -> float:
    return math.exp(ddg_kj / (R_KJ * temp_k))


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/spectroscopy-catalysis-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/retrosynthesis-audit-rehearsal.csv")}

    oc02 = traces["OC02"]
    oc03 = traces["OC03"]
    oc06 = traces["OC06"]
    ra = rehearsal["R_ALPHA"]
    rb = rehearsal["R_BETA"]

    zt_r = math.exp(5.80 / (R_KJ * 195.0))
    nu_cd_3000 = 3000.0 * math.sqrt(reduced_mass(M_C, M_H) / reduced_mass(M_C, M_D))
    dzpe_ch = 0.5 * 0.0119627 * (3000.0 - nu_cd_3000)
    k2_k_1_m8 = 10.0 ** (0.50 * (9.20 - 10.40))
    fb_py_650 = (10.0 ** (6.50 - 5.23)) / (1.0 + 10.0 ** (6.50 - 5.23))
    fb_py_400 = (10.0 ** (4.00 - 5.23)) / (1.0 + 10.0 ** (4.00 - 5.23))
    return {
        ("organic-chemistry-2-1:huckel-gap", "base"): (huckel_gap_beta(6), ""),
        ("organic-chemistry-2-1:huckel-gap", "organic-chemistry-2-1:huckel-gap-v1"): (huckel_gap_beta(4), ""),
        ("organic-chemistry-2-1:huckel-gap", "organic-chemistry-2-1:huckel-gap-v2"): (huckel_gap_beta(8), ""),
        ("organic-chemistry-2-1:kinetic-ratio", "base"): (math.exp(3.80 / (R_KJ * 240.0)), ""),
        ("organic-chemistry-2-1:coulson-bond-order", "base"): (
            (4.0 / 5.0)
            * (
                math.sin(2.0 * math.pi / 5.0) * math.sin(3.0 * math.pi / 5.0)
                + math.sin(4.0 * math.pi / 5.0) * math.sin(6.0 * math.pi / 5.0)
            ),
            "",
        ),
        ("organic-chemistry-2-2:eyring-symmetry-ratio", "base"): (math.log10(math.exp(52.0 / (R_KJ * 350.0))), ""),
        ("organic-chemistry-2-2:eyring-symmetry-ratio", "organic-chemistry-2-2:eyring-symmetry-ratio-v1"): (
            math.log10(math.exp(52.0 / (R_KJ * 400.0))),
            "",
        ),
        ("organic-chemistry-2-2:photochem-lambda", "base"): (119627.0 / 435.0, "nm"),
        ("organic-chemistry-2-2:mobius-delocalization", "base"): (4.0 * math.sqrt(2.0) - 4.0, ""),
        ("organic-chemistry-2-3:endo-exo-ratio", "base"): (math.exp(6.20 / RT_298), ""),
        ("organic-chemistry-2-3:endo-exo-ratio", "organic-chemistry-2-3:endo-exo-ratio-v1"): (
            math.exp(6.20 / (R_KJ * 250.0)),
            "",
        ),
        ("organic-chemistry-2-3:fmo-gap-diff", "base"): (abs(-542.0 - (-212.0)), "kJ/mol"),
        ("organic-chemistry-2-3:scis-pre-equilibrium-boost", "base"): (1.0 + math.exp(11.40 / RT_298), ""),
        ("organic-chemistry-2-4:hammett-rate-ratio", "base"): (10.0 ** (2.40 * 0.78), ""),
        ("organic-chemistry-2-4:hammett-rate-ratio", "organic-chemistry-2-4:hammett-rate-ratio-v1"): (
            10.0 ** (2.40 * 0.23),
            "",
        ),
        ("organic-chemistry-2-4:hammett-rate-ratio", "organic-chemistry-2-4:hammett-rate-ratio-v2"): (
            10.0 ** (2.40 * (-0.27)),
            "",
        ),
        ("organic-chemistry-2-4:frost-cp-anion", "base"): (
            (4.0 + 4.0 * 2.0 * math.cos(2.0 * math.pi / 5.0)) - 4.0,
            "",
        ),
        ("organic-chemistry-2-4:yukawa-tsuno-ratio", "base"): (
            10.0 ** (-3.20 * (-0.27 + 0.65 * (-0.78 - (-0.27)))),
            "",
        ),
        ("organic-chemistry-2-5:dbe-calc", "base"): (dbe(9, 10, 1, 1), ""),
        ("organic-chemistry-2-5:dbe-calc", "organic-chemistry-2-5:dbe-calc-v1"): (dbe(8, 7, 0, 1), ""),
        ("organic-chemistry-2-5:dbe-calc", "organic-chemistry-2-5:dbe-calc-v2"): (dbe(10, 12, 2, 0), ""),
        ("organic-chemistry-2-5:ir-isotope-shift", "base"): (nu_cd_3000, "cm^-1"),
        ("organic-chemistry-2-5:primary-kie-zpe", "base"): (math.exp(dzpe_ch / RT_298), ""),
        ("organic-chemistry-2-6:hydride-demand", "base"): (15.0 * 5.0 / 4.0, "mmol"),
        ("organic-chemistry-2-6:hydride-demand", "organic-chemistry-2-6:hydride-demand-v1"): (20.0 * 3.0 / 4.0, "mmol"),
        ("organic-chemistry-2-6:epoxide-regio-frac", "base"): (
            math.exp(7.50 / RT_298) / (1.0 + math.exp(7.50 / RT_298)),
            "",
        ),
        ("organic-chemistry-2-6:hydrate-overox-ratio", "base"): ((4.50 / 0.75) * (1.20 / 2.20), ""),
        ("organic-chemistry-2-7:hydrate-fraction", "base"): (
            math.exp(5.60 / RT_298) / (1.0 + math.exp(5.60 / RT_298)),
            "",
        ),
        ("organic-chemistry-2-7:hydrate-fraction", "organic-chemistry-2-7:hydrate-fraction-v1"): (
            math.exp(-3.40 / RT_298) / (1.0 + math.exp(-3.40 / RT_298)),
            "",
        ),
        ("organic-chemistry-2-7:imine-opt-ph", "base"): (0.5 * (6.40 + 3.20), "pH"),
        ("organic-chemistry-2-7:curtin-hammett-hwe", "base"): (math.exp((8.80 - 2.20) / RT_298), ""),
        ("organic-chemistry-2-8:fischer-conv", "base"): (fischer_x(1.00, 3.00, 4.00), "M"),
        ("organic-chemistry-2-8:fischer-conv", "organic-chemistry-2-8:fischer-conv-v1"): (
            fischer_x(1.00, 5.00, 4.00),
            "M",
        ),
        ("organic-chemistry-2-8:tetrahedral-partition", "base"): (10.0 ** (0.50 * (10.0 - 12.4)), ""),
        ("organic-chemistry-2-8:steady-state-acyl-fprod", "base"): (k2_k_1_m8 / (1.0 + k2_k_1_m8), ""),
        ("organic-chemistry-2-9:enolate-kdep", "base"): (10.0 ** (16.0 - 19.5), ""),
        ("organic-chemistry-2-9:enolate-kdep", "organic-chemistry-2-9:enolate-kdep-v1"): (10.0 ** (16.0 - 25.0), ""),
        ("organic-chemistry-2-9:zimmerman-de", "base"): (100.0 * (zt_r - 1.0) / (zt_r + 1.0), "%"),
        ("organic-chemistry-2-9:claisen-coupled-keq", "base"): (
            math.exp(-14.20 / RT_298) * (10.0 ** (16.00 - 10.80)),
            "",
        ),
        ("organic-chemistry-2-10:electron-count", "base"): (16.0, ""),
        ("organic-chemistry-2-10:electron-count", "organic-chemistry-2-10:electron-count-v1"): (14.0, ""),
        ("organic-chemistry-2-10:electron-count", "organic-chemistry-2-10:electron-count-v2"): (18.0, ""),
        ("organic-chemistry-2-10:ton-calc", "base"): (36.8 / (0.0025 * 40.0), ""),
        ("organic-chemistry-2-10:deactivating-catalyst-ton", "base"): (
            (120.0 / 0.250) * (1.0 - math.exp(-0.250 * 6.00)),
            "",
        ),
        ("organic-chemistry-2-11:amine-speciation", "base"): (1.0 / (1.0 + 10.0 ** (6.00 - 5.23)), ""),
        ("organic-chemistry-2-11:amine-speciation", "organic-chemistry-2-11:amine-speciation-v1"): (
            1.0 / (1.0 + 10.0 ** (6.00 - 6.99)),
            "",
        ),
        ("organic-chemistry-2-11:amine-speciation", "organic-chemistry-2-11:amine-speciation-v2"): (
            1.0 / (1.0 + 10.0 ** (5.00 - 4.63)),
            "",
        ),
        ("organic-chemistry-2-11:pt-equilibrium", "base"): (10.0 ** (6.99 - 5.23), ""),
        ("organic-chemistry-2-11:ph-modulated-rate-ratio", "base"): (fb_py_650 / fb_py_400, ""),
        ("organic-chemistry-2-12:atom-economy", "base"): (atom_economy(180.25, 106.12 + 352.41), "%"),
        ("organic-chemistry-2-12:atom-economy", "organic-chemistry-2-12:atom-economy-v1"): (
            atom_economy(166.18, 68.12 + 98.06),
            "%",
        ),
        ("organic-chemistry-2-12:pmi-calc", "base"): ((1.50 + 2.50 + 28.0) / 1.60, ""),
        ("organic-chemistry-2-12:multistep-pmi-propagation", "base"): (12.0 * 1.25 + (18.75 - 1.25), ""),
        ("organic-chemistry-2-13:convergent-gain", "base"): ((0.80**4) / (0.80**7), ""),
        ("organic-chemistry-2-13:convergent-gain", "organic-chemistry-2-13:convergent-gain-v1"): (
            (0.80**5) / (0.80**9),
            "",
        ),
        ("organic-chemistry-2-13:min-step-yield", "base"): (0.50 ** (1.0 / 6.0), ""),
        ("organic-chemistry-2-lab:oc02-dbe", "base"): (
            dbe(int(oc02["c_atoms"]), int(oc02["h_atoms"]), int(oc02["n_atoms"]), int(oc02["halogen_atoms"])),
            "",
        ),
        ("organic-chemistry-2-lab:oc02-dbe", "organic-chemistry-2-lab:oc02-dbe-v1"): (
            dbe(int(oc03["c_atoms"]), int(oc03["h_atoms"]), int(oc03["n_atoms"]), int(oc03["halogen_atoms"])),
            "",
        ),
        ("organic-chemistry-2-lab:oc06-ton", "base"): (
            float(oc06["isolated_product_mmol"])
            / (float(oc06["substrate_mmol"]) * float(oc06["cat_mol_pct"]) / 100.0),
            "",
        ),
        ("organic-chemistry-2-project-guide:rehearsal-ylls", "base"): (
            y_lls(float(ra["step_yield_frac"]), int(ra["lls_steps"])),
            "",
        ),
        ("organic-chemistry-2-project-guide:rehearsal-ae-rb", "base"): (
            atom_economy(float(rb["mw_target_g_mol"]), float(rb["mw_total_reactants_g_mol"])),
            "%",
        ),
        ("organic-chemistry-2-15:coupled-lls-yield", "base"): (0.90 * (0.85**3), ""),
        ("organic-chemistry-2-15:hammett-oa-gain", "base"): (10.0 ** (1.85 * 0.54), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/spectroscopy-catalysis-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/retrosynthesis-audit-rehearsal.csv")}
    oc03, oc04 = traces["OC03"], traces["OC04"]
    ra, rb = rehearsal["R_ALPHA"], rehearsal["R_BETA"]

    oc03_ton = float(oc03["isolated_product_mmol"]) / (
        float(oc03["substrate_mmol"]) * float(oc03["cat_mol_pct"]) / 100.0
    )
    oc04_deficit = float(oc04["substrate_mmol"]) - (
        float(oc04["isolated_product_mmol"])
        + float(oc04["recovered_substrate_mmol"])
        + float(oc04["byproduct_mmol"])
    )
    rho_eas = math.log10(0.0320) / 0.37
    dg_claisen_2 = -RT_298 * math.log(10.0) * (16.0 - 11.0)
    return {
        "organic-chemistry-2-1:uv-huckel-di": {
            "uv_energy": 119627.0 / 260.0,
            "de_beta": 2.0 * (2.0 * math.cos(math.pi / 5.0) + 2.0 * math.cos(2.0 * math.pi / 5.0)) - 4.0,
            "regime": "0",
        },
        "organic-chemistry-2-2:torquoselectivity-di": {
            "torq_ratio": math.exp(10.50 / (R_KJ * 340.0)),
            "torq_frac": math.exp(10.50 / (R_KJ * 340.0)) / (1.0 + math.exp(10.50 / (R_KJ * 340.0))),
            "torq_rule": "0",
        },
        "organic-chemistry-2-3:iedda-fmo-di": {
            "nedda_gap": abs(-680.0 - (-185.0)),
            "iedda_gap": abs(-520.0 - (-245.0)),
            "demand": "0",
        },
        "organic-chemistry-2-4:hammett-extract-di": {
            "rho_val": rho_eas,
            "k_pno2": 10.0 ** (rho_eas * 0.78),
            "ts_charge": "0",
        },
        "organic-chemistry-2-5:ms-nmr-di": {
            "nc_est": 11.00 / 1.10,
            "j_karplus": 9.5 * (math.cos(math.pi) ** 2) - 1.2 * math.cos(math.pi) + 1.4,
            "halogen": "0",
        },
        "organic-chemistry-2-6:redox-bookkeeping-di": {
            "delta_ox": 4.0,
            "cr_equiv": 4.0 / 3.0,
            "selective_ox": "0",
        },
        "organic-chemistry-2-7:acetal-hwe-di": {
            "acetal_conv": fischer_x(1.00, 2.00, 2.50),
            "hwe_e_frac": math.exp(8.10 / RT_298) / (1.0 + math.exp(8.10 / RT_298)),
            "wittig_z": "0",
        },
        "organic-chemistry-2-8:acyl-ladder-di": {
            "lg_ratio": 10.0 ** (0.40 * (16.0 - 10.0)),
            "dg_trans": -RT_298 * math.log(10.0) * (16.0 - 10.0),
            "order_choice": "0",
        },
        "organic-chemistry-2-9:claisen-robinson-di": {
            "claisen_deprot": dg_claisen_2,
            "claisen_net": 13.5 + dg_claisen_2,
            "robinson_steps": "0",
        },
        "organic-chemistry-2-10:pd-cycle-di": {
            "oa_delta_e": 2.0,
            "tof_hr": 240.0 / 6.0,
            "suzuki_base": "0",
        },
        "organic-chemistry-2-11:heterocycle-di": {
            "pyr_pi_dens": 6.0 / 5.0,
            "c2_c3_ratio": math.exp(6.50 / RT_298),
            "indole_site": "0",
        },
        "organic-chemistry-2-12:pg-metrics-di": {
            "pg_yield": 0.85**3,
            "rme_val": 100.0 * 1.25 / (1.20 + 1.80),
            "ortho_pair": "0",
        },
        "organic-chemistry-2-13:retro-scaling-di": {
            "lin_amp": 0.78 ** (-8),
            "conv_amp": 0.78 ** (-4),
            "polarity_match": "0",
        },
        "organic-chemistry-2-lab:lab-reconcile-di": {
            "oc03_tof": oc03_ton / float(oc03["reaction_time_h"]),
            "oc04_deficit": oc04_deficit,
            "oc04_diag": "0",
        },
        "organic-chemistry-2-project-guide:rehearsal-full-reconcile": {
            "alpha_pmi": pmi_val(float(ra["total_input_mass_kg"]), float(ra["target_mass_kg"])),
            "alpha_ton": ton_val(float(ra["cat_step_yield"]), float(ra["cat_mol_frac"])),
            "alpha_s": kinetic_selectivity(float(ra["ddg_dagger_kj_mol"])),
            "beta_s": kinetic_selectivity(float(rb["ddg_dagger_kj_mol"])),
            "decision": "0",
        },
        "organic-chemistry-2-15:cumulative-audit-di": {
            "endo_ratio": math.exp(7.20 / RT_298),
            "dbe_f3": dbe(13, 13, 0, 3),
            "ms_f_trap": "0",
        },
    }


def test_organic_chemistry_2_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["organic-chemistry"]
    assert len(MANIFEST["modules"]) == 16 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 48
    assert len(BANK) == 112 and len(CARDS) == 76 and len(CASES) == 6
    assert len({q["type"] for q in BANK.values()}) == 7
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    randomized_items = [q for q in BANK.values() if q.get("randomization", {}).get("variants")]
    assert len(randomized_items) == 14
    assert sum(len(q["randomization"]["variants"]) for q in randomized_items) == 19
    for assess in MANIFEST["assessments"]:
        if assess["question_ids"]:
            assert assess["points"] == sum(BANK[qid]["points"] for qid in assess["question_ids"]), assess["id"]
    for case in CASES:
        assert all(c["points"] == 0 for c in case["rubric"]), case["id"]

    # Every objective covered by retrieval cards
    all_obj_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    card_obj_ids = {oid for c in CARDS for oid in c["objective_ids"]}
    assert card_obj_ids == all_obj_ids

    # All source IDs in modules and source-map are newly prefixed link-only orgchem2-* sources
    used_sources = {sid for mod in MANIFEST["modules"] for sid in mod["source_ids"]}
    mapped_sources = {sid for mod in SOURCE_MAP["modules"] for sid in mod["source_ids"]}
    assert used_sources == mapped_sources
    assert len(used_sources) == 14
    assert all(sid.startswith("orgchem2-") for sid in used_sources)

    # Schema checks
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

    # Explicit R4 scope boundary disclosure & exclusion enforcement
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("human dosing", "clinical", "fda/ema", "commercial", "unreviewed", "formative-only"):
        assert term in scope_text

    # Scan all course markdown/json files to ensure zero wet-lab operational recipes or dosing claims
    forbidden = re.compile(
        r"\b(?:mg/kg|phase\s+(?:i|ii|iii)\s+trial|rotovap|separatory funnel|dropwise under n2|"
        r"quench with saturated|dry over mgso4|flash chromatography gradient)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".md", ".json", ".csv"}:
            assert not forbidden.search(path.read_text(encoding="utf-8")), path.name


@pytest.mark.parametrize("key,expected", sorted(expected_numeric_map().items()))
def test_organic_chemistry_2_numeric_items_recompute_and_grade(
    key: tuple[str, str], expected: tuple[float, str]
):
    qid, vid = key
    val, unit = expected
    item = BANK[qid]
    resolved = resolve_variant(item, vid if variant_ids(item) else None)
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


def test_every_numeric_variant_is_tested():
    expected_keys = set(expected_numeric_map())
    actual_keys = {
        (qid, vid)
        for qid, item in BANK.items()
        if item["type"] == "numeric"
        for vid in (variant_ids(item) or ["base"])
    }
    assert actual_keys == expected_keys


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_organic_chemistry_2_data_interpretation_items_recompute_and_grade(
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
    if qid == "organic-chemistry-2-4:hammett-extract-di":
        assert "m-chlorobenzene" not in item["prompt"].lower()
        k_val = float(expected_fields["k_pno2"])
        assert not grade(item, AttemptRequest(response={**response, "k_pno2": f"{k_val * 0.5:.12g}"})).correct
        assert not grade(item, AttemptRequest(response={**response, "k_pno2": f"{k_val * 2.0:.12g}"})).correct


def test_organic_chemistry_2_enolate_variant_solution_precision():
    v1 = next(
        v
        for v in BANK["organic-chemistry-2-9:enolate-kdep"]["randomization"]["variants"]
        if v["id"] == "organic-chemistry-2-9:enolate-kdep-v1"
    )
    sol = v1["feedback"]["solution"]
    assert "= 0.0" not in sol
    assert "1.0 × 10⁻⁹" in sol


def test_organic_chemistry_2_choice_and_structured_items_grade_cleanly():
    for qid, item in BANK.items():
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=str(ans))).correct, qid
            wrong = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=str(wrong))).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong_idx = next(i for i in range(len(item["options"])) if i not in ans)
            assert not grade(item, AttemptRequest(response=[wrong_idx])).correct, qid
        elif item["type"] == "structured":
            resp = {fs["id"]: str(fs["answer"]) for fs in item["solution_spec"]["field_specs"]}
            assert grade(item, AttemptRequest(response=resp)).correct, qid
            first = next(iter(resp))
            bad = "1" if resp[first] == "0" else "0"
            assert not grade(item, AttemptRequest(response={**resp, first: bad})).correct, qid


def test_organic_chemistry_2_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/spectroscopy-catalysis-traces.csv")
    assert len(traces) == 6
    for row in traces:
        assert row["data_status"] == "synthetic-original"
        assert float(row["ms_m_plus_1_pct"]) / 1.10 == pytest.approx(float(row["c_atoms"]), abs=0.05)

    oc05 = next(r for r in traces if r["record_id"] == "OC05")
    assert oc05["ms_m_plus_2_pct"] == ""
    assert oc05["evidence_status"] == "ms-m2-channel-unrecorded"

    oc04 = next(r for r in traces if r["record_id"] == "OC04")
    oc04_sum = (
        float(oc04["isolated_product_mmol"])
        + float(oc04["recovered_substrate_mmol"])
        + float(oc04["byproduct_mmol"])
    )
    assert float(oc04["substrate_mmol"]) - oc04_sum == pytest.approx(1.80, abs=1e-6)
    assert oc04["evidence_status"] == "mass-balance-discrepancy"

    for r in load_csv("assignments/retrosynthesis-audit-rehearsal.csv"):
        passes = (
            y_lls(float(r["step_yield_frac"]), int(r["lls_steps"])) >= 0.40
            and atom_economy(float(r["mw_target_g_mol"]), float(r["mw_total_reactants_g_mol"])) >= 60.0
            and pmi_val(float(r["total_input_mass_kg"]), float(r["target_mass_kg"])) <= 15.0
            and ton_val(float(r["cat_step_yield"]), float(r["cat_mol_frac"])) >= 150.0
            and kinetic_selectivity(float(r["ddg_dagger_kj_mol"])) >= 30.0
        )
        assert passes is (r["candidate_id"] == "R_ALPHA")

    project_passing = []
    pb_failures = []
    for r in load_csv("assessment-specs/retrosynthesis-audit-candidates.csv"):
        checks = {
            "ylls": y_lls(float(r["step_yield_frac"]), int(r["lls_steps"])) >= 0.35,
            "ae": atom_economy(float(r["mw_target_g_mol"]), float(r["mw_total_reactants_g_mol"])) >= 55.0,
            "pmi": pmi_val(float(r["total_input_mass_kg"]), float(r["target_mass_kg"])) <= 18.0,
            "ton": ton_val(float(r["cat_step_yield"]), float(r["cat_mol_frac"])) >= 150.0,
            "selectivity": kinetic_selectivity(float(r["ddg_dagger_kj_mol"])) >= 25.0,
        }
        if all(checks.values()):
            project_passing.append(r["candidate_id"])
        if r["candidate_id"] == "P_B":
            pb_failures = [k for k, ok in checks.items() if not ok]
    assert project_passing == ["P_A", "P_D"]
    assert pb_failures == ["pmi"]

    guide = (COURSE / "assignments/retrosynthesis-audit-project-guide.md").read_text(encoding="utf-8")
    for token in ("P_A", "P_B", "P_C", "P_D", "21.5"):
        assert token in guide


def test_organic_chemistry_2_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-5:symbolic-dbe-formula",
                "(2 * c + 2 - h - x + n) / 2",
                "c + 1 - h / 2 - x / 2 - n / 2",
            ),
            (
                f"{CID}-8:symbolic-acyl-kobs",
                "k_1 / (1 + k_m1 / k_2)",
                "k_1 * k_m1 / (k_m1 + k_2)",
            ),
        ],
        (
            f"{CID}-4:graph-hammett-lfer-plot",
            f"{CID}-10:graph-catalytic-ton-vs-loading",
        ),
    )
