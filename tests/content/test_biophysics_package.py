"""Biophysics 0.4.0 package validation, link-only provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/biophysics"
CID = "biophysics"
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
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}

KBT_298 = 4.114  # pN*nm
KB_SI = 1.38065e-23
NA_AVOGADRO = 6.02214076e23
E_CHARGE = 1.602176634e-19
RT_F_MV = 25.693


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def debye_nm(ionic_strength_m: float) -> float:
    return 0.304 / math.sqrt(ionic_strength_m)


def wlc_force_pn(lp_nm: float, l_nm: float, x_nm: float) -> float:
    u = x_nm / l_nm
    return (KBT_298 / lp_nm) * (1.0 / (4.0 * (1.0 - u) ** 2) - 0.25 + u)


def bell_tau_s(k0: float, x_dag_nm: float, force_pn: float) -> float:
    k_off = k0 * math.exp((force_pn * x_dag_nm) / KBT_298)
    return 1.0 / k_off


def fret_efficiency(r0_nm: float, r_nm: float) -> float:
    return 1.0 / (1.0 + (r_nm / r0_nm) ** 6)


def rd_lambda_um(d_um2_s: float, k_per_s: float) -> float:
    return math.sqrt(d_um2_s / k_per_s)


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/single-molecule-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/biophysics-assay-rehearsal.csv")}

    sm02_keq = float(traces["SM02"]["kbt_pn_nm"]) / float(traces["SM02"]["trap_var_nm2"])
    sm06_e = float(traces["SM06"]["acceptor_photons"]) / (
        float(traces["SM06"]["donor_photons"]) + float(traces["SM06"]["acceptor_photons"])
    )
    sm06_r = float(traces["SM06"]["r0_nm"]) * ((1.0 - sm06_e) / sm06_e) ** (1.0 / 6.0)

    r_alpha = rehearsal["R_ALPHA"]
    r_beta = rehearsal["R_BETA"]

    i_mix = 0.5 * (0.080 * 1 + 0.080 * 1 + 0.020 * 4 + 0.040 * 1)
    r_donnan = (90.0 / (2.0 * 100.0)) + math.sqrt((90.0 / (2.0 * 100.0)) ** 2 + 1.0)
    l_lp = 200.0 / 50.0
    kp_rms = math.sqrt(2.0 * 50.0 * 200.0 * (1.0 - (1.0 / l_lp) * (1.0 - math.exp(-l_lp))))

    ghk_num = 1.0 * 4.0 + 0.05 * 140.0 + 0.40 * 12.0
    ghk_den = 1.0 * 150.0 + 0.05 * 12.0 + 0.40 * 120.0

    kd_pair = 4.0 * math.pi * 150.0e-12 * 4.50e-9 * (1000.0 * NA_AVOGADRO)
    keff_pair_giga = (1.0 / (1.0 / kd_pair + 1.0 / 2.00e9)) / 1e9
    grahame_pref_mc = (2.0 * 8.85419e-12 * 78.4 * 0.025693 / 0.9614e-9) * 1e3

    return {
        "biophysics-1:folded-fraction": (1.0 / (1.0 + math.exp(-5.00 / (8.31446e-3 * 300.0))), ""),
        "biophysics-1:melting-temp": (144.0 / 0.450, "K"),
        "biophysics-1:deep-deriv-calc": (
            150.0 * (1.0 - 300.0 / 340.0)
            + 5.00 * ((300.0 - 340.0) - 300.0 * math.log(300.0 / 340.0)),
            "",
        ),
        "biophysics-2:diff-time-3d": ((12.0**2) / (6.0 * 40.0), "s"),
        "biophysics-2:stokes-einstein-d": (
            (KB_SI * 298.0 / (6.0 * math.pi * 1.00e-3 * 4.00e-9)) * 1e12,
            "",
        ),
        "biophysics-2:deep-deriv-calc": (keff_pair_giga, ""),
        "biophysics-3:wlc-force": (wlc_force_pn(40.0, 200.0, 150.0), ""),
        "biophysics-3:kratky-porod-rms": (kp_rms, "nm"),
        "biophysics-3:deep-deriv-calc": (KBT_298 / (4.0 * 45.0 * (1.0 - 0.920) ** 2), ""),
        "biophysics-4:debye-length-mix": (debye_nm(i_mix), "nm"),
        "biophysics-4:donnan-ratio": (r_donnan, ""),
        "biophysics-4:deep-deriv-calc": (grahame_pref_mc * math.sinh(1.500), ""),
        "biophysics-5:packing-parameter": (0.420 / (0.850 * 1.60), ""),
        "biophysics-5:tether-radius": (math.sqrt(90.0 / (2.0 * 0.050)), "nm"),
        "biophysics-5:deep-deriv-calc": (24.0 * 25.0 / (2.0 * math.pi), ""),
        "biophysics-6:nernst-calcium": ((RT_F_MV / 2.0) * math.log(2.00 / 2.00e-4), "mV"),
        "biophysics-6:ghk-potential": (RT_F_MV * math.log(ghk_num / ghk_den), ""),
        "biophysics-6:deep-deriv-calc": (
            2.00e-6
            * 96485.0
            * (-2.000)
            * (150.0 - 5.00 * math.exp(2.000))
            / (1.0 - math.exp(2.000)),
            "",
        ),
        "biophysics-7:mean-open-time": ((1.0 / 250.0) * 1e3, "ms"),
        "biophysics-7:binomial-std": (2.00 * math.sqrt(500.0 * 0.400 * 0.600), ""),
        "biophysics-7:deep-deriv-calc": (
            (1.0 / (200.0 * math.exp(1.0) + 200.0 * math.exp(-1.0))) * 1e3,
            "ms",
        ),
        "biophysics-8:bell-koff": (0.050 * math.exp(10.0 * 0.60 / KBT_298), ""),
        "biophysics-8:motor-stall": ((KBT_298 / 8.00) * math.log(2.00e4), ""),
        "biophysics-8:deep-deriv-calc": (
            (KBT_298 / 0.500) * math.log((80.0 * 0.500) / (0.0250 * KBT_298)),
            "",
        ),
        "biophysics-9:peclet-number": (0.80 * 150.0 / 24.0, ""),
        "biophysics-9:morphogen-lambda": (rd_lambda_um(36.0, 0.090), "μm"),
        "biophysics-9:deep-deriv-calc": (
            2.0 * 25.0 / (math.sqrt(1.50**2 + 4.0 * 25.0 * 0.100) - 1.50),
            "μm",
        ),
        "biophysics-10:abbe-limit": (488.0 / (2.0 * 1.22), "nm"),
        "biophysics-10:fret-distance": (5.40 * ((1.0 - 0.200) / 0.200) ** (1.0 / 6.0), ""),
        "biophysics-10:deep-deriv-calc": (
            5.60
            * ((4.00 / (2.0 / 3.0)) ** (1.0 / 6.0))
            * (((1.0 - 0.750) / 0.750) ** (1.0 / 6.0)),
            "nm",
        ),
        "biophysics-11:trap-equipartition": (KBT_298 / 64.0, ""),
        "biophysics-11:fcs-diffusivity": ((0.300**2) / (4.0 * 0.450e-3), ""),
        "biophysics-11:deep-deriv-calc": (
            KBT_298 / (math.pi**2 * 8.388e-6 * (1200.0**2 + 1600.0**2)),
            "",
        ),
        "biophysics-12:sm02-kequip": (sm02_keq, ""),
        "biophysics-12:sm06-fret-r": (sm06_r, "nm"),
        "biophysics-13:cycle-affinity": (KBT_298 * math.log((80 * 150 * 100) / (8 * 5 * 1)), ""),
        "biophysics-13:tur-cv-min": (math.sqrt(2.0 / 400.0), ""),
        "biophysics-13:deep-deriv-calc": (2.0 / (0.0500**2 * 2.00), ""),
        "biophysics-project-guide:rehearsal-debye": (debye_nm(float(r_alpha["ionic_strength_m"])), "nm"),
        "biophysics-project-guide:rehearsal-wlc": (
            wlc_force_pn(
                float(r_beta["persistence_length_nm"]),
                float(r_beta["contour_length_nm"]),
                float(r_beta["extension_nm"]),
            ),
            "",
        ),
        "biophysics-14:trap-relax-ms": ((8.388e-6 / 0.100) * 1e3, "ms"),
        "biophysics-14:coupled-ftilde": (2.50 * 45.0 / KBT_298, ""),
        "biophysics-15:discrim-radius": (math.sqrt(50.0 / (2.0 * 0.040)), "nm"),
        "biophysics-15:discrim-ratio": (
            math.sqrt(200.0 / (2.0 * 0.010)) / math.sqrt(50.0 / (2.0 * 0.040)),
            "",
        ),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/single-molecule-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/biophysics-assay-rehearsal.csv")}
    sm04, sm03 = traces["SM04"], traces["SM03"]
    sm04_gamma = 6.0 * math.pi * (float(sm04["viscosity_mpa_s"]) * 1e-9) * float(sm04["bead_radius_nm"])
    sm04_kpsd = 2.0 * math.pi * sm04_gamma * float(sm04["corner_freq_hz"])

    ra, rb = rehearsal["R_ALPHA"], rehearsal["R_BETA"]
    r_donnan = (90.0 / 200.0) + math.sqrt((90.0 / 200.0) ** 2 + 1.0)
    k_in = 100.0 * r_donnan
    a_in = 100.0 / r_donnan

    return {
        "biophysics-1:vant-hoff-table": {
            "dg": 108.0 - 310.0 * 0.320,
            "keq": math.exp(-(108.0 - 310.0 * 0.320) / (8.31446e-3 * 310.0)),
            "interp": "0",
        },
        "biophysics-2:reynolds-smoluchowski": {
            "reynolds": 1000.0 * 20e-6 * 1.0e-6 / 1.00e-3,
            "kon": 4.0 * math.pi * 1.20e-10 * 5.00e-9 * (NA_AVOGADRO * 1000.0),
            "regime": "0",
        },
        "biophysics-3:wlc-parameters": {
            "kappa": KBT_298 * 60.0,
            "kuhn": 2.0 * 60.0,
            "ftilde": 1.50 * 60.0 / KBT_298,
            "temp_effect": "0",
        },
        "biophysics-4:donnan-partition": {
            "k_in": k_in,
            "a_in": a_in,
            "dphi": -RT_F_MV * math.log(r_donnan),
            "osmotic": "0",
        },
        "biophysics-5:helfrich-tether": {
            "ft": 2.0 * math.pi * math.sqrt(2.0 * 90.0 * 0.050),
            "esphere": 4.0 * math.pi * (2.0 * 90.0 + (-50.0)),
            "degen": "0",
        },
        "biophysics-6:channel-flux-pnp": {
            "current": 30.0 * (-80.0 - (-20.0)) * 1e-3,
            "ions_s": (1.8e-12) / E_CHARGE,
            "vnorm": 80.0 / RT_F_MV,
            "pnp": "0",
        },
        "biophysics-7:cable-capacitance": {
            "taum": 2.00 * 0.010 * 1e3,
            "lam_m": math.sqrt((2.00 * 2.00e-6) / (2.0 * 1.00)) * 1e3,
            "ions": (0.010 * 0.080 / E_CHARGE) * 1e-12,
            "conc": "0",
        },
        "biophysics-8:bell-motor-analysis": {
            "fb": KBT_298 / 0.50,
            "fhalf": (KBT_298 / 0.50) * math.log(2.0),
            "eta": 6.0 * 8.0 / 90.0,
            "catch": "0",
        },
        "biophysics-9:rd-gradient-table": {
            "daii": 0.090 * (100.0**2) / 36.0,
            "thiele": math.sqrt(0.090 * (100.0**2) / 36.0),
            "cx": 50.0 * math.exp(-60.0 / rd_lambda_um(36.0, 0.090)),
            "flux_scale": "0",
        },
        "biophysics-10:optics-snr-bl": {
            "snr": 1600.0 / math.sqrt(1600.0 + 360.0 + 40.0),
            "abs": 25000.0 * 20.0e-6 * 1.00,
            "trans": 10.0 ** (-25000.0 * 20.0e-6 * 1.00),
            "loc_vs_res": "0",
        },
        "biophysics-11:trap-msd-fcs-table": {
            "alpha": math.log(2.50 / 0.50) / math.log(1.00 / 0.10),
            "nfcs": 1.0 / 0.125,
            "kpsd": 2.0 * math.pi * 8.388e-6 * 1218.0,
            "mismatch": "0",
        },
        "biophysics-12:lab-reconciliation": {
            "sm04_keq": float(sm04["kbt_pn_nm"]) / float(sm04["trap_var_nm2"]),
            "sm04_kpsd": sm04_kpsd,
            "sm03_tau": bell_tau_s(
                float(sm03["k0_per_s"]), float(sm03["x_dagger_nm"]), float(sm03["applied_force_pn"])
            ),
            "sm04_diag": "0",
        },
        "biophysics-13:ness-fdt-table": {
            "diss_kbt": 12.0 * math.log(5000.0),
            "diss_power": 12.0 * KBT_298 * math.log(5000.0),
            "teff_ratio": 620.0 / 298.0,
            "fdt_meaning": "0",
        },
        "biophysics-project-guide:rehearsal-full-reconcile": {
            "alpha_tau": bell_tau_s(
                float(ra["k0_per_s"]), float(ra["x_dagger_nm"]), float(ra["applied_force_pn"])
            ),
            "beta_tau": bell_tau_s(
                float(rb["k0_per_s"]), float(rb["x_dagger_nm"]), float(rb["applied_force_pn"])
            ),
            "alpha_e": fret_efficiency(float(ra["r0_nm"]), float(ra["dye_distance_nm"])),
            "beta_rd": rd_lambda_um(float(rb["diffusivity_um2_s"]), float(rb["decay_rate_per_s"])),
            "decision": "0",
        },
        "biophysics-14:multiscale-ratios": {
            "a_lam": 250.0 / 0.760,
            "tau_b": bell_tau_s(0.040, 0.40, 12.0),
            "timescale_ratio": bell_tau_s(0.040, 0.40, 12.0) / 0.08388e-3,
            "salt_coupling": "0",
        },
        "biophysics-15:model-identifiability": {
            "ft_common": 2.0 * math.pi * math.sqrt(2.0 * 50.0 * 0.040),
            "rt_b_val": math.sqrt(200.0 / (2.0 * 0.010)),
            "ident": "0",
        },
    }


def test_biophysics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == ("biophysics", "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert len(MANIFEST["modules"]) == 16 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 48
    assert len(BANK) == 114 and len(CARDS) == 76 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    expected_sources = {
        "mit-ocw-20-430j-fall-2015-calendar",
        "mit-ocw-20-430j-fall-2015-syllabus",
        "mit-ocw-20-416j-fall-2014-syllabus",
        "mit-ocw-8-044-spring-2013-syllabus",
        "mit-ocw-5-60-spring-2008-syllabus",
        "openstax-uphy2-first-law-thermo",
        "openstax-uphy3-interference",
    }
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
        ("question-bank.schema.json", {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())}),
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
    for term in ("clinical", "fda/ema", "dosing", "unreviewed", "formative-only"):
        assert term in scope_text


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_biophysics_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if raw.get("randomization") is not None else raw
    spec = item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0, unit)
    assert not grade(item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_biophysics_data_interpretation_items_recompute_and_grade(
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


def test_biophysics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/single-molecule-traces.csv")
    assert len(traces) == 6
    sm05 = next(r for r in traces if r["record_id"] == "SM05")
    assert sm05["donor_photons"] == "" and sm05["acceptor_photons"] == ""
    assert sm05["evidence_status"] == "fret-channel-unrecorded"

    for r in load_csv("assignments/biophysics-assay-rehearsal.csv"):
        passes = (
            debye_nm(float(r["ionic_strength_m"])) <= 1.00
            and wlc_force_pn(float(r["persistence_length_nm"]), float(r["contour_length_nm"]), float(r["extension_nm"])) <= 1.50
            and bell_tau_s(float(r["k0_per_s"]), float(r["x_dagger_nm"]), float(r["applied_force_pn"])) >= 2.00
            and fret_efficiency(float(r["r0_nm"]), float(r["dye_distance_nm"])) >= 0.50
            and rd_lambda_um(float(r["diffusivity_um2_s"]), float(r["decay_rate_per_s"])) >= 10.0
        )
        assert passes is (r["candidate_id"] == "R_ALPHA")

    project_passing = []
    for r in load_csv("assessment-specs/biophysics-assay-candidates.csv"):
        passes = (
            debye_nm(float(r["ionic_strength_m"])) <= 1.00
            and wlc_force_pn(float(r["persistence_length_nm"]), float(r["contour_length_nm"]), float(r["extension_nm"])) <= 2.00
            and bell_tau_s(float(r["k0_per_s"]), float(r["x_dagger_nm"]), float(r["applied_force_pn"])) >= 2.00
            and fret_efficiency(float(r["r0_nm"]), float(r["dye_distance_nm"])) >= 0.45
            and rd_lambda_um(float(r["diffusivity_um2_s"]), float(r["decay_rate_per_s"])) >= 10.0
        )
        if passes:
            project_passing.append(r["candidate_id"])
    assert project_passing == ["P_A", "P_D"]

    # Verify guide references the expected assay candidates and benchmark value.
    guide = (COURSE / "assignments/biophysics-assay-project-guide.md").read_text(encoding="utf-8")
    assert "P_A" in guide and "P_D" in guide
    assert "P_B" in guide and "1.360" in guide


def test_biophysics_symbolic_and_graph_items_grade():
    symbolic_cases = [
        ("biophysics-1:symbolic-hill-dimer-occupancy", "(L/Kd)^2 / (1 + (L/Kd)^2)", "L / (Kd + L)"),
        ("biophysics-3:symbolic-series-molecular-springs", "1 / (1/k1 + 1/k2)", "k1 + k2"),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        "biophysics-1:graph-michaelis-hill-saturation",
        "biophysics-2:graph-stokes-einstein-scaling",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        bad = {**{f"{p['id']}_x": str(p["x"] + 100) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 100) for p in pts}}
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_biophysics_structured_items_grade_full_partial_and_wrong():
    expected_ids = (
        "biophysics-12:single-molecule-calibration-audit-structured",
        "biophysics-15:identifiability-discrimination-audit-structured",
    )
    for qid in expected_ids:
        item = BANK[qid]
        assert item["type"] == "structured"
        specs = item["solution_spec"]["field_specs"]
        fields = {f["id"]: f for f in item["response_fields"]}
        good = {s["id"]: str(s["answer"]) for s in specs}
        bad = {
            s["id"]: str((s["answer"] + 1) % len(fields[s["id"]]["options"]))
            for s in specs
        }
        partial_one = {**bad, specs[0]["id"]: good[specs[0]["id"]]}
        partial_two = {**good, specs[-1]["id"]: bad[specs[-1]["id"]]}

        res_full = grade(item, AttemptRequest(response=good))
        assert res_full.correct and res_full.score == pytest.approx(float(item["points"])), qid
        assert res_full.feedback.diagnosis == "structured_rubric_complete", qid

        res_p1 = grade(item, AttemptRequest(response=partial_one))
        assert not res_p1.correct and res_p1.score == pytest.approx(1.0), qid
        assert res_p1.feedback.diagnosis == "structured_rubric_partial", qid

        res_p2 = grade(item, AttemptRequest(response=partial_two))
        assert not res_p2.correct and res_p2.score == pytest.approx(2.0), qid
        assert res_p2.feedback.diagnosis == "structured_rubric_partial", qid

        res_bad = grade(item, AttemptRequest(response=bad))
        assert not res_bad.correct and res_bad.score == pytest.approx(0.0), qid
        assert res_bad.feedback.diagnosis == "structured_rubric_incorrect", qid

        res_malformed = grade(item, AttemptRequest(response="not-a-dict"))
        assert not res_malformed.correct and res_malformed.score == pytest.approx(0.0), qid
        assert res_malformed.feedback.diagnosis == "malformed_response", qid
