"""Operating Systems, Real-Time Firmware & Distributed Lab Computing 0.2.0
package validation, ID-length guard, provenance, synthetic CSV recalculations,
symbolic/graph/variant/structured/file_upload grading, near-100% tolerance guards,
and non-safety-critical DO-178C / IEC 62304 / ISO 26262 / IEC 61508 scope tests.
"""

from __future__ import annotations

import base64
import csv
import json
import math
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.content import ContentRepository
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
CID = "operating-systems-realtime-distributed-lab-computing"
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
CASES = json.loads((COURSE / "case-rubrics.json").read_text(encoding="utf-8"))["cases"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}

VETTED_SOURCE_IDS = {
    "osrd-mit-6-828",
    "osrd-nist-dads",
    "osrd-nist-isd",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def rta_wcrt(
    c_i: float,
    b_i: float,
    hp_tasks: list[tuple[float, float]],
    max_iter: int = 50,
) -> float:
    """Solve Joseph-Pandya exact blocking-aware fixed-point WCRT recurrence."""
    r = c_i + b_i
    for _ in range(max_iter):
        nxt = c_i + b_i + sum(math.ceil(r / t_j) * c_j for c_j, t_j in hp_tasks)
        if math.isclose(nxt, r, abs_tol=1e-9):
            return nxt
        r = nxt
    raise AssertionError("RTA did not converge")


def fifo_page_faults(refs: list[int], frames: int) -> float:
    queue: list[int] = []
    faults = 0
    for page in refs:
        if page not in queue:
            faults += 1
            if len(queue) == frames:
                queue.pop(0)
            queue.append(page)
    return float(faults)


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "syscall_pct":
        freq_khz, lat_us = p
        return freq_khz * 1000.0 * lat_us / 1_000_000.0 * 100.0
    if family == "tlb_eat":
        levels, t_t, t_m, hit_rate = p
        return t_t + (1.0 + levels * (1.0 - hit_rate)) * t_m
    if family == "pf_eat":
        t_m, t_pf, p_pf = p
        return (1.0 - p_pf) * t_m + p_pf * t_pf
    if family == "liu_layland_pct":
        n = p[0]
        return n * (2.0 ** (1.0 / n) - 1.0) * 100.0
    if family == "ptp_offset":
        t1, t2, t3, t4 = p
        return ((t2 - t1) - (t4 - t3)) / 2.0
    if family == "ptp_delay":
        t1, t2, t3, t4 = p
        return ((t2 - t1) + (t4 - t3)) / 2.0
    if family == "tmr_2oo3_pct":
        prob = p[0]
        return (3.0 * (prob**2) * (1.0 - prob) + prob**3) * 100.0
    if family == "rta_3task":
        c1, t1, c2, t2, c3 = p
        return rta_wcrt(c3, 0.0, [(c1, t1), (c2, t2)])
    if family == "rta_2task_block":
        c1, t1, c2, b2 = p
        return rta_wcrt(c2, b2, [(c1, t1)])
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    ("osrd-1:syscall-cpu-fraction", "syscall_pct", [25.0, 1.60]),
    ("osrd-1:context-switch-overhead-pct", "exact", [(6.50 + 18.5) / 1000.0 * 100.0]),
    ("osrd-1:syscall-batch-speedup", "exact", [(16.0 * (1.50 + 0.25)) / (1.50 + 16.0 * 0.25)]),
    ("osrd-1:trap-frame-bandwidth-us", "exact", [1024.0 / 32000.0 + 0.468]),
    ("osrd-2:page-offset-bits", "exact", [(39.0 - 12.0) / 9.0]),
    ("osrd-2:sparse-multilevel-pt-kib", "exact", [(1 + 2 + 2 + 3) * 4.0]),
    ("osrd-2:pt-walk-latency-us", "exact", [0.002 + 5.0 * 0.080]),
    ("osrd-2:hugepage-tlb-reach-ratio", "exact", [2048.0 / 4.0]),
    ("osrd-3:tlb-eat-multilevel", "tlb_eat", [4.0, 0.002, 0.060, 0.980]),
    ("osrd-3:page-fault-eat-cliff", "pf_eat", [0.100, 200.0, 0.00200]),
    ("osrd-3:working-set-thrashing-pct", "exact", [(800.0 - 640.0) / 800.0 * 100.0]),
    (
        "osrd-3:fifo-vs-lru-fault-count",
        "exact",
        [fifo_page_faults([1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5], 4)],
    ),
    ("osrd-4:thread-stack-ram-budget", "exact", [12.0 * 24.0 + 16.0]),
    (
        "osrd-4:worst-case-call-stack-depth",
        "exact",
        [(256 + 384 + 512 + 320 + 448 + 192 + 288) * 1.25],
    ),
    ("osrd-4:cooperative-worst-wait-ms", "exact", [0.40 + 0.60 + 1.20 + 0.80 + 0.50]),
    ("osrd-4:process-vs-thread-spawn-speedup", "exact", [420.0 / 28.0]),
    ("osrd-5:spinlock-vs-mutex-crossover", "exact", [2.0 * 14.0]),
    ("osrd-5:spsc-ring-buffer-capacity", "exact", [float(2 ** math.ceil(math.log2(240 + 1)))]),
    ("osrd-5:spsc-ring-drain-time-ms", "exact", [240.0 / (16.0 - 4.0)]),
    ("osrd-5:false-sharing-padding-bytes", "exact", [2.0 * 64.0]),
    ("osrd-6:bankers-remaining-need", "exact", [(10.0 - 7.0) + 2.0]),
    ("osrd-6:lock-order-inversion-pairs", "exact", [float(math.comb(5, 2))]),
    ("osrd-6:backoff-livelock-collision-prob", "exact", [100.0 / 8.0]),
    ("osrd-7:rms-total-utilization", "exact", [(1.0 / 4.0 + 1.5 / 6.0 + 3.0 / 12.0) * 100.0]),
    ("osrd-7:liu-layland-bound-n3", "liu_layland_pct", [3.0]),
    ("osrd-7:exact-rta-wcrt-task3", "rta_3task", [1.0, 4.0, 2.0, 6.0, 2.5]),
    ("osrd-7:hyperbolic-bound-product", "exact", [1.25 * 1.25 * 1.28]),
    (
        "osrd-8:edf-headroom-utilization",
        "exact",
        [100.0 - (1.5 / 5.0 + 2.5 / 8.0 + 3.0 / 10.0) * 100.0],
    ),
    (
        "osrd-8:dbf-constrained-deadline",
        "exact",
        [(math.floor((10.0 - 4.0) / 6.0) + 1) * 2.0 + (math.floor((10.0 - 7.0) / 10.0) + 1) * 3.0],
    ),
    ("osrd-8:cbs-server-budget-ms", "exact", [0.12 * 25.0]),
    ("osrd-8:edf-hyperperiod-lcm", "exact", [float(math.lcm(4, 6, 15))]),
    ("osrd-9:rta-with-blocking-budget", "rta_2task_block", [1.2, 5.0, 2.0, 0.8]),
    ("osrd-9:unbounded-inversion-delay", "exact", [0.40 + 1.80 + 2.20 + 1.60]),
    ("osrd-9:pcp-blocking-bound", "exact", [max(0.45, 0.65)]),
    ("osrd-9:blocking-utilization-penalty", "exact", [1.20 / 8.00 * 100.0]),
    ("osrd-10:interrupt-latency-budget-us", "exact", [14.0 + 3.50 + 8.50 + 6.00]),
    (
        "osrd-10:dma-cpu-savings-pct",
        "exact",
        [50_000.0 * 4.0e-6 * 100.0 - 1000.0 * 5.0e-6 * 100.0],
    ),
    ("osrd-10:control-loop-jitter-us", "exact", [187.0 - 112.0]),
    ("osrd-10:wcet-measurement-vs-static-margin", "exact", [2.08 / 1.60]),
    ("osrd-11:group-commit-fsync-amortized", "exact", [400.0 / 16.0]),
    ("osrd-11:wal-write-amplification", "exact", [(4.00 + 1.00 + 4.00) / 4.00]),
    ("osrd-11:ssd-endurance-years", "exact", [(120.0 * 3000.0) / (2.0 * 0.010 * 3600.0)]),
    ("osrd-12:zero-copy-shm-speedup", "exact", [(250.0 + 10.0) / 6.50]),
    ("osrd-12:canfd-frame-airtime-us", "exact", [30.0 * 2.00 + 560.0 * 0.250]),
    ("osrd-12:canfd-bus-utilization-pct", "exact", [2000.0 * 200.0 / 1_000_000.0 * 100.0]),
    ("osrd-12:can-non-destructive-arbitration", "exact", [500.0 / 10.0]),
    ("osrd-13:ptp-offset-and-delay", "ptp_offset", [100.0, 128.0, 200.0, 204.0]),
    ("osrd-13:ptp-mean-path-delay", "ptp_delay", [100.0, 128.0, 200.0, 204.0]),
    ("osrd-13:asymmetric-path-offset-error", "exact", [abs(22.0 - 10.0) / 2.0]),
    ("osrd-13:oscillator-holdover-drift", "exact", [500.0 / 25.0]),
    ("osrd-14:raft-quorum-size", "exact", [2.0 * 2.0 + 1.0]),
    ("osrd-14:read-write-quorum-overlap", "exact", [7.0 - 5.0 + 1.0]),
    ("osrd-14:raft-election-timeout-ratio", "exact", [150.0 / 2.50]),
    ("osrd-15:lease-fencing-safety-margin", "exact", [500.0 - 48.0 - 2.0]),
    ("osrd-15:watchdog-fault-detection-time", "exact", [15.0 + 6.50]),
    ("osrd-15:windowed-watchdog-interval", "exact", [12.50 - 7.50]),
    ("osrd-15:tmr-2oo3-reliability-pct", "tmr_2oo3_pct", [0.900]),
    ("osrd-16:e2e-control-pipeline-budget-ms", "exact", [0.040 + 3.20 + 0.460 + 0.020 + 0.030]),
    ("osrd-16:e2e-deadline-margin-pct", "exact", [(5.00 - 3.75) / 5.00 * 100.0]),
    ("osrd-16:unpinned-fault-budget-breach-ms", "exact", [3.75 + 1.85]),
    ("osrd-16:coupled-blocking-and-failover-ms", "exact", [(150.0 + 1.50 + 3.50) / 5.00]),
]

