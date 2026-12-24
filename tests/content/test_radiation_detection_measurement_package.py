"""Radiation Detection 0.4.0 package validation, provenance, CSV checks, independent recalculations."""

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
COURSE = ROOT / "content/courses/radiation-detection-measurement"
CID = "radiation-detection-measurement"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}
CURRICULUM = json.loads((ROOT / "content/curriculum-map.json").read_text(encoding="utf-8"))

E_CHARGE = 1.602176634e-19
MEV_TO_J = 1.602176634e-13
LN2 = math.log(2.0)


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list) -> float:
    if family == "decay_activity":
        A0, T, t = p
        return A0 * math.exp(-LN2 * t / T)
    if family == "photon_transmission":
        I0, mu_rho, rho, x = p
        return I0 * math.exp(-mu_rho * rho * x)
    if family == "detector_efficiency":
        A, P, t, counts = p
        return counts / (A * P * t)
    if family == "solid_angle_fraction":
        R, d = p
        return 0.5 * (1.0 - d / math.sqrt(d * d + R * R))
    if family == "reaction_partition":
        Q, m_self, m_other = p
        return Q * m_other / (m_self + m_other)
    if family == "poisson_time":
        rate, rel = p
        return 1.0 / rel**2 / rate
    if family == "net_rate_sigma":
        Ng, tg, Nb, tb = p
        return math.sqrt(Ng / tg**2 + Nb / tb**2)
    if family == "net_rate_snr":
        Ng, tg, Nb, tb = p
        return (Ng / tg - Nb / tb) / math.sqrt(Ng / tg**2 + Nb / tb**2)
    if family == "deadtime_corrected":
        N, t, tau_us = p
        m = N / t
        return m / (1.0 - m * tau_us * 1e-6)
    if family == "pileup_fraction":
        m, tau_us = p
        return 1.0 - math.exp(-2.0 * m * tau_us * 1e-6)
    if family == "pulse_charge_pC":
        E_MeV, W_eV, gain = p
        return (E_MeV * 1e6 / W_eV) * E_CHARGE * gain * 1e12
    if family == "light_yield_pes":
        E, LY, factor = p
        return E * LY * factor
    if family == "scint_fwhm":
        F, N = p
        return 100.0 * 2.355 * math.sqrt(F / N)
    if family == "pmt_gain":
        delta, n = p
        return delta**n
    if family == "resolution_percent":
        E, sigma = p
        return 100.0 * 2.355 * sigma / E
    if family == "fano_fwhm":
        E, F, w_eV = p
        return 2.355 * math.sqrt(F * (w_eV / 1000.0) * E)
    if family == "escape_peak":
        E, n = p
        return E - 511.0 * n
    if family == "energy_cal":
        a, b, ch = p
        return a + b * ch
    if family == "channel_for_energy":
        a, b, E = p
        return (E - a) / b
    if family == "coincidence_corrected":
        measured, P_sum = p
        return measured / (1.0 - P_sum)
    if family == "alpha_spillover_alpha":
        Ca, Cb, e_ab, e_ba = p
        det = (1.0 - e_ab) * (1.0 - e_ba) - e_ba * e_ab
        return (Ca * (1.0 - e_ba) - e_ba * Cb) / det
    if family == "linear_quench_percent":
        eff0, k, q = p
        return 100.0 * eff0 * (1.0 - k * q)
    if family == "quench_activity":
        eff0, k, q, rate, P = p
        eff = eff0 * (1.0 - k * q)
        return rate / (eff * P)
    if family == "quench_uncertainty":
        return math.sqrt(sum(x * x for x in p[0]))
    if family == "activation_activity":
        N, sigma_b, phi, t, T = p
        return N * sigma_b * 1e-24 * phi * (1.0 - math.exp(-LN2 * t / T))
    if family == "currie_ld":
        Nb, tb, tg = p
        V = Nb * tg / tb * (1.0 + tg / tb)
        return 2.71 + 3.29 * math.sqrt(V)
    if family == "currie_mda":
        Nb, tb, tg, eff, P = p
        V = Nb * tg / tb * (1.0 + tg / tb)
        return (2.71 + 3.29 * math.sqrt(V)) / (tg * eff * P)
    if family == "fom":
        eff, bg = p
        return eff**2 / bg
    if family == "combined_rel_percent":
        return math.sqrt(sum(x * x for x in p[0]))
    if family == "buildup_transmission":
        B, mu, x = p
        return B * math.exp(-mu * x)
    if family == "decay_heat_proxy":
        A, E, mult, S = p
        return S * A * E * mult * MEV_TO_J
    raise AssertionError(f"unknown family {family}")


