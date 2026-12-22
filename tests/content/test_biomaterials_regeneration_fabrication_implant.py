"""Independent recalculation and grading tests for Biomaterials 0.6.0-0.7.0 modules and derivations."""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/biomaterials"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}
CASES = {
    c["id"]: c
    for c in json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
}
CARDS = {
    c["id"]: c
    for c in json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
}


def load_candidates() -> dict[str, dict[str, float]]:
    with (COURSE / "assignments/implant-fabrication-candidates.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        return {
            row["candidate_id"]: {k: float(v) for k, v in row.items() if k != "candidate_id"}
            for row in csv.DictReader(handle)
        }


def krogh_um(d_1e9: float, c0: float, qv: float) -> float:
    return math.sqrt(4.0 * (d_1e9 * 1e-9) * c0 / qv) * 1e6


def wall_shear_pa(k_pa_sn: float, n: float, r_mm: float, q_mm3_s: float) -> float:
    gamma_w = ((3.0 * n + 1.0) / (4.0 * n)) * (4.0 * (q_mm3_s * 1e-9) / (math.pi * (r_mm * 1e-3) ** 3))
    return k_pa_sn * (gamma_w**n)


def stress_retention(ei_gpa: float, ai_mm2: float, eb_gpa: float, ab_mm2: float) -> float:
    return 1.0 / (1.0 + (ei_gpa * ai_mm2) / (eb_gpa * ab_mm2))


def goodman_sf(sa: float, sm: float, se: float, uts: float) -> float:
    return 1.0 / (sa / se + sm / uts)


def faraday_ug_day(m_g_mol: float, i_ua: float, z: float) -> float:
    return (m_g_mol * (i_ua * 1e-6) / (z * 96485.0)) * 86400.0 * 1e6


def coupled_trough_stiffness(ks0: float, ke: float, kt_inf: float, kg: float) -> float:
    t_star = (1.0 / (ke - kg)) * math.log((ke * ks0) / (kg * kt_inf))
    return ks0 * math.exp(-ke * t_star) + kt_inf * (1.0 - math.exp(-kg * t_star))


def kozeny_carman_from_target_modulus(es_mpa: float, e_target_mpa: float, dp_um: float, c_ga: float = 1.0) -> float:
    rel_density_sq = e_target_mpa / (c_ga * es_mpa)
    phi = 1.0 - math.sqrt(rel_density_sq)
    return (phi**3) * (dp_um**2) / (180.0 * rel_density_sq)


def exact_krogh_outer_conc(c0: float, qv: float, d_m2_s: float, r_m: float, rc_m: float) -> float:
    return c0 - (qv / (4.0 * d_m2_s)) * (2.0 * (r_m**2) * math.log(r_m / rc_m) - (r_m**2 - rc_m**2))


def nozzle_pressure_mpa(k_pa_sn: float, n: float, r_mm: float, l_mm: float, q_mm3_s: float) -> float:
    tau_w = wall_shear_pa(k_pa_sn, n, r_mm, q_mm3_s)
    return (2.0 * (l_mm * 1e-3) * tau_w / (r_mm * 1e-3)) / 1e6


NEW_NUMERIC_ANSWERS: dict[str, tuple[float, str]] = {
    "biomaterials-21:krogh-radius": (krogh_um(1.8, 0.18, 0.054), "μm"),
    "biomaterials-21:planar-vs-krogh": (math.sqrt(1.0 / 6.0), ""),
    "biomaterials-21:mmp-timp-steady-state": (0.90 / (0.040 * (15.0 / (1.0 + 10.0 / 5.0))), "mg/mL"),
    "biomaterials-21:capsule-flux-fraction": (4.0e4 / (4.0e4 + (96e-6 / 6.0e-10)), ""),
    "biomaterials-22:power-law-viscosity": (32.0 * (250.0 ** (0.40 - 1.0)), "Pa·s"),
    "biomaterials-22:wall-shear-stress": (wall_shear_pa(32.0, 0.40, 0.20, 5.0), "Pa"),
    "biomaterials-22:lyophilization-pore-size": (210.0 * ((0.40 / 1.60) ** 0.65), "μm"),
    "biomaterials-22:printability-shape-factor": ((2.40**2) / (16.0 * 0.30), ""),
    "biomaterials-23:stress-shielding-ratio": (stress_retention(110.0, 54.0, 18.0, 220.0), ""),
    "biomaterials-23:goodman-safety-factor": (goodman_sf(120.0, 200.0, 300.0, 800.0), ""),
    "biomaterials-23:archard-wear-volume": ((1.5e-6 * 1800.0 * 3.0e4 / 1.2e9) * 1e9, "mm^3"),
    "biomaterials-23:faraday-ion-release": (faraday_ug_day(52.0, 2.5, 3), ""),
}

