"""Medicinal Chemistry 0.3.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/medicinal-chemistry"
CID = "medicinal-chemistry"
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

R_KJ = 8.314462618e-3
KCAL_TO_KJ = 4.184
R_KCAL = R_KJ / KCAL_TO_KJ
T_298 = 298.15
T_310 = 310.15
KB = 1.380649e-23
H_PLANCK = 6.62607015e-34
LN2 = math.log(2.0)
LN10 = math.log(10.0)


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def cheng_prusoff_ki(ic50_nm: float, substrate_um: float, km_um: float) -> float:
    return ic50_nm / (1.0 + substrate_um / km_um)


def clint_u(t_half_min: float, c_prot_mg_ml: float, fu_inc: float) -> float:
    return (1000.0 * LN2) / (t_half_min * c_prot_mg_ml * fu_inc)


def pampa_pe_1e6(
    vd_ml: float, va_ml: float, area_cm2: float, time_s: float, cd0_um: float, ca_um: float
) -> float:
    c_eq = (vd_ml * cd0_um) / (vd_ml + va_ml)
    pe_cm_s = -(vd_ml * va_ml) / ((vd_ml + va_ml) * area_cm2 * time_s) * math.log(1.0 - ca_um / c_eq)
    return pe_cm_s * 1.0e6


def eval_mpo_candidate(row: dict[str, str]) -> dict[str, float]:
    ki_nm = float(row["ki_nM"])
    pki = -math.log10(ki_nm * 1.0e-9)
    le = ((R_KCAL * T_298 * LN10) * pki) / float(row["n_ha"])
    lle = pki - float(row["logd_74"])
    clu = clint_u(float(row["t_half_mic_min"]), float(row["c_prot_mg_ml"]), float(row["fu_inc"]))
    p_ab = float(row["p_app_ab_1e6_cm_s"])
    er = float(row["p_app_ba_1e6_cm_s"]) / p_ab
    sherg = float(row["ki_herg_nM"]) / ki_nm
    return {
        "pki": pki,
        "le": le,
        "lle": lle,
        "cl_int_u": clu,
        "p_ab": p_ab,
        "er": er,
        "s_herg": sherg,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/sar-adme-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/ligand-mpo-rehearsal.csv")}
    r1m = eval_mpo_candidate(reh["R_LIG_1"])

    dg1 = R_KJ * T_298 * math.log(15.0e-9)
    tds1b = -52.0 - R_KJ * T_298 * math.log(25.0e-9)

    le2 = ((R_KCAL * T_298 * LN10) * 8.20) / 26.0
    lle2 = (-math.log10(12.5e-9)) - 2.60

    ki3 = cheng_prusoff_ki(96.0, 150.0, 50.0)
    tau3_min = (1.0 / (2.50e6 * 0.200e-9)) / 60.0

    logd4 = 3.80 - math.log10(1.0 + 10.0 ** (8.40 - 7.40))
    sol4 = 4.50 * (1.0 + 10.0 ** (7.20 - 5.20))

    ddg5 = R_KJ * T_298 * math.log(640.0 / 3.20)
    krac5 = (KB * T_310 / H_PLANCK) * math.exp(-104.0 / (R_KJ * T_310))
    thalf5_h = (LN2 / (2.0 * krac5)) / 3600.0

    pka6 = 4.20 - 1.05 * 0.54
    ratio6 = 10.0 ** (7.40 - (9.80 - 2.90))

    logp0_7 = 1.96 / (2.0 * 0.35)
    sali7 = abs(8.60 - 5.40) / (1.0 - 0.92)

    kobs8 = (4.20e-3 * 60.0) / (120.0 + 60.0)
    eff8 = 4.20e-3 / 120.0e-9

    a9 = 100.0 * (1.0 - (1.80 * math.exp(-1.20) - 0.600 * math.exp(-3.60)) / (1.80 - 0.600))
    tmax9 = math.log(1.80 / 0.600) / (1.80 - 0.600)

    clu10 = clint_u(23.1, 0.500, 0.600)
    eh10 = (0.150 * 200.0) / (20.0 + 0.150 * 200.0)

    sherg11 = 2700.0 / 4.50
    ftrap11 = (48.0 * 0.00500) / (48.0 * 0.00500 + 0.120)

    pe12 = pampa_pe_1e6(0.200, 0.200, 0.300, 14400.0, 100.0, 18.0) * 1.0e-6
    kpuu12 = 12.0 / (12.0 + 28.0)

    mc02, mc06 = traces["MC02"], traces["MC06"]
    mc02_ki = cheng_prusoff_ki(float(mc02["ic50_nM"]), float(mc02["substrate_uM"]), float(mc02["km_uM"]))
    mc06_pe = pampa_pe_1e6(
        float(mc06["pampa_vd_ml"]),
        float(mc06["pampa_va_ml"]),
        float(mc06["pampa_area_cm2"]),
        float(mc06["pampa_time_s"]),
        float(mc06["pampa_cd0_uM"]),
        float(mc06["pampa_ca_uM"]),
    ) * 1.0e-6

    mpo14 = 0.30 * 0.85 + 0.30 * 0.60 + 0.20 * 0.90 + 0.20 * 0.75
    fh14 = 20.0 / (20.0 + 0.100 * 100.0)

    ki16 = cheng_prusoff_ki(60.0, 100.0, 25.0)
    dg16 = R_KJ * T_298 * math.log(ki16 * 1.0e-9)
    clu16 = clint_u(30.0, 0.50, 0.50)
    eh16 = (0.100 * 1.80 * clu16) / (20.0 + 0.100 * 1.80 * clu16)

    ic50_m1_17 = 5.0 + 4.0 / 2.0
    delta_17 = abs(25.0 - ic50_m1_17)

    dg_cp1 = -42.0 - T_310 * (-0.0120) + (-1.80) * ((T_310 - T_298) - T_310 * math.log(T_310 / T_298))
    ge2 = (R_KCAL * T_298 * LN10 * (7.15 - 5.40)) / 5.0
    ki3_tight = (29.4 - 22.0 / 2.0) / (1.0 + 160.0 / 40.0)
    logd4_amph = 3.10 - math.log10(1.0 + 10.0 ** (6.40 - 7.40) + 10.0 ** (7.40 - 7.90))
    ddg5_macro = 1.90 - R_KJ * T_298 * math.log(36.0 / 3.0)
    taft6 = 10.0 ** (2.10 * 0.55 + 0.85 * (-0.92))
    dddg7 = -R_KJ * T_298 * LN10 * (8.20 - 6.90 - 6.70 + 6.00)
    ic50_8 = (180.0 * LN2) / (2.50e-3 * 900.0 - LN2)
    k_p9 = 1.20 + 0.400
    cmax9 = (1.20 / k_p9) * 80.0 * ((0.400 / k_p9) ** (0.400 / (k_p9 - 0.400)))
    kie10 = (0.0540 + 0.0180) / (0.0540 / 7.00 + 0.0180)
    span11 = 81.0 ** (1.0 / 2.80)
    dn12 = (3.0 * 7.20e-6 * 4.00e-5 * 10800.0) / (1.25 * (2.00e-3 ** 2))

    return {
        f"{CID}-1:dg-from-kd": (dg1, "kJ/mol"),
        f"{CID}-1:tds-from-dh-dg": (tds1b, "kJ/mol"),
        f"{CID}-1:vant-hoff-cp-dg": (dg_cp1, "kJ/mol"),
        f"{CID}-2:ligand-efficiency": (le2, ""),
        f"{CID}-2:lle-calculation": (lle2, ""),
        f"{CID}-2:group-efficiency-ge": (ge2, ""),
        f"{CID}-3:cheng-prusoff-ki": (ki3, "nM"),
        f"{CID}-3:residence-time-min": (tau3_min, "min"),
        f"{CID}-3:morrison-tight-ki": (ki3_tight, "nM"),
        f"{CID}-4:logd-base": (logd4, ""),
        f"{CID}-4:ph-solubility": (sol4, "mg/L"),
        f"{CID}-4:ampholyte-logd-ph": (logd4_amph, ""),
        f"{CID}-5:eudismic-ddg": (ddg5, "kJ/mol"),
        f"{CID}-5:atropisomer-half-life": (thalf5_h, "h"),
        f"{CID}-5:macrocycle-preorg-ddg": (ddg5_macro, "kJ/mol"),
        f"{CID}-6:hammett-pka": (pka6, ""),
        f"{CID}-6:fluorine-amine-pka": (ratio6, ""),
        f"{CID}-6:taft-rate-ratio": (taft6, ""),
        f"{CID}-7:hansch-optimal-logp": (logp0_7, ""),
        f"{CID}-7:sali-activity-cliff": (sali7, ""),
        f"{CID}-7:double-mutant-coupling": (dddg7, "kJ/mol"),
        f"{CID}-8:kobs-covalent": (kobs8, "1/s"),
        f"{CID}-8:kinact-ki-ratio": (eff8, "M^-1*s^-1"),
        f"{CID}-8:covalent-ic50-time": (ic50_8, "nM"),
        f"{CID}-9:sequential-prodrug-active": (a9, "μM"),
        f"{CID}-9:linker-peak-time": (tmax9, "h"),
        f"{CID}-9:bateman-prodrug-cmax": (cmax9, "μM"),
        f"{CID}-10:unbound-clint": (clu10, "μL/(min*mg)"),
        f"{CID}-10:well-stirred-eh": (eh10, ""),
        f"{CID}-10:kie-metabolic-switching": (kie10, ""),
        f"{CID}-11:herg-selectivity": (sherg11, ""),
        f"{CID}-11:gsh-trapping-fraction": (ftrap11, ""),
        f"{CID}-11:hill-dynamic-span": (span11, ""),
        f"{CID}-12:pampa-pe": (pe12, "cm/s"),
        f"{CID}-12:kpuu-partition": (kpuu12, ""),
        f"{CID}-12:bcs-dissolution-number": (dn12, ""),
        f"{CID}-13:mc02-ki": (mc02_ki, "nM"),
        f"{CID}-13:mc06-pe": (mc06_pe, "cm/s"),
        f"{CID}-14:mpo-desirability-score": (mpo14, ""),
        f"{CID}-14:coupled-clint-eh": (fh14, ""),
        f"{CID}-project-guide:rehearsal-r1-le": (r1m["le"], ""),
        f"{CID}-project-guide:rehearsal-r1-clint-u": (r1m["cl_int_u"], "μL/(min*mg)"),
        f"{CID}-15:synth-ki-dg": (dg16, "kJ/mol"),
        f"{CID}-15:synth-clint-eh": (eh16, ""),
        f"{CID}-16:discrim-morrison-ic50": (ic50_m1_17, "nM"),
        f"{CID}-16:discrim-delta-ic50": (delta_17, "nM"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/sar-adme-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/ligand-mpo-rehearsal.csv")}
    r2m = eval_mpo_candidate(reh["R_LIG_2"])
    mc03, mc06 = traces["MC03"], traces["MC06"]

    krac5_v = (KB * T_310 / H_PLANCK) * math.exp(-108.0 / (R_KJ * T_310))
    clu16_v = clint_u(45.0, 0.50, 0.40)

    return {
        (f"{CID}-1:dg-from-kd", "dg-02"): (R_KJ * T_310 * math.log(4.00e-9), "kJ/mol"),
        (f"{CID}-1:tds-from-dh-dg", "tds-02"): (-31.5 - R_KJ * T_298 * math.log(8.00e-9), "kJ/mol"),
        (f"{CID}-2:ligand-efficiency", "le-02"): (((R_KCAL * T_298 * LN10) * 7.50) / 32.0, ""),
        (f"{CID}-2:lle-calculation", "lle-02"): ((-math.log10(40.0e-9)) - 3.85, ""),
        (f"{CID}-3:cheng-prusoff-ki", "ki-02"): (cheng_prusoff_ki(180.0, 80.0, 20.0), "nM"),
        (f"{CID}-3:residence-time-min", "tau-02"): ((1.0 / (4.00e5 * 0.500e-9)) / 60.0, "min"),
        (f"{CID}-4:logd-base", "logd-02"): (3.40 - math.log10(1.0 + 10.0 ** (7.40 - 4.90)), ""),
        (f"{CID}-4:ph-solubility", "sol-02"): (2.20 * (1.0 + 10.0 ** (6.80 - 4.80)), "mg/L"),
        (f"{CID}-5:eudismic-ddg", "er-02"): (R_KJ * T_298 * math.log(900.0 / 1.50), "kJ/mol"),
        (f"{CID}-5:atropisomer-half-life", "atrop-02"): ((LN2 / (2.0 * krac5_v)) / 3600.0, "h"),
        (f"{CID}-6:hammett-pka", "ham-02"): (4.60 - 2.80 * 0.34, ""),
        (f"{CID}-6:fluorine-amine-pka", "f-02"): (10.0 ** (7.40 - (9.50 - 1.60)), ""),
        (f"{CID}-7:hansch-optimal-logp", "hansch-02"): (2.10 / (2.0 * 0.42), ""),
        (f"{CID}-7:sali-activity-cliff", "sali-02"): (abs(8.50 - 6.10) / (1.0 - 0.88), ""),
        (f"{CID}-8:kobs-covalent", "kobs-02"): ((6.00e-3 * 150.0) / (250.0 + 150.0), "1/s"),
        (f"{CID}-8:kinact-ki-ratio", "eff-02"): (6.00e-3 / 250.0e-9, "M^-1*s^-1"),
        (f"{CID}-9:sequential-prodrug-active", "prod-02"): (
            80.0 * (1.0 - (1.20 * math.exp(-1.20) - 0.400 * math.exp(-3.60)) / (1.20 - 0.400)),
            "μM",
        ),
        (f"{CID}-9:linker-peak-time", "peak-02"): (math.log(1.20 / 0.400) / (1.20 - 0.400), "h"),
        (f"{CID}-10:unbound-clint", "clint-02"): (clint_u(34.66, 0.400, 0.500), "μL/(min*mg)"),
        (f"{CID}-10:well-stirred-eh", "eh-02"): ((0.080 * 350.0) / (21.0 + 0.080 * 350.0), ""),
        (f"{CID}-11:herg-selectivity", "herg-02"): (1800.0 / 12.0, ""),
        (f"{CID}-11:gsh-trapping-fraction", "gsh-02"): (
            (60.0 * 0.00400) / (60.0 * 0.00400 + 0.180),
            "",
        ),
        (f"{CID}-12:pampa-pe", "pampa-02"): (
            pampa_pe_1e6(0.200, 0.300, 0.240, 18000.0, 100.0, 12.0) * 1.0e-6,
            "cm/s",
        ),
        (f"{CID}-12:kpuu-partition", "kpuu-02"): (18.0 / (18.0 + 6.0), ""),
        (f"{CID}-13:mc02-ki", "mc06-ki"): (
            cheng_prusoff_ki(float(mc06["ic50_nM"]), float(mc06["substrate_uM"]), float(mc06["km_uM"])),
            "nM",
        ),
        (f"{CID}-13:mc06-pe", "mc03-pe"): (
            pampa_pe_1e6(
                float(mc03["pampa_vd_ml"]),
                float(mc03["pampa_va_ml"]),
                float(mc03["pampa_area_cm2"]),
                float(mc03["pampa_time_s"]),
                float(mc03["pampa_cd0_uM"]),
                float(mc03["pampa_ca_uM"]),
            )
            * 1.0e-6,
            "cm/s",
        ),
        (f"{CID}-14:mpo-desirability-score", "mpo-02"): (
            0.30 * 0.70 + 0.30 * 0.80 + 0.20 * 0.50 + 0.20 * 0.90,
            "",
        ),
        (f"{CID}-14:coupled-clint-eh", "fh-02"): (20.0 / (20.0 + 0.120 * 125.0), ""),
        (f"{CID}-project-guide:rehearsal-r1-le", "r2-le"): (r2m["le"], ""),
        (f"{CID}-project-guide:rehearsal-r1-clint-u", "r2-clint-u"): (r2m["cl_int_u"], "μL/(min*mg)"),
        (f"{CID}-15:synth-ki-dg", "synth-dg-02"): (
            R_KJ * T_298 * math.log(cheng_prusoff_ki(110.0, 90.0, 20.0) * 1.0e-9),
            "kJ/mol",
        ),
        (f"{CID}-15:synth-clint-eh", "synth-eh-02"): (
            (0.120 * 1.80 * clu16_v) / (20.0 + 0.120 * 1.80 * clu16_v),
            "",
        ),
        (f"{CID}-16:discrim-morrison-ic50", "morrison-02"): (8.0 + 6.0 / 2.0, "nM"),
        (f"{CID}-16:discrim-delta-ic50", "delta-02"): (abs(38.0 - 11.0), "nM"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/sar-adme-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/ligand-mpo-rehearsal.csv")}
    r1m, r2m = eval_mpo_candidate(reh["R_LIG_1"]), eval_mpo_candidate(reh["R_LIG_2"])
    mc02, mc03, mc04 = traces["MC02"], traces["MC03"], traces["MC04"]

    dg_b1 = -22.0 - 20.0
    kd_b1_nm = math.exp(dg_b1 / (R_KJ * T_298)) * 1.0e9
    et3, it3, kiapp3 = 10.0, 8.0, 2.0
    b3 = et3 + it3 + kiapp3
    eff_w1 = 2.40e-3 / 80.0e-9

    return {
        f"{CID}-1:itc-thermo-table": {
            "dg_a": -54.0 - (-12.0),
            "kd_b_nm": kd_b1_nm,
            "occ_b_pct": (150.0 / (150.0 + kd_b1_nm)) * 100.0,
            "regime": "0",
        },
        f"{CID}-2:lead-efficiency-table": {
            "le_x": ((R_KCAL * T_298 * LN10) * 7.40) / 24.0,
            "lle_x": 7.40 - 2.10,
            "bei_y": 8.30 / 0.590,
            "efficiency_verdict": "0",
        },
        f"{CID}-3:morrison-kinetics-table": {
            "vi_v0": 1.0 - (b3 - math.sqrt(b3 * b3 - 4.0 * et3 * it3)) / (2.0 * et3),
            "ic50_tight": kiapp3 + et3 / 2.0,
            "t_half_off_min": (LN2 / 3.00e-4) / 60.0,
            "assay_regime": "0",
        },
        f"{CID}-4:physchem-profile-table": {
            "f_ionized_pct": (10.0 ** (8.90 - 7.40)) / (1.0 + 10.0 ** (8.90 - 7.40)) * 100.0,
            "logd_74": 3.20 - math.log10(1.0 + 10.0 ** (8.90 - 7.40)),
            "gse_log_sw": 0.5 - 0.01 * (175.0 - 25.0) - 3.20,
            "tpsa_impact": "0",
        },
        f"{CID}-5:preorganization-table": {
            "er_index": math.log10(800.0 / 4.0),
            "f_bio_acyclic": 1.0 / (1.0 + math.exp(8.40 / (R_KJ * T_298))),
            "kd_macro_nm": 120.0 * math.exp(-9.60 / (R_KJ * T_298)),
            "preorg_mechanism": "0",
        },
        f"{CID}-6:bioisostere-swap-table": {
            "lle_bcp": 7.35 - 3.10,
            "delta_lle_bcp_phenyl": (7.35 - 3.10) - (7.20 - 3.90),
            "anion_frac_pka47": 1.0 / (1.0 + 10.0 ** (4.70 - 7.40)),
            "bioisostere_goal": "0",
        },
        f"{CID}-7:free-wilson-mmp-table": {
            "pred_f_me": 6.10 + 0.45 + 0.30,
            "pred_cl_me": 6.10 + 0.80 + 0.30,
            "non_additivity_cl_me": 6.45 - (6.10 + 0.80 + 0.30),
            "cliff_interpretation": "0",
        },
        f"{CID}-8:warhead-selectivity-table": {
            "eff_w1": eff_w1,
            "sel_w1": eff_w1 / 0.150,
            "t_half_inact_w2_s": LN2 / (8.00e-3 * 0.50),
            "warhead_choice": "0",
        },
        f"{CID}-9:ester-prodrug-table": {
            "logd74_parent": 1.60 - math.log10(1.0 + 10.0 ** (7.40 - 4.20)),
            "t_half_buffer_h": LN2 / 0.015,
            "cleavage_ratio": 2.40 / 0.015,
            "prodrug_rationale": "0",
        },
        f"{CID}-10:soft-spot-kie-table": {
            "cl_int_u_parent": clint_u(LN2 / 0.0462, 0.500, 0.400),
            "t_half_d3_min": LN2 / (0.0462 / 5.50),
            "cl_int_u_cf3": clint_u(115.5, 0.500, 0.500),
            "metabolic_strategy": "0",
        },
        f"{CID}-11:pains-aggregator-table": {
            "detergent_shift_h1": 48.0 / 0.80,
            "detergent_shift_h2": 0.14 / 0.12,
            "delta_pki_h2_herg": (-math.log10(0.12e-6)) - (-math.log10(18.0e-6)),
            "artifact_diagnosis": "0",
        },
        f"{CID}-12:caco2-efflux-table": {
            "er_e1": 16.8 / 14.0,
            "er_e2": 21.6 / 2.40,
            "kpuu_e2_est": 2.40 / 21.6,
            "efflux_mitigation": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "mc03_clint_u": clint_u(float(mc03["t_half_mic_min"]), float(mc03["c_prot_mg_ml"]), float(mc03["fu_inc"])),
            "mc04_ki_pred": cheng_prusoff_ki(float(mc04["ic50_nM"]), float(mc04["substrate_uM"]), float(mc04["km_uM"])),
            "mc02_pe_1e6": pampa_pe_1e6(
                float(mc02["pampa_vd_ml"]),
                float(mc02["pampa_va_ml"]),
                float(mc02["pampa_area_cm2"]),
                float(mc02["pampa_time_s"]),
                float(mc02["pampa_cd0_uM"]),
                float(mc02["pampa_ca_uM"]),
            ),
            "mc04_diag": "0",
        },
        f"{CID}-14:coupled-tradeoffs-table": {
            "lle_base": (-math.log10(10.0e-9)) - 3.60,
            "lle_swap": (-math.log10(12.0e-9)) - 2.20,
            "clint_u_swap": clint_u(70.0, 0.50, 0.70),
            "best_lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_lle": r1m["lle"],
            "r2_lle": r2m["lle"],
            "r1_er": r1m["er"],
            "r2_sherg": r2m["s_herg"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "pki": -math.log10(15.0e-9),
            "logd_74": 3.50 - math.log10(1.0 + 10.0 ** (8.40 - 7.40)),
            "lle": (-math.log10(15.0e-9)) - (3.50 - math.log10(1.0 + 10.0 ** (8.40 - 7.40))),
            "clint_u": clint_u(40.0, 0.50, 0.50),
        },
        f"{CID}-16:model-identifiability-table": {
            "ic50_comp_high_s": 10.0 * (1.0 + 100.0 / 20.0),
            "ic50_uncomp_high_s": 10.0 * (1.0 + 20.0 / 100.0),
            "probe_choice": "0",
        },
    }


def test_medicinal_chemistry_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["organic-chemistry", "biochemistry"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["analytical-chemistry"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert all("course_outcome_ids" in obj for obj in MANIFEST["lesson_objectives"])
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 118 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 34

    expected_num_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == expected_num_ids
    assert len(expected_num_ids) == 46
    expected_var_keys = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_variant_map()) == expected_var_keys
    expected_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == expected_di_ids
    assert len(expected_di_ids) == 17
    assert sum(1 for q in BANK.values() if q["type"] == "single_choice") == 34
    assert sum(1 for q in BANK.values() if q["type"] == "multiple_select") == 17
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    assert not list((COURSE / "assessment-specs").glob("*-candidate.json"))
    assert (COURSE / "assessment-specs/ligand-mpo-candidates.csv").is_file()

    expected_sources = {
        "medicinal-chemistry-ref-mit-ocw-5-12-syllabus",
        "medicinal-chemistry-ref-mit-ocw-5-13-syllabus",
        "medicinal-chemistry-ref-mit-ocw-5-43-syllabus",
        "medicinal-chemistry-ref-mit-ocw-5-43-notes",
        "medicinal-chemistry-ref-mit-ocw-5-07sc-syllabus",
        "medicinal-chemistry-ref-mit-ocw-7-05-syllabus",
        "medicinal-chemistry-ref-mit-ocw-5-60-syllabus",
        "medicinal-chemistry-ref-chembl-docs",
        "medicinal-chemistry-ref-pubchem-docs",
        "medicinal-chemistry-ref-rcsb-pdb",
        "medicinal-chemistry-ref-libretexts-enzymes",
        "medicinal-chemistry-ref-libretexts-kinetics",
        "medicinal-chemistry-ref-openstax-ochem",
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
    for term in ("unreviewed", "formative-only", "clinical", "fda", "ema", "dosing", "synthesis"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:phase [123] trial|ind/nda filing|mg/kg/day|human dose|patient dosing calculation|"
        r"add .{1,20} dropwise|reflux for \d+|flash chromatography|commercial distribution|"
        r"clinical trial execution|fda marketing approval)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not control_chars.search(raw), f"Control char in {path}"
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_medicinal_chemistry_numeric_items_recompute_and_grade(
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
def test_medicinal_chemistry_variant_items_recompute_and_grade(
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
def test_medicinal_chemistry_data_interpretation_items_recompute_and_grade(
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


def test_medicinal_chemistry_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert len(item["options"]) == len(set(item["options"])) >= 4
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert len(item["options"]) == len(set(item["options"])) >= 4
            assert 1 <= len(ans) < len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_medicinal_chemistry_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/sar-adme-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"quinazoline-series", "indole-series"}

    for row in traces:
        ki_pred = cheng_prusoff_ki(float(row["ic50_nM"]), float(row["substrate_uM"]), float(row["km_uM"]))
        if row["evidence_status"] == "ic50-cheng-prusoff-mismatch":
            assert abs(float(row["recorded_ki_nM"]) - ki_pred) > 50.0
        else:
            assert float(row["recorded_ki_nM"]) == pytest.approx(ki_pred, abs=0.05)

        clu_pred = clint_u(
            float(row["t_half_mic_min"]), float(row["c_prot_mg_ml"]), float(row["fu_inc"])
        )
        assert float(row["recorded_cl_int_u_ul_min_mg"]) == pytest.approx(clu_pred, abs=0.05)

        if row["evidence_status"] != "pampa-channel-unrecorded":
            pe_pred = pampa_pe_1e6(
                float(row["pampa_vd_ml"]),
                float(row["pampa_va_ml"]),
                float(row["pampa_area_cm2"]),
                float(row["pampa_time_s"]),
                float(row["pampa_cd0_uM"]),
                float(row["pampa_ca_uM"]),
            )
            assert float(row["recorded_pe_1e6_cm_s"]) == pytest.approx(pe_pred, abs=0.01)

    mc05 = next(r for r in traces if r["record_id"] == "MC05")
    assert mc05["pampa_ca_uM"] == "" and mc05["recorded_pe_1e6_cm_s"] == ""
    assert mc05["evidence_status"] == "pampa-channel-unrecorded"

    for row in load_csv("assignments/ligand-mpo-rehearsal.csv"):
        m = eval_mpo_candidate(row)
        passes = (
            m["le"] >= 0.320
            and m["lle"] >= 3.50
            and m["cl_int_u"] <= 40.0
            and m["er"] <= 2.50
            and m["p_ab"] >= 5.0
            and m["s_herg"] >= 100.0
        )
        assert passes is (row["candidate_id"] == "R_LIG_1")

    project_passing = []
    p_m2_failed_only_er = False
    for row in load_csv("assessment-specs/ligand-mpo-candidates.csv"):
        m = eval_mpo_candidate(row)
        checks = {
            "le": m["le"] >= 0.320,
            "lle": m["lle"] >= 3.50,
            "cl_int_u": m["cl_int_u"] <= 40.0,
            "er": m["er"] <= 2.50,
            "p_ab": m["p_ab"] >= 5.0,
            "s_herg": m["s_herg"] >= 100.0,
        }
        if all(checks.values()):
            project_passing.append(row["candidate_id"])
        if row["candidate_id"] == "P_M2":
            p_m2_failed_only_er = (not checks["er"]) and all(
                v for k, v in checks.items() if k != "er"
            )
    assert project_passing == ["P_M1", "P_M4"]
    assert p_m2_failed_only_er

    guide = (COURSE / "assignments/ligand-mpo-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_M1", "P_M2", "P_M3", "P_M4"):
        assert cid in guide
    assert "4.20" in guide


def test_medicinal_chemistry_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-2:symbolic-ligand-efficiency",
            "(137 / 100) * (pIC50 / N_heavy)",
            "1.37 * N_heavy / pIC50",
        ),
        (
            f"{CID}-10:symbolic-well-stirred-extraction-ratio",
            "1 - Q_h / (Q_h + f_u * CL_int)",
            "Q_h / (Q_h + f_u * CL_int)",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic" and item["points"] == 2
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True
        assert canonical_res.score == pytest.approx(item["points"]), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True
        assert equiv_res.score == pytest.approx(item["points"]), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.score == 0
        assert disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        f"{CID}-2:graph-ligand-efficiency-vs-heavy-atoms",
        f"{CID}-1:graph-receptor-occupancy-vs-normalized-concentration",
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
        assert full_res.score == pytest.approx(item["points"])
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        one_wrong_resp = {
            **full_resp,
            f"{first['id']}_x": str(first["x"] + max(first["x_tolerance"], 1.0) * 10 + 100.0),
            f"{first['id']}_y": str(first["y"] + max(first["y_tolerance"], 1.0) * 10 + 100.0),
        }
        partial_res = grade(item, AttemptRequest(response=one_wrong_resp))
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