NUM_CASES = [
    ('radiation-detection-measurement-1:decay-activity-12y', 'decay_activity', [2500000.0, 30.0, 12.0]),
    ('radiation-detection-measurement-1:decay-activity-3d', 'decay_activity', [120000.0, 8.04, 3.0]),
    ('radiation-detection-measurement-1:solid-angle-fraction', 'solid_angle_fraction', [2.5, 10.0]),
    ('radiation-detection-measurement-1:intrinsic-peak-efficiency', 'detector_efficiency', [18500.0, 0.851, 300.0, 3200.0]),
    ('radiation-detection-measurement-2:photon-transmission-lead', 'photon_transmission', [100000.0, 0.096, 11.35, 3.0]),
    ('radiation-detection-measurement-2:photon-transmission-aluminum', 'photon_transmission', [25000.0, 0.087, 2.7, 6.0]),
    ('radiation-detection-measurement-2:photon-transmission-gold', 'photon_transmission', [40000.0, 0.063, 19.3, 0.2]),
    ('radiation-detection-measurement-2:reaction-proton-partition', 'reaction_partition', [0.764, 1.0, 3.0]),
    ('radiation-detection-measurement-3:poisson-counting-time', 'poisson_time', [12.0, 0.01]),
    ('radiation-detection-measurement-3:net-rate-sigma-equal', 'net_rate_sigma', [1200.0, 600.0, 600.0, 600.0]),
    ('radiation-detection-measurement-3:net-rate-sigma-unequal', 'net_rate_sigma', [8400.0, 300.0, 1500.0, 600.0]),
    ('radiation-detection-measurement-3:net-rate-snr', 'net_rate_snr', [1800.0, 600.0, 600.0, 600.0]),
    ('radiation-detection-measurement-4:deadtime-nonparalyzable-high', 'deadtime_corrected', [45000.0, 1.0, 20.0]),
    ('radiation-detection-measurement-4:deadtime-nonparalyzable-low', 'deadtime_corrected', [18000.0, 600.0, 15.0]),
    ('radiation-detection-measurement-4:pileup-fraction-low', 'pileup_fraction', [5000.0, 2.0]),
    ('radiation-detection-measurement-4:pileup-fraction-high', 'pileup_fraction', [20000.0, 1.5]),
    ('radiation-detection-measurement-5:pulse-charge-proportional', 'pulse_charge_pC', [0.1, 30.0, 1000.0]),
    ('radiation-detection-measurement-5:pulse-charge-xray', 'pulse_charge_pC', [0.0059, 26.0, 20000.0]),
    ('radiation-detection-measurement-5:gm-deadtime-correction', 'deadtime_corrected', [59400.0, 600.0, 100.0]),
    ('radiation-detection-measurement-5:gm-window-efficiency', 'detector_efficiency', [400000.0, 0.85, 120.0, 8600.0]),
    ('radiation-detection-measurement-6:nai-photoelectrons-662', 'light_yield_pes', [0.662, 38000.0, 0.22]),
    ('radiation-detection-measurement-6:plastic-photoelectrons-662', 'light_yield_pes', [0.662, 10000.0, 0.1]),
    ('radiation-detection-measurement-6:scint-fwhm-statistical', 'scint_fwhm', [0.1, 5534.0]),
    ('radiation-detection-measurement-6:pmt-dynode-gain', 'pmt_gain', [5.0, 10.0]),
    ('radiation-detection-measurement-7:hpege-resolution-sigma', 'resolution_percent', [1332.0, 0.65]),
    ('radiation-detection-measurement-7:fano-fwhm-hpge-1332', 'fano_fwhm', [1332.0, 0.12, 2.96]),
    ('radiation-detection-measurement-7:fano-fwhm-hpge-122', 'fano_fwhm', [122.0, 0.12, 2.96]),
    ('radiation-detection-measurement-7:escape-peak-single', 'escape_peak', [1770.2, 1.0]),
    ('radiation-detection-measurement-8:mca-energy-linear', 'energy_cal', [-281.5, 0.788, 1024.0]),
    ('radiation-detection-measurement-8:mca-energy-second', 'energy_cal', [12.0, 1.95, 700.0]),
    ('radiation-detection-measurement-8:mca-channel-for-energy', 'channel_for_energy', [-281.5, 0.788, 662.0]),
    ('radiation-detection-measurement-8:pileup-shaping-1us', 'pileup_fraction', [10000.0, 1.0]),
    ('radiation-detection-measurement-9:photopeak-resolution', 'resolution_percent', [1332.0, 0.88]),
    ('radiation-detection-measurement-9:double-escape-peak', 'escape_peak', [1173.2, 2.0]),
    ('radiation-detection-measurement-9:coincidence-summing-corrected', 'coincidence_corrected', [5000.0, 0.12]),
    ('radiation-detection-measurement-9:photopeak-efficiency-cobalt', 'detector_efficiency', [37000.0, 0.999, 300.0, 6875.0]),
    ('radiation-detection-measurement-10:alpha-window-spillover-1', 'alpha_spillover_alpha', [1050.0, 620.0, 0.08, 0.015]),
    ('radiation-detection-measurement-10:alpha-window-spillover-2', 'alpha_spillover_alpha', [2400.0, 1500.0, 0.1, 0.02]),
    ('radiation-detection-measurement-10:quench-linear-2', 'linear_quench_percent', [0.42, 0.0085, 30.0]),
    ('radiation-detection-measurement-11:foil-activation-saturated', 'activation_activity', [2e+22, 98.7, 100000000000.0, 24.0, 12.0]),
    ('radiation-detection-measurement-11:foil-activation-short', 'activation_activity', [1e+22, 200.0, 1000000000000.0, 12.0, 24.0]),
    ('radiation-detection-measurement-11:li6-alpha-partition', 'reaction_partition', [4.78, 4.0, 3.0]),
    ('radiation-detection-measurement-11:b10-alpha-partition', 'reaction_partition', [2.79, 4.0, 7.0]),
    ('radiation-detection-measurement-12:currie-mda-equal-time', 'currie_mda', [600.0, 600.0, 600.0, 0.25, 0.85]),
    ('radiation-detection-measurement-12:currie-mda-long-count', 'currie_mda', [300.0, 600.0, 1200.0, 0.3, 0.9]),
    ('radiation-detection-measurement-12:currie-ld-counts', 'currie_ld', [500.0, 600.0, 900.0]),
    ('radiation-detection-measurement-12:background-snr', 'net_rate_snr', [2400.0, 600.0, 1500.0, 600.0]),
    ('radiation-detection-measurement-13:lab-currie-mda', 'currie_mda', [1500.0, 600.0, 1200.0, 0.3, 0.5]),
    ('radiation-detection-measurement-13:lab-deadtime-corrected', 'deadtime_corrected', [3600.0, 600.0, 35.0]),
    ('radiation-detection-measurement-14:detector-fom', 'fom', [0.28, 1.6]),
    ('radiation-detection-measurement-14:uncertainty-budget', 'combined_rel_percent', [[1.2, 2.0, 0.6, 0.8]]),
    ('radiation-detection-measurement-15:capstone-peak-efficiency', 'detector_efficiency', [50000.0, 0.85, 600.0, 2800.0]),
    ('radiation-detection-measurement-15:capstone-deadtime-rate', 'deadtime_corrected', [1500.0, 600.0, 20.0]),
    ('radiation-detection-measurement-16:synthesis-buildup-transmission', 'buildup_transmission', [1.15, 0.196, 8.0]),
    ('radiation-detection-measurement-16:synthesis-heat-proxy', 'decay_heat_proxy', [7.059, 1.332, 1.0, 1000000000000.0]),
    ('radiation-detection-measurement-17:case-model-d1-transmission', 'photon_transmission', [1.0, 0.2, 1.0, 2.0]),
    ('radiation-detection-measurement-17:case-resolution-comparison', 'resolution_percent', [662.0, 4.0]),
]
VARIANT_CASES = [
    ('radiation-detection-measurement-1:decay-activity-12y', 'q-02', 'decay_activity', [1800000.0, 30.0, 8.0]),
    ('radiation-detection-measurement-2:photon-transmission-lead', 'q-02', 'photon_transmission', [100000.0, 0.096, 11.35, 2.0]),
    ('radiation-detection-measurement-3:poisson-counting-time', 'q-02', 'poisson_time', [25.0, 0.005]),
    ('radiation-detection-measurement-4:deadtime-nonparalyzable-high', 'q-02', 'deadtime_corrected', [27000.0, 1.0, 20.0]),
    ('radiation-detection-measurement-5:pulse-charge-proportional', 'q-02', 'pulse_charge_pC', [0.2, 30.0, 1000.0]),
    ('radiation-detection-measurement-6:nai-photoelectrons-662', 'q-02', 'light_yield_pes', [1.332, 38000.0, 0.22]),
    ('radiation-detection-measurement-7:hpege-resolution-sigma', 'q-02', 'resolution_percent', [662.0, 0.8]),
    ('radiation-detection-measurement-7:escape-peak-single', 'q-02', 'escape_peak', [1173.2, 1.0]),
    ('radiation-detection-measurement-8:mca-energy-linear', 'q-02', 'energy_cal', [-100.0, 0.85, 900.0]),
    ('radiation-detection-measurement-10:alpha-window-spillover-1', 'q-02', 'alpha_spillover_alpha', [900.0, 500.0, 0.06, 0.01]),
    ('radiation-detection-measurement-11:foil-activation-saturated', 'q-02', 'activation_activity', [1.5e+22, 50.0, 20000000000.0, 12.0, 24.0]),
    ('radiation-detection-measurement-12:currie-mda-equal-time', 'q-02', 'currie_mda', [1200.0, 600.0, 600.0, 0.25, 0.85]),
    ('radiation-detection-measurement-13:lab-currie-mda', 'q-02', 'currie_mda', [900.0, 600.0, 900.0, 0.25, 0.8]),
    ('radiation-detection-measurement-14:detector-fom', 'q-02', 'fom', [0.35, 2.4]),
    ('radiation-detection-measurement-15:capstone-peak-efficiency', 'q-02', 'detector_efficiency', [40000.0, 0.8, 900.0, 4200.0]),
    ('radiation-detection-measurement-16:synthesis-buildup-transmission', 'q-02', 'buildup_transmission', [1.08, 0.24, 5.0]),
    ('radiation-detection-measurement-17:case-model-d1-transmission', 'q-02', 'photon_transmission', [1.0, 0.24, 1.0, 3.0]),
]
DI_CASES = [
    ('radiation-detection-measurement-1:source-chain-trace', 'activity_after', 'decay_activity', [400000.0, 13.0, 26.0]),
    ('radiation-detection-measurement-2:attenuation-mechanism', 'transmitted', 'photon_transmission', [20000.0, 0.087, 2.7, 3.0]),
    ('radiation-detection-measurement-3:background-variance', 'sigma_r', 'net_rate_sigma', [900.0, 300.0, 300.0, 300.0]),
    ('radiation-detection-measurement-4:deadtime-model-choice', 'true_rate', 'deadtime_corrected', [18000.0, 600.0, 50.0]),
    ('radiation-detection-measurement-5:gas-charge-window', 'charge_pc', 'pulse_charge_pC', [0.662, 30.0, 10000.0]),
    ('radiation-detection-measurement-6:scint-readout', 'n_pe', 'light_yield_pes', [0.662, 38000.0, 0.15]),
    ('radiation-detection-measurement-7:germanium-fano', 'fwhm_kev', 'fano_fwhm', [662.0, 0.12, 2.96]),
    ('radiation-detection-measurement-8:mca-live-time', 'energy_at_1500', 'energy_cal', [-281.5, 0.788, 1500.0]),
    ('radiation-detection-measurement-9:escape-summing', 'escape_energy', 'escape_peak', [1332.5, 1.0]),
    ('radiation-detection-measurement-10:window-quench-trace', 'true_alpha', 'alpha_spillover_alpha', [800.0, 400.0, 0.05, 0.02]),
    ('radiation-detection-measurement-10:quench-linear-1', 'efficiency_percent', 'linear_quench_percent', [0.55, 0.012, 25.0]),
    ('radiation-detection-measurement-10:quench-linear-1', 'activity_bq', 'quench_activity', [0.55, 0.012, 25.0, 12.0, 0.85]),
    ('radiation-detection-measurement-10:quench-linear-1', 'activity_relative_uncertainty_percent', 'quench_uncertainty', [[1.5, 2.0, 0.5]]),
    ('radiation-detection-measurement-11:foil-and-reaction', 'foil_activity', 'activation_activity', [1e+22, 5330.0, 10000000000.0, 24.0, 24.0]),
    ('radiation-detection-measurement-12:currie-decision', 'ld', 'currie_ld', [800.0, 600.0, 900.0]),
    ('radiation-detection-measurement-13:lab-reconciliation', 'mda', 'currie_mda', [600.0, 600.0, 600.0, 0.25, 0.85]),
    ('radiation-detection-measurement-14:budget-dominant-term', 'combined', 'combined_rel_percent', [[2.5, 1.0, 0.5]]),
    ('radiation-detection-measurement-15:capstone-transmission-check', 'broad_transmission', 'buildup_transmission', [1.2, 0.196, 6.0]),
    ('radiation-detection-measurement-16:synthesis-identifiability-trace', 'heat_proxy', 'decay_heat_proxy', [5.0, 0.662, 1.0, 1000000000000.0]),
    ('radiation-detection-measurement-17:case-second-thickness', 't_d2_2cm', 'photon_transmission', [1.127, 0.22, 1.0, 2.0]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert assessments
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_package_structure_provenance_sources_and_curriculum():
    assert MANIFEST["id"] == CID
    assert MANIFEST["version"] == "0.4.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert {"nuclear-engineering", "statistics"} <= set(MANIFEST["prerequisites"]["course_ids"])
    assert {"instrumentation-and-sensors", "differential-equations", "analytical-chemistry"} <= set(
        MANIFEST["prerequisites"]["recommended_course_ids"]
    )
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert sum(len(m["lessons"]) for m in MANIFEST["modules"]) == 17
    assert len(MANIFEST["lesson_objectives"]) == 51

    lesson_ids = set()
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= {o["id"] for o in MANIFEST["lesson_objectives"]}
        reading = COURSE / lesson["reading"]
        assert reading.is_file()
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1000
        suffix = lesson["id"].rsplit("-", 1)[-1]
        if suffix.isdigit() and 1 <= int(suffix) <= 12:
            assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
            assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") % 2 == 0
        assert module["source_ids"]
        assert set(module["source_ids"]) <= set(REGISTRY)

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
        "numeric": 57,
        "symbolic": 2,
        "graph": 2,
        "single_choice": 17,
        "multiple_select": 17,
        "data_interpretation": 18,
        "structured": 5,
    }
    variants = [(q["id"], v["id"]) for q in BANK.values() for v in q.get("randomization", {}).get("variants", [])]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        assert set(q["objective_ids"]) <= {
            o["id"] for o in MANIFEST["lesson_objectives"]
        } | {o["id"] for o in MANIFEST["outcomes"]}

    assessment_ids = {a["id"] for a in MANIFEST["assessments"]}
    assert len(assessment_ids) == 19
    types = [a["type"] for a in MANIFEST["assessments"]]
    assert types.count("practice") == 15
    assert types.count("data-analysis") == 2
    assert types.count("project") == 1
    assert types.count("case") == 1
    for assessment in MANIFEST["assessments"]:
        path = COURSE / assessment["path"]
        assert path.is_file(), assessment["path"]
        if assessment["type"] not in {"project", "case"}:
            assert set(assessment["question_ids"]) <= set(BANK)
        assert set(assessment["objective_ids"]) <= {
            o["id"] for o in MANIFEST["lesson_objectives"]
        } | {o["id"] for o in MANIFEST["outcomes"]}
    assert not list((COURSE / "assessment-specs").glob("*-candidate.json"))

    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
    assert len(CASES) == 6
    case_ids = {c["id"] for c in CASES}
    assert {f"radiation-detection-measurement:project-m{i}-{suffix}" for i, suffix in [
        (1, "pipeline"), (2, "rehearsal"), (3, "candidates"), (4, "sensitivity"), (5, "scope")
    ]} | {"radiation-detection-measurement:case"} == case_ids
    project = next(c for c in CASES if c["id"].endswith("case"))
    assert project["mode"] == "self-assessment"

    rdm_ids = {
        "rdm-mit-ocw-22-09", "rdm-mit-ocw-22-s902-syllabus", "rdm-mit-ocw-22-106-syllabus",
        "rdm-mit-ocw-22-01-spring-2024-syllabus", "rdm-usna-er463-syllabus", "rdm-purdue-nucl-205",
        "rdm-nist-xcom", "rdm-bnl-nudat3", "rdm-openstax-uphy3-ch10",
    }
    assert rdm_ids <= set(REGISTRY)
    for source_id in sorted({sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}):
        src = REGISTRY[source_id]
        assert source_id in rdm_ids
        assert src["permissions"] == {
            "linking": True, "quotation": False, "adaptation": False, "redistribution": False,
        }
        assert src["imported_assets"] == [] and src["checksum"] is None
        assert CID in src["mapped_courses"]

    track = next(t for t in CURRICULUM["degree_tracks"] if t["id"] == "track-lab-facilities-energy-nuclear-materials")
    assert CID in track["advanced_or_queued_course_ids"]
    project_entry = next(
        p for p in track["hands_on_projects"]
        if p["id"] == "nuclear-ex-core-detector-shield-decay-heat-integration"
    )
    assert set(project_entry["course_ids"]) == {
        "nuclear-engineering", "nuclear-thermal-hydraulics-materials", CID,
        "nuclear-systems-integration-capstone",
    }
    assert {"rdm-mit-ocw-22-09", "rdm-nist-xcom", "rdm-bnl-nudat3"} == set(project_entry["source_ids"])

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
    for term in ("unreviewed", "formative-only", "no university", "licensing", "waste classification"):
        assert term in scope_text
    forbidden = re.compile(
        r"\b(?:human dosing|clinical trial|fda approval|license condition|safe operating procedure)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".json", ".csv", ".md"}:
            text = path.read_text(encoding="utf-8")
            assert not forbidden.search(text), path


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + spec["tolerance"] * 3.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_numeric_fields_recompute_and_grade(qid: str, fid: str, family: str, params: list):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, fid)
    lookup = {(c[0], c[1]): c for c in DI_CASES}
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = f"{calc(lookup[(qid, other['id'])][2], lookup[(qid, other['id'])][3]):.12g}"
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid


def test_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(item, AttemptRequest(response=(ans + 1) % len(item["options"]))).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid


def eval_candidate(row: dict[str, str]) -> dict[str, float | None]:
    tg = float(row["gross_time_s"])
    tb = float(row["background_time_s"])
    ng = float(row["gross_counts"])
    nb = float(row["background_counts"])
    tau = float(row["dead_time_us"]) * 1e-6
    eff = float(row["efficiency"])
    pg = float(row["emission_probability"])
    mu = float(row["mu_per_cm"])
    x = float(row["shield_thickness_cm"])
    buildup = float(row["buildup_factor"])
    scale = float(row["station_scale_S"])
    m_g = ng / tg
    m_b = nb / tb
    if m_g * tau >= 1.0 or m_b * tau >= 1.0:
        raise AssertionError("invalid dead-time product")
    r_g = m_g / (1.0 - m_g * tau)
    r_b = m_b / (1.0 - m_b * tau)
    r = m_g - m_b
    net = r_g - r_b
    activity = net / (eff * pg) if net > 0 else None
    mu_b = r_b * tg
    V = mu_b * (1.0 + tg / tb)
    ld = 2.71 + 3.29 * math.sqrt(V)
    mda = ld / (tg * eff * pg)
    transmission = buildup * math.exp(-mu * x)
    heat = (
        scale * activity * float(row["gamma_energy_keV"]) / 1e3 * float(row["gamma_multiplicity"]) * MEV_TO_J
        if activity is not None else None
    )
    return {
        "r": r, "net": net, "activity": activity, "transmission": transmission,
        "ld": ld, "mda": mda, "heat": heat,
    }


def failed_screens(m: dict[str, float | None]) -> set[str]:
    failed = set()
    if m["net"] is None or m["net"] < 0.50:
        failed.add("rate")
    if m["activity"] is None or m["activity"] > 8.0:
        failed.add("activity")
    if m["transmission"] is None or m["transmission"] > 0.25:
        failed.add("transmission")
    if m["mda"] is None or m["mda"] > 3.0:
        failed.add("mda")
    if m["heat"] is None or m["heat"] > 4.0:
        failed.add("heat")
    if m["net"] is not None and m["net"] < 0:
        failed.add("negative-net")
    return failed


def test_lab_csv_files_preserve_missing_and_invalid_rows():
    counting = {r["record_id"]: r for r in load_csv("labs/gamma-counting-spectroscopy-synthetic.csv")}
    assert len(counting) == 6
    assert all(r["data_status"] == "synthetic-original" for r in counting.values())
    assert counting["L4"]["dead_time_us"] == "" and counting["L4"]["shield_thickness_cm"] == ""
    mg = float(counting["L5"]["gross_counts"]) / float(counting["L5"]["gross_time_s"])
    tau = float(counting["L5"]["dead_time_us"]) * 1e-6
    assert mg * tau > 1.0
    l6 = counting["L6"]
    tg6 = float(l6["gross_time_s"])
    tb6 = float(l6["background_time_s"])
    tau6 = float(l6["dead_time_us"]) * 1e-6
    mg6 = float(l6["gross_counts"]) / tg6
    mb6 = float(l6["background_counts"]) / tb6
    assert mg6 * tau6 < 1.0 and mb6 * tau6 < 1.0
    rg6 = mg6 / (1.0 - mg6 * tau6)
    rb6 = mb6 / (1.0 - mb6 * tau6)
    net6 = rg6 - rb6
    mu_b6 = rb6 * tg6
    V6 = mu_b6 * (1.0 + tg6 / tb6)
    mda6 = (2.71 + 3.29 * math.sqrt(V6)) / (
        tg6 * float(l6["efficiency"]) * float(l6["emission_probability"])
    )
    activity6 = net6 / (float(l6["efficiency"]) * float(l6["emission_probability"]))
    assert net6 > mg6 - mb6
    assert net6 == pytest.approx(0.1666881965, abs=1e-9)
    assert activity6 == pytest.approx(1.1112546435, abs=1e-8)
    assert mda6 == pytest.approx(1.7490919954, abs=1e-8)
    assert activity6 < mda6

    channels = load_csv("labs/gamma-spectroscopy-channels-synthetic.csv")
    assert len(channels) == 131
    assert [int(r["channel"]) for r in channels] == list(range(400, 1701, 10))
    missing = {int(r["channel"]) for r in channels if r["counts"] == ""}
    assert missing == {700, 710}
    peak = next(r for r in channels if r["channel"] == "1600")
    assert peak["known_energy_keV"] == "1332" and float(peak["counts"]) > 300
    low_peak = next(r for r in channels if r["channel"] == "510")
    assert low_peak["known_energy_keV"] == "122" and float(low_peak["counts"]) > 40
    unknown = next(r for r in channels if r["channel"] == "1140")
    assert float(unknown["counts"]) > 1000
    slope = (1332.0 - 122.0) / (1600.0 - 510.0)
    intercept = 122.0 - slope * 510.0
    assert slope * 1140.0 + intercept == pytest.approx(821.3578, abs=1e-3)

    shield = load_csv("labs/shield-transmission-synthetic.csv")
    assert len(shield) == 5
    for row in shield:
        expected = float(row["buildup_factor"]) * math.exp(
            -float(row["mu_per_cm"]) * float(row["thickness_cm"])
        )
        assert float(row["transmission"]) == pytest.approx(expected, abs=5e-5)


def test_capstone_rehearsal_and_candidate_screens():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_DET_1", "R_DET_2"}
    m1 = eval_candidate(rehearsal["R_DET_1"])
    assert m1["net"] == pytest.approx(1.500105, abs=1e-5)
    assert m1["activity"] == pytest.approx(7.0594, abs=1e-3)
    assert m1["transmission"] == pytest.approx(0.23973, abs=1e-4)
    assert m1["ld"] == pytest.approx(116.679, abs=1e-2)
    assert m1["mda"] == pytest.approx(0.91513, abs=1e-4)
    assert m1["heat"] == pytest.approx(1.50653, abs=1e-4)
    assert failed_screens(m1) == set()

    m2 = eval_candidate(rehearsal["R_DET_2"])
    assert m2["activity"] == pytest.approx(4.16838, abs=1e-3)
    assert m2["transmission"] == pytest.approx(0.74327, abs=1e-4)
    assert m2["mda"] == pytest.approx(8.78370, abs=1e-4)
    assert m2["heat"] == pytest.approx(0.88957, abs=1e-4)
    assert failed_screens(m2) == {"rate", "transmission", "mda"}

    candidates = {r["candidate_id"]: r for r in load_csv("assessment-specs/detector-audit-candidates.csv")}
    assert set(candidates) == {"P_DET_1", "P_DET_2", "P_DET_3", "P_DET_4"}
    expected = {
        "P_DET_1": (9.4125, 0.37021, 0.91513, 2.0087, {"activity", "transmission"}),
        "P_DET_2": (2.4692, 0.14086, 0.65894, 0.26183, set()),
        "P_DET_3": (73.455, 0.42976, 1.6527, 7.7909, {"activity", "transmission", "heat"}),
    }
    for cid, (activity, transmission, mda, heat, failed) in expected.items():
        m = eval_candidate(candidates[cid])
        assert m["activity"] == pytest.approx(activity, abs=1e-3)
        assert m["transmission"] == pytest.approx(transmission, abs=1e-4)
        assert m["mda"] == pytest.approx(mda, abs=1e-4)
        assert m["heat"] == pytest.approx(heat, abs=1e-4)
        assert failed_screens(m) == failed, cid
    m4 = eval_candidate(candidates["P_DET_4"])
    assert m4["activity"] is None and m4["heat"] is None
    assert {"negative-net", "rate"} <= failed_screens(m4)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for number in ("1.500105", "7.05932", "0.2397", "0.91513", "1.5065", "4.16838", "0.7433", "8.7837"):
        assert number in worked


def test_rdm_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-3:symbolic-net-rate-variance",
            "(R_g * t_b + R_b * t_g) / (t_g * t_b)",
            "R_g / t_g - R_b / t_b",
        ),
        (
            f"{CID}-4:symbolic-nonparalyzable-true-rate",
            "1 / (1 / m - tau)",
            "m / (1 + m * tau)",
        ),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        f"{CID}-4:graph-nonparalyzable-saturation",
        f"{CID}-8:graph-mca-energy-calibration",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            assert p["y"] == pytest.approx(sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"]))
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        bad = {**{f"{p['id']}_x": str(p["x"] + 100) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 100) for p in pts}}
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid
