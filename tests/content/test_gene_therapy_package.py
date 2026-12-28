"""Gene Therapy 0.4.0 package validation, provenance, CSV & independent recalculations."""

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
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/gene-therapy"
CID = "gene-therapy"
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

R_GAS = 1.987e-3
T_BODY_K = 310.15
LN2 = math.log(2.0)


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def f_full_uv(r_obs: float) -> float:
    return (r_obs - 0.600) / ((r_obs - 0.600) + 1.250 * (1.350 - r_obs))


def eval_qc_candidate(row: dict[str, str]) -> dict[str, float]:
    f_pack = float(row["cassette_bp"]) / 4700.0
    lam = float(row["moi"]) * float(row["transduction_efficiency"])
    f_trans = 1.0 - math.exp(-lam)
    vcn_pos = lam / f_trans
    full = f_full_uv(float(row["uv_a260_a280_ratio"]))
    n_reads = float(row["ngs_total_reads"])
    n_alt = float(row["ngs_alt_reads"])
    p_det = 1.0 - (1.0 - 0.001) ** n_reads
    vaf = n_alt / n_reads
    return {
        "f_pack": f_pack,
        "lam": lam,
        "f_trans": f_trans,
        "vcn_pos": vcn_pos,
        "f_full": full,
        "p_det": p_det,
        "vaf": vaf,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/vector-assay-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/vector-qc-rehearsal.csv")}

    # L1
    fpack1 = (290 + 580 + 130 + 3120 + 250 + 125) / 4700.0
    intact1 = math.exp(-450.0 / 300.0)
    wlc1 = (50.0 * 1564.0) / (2.0 * 9.50**2)

    # L2
    occ2 = 15.0 / (15.0 + 25.0)
    ftrans2 = 100.0 * (1.0 - math.exp(-160.0 * 0.0075))
    pi2 = 1.0 / (0.45 * (0.18 / (0.42 + 0.18)) * (0.036 / (0.036 + 0.144)) * 0.28)

    # L3
    nb0_3 = (1.0 + 1.50 / 3.0) ** (-3.0)
    h3 = -(0.50 * math.log(0.50) + 0.30 * math.log(0.30) + 0.20 * math.log(0.20))
    d1_3 = math.exp(h3)
    tail3 = 100.0 * (1.0 - math.exp(-1.80) * (1.0 + 1.80 + (1.80**2) / 2.0 + (1.80**3) / 6.0))

    # L4
    t12_4 = LN2 / (0.0050 + LN2 / 36.0)
    ecopy4 = 50.0 * math.exp(-(0.0020 + LN2 / 48.0) * 168.0)
    tcross4 = math.log(40.0 / 2.00) / (0.0310 - 0.0020)

    # L5
    dg5 = -135.0 - T_BODY_K * (-0.370)
    kcl5 = (2.00 * 0.60) / 10.0
    kd5 = 100.0 * kcl5 / (0.040 + kcl5)
    b5 = 0.040 * 10.0 + 1.80 - 2.40
    mss5 = (-b5 + math.sqrt(b5**2 + 4.0 * 0.040 * (2.40 * 10.0))) / (2.0 * 0.040)

    # L6
    fp6 = 1.0 / (1.0 + 10.0 ** (5.5 - 6.3))
    np6 = 6.0 * (1.32e-3 / 330.0) * 1.0e6
    phiso6 = 6.35 + math.log10(6.00 - 1.0)

    # L7
    t_search7 = (3.0e8 * 2.0e-3) / 1000.0
    khdr7 = 0.45 * 0.80 * 1.00
    fhdr7 = khdr7 / (0.64 + 0.20 + khdr7)
    tpeak7 = math.log(0.920 / 0.120) / (0.920 - 0.120)

    # L8
    pclean8 = 0.72 * ((1.0 - 0.20) ** 3)
    fold8 = 100.0 / (4.0 + 96.0 / (1.0 + 4.0**2))
    rho8 = 0.60 / (2.0 * 0.075)
    pmax8 = rho8 / ((1.0 + rho8) ** (1.0 + 1.0 / rho8))

    # L9
    conc9 = (-math.log(9000.0 / 20000.0)) / 8.0e-4
    qeff9 = 100.0 * (10.0 ** (1.0 / 3.450) - 1.0)
    lam_opt9 = 1.5936242600400401
    nmin9 = (math.exp(lam_opt9) - 1.0) / ((lam_opt9**2) * (0.010**2))

    # L10
    ff10 = f_full_uv(1.170)
    mass10 = 5 * 81.0 + 5 * 65.0 + 50 * 60.0 + 4500 * 0.330
    denom10 = (1.200 - 0.600) + 1.250 * (1.350 - 1.200)
    sigf10 = (1.250 * (1.350 - 0.600) / (denom10**2)) * 0.015

    # L11
    a_inn11 = (24.0**2) / (24.0**2 + 12.0**2)
    tx11 = 1.0 - 0.75 * a_inn11
    ftrans11 = 100.0 * (1.0 - math.exp(-(30.0 / (30.0 + 90.0)) * 1.60))
    tsurv11 = 100.0 * math.exp(-0.090 / 0.075)

    # L12
    nmin12 = math.log(0.05) / math.log(1.0 - 0.0020)
    pup12 = 1.0 - (0.05 ** (1.0 / (18000.0 / 6.0)))
    narm12 = 2.0 * 0.0035 * (1.0 - 0.0035) * ((3.291 + 0.842) ** 2) / (0.0030**2)

    # L13
    gt02, gt06 = traces["GT02"], traces["GT06"]
    lam_gt02 = -math.log(
        float(gt02["ddpcr_negative_droplets"]) / float(gt02["ddpcr_total_droplets"])
    )
    ff_gt06 = f_full_uv(float(gt06["uv_a260"]) / float(gt06["uv_a280"]))

    # L14
    lam14 = 125.0 * 0.0096
    vcn14 = lam14 / (1.0 - math.exp(-lam14))
    ff14 = f_full_uv(1.200)

    # L15 (project guide)
    r1m = eval_qc_candidate(reh["R_VEC_1"])

    # L16 (15)
    cvg16 = f_full_uv(1.215) * 4.00
    lam16 = 250.0 * (80.0 / 100.0) * 0.0080
    hdr16 = 100.0 * (1.0 - math.exp(-lam16)) * 0.30 * (1.0 - math.exp(-0.080 * 24.0))

    # L17 (16)
    p0_c2 = (1.0 + 1.80 / 1.50) ** (-1.50)
    vcn_c2 = 1.80 / (1.0 - p0_c2)
    gap17 = 100.0 * ((1.0 - math.exp(-1.80)) - (1.0 - p0_c2))

    return {
        f"{CID}-1:cassette-fill-ratio": (fpack1, ""),
        f"{CID}-1:oversize-intact-yield": (intact1, ""),
        f"{CID}-1:wlc-capsid-bending-energy": (wlc1, ""),
        f"{CID}-2:langmuir-occupancy": (occ2, ""),
        f"{CID}-2:moi-transduced-fraction": (ftrans2, "%"),
        f"{CID}-2:entry-chain-pi-ratio": (pi2, ""),
        f"{CID}-3:nb-untransduced-frac": (nb0_3, ""),
        f"{CID}-3:shannon-effective-clones": (d1_3, ""),
        f"{CID}-3:poisson-high-copy-tail": (tail3, "%"),
        f"{CID}-4:episomal-halflife": (t12_4, "h"),
        f"{CID}-4:episomal-copy-decay": (ecopy4, ""),
        f"{CID}-4:episome-vs-integrated-crossover": (tcross4, "h"),
        f"{CID}-5:duplex-delta-g": (dg5, ""),
        f"{CID}-5:risc-knockdown-pct": (kd5, "%"),
        f"{CID}-5:saturable-risc-steady-state": (mss5, "nM"),
        f"{CID}-6:lnp-protonation-fraction": (fp6, ""),
        f"{CID}-6:np-amine-micromoles": (np6, "μmol"),
        f"{CID}-6:lnp-isoelectric-ph": (phiso6, ""),
        f"{CID}-7:pam-search-time": (t_search7, "s"),
        f"{CID}-7:hdr-branching-fraction": (fhdr7, ""),
        f"{CID}-7:dsb-peak-timing": (tpeak7, "h"),
        f"{CID}-8:base-editor-clean-edit": (pclean8, ""),
        f"{CID}-8:crispri-fold-repression": (fold8, "fold"),
        f"{CID}-8:base-editor-optimal-purity": (pmax8, ""),
        f"{CID}-9:ddpcr-concentration": (conc9, ""),
        f"{CID}-9:qpcr-efficiency-pct": (qeff9, "%"),
        f"{CID}-9:ddpcr-optimal-min-droplets": (nmin9, ""),
        f"{CID}-10:uv-full-fraction": (ff10, ""),
        f"{CID}-10:full-capsid-mass-kda": (mass10, ""),
        f"{CID}-10:uv-error-propagation-sensitivity": (sigf10, ""),
        f"{CID}-11:cpg-transcription-factor": (tx11, ""),
        f"{CID}-11:nab-attenuated-transduction": (ftrans11, "%"),
        f"{CID}-11:ctl-pulsed-clearance-survival": (tsurv11, "%"),
        f"{CID}-12:ngs-depth-power": (nmin12, ""),
        f"{CID}-12:umi-upper-bound": (pup12, ""),
        f"{CID}-12:multi-loci-umi-contrast-depth": (narm12, ""),
        f"{CID}-13:gt02-ddpcr-lambda": (lam_gt02, ""),
        f"{CID}-13:gt06-full-fraction": (ff_gt06, ""),
        f"{CID}-14:coupled-vcn-pos": (vcn14, ""),
        f"{CID}-14:coupled-full-purity": (ff14, ""),
        f"{CID}-project-guide:rehearsal-r1-vcn-pos": (r1m["vcn_pos"], ""),
        f"{CID}-project-guide:rehearsal-r1-full": (r1m["f_full"], ""),
        f"{CID}-15:synth-vg-titer": (cvg16, ""),
        f"{CID}-15:synth-pop-hdr-pct": (hdr16, "%"),
        f"{CID}-16:identifiability-nb-vcn": (vcn_c2, ""),
        f"{CID}-16:identifiability-ftrans-gap": (gap17, "pp"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/vector-assay-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/vector-qc-rehearsal.csv")}
    gt03, gt05 = traces["GT03"], traces["GT05"]
    r2m = eval_qc_candidate(reh["R_VEC_2"])

    h3v = -(0.70 * math.log(0.70) + 0.20 * math.log(0.20) + 0.10 * math.log(0.10))
    kcl5v = 1.60 * 0.90 / 12.0

    return {
        (f"{CID}-1:cassette-fill-ratio", "fpack-02"): ((290 + 450 + 120 + 2950 + 247 + 120) / 4700.0, ""),
        (f"{CID}-1:oversize-intact-yield", "intact-02"): (math.exp(-280.0 / 350.0), ""),
        (f"{CID}-2:langmuir-occupancy", "occ-02"): (36.0 / 48.0, ""),
        (f"{CID}-2:moi-transduced-fraction", "ftrans-02"): (100.0 * (1.0 - math.exp(-250.0 * 0.0064)), "%"),
        (f"{CID}-3:nb-untransduced-frac", "nb0-02"): ((1.0 + 2.00 / 2.0) ** (-2.0), ""),
        (f"{CID}-3:shannon-effective-clones", "d1-02"): (math.exp(h3v), ""),
        (f"{CID}-4:episomal-halflife", "thalf-02"): (LN2 / (0.0080 + LN2 / 24.0), "h"),
        (f"{CID}-4:episomal-copy-decay", "ecopy-02"): (80.0 * math.exp(-(0.0030 + LN2 / 72.0) * 144.0), ""),
        (f"{CID}-5:duplex-delta-g", "dg-02"): (-148.0 - T_BODY_K * (-0.400), ""),
        (f"{CID}-5:risc-knockdown-pct", "kd-02"): (100.0 * kcl5v / (0.030 + kcl5v), "%"),
        (f"{CID}-6:lnp-protonation-fraction", "fp-02"): (1.0 / (1.0 + 10.0 ** (7.4 - 6.5)), ""),
        (f"{CID}-6:np-amine-micromoles", "np-02"): (5.0 * (2.64e-3 / 330.0) * 1.0e6, "μmol"),
        (f"{CID}-7:pam-search-time", "search-02"): ((2.5e8 * 1.5e-3) / 2500.0, "s"),
        (f"{CID}-7:hdr-branching-fraction", "fhdr-02"): ((0.50 * 0.50 * 0.80) / (0.50 + 0.10 + 0.50 * 0.50 * 0.80), ""),
        (f"{CID}-8:base-editor-clean-edit", "clean-02"): (0.80 * (0.85**2), ""),
        (f"{CID}-8:crispri-fold-repression", "fold-02"): (100.0 / (10.0 + 90.0 / 5.0), "fold"),
        (f"{CID}-9:ddpcr-concentration", "ddpcr-02"): ((-math.log(12000.0 / 20000.0)) / 8.5e-4, ""),
        (f"{CID}-9:qpcr-efficiency-pct", "qeff-02"): (100.0 * (10.0 ** (1.0 / 3.700) - 1.0), "%"),
        (f"{CID}-10:uv-full-fraction", "full-02"): (f_full_uv(1.245), ""),
        (f"{CID}-10:full-capsid-mass-kda", "mass-02"): (5 * 82.0 + 5 * 67.0 + 50 * 59.5 + 4200 * 0.330, ""),
        (f"{CID}-11:cpg-transcription-factor", "cpg-02"): (1.0 - 0.75 * ((6.0**2) / (6.0**2 + 12.0**2)), ""),
        (f"{CID}-11:nab-attenuated-transduction", "nab-02"): (100.0 * (1.0 - math.exp(-(30.0 / 90.0) * 1.80)), "%"),
        (f"{CID}-12:ngs-depth-power", "depth-02"): (math.log(0.05) / math.log(1.0 - 0.0050), ""),
        (f"{CID}-12:umi-upper-bound", "umi-02"): (1.0 - (0.05 ** (1.0 / 2000.0)), ""),
        (
            f"{CID}-13:gt02-ddpcr-lambda",
            "gt03-ddpcr",
        ): (
            -math.log(float(gt03["ddpcr_negative_droplets"]) / float(gt03["ddpcr_total_droplets"])),
            "",
        ),
        (
            f"{CID}-13:gt06-full-fraction",
            "gt05-full",
        ): (f_full_uv(float(gt05["uv_a260"]) / float(gt05["uv_a280"])), ""),
        (f"{CID}-14:coupled-vcn-pos", "vcnpos-02"): (1.400 / (1.0 - math.exp(-1.400)), ""),
        (f"{CID}-14:coupled-full-purity", "ff14-02"): (f_full_uv(1.125), ""),
        (f"{CID}-project-guide:rehearsal-r1-vcn-pos", "r2-vcn-pos"): (r2m["vcn_pos"], ""),
        (f"{CID}-project-guide:rehearsal-r1-full", "r2-full"): (r2m["f_full"], ""),
        (f"{CID}-15:synth-vg-titer", "synth-vg-02"): (f_full_uv(1.185) * 5.00, ""),
        (
            f"{CID}-15:synth-pop-hdr-pct",
            "synth-hdr-02",
        ): (
            100.0 * (1.0 - math.exp(-(200.0 * (90.0 / 120.0) * 0.010))) * 0.25 * (1.0 - math.exp(-1.50)),
            "%",
        ),
        (f"{CID}-16:identifiability-nb-vcn", "id-nb-02"): (1.20 / (1.0 - (2.0 ** (-1.20))), ""),
        (
            f"{CID}-16:identifiability-ftrans-gap",
            "id-gap-02",
        ): (100.0 * ((1.0 - math.exp(-1.20)) - (1.0 - 2.0 ** (-1.20))), "pp"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/vector-assay-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/vector-qc-rehearsal.csv")}

    p0_nb3 = (1.0 + 1.60 / 2.0) ** (-2.0)
    p_qss4 = (10.0 * 30.0 / (0.25 * 0.060)) * 25.0
    kcl_c5 = (2.00 * 0.60) / (10.0 * 3.0)
    fhdr7 = (0.45 * 0.80 * 1.00) / (0.64 + 0.20 + 0.45 * 0.80 * 1.00)
    lv9 = -math.log(8000.0 / 20000.0)
    lr9 = -math.log(14000.0 / 20000.0)
    ef_out10 = ((1.0 - 0.400) / 0.400) * (0.120 / 0.800)
    se12 = math.sqrt((25 / 10000) * (1.0 - 25 / 10000) * (2.0 / 5000))

    gt02, gt03, gt04 = traces["GT02"], traces["GT03"], traces["GT04"]
    eff_gt04 = 10.0 ** (-1.0 / float(gt04["qpcr_slope"])) - 1.0
    rpred_gt04 = (1.0 + eff_gt04) ** (float(gt04["qpcr_cq_ref"]) - float(gt04["qpcr_cq_sample"]))

    r1m = eval_qc_candidate(reh["R_VEC_1"])
    r2m = eval_qc_candidate(reh["R_VEC_2"])

    lam_d16 = -math.log(9000.0 / 20000.0)
    lam_r16 = -math.log(15000.0 / 20000.0)

    return {
        f"{CID}-1:cassette-swap-table": {
            "l_ires": 290 + 520 + 1650 + 560 + 1500 + 250 + 130,
            "l_2a": 290 + 520 + 1650 + 60 + 1500 + 250 + 130,
            "stoich": "0",
        },
        f"{CID}-2:moi-poisson-table": {
            "lambda_eff": 180.0 * 0.0050,
            "vcn_pos": (180.0 * 0.0050) / (1.0 - math.exp(-180.0 * 0.0050)),
            "regime": "0",
        },
        f"{CID}-3:dispersion-comparison-table": {
            "nb_var": 1.60 + (1.60**2) / 2.0,
            "nb_vcn_pos": 1.60 / (1.0 - p0_nb3),
            "penalty": "0",
        },
        f"{CID}-4:central-dogma-auc-table": {
            "p_qss0": p_qss4,
            "auc_1e6": (p_qss4 / (0.0030 + LN2 / 30.0)) / 1.0e6,
            "comparison": "0",
        },
        f"{CID}-5:mismatch-competition-table": {
            "kd_fold": math.exp(2.20 / (R_GAS * T_BODY_K)),
            "kd_pct_comp": 100.0 * kcl_c5 / (0.040 + kcl_c5),
            "mechanism": "0",
        },
        f"{CID}-6:lnp-loading-escape-table": {
            "nonempty_frac": 1.0 - math.exp(-2.4),
            "escape_pct": 100.0 * (0.025 / (0.025 + 0.975)),
            "bottleneck": "0",
        },
        f"{CID}-7:cas9-repair-table": {
            "hdr_pct": 100.0 * fhdr7 * (1.0 - math.exp(-0.060 * 24.0)),
            "off_on_ratio": math.exp(-3.00 / (R_GAS * T_BODY_K)),
            "g1_arrest": "0",
        },
        f"{CID}-8:prime-editing-table": {
            "pe_basal": 0.60 * (2.00 / 3.00) * 0.55,
            "pe_mmr_inh": 0.60 * (2.00 / 3.00) * 0.90,
            "ceiling": "0",
        },
        f"{CID}-9:ddpcr-vcn-table": {
            "vcn_diploid": 2.0 * lv9 / lr9,
            "rse_vec_pct": 100.0 * math.sqrt((math.exp(lv9) - 1.0) / 20000.0) / lv9,
            "saturation": "0",
        },
        f"{CID}-10:polishing-mass-balance-table": {
            "y_tot_pct": 100.0 * 0.85 * 0.72 * 0.80 * 0.90,
            "f_full_out": 1.0 / (1.0 + ef_out10),
            "naive_uv": "0",
        },
        f"{CID}-11:immune-clearance-table": {
            "t_half_days": LN2 / 0.025,
            "rem_48d": math.exp(-0.025 * 48.0),
            "diagnostic": "0",
        },
        f"{CID}-12:ngs-zscore-table": {
            "p_det_01pct": 1.0 - (1.0 - 0.001) ** 5000,
            "z_stat": (20 / 5000 - 5 / 5000) / se12,
            "umi_error": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "gt04_rpred": rpred_gt04,
            "gt03_full": f_full_uv(float(gt03["uv_a260"]) / float(gt03["uv_a280"])),
            "gt02_vaf": float(gt02["ngs_alt_reads"]) / float(gt02["ngs_total_reads"]),
            "gt04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "f_pack": 4888.0 / 4700.0,
            "p_det": 1.0 - (1.0 - 0.001) ** 2800,
            "lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_fpack": r1m["f_pack"],
            "r1_pdet": r1m["p_det"],
            "r2_vaf": r2m["vaf"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "vcn_diploid": 2.0 * lam_d16 / lam_r16,
            "ep_half_h": LN2 / (0.0020 + LN2 / 24.0),
            "p_up_1e4": (1.0 - (0.05 ** (1.0 / 4000.0))) * 1.0e4,
        },
        f"{CID}-16:model-identifiability-table": {
            "dcq_equiv": math.log(1.85**4.0) / math.log(2.0),
            "pure_uv_r": (0.600 * 0.600 + 0.400 * 1.250 * 1.350) / (0.600 + 0.400 * 1.250),
            "probe": "0",
        },
    }


def test_gene_therapy_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["molecular-biology", "genetics", "biochemistry"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 34

    expected_num_ids = set(expected_numeric_map())
    actual_num_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert expected_num_ids == actual_num_ids

    expected_var_keys = set(expected_variant_map())
    actual_var_keys = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert expected_var_keys == actual_var_keys

    expected_di_ids = set(expected_di_map())
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert expected_di_ids == actual_di_ids

    expected_sources = {
        "gene-therapy-ref-mit-ocw-20-320-syllabus",
        "gene-therapy-ref-mit-ocw-20-320-calendar",
        "gene-therapy-ref-mit-ocw-7-06x",
        "gene-therapy-ref-mit-ocw-7-28x",
        "gene-therapy-ref-mit-ocw-7-03-syllabus",
        "gene-therapy-ref-mit-ocw-20-380j-syllabus",
        "gene-therapy-ref-mit-ocw-hst-176-syllabus",
        "gene-therapy-ref-nhgri-gene-therapy",
        "gene-therapy-ref-nhgri-crispr",
        "gene-therapy-ref-nhgri-pcr",
        "gene-therapy-ref-openstax-bio2e-17-1",
        "gene-therapy-ref-openstax-micro-6-2",
        "gene-therapy-ref-openstax-micro-12-1",
        "gene-therapy-ref-libretexts-biotech",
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

    assert len([c for c in CASES if ":project-m" in c["id"]]) == 5
    for case in CASES:
        assert case["mode"] == "self-assessment"
        assert all(crit["points"] == 0 for crit in case["rubric"])

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("unreviewed", "formative-only", "fda", "ema", "dosing", "clinical", "packaging recipes"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:patient vector dosing|human vector dosing calculation|phase [123] clinical trial|"
        r"fda approval timeline|ema marketing authorization|ind submission template|"
        r"triple transfection protocol|ca-phosphate packaging recipe|cscl gradient centrifugation|"
        r"mg/kg vector dose|vg/kg patient dose)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".json", ".csv", ".md"}:
            text = path.read_text(encoding="utf-8")
            assert not any(
                ord(ch) < 32 and ch not in "\n\r\t" for ch in text
            ), f"Control character found in {path}"
            if path.name not in {"course.json", "syllabus.md", "scope-crosswalk.md"}:
                assert not forbidden_operational.search(text), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_gene_therapy_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_gene_therapy_variant_items_recompute_and_grade(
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
def test_gene_therapy_data_interpretation_items_recompute_and_grade(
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


def test_gene_therapy_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert len(item["options"]) == 4 and len(set(item["options"])) == 4, qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert len(set(item["options"])) == len(item["options"]), qid
            assert 1 <= len(ans) < len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_gene_therapy_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/vector-assay-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"lot-alpha-sweep", "lot-beta-sweep"}

    for row in traces:
        lam_pred = -math.log(
            float(row["ddpcr_negative_droplets"]) / float(row["ddpcr_total_droplets"])
        )
        assert lam_pred == pytest.approx(
            float(row["reported_ddpcr_copies_per_droplet"]), abs=5e-5
        )
        eff = 10.0 ** (-1.0 / float(row["qpcr_slope"])) - 1.0
        r_pred = (1.0 + eff) ** (float(row["qpcr_cq_ref"]) - float(row["qpcr_cq_sample"]))
        if row["evidence_status"] == "ddpcr-qpcr-bias-mismatch":
            assert abs(float(row["measured_qpcr_fold_vs_ref"]) - r_pred) > 5.0
        else:
            assert float(row["measured_qpcr_fold_vs_ref"]) == pytest.approx(r_pred, abs=0.01)

    gt05 = next(r for r in traces if r["record_id"] == "GT05")
    assert gt05["ngs_alt_reads"] == ""
    assert gt05["evidence_status"] == "offtarget-channel-unrecorded"

    for row in load_csv("assignments/vector-qc-rehearsal.csv"):
        m = eval_qc_candidate(row)
        passes = (
            m["f_pack"] <= 1.000
            and m["f_trans"] >= 0.600
            and m["vcn_pos"] <= 2.00
            and m["f_full"] >= 0.700
            and m["p_det"] >= 0.950
            and m["vaf"] <= 0.0020
        )
        assert passes is (row["candidate_id"] == "R_VEC_1")

    project_passing = []
    for row in load_csv("assessment-specs/vector-qc-candidates.csv"):
        m = eval_qc_candidate(row)
        passes = (
            m["f_pack"] <= 1.000
            and m["f_trans"] >= 0.600
            and m["vcn_pos"] <= 2.00
            and m["f_full"] >= 0.700
            and m["p_det"] >= 0.950
            and m["vaf"] <= 0.0020
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_G1", "P_G4"]

    guide = (COURSE / "assignments/vector-qc-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_G1", "P_G2", "P_G3", "P_G4"):
        assert cid in guide
    assert "0.5455" in guide


def test_gene_therapy_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-2:symbolic-entry-chain-pi-ratio",
                "(1 + k_off / k_int) * (1 + k_deg / k_esc) / (p_bind * p_nuc)",
                "(p_bind * k_int * k_esc * p_nuc) / ((k_off + k_int) * (k_esc + k_deg))",
            ),
            (
                f"{CID}-10:symbolic-uv-full-capsid-fraction",
                "(R_obs - R_E) / ((1 - alpha) * R_obs + alpha * R_F - R_E)",
                "(R_obs - R_E) / (R_F - R_E)",
            ),
        ],
        (
            f"{CID}-2:graph-langmuir-receptor-occupancy-vs-vector",
            f"{CID}-10:graph-uv-full-capsid-vs-a260-a280",
        ),
    )


def test_gene_therapy_structured_items_grade_full_partial_and_wrong():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:vector-trace-reconciliation-audit-structured",
            f"{CID}-16:vcn-uv-identifiability-audit-structured",
        ),
    )