VARIANT_CASES = [
    ("osrd-1:syscall-cpu-fraction", "q-02", "syscall_pct", [40.0, 1.75]),
    ("osrd-2:page-offset-bits", "q-02", "exact", [(48.0 - 12.0) / 9.0]),
    ("osrd-3:tlb-eat-multilevel", "q-02", "tlb_eat", [4.0, 0.002, 0.060, 0.950]),
    ("osrd-4:thread-stack-ram-budget", "q-02", "exact", [16.0 * 20.0 + 32.0]),
    ("osrd-5:spinlock-vs-mutex-crossover", "q-02", "exact", [2.0 * 9.50]),
    ("osrd-6:bankers-remaining-need", "q-02", "exact", [(12.0 - 8.0) + 3.0]),
    (
        "osrd-7:rms-total-utilization",
        "q-02",
        "exact",
        [(1.0 / 5.0 + 2.0 / 10.0 + 4.0 / 20.0) * 100.0],
    ),
    ("osrd-7:liu-layland-bound-n3", "q-02", "liu_layland_pct", [4.0]),
    (
        "osrd-8:edf-headroom-utilization",
        "q-02",
        "exact",
        [100.0 - (1.0 / 4.0 + 3.0 / 10.0 + 4.5 / 15.0) * 100.0],
    ),
    ("osrd-9:rta-with-blocking-budget", "q-02", "rta_2task_block", [1.5, 6.0, 2.5, 1.0]),
    ("osrd-10:interrupt-latency-budget-us", "q-02", "exact", [18.0 + 4.00 + 10.0 + 8.00]),
    ("osrd-11:group-commit-fsync-amortized", "q-02", "exact", [600.0 / 20.0]),
    ("osrd-12:zero-copy-shm-speedup", "q-02", "exact", [(500.0 + 20.0) / 6.50]),
    ("osrd-13:ptp-offset-and-delay", "q-02", "ptp_offset", [100.0, 136.0, 200.0, 208.0]),
    ("osrd-14:raft-quorum-size", "q-02", "exact", [2.0 * 3.0 + 1.0]),
    ("osrd-15:lease-fencing-safety-margin", "q-02", "exact", [400.0 - 38.0 - 2.0]),
    (
        "osrd-16:e2e-control-pipeline-budget-ms",
        "q-02",
        "exact",
        [0.050 + 3.80 + 0.500 + 0.020 + 0.030],
    ),
    ("osrd-16:e2e-deadline-margin-pct", "q-02", "exact", [(5.00 - 4.40) / 5.00 * 100.0]),
]

