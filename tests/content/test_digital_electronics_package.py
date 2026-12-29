"""Digital Logic and Computer Interfaces 0.4.0 package validation, provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
import json
import math
import re
from itertools import combinations
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from tests.content._symbolic_graph_helpers import assert_structured_rubric_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/digital-electronics"
CID = "digital-electronics"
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

SEC_PER_YR = 3.1536e7
MTBF_T0_S = 1.0e-10
MTBF_TAU_S = 0.20e-9
SYNC_T_SU_NS = 0.20
F_DATA_HZ = 1.0e7


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_interface_candidate(row: dict[str, str]) -> dict[str, float]:
    nm_h = float(row["v_oh_v"]) - float(row["v_ih_v"])
    nm_l = float(row["v_il_v"]) - float(row["v_ol_v"])
    nm_min = min(nm_h, nm_l)
    t_clk_min = (
        float(row["t_pcq_ns"])
        + float(row["t_pd_logic_ns"])
        + float(row["t_su_ns"])
        - float(row["t_skew_ns"])
    )
    f_max = 1000.0 / t_clk_min
    hold_slack = (
        float(row["t_ccq_ns"])
        + float(row["t_cd_logic_ns"])
        - (float(row["t_h_ns"]) + float(row["t_skew_ns"]))
    )
    p_tot = (
        float(row["alpha_act"])
        * float(row["c_eff_pf"])
        * (float(row["v_dd_v"]) ** 2)
        * float(row["f_op_mhz"])
        * 1.0e-3
        + float(row["p_leak_mw"])
    )
    t_r_ns = 1000.0 / float(row["f_op_mhz"]) - SYNC_T_SU_NS
    mtbf_yr = math.exp((t_r_ns * 1.0e-9) / MTBF_TAU_S) / (
        MTBF_T0_S * (float(row["f_op_mhz"]) * 1.0e6) * F_DATA_HZ * SEC_PER_YR
    )
    return {
        "nm_h": nm_h,
        "nm_l": nm_l,
        "nm_min": nm_min,
        "f_max": f_max,
        "hold_slack": hold_slack,
        "p_tot": p_tot,
        "mtbf_yr": mtbf_yr,
    }


def qm_min_literals_exact(n_vars: int, on_set: list[int]) -> int:
    cubes = {(m, 0) for m in on_set}
    pis: set[tuple[int, int]] = set()
    while cubes:
        next_cubes: set[tuple[int, int]] = set()
        used: set[tuple[int, int]] = set()
        cube_list = list(cubes)
        for i in range(len(cube_list)):
            for j in range(i + 1, len(cube_list)):
                b1, m1 = cube_list[i]
                b2, m2 = cube_list[j]
                if m1 == m2:
                    diff = b1 ^ b2
                    if diff and (diff & (diff - 1)) == 0:
                        next_cubes.add((b1 & ~diff, m1 | diff))
                        used.add(cube_list[i])
                        used.add(cube_list[j])
        pis |= cubes - used
        cubes = next_cubes
    pi_list = sorted(pis)
    best: int | None = None
    for k in range(1, len(pi_list) + 1):
        for comb in combinations(pi_list, k):
            if all(any((m & ~mask) == (b & ~mask) for b, mask in comb) for m in on_set):
                cost = sum(n_vars - bin(mask).count("1") for _, mask in comb)
                if best is None or cost < best:
                    best = cost
        if best is not None:
            break
    assert best is not None
    return best


def minimize_moore_states(outputs: list[int], transitions: list[tuple[int, int]]) -> int:
    part = {s: outputs[s] for s in range(len(outputs))}
    while True:
        sigs = {
            s: (part[s], part[transitions[s][0]], part[transitions[s][1]])
            for s in range(len(outputs))
        }
        uniq = sorted(set(sigs.values()))
        new_part = {s: uniq.index(sigs[s]) for s in range(len(outputs))}
        if len(set(new_part.values())) == len(set(part.values())):
            return len(set(part.values()))
        part = new_part


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/digital-timing-cdc-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/digital-interface-rehearsal.csv")}

    minterms_l2 = [
        i
        for i in range(8)
        if ((i >> 2) & (~(i >> 1) & 1)) or (((i >> 1) & 1) & (i & 1))
    ]
    sqrt_ratio4 = 1.0 / math.sqrt(2.25)
    vm4 = (0.40 + sqrt_ratio4 * (1.80 - 0.40)) / (1.0 + sqrt_ratio4)

    tphl5 = math.log(2.0) * 1500.0 * 80.0e-15 * 1.0e12
    pdyn5 = 0.20 * 80.0e-15 * (1.20**2) * 250.0e6 * 1.0e6

    mtbf8 = math.exp(2.95 / 0.18) / (1.2e-10 * 2.0e8 * 5.0e6)
    tclk9 = 0.45 + 5.40 + 0.35 + 0.20 - 0.25
    hold9 = 0.25 + 0.55 - (0.30 + 0.25)

    de03 = traces["DE03"]
    de03_su = (
        float(de03["t_clk_ns"])
        + float(de03["t_skew_ns"])
        - (float(de03["t_pcq_ns"]) + float(de03["t_pd_logic_ns"]) + float(de03["t_su_ns"]))
    )
    de06 = traces["DE06"]
    de06_mtbf = math.exp(float(de06["cdc_t_res_ns"]) / float(de06["cdc_tau_ns"])) / (
        (float(de06["cdc_t0_ns"]) * 1.0e-9)
        * (float(de06["cdc_f_clk_mhz"]) * 1.0e6)
        * (float(de06["cdc_f_data_mhz"]) * 1.0e6)
        * SEC_PER_YR
    )

    mtbf14_2flop = math.exp(4.80 / 0.18) / (1.0e-10 * 2.0e8 * 2.0e7)
    r1m = eval_interface_candidate(reh["R_DIG_1"])
    p_tot16_2 = 0.30 * 50.0 * (1.20**2) * 80.0 * 1.0e-3 + 1.20
    tau17 = (5.00 - 4.00) / math.log((14841.0 * 193.0) / (100.0 * 240.0))

    sqnr1 = 20.0 * 10.0 * math.log10(2.0) + 10.0 * math.log10(1.5)
    self_dual2 = float(2 ** (2**3))
    qm_cyclic3 = float(qm_min_literals_exact(4, [0, 1, 5, 6, 7, 8, 10, 14]))
    vil4 = (3.0 * 1.80 + 2.0 * 0.36) / 8.0
    g5 = 1.0 * (4.0 / 3.0) * (5.0 / 3.0) * (4.0 / 3.0)
    dmin5 = 4.0 * ((g5 * 3.0 * 27.0) ** 0.25) + (1.0 + 2.0 + 2.0 + 2.0)
    pcont6 = 16.0 * 50.0e6 * ((1.80**2) / (120.0 + 80.0)) * 0.60e-9 * 1.0e3
    speedup7 = (0.25 + 63.0 * 0.35 + 0.30) / (0.25 + (2.0 * 3.0 - 1.0) * 0.45 + 0.20)
    tau8 = 18.0e-15 / 120.0e-6
    tres8 = tau8 * math.log(100.0 * SEC_PER_YR * 1.0e-10 * 250.0e6 * 4.0e6) * 1.0e9
    delta9 = min((4.60 - 3.20) / 2.0, 0.20 + 0.55 - 0.25)
    fmax9 = 1000.0 / (0.40 + 4.60 + 0.30 + 0.10 - delta9)
    moore10 = float(
        minimize_moore_states(
            [0, 0, 0, 0, 1, 1],
            [(1, 2), (4, 0), (5, 0), (0, 2), (0, 1), (0, 2)],
        )
    )
    dv_read11 = (1.20 - 0.30) * (1.0 - math.sqrt(2.0 / (2.0 + 1.0)))
    fpipe12 = 1000.0 / (12.00 / 4.0 + 0.50)

    return {
        f"{CID}-1:twos-comp-min": (-(2**9), ""),
        f"{CID}-1:fixed-point-value": (0b10110110 / 16.0, ""),
        f"{CID}-1:qformat-sqnr-db": (sqnr1, ""),
        f"{CID}-2:minterm-count": (16 - 5, ""),
        f"{CID}-2:sop-minterm-sum": (sum(minterms_l2), ""),
        f"{CID}-2:self-dual-4var-count": (self_dual2, ""),
        f"{CID}-3:kmap-min-literals": (4.0, ""),
        f"{CID}-3:qm-merge-vars": (2**3, ""),
        f"{CID}-3:qm-cyclic-min-literals": (qm_cyclic3, ""),
        f"{CID}-4:inverter-vm": (vm4, "V"),
        f"{CID}-4:nor3-pmos-width": (3.0 * 2.25, ""),
        f"{CID}-4:cmos-vil-matched-v": (vil4, "V"),
        f"{CID}-5:rc-prop-delay-ps": (tphl5, ""),
        f"{CID}-5:dynamic-power-uw": (pdyn5, ""),
        f"{CID}-5:logical-effort-path-delay": (dmin5, ""),
        f"{CID}-6:barrel-shifter-delay": (0.25 + 5 * 0.18, ""),
        f"{CID}-6:decoder-4to16-count": (5.0, ""),
        f"{CID}-6:tristate-contention-power-mw": (pcont6, ""),
        f"{CID}-7:rca-16bit-delay": (0.25 + 15 * 0.35 + 0.30, ""),
        f"{CID}-7:cla-16bit-delay": (0.25 + 3 * 0.45 + 0.20, ""),
        f"{CID}-7:cla-64bit-speedup": (speedup7, ""),
        f"{CID}-8:single-flop-mtbf": (mtbf8, ""),
        f"{CID}-8:aperture-width": (0.28 + 0.17, ""),
        f"{CID}-8:metastability-min-tres-ns": (tres8, ""),
        f"{CID}-9:sync-fmax-mhz": (1000.0 / tclk9, ""),
        f"{CID}-9:hold-slack-ns": (hold9, ""),
        f"{CID}-9:useful-skew-fmax-mhz": (fmax9, ""),
        f"{CID}-10:binary-unused-states": ((2**4) - 11, ""),
        f"{CID}-10:moore-internal-fmax": (1000.0 / (0.35 + 1.80 + 0.25), ""),
        f"{CID}-10:moore-min-states": (moore10, ""),
        f"{CID}-11:ripple-counter-fmax": (1000.0 / (8 * 0.35 + 0.25), ""),
        f"{CID}-11:lfsr-cycle-length": ((2**7) - 1, ""),
        f"{CID}-11:sram-read-disturb-v": (dv_read11, "V"),
        f"{CID}-12:uart-efficiency-pct": (100.0 * 8.0 / 11.0, ""),
        f"{CID}-12:fsmd-throughput-msps": (1000.0 / (9.0 * 3.70), ""),
        f"{CID}-12:pipeline-4stage-fmax-mhz": (fpipe12, ""),
        f"{CID}-13:de03-setup-slack": (de03_su, ""),
        f"{CID}-13:de06-mtbf-yr": (de06_mtbf, ""),
        f"{CID}-14:cdc-2flop-mtbf-s": (mtbf14_2flop, ""),
        f"{CID}-14:async-fifo-depth": (80 - int((80.0 / 100.0) * 60.0), ""),
        f"{CID}-project-guide:rehearsal-r1-fmax": (r1m["f_max"], ""),
        f"{CID}-project-guide:rehearsal-r1-ptot": (r1m["p_tot"], ""),
        f"{CID}-15:synth-downscale-power": (p_tot16_2, ""),
        f"{CID}-15:synth-edp-pjns": (4.80 * 6.25, ""),
        f"{CID}-16:discrim-c1-hold": (0.70 - (0.30 + 0.00), ""),
        f"{CID}-16:discrim-tau-extract": (tau17, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/digital-timing-cdc-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/digital-interface-rehearsal.csv")}

    de02 = traces["DE02"]
    de02_su = (
        float(de02["t_clk_ns"])
        + float(de02["t_skew_ns"])
        - (float(de02["t_pcq_ns"]) + float(de02["t_pd_logic_ns"]) + float(de02["t_su_ns"]))
    )
    r2m = eval_interface_candidate(reh["R_DIG_2"])

    return {
        (f"{CID}-1:twos-comp-min", "min-12bit"): (-(2**11), ""),
        (f"{CID}-2:minterm-count", "minterm-5var"): (32 - 9, ""),
        (f"{CID}-3:kmap-min-literals", "kmap-4var-alt"): (4.0, ""),
        (f"{CID}-4:inverter-vm", "vm-2p5v"): ((0.45 + 0.5 * (2.50 - 0.45)) / 1.5, "V"),
        (f"{CID}-5:rc-prop-delay-ps", "rc-120ff"): (math.log(2.0) * 1200.0 * 120.0e-15 * 1.0e12, ""),
        (f"{CID}-6:barrel-shifter-delay", "barrel-64bit"): (0.30 + 6 * 0.20, ""),
        (f"{CID}-7:rca-16bit-delay", "rca-alt"): (0.20 + 15 * 0.40 + 0.25, ""),
        (f"{CID}-8:single-flop-mtbf", "mtbf-alt"): (math.exp(3.60 / 0.20) / (1.0e-10 * 2.5e8 * 4.0e6), ""),
        (f"{CID}-9:sync-fmax-mhz", "fmax-alt"): (1000.0 / (0.40 + 6.10 + 0.30 + 0.20 - 0.15), ""),
        (f"{CID}-10:binary-unused-states", "onehot-unused"): ((2**9) - 9, ""),
        (f"{CID}-11:ripple-counter-fmax", "ripple-10bit"): (1000.0 / (10 * 0.35 + 0.25), ""),
        (f"{CID}-12:uart-efficiency-pct", "uart-7e1"): (100.0 * 7.0 / 10.0, ""),
        (f"{CID}-13:de03-setup-slack", "de02-su"): (de02_su, ""),
        (f"{CID}-14:cdc-2flop-mtbf-s", "cdc-2flop-alt"): (
            math.exp(5.00 / 0.20) / (1.0e-10 * 1.9e8 * 1.5e7),
            "",
        ),
        (f"{CID}-project-guide:rehearsal-r1-fmax", "r2-fmax"): (r2m["f_max"], ""),
        (f"{CID}-15:synth-downscale-power", "power-alt"): (
            0.25 * 40.0 * (1.50**2) * 120.0 * 1.0e-3 + 1.50,
            "",
        ),
        (f"{CID}-16:discrim-c1-hold", "c2-hold"): (0.70 - (0.30 + 0.40), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/digital-timing-cdc-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/digital-interface-rehearsal.csv")}

    sum1 = ((-74 - 68) % 256)
    sum1_signed = sum1 - 256 if sum1 >= 128 else sum1
    de04, de05 = traces["DE04"], traces["DE05"]
    de04_h = float(de04["t_ccq_ns"]) + float(de04["t_cd_logic_ns"]) - (
        float(de04["t_h_ns"]) + float(de04["t_skew_ns"])
    )
    de05_h = float(de05["t_ccq_ns"]) + float(de05["t_cd_logic_ns"]) - (
        float(de05["t_h_ns"]) + float(de05["t_skew_ns"])
    )
    r1m = eval_interface_candidate(reh["R_DIG_1"])
    r2m = eval_interface_candidate(reh["R_DIG_2"])
    p_tot16_1 = 0.30 * 50.0 * (1.80**2) * 100.0 * 1.0e-3 + 2.00
    p_tot16_2 = 0.30 * 50.0 * (1.20**2) * 80.0 * 1.0e-3 + 1.20
    mtbf16 = math.exp(49.0) / (1.0e-10 * 1.0e8 * 1.0e7 * SEC_PER_YR)

    return {
        f"{CID}-1:overflow-gray-table": {
            "sum_signed": sum1_signed,
            "gray_dec": 13 ^ (13 >> 1),
            "ovf_flag": "0",
        },
        f"{CID}-2:canonical-nand-table": {
            "min_literals": 4,
            "active_rows": 4,
            "nand_equiv": "0",
        },
        f"{CID}-3:kmap-epi-table": {
            "epi_count": 3,
            "uncovered_after_epi": 0,
            "epi_rule": "0",
        },
        f"{CID}-4:noise-margin-table": {
            "nm_h_v": 1.72 - 1.16,
            "forbidden_v": 1.16 - 0.64,
            "gain_req": "0",
        },
        f"{CID}-5:logical-effort-table": {
            "stage_effort": 64.0 ** (1.0 / 3.0),
            "min_delay_tau": 3.0 * (64.0 ** (1.0 / 3.0)) + 3.0,
            "tcd_cause": "0",
        },
        f"{CID}-6:mux-shannon-table": {
            "mux2_count": 5 * 32,
            "const_inputs": 1,
            "d1_expr": "0",
        },
        f"{CID}-7:cla-hazard-table": {
            "g_dec": 0b0110 & 0b0011,
            "p_dec": 0b0110 ^ 0b0011,
            "hazard_fix": "0",
        },
        f"{CID}-8:latch-mtbf-table": {
            "tr_nologic_ns": 4.75,
            "mtbf_gain_factor": math.exp(1.80 / 0.18),
            "sr_forbidden": "0",
        },
        f"{CID}-9:pipeline-timing-table": {
            "pipe_tclk_ns": 0.45 + 2.70 + 0.35 + 0.20 - 0.25,
            "pipe_fmax_mhz": 1000.0 / (0.45 + 2.70 + 0.35 + 0.20 - 0.25),
            "hold_freq_dep": "0",
        },
        f"{CID}-10:fsm-moore-mealy-table": {
            "mealy_states": 3,
            "moore_states": 4,
            "mealy_glitch": "0",
        },
        f"{CID}-11:sram-lut-table": {
            "row_addr_bits": 10,
            "sram_transistors": (524288 * 6) / 1.0e6,
            "lut_cost_rule": "0",
        },
        f"{CID}-12:uart-fsmd-table": {
            "net_bps": 115200.0 * (8.0 / 11.0),
            "drift_pct": (0.35 / 10.5) * 100.0,
            "rv_deadlock": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "de04_h_pred": de04_h,
            "de05_h_pred": de05_h,
            "de04_diag": "0",
        },
        f"{CID}-14:cdc-fifo-table": {
            "gray_ptr_bits": 6,
            "stage3_gain_exp": (4.80 / 0.18) / math.log(10.0),
            "full_cond": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_nm_min": r1m["nm_min"],
            "r2_hold": r2m["hold_slack"],
            "r2_mtbf": r2m["mtbf_yr"],
            "r1_mtbf_1e5": r1m["mtbf_yr"] / 1.0e5,
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "power_savings_pct": 100.0 * (p_tot16_1 - p_tot16_2) / p_tot16_1,
            "mtbf_1e8_yr": mtbf16 / 1.0e8,
            "t_r_collapse": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "c1_c2_hold_diff": 0.40,
            "p_leak_mw": 2.00,
            "orth_probe": "0",
        },
    }


def test_digital_electronics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["circuits-1"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["programming"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-9:synchronous-setup-hold-skew-pipeline-audit-structured",
        f"{CID}-14:cdc-mtbf-gray-fifo-depth-audit-structured",
    }
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    actual_numeric_ids = {qid for qid, item in BANK.items() if item["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids

    actual_di_ids = {qid for qid, item in BANK.items() if item["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids

    expected_sources = {
        "digital-electronics-ref-mit-6004-c1",
        "digital-electronics-ref-mit-6004-c2",
        "digital-electronics-ref-mit-6004-c3",
        "digital-electronics-ref-mit-6004-c4",
        "digital-electronics-ref-mit-6004-c5",
        "digital-electronics-ref-mit-6004-c6",
        "digital-electronics-ref-mit-6004-c7",
        "digital-electronics-ref-mit-6004-c8",
        "digital-electronics-ref-mit-6111-syllabus",
        "digital-electronics-ref-mit-6111-notes",
        "digital-electronics-ref-mit-6374-syllabus",
        "digital-electronics-ref-libretexts-ee",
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
    for term in ("unreviewed", "formative-only", "do-254", "fda", "clinical"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"asic tape-out recipe|pdk sign-off procedure)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            assert not control_chars.search(text), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(text), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_digital_electronics_numeric_items_recompute_and_grade(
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
def test_digital_electronics_variant_items_recompute_and_grade(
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
def test_digital_electronics_data_interpretation_items_recompute_and_grade(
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


def test_digital_electronics_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            assert len(item["options"]) == len(set(item["options"]))
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            assert len(item["options"]) == len(set(item["options"]))
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_digital_electronics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/digital-timing-cdc-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"setup-sweep", "cdc-sweep"}

    for row in traces:
        su_pred = (
            float(row["t_clk_ns"])
            + float(row["t_skew_ns"])
            - (float(row["t_pcq_ns"]) + float(row["t_pd_logic_ns"]) + float(row["t_su_ns"]))
        )
        assert su_pred == pytest.approx(float(row["measured_setup_slack_ns"]), abs=1e-4)
        h_pred = (
            float(row["t_ccq_ns"])
            + float(row["t_cd_logic_ns"])
            - (float(row["t_h_ns"]) + float(row["t_skew_ns"]))
        )
        if row["evidence_status"] == "hold-slack-mismatch":
            assert abs(float(row["measured_hold_slack_ns"]) - h_pred) > 0.50
        else:
            assert float(row["measured_hold_slack_ns"]) == pytest.approx(h_pred, abs=1e-4)
        mtbf_pred = math.exp(float(row["cdc_t_res_ns"]) / float(row["cdc_tau_ns"])) / (
            (float(row["cdc_t0_ns"]) * 1.0e-9)
            * (float(row["cdc_f_clk_mhz"]) * 1.0e6)
            * (float(row["cdc_f_data_mhz"]) * 1.0e6)
            * SEC_PER_YR
        )
        if row["record_id"] == "DE05":
            assert row["measured_mtbf_yr"] == ""
            assert row["evidence_status"] == "cdc-mtbf-unrecorded"
        else:
            assert float(row["measured_mtbf_yr"]) == pytest.approx(mtbf_pred, rel=1e-3)

    for row in load_csv("assignments/digital-interface-rehearsal.csv"):
        m = eval_interface_candidate(row)
        passes = (
            m["nm_min"] >= 0.45
            and m["f_max"] >= 125.0
            and m["hold_slack"] >= 0.25
            and m["p_tot"] <= 10.0
            and m["mtbf_yr"] >= 1000.0
        )
        assert passes is (row["candidate_id"] == "R_DIG_1")

    project_passing = []
    p_d2_only_power = False
    for row in load_csv("assessment-specs/digital-interface-candidates.csv"):
        m = eval_interface_candidate(row)
        checks = (
            m["nm_min"] >= 0.45,
            m["f_max"] >= 125.0,
            m["hold_slack"] >= 0.25,
            m["p_tot"] <= 10.0,
            m["mtbf_yr"] >= 1000.0,
        )
        if all(checks):
            project_passing.append(row["candidate_id"])
        if row["candidate_id"] == "P_D2":
            p_d2_only_power = checks == (True, True, True, False, True)
    assert project_passing == ["P_D1", "P_D4"]
    assert p_d2_only_power

    guide = (COURSE / "assignments/digital-interface-audit-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_D1", "P_D2", "P_D3", "P_D4"):
        assert cid in guide
    assert "11.15" in guide


def test_digital_electronics_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-5:symbolic-cmos-dynamic-power",
            "f * C * alpha * V^2",
            "alpha * C * V * f",
        ),
        (
            f"{CID}-9:symbolic-setup-time-slack",
            "T_clk - (t_cq + t_comb + t_su)",
            "T_clk + t_cq - t_comb - t_su",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True and canonical_res.score == pytest.approx(item["points"]), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True and equiv_res.score == pytest.approx(item["points"]), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        f"{CID}-5:graph-cmos-dynamic-power-voltage",
        f"{CID}-5:graph-gate-delay-vs-fanout",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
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
        partial_res = grade(
            item,
            AttemptRequest(response={f"{first['id']}_x": str(first["x"]), f"{first['id']}_y": str(first["y"])}),
        )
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


def test_digital_electronics_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-9:synchronous-setup-hold-skew-pipeline-audit-structured",
            f"{CID}-14:cdc-mtbf-gray-fifo-depth-audit-structured",
        ),
    )
