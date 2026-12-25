"""Computer Architecture & Embedded Systems 0.3.0 package validation, provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
import json
import math
import os
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.symbolic import equivalent

ROOT = Path(__file__).resolve().parents[2]
CID = "computer-architecture-embedded-systems"
COURSE = ROOT / "content/courses" / CID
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
REGISTRY_PATH = Path(
    os.environ.get("COURSELAB_SOURCE_REGISTRY") or (ROOT / "content/sources/registry.json")
)
REGISTRY = {
    s["id"]: s for s in json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))["sources"]
}
EXPECTED_SOURCES = {
    "comparch-mit-ocw-6-004-spring-2017-syllabus",
    "comparch-mit-ocw-6-004-spring-2017-calendar",
    "comparch-mit-ocw-6-823-fall-2005-syllabus",
    "comparch-mit-ocw-6-823-fall-2005-calendar",
    "comparch-mit-ocw-6-172-fall-2018-syllabus",
    "comparch-mit-ocw-6-033-spring-2018-syllabus",
    "comparch-mit-ocw-6-828-fall-2012-syllabus",
    "comparch-mit-ocw-16-36-spring-2009-syllabus",
    "comparch-riscv-unpriv-spec",
    "comparch-freertos-task-kernel-ref",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def amdahl_speedup(f_enh: float, s_enh: float) -> float:
    return 1.0 / ((1.0 - f_enh) + f_enh / s_enh)


def two_level_amat(t_l1: float, mr1: float, t_l2: float, mr2_local: float, t_mem: float) -> float:
    return t_l1 + mr1 * (t_l2 + mr2_local * t_mem)


def liu_layland_bound(n: int) -> float:
    return n * (2.0 ** (1.0 / n) - 1.0)


def exact_rta3(c1: float, t1: float, c2: float, t2: float, c3: float, b3: float) -> float:
    r = c3 + b3
    for _ in range(100):
        rn = c3 + b3 + math.ceil(r / t1) * c1 + math.ceil(r / t2) * c2
        if rn == r:
            return r
        r = rn
    raise RuntimeError("RTA did not converge")


def framed_bus_util_pct(sample_hz: float, wire_bits: float, bus_kbps: float) -> float:
    return 100.0 * (sample_hz * wire_bits) / (1000.0 * bus_kbps)


def duty_avg_power_mw(vdd: float, duty_act: float, i_act_ma: float, i_sleep_ma: float) -> float:
    return vdd * (duty_act * i_act_ma + (1.0 - duty_act) * i_sleep_ma)


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["trace_id"]: r for r in load_csv("labs/embedded-timing-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/realtime-firmware-audit-rehearsal.csv")}

    t2 = traces["TRACE02"]
    t2_amat = two_level_amat(
        float(t2["l1_hit_cycles"]),
        float(t2["l1_miss_rate"]),
        float(t2["l2_hit_cycles"]),
        float(t2["l2_local_miss_rate"]),
        float(t2["mem_penalty_cycles"]),
    ) * (1000.0 / float(t2["clk_mhz"]))

    t6 = traces["TRACE06"]
    t6_bus = framed_bus_util_pct(
        float(t6["sample_rate_hz"]), float(t6["wire_bits_per_frame"]), float(t6["bus_rate_kbps"])
    )

    ra = reh["REV_ALPHA"]
    ra_amat = two_level_amat(
        float(ra["l1_hit_ns"]),
        float(ra["l1_miss_rate"]),
        float(ra["l2_hit_ns"]),
        float(ra["l2_local_miss_rate"]),
        float(ra["mem_penalty_ns"]),
    )
    ra_r3 = exact_rta3(
        float(ra["c1_ms"]),
        float(ra["t1_ms"]),
        float(ra["c2_ms"]),
        float(ra["t2_ms"]),
        float(ra["c3_ms"]),
        float(ra["b3_pcp_ms"]),
    )

    return {
        "comp-arch-1:single-cycle-fmax": (1000.0 / (0.20 + 1.60 + 0.80 + 1.40 + 2.00 + 0.30 + 0.20), ""),
        "comp-arch-1:amdahl-speedup": (amdahl_speedup(0.35, 5.0), ""),
        "comp-arch-1:gustafson-scaled-speedup": (0.15 + 8.0 * (1.0 - 0.15), ""),
        "comp-arch-2:pipeline-fmax": (1000.0 / (max(1.55, 1.05, 1.40, 1.85, 0.90) + 0.15), ""),
        "comp-arch-2:effective-cpi": (1.00 + 0.048 + 0.20 * (1.0 - 0.85) * 2.0, ""),
        "comp-arch-2:optimal-pipeline-depth": (math.sqrt(6.40 / (0.25 * 0.80 * 0.20)), ""),
        "comp-arch-3:roofline-ridge-point": ((0.600 * 8.0 * 2.0) / 4.80, ""),
        "comp-arch-3:attainable-gflops": (min(9.60, 0.500 * 4.80), ""),
        "comp-arch-3:simd-tail-utilization": ((26.0 / (8.0 * math.ceil(26.0 / 8.0))) * 100.0, "%"),
        "comp-arch-4:cache-tag-bits": (32.0 - math.log2(65536 / (64 * 4)) - math.log2(64), ""),
        "comp-arch-4:single-level-amat": (1.20 + 0.060 * 45.0, ""),
        "comp-arch-4:wb-wt-traffic-ratio": ((0.020 * 64.0 * 1.40) / (0.70 * 0.020 * 64.0 + 0.30 * 4.0), ""),
        "comp-arch-5:two-level-amat": (two_level_amat(1.00, 0.040, 6.00, 0.250, 90.0), ""),
        "comp-arch-5:tlb-reach-kib": (128.0 * 4.0, ""),
        "comp-arch-5:tlb-walk-effective-time": (2.0 + 60.0 + 0.025 * 3.0 * 60.0, ""),
        "comp-arch-6:i2c-effective-rate": (((9 * (6 + 1) + 2) / 400.0e3) * 1e3, "ms"),
        "comp-arch-6:dma-cpu-saving": (((12000.0 / 64.0) * 320.0 / 60.0e6) * 100.0, "%"),
        "comp-arch-6:bus-md1-queuing-wait": (((6250.0 * 120.0e-6) * 120.0) / (2.0 * (1.0 - 6250.0 * 120.0e-6)), "μs"),
        "comp-arch-7:worst-case-irq-latency": (5.20 + 2.80 + 0.50 + (12.0 + 6.0) / 120.0, "μs"),
        "comp-arch-7:cfg-wcet-cycles": (20.0 + 10.0 * (22.0 + 5.0) + 12.0, ""),
        "comp-arch-7:crpd-preemption-delay": ((4.0 * 11.0 * 28.0 / 100.0e6) * 1.0e6, "μs"),
        "comp-arch-8:liu-layland-bound": (liu_layland_bound(4), ""),
        "comp-arch-8:exact-rta-response": (exact_rta3(1.0, 4.0, 2.0, 10.0, 4.5, 0.0), "ms"),
        "comp-arch-8:hyperbolic-rm-product": ((0.50 / 5.0 + 1.0) * (1.80 / 12.0 + 1.0) * (11.0 / 20.0 + 1.0), ""),
        "comp-arch-9:edf-demand-bound": (math.floor((10.0 + 6.0 - 4.0) / 6.0) * 2.0 + math.floor((10.0 + 10.0 - 7.0) / 10.0) * 3.0, "ms"),
        "comp-arch-9:pcp-blocking-rta": (exact_rta3(1.0, 5.0, 2.5, 10.0, 5.0, 1.5), "ms"),
        "comp-arch-9:edf-check-horizon": (((8.0 - 4.0) * (2.0 / 8.0) + (10.0 - 7.0) * (5.5 / 10.0)) / (1.0 - (2.0 / 8.0 + 5.5 / 10.0)), "ms"),
        "comp-arch-10:spsc-ring-capacity": ((128.0 - 1.0) * 32.0, ""),
        "comp-arch-10:cas-retry-latency": (14.0 + (5.0 - 1.0) * 20.0, ""),
        "comp-arch-10:spsc-wrap-occupancy": (float((19 - 65521) % 65536), ""),
        "comp-arch-11:q15-step-resolution": ((2.0 ** -12) * 1000.0, ""),
        "comp-arch-11:adc-ideal-snr": (6.02 * 14.0 + 1.76, ""),
        "comp-arch-11:aperture-jitter-enob": (
            (
                -10.0
                * math.log10(
                    10.0 ** (-(6.02 * 14.0 + 1.76) / 10.0)
                    + 10.0 ** (-(-20.0 * math.log10(2.0 * math.pi * 1.0e6 * 25.0e-12)) / 10.0)
                )
                - 1.76
            )
            / 6.02,
            "",
        ),
        "comp-arch-12:cmos-dynamic-power": (0.300e-9 * (1.50 ** 2) * 40.0e6, "W"),
        "comp-arch-12:duty-cycle-battery-hours": (696.0 / (0.04 * 30.0 + 0.96 * 0.200), "h"),
        "comp-arch-12:dvfs-leakage-crossover": (
            0.00050 + (0.400e-9 * (1.80 ** 2 - 1.20 ** 2)) / (1.0 / 40.0e6 - 1.0 / 100.0e6),
            "W",
        ),
        "comp-arch-14:trace02-amat-ns": (t2_amat, ""),
        "comp-arch-14:trace06-bus-util-pct": (t6_bus, "%"),
        "comp-arch-13:hamming-secded-bits": (5.0 + 1.0, ""),
        "comp-arch-13:watchdog-window-margin": (min(8.20 - 6.50, 13.50 - 11.40), "ms"),
        "comp-arch-project-guide:rehearsal-amat": (ra_amat, ""),
        "comp-arch-project-guide:rehearsal-rta": (ra_r3, "ms"),
        "comp-arch-15:coupled-wcet-inflation": (exact_rta3(1.12, 4.0, 2.80, 10.0, 6.16, 0.0), "ms"),
        "comp-arch-15:dvfs-deadline-fmin": (0.620 * 1.40 * 100.0, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    return {
        ("comp-arch-1:single-cycle-fmax", "alt-1"): (1000.0 / (0.25 + 1.80 + 0.90 + 1.55 + 2.25 + 0.30 + 0.20), ""),
        ("comp-arch-1:amdahl-speedup", "alt-1"): (amdahl_speedup(0.60, 4.0), ""),
        ("comp-arch-2:pipeline-fmax", "alt-1"): (1000.0 / (max(1.80, 1.20, 2.05, 1.70, 0.95) + 0.20), ""),
        ("comp-arch-2:effective-cpi", "alt-1"): (1.00 + 0.065 + 0.15 * (1.0 - 0.90) * 2.0, ""),
        ("comp-arch-3:roofline-ridge-point", "alt-1"): ((0.500 * 4.0 * 2.0) / 2.50, ""),
        ("comp-arch-3:attainable-gflops", "alt-1"): (min(4.00, 1.25 * 2.50), ""),
        ("comp-arch-4:cache-tag-bits", "alt-1"): (32.0 - math.log2(32768 / (32 * 8)) - math.log2(32), ""),
        ("comp-arch-4:single-level-amat", "alt-1"): (1.00 + 0.035 * 60.0, ""),
        ("comp-arch-5:two-level-amat", "alt-1"): (two_level_amat(1.20, 0.050, 8.00, 0.300, 110.0), ""),
        ("comp-arch-6:i2c-effective-rate", "alt-1"): (((9 * (8 + 1) + 2) / 100.0e3) * 1e3, "ms"),
        ("comp-arch-6:dma-cpu-saving", "alt-1"): (((16000.0 / 128.0) * 384.0 / 80.0e6) * 100.0, "%"),
        ("comp-arch-7:worst-case-irq-latency", "alt-1"): (3.50 + 4.10 + 0.40 + (12.0 + 8.0) / 100.0, "μs"),
        ("comp-arch-7:cfg-wcet-cycles", "alt-1"): (16.0 + 15.0 * (18.0 + 4.0) + 14.0, ""),
        ("comp-arch-8:liu-layland-bound", "alt-1"): (liu_layland_bound(5), ""),
        ("comp-arch-8:exact-rta-response", "alt-1"): (exact_rta3(1.5, 5.0, 2.0, 12.0, 6.0, 0.0), "ms"),
        ("comp-arch-9:pcp-blocking-rta", "alt-1"): (exact_rta3(1.5, 6.0, 2.0, 12.0, 6.0, 2.0), "ms"),
        ("comp-arch-10:cas-retry-latency", "alt-1"): (10.0 + (4.0 - 1.0) * 16.0, ""),
        ("comp-arch-11:adc-ideal-snr", "alt-1"): (6.02 * 10.0 + 1.76, ""),
        ("comp-arch-12:cmos-dynamic-power", "alt-1"): (0.200e-9 * (1.20 ** 2) * 50.0e6, "W"),
        ("comp-arch-12:duty-cycle-battery-hours", "alt-1"): (960.0 / (0.05 * 36.0 + 0.95 * 0.120), "h"),
        ("comp-arch-13:hamming-secded-bits", "alt-1"): (8.0 + 1.0, ""),
        ("comp-arch-13:watchdog-window-margin", "alt-1"): (min(6.25 - 5.00, 10.00 - 8.50), "ms"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["trace_id"]: r for r in load_csv("labs/embedded-timing-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/realtime-firmware-audit-rehearsal.csv")}
    t1, t3, t4 = traces["TRACE01"], traces["TRACE03"], traces["TRACE04"]
    ra, rb = reh["REV_ALPHA"], reh["REV_BETA"]

    return {
        "comp-arch-1:isa-cpu-time-table": {
            "texec_ms": (3.60e6 / 150.0e6) * 1e3,
            "smax_ceil": 1.0 / (1.0 - 0.35),
            "bottleneck": "0",
        },
        "comp-arch-2:hazard-stall-table": {
            "lu_cpi": 0.24 * 0.25,
            "br_cpi": 0.20 * 0.10 * 2.0,
            "texec_ms": (4.00e6 * (1.0 + 0.06 + 0.04)) / 440.0e6 * 1e3,
            "mitigation": "0",
        },
        "comp-arch-3:simd-roofline-table": {
            "arith_int": 4.0 / 16.0,
            "p_att": min(6.40, 0.25 * 6.40),
            "speedup": 1.60 / 0.80,
            "regime": "0",
        },
        "comp-arch-4:cache-writeback-table": {
            "tag_bits": 19.0,
            "sram_bytes": 512.0 * (19 + 1 + 1) / 8.0 + 32768.0,
            "wb_mbps": (2.50e8 * 0.04 * 64.0 * 1.50) / 1e6,
            "policy": "0",
        },
        "comp-arch-5:dram-tlb-table": {
            "mr_global": 0.06 * 0.25,
            "amat_eff": two_level_amat(1.0, 0.06, 8.0, 0.25, 100.0) + 0.004 * 150.0,
            "ref_pct": (260.0 / 7800.0) * 100.0,
            "design_choice": "0",
        },
        "comp-arch-6:bus-framing-table": {
            "i2c_eff": 48.0 / 65.0,
            "axi_mbps": (16.0 * 8.0 / 20.0) * 200.0,
            "irq_factor": 128.0,
            "arbitration": "0",
        },
        "comp-arch-7:irq-jitter-table": {
            "lmin_us": 11.0 / 100.0,
            "lmax_us": 4.00 + 2.50 + 0.30 + 19.0 / 100.0,
            "jitter_us": (4.00 + 2.50 + 0.30 + 19.0 / 100.0) - (11.0 / 100.0),
            "mitigation": "0",
        },
        "comp-arch-8:rm-schedulability-table": {
            "u_tot": 1.0 / 5.0 + 3.0 / 12.0 + 7.0 / 20.0,
            "ull3": liu_layland_bound(3),
            "r3_ms": exact_rta3(1.0, 5.0, 3.0, 12.0, 7.0, 0.0),
            "verdict": "0",
        },
        "comp-arch-9:blocking-protocol-table": {
            "u_tot": 1.0 / 5.0 + 2.0 / 10.0 + 6.0 / 20.0,
            "b2_ms": 1.40,
            "r2_ms": 2.0 + 1.40 + 1.0,
            "protocol": "0",
        },
        "comp-arch-10:spsc-dma-table": {
            "net_kbps": (1000.0 - 750.0) * 32.0 / 1000.0,
            "burst_ms": ((63.0 * 32.0) / ((1000.0 - 750.0) * 32.0)) * 1e3,
            "barrier": "0",
        },
        "comp-arch-11:pwm-adc-table": {
            "lsb_mv": (4.096 / 4096.0) * 1000.0,
            "pwm_khz": (64.0e6 / 1600.0) / 1e3,
            "pwm_bits": math.log2(1600.0),
            "saturation": "0",
        },
        "comp-arch-12:dvfs-energy-table": {
            "e_act_uj": (0.25e-9 * (1.20 ** 2) * 15.0e6 * 1e3 + 4.6) * (3.0e6 / 15.0e6) * 1e3,
            "e_slp_uj": 0.10 * 0.80 * 1e3,
            "e_tot_uj": 2080.0,
            "strategy": "0",
        },
        "comp-arch-14:lab-trace-reconciliation": {
            "t1_amat_ns": two_level_amat(
                float(t1["l1_hit_cycles"]),
                float(t1["l1_miss_rate"]),
                float(t1["l2_hit_cycles"]),
                float(t1["l2_local_miss_rate"]),
                float(t1["mem_penalty_cycles"]),
            ) * (1000.0 / float(t1["clk_mhz"])),
            "t3_bus_pct": framed_bus_util_pct(
                float(t3["sample_rate_hz"]), float(t3["wire_bits_per_frame"]), float(t3["bus_rate_kbps"])
            ),
            "t4_slack_ms": float(t4["deadline_ms"]) - float(t4["rta_worst_ms"]),
            "t4_diag": "0",
        },
        "comp-arch-13:ecc-crc-table": {
            "secded_64": 8.0,
            "crc_burst": 16.0,
            "err_pos": 11.0,
            "syndrome_class": "0",
        },
        "comp-arch-project-guide:rehearsal-full-reconcile": {
            "alpha_cpi": float(ra["cpi_base"]) + float(ra["branch_frac"]) * float(ra["branch_mispred_rate"]) * float(ra["branch_penalty_cyc"]),
            "alpha_bus": framed_bus_util_pct(float(ra["sample_rate_hz"]), float(ra["wire_bits_per_frame"]), float(ra["bus_rate_kbps"])),
            "beta_r3": exact_rta3(float(rb["c1_ms"]), float(rb["t1_ms"]), float(rb["c2_ms"]), float(rb["t2_ms"]), float(rb["c3_ms"]), float(rb["b3_pcp_ms"])),
            "beta_pavg": duty_avg_power_mw(float(rb["v_dd"]), float(rb["duty_act"]), float(rb["i_act_ma"]), float(rb["i_sleep_ma"])),
            "decision": "0",
        },
        "comp-arch-15:failure-case-table": {
            "u_nom": 0.80 / 4.0 + 2.00 / 10.0 + 4.40 / 20.0,
            "r3_infl": exact_rta3(1.16, 4.0, 2.90, 10.0, 6.38, 0.0),
            "edyn_uj": (0.20e-9 * (1.50 ** 2) * 2.40e6) * 1e6,
            "root_cause": "0",
        },
    }


def test_comparch_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert len(MANIFEST["modules"]) == 16 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 48
    assert len(BANK) == 112 and len(CARDS) == 76 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]
    assert {oid for c in CARDS for oid in c["objective_ids"]} == {
        o["id"] for o in MANIFEST["lesson_objectives"]
    }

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
    for term in ("iso 26262", "do-178c", "iec 61508", "clinical", "dosing", "unreviewed", "formative-only"):
        assert term in scope_text


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_comparch_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_comparch_authored_variants_recompute_and_grade(key: tuple[str, str], expected: tuple[float, str]):
    qid, vid = key
    val, unit = expected
    base = BANK[qid]
    variant = next(v for v in base["randomization"]["variants"] if v["id"] == vid)
    variant_item = {k: v for k, v in base.items() if k != "randomization"}
    variant_item.update({k: v for k, v in variant.items() if k != "id"})
    spec = variant_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(variant_item, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(variant_item, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_comparch_data_interpretation_items_recompute_and_grade(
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


def test_comparch_choice_items_grade_cleanly():
    for item in BANK.values():
        if item["type"] == "single_choice":
            ans = str(item["solution_spec"]["answer"])
            assert grade(item, AttemptRequest(response=ans)).correct, item["id"]
            wrong = str((int(ans) + 1) % len(item["options"]))
            assert not grade(item, AttemptRequest(response=wrong)).correct, item["id"]
        elif item["type"] == "multiple_select":
            ans = list(item["solution_spec"]["answer"])
            res = grade(item, AttemptRequest(response=ans))
            assert res.correct and res.score == pytest.approx(item["points"]), item["id"]
            wrong_idx = [i for i in range(len(item["options"])) if i not in item["solution_spec"]["answer"]]
            res_bad = grade(item, AttemptRequest(response=wrong_idx))
            assert not res_bad.correct and res_bad.score == 0.0, item["id"]


def test_comparch_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/embedded-timing-traces.csv")
    assert len(traces) == 6
    t5 = next(r for r in traces if r["trace_id"] == "TRACE05")
    assert t5["l2_local_miss_rate"] == "" and t5["mem_penalty_cycles"] == ""
    assert t5["evidence_status"] == "l2-telemetry-unrecorded"

    t4 = next(r for r in traces if r["trace_id"] == "TRACE04")
    assert framed_bus_util_pct(float(t4["sample_rate_hz"]), float(t4["wire_bits_per_frame"]), float(t4["bus_rate_kbps"])) == pytest.approx(96.0)
    assert float(t4["deadline_ms"]) - float(t4["rta_worst_ms"]) < 0.0

    def metrics(r: dict[str, str]) -> tuple[float, float, float, float, float]:
        cpi = float(r["cpi_base"]) + float(r["branch_frac"]) * float(r["branch_mispred_rate"]) * float(r["branch_penalty_cyc"])
        amat = two_level_amat(float(r["l1_hit_ns"]), float(r["l1_miss_rate"]), float(r["l2_hit_ns"]), float(r["l2_local_miss_rate"]), float(r["mem_penalty_ns"]))
        ubus = framed_bus_util_pct(float(r["sample_rate_hz"]), float(r["wire_bits_per_frame"]), float(r["bus_rate_kbps"]))
        r3 = exact_rta3(float(r["c1_ms"]), float(r["t1_ms"]), float(r["c2_ms"]), float(r["t2_ms"]), float(r["c3_ms"]), float(r["b3_pcp_ms"]))
        pavg = duty_avg_power_mw(float(r["v_dd"]), float(r["duty_act"]), float(r["i_act_ma"]), float(r["i_sleep_ma"]))
        return cpi, amat, ubus, r3, pavg

    for r in load_csv("assignments/realtime-firmware-audit-rehearsal.csv"):
        cpi, amat, ubus, r3, pavg = metrics(r)
        passes = cpi <= 1.30 and amat <= 5.00 and ubus <= 60.0 and r3 <= 20.0 and pavg <= 45.0
        assert passes is (r["candidate_id"] == "REV_ALPHA")

    passing = []
    for r in load_csv("assessment-specs/realtime-firmware-audit-candidates.csv"):
        cpi, amat, ubus, r3, pavg = metrics(r)
        if cpi <= 1.35 and amat <= 5.50 and ubus <= 65.0 and r3 <= 20.0 and pavg <= 50.0:
            passing.append(r["candidate_id"])
    assert passing == ["FW_A", "FW_D"]

    guide = (COURSE / "assignments/realtime-firmware-audit-project-guide.md").read_text(encoding="utf-8")
    for cid_row in ("FW_A", "FW_B", "FW_C", "FW_D", "6.000", "23.50"):
        assert cid_row in guide


def test_comparch_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            "comp-arch-1:symbolic-amdahl-speedup",
            "S / (S * (1 - f) + f)",
            "(1 - f) + f * S",
        ),
        (
            "comp-arch-4:symbolic-cache-amat",
            "(1 - m) * t_hit + m * (t_hit + t_miss)",
            "t_hit + (1 - m) * t_miss",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic" and item["points"] == 2
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        assert equivalent(equiv_expr, spec["expression"], spec["variables"], spec["assumptions"])
        assert not equivalent(wrong_expr, spec["expression"], spec["variables"], spec["assumptions"])

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True and canonical_res.score == pytest.approx(2.0), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True and equiv_res.score == pytest.approx(2.0), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.score == 0
        assert disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        "comp-arch-1:graph-amdahl-speedup-vs-cores",
        "comp-arch-4:graph-cache-amat-vs-miss-rate",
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
        assert full_res.score == pytest.approx(3.0)
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        one_wrong_resp = {
            **full_resp,
            f"{first['id']}_x": str(first["x"] + max(first["x_tolerance"], 1.0) * 10 + 50.0),
            f"{first['id']}_y": str(first["y"] + max(first["y_tolerance"], 1.0) * 10 + 50.0),
        }
        partial_res = grade(item, AttemptRequest(response=one_wrong_resp))
        assert partial_res.correct is False
        assert 0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        wrong_resp = {
            **{
                f"{p['id']}_x": str(p["x"] + max(p["x_tolerance"], 1.0) * 10 + 100.0)
                for p in pts
            },
            **{
                f"{p['id']}_y": str(p["y"] + max(p["y_tolerance"], 1.0) * 10 + 100.0)
                for p in pts
            },
        }
        wrong_res = grade(item, AttemptRequest(response=wrong_resp))
        assert wrong_res.correct is False
        assert wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "graph_coordinates_incorrect"
