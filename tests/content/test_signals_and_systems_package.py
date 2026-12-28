"""Signals and Systems 0.4.0 package validation, provenance, CSV & independent recalculations."""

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
from tests.content._symbolic_graph_helpers import assert_structured_rubric_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/signals-and-systems"
CID = "signals-and-systems"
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


def folded_freq(f0: float, fs: float) -> float:
    return abs(f0 - round(f0 / fs) * fs)


def butterworth_att_db(f_hz: float, fc_hz: float, order: int) -> float:
    return 10.0 * math.log10(1.0 + (f_hz / fc_hz) ** (2 * order))


def eval_signal_chain(row: dict[str, str]) -> dict[str, float]:
    fc = float(row["cutoff_hz"])
    n = int(row["butterworth_order"])
    fpb = float(row["passband_edge_hz"])
    fs = float(row["sample_rate_hz"])
    mtap = int(row["fir_taps"])
    nfft = int(row["fft_size"])
    d_pb = butterworth_att_db(fpb, fc, n)
    a_aa = butterworth_att_db(fs - fpb, fc, n)
    tau_bw_s = 1.0 / (2.0 * math.pi * fc * math.sin(math.pi / (2.0 * n)))
    tau_tot_ms = (tau_bw_s + 0.5 / fs + (mtap - 1) / (2.0 * fs)) * 1000.0
    df_hz = fs / nfft
    return {
        "d_pb": d_pb,
        "a_aa": a_aa,
        "tau_tot_ms": tau_tot_ms,
        "df_hz": df_hz,
        "r_pole": float(row["iir_pole_radius"]),
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/spectral-aliasing-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/signal-chain-rehearsal.csv")}

    # L1
    e1 = (6.0**2) / (2.0 * 3.0)
    p1 = (4.0**2) / 2.0 + (3.0**2) / 2.0
    dt_even1 = 0.5 * ((6.0**2) / (1.0 - 0.5**2) + 6.0**2)

    # L2
    i2 = 0.5 * (3.0 * (2.0**2) - 4.0 * 2.0 + 7.0)
    mag2 = 6.0 / math.hypot(3.0, 4.0)
    eig2 = (25.0 / math.hypot(-1.0 + 4.0, 4.0)) * math.exp(-1.0 * 0.5)

    # L3
    y3 = 2.0 * 4.0 * 2.0
    l1_3 = 5.0 / 2.0 - 3.0 / 6.0
    t0_3 = math.log(2.0) / 4.0
    f_t0_3 = 1.0 - 3.0 * math.exp(-2.0 * t0_3) + 2.0 * math.exp(-6.0 * t0_3)
    peak3 = 2.5 * (1.0 - 2.0 * f_t0_3)

    # L4
    y4 = sum((2.0**k) * (0.5 ** (3 - k)) for k in range(4))
    yss4 = (2.0 + 1.0) / (1.0 - 0.75 + 0.125)
    l1_4 = 5.0 / (1.0 - 0.5) + 4.0 / (1.0 + 0.4)

    # L5
    a1_5 = (2.0 * 5.0) / math.pi
    p5 = 3.0**2 + 2.0 * (2.0**2 + 1.0**2 + 0.5**2)
    tri_mse5 = (12.0**2) / 3.0 - 2.0 * ((4.0 * 12.0 / (math.pi**2)) ** 2)

    # L6
    e6 = (36.0 * 80.0 * math.pi) / (2.0 * math.pi)
    frac6 = (2.0 / math.pi) * math.atan(math.sqrt(3.0))
    gauss_dw6 = math.sqrt(12.5)

    # L7
    mag7 = 3.0 / math.hypot(1.0, 0.5)
    p7 = 2.0**2 + 2.0 * (1.5**2 + 0.5**2) + (-1.0) ** 2
    sinc_e7 = (1.0 / (2.0 * math.pi)) * (2.0 * (3.0 * math.pi / 4.0)) * ((7.0 / 2.0) ** 2)

    # L8
    f8 = 144.0 * (12800.0 / 1024.0)
    sp8 = (1024.0**2) / (512.0 * math.log2(1024.0))
    hann_sc8 = -20.0 * math.log10(abs(math.sin(0.5 * math.pi) / (0.5 * math.pi * (1.0 - 0.5**2))))

    # L9
    f9 = folded_freq(2150.0, 1200.0)
    zoh9 = math.sin(math.pi / 4.0) / (math.pi / 4.0)
    zoh_eq9 = -20.0 * math.log10(
        math.sin(math.pi * 600.0 / 1500.0) / (math.pi * 600.0 / 1500.0)
    )

    # L10
    fvt10 = (15.0 * 4.0) / (2.0 * 5.0)
    h10 = 3.0 * math.exp(4.0 * (-0.25))
    ivp10 = 6.0 * math.exp(-0.5) - 10.0 * math.exp(-1.0) + 5.0 * math.exp(-1.5)

    # L11
    h11 = 0.4 * (0.6**2) + 0.6 * ((-0.4) ** 2)
    dc11 = (0.25 * 4.0) / (1.0 - 0.5 + 0.25)
    ann_l1_11 = 0.4 / (1.0 - 0.4) + 2.0 * (0.5 / (1.0 - 0.5))

    # L12
    att12 = butterworth_att_db(1000.0, 500.0, 4)
    gd12_ms = ((25.0 - 1.0) / 2.0) / 2000.0 * 1000.0
    bw_ord12 = math.log((10.0 ** (32.0 / 10.0) - 1.0) / (10.0 ** (1.0 / 10.0) - 1.0)) / (
        2.0 * math.log(1000.0 / 400.0)
    )

    # L13
    ss02, ss03 = traces["SS02"], traces["SS03"]
    ss02_att = butterworth_att_db(
        float(ss02["tone_freq_hz"]), float(ss02["cutoff_hz"]), int(ss02["butterworth_order"])
    )
    ss03_alias = folded_freq(float(ss03["tone_freq_hz"]), float(ss03["sample_rate_hz"]))

    # L14
    aa14 = butterworth_att_db(2000.0 - 280.0, 400.0, 4)
    tau14_ms = (
        1.0 / (2.0 * math.pi * 400.0 * math.sin(math.pi / 8.0)) + 0.5 / 2000.0 + 4.0 / 2000.0
    ) * 1000.0

    # L15
    r1m = eval_signal_chain(reh["R_SIG_1"])

    # L16
    zp16 = math.exp(-200.0 * 0.001)
    wa16 = (2.0 / 0.0005) * math.tan(math.pi / 6.0)

    # L17
    sep17 = 20.0 * math.log10((1.0 / math.sqrt(5.0)) / (1.0 / 5.0))
    dual17 = abs(350.0 - folded_freq(1350.0, 1100.0))

    return {
        f"{CID}-1:ct-exponential-energy": (e1, ""),
        f"{CID}-1:dt-periodic-power": (p1, ""),
        f"{CID}-1:dt-causal-even-energy": (dt_even1, ""),
        f"{CID}-2:sifting-integral": (i2, ""),
        f"{CID}-2:eigenvalue-gain-mag": (mag2, ""),
        f"{CID}-2:complex-eigenfunction-mag": (eig2, ""),
        f"{CID}-3:ct-pulse-convolution": (y3, ""),
        f"{CID}-3:ct-bibo-l1-norm": (l1_3, ""),
        f"{CID}-3:bibo-sign-changing-peak": (peak3, ""),
        f"{CID}-4:dt-conv-value": (y4, ""),
        f"{CID}-4:lccde-step-steady": (yss4, ""),
        f"{CID}-4:lccde-alternating-l1-norm": (l1_4, ""),
        f"{CID}-5:ctfs-square-a1": (a1_5, "V"),
        f"{CID}-5:ctfs-parseval-power": (p5, ""),
        f"{CID}-5:triangular-parseval-mse": (tri_mse5, ""),
        f"{CID}-6:ctft-parseval-energy": (e6, ""),
        f"{CID}-6:ctft-esd-cutoff": (frac6, ""),
        f"{CID}-6:gaussian-rms-bandwidth": (gauss_dw6, "rad/s"),
        f"{CID}-7:dtft-magnitude-pi2": (mag7, ""),
        f"{CID}-7:dtfs-parseval": (p7, ""),
        f"{CID}-7:dtft-modulated-sinc-energy": (sinc_e7, ""),
        f"{CID}-8:dft-bin-freq": (f8, "Hz"),
        f"{CID}-8:fft-speedup-ratio": (sp8, ""),
        f"{CID}-8:hann-scalloping-loss-db": (hann_sc8, ""),
        f"{CID}-9:aliased-frequency": (f9, "Hz"),
        f"{CID}-9:zoh-attenuation-db": (zoh9, ""),
        f"{CID}-9:zoh-preeq-boost-db": (zoh_eq9, ""),
        f"{CID}-10:laplace-final-value": (fvt10, ""),
        f"{CID}-10:bilateral-roc-impulse": (h10, ""),
        f"{CID}-10:unilateral-forced-ivp-value": (ivp10, ""),
        f"{CID}-11:z-inverse-value": (h11, ""),
        f"{CID}-11:z-dc-gain": (dc11, ""),
        f"{CID}-11:z-annular-roc-l1-norm": (ann_l1_11, ""),
        f"{CID}-12:butterworth-attenuation-db": (att12, ""),
        f"{CID}-12:fir-linear-phase-delay": (gd12_ms, "ms"),
        f"{CID}-12:butterworth-order-bound": (bw_ord12, ""),
        f"{CID}-13:ss02-attenuation-db": (ss02_att, ""),
        f"{CID}-13:ss03-alias-hz": (ss03_alias, "Hz"),
        f"{CID}-14:coupled-aa-db": (aa14, ""),
        f"{CID}-14:coupled-latency-ms": (tau14_ms, "ms"),
        f"{CID}-project-guide:rehearsal-r1-aa-db": (r1m["a_aa"], ""),
        f"{CID}-project-guide:rehearsal-r1-delay-ms": (r1m["tau_tot_ms"], "ms"),
        f"{CID}-15:synth-mapped-pole": (zp16, ""),
        f"{CID}-15:synth-bilinear-cutoff": (wa16, "rad/s"),
        f"{CID}-16:discrim-gain-diff-db": (sep17, ""),
        f"{CID}-16:dual-rate-alias-diff": (dual17, "Hz"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/spectral-aliasing-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/signal-chain-rehearsal.csv")}

    ss06 = traces["SS06"]
    r2m = eval_signal_chain(reh["R_SIG_2"])

    return {
        (f"{CID}-1:ct-exponential-energy", "energy-02"): ((8.0**2) / (2.0 * 4.0), ""),
        (f"{CID}-2:sifting-integral", "sifting-02"): ((2.0 * 9.0 + 3.0 * 3.0 - 1.0) / 3.0, ""),
        (f"{CID}-3:ct-pulse-convolution", "conv-02"): (3.0 * 2.0 * 1.5, ""),
        (f"{CID}-4:dt-conv-value", "dtconv-02"): (3.0 * (0.4**4 + 0.4**3 + 0.4**2), ""),
        (f"{CID}-5:ctfs-square-a1", "ctfs-02"): ((2.0 * 9.0) / (3.0 * math.pi), "V"),
        (f"{CID}-6:ctft-parseval-energy", "ctft-02"): ((25.0 * 120.0 * math.pi) / (2.0 * math.pi), ""),
        (f"{CID}-7:dtft-magnitude-pi2", "dtft-02"): (
            4.0 / abs(1.0 + 0.5 * complex(math.cos(math.pi / 3.0), -math.sin(math.pi / 3.0))),
            "",
        ),
        (f"{CID}-8:dft-bin-freq", "dft-02"): (256.0 * (16000.0 / 2048.0), "Hz"),
        (f"{CID}-9:aliased-frequency", "alias-02"): (folded_freq(3300.0, 1400.0), "Hz"),
        (f"{CID}-10:laplace-final-value", "laplace-02"): ((12.0 * 5.0) / (3.0 * 8.0), ""),
        (f"{CID}-11:z-inverse-value", "z-02"): (0.5 * (0.5**2) + 0.5 * ((-0.3) ** 2), ""),
        (f"{CID}-12:butterworth-attenuation-db", "bw-02"): (butterworth_att_db(1200.0, 400.0, 3), ""),
        (f"{CID}-13:ss02-attenuation-db", "ss06-att"): (
            butterworth_att_db(
                float(ss06["tone_freq_hz"]),
                float(ss06["cutoff_hz"]),
                int(ss06["butterworth_order"]),
            ),
            "",
        ),
        (f"{CID}-14:coupled-aa-db", "coupled-02"): (butterworth_att_db(2200.0 - 300.0, 450.0, 4), ""),
        (f"{CID}-project-guide:rehearsal-r1-aa-db", "r2-aa-db"): (r2m["a_aa"], ""),
        (f"{CID}-15:synth-mapped-pole", "synth-pole-02"): (math.exp(-350.0 * 0.0008), ""),
        (f"{CID}-16:discrim-gain-diff-db", "discrim-02"): (
            20.0 * math.log10((1.0 / math.sqrt(10.0)) / (1.0 / 10.0)),
            "",
        ),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/spectral-aliasing-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/signal-chain-rehearsal.csv")}

    ss01, ss04, ss06 = traces["SS01"], traces["SS04"], traces["SS06"]
    r1m = eval_signal_chain(reh["R_SIG_1"])
    r2m = eval_signal_chain(reh["R_SIG_2"])

    bw16 = 100.0 / (2.0 * math.pi)
    tau14_analog_ms = (
        1.0 / (2.0 * math.pi * 380.0 * math.sin(math.pi / 8.0)) + 0.5 / 1920.0
    ) * 1000.0

    return {
        f"{CID}-1:signal-decomp-table": {
            "y_start_s": 3.0,
            "e_even": 0.5 * (25.0 / 4.0),
            "dt_period": "0",
        },
        f"{CID}-2:system-properties-table": {
            "y_at_1": 1.0 - math.exp(-2.0),
            "inv_h_at_2": 0.6**2,
            "causality_prop": "0",
        },
        f"{CID}-3:ct-conv-exp-table": {
            "h_cascade_05": 8.0 * (math.exp(-1.0) - math.exp(-2.5)),
            "step_steady": (4.0 / 2.0) * (6.0 / 5.0),
            "bibo_cond": "0",
        },
        f"{CID}-4:dt-lccde-trace-table": {
            "y_zi_2": 5.0 * (0.6**3),
            "y_zs_2": 8.0 * (1.0 + 0.6 + 0.36),
            "linearity_diag": "0",
        },
        f"{CID}-5:ctfs-filter-table": {
            "a0_dc": 8.0 * (2.5 / 10.0),
            "a1_mag": (8.0 / math.pi) * math.sin(math.pi * 0.25),
            "gibbs_overshoot": "0",
        },
        f"{CID}-6:ctft-modulation-table": {
            "x_dc": 80.0 / 16.0,
            "y_peak_freq": 100.0,
            "duality_pair": "0",
        },
        f"{CID}-7:dtft-lpf-table": {
            "h_zero": 0.25,
            "h_two": 1.0 / (2.0 * math.pi),
            "dtft_periodicity": "0",
        },
        f"{CID}-8:window-leakage-table": {
            "hann_mainlobe_hz": 4.0 * 20.0,
            "coh_gain_hann": 0.5,
            "leakage_cause": "0",
        },
        f"{CID}-9:sampling-nyquist-table": {
            "nyquist_hz": 2800.0,
            "zoh_delay_ms": 0.125,
            "bandpass_sampling": "0",
        },
        f"{CID}-10:laplace-unilateral-table": {
            "coeff_a": 11.0,
            "y_at_1": 11.0 * math.exp(-2.0) - 7.0 * math.exp(-3.0),
            "roc_bibo": "0",
        },
        f"{CID}-11:z-roc-table": {
            "x_pos2": 0.25,
            "x_neg2": -0.25,
            "roc_stability": "0",
        },
        f"{CID}-12:filter-group-delay-table": {
            "ct_tau_ms": (1000.0 / (1000.0**2 + 1000.0**2)) * 1000.0,
            "ap_gd_dc": (1.0 + 0.5) / (1.0 - 0.5),
            "phase_linearity": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "ss01_df": float(ss01["sample_rate_hz"]) / int(ss01["fft_size"]),
            "ss04_alias": folded_freq(float(ss04["tone_freq_hz"]), float(ss04["sample_rate_hz"])),
            "ss06_att": butterworth_att_db(
                float(ss06["tone_freq_hz"]), float(ss06["cutoff_hz"]), int(ss06["butterworth_order"])
            ),
            "ss04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "d_pb": butterworth_att_db(250.0, 380.0, 4),
            "tau_analog_ms": tau14_analog_ms,
            "df_hz": 1920.0 / 256.0,
            "lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_dpb": r1m["d_pb"],
            "r2_dpb": r2m["d_pb"],
            "r1_df": r1m["df_hz"],
            "r2_tau": r2m["tau_tot_ms"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "ct_bw_hz": bw16,
            "z_pole": math.exp(-100.0 / 1000.0),
            "df_hz": 1000.0 / 256.0,
            "nyq_att_db": 10.0 * math.log10(1.0 + (500.0 / bw16) ** 2),
        },
        f"{CID}-16:model-identifiability-table": {
            "mag_at_200": 1.0 / math.sqrt(5.0),
            "gd_diff_ms": (2.0 / 200.0) * 1000.0,
            "ident_probe": "0",
        },
    }


def test_signals_and_systems_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.1", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["differential-equations", "linear-algebra"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["circuits-1"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-9:nyquist-aliasing-zoh-reconstruction-audit-structured",
        f"{CID}-14:coupled-antialiasing-delay-fft-budget-structured",
    }
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids
    actual_variant_keys = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_variant_map()) == actual_variant_keys

    expected_sources = {
        "signals-and-systems-ref-mit-6003-home",
        "signals-and-systems-ref-mit-6003-syllabus",
        "signals-and-systems-ref-mit-6003-calendar",
        "signals-and-systems-ref-mit-6003-notes",
        "signals-and-systems-ref-mit-res6007-home",
        "signals-and-systems-ref-mit-res6007-notes",
        "signals-and-systems-ref-mit-res6007-assignments",
        "signals-and-systems-ref-mit-res6008-dsp",
        "signals-and-systems-ref-libretexts-baraniuk",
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
    for term in ("unreviewed", "formative-only", "fcc", "clinical", "human patient dosing"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"fcc type acceptance|rf jammer recipe|ecg diagnostic cutoff)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not any(ord(ch) < 32 and ch not in ("\n", "\r", "\t") for ch in raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_signals_and_systems_numeric_items_recompute_and_grade(
    qid: str, expected: tuple[float, str]
):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_signals_and_systems_variant_items_recompute_and_grade(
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
def test_signals_and_systems_data_interpretation_items_recompute_and_grade(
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


def test_signals_and_systems_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"]), qid
            assert len(set(item["options"])) == len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_signals_and_systems_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/spectral-aliasing-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"alpha-sweep", "beta-sweep"}

    for row in traces:
        f0 = float(row["tone_freq_hz"])
        fs = float(row["sample_rate_hz"])
        nfft = int(row["fft_size"])
        order = int(row["butterworth_order"])
        fc = float(row["cutoff_hz"])
        assert float(row["measured_bin_spacing_hz"]) == pytest.approx(fs / nfft, abs=1e-5)
        assert float(row["measured_attenuation_db"]) == pytest.approx(
            butterworth_att_db(f0, fc, order), abs=2e-4
        )
        alias_pred = folded_freq(f0, fs)
        if row["evidence_status"] == "aliasing-frequency-mismatch":
            assert abs(float(row["measured_alias_freq_hz"]) - alias_pred) > 100.0
        else:
            assert float(row["measured_alias_freq_hz"]) == pytest.approx(alias_pred, abs=0.05)

    ss05 = next(r for r in traces if r["record_id"] == "SS05")
    assert ss05["channel_energy_norm"] == ""
    assert ss05["evidence_status"] == "energy-channel-unrecorded"

    for row in load_csv("assignments/signal-chain-rehearsal.csv"):
        m = eval_signal_chain(row)
        passes = (
            m["d_pb"] <= 0.50
            and m["a_aa"] >= 40.0
            and m["tau_tot_ms"] <= 4.00
            and m["df_hz"] <= 10.0
            and m["r_pole"] <= 0.920
        )
        assert passes is (row["candidate_id"] == "R_SIG_1")

    project_passing = []
    for row in load_csv("assessment-specs/signal-chain-candidates.csv"):
        m = eval_signal_chain(row)
        passes = (
            m["d_pb"] <= 0.50
            and m["a_aa"] >= 40.0
            and m["tau_tot_ms"] <= 4.00
            and m["df_hz"] <= 10.0
            and m["r_pole"] <= 0.920
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_S1", "P_S4"]

    guide = (COURSE / "assignments/signal-chain-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_S1", "P_S2", "P_S3", "P_S4"):
        assert cid in guide
    assert "31.8380" in guide


def test_signals_and_systems_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-9:nyquist-aliasing-zoh-reconstruction-audit-structured",
            f"{CID}-14:coupled-antialiasing-delay-fft-budget-structured",
        ),
    )