DI_CASES = [
    ("osrd-1:di-kpti-syscall-audit", "kpti_ratio", "exact", [1.350 / 0.450]),
    ("osrd-2:di-cow-fork-overhead-audit", "cow_time_ms", "exact", [0.25 * 1600.0 * 6.00 / 1000.0]),
    ("osrd-3:di-mlock-prefault-audit", "total_major_fault_us", "exact", [320.0 + 920.0]),
    (
        "osrd-4:di-stack-overflow-and-tcb-audit",
        "stack_highwater_pct",
        "exact",
        [6144.0 / 8192.0 * 100.0],
    ),
    ("osrd-5:di-spsc-throughput-and-ordering-audit", "padding_speedup", "exact", [0.240 / 0.030]),
    ("osrd-6:di-deadlock-rag-audit", "missed_cycles", "exact", [50.0 / 5.00]),
    ("osrd-7:di-rms-critical-instant-audit", "wcrt_ms", "rta_3task", [1.5, 5.0, 2.5, 8.0, 3.0]),
    ("osrd-8:di-edf-overload-domino-audit", "overload_excess_ms", "exact", [9.00 - 8.00]),
    ("osrd-9:di-pip-vs-pcp-chained-blocking-audit", "blocking_reduction_ms", "exact", [1.50 - 0.80]),
    ("osrd-10:di-wcet-cache-jitter-audit", "jitter_reduction_fold", "exact", [95.0 / 5.0]),
    ("osrd-11:di-crash-recovery-redo-audit", "recovery_time_ms", "exact", [120.0 / 15.0]),
    ("osrd-12:di-nagle-delayed-ack-audit", "latency_inflation_fold", "exact", [40.25 / 0.250]),
    ("osrd-13:di-vector-clock-causality-audit", "va_index0", "exact", [max(3, 1) + 1.0]),
    ("osrd-14:di-partition-availability-audit", "quorum_needed", "exact", [float(5 // 2 + 1)]),
    ("osrd-15:di-fencing-token-split-brain-audit", "epoch_gap", "exact", [44.0 - 41.0]),
    ("osrd-16:di-integrative-bottleneck-audit", "node_b_p999_ms", "exact", [3.75 + 4.20]),
]

STRUCTURED_QIDS = (
    "osrd-6:structured-deadlock-livelock-triage",
    "osrd-9:structured-priority-inversion-audit",
    "osrd-12:structured-ipc-bus-selection",
    "osrd-14:structured-raft-quorum-audit",
    "osrd-16:structured-integrative-os-audit",
)


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_and_outcomes_match_question_bank():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 16
    links = {o["id"]: set(o.get("course_outcome_ids", [])) for o in MANIFEST["lesson_objectives"]}
    outcomes = {o["id"] for o in MANIFEST["outcomes"]}
    listed_outcomes = set()
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]
        assessed_outcomes = {
            cid_out
            for qid in assessment["question_ids"]
            for oid in by_id[qid]["objective_ids"]
            for cid_out in links.get(oid, set())
        }
        claimed_outcomes = set(assessment["objective_ids"]) & outcomes
        assert claimed_outcomes == assessed_outcomes, assessment["id"]
        listed_outcomes |= claimed_outcomes
    assert listed_outcomes == outcomes


def test_package_structure_sources_objectives_id_lengths_and_scope():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Operating Systems, Real-Time Firmware & Distributed Lab Computing"
    assert MANIFEST["domain"] == "Computing"
    assert MANIFEST["level"] == "Year 3–4 / Graduate"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["content_origin"]["kind"] == "original"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["case_rubrics"] == "case-rubrics.json"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "programming",
        "algorithms-data-structures-scientific-software",
        "computer-architecture-embedded-systems",
        "embedded-systems",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 16
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 48
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert set(MANIFEST["learner_resources"]) == {
        "data/rtos-jitter-telemetry-synthetic.csv",
        "data/wal-fsync-quorum-telemetry-synthetic.csv",
    }

    # Strict PostgreSQL VARCHAR(100) ID-length guard (<= 85 characters everywhere)
    all_ids = (
        [MANIFEST["id"]]
        + [m["id"] for m in MANIFEST["modules"]]
        + [lesson["id"] for m in MANIFEST["modules"] for lesson in m["lessons"]]
        + [o["id"] for o in MANIFEST["outcomes"]]
        + [o["id"] for o in MANIFEST["lesson_objectives"]]
        + [a["id"] for a in MANIFEST["assessments"]]
        + list(BANK)
        + [c["id"] for c in CARDS]
        + [c["id"] for c in CASES]
    )
    for ident in all_ids:
        assert len(ident) <= 85, f"ID exceeds 85-character ceiling: {ident} ({len(ident)})"

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in MANIFEST["prerequisites"]["course_ids"]:
        assert f"`{prereq_id}`" in syllabus_text, prereq_id

    all_lo_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    assert all(
        o["course_outcome_ids"] and set(o["course_outcome_ids"]) <= outcome_ids
        for o in MANIFEST["lesson_objectives"]
    )

    lesson_ids = set()
    for idx, module in enumerate(MANIFEST["modules"], start=1):
        assert module["id"] == f"{CID}-module-{idx}"
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"osrd-{idx}"
        assert "*" not in lesson["worked_example"], lesson["id"]
        assert len(re.findall(r"\w+", lesson["worked_example"])) >= 35, lesson["id"]
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        for line in text.splitlines():
            if "$$" in line:
                assert line.strip() == "$$", (lesson["reading"], line)
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    # 120 practice items (>= 118), exact subtype breakdown, 0 unpracticed objectives
    assert len(BANK) == 120
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
        "file_upload": sum(q["type"] == "file_upload" for q in BANK.values()),
    } == {
        "numeric": 61,
        "symbolic": 2,
        "graph": 2,
        "single_choice": 16,
        "multiple_select": 16,
        "data_interpretation": 16,
        "structured": 5,
        "file_upload": 2,
    }
    assert len(NUM_CASES) == 61
    assert len(VARIANT_CASES) == 18
    assert len(DI_CASES) == 16
    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 18
    assert len({qid for qid, _ in variants}) == 18

    # Units, distractors, 4-criterion structured, file_upload units, near-100% guards
    near_100_checked = 0
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "structured":
            assert len(q["response_fields"]) == 4, q["id"]
            assert len(q["solution_spec"]["rubric"]) == 4, q["id"]
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                near_100_checked += 1
                assert spec["answer"] + spec["tolerance"] < 100.0, q["id"]
                resolved_base = resolve_variant(q, "base") if "randomization" in q else q
                assert not grade(resolved_base, AttemptRequest(response="100 %")).correct, q["id"]
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    near_100_checked += 1
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (q["id"], v["id"])
                    resolved_v = resolve_variant(q, v["id"])
                    assert not grade(resolved_v, AttemptRequest(response="100 %")).correct, (
                        q["id"],
                        v["id"],
                    )
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
        elif q["type"] == "file_upload":
            for chk in q["solution_spec"]["validation_spec"]["checks"]:
                parse_unit(chk["unit"])
        elif q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert var in q["prompt"], (q["id"], var)
    assert near_100_checked == 1

    # 80 cards (5 per lesson) with plain-text fronts, 6 zero-point Case Studio prompts
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
        assert "$" not in card["front"] and "\\" not in card["front"] and "*" not in card["front"]
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        "osrd:project-m1-timing",
        "osrd:project-m2-vm-concurrency",
        "osrd:project-m3-rtos-wcet",
        "osrd:project-m4-storage-distributed",
        "osrd:project-m5-safety-scope",
        "osrd:case",
    }
    for case in CASES:
        assert case["mode"] == "self-assessment"
        assert len(case["rubric"]) >= 3
        assert all(r["points"] == 0 for r in case["rubric"])

    # ContentRepository runtime verification (case studies + CSV learner resources)
    repo = ContentRepository(ROOT / "content")
    public_course = repo.course(CID)
    assert len(public_course.case_studies) == 6
    for rel_csv in MANIFEST["learner_resources"]:
        payload = repo.learner_resource(CID, rel_csv)
        assert len(payload) > 0 and b"\n" in payload

    # Source provenance: ONLY the 3 pre-registered link-only osrd-* IDs and all 3 used
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == VETTED_SOURCE_IDS
    for sid in sorted(used_sources):
        src = REGISTRY[sid]
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["imported_assets"] == [] and src["checksum"] is None

    # JSON schema validation
    q_schema = json.loads(
        (ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8")
    )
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

    # Non-safety-critical disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (
            COURSE / "assignments/autonomous-lab-os-timing-audit-project-guide.md"
        ).read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-operational",
        "non-safety-critical",
        "synthetic-original",
        "do-178c",
        "iec 62304",
        "iso 26262",
        "iec 61508",
        "hobby",
        "ai assistance",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero long float artifacts, zero CRLF (LF-only files), zero ](
    raw_exp_any_case = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk_json(obj, path_label: str) -> None:
        if isinstance(obj, str):
            assert not raw_exp_any_case.search(obj), (path_label, obj)
            assert not long_dec.search(obj), (path_label, obj)
        elif isinstance(obj, list):
            for i, x in enumerate(obj):
                walk_json(x, f"{path_label}[{i}]")
        elif isinstance(obj, dict):
            for k, v in obj.items():
                if k not in skip_keys:
                    walk_json(v, f"{path_label}.{k}")

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    for path in all_files:
        assert b"\r" not in path.read_bytes(), path
        if path.suffix in {".md", ".csv"}:
            text = path.read_text(encoding="utf-8")
            prose = "".join(p for p in code_span.split(text) if not code_span.fullmatch(p))
            assert not raw_exp_any_case.search(prose), path
            assert not long_dec.search(prose), path
            assert "](" not in text, path
        elif path.suffix == ".json":
            raw_json_text = path.read_text(encoding="utf-8")
            assert not long_dec.search(raw_json_text), path
            walk_json(json.loads(raw_json_text), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list[float]):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_recompute_and_grade(
    qid: str, vid: str, family: str, params: list[float]
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(
    qid: str, fid: str, family: str, params: list[float]
):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = f"{expected:.12g}"
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    bad_response = {**response, fid: format_numeric(wrong, spec["unit"])}
    assert not grade(item, AttemptRequest(response=bad_response)).correct, (qid, fid)


def test_choice_and_four_criterion_structured_items_grade():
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
                "osrd-3:symbolic-tlb-eat",
                "h * (t_t + t_m) + (1 - h) * (t_t + 2 * t_m)",
                "t_t + (1 + h) * t_m",
            ),
            (
                "osrd-13:symbolic-ptp-offset-delay",
                "(t2 - t1 + t3 - t4) / 2",
                "((t2 - t1) + (t4 - t3)) / 2",
            ),
        ],
        (
            "osrd-7:graph-rms-wcrt-vs-load",
            "osrd-11:graph-wal-fsync-latency-vs-batch",
        ),
        symbolic_points=2.0,
        graph_points=3.0,
    )
    extra_sym = [
        (
            "osrd-3:symbolic-tlb-eat",
            ["t_t + 2 * t_m - h * t_m", "h * (t_t + t_m) + (1 - h) * (t_t + 2 * t_m)"],
            ["t_t + h * t_m", "(2 - h) * t_t + t_m"],
            ["log(h) + t_t"],
        ),
        (
            "osrd-13:symbolic-ptp-offset-delay",
            ["(t2 + t3 - t1 - t4) / 2", "(t2 - t1) / 2 - (t4 - t3) / 2"],
            ["(t2 - t1) - (t4 - t3)", "((t1 - t2) - (t3 - t4)) / 2"],
            ["exp(t2 - t1)"],
        ),
    ]
    for qid, good_list, bad_list, disallowed in extra_sym:
        spec = BANK[qid]["solution_spec"]
        for expr in good_list:
            assert equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"])
        for expr in bad_list:
            assert not equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"])
        for bad_fn in disallowed:
            with pytest.raises(SymbolicExpressionError):
                equivalent(bad_fn, spec["expression"], spec["variables"], spec["assumptions"])


