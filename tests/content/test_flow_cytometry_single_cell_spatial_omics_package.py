"""Flow Cytometry, FACS, Single-Cell & Spatial Multi-Omics 0.2.0 package validation,
provenance, CSV recalculations, symbolic/graph/variant/structured/file_upload grading,
and strictly computational/synthetic non-clinical, non-diagnostic, non-therapeutic scope tests.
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
from courselab.units import parse_unit
from courselab.variants import resolve_variant
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/flow-cytometry-single-cell-spatial-omics"
CID = "flow-cytometry-single-cell-spatial-omics"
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
    "fcso-mit-20-320",
    "fcso-ncbi-cell-tools",
    "fcso-nist-bbd",
}

HC_EV_NM = 1239.842


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "core_radius":
        r_um, qs_ml, qtot_ml = p
        return r_um * math.sqrt(1.0 - math.sqrt(1.0 - qs_ml / qtot_ml))
    if family == "poiseuille_vmax":
        qtot_m3_s, r_m = p
        return 2.0 * qtot_m3_s / (math.pi * (r_m**2))
    if family == "reynolds":
        rho, vbar, d_m, mu = p
        return rho * vbar * d_m / mu
    if family == "mie_x":
        d_um, n_m, lam_um = p
        return math.pi * d_um * n_m / lam_um
    if family == "gauss_i0":
        power_w, wx_mm, wy_mm = p
        return 2.0 * power_w / (math.pi * wx_mm * wy_mm)
    if family == "stokes_ev":
        lam_ex, lam_em = p
        return HC_EV_NM / lam_ex - HC_EV_NM / lam_em
    if family == "shot_cv_pct":
        f_ex, n_pe = p
        return 100.0 * math.sqrt(f_ex / n_pe)
    if family == "apd_pmt_snr":
        qe_a, f_a, qe_p, f_p = p
        return math.sqrt((qe_a / f_a) / (qe_p / f_p))
    if family == "comp_2x2_x1":
        y1, y2, s12, s21 = p
        return (y1 - s21 * y2) / (1.0 - s12 * s21)
    if family == "comp_2x2_x2":
        y1, y2, s12, s21 = p
        return (y2 - s12 * y1) / (1.0 - s12 * s21)
    if family == "sse_sd":
        sig_y2, s21, sig_y1 = p
        return math.hypot(sig_y2, s21 * sig_y1)
    if family == "ssm":
        sig_pos, sig_neg, dmfi = p
        return math.sqrt(sig_pos**2 - sig_neg**2) / math.sqrt(dmfi)
    if family == "exp_yield_pct":
        lam_nt, m_drops = p
        return 100.0 * math.exp(-lam_nt * m_drops)
    if family == "vif":
        c_sim = p[0]
        return 1.0 / (1.0 - c_sim**2)
    if family == "kappa2":
        c_sim = p[0]
        return math.sqrt((1.0 + c_sim) / (1.0 - c_sim))
    if family == "cond_mult_pct":
        lam = p[0]
        return 100.0 * (1.0 - math.exp(-lam) * (1.0 + lam)) / (1.0 - math.exp(-lam))
    if family == "hydrogel_singlets":
        n_d, eta_b, lam = p
        return n_d * eta_b * lam * math.exp(-lam)
    if family == "sphere_vol":
        return (4.0 / 3.0) * math.pi * (p[0] ** 3)
    if family == "dual_pois_pct":
        lc, lb = p
        return 100.0 * (lc * math.exp(-lc)) * (lb * math.exp(-lb))
    if family == "umi_occ":
        m_pool, k_mol = p
        return m_pool * (1.0 - (1.0 - 1.0 / m_pool) ** k_mol)
    if family == "lw_sat_pct":
        u_max, reads = p
        u_obs = u_max * (1.0 - math.exp(-reads / u_max))
        return 100.0 * (1.0 - u_obs / reads)
    if family == "phantom_reads":
        k_reads, p_err, l_bp = p
        return k_reads * (1.0 - (1.0 - p_err) ** l_bp)
    if family == "lognorm":
        x_gi, l_i, scale = p
        return math.log(1.0 + scale * x_gi / l_i)
    if family == "nb_p0_pct":
        mu, alpha = p
        return 100.0 * ((1.0 + alpha * mu) ** (-1.0 / alpha))
    if family == "pearson_z":
        obs, mu, alpha = p
        return (obs - mu) / math.sqrt(mu + alpha * (mu**2))
    if family == "mp_edge":
        p_genes, n_cells, sig2 = p
        return sig2 * ((1.0 + math.sqrt(p_genes / n_cells)) ** 2)
    if family == "deff":
        m_cells, rho = p
        return 1.0 + (m_cells - 1.0) * rho
    if family == "clr_first":
        vals = [v + 1.0 for v in p]
        g_mean = math.prod(vals) ** (1.0 / len(vals))
        return math.log(vals[0] / g_mean)
    if family == "tfidf":
        c_ij, l_i, n_tot, n_j, scale = p
        return scale * (c_ij / l_i) * math.log(1.0 + n_tot / n_j)
    if family == "wnn_softmax_pct":
        a_rna, a_adt = p
        return 100.0 * math.exp(a_adt) / (math.exp(a_rna) + math.exp(a_adt))
    if family == "spot_cells":
        r_um, rho_cell = p
        return math.pi * (r_um**2) * rho_cell
    if family == "hex_fill_pct":
        r_um, pitch_um = p
        return 100.0 * (math.pi * (r_um**2)) / (0.5 * math.sqrt(3.0) * (pitch_um**2))
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    ("fcso-1:core-stream-radius", "core_radius", [100.0, 0.060, 10.0]),
    ("fcso-1:centerline-poiseuille-velocity", "poiseuille_vmax", [10.0e-6 / 60.0, 100.0e-6]),
    ("fcso-1:channel-reynolds-number", "reynolds", [1000.0, (10.0e-6 / 60.0) / (math.pi * (100.0e-6**2)), 200.0e-6, 0.001]),
    ("fcso-1:transit-pulse-width", "exact", [(15.0 + 10.0) / 10.0]),
    ("fcso-2:mie-size-parameter", "mie_x", [10.0, 1.333, 0.488]),
    ("fcso-2:gaussian-beam-irradiance", "gauss_i0", [0.050, 0.040, 0.010]),
    ("fcso-2:stokes-shift-energy-loss", "stokes_ev", [488.0, 525.0]),
    ("fcso-2:filter-cascade-transmittance", "exact", [100.0 * (0.92**3) * 0.85 * 0.90]),
    ("fcso-3:photoelectron-shot-noise-cv", "shot_cv_pct", [1.44, 400.0]),
    ("fcso-3:pmt-dynode-gain-ratio", "exact", [(550.0 / 500.0) ** 7.0]),
    ("fcso-3:stain-index-resolution", "exact", [(12400.0 - 400.0) / (2.0 * 150.0)]),
    ("fcso-3:quadrature-photoelectron-noise", "exact", [math.sqrt(1.40 * 250.0 + 15.0**2)]),
    ("fcso-4:single-stain-spillover-pct", "exact", [100.0 * 8800.0 / 40000.0]),
    ("fcso-4:two-channel-compensated-x1", "comp_2x2_x1", [20000.0, 9000.0, 0.25, 0.10]),
    ("fcso-4:two-channel-compensated-x2", "comp_2x2_x2", [20000.0, 9000.0, 0.25, 0.10]),
    ("fcso-4:spillover-spreading-sd", "sse_sd", [180.0, 0.25, 900.0]),
    ("fcso-5:hierarchical-gating-root-pct", "exact", [100.0 * 0.95 * 0.72 * 0.92 * 0.88 * 0.45]),
    ("fcso-5:doublet-area-height-ratio", "exact", [4.50 / 2.50]),
    ("fcso-5:fmo-99th-quantile-gate", "exact", [20.0 + 2.32635 * 280.0]),
    ("fcso-6:purity-mode-poisson-yield", "exp_yield_pct", [0.190, 1.50]),
    ("fcso-6:drop-delay-count", "exact", [7500.0 / 250.0]),
    ("fcso-6:electrostatic-deflection-mm", "exact", [0.5 * (6.0e-12 * 3.0e5 / 1.5e-10) * (1.0e-3**2) * 1000.0]),
    ("fcso-6:rare-cell-sort-duration", "exact", [50000.0 / (10000.0 * 0.020 * 0.80)]),
    ("fcso-7:two-dye-vif-inflation", "vif", [0.960]),
    ("fcso-7:cosine-similarity-index", "exact", [0.80 * 0.60 + 0.60 * 0.80]),
    ("fcso-7:spectral-condition-number", "kappa2", [0.960]),
    ("fcso-7:three-detector-ols-unmixing", "exact", [13600.0 / 1.36]),
    ("fcso-8:conditional-multiplet-rate", "cond_mult_pct", [0.100]),
    ("fcso-8:hydrogel-captured-singlets", "hydrogel_singlets", [100000.0, 0.800, 0.100]),
    ("fcso-8:spherical-droplet-volume", "sphere_vol", [25.0]),
    ("fcso-8:barnyard-true-multiplet-rate", "exact", [3.20 / (2.0 * 0.50 * 0.50)]),
    ("fcso-9:umi-collision-occupancy", "umi_occ", [4096.0, 2048.0]),
    ("fcso-9:lander-waterman-saturation", "lw_sat_pct", [10000.0, 20000.0]),
    ("fcso-9:marginal-umi-discovery", "exact", [100.0 * math.exp(-3.0)]),
    ("fcso-9:sequencing-read-budget", "exact", [(8000.0 * 40000.0 / 0.640) / 1e6]),
    ("fcso-10:library-size-lognorm", "lognorm", [18.0, 6000.0, 10000.0]),
    ("fcso-10:nb-overdispersed-variance", "exact", [20.0 + 0.150 * (20.0**2)]),
    ("fcso-10:nb-zero-probability", "nb_p0_pct", [1.00, 0.500]),
    ("fcso-10:nb-pearson-residual", "pearson_z", [14.0, 4.00, 0.250]),
    ("fcso-11:marchenko-pastur-edge", "mp_edge", [2000.0, 8000.0, 1.00]),
    ("fcso-11:snn-jaccard-weight", "exact", [100.0 * 12.0 / (20.0 + 20.0 - 12.0)]),
    ("fcso-11:leiden-modularity-contribution", "exact", [360.0 / 1000.0 - 1.00 * ((400.0 / 1000.0) ** 2)]),
    ("fcso-11:silhouette-coefficient", "exact", [(8.00 - 3.20) / 8.00]),
    ("fcso-12:icc-design-effect", "deff", [500.0, 0.050]),
    ("fcso-12:pseudobulk-log2-fc", "exact", [math.log2(240.0 / 60.0)]),
    ("fcso-12:bh-fdr-qvalue", "exact", [0.000250 * 12000.0 / 15.0]),
    ("fcso-13:instantaneous-rna-velocity", "exact", [1.00 * 12.0 - 0.250 * 28.0]),
    ("fcso-13:mrna-degradation-halflife", "exact", [math.log(2.0) / 0.350]),
    ("fcso-13:unspliced-induction-transient", "exact", [10.0 * (1.0 - math.exp(-2.00 * 0.500))]),
    ("fcso-13:velocity-cosine-similarity", "exact", [(3.0 * 4.0 + 4.0 * 3.0) / (5.0 * 5.0)]),
    ("fcso-14:cite-seq-clr-transform", "clr_first", [99.0, 9.0, 9.0, 0.0]),
    ("fcso-14:scatac-tfidf-score", "tfidf", [2.0, 5000.0, 10000.0, 250.0, 10000.0]),
    ("fcso-14:scatac-frip-pct", "exact", [100.0 * 7920.0 / 14400.0]),
    ("fcso-14:wnn-softmax-weight", "wnn_softmax_pct", [1.60, 2.80]),
    ("fcso-15:spot-expected-cells", "spot_cells", [27.5, 0.00250]),
    ("fcso-15:hexagonal-fill-fraction", "hex_fill_pct", [27.5, 100.0]),
    ("fcso-15:lateral-diffusion-blur-radius", "exact", [math.sqrt(4.0 * 2.50 * 900.0)]),
    ("fcso-15:morans-i-linear-niche", "exact", [(6.0 / 10.0) * (24.0 / 24.0)]),
    ("fcso-16:ambient-soup-spurious-umis", "exact", [4000.0 * 0.120 * 0.0250]),
    ("fcso-16:sequential-qc-retention-pct", "exact", [100.0 * 0.820 * 0.930]),
    ("fcso-16:end-to-end-pipeline-yield", "exact", [100.0 * 0.80 * 0.60 * 0.50 * 0.75]),
]

VARIANT_CASES = [
    ("fcso-1:core-stream-radius", "q-02", "core_radius", [100.0, 0.240, 10.0]),
    ("fcso-2:mie-size-parameter", "q-02", "mie_x", [0.200, 1.333, 0.488]),
    ("fcso-3:photoelectron-shot-noise-cv", "q-02", "shot_cv_pct", [1.44, 1600.0]),
    ("fcso-4:single-stain-spillover-pct", "q-02", "exact", [100.0 * 14000.0 / 40000.0]),
    ("fcso-4:two-channel-compensated-x2", "q-02", "comp_2x2_x2", [20000.0, 6950.0, 0.25, 0.10]),
    ("fcso-5:hierarchical-gating-root-pct", "q-02", "exact", [100.0 * 0.95 * 0.72 * 0.92 * 0.60 * 0.45]),
    ("fcso-6:purity-mode-poisson-yield", "q-02", "exp_yield_pct", [0.380, 1.50]),
    ("fcso-7:two-dye-vif-inflation", "q-02", "vif", [0.600]),
    ("fcso-8:conditional-multiplet-rate", "q-02", "cond_mult_pct", [0.300]),
    ("fcso-8:hydrogel-captured-singlets", "q-02", "hydrogel_singlets", [100000.0, 0.800, 0.200]),
    ("fcso-9:umi-collision-occupancy", "q-02", "umi_occ", [1048576.0, 2048.0]),
    ("fcso-10:library-size-lognorm", "q-02", "lognorm", [18.0, 2000.0, 10000.0]),
    ("fcso-11:marchenko-pastur-edge", "q-02", "mp_edge", [2000.0, 2000.0, 1.00]),
    ("fcso-12:icc-design-effect", "q-02", "deff", [1000.0, 0.050]),
    ("fcso-13:instantaneous-rna-velocity", "q-02", "exact", [1.00 * 4.00 - 0.250 * 40.0]),
    ("fcso-14:cite-seq-clr-transform", "q-02", "clr_first", [999.0, 9.0, 9.0, 0.0]),
    ("fcso-15:spot-expected-cells", "q-02", "spot_cells", [5.00, 0.00250]),
    ("fcso-16:ambient-soup-spurious-umis", "q-02", "exact", [4000.0 * 0.250 * 0.0250]),
]

DI_CASES = [
    ("fcso-1:off-axis-velocity-cv-audit", "core_edge_velocity_pct", "exact", [100.0 * (1.0 - (20.0 / 100.0) ** 2)]),
    ("fcso-2:laser-pinhole-delay-audit", "inter_laser_delay_us", "exact", [120.0 / 8.00]),
    ("fcso-3:apd-vs-pmt-far-red-audit", "snr_ratio_fold", "apd_pmt_snr", [0.70, 2.20, 0.10, 1.50]),
    ("fcso-4:ssm-panel-design-audit", "ssm_1_to_2", "ssm", [260.0, 100.0, 16000.0]),
    ("fcso-5:rare-event-poisson-cv-audit", "rare_event_cv_pct", "exact", [100.0 / math.sqrt(250.0)]),
    ("fcso-6:drop-delay-flight-time-audit", "flight_delay_us", "exact", [7.50e-3 / 20.0 * 1e6]),
    ("fcso-7:autofluorescence-residual-audit", "residual_l2_norm", "exact", [math.hypot(300.0, 400.0)]),
    ("fcso-8:dual-poisson-bottleneck-audit", "dual_poisson_singlet_pct", "dual_pois_pct", [0.100, 0.100]),
    ("fcso-9:umi-sequencing-error-audit", "expected_mutated_reads", "phantom_reads", [1000.0, 0.0020, 10.0]),
    ("fcso-10:compositional-bias-audit", "apparent_drop_pct", "exact", [50.0]),
    ("fcso-11:pca-variance-umap-audit", "top_pc_variance_pct", "exact", [100.0 * 630.0 / 2000.0]),
    ("fcso-12:donor-vs-cells-power-audit", "neff_gain_fold", "exact", [(1.0 + 1999.0 * 0.10) / (1.0 + 499.0 * 0.10)]),
    ("fcso-13:murk-velocity-reversal-audit", "misfit_velocity_per_h", "exact", [1.00 * 15.0 - 0.250 * 80.0]),
    ("fcso-14:dsb-empty-droplet-audit", "dsb_z_score", "exact", [(3.80 - 2.20) / 0.400]),
    ("fcso-15:spot-deconvolution-composition-audit", "cell_type_a_pct", "exact", [100.0 * (76.0 - 20.0) / (100.0 - 20.0)]),
    ("fcso-16:mito-excess-confounding-audit", "mito_excess_pp", "exact", [11.80 - 4.50]),
]

STRUCTURED_QIDS = [
    "fcso-5:gating-controls-structured",
    "fcso-7:spectral-unmixing-structured",
    "fcso-12:pseudobulk-de-structured",
    "fcso-14:multimodal-integration-structured",
    "fcso-16:aging-qc-audit-structured",
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def encode_csv_rows(header: list[str], rows: list[list[object]]) -> dict[str, str]:
    lines = [",".join(header)] + [",".join(str(cell) for cell in row) for row in rows]
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    return {"content_base64": base64.b64encode(payload).decode("ascii")}


def test_assessment_points_and_outcomes_match_question_bank():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 16
    lo_outcomes = {o["id"]: set(o["course_outcome_ids"]) for o in MANIFEST["lesson_objectives"]}
    outcomes = {o["id"] for o in MANIFEST["outcomes"]}
    all_claimed_outcomes = set()
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]
        assessed = {
            oid
            for qid in assessment["question_ids"]
            for lo_id in by_id[qid]["objective_ids"]
            for oid in lo_outcomes[lo_id]
        }
        claimed = set(assessment["objective_ids"]) & outcomes
        assert claimed == assessed, assessment["id"]
        all_claimed_outcomes |= claimed
    assert all_claimed_outcomes == outcomes


def test_package_structure_sources_objectives_and_non_clinical_scope():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Flow Cytometry, FACS, Single-Cell & Spatial Multi-Omics"
    assert MANIFEST["domain"] == "Life sciences"
    assert MANIFEST["level"] == "Year 4 / Graduate"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "cell-biology",
        "immunology",
        "optics-photonics-microscopy",
        "epigenetics-multiomics-aging-biomarkers",
        "statistics",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 16
    assert sum(len(m["lessons"]) for m in MANIFEST["modules"]) == 16
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 48
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    assert len(all_files) == 25

    # Strict PostgreSQL VARCHAR(100) ID-length guard (<= 85 chars)
    all_ids = (
        [o["id"] for o in MANIFEST["outcomes"]]
        + [o["id"] for o in MANIFEST["lesson_objectives"]]
        + [m["id"] for m in MANIFEST["modules"]]
        + [lesson["id"] for m in MANIFEST["modules"] for lesson in m["lessons"]]
        + [a["id"] for a in MANIFEST["assessments"]]
        + list(BANK)
        + [c["id"] for c in CARDS]
        + [c["id"] for c in CASES]
    )
    assert all(len(identifier) <= 85 for identifier in all_ids)

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in MANIFEST["prerequisites"]["course_ids"]:
        assert f"`{prereq_id}`" in syllabus_text, prereq_id
    for w in range(1, 15):
        assert f"| {w} |" in syllabus_text, w

    all_lo_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    assert all(
        o["course_outcome_ids"] and set(o["course_outcome_ids"]) <= outcome_ids
        for o in MANIFEST["lesson_objectives"]
    )

    lesson_ids = set()
    for module in MANIFEST["modules"]:
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS
        for sid in module["source_ids"]:
            assert module["id"] in REGISTRY[sid]["mapped_modules"], (module["id"], sid)
        for lesson in module["lessons"]:
            assert "*" not in lesson["worked_example"], lesson["id"]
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
            assert "](" not in text, lesson["reading"]

    assert len(lesson_ids) == 16
    assert set(MANIFEST["learner_resources"]) == {
        "data/facs-gating-qc-synthetic.csv",
        "data/aging-tissue-scrna-qc-synthetic.csv",
    }

    # ContentRepository runtime load check across all 16 lessons and 2 CSV learner resources
    repo = ContentRepository(ROOT / "content")
    course_summary = repo.course(CID)
    assert course_summary.lesson_count == 16
    for lid in sorted(lesson_ids):
        assert repo.lesson(CID, lid).markdown
    for res_path in MANIFEST["learner_resources"]:
        assert repo.learner_resource(CID, res_path)

    assert len(BANK) == 120
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
        "file_upload": sum(q["type"] == "file_upload" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
    } == {
        "numeric": 61,
        "symbolic": 2,
        "graph": 2,
        "structured": 5,
        "file_upload": 2,
        "data_interpretation": 16,
        "single_choice": 16,
        "multiple_select": 16,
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

    near_100_checked = 0
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert var in q["prompt"], (q["id"], var)
        elif q["type"] == "structured":
            assert len(q["response_fields"]) == 4, q["id"]
        elif q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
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
    assert near_100_checked >= 1

    # 80 retrieval cards (5 per lesson, plain-text fronts with zero $ or \)
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for lid in lesson_ids:
        assert sum(c["lesson_id"] == lid for c in CARDS) == 5, lid
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert card["objective_ids"] and set(card["objective_ids"]) <= all_lo_ids, card["id"]
        assert "$" not in card["front"] and "\\" not in card["front"], card["id"]
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40

    # 6 zero-point Case Studio prompts
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        "fcso:project-m1-fluidics-optics",
        "fcso:project-m2-comp-spectral-facs",
        "fcso:project-m3-droplet-umi-norm",
        "fcso:project-m4-clustering-pseudobulk",
        "fcso:project-m5-multimodal-spatial",
        "fcso:case-6-aging-tissue-qc-scope",
    }
    for case in CASES:
        assert case["mode"] == "self-assessment"
        assert all(item["points"] == 0 for item in case["rubric"]), case["id"]

    # Source provenance: ONLY the 3 vetted link-only fcso-* IDs and all 3 used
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

    # Non-clinical / non-diagnostic / non-therapeutic disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/cytometry-single-cell-aging-qc-project-guide.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-clinical",
        "non-diagnostic",
        "non-therapeutic",
        "synthetic-original",
        "computational",
        "clia",
        "fda",
        "irb",
        "hobby",
        "ai assistance",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero 9+ decimal digits ANYWHERE, zero CRLF, zero ](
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
        text = path.read_text(encoding="utf-8")
        assert not long_dec.search(text), path
        if path.suffix in {".md", ".csv"}:
            prose = "".join(p for p in code_span.split(text) if not code_span.fullmatch(p))
            assert not raw_exp_any_case.search(prose), path
            assert "](" not in text, path
        elif path.suffix == ".json":
            walk_json(json.loads(text), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list[float]):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))
    ).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_recompute_and_grade(
    qid: str, vid: str, family: str, params: list[float]
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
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
    wrong_hi = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    wrong_lo = expected - max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_hi, spec["unit"])})
    ).correct, (qid, fid, "hi")
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_lo, spec["unit"])})
    ).correct, (qid, fid, "lo")


def test_choice_and_structured_items_grade():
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
        symbolic_cases=[
            (
                "fcso-4:symbolic-two-channel-compensation",
                "Y_1 / (1 - s_12 * s_21) - (s_21 * Y_2) / (1 - s_12 * s_21)",
                "Y_1 - s_21 * Y_2",
            ),
            (
                "fcso-6:symbolic-facs-sort-purity",
                "1 / (1 + eps * r_n / r_t)",
                "r_t / (r_t + r_n)",
            ),
        ],
        graph_qids=[
            "fcso-3:graph-stain-index-titration",
            "fcso-8:graph-poisson-singlet-curve",
        ],
    )


def test_file_upload_csv_datasets_and_grading():
    # 1. Lesson 5 FACS gating QC synthetic CSV & file_upload item
    facs_rows = load_csv("data/facs-gating-qc-synthetic.csv")
    assert len(facs_rows) == 12
    assert all(r["data_status"] == "synthetic-original" for r in facs_rows)
    facs_groups: dict[str, list[float]] = {}
    for row in facs_rows:
        facs_groups.setdefault(row["group_id"], []).append(float(row["viable_singlet_pct"]))
    assert set(facs_groups) == {"young_ctrl", "aged_ctrl", "aged_treat"}

    q5 = BANK["fcso-5:csv-facs-gating-qc-upload"]
    checks5 = {(c["row_id"], c["column"]): c for c in q5["solution_spec"]["validation_spec"]["checks"]}
    summary5_rows = []
    for gid in ("young_ctrl", "aged_ctrl", "aged_treat"):
        vals = facs_groups[gid]
        assert checks5[(gid, "replicate_count")]["answer"] == len(vals)
        mean_val = sum(vals) / len(vals)
        assert checks5[(gid, "mean_viable_singlet_pct")]["answer"] == pytest.approx(mean_val, abs=1e-6)
        summary5_rows.append([gid, len(vals), f"{mean_val:.2f}"])

    header5 = ["group_id", "replicate_count", "mean_viable_singlet_pct"]
    res5_full = grade(q5, AttemptRequest(response=encode_csv_rows(header5, summary5_rows)))
    assert res5_full.correct is True and res5_full.score == pytest.approx(6.0)
    assert res5_full.feedback.diagnosis == "csv_results_complete"

    partial5_rows = [summary5_rows[0], ["aged_ctrl", 99, "10.0"], ["aged_treat", 99, "10.0"]]
    res5_partial = grade(q5, AttemptRequest(response=encode_csv_rows(header5, partial5_rows)))
    assert res5_partial.correct is False and res5_partial.score == pytest.approx(2.0)
    assert res5_partial.feedback.diagnosis == "csv_results_partial"

    wrong5_rows = [[gid, 99, "10.0"] for gid in ("young_ctrl", "aged_ctrl", "aged_treat")]
    res5_wrong = grade(q5, AttemptRequest(response=encode_csv_rows(header5, wrong5_rows)))
    assert res5_wrong.correct is False and res5_wrong.score == 0.0
    assert res5_wrong.feedback.diagnosis == "csv_results_incorrect"

    res5_bad = grade(q5, AttemptRequest(response=encode_csv_rows(["wrong_col", "a", "b"], summary5_rows)))
    assert res5_bad.correct is False and res5_bad.score == 0.0
    assert res5_bad.feedback.diagnosis == "malformed_upload"

    # 2. Lesson 16 aging tissue scRNA-seq QC synthetic CSV & file_upload item
    scrna_rows = load_csv("data/aging-tissue-scrna-qc-synthetic.csv")
    assert len(scrna_rows) == 12
    assert all(r["data_status"] == "synthetic-original" for r in scrna_rows)
    mito_groups: dict[str, list[float]] = {}
    umi_groups: dict[str, list[float]] = {}
    for row in scrna_rows:
        mito_groups.setdefault(row["cohort_id"], []).append(float(row["mito_pct"]))
        umi_groups.setdefault(row["cohort_id"], []).append(float(row["median_umi"]))
    assert set(mito_groups) == {"young_cohort", "aged_vehicle", "aged_perturbed"}

    q16 = BANK["fcso-16:csv-aging-scrna-qc-upload"]
    checks16 = {(c["row_id"], c["column"]): c for c in q16["solution_spec"]["validation_spec"]["checks"]}
    summary16_rows = []
    for cid in ("young_cohort", "aged_vehicle", "aged_perturbed"):
        m_vals = mito_groups[cid]
        u_vals = umi_groups[cid]
        assert checks16[(cid, "donor_count")]["answer"] == len(m_vals)
        mean_m = sum(m_vals) / len(m_vals)
        mean_u = sum(u_vals) / len(u_vals)
        assert checks16[(cid, "mean_mito_pct")]["answer"] == pytest.approx(mean_m, abs=1e-6)
        assert checks16[(cid, "mean_median_umi")]["answer"] == pytest.approx(mean_u, abs=1e-6)
        summary16_rows.append([cid, len(m_vals), f"{mean_m:.2f}", f"{mean_u:.1f}"])

    header16 = ["cohort_id", "donor_count", "mean_mito_pct", "mean_median_umi"]
    res16_full = grade(q16, AttemptRequest(response=encode_csv_rows(header16, summary16_rows)))
    assert res16_full.correct is True and res16_full.score == pytest.approx(9.0)
    assert res16_full.feedback.diagnosis == "csv_results_complete"

    partial16_rows = [summary16_rows[0], ["aged_vehicle", 99, "99.0", "1.0"], ["aged_perturbed", 99, "99.0", "1.0"]]
    res16_partial = grade(q16, AttemptRequest(response=encode_csv_rows(header16, partial16_rows)))
    assert res16_partial.correct is False and res16_partial.score == pytest.approx(3.0)
    assert res16_partial.feedback.diagnosis == "csv_results_partial"

    wrong16_rows = [[cid, 99, "99.0", "1.0"] for cid in ("young_cohort", "aged_vehicle", "aged_perturbed")]
    res16_wrong = grade(q16, AttemptRequest(response=encode_csv_rows(header16, wrong16_rows)))
    assert res16_wrong.correct is False and res16_wrong.score == 0.0
    assert res16_wrong.feedback.diagnosis == "csv_results_incorrect"
