"""Algorithms, Data Structures, Concurrency & Scientific Software Engineering 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant/structured grading,
near-100% complement-scaled tolerance guards, and non-safety-critical DO-178C / IEC 62304 scope tests.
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
COURSE = ROOT / "content/courses/algorithms-data-structures-scientific-software"
CID = "algorithms-data-structures-scientific-software"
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

VETTED_SOURCE_IDS = {
    "adss-mit-6-006",
    "adss-mit-6-006-syl",
    "adss-mit-6-046j",
    "adss-mit-6-046j-syl",
    "adss-mit-6-172",
    "adss-mit-6-005",
    "adss-nist-dads",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    t_query = float(row["c_node_ms"]) * float(row["log2_N"])
    t_graph = float(row["c_edge_ms"]) * (float(row["E_edges"]) * float(row["log2_V"])) / 1000.0
    t_alg = t_query + t_graph
    u_frame = 100.0 * t_alg / float(row["T_frame_ms"])

    b_gb = float(row["B_GB_s"])
    intensity = float(row["I_op_B"])
    p_peak = float(row["P_peak_GFLOPS"])
    p_att = min(b_gb * intensity, p_peak)
    t_kern = 1000.0 * float(row["W_GFLOP"]) / p_att
    eta_roof = 100.0 * p_att / p_peak

    k_stage = float(row["k_stage"])
    t_span = float(row["T_span_ms"])
    p_cores = float(row["P_cores"])
    w_batch = k_stage * t_kern
    t_par = (w_batch - t_span) / p_cores + t_span
    t_e2e = t_alg + t_par
    eta_par = 100.0 * w_batch / (p_cores * t_par)

    k_hash = float(row["k_hash"])
    n_items = float(row["n_items"])
    m_bits = float(row["m_bits"])
    p_fp = 100.0 * ((1.0 - math.exp(-k_hash * n_items / m_bits)) ** k_hash)
    m_tot = m_bits / 8_000_000.0 + float(row["M_ws_MB"])

    c_tco = (
        float(row["C_hw_CU"])
        + float(row["C_eng_CU"])
        + float(row["C_ci_CU"])
        + float(row["C_lic_CU"])
    )
    rho_cov = float(row["rho_cov_pct"])

    failed: set[str] = set()
    if t_alg > 25.0 or u_frame > 65.0:
        failed.add("algorithmic_latency")
    if t_kern > 40.0 or eta_roof < 50.0:
        failed.add("roofline_memory")
    if t_e2e > 60.0 or eta_par < 45.0:
        failed.add("parallel_schedule")
    if p_fp > 1.00 or m_tot > 512.0:
        failed.add("probabilistic_memory")
    if c_tco > 900.0 or rho_cov < 90.0:
        failed.add("software_economics")

    return {
        "t_query_ms": t_query,
        "t_graph_ms": t_graph,
        "t_alg_ms": t_alg,
        "u_frame_pct": u_frame,
        "P_att_GFLOPS": p_att,
        "t_kern_ms": t_kern,
        "eta_roof_pct": eta_roof,
        "W_batch_ms": w_batch,
        "T_par_ms": t_par,
        "T_e2e_ms": t_e2e,
        "eta_par_pct": eta_par,
        "p_fp_pct": p_fp,
        "M_tot_MB": m_tot,
        "C_TCO_CU": c_tco,
        "rho_cov_pct": rho_cov,
    }, failed


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "log_base":
        return math.log(p[0], p[1])
    if family == "open_probes":
        return 1.0 / (1.0 - p[0])
    if family == "bloom_spec_pct":
        k_val, ratio = p
        return 100.0 * (1.0 - (1.0 - math.exp(-k_val / ratio)) ** k_val)
    if family == "bloom_fp_pct":
        k_val, n_val, m_val = p
        return 100.0 * ((1.0 - math.exp(-k_val * n_val / m_val)) ** k_val)
    if family == "lsh_prob_pct":
        s_val, r_val, b_val = p
        return 100.0 * (1.0 - (1.0 - s_val**r_val) ** b_val)
    if family == "brent_ms":
        t1, tinf, cores = p
        return (t1 - tinf) / cores + tinf
    if family == "detect_pct":
        prob, trials = p
        return 100.0 * (1.0 - (1.0 - prob) ** trials)
    if family == "case_latency":
        a_hash, b_lock, x_k, cores = p
        return a_hash * (x_k**2) + b_lock * cores
    if family == "rpipe1_unblocked_e2e":
        intensity = p[0]
        p_att = min(40.0 * intensity, 320.0)
        t_kern = 1000.0 * 4.80 / p_att
        w_batch = 4.0 * t_kern
        t_par = (w_batch - 16.0) / 4.0 + 16.0
        return 18.0 + t_par
    raise AssertionError(f"Unknown calc family: {family}")


REH_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
CAND_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
M_R1, _ = eval_capstone_row(REH_MAP["R_PIPE_1"])
M_R2, _ = eval_capstone_row(REH_MAP["R_PIPE_2"])
M_P1, _ = eval_capstone_row(CAND_MAP["P_PIPE_1"])
M_P2, _ = eval_capstone_row(CAND_MAP["P_PIPE_2"])

NUM_CASES = [
    (f"{CID}-1:master-theorem-critical-exponent", "log_base", [8.0, 2.0]),
    (f"{CID}-1:akra-bazzi-exponent-root", "exact", [1.0]),
    (f"{CID}-1:strassen-crossover-speedup", "exact", [(8.0 / 7.0) ** 6]),
    (f"{CID}-1:word-ram-sorting-comparisons", "exact", [math.log2(math.factorial(8))]),
    (f"{CID}-2:dynamic-array-amortized-cost", "exact", [31.0]),
    (f"{CID}-2:open-addressing-successful-probes", "open_probes", [0.800]),
    (f"{CID}-2:chaining-expected-lookup-cost", "exact", [4.0]),
    (f"{CID}-2:table-shrink-hysteresis-potential", "exact", [25.0]),
    (f"{CID}-3:d-ary-heap-height", "log_base", [1024.0, 4.0]),
    (f"{CID}-3:floyd-build-heap-work-bound", "exact", [5000.0]),
    (f"{CID}-3:median-of-medians-guaranteed-fraction", "exact", [70.0]),
    (f"{CID}-3:d-ary-extract-min-vs-decrease-key", "exact", [24.0]),
    (f"{CID}-4:b-tree-height-io-bound", "log_base", [125000.0, 50.0]),
    (f"{CID}-4:avl-min-nodes-fibonacci", "exact", [33.0]),
    (f"{CID}-4:red-black-max-height", "exact", [20.0]),
    (f"{CID}-4:external-merge-sort-io-passes", "log_base", [64.0, 4.0]),
    (f"{CID}-5:kd-tree-orthogonal-range-bound", "exact", [64000.0 ** (2.0 / 3.0)]),
    (f"{CID}-5:bvh-sah-split-cost", "exact", [15.0]),
    (f"{CID}-5:quadtree-depth-from-spread", "log_base", [1024.0, 2.0]),
    (f"{CID}-5:bvh-pruning-rejection-pct", "exact", [96.80]),
    (f"{CID}-6:adjacency-matrix-vs-list-ratio", "exact", [100.0]),
    (f"{CID}-6:mst-edge-count-and-weight", "exact", [12.0]),
    (f"{CID}-6:tarjan-scc-condensation-edges", "exact", [500.0]),
    (f"{CID}-6:kruskal-cut-property-margin", "exact", [16.0]),
    (f"{CID}-7:dijkstra-binary-heap-ops", "exact", [51200.0]),
    (f"{CID}-7:bellman-ford-relaxations", "exact", [6000.0]),
    (f"{CID}-7:astar-admissible-f-score", "exact", [11.50]),
    (f"{CID}-7:weighted-astar-suboptimality-bound", "exact", [20.0]),
    (f"{CID}-8:needleman-wunsch-score", "exact", [4.0]),
    (f"{CID}-8:smith-waterman-local-score", "exact", [6.0]),
    (f"{CID}-8:hirschberg-space-reduction", "exact", [2000.0]),
    (f"{CID}-8:affine-gap-penalty", "exact", [12.0]),
    (f"{CID}-9:max-flow-min-cut-value", "exact", [17.0]),
    (f"{CID}-9:edmonds-karp-augmentations-bound", "exact", [450.0]),
    (f"{CID}-9:bipartite-matching-konig-cover", "exact", [16.0]),
    (f"{CID}-9:dinic-unit-capacity-bound", "exact", [50000.0]),
    (f"{CID}-10:bloom-filter-optimal-k", "exact", [10.0 * math.log(2.0)]),
    (f"{CID}-10:bloom-filter-specificity-pct", "bloom_spec_pct", [7.0, 10.0]),
    (f"{CID}-10:count-min-sketch-width", "exact", [float(math.ceil(math.e / 0.0100))]),
    (f"{CID}-10:lsh-s-curve-candidate-prob", "lsh_prob_pct", [0.500, 2.0, 4.0]),
    (f"{CID}-11:roofline-ridge-point", "exact", [8.0]),
    (f"{CID}-11:blocked-matmul-intensity", "exact", [8.0]),
    (f"{CID}-11:cache-hit-rate-amat-pct", "exact", [96.875]),
    (f"{CID}-11:simd-avx2-lane-speedup", "exact", [40.0]),
    (f"{CID}-12:brent-work-span-upper-bound", "brent_ms", [96.0, 16.0, 8.0]),
    (f"{CID}-12:amdahl-speedup-ceiling", "exact", [4.0]),
    (f"{CID}-12:gustafson-scaled-speedup", "exact", [19.05]),
    (f"{CID}-12:parallel-prefix-span-depth", "exact", [20.0]),
    (f"{CID}-13:lab-asymptotic-a4-pred", "exact", [56.0]),
    (f"{CID}-13:lab-roofline-r4-pred", "exact", [240.0]),
    (f"{CID}-14:oss-stack-amortized-cost", "exact", [200.0]),
    (f"{CID}-14:property-test-bug-detection-pct", "detect_pct", [0.030, 100.0]),
    (f"{CID}-15:capstone-rpipe1-e2e-latency", "exact", [M_R1["T_e2e_ms"]]),
    (f"{CID}-15:capstone-rpipe2-tco", "exact", [M_R2["C_TCO_CU"]]),
    (f"{CID}-16:synthesis-unblocked-e2e-cascade", "rpipe1_unblocked_e2e", [2.5]),
    (f"{CID}-16:synthesis-graph-density-surge-e2e", "exact", [64.0]),
    (f"{CID}-17:case-m1-scaled-batch-latency", "case_latency", [6.00, 1.00, 3.00, 4.0]),
    (f"{CID}-17:case-race-detection-200-pct", "detect_pct", [0.020, 200.0]),
]

VARIANT_CASES = [
    (f"{CID}-1:master-theorem-critical-exponent", "q-02", "log_base", [9.0, 3.0]),
    (f"{CID}-2:dynamic-array-amortized-cost", "q-02", "exact", [63.0]),
    (f"{CID}-3:d-ary-heap-height", "q-02", "log_base", [4096.0, 8.0]),
    (f"{CID}-4:b-tree-height-io-bound", "q-02", "log_base", [100_000_000.0, 100.0]),
    (f"{CID}-5:kd-tree-orthogonal-range-bound", "q-02", "exact", [400.0]),
    (f"{CID}-6:adjacency-matrix-vs-list-ratio", "q-02", "exact", [50.0]),
    (f"{CID}-7:dijkstra-binary-heap-ops", "q-02", "exact", [27648.0]),
    (f"{CID}-8:needleman-wunsch-score", "q-02", "exact", [13.0]),
    (f"{CID}-9:max-flow-min-cut-value", "q-02", "exact", [15.0]),
    (f"{CID}-10:bloom-filter-optimal-k", "q-02", "exact", [16.0 * math.log(2.0)]),
    (f"{CID}-11:roofline-ridge-point", "q-02", "exact", [12.0]),
    (f"{CID}-12:brent-work-span-upper-bound", "q-02", "brent_ms", [120.0, 12.0, 9.0]),
    (f"{CID}-13:lab-asymptotic-a4-pred", "q-02", "exact", [256.0]),
    (f"{CID}-14:oss-stack-amortized-cost", "q-02", "exact", [80.0]),
    (f"{CID}-15:capstone-rpipe1-e2e-latency", "q-02", "exact", [M_P2["T_e2e_ms"]]),
    (f"{CID}-16:synthesis-unblocked-e2e-cascade", "q-02", "rpipe1_unblocked_e2e", [3.2]),
    (f"{CID}-17:case-m1-scaled-batch-latency", "q-02", "case_latency", [6.00, 1.00, 2.50, 4.0]),
]

DI_CASES = [
    (f"{CID}-1:di-recurrence-tree-and-master-audit", "work_ms", "exact", [20.48]),
    (f"{CID}-2:di-hash-load-factor-and-potential-audit", "probe_ratio", "exact", [5.0]),
    (f"{CID}-3:di-heap-selection-and-dijkstra-branching-audit", "opt_d", "exact", [16.0]),
    (f"{CID}-4:di-external-io-and-rotation-audit", "io_latency_ms", "exact", [0.500]),
    (f"{CID}-5:di-spatial-curse-and-bvh-audit", "kdtree_leaf_visits", "exact", [50.0]),
    (f"{CID}-6:di-topo-scc-mst-audit", "dag_critical_levels", "exact", [16.0]),
    (f"{CID}-7:di-shortest-path-admissibility-audit", "dijkstra_neg_error", "exact", [2.0]),
    (f"{CID}-8:di-sequence-alignment-and-dp-audit", "dp_cell_time_ms", "exact", [8.0]),
    (f"{CID}-9:di-flow-residual-and-matching-audit", "residual_cap", "exact", [7.0]),
    (f"{CID}-10:di-hyperloglog-and-bloom-audit", "hll_rse_pct", "exact", [3.25]),
    (f"{CID}-11:di-cache-oblivious-and-aos-soa-audit", "spatial_hit_pct", "exact", [93.75]),
    (f"{CID}-12:di-work-span-and-lockfree-audit", "max_parallelism", "exact", [6.0]),
    (f"{CID}-13:lab-dag-d4-d6-audit", "d4_makespan_ms", "brent_ms", [96.0, 16.0, 5.0]),
    (f"{CID}-14:di-oss-vs-proprietary-breakeven-audit", "n_breakeven", "exact", [4.0]),
    (f"{CID}-15:capstone-ppipe1-latency-and-ppipe3-audit", "ppipe1_e2e_ms", "exact", [M_P1["T_e2e_ms"]]),
    (
        f"{CID}-16:synthesis-bloom-overload-audit",
        "bloom_fp_2x_pct",
        "bloom_fp_pct",
        [7.0, 16_000_000.0, 80_000_000.0],
    ),
    (
        f"{CID}-17:case-probe-discrimination-snr",
        "snr_probe_a",
        "exact",
        [
            abs(
                calc("case_latency", [6.00, 1.00, 3.00, 4.0])
                - calc("case_latency", [1.00, 6.00, 3.00, 4.0])
            )
            / 0.250
        ],
    ),
]

STRUCTURED_QIDS = (
    f"{CID}-13:lab-reconciliation-structured",
    f"{CID}-14:oss-software-engineering-structured",
    f"{CID}-15:capstone-audit-structured",
    f"{CID}-16:synthesis-coupling-structured",
    f"{CID}-17:case-identifiability-structured",
)


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_and_outcomes_match_question_bank():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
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


def test_package_structure_sources_objectives_and_non_safety_critical_scope():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "Algorithms, Data Structures, Concurrency & Scientific Software Engineering"
    )
    assert MANIFEST["domain"] == "Computing"
    assert MANIFEST["level"] == "Year 3"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "programming",
        "linear-algebra",
        "statistics",
        "numerical-methods",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "calculus-2",
        "calculus-3",
        "embedded-systems",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    expected_resources = {
        "labs/asymptotic-scaling-benchmark-synthetic.csv",
        "labs/cache-blocked-roofline-synthetic.csv",
        "labs/dag-parallel-scheduler-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    }
    assert set(MANIFEST["learner_resources"]) == expected_resources

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in (
        "programming",
        "linear-algebra",
        "statistics",
        "numerical-methods",
        "calculus-2",
        "calculus-3",
        "embedded-systems",
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    assert len(all_files) == 30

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
        assert "*" not in lesson["worked_example"], lesson["id"]
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        if (
            lesson["reading"].startswith("assignments/")
            and "capstone project guide:" in lesson["title"].lower()
        ):
            guides.append(lesson)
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

    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/capstone-scientific-pipeline-audit-guide.md"
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert guides[0]["id"] in week13["lesson_ids"]

    # 118 practice items, exact breakdown, 0 unpracticed objectives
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

    # Units, distractors, 4-criterion structured check, and near-100% complement-scaled % guards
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
                    if f["unit"] == "%" and f["answer"] > 90.0:
                        near_100_checked += 1
                        assert f["answer"] + f["tolerance"] < 100.0, (q["id"], f["id"])
                        resp_100 = {
                            other["id"]: ("100 %" if other["id"] == f["id"] else str(other["answer"]))
                            for other in q["solution_spec"]["field_specs"]
                        }
                        assert not grade(q, AttemptRequest(response=resp_100)).correct, (
                            q["id"],
                            f["id"],
                        )
        elif q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert var in q["prompt"], (q["id"], var)
    assert near_100_checked == 6

    # 80 cards with plain-text fronts, 6 Case Studio prompts
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
        assert "$" not in card["front"] and "\\" not in card["front"] and "*" not in card["front"]
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }

    # Source provenance: ONLY the 7 vetted link-only adss-* IDs and all 7 used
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

    # Non-safety-critical disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-scientific-pipeline-audit-guide.md").read_text(
            encoding="utf-8"
        )
        + "\n"
        + (
            COURSE / "modules/16-case-analysis-adversarial-inputs-race-audits-and-safety-boundaries.md"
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
    # Negative out-of-tolerance perturbation check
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
                f"{CID}-2:symbolic-open-addressing-probe-bound",
                "1 / (1 - n / m)",
                "m / (m + n)",
            ),
            (
                f"{CID}-12:symbolic-amdahl-speedup",
                "1 / ((1 - f) + f / P)",
                "1 / (f + (1 - f) / P)",
            ),
        ],
        (
            f"{CID}-5:graph-bvh-query-visits-vs-logn",
            f"{CID}-11:graph-roofline-attained-vs-intensity",
        ),
        symbolic_points=2.0,
        graph_points=3.0,
    )
    extra_sym = [
        (
            f"{CID}-2:symbolic-open-addressing-probe-bound",
            ["1 / (1 - n / m)", "m / (m - n)"],
            ["n / (m - n)", "(m + n) / m"],
            ["log(m / n)"],
        ),
        (
            f"{CID}-12:symbolic-amdahl-speedup",
            ["P / (P - P * f + f)", "1 / (1 - f + f / P)"],
            ["f * P", "P / (1 - f)"],
            ["exp(f * P)"],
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


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. Asymptotic Scaling CSV
    asym = {r["run_id"]: r for r in load_csv("labs/asymptotic-scaling-benchmark-synthetic.csv")}
    assert len(asym) == 6
    assert all(r["data_status"] == "synthetic-original" for r in asym.values())
    assert asym["A4"]["t_ms"] == "" and asym["A4"]["ops_ratio"] == ""
    for rid in ("A1", "A2", "A3", "A5"):
        row = asym[rid]
        n_keys = float(row["n_keys"])
        log2_n = float(row["log2_n"])
        work = n_keys * log2_n / 1024.0
        assert float(row["work_ksteps"]) == pytest.approx(work, abs=1e-3), rid
        assert float(row["t_ms"]) == pytest.approx(0.250 * work, abs=1e-3), rid
        assert float(row["ops_ratio"]) == pytest.approx(1.000, abs=1e-3), rid
    a6 = asym["A6"]
    assert a6["mode"] == "adversarial_sorted_pivot"
    assert float(a6["t_ms"]) == pytest.approx(16.0 * float(asym["A3"]["t_ms"]), abs=1e-3)
    assert float(a6["ops_ratio"]) == pytest.approx(16.0, abs=1e-3)

    # 2. Cache-Blocked Roofline CSV
    roof = {r["run_id"]: r for r in load_csv("labs/cache-blocked-roofline-synthetic.csv")}
    assert len(roof) == 6
    assert all(r["data_status"] == "synthetic-original" for r in roof.values())
    assert roof["R4"]["perf_gflops"] == "" and roof["R4"]["bandwidth_eff_pct"] == ""
    for rid in ("R1", "R2", "R3", "R5"):
        row = roof[rid]
        intensity = float(row["intensity_op_per_byte"])
        p_att = min(40.0 * intensity, 320.0)
        bw_eff = 100.0 * p_att / (40.0 * intensity)
        assert float(row["perf_gflops"]) == pytest.approx(p_att, abs=1e-2), rid
        assert float(row["bandwidth_eff_pct"]) == pytest.approx(bw_eff, abs=2e-2), rid
    r6 = roof["R6"]
    assert r6["layout_mode"] == "strided_thrashing"
    assert float(r6["perf_gflops"]) == pytest.approx(28.00, abs=1e-2)
    assert float(r6["perf_gflops"]) < 0.25 * float(roof["R3"]["perf_gflops"])
    assert float(r6["bandwidth_eff_pct"]) == pytest.approx(17.50, abs=1e-2)

    # 3. Autonomous-Lab DAG Scheduler CSV
    dag = {r["run_id"]: r for r in load_csv("labs/dag-parallel-scheduler-synthetic.csv")}
    assert len(dag) == 6
    assert all(r["data_status"] == "synthetic-original" for r in dag.values())
    assert dag["D4"]["t_makespan_ms"] == "" and dag["D4"]["speedup"] == ""
    for rid in ("D1", "D2", "D3", "D5"):
        row = dag[rid]
        cores = float(row["cores_P"])
        t_p = calc("brent_ms", [96.0, 16.0, cores])
        assert float(row["t_makespan_ms"]) == pytest.approx(t_p, abs=1e-2), rid
        assert float(row["speedup"]) == pytest.approx(96.0 / t_p, abs=2e-3), rid
    d6 = dag["D6"]
    assert d6["sync_mode"] == "global_mutex_false_sharing"
    assert float(d6["t_makespan_ms"]) == pytest.approx(72.00, abs=1e-2)
    assert float(d6["t_makespan_ms"]) == pytest.approx(3.0 * float(dag["D5"]["t_makespan_ms"]), abs=1e-2)


def test_capstone_rehearsal_and_candidates_match_worked_example():
    assert set(REH_MAP) == {"R_PIPE_1", "R_PIPE_2"}
    assert all(r["data_status"] == "synthetic-original" for r in REH_MAP.values())
    m1, f1 = eval_capstone_row(REH_MAP["R_PIPE_1"])
    assert f1 == set()
    assert m1["t_alg_ms"] == pytest.approx(18.00, abs=0.01)
    assert m1["u_frame_pct"] == pytest.approx(45.0, abs=0.05)
    assert m1["t_kern_ms"] == pytest.approx(24.00, abs=0.01)
    assert m1["eta_roof_pct"] == pytest.approx(62.5, abs=0.05)
    assert m1["T_e2e_ms"] == pytest.approx(54.00, abs=0.01)
    assert m1["eta_par_pct"] == pytest.approx(66.67, abs=0.02)
    assert m1["p_fp_pct"] == pytest.approx(0.8194, abs=0.001)
    assert m1["M_tot_MB"] == pytest.approx(330.0, abs=0.05)
    assert m1["C_TCO_CU"] == pytest.approx(780.0, abs=0.1)
    assert m1["rho_cov_pct"] == pytest.approx(94.0, abs=0.05)

    m2, f2 = eval_capstone_row(REH_MAP["R_PIPE_2"])
    assert f2 == {
        "algorithmic_latency",
        "roofline_memory",
        "parallel_schedule",
        "software_economics",
    }
    assert m2["t_alg_ms"] == pytest.approx(28.00, abs=0.01)
    assert m2["t_kern_ms"] == pytest.approx(50.00, abs=0.01)
    assert m2["T_e2e_ms"] == pytest.approx(93.00, abs=0.01)
    assert m2["p_fp_pct"] == pytest.approx(0.9431, abs=0.001)
    assert m2["C_TCO_CU"] == pytest.approx(1020.0, abs=0.1)

    assert set(CAND_MAP) == {"P_PIPE_1", "P_PIPE_2", "P_PIPE_3", "P_PIPE_4"}
    assert all(r["data_status"] == "synthetic-original" for r in CAND_MAP.values())
    expected_fails = {
        "P_PIPE_1": {"algorithmic_latency", "roofline_memory", "parallel_schedule"},
        "P_PIPE_2": set(),
        "P_PIPE_3": {"probabilistic_memory", "software_economics"},
        "P_PIPE_4": {"parallel_schedule", "probabilistic_memory", "software_economics"},
    }
    for cid_key, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(CAND_MAP[cid_key])
        assert failed == exp, (cid_key, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "18.00",
        "24.00",
        "54.00",
        "66.67",
        "0.8194",
        "780.0",
        "28.00",
        "50.00",
        "93.00",
        "1020.0",
        "63.30",
        "46.50",
        "4.6648",
        "28.74",
        "530.0",
        "1010.0",
    ):
        assert token in worked, token