@pytest.mark.parametrize(
    "qid,csv_rel,key_col,metric_map",
    [
        (
            "osrd-10:upload-isr-dma-jitter-summary",
            "data/rtos-jitter-telemetry-synthetic.csv",
            "config",
            {"mean_latency_us": "latency_us", "mean_jitter_us": "jitter_us"},
        ),
        (
            "osrd-11:upload-wal-fsync-summary",
            "data/wal-fsync-quorum-telemetry-synthetic.csv",
            "mode",
            {"mean_commit_ms": "commit_ms", "mean_per_record_us": "per_record_us"},
        ),
    ],
)
def test_file_upload_items_and_synthetic_csv_datasets(
    qid: str, csv_rel: str, key_col: str, metric_map: dict[str, str]
):
    rows = load_csv(csv_rel)
    assert len(rows) == 12
    assert all(r["data_status"] == "synthetic-original" for r in rows)

    grouped: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        grouped.setdefault(row[key_col], []).append(row)

    item = BANK[qid]
    assert item["type"] == "file_upload"
    vspec = item["solution_spec"]["validation_spec"]
    columns = vspec["columns"]
    assert vspec["key_column"] == key_col

    summary_rows: dict[str, dict[str, float]] = {}
    for group_key, group_rows in grouped.items():
        summary_rows[group_key] = {"samples": float(len(group_rows))}
        for out_col, raw_col in metric_map.items():
            vals = [float(r[raw_col]) for r in group_rows]
            summary_rows[group_key][out_col] = sum(vals) / len(vals)

    # Every authored check must match the raw synthetic CSV aggregation exactly
    for chk in vspec["checks"]:
        expected = summary_rows[chk["row_id"]][chk["column"]]
        assert chk["answer"] == pytest.approx(expected, abs=max(chk["tolerance"], 1e-6)), (
            qid,
            chk["id"],
        )

    def encode_csv(table: dict[str, dict[str, float]]) -> dict[str, str]:
        lines = [",".join(columns)]
        for row_id, vals in table.items():
            line = [row_id] + [f"{vals[col]:.6g}" for col in columns if col != key_col]
            lines.append(",".join(line))
        payload = ("\n".join(lines) + "\n").encode("utf-8")
        return {"content_base64": base64.b64encode(payload).decode("ascii")}

    # 1. Exact CSV summary -> full credit
    full_res = grade(item, AttemptRequest(response=encode_csv(summary_rows)))
    assert full_res.correct is True
    assert full_res.score == pytest.approx(item["points"])
    assert full_res.feedback.diagnosis == "csv_results_complete"

    # 2. One mutated row -> partial credit
    first_key = next(iter(summary_rows))
    partial_table = {
        k: ({c: v + 500.0 for c, v in vals.items()} if k == first_key else dict(vals))
        for k, vals in summary_rows.items()
    }
    partial_res = grade(item, AttemptRequest(response=encode_csv(partial_table)))
    assert partial_res.correct is False
    assert 0 < partial_res.score < item["points"]
    assert partial_res.feedback.diagnosis == "csv_results_partial"

    # 3. All mutated rows -> zero credit
    wrong_table = {
        k: {c: v + 500.0 for c, v in vals.items()} for k, vals in summary_rows.items()
    }
    wrong_res = grade(item, AttemptRequest(response=encode_csv(wrong_table)))
    assert wrong_res.correct is False
    assert wrong_res.score == 0
    assert wrong_res.feedback.diagnosis == "csv_results_incorrect"

    # 4. Malformed upload -> zero credit
    bad_res = grade(item, AttemptRequest(response={"content_base64": "not-valid-base64!!!"}))
    assert bad_res.correct is False
    assert bad_res.score == 0
    assert bad_res.feedback.diagnosis == "malformed_upload"