DEEP_DERIV_NUMERIC_ANSWERS: dict[str, tuple[float, str]] = {
    "biomaterials-1:deep-deriv-calc": (math.degrees(math.acos(1.80 * math.cos(math.radians(72.0)))), ""),
    "biomaterials-2:deep-deriv-calc": (coupled_trough_stiffness(100.0, 0.060, 120.0, 0.020), "N/mm"),
    "biomaterials-5:deep-deriv-calc": (3.5e-6 * ((2.4e-3) ** 2) / 1.6e-11, ""),
    "biomaterials-6:deep-deriv-calc": (kozeny_carman_from_target_modulus(1200.0, 75.0, 150.0), "μm^2"),
    "biomaterials-7:deep-deriv-calc": ((12.0 * 2.50) / (1.0 + 0.20 * 40.0 + 12.0 * 2.50), ""),
    "biomaterials-8:deep-deriv-calc": (120.0 / (22000.0 / ((1.0 - 2.0 / 4.0) * 8.314 * 310.0)), "kg/mol"),
    "biomaterials-9:deep-deriv-calc": (math.log(80.0 / 5.00) / 0.0450, ""),
    "biomaterials-10:deep-deriv-calc": (16.0 * (2.60**2 + 2.00**2) / (2.60**2 - 2.00**2), ""),
    "biomaterials-15:deep-deriv-calc": (((0.50 * 40.0 * 0.10) ** 2) / (1.5e-6 * (2.0 * 40.0 - 2.0) * 2.0) / 3600.0, "h"),
    "biomaterials-21:deep-deriv-calc": (exact_krogh_outer_conc(0.220, 0.0250, 2.0e-9, 80.0e-6, 5.0e-6), "mol/m³"),
    "biomaterials-22:deep-deriv-calc": (nozzle_pressure_mpa(40.0, 0.45, 0.200, 15.0, 6.00), "MPa"),
    "biomaterials-23:deep-deriv-calc": ((1.0 - 180.0 / 900.0) ** 10, ""),
}


def test_biomaterials_070_metadata_preserves_legacy_phrase_and_exclusions():
    assert MANIFEST["version"] == "0.7.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert len(BANK) == 162
    assert len(CARDS) == 101
    assert len(CASES) == 7
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.7.1." in syllabus
    assert "Weeks 3, 9 and 13 also have expanded" in syllabus
    assert "162 practice items, 101 retrieval cards, and 7 self-assessment cases" in syllabus
    for term in ("clinical translation", "regulatory", "commercialization"):
        assert term in MANIFEST["description"].casefold() or term in " ".join(MANIFEST["limitations"]).casefold()
        assert term in syllabus.casefold()
    dossier_case = CASES["biomaterials:fabrication-implant-case"]
    assert dossier_case["mode"] == "self-assessment"
    assert len(dossier_case["rubric"]) == 5
    assert all(c["points"] == 0 for c in dossier_case["rubric"])


def fmt_sig(value: float, sig: int = 3) -> str:
    if value == 0:
        return "0." + "0" * (sig - 1) if sig > 1 else "0"
    decimals = sig - 1 - math.floor(math.log10(abs(value)))
    if decimals > 0:
        return f"{value:.{decimals}f}"
    return f"{value:.{sig}g}"


@pytest.mark.parametrize("qid,expected_unit", sorted(NEW_NUMERIC_ANSWERS.items()))
def test_new_numeric_items_recompute_and_grade_with_sig_figs(qid: str, expected_unit: tuple[float, str]):
    expected, unit = expected_unit
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if raw.get("randomization") is not None else raw
    spec = item["solution_spec"]
    assert abs(spec["answer"] - expected) <= spec["tolerance"]
    sf = spec["significant_figures"] or 3
    formatted = fmt_sig(expected, sf) if not unit else f"{fmt_sig(expected, sf)} {unit}"
    assert grade(item, AttemptRequest(response=formatted)).correct, (qid, formatted)
    wrong = fmt_sig(expected * 1.35, sf) if not unit else f"{fmt_sig(expected * 1.35, sf)} {unit}"
    assert not grade(item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("qid,expected_unit", sorted(DEEP_DERIV_NUMERIC_ANSWERS.items()))
def test_wave6b_deep_deriv_items_recompute_and_grade(qid: str, expected_unit: tuple[float, str]):
    expected, unit = expected_unit
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if raw.get("randomization") is not None else raw
    spec = item["solution_spec"]
    assert abs(spec["answer"] - expected) <= spec["tolerance"]
    assert spec["unit"] == unit
    assert spec["unit_required"] is bool(unit)
    for text in (item["prompt"], item["feedback"]["hint"], item["feedback"]["solution"]):
        assert "*" not in text, (qid, text)
    sf = spec["significant_figures"] or 3
    formatted = fmt_sig(expected, sf) if not unit else f"{fmt_sig(expected, sf)} {unit}"
    assert grade(item, AttemptRequest(response=formatted)).correct, (qid, formatted)
    wrong = fmt_sig(expected * 1.35, sf) if not unit else f"{fmt_sig(expected * 1.35, sf)} {unit}"
    assert not grade(item, AttemptRequest(response=wrong)).correct, qid
    if spec["unit_required"]:
        assert not grade(item, AttemptRequest(response=fmt_sig(expected, sf))).correct, qid


def test_wave6b_core_modules_have_katex_derivations_tables_and_wired_items():
    lessons = {lesson["id"]: lesson for m in MANIFEST["modules"] for lesson in m["lessons"]}
    assessments = {a["id"]: a for a in MANIFEST["assessments"]}
    for n in (1, 2, 5, 6, 7, 8, 9, 10, 15, 21, 22, 23):
        lid = f"biomaterials-{n}"
        qid = f"{lid}:deep-deriv-calc"
        cid = f"{lid}-card-deep"
        lesson = lessons[lid]
        assessment = assessments[f"{lid}-practice"]
        assert qid in lesson["question_ids"] and qid in assessment["question_ids"]
        assert cid in lesson["card_ids"] and cid in CARDS
        assert assessment["points"] == sum(BANK[q]["points"] for q in assessment["question_ids"])
        reading = (COURSE / lesson["reading"]).read_text(encoding="utf-8")
        assert len(re.findall(r"\$\$[\s\S]+?\$\$", reading)) >= 4, lid
        assert re.search(r"^\|[\s:|\\-]+\|$", reading, re.M), lid


def test_new_data_interpretation_items_and_csv_gates_recompute():
    c = load_candidates()
    assert set(c) == {"Cand-1", "Cand-2", "Cand-3", "Cand-4"}

    di_expected = {
        "biomaterials-21:paracrine-immune-accounting": {
            "engraftment_pct": f"{fmt_sig(100.0 * 6.0e4 / 2.0e6)} %",
            "paracrine_share": fmt_sig((1.50 - 6.0 * 3.0e-3) / 1.50),
            "m2_fraction": fmt_sig(3.6e5 / (1.2e5 + 3.6e5)),
            "interpretation": "2",
        },
        "biomaterials-22:electrospinning-and-nozzle-scaling": {
            "fiber_diameter": f"{fmt_sig(480.0 * math.sqrt((2.0 / 1.0) * (12.0 / 15.0)))} nm",
            "shear_a": f"{fmt_sig(4 * 4.0e-9 * 2.5 / (math.pi * (0.25e-3) ** 3))} Pa",
            "shear_b": f"{fmt_sig(4 * 4.0e-9 * 2.5 / (math.pi * (0.125e-3) ** 3))} Pa",
            "viability_check": "1",
        },
        "biomaterials-23:fatigue-galvanic-coupled": {
            "cycle_fraction": fmt_sig((110.0 / 143.0) ** 10),
            "anode_current_density": fmt_sig(0.20 * (1.0 + 10.0 / 0.50)),
            "total_anode_current": f"{fmt_sig(0.20 * (1.0 + 10.0 / 0.50) * 0.50)} μA",
            "galvanic_design_choice": "1",
        },
        "biomaterials-24:dossier-fabrication-krogh": {
            "cand1_shear": f"{fmt_sig(wall_shear_pa(c['Cand-1']['consistency_k_pa_sn'], c['Cand-1']['flow_index_n'], c['Cand-1']['nozzle_radius_mm'], c['Cand-1']['flow_rate_mm3_s']))} Pa",
            "cand2_krogh": f"{fmt_sig(krogh_um(c['Cand-2']['krogh_diffusivity_1e-9_m2_s'], c['Cand-2']['surface_c0_mol_m3'], c['Cand-2']['cell_uptake_qv_mol_m3_s']))} μm",
            "cand4_krogh": f"{fmt_sig(krogh_um(c['Cand-4']['krogh_diffusivity_1e-9_m2_s'], c['Cand-4']['surface_c0_mol_m3'], c['Cand-4']['cell_uptake_qv_mol_m3_s']))} μm",
            "gate_a_status": "1",
        },
        "biomaterials-24:dossier-implant-budget": {
            "cand3_stress_ret": fmt_sig(stress_retention(c['Cand-3']['implant_modulus_gpa'], c['Cand-3']['implant_area_mm2'], c['Cand-3']['bone_modulus_gpa'], c['Cand-3']['bone_area_mm2'])),
            "cand3_ion_rate": fmt_sig(faraday_ug_day(c['Cand-3']['molar_mass_g_mol'], c['Cand-3']['corr_current_ua'], c['Cand-3']['valence_z'])),
            "cand4_goodman": fmt_sig(goodman_sf(c['Cand-4']['amp_stress_mpa'], c['Cand-4']['mean_stress_mpa'], c['Cand-4']['endurance_mpa'], c['Cand-4']['uts_mpa'])),
            "cand4_ion_rate": fmt_sig(faraday_ug_day(c['Cand-4']['molar_mass_g_mol'], c['Cand-4']['corr_current_ua'], c['Cand-4']['valence_z'])),
        },
    }
    for qid, response in di_expected.items():
        item = BANK[qid]
        assert grade(item, AttemptRequest(response=response)).correct, qid
        first_key = next(iter(response))
        bad_val = "0" if response[first_key] in {"1", "2"} else "9.99e5"
        assert not grade(item, AttemptRequest(response={**response, first_key: bad_val})).correct

    # Verify non-compensatory candidate gate outcomes on implant-fabrication-candidates.csv.
    passing = []
    for cid, row in c.items():
        tau = wall_shear_pa(row["consistency_k_pa_sn"], row["flow_index_n"], row["nozzle_radius_mm"], row["flow_rate_mm3_s"])
        r_max = krogh_um(row["krogh_diffusivity_1e-9_m2_s"], row["surface_c0_mol_m3"], row["cell_uptake_qv_mol_m3_s"])
        s_ret = stress_retention(row["implant_modulus_gpa"], row["implant_area_mm2"], row["bone_modulus_gpa"], row["bone_area_mm2"])
        ng = goodman_sf(row["amp_stress_mpa"], row["mean_stress_mpa"], row["endurance_mpa"], row["uts_mpa"])
        ion = faraday_ug_day(row["molar_mass_g_mol"], row["corr_current_ua"], row["valence_z"])
        if tau <= 5000.0 and r_max >= 180.0 and s_ret >= 0.500 and ng >= 1.50 and ion <= 50.0:
            passing.append(cid)
    assert passing == ["Cand-4"]
