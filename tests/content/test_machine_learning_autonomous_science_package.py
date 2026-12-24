"""Machine Learning, Optimization & Active Experimentation 0.2.0 package validation and independent recalculations."""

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

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/machine-learning-autonomous-science"
CID = "machine-learning-autonomous-science"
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


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def norm_pdf(z: float) -> float:
    return math.exp(-0.5 * z * z) / math.sqrt(2.0 * math.pi)


def norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def calc(family: str, p: list) -> float:
    if family == "mse_list":
        return sum(r * r for r in p[0]) / len(p[0])
    if family == "mae_list":
        return sum(abs(r) for r in p[0]) / len(p[0])
    if family == "ols_slope_1d":
        xs, ys = p
        mx = sum(xs) / len(xs)
        my = sum(ys) / len(ys)
        return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    if family == "unbiased_var":
        sse, n, k = p
        return sse / (n - k)
    if family == "expected_train_mse":
        sig2, n, k = p
        return sig2 * (1.0 - k / n)
    if family == "bias_var_mse":
        sig2, bias, var = p
        return sig2 + bias * bias + var
    if family == "ridge_1d":
        s, q, lam = p
        return s / (q + lam)
    if family == "ridge_df":
        d_list, lam = p
        return sum((d * d) / (d * d + lam) for d in d_list)
    if family == "lasso_soft":
        z, lam = p
        return 0.0 if abs(z) <= lam else math.copysign(abs(z) - lam, z)
    if family == "gd_max_lr":
        return 2.0 / p[0]
    if family == "gd_opt_rate":
        L, mu = p
        return (L - mu) / (L + mu)
    if family == "gd_steps_factor":
        L, mu, factor = p
        rho = (L - mu) / (L + mu)
        return float(math.ceil(math.log(1.0 / factor) / math.log(1.0 / rho)))
    if family == "sgd_noise_floor":
        L, mu, eta, sig_g2, B = p
        return (L * eta * sig_g2) / (2.0 * mu * B)
    if family == "sigmoid":
        return 1.0 / (1.0 + math.exp(-p[0]))
    if family == "odds_ratio":
        return math.exp(p[0] * p[1])
    if family == "bce_single":
        z, y = p
        prob = 1.0 / (1.0 + math.exp(-z))
        return -(y * math.log(prob) + (1.0 - y) * math.log(1.0 - prob))
    if family == "softmax_prob":
        logits, idx = p
        m = max(logits)
        exps = [math.exp(v - m) for v in logits]
        return exps[idx] / sum(exps)
    if family == "precision":
        tp, fp = p
        return tp / (tp + fp)
    if family == "bayes_precision":
        pi, tpr, fpr = p
        return (pi * tpr) / (pi * tpr + (1.0 - pi) * fpr)
    if family == "f_beta":
        P, R, beta = p
        b2 = beta * beta
        return (1.0 + b2) * P * R / (b2 * P + R)
    if family == "cost_threshold":
        c_fp, c_fn = p
        return c_fp / (c_fp + c_fn)
    if family == "ece_bins":
        bins = p[0]
        return sum(n * abs(acc - conf) for n, conf, acc in bins) / sum(n for n, _, _ in bins)
    if family == "ece_gaps":
        bins = p[0]
        return sum(n * g for n, g in bins) / sum(n for n, _ in bins)
    if family == "brier_list":
        probs, ys = p
        return sum((pr - y) ** 2 for pr, y in zip(probs, ys)) / len(probs)
    if family == "temp_sigmoid":
        z, T = p
        return 1.0 / (1.0 + math.exp(-z / T))
    if family == "total_var_std":
        return math.sqrt(p[0] + p[1])
    if family == "mlp_params":
        w = p[0]
        return float(sum((w[i] + 1) * w[i + 1] for i in range(len(w) - 1)))
    if family == "he_std":
        return math.sqrt(2.0 / p[0])
    if family == "glorot_std":
        return math.sqrt(2.0 / (p[0] + p[1]))
    if family == "two_layer_relu_dw1":
        x, y, w1, b1, w2, b2 = p
        z1 = w1 * x + b1
        a1 = max(0.0, z1)
        yhat = w2 * a1 + b2
        d1 = (w2 * (yhat - y)) if z1 > 0.0 else 0.0
        return d1 * x
    if family == "conv_out_size":
        h_in, k, pad, stride = p
        return float((h_in + 2 * pad - k) // stride + 1)
    if family == "conv_params":
        c_in, c_out, k = p
        return float(c_out * (c_in * k * k + 1))
    if family == "receptive_field":
        r, j = 1, 1
        for k, s in p[0]:
            r += (k - 1) * j
            j *= s
        return float(r)
    if family == "iou":
        tp, fp, fn = p
        return tp / (tp + fp + fn)
    if family == "dice_from_iou":
        J = p[0]
        return 2.0 * J / (1.0 + J)
    if family == "rbf_kernel":
        sf2, d, ell = p
        return sf2 * math.exp(-(d * d) / (2.0 * ell * ell))
    if family == "matern32_kernel":
        sf2, d, ell = p
        u = math.sqrt(3.0) * d / ell
        return sf2 * (1.0 + u) * math.exp(-u)
    if family == "gp_1pt_post_var":
        sf2, sn2, d, ell = p
        k = sf2 * math.exp(-(d * d) / (2.0 * ell * ell))
        return sf2 - (k * k) / (sf2 + sn2)
    if family == "gp_1pt_post_mean":
        sf2, sn2, d, ell, y1 = p
        k = sf2 * math.exp(-(d * d) / (2.0 * ell * ell))
        return k * y1 / (sf2 + sn2)
    if family == "gp_2pt_sym_var":
        sf2, sn2, k12, ks = p
        return sf2 - 2.0 * (ks * ks) / (sf2 + sn2 + k12)
    if family == "ucb":
        return p[0] + p[1] * p[2]
    if family == "pi_acq":
        mu, yb, sigma, xi = p
        return norm_cdf((mu - yb - xi) / sigma)
    if family == "ei_acq":
        mu, yb, sigma, xi = p
        z = (mu - yb - xi) / sigma
        return (mu - yb - xi) * norm_cdf(z) + sigma * norm_pdf(z)
    if family == "tanimoto":
        na, nb, nab = p
        return nab / (na + nb - nab)
    if family == "tanimoto_gp_std":
        sf2, sn2, s = p
        return math.sqrt(sf2 - (sf2 * sf2 * s * s) / (sf2 + sn2))
    if family == "comp_std":
        c1, v1, c2, v2 = p
        m = c1 * v1 + c2 * v2
        return math.sqrt(c1 * (v1 - m) ** 2 + c2 * (v2 - m) ** 2)
    if family == "mahalanobis_diag":
        return math.sqrt(sum((d * d) / v for d, v in zip(p[0], p[1])))
    if family == "rank1_post_var":
        v2, cov12, v1, sn2 = p
        return v2 - (cov12 * cov12) / (v1 + sn2)
    if family == "bald_binary":
        ps = p[0]
        pb = sum(ps) / len(ps)

        def h(q: float) -> float:
            return -(q * math.log(q) + (1.0 - q) * math.log(1.0 - q))

        return h(pb) - sum(h(q) for q in ps) / len(ps)
    if family == "bcr_stop":
        return p[0] * p[1] / p[2]
    if family == "gp_ig_1pt":
        return 0.5 * math.log(1.0 + p[0] / p[1])
    if family == "psi":
        return sum((q - pv) * math.log(q / pv) for pv, q in zip(p[0], p[1]))
    if family == "kish_neff":
        ws = p[0]
        return (sum(ws) ** 2) / sum(w * w for w in ws)
    if family == "f1_diff":
        return p[0] - p[1]
    if family == "rmse":
        return math.sqrt(p[0])
    if family == "ei_sens_linear":
        mu, yb, sigma, d_sigma = p
        z = (mu - yb) / sigma
        ei0 = (mu - yb) * norm_cdf(z) + sigma * norm_pdf(z)
        return ei0 + norm_pdf(z) * d_sigma
    if family == "gp_obs_var_ratio":
        sf2, sn1, sn2 = p
        v1 = sf2 - (sf2 * sf2) / (sf2 + sn1) + sn1
        v2 = sf2 - (sf2 * sf2) / (sf2 + sn2) + sn2
        return v2 / v1
    if family == "gp_var_sep":
        sf2, l1, sn1, l2, sn2, d = p
        v1 = sf2 - (sf2 * sf2 * math.exp(-(d * d) / (l1 * l1))) / (sf2 + sn1)
        v2 = sf2 - (sf2 * sf2 * math.exp(-(d * d) / (l2 * l2))) / (sf2 + sn2)
        return abs(v2 - v1)
    raise AssertionError(f"Unknown family {family}")


NUM_CASES = [
    (f"{CID}-1:erm-mse-residuals", "mse_list", [[-0.4, 0.2, 0.6, -0.4]]),
    (f"{CID}-1:erm-mae-residuals", "mae_list", [[-0.8, 0.2, -0.1, 0.5, 0.4]]),
    (f"{CID}-1:ols-slope-normal-eq", "ols_slope_1d", [[1.0, 2.0, 3.0, 4.0], [3.0, 5.2, 6.8, 9.0]]),
    (f"{CID}-1:expected-training-mse-optimism", "expected_train_mse", [0.80, 60.0, 12.0]),
    (f"{CID}-2:bias-variance-total-mse", "bias_var_mse", [0.45, 0.30, 0.60]),
    (f"{CID}-2:ridge-1d-estimate", "ridge_1d", [40.0, 16.0, 4.0]),
    (f"{CID}-2:ridge-effective-dof", "ridge_df", [[4.0, 2.0, 0.5], 4.0]),
    (f"{CID}-2:lasso-soft-threshold", "lasso_soft", [-2.35, 0.75]),
    (f"{CID}-3:gd-stability-ceiling", "gd_max_lr", [25.0]),
    (f"{CID}-3:gd-optimal-contraction", "gd_opt_rate", [20.0, 2.0]),
    (f"{CID}-3:gd-iterations-100x", "gd_steps_factor", [20.0, 2.0, 100.0]),
    (f"{CID}-3:sgd-stationary-noise-floor", "sgd_noise_floor", [20.0, 2.0, 0.05, 16.0, 32.0]),
    (f"{CID}-4:logistic-sigmoid-prob", "sigmoid", [1.28]),
    (f"{CID}-4:logistic-odds-multiplier", "odds_ratio", [1.60, 1.0]),
    (f"{CID}-4:binary-cross-entropy-single", "bce_single", [1.28, 1.0]),
    (f"{CID}-4:softmax-class-probability", "softmax_prob", [[2.0, 1.0, 0.0], 1]),
    (f"{CID}-5:rare-event-bayes-precision", "bayes_precision", [0.010, 0.85, 0.04]),
    (f"{CID}-5:f1-from-pr", "f_beta", [0.40, 0.80, 1.0]),
    (f"{CID}-5:f2-recall-weighted", "f_beta", [0.40, 0.80, 2.0]),
    (f"{CID}-5:cost-sensitive-threshold", "cost_threshold", [1.0, 9.0]),
    (f"{CID}-6:ece-three-bins", "ece_bins", [[(200, 0.20, 0.16), (150, 0.55, 0.50), (150, 0.90, 0.80)]]),
    (f"{CID}-6:brier-score-four-samples", "brier_list", [[0.90, 0.70, 0.30, 0.10], [1.0, 0.0, 1.0, 0.0]]),
    (f"{CID}-6:temperature-scaling-prob", "temp_sigmoid", [2.40, 1.50]),
    (f"{CID}-6:total-predictive-std", "total_var_std", [0.36, 0.64]),
    (f"{CID}-7:mlp-parameter-count", "mlp_params", [[16, 64, 32, 1]]),
    (f"{CID}-7:backprop-2layer-relu-dw1", "two_layer_relu_dw1", [2.0, 4.0, 0.50, 0.20, 1.50, 0.10]),
    (f"{CID}-7:he-initialization-std", "he_std", [128.0]),
    (f"{CID}-7:glorot-initialization-std", "glorot_std", [100.0, 100.0]),
    (f"{CID}-8:conv2d-output-size", "conv_out_size", [64, 5, 2, 2]),
    (f"{CID}-8:conv2d-param-count", "conv_params", [3, 16, 3]),
    (f"{CID}-8:cnn-receptive-field", "receptive_field", [[(3, 1), (2, 2), (3, 1)]]),
    (f"{CID}-8:segmentation-iou-pixels", "iou", [720.0, 180.0, 100.0]),
    (f"{CID}-9:rbf-kernel-eval", "rbf_kernel", [4.0, 1.0, 1.0]),
    (f"{CID}-9:matern32-kernel-eval", "matern32_kernel", [4.0, 1.0, 1.0]),
    (f"{CID}-9:gp-1pt-posterior-var", "gp_1pt_post_var", [4.0, 0.25, 1.0, 1.0]),
    (f"{CID}-9:gp-1pt-posterior-mean", "gp_1pt_post_mean", [4.0, 0.25, 1.0, 1.0, 8.50]),
    (f"{CID}-10:bo-ucb-score", "ucb", [10.40, 2.0, 1.20]),
    (f"{CID}-10:bo-pi-score", "pi_acq", [10.40, 10.00, 0.40, 0.0]),
    (f"{CID}-10:bo-ei-exploit", "ei_acq", [10.40, 10.00, 0.40, 0.0]),
    (f"{CID}-10:bo-ei-explore", "ei_acq", [9.60, 10.00, 1.60, 0.0]),
    (f"{CID}-11:tanimoto-similarity-bits", "tanimoto", [48.0, 40.0, 24.0]),
    (f"{CID}-11:tanimoto-gp-bandgap-std", "tanimoto_gp_std", [0.64, 0.04, 0.375]),
    (f"{CID}-11:stoichiometric-electronegativity-std", "comp_std", [0.25, 1.20, 0.75, 3.20]),
    (f"{CID}-11:mahalanobis-applicability-distance", "mahalanobis_diag", [[4.0, 1.5, 1.0], [4.0, 1.0, 0.25]]),
    (f"{CID}-12:rank1-batch-variance-update", "rank1_post_var", [2.80, 2.40, 3.00, 0.20]),
    (f"{CID}-12:bald-epistemic-nats", "bald_binary", [[0.90, 0.10]]),
    (f"{CID}-12:stopping-bcr-ratio", "bcr_stop", [8.0, 0.45, 4.0]),
    (f"{CID}-12:gp-1pt-info-gain-nats", "gp_ig_1pt", [3.00, 0.50]),
    (f"{CID}-13:psi-three-bins", "psi", [[0.50, 0.30, 0.20], [0.20, 0.30, 0.50]]),
    (f"{CID}-13:kish-effective-sample-size", "kish_neff", [[0.20, 0.20, 0.60, 3.00]]),
    (f"{CID}-14:lab-b1-ei", "ei_acq", [10.60, 10.20, 1.20, 0.0]),
    (f"{CID}-14:lab-cal-ece-valid", "ece_gaps", [[(100, 0.01), (100, 0.03), (100, 0.03), (100, 0.04), (100, 0.06), (100, 0.07), (100, 0.08), (100, 0.08)]]),
    (f"{CID}-15:capstone-rml1-rmse", "rmse", [1.21]),
    (f"{CID}-15:capstone-rml2-ece", "ece_gaps", [[(200, 0.08), (150, 0.09), (150, 0.07)]]),
    (f"{CID}-16:synthesis-ei-linear-perturb", "ei_sens_linear", [10.60, 10.20, 1.20, -0.15]),
    (f"{CID}-16:synthesis-bcr-flipped-exact", "bcr_stop", [6.0, calc("ei_acq", [10.60, 10.20, 1.05, 0.0]), 4.0]),
    (f"{CID}-17:case-g1-g2-replicate-sep", "gp_var_sep", [4.00, 1.00, 0.250, 1.25, 2.092, 0.0]),
    (f"{CID}-17:case-obs-var-ratio-d0", "gp_obs_var_ratio", [4.00, 0.250, 2.092]),
]

VARIANT_CASES = [
    (f"{CID}-1:erm-mse-residuals", "q-02", "mse_list", [[-0.5, 0.3, 0.5, -0.3]]),
    (f"{CID}-2:bias-variance-total-mse", "q-02", "bias_var_mse", [0.36, 0.40, 0.50]),
    (f"{CID}-3:gd-stability-ceiling", "q-02", "gd_max_lr", [40.0]),
    (f"{CID}-4:logistic-sigmoid-prob", "q-02", "sigmoid", [-0.85]),
    (f"{CID}-5:rare-event-bayes-precision", "q-02", "bayes_precision", [0.020, 0.90, 0.05]),
    (f"{CID}-6:ece-three-bins", "q-02", "ece_bins", [[(160, 0.15, 0.12), (120, 0.50, 0.45), (120, 0.85, 0.75)]]),
    (f"{CID}-7:mlp-parameter-count", "q-02", "mlp_params", [[12, 32, 16, 1]]),
    (f"{CID}-8:conv2d-output-size", "q-02", "conv_out_size", [96, 3, 1, 2]),
    (f"{CID}-9:rbf-kernel-eval", "q-02", "rbf_kernel", [5.0, 2.0, 2.0]),
    (f"{CID}-10:bo-ucb-score", "q-02", "ucb", [9.80, 2.0, 1.50]),
    (f"{CID}-11:tanimoto-similarity-bits", "q-02", "tanimoto", [60.0, 50.0, 30.0]),
    (f"{CID}-12:rank1-batch-variance-update", "q-02", "rank1_post_var", [2.50, 1.80, 3.60, 0.40]),
    (f"{CID}-13:psi-three-bins", "q-02", "psi", [[0.40, 0.40, 0.20], [0.20, 0.40, 0.40]]),
    (f"{CID}-14:lab-b1-ei", "q-02", "ei_acq", [9.80, 10.20, 1.50, 0.0]),
    (f"{CID}-15:capstone-rml1-rmse", "q-02", "rmse", [0.81]),
    (f"{CID}-16:synthesis-ei-linear-perturb", "q-02", "ei_sens_linear", [10.60, 10.20, 1.20, 0.10]),
    (f"{CID}-17:case-g1-g2-replicate-sep", "q-02", "gp_var_sep", [4.00, 1.00, 0.250, 1.25, 2.092, 0.5]),
]

DI_CASES = [
    (f"{CID}-1:erm-dof-reconciliation", "unbiased_sigma2", "unbiased_var", [6.40, 20.0, 4.0]),
    (f"{CID}-2:ridge-lasso-orthonormal-audit", "ridge_coef", "ridge_1d", [0.60, 1.0, 0.80]),
    (f"{CID}-3:gd-conditioning-audit", "max_lr", "gd_max_lr", [50.0]),
    (f"{CID}-4:softmax-shift-and-separability", "p_class1", "softmax_prob", [[1002.0, 1000.0, 1000.0], 0]),
    (f"{CID}-5:imbalanced-confusion-audit", "prec", "precision", [36.0, 54.0]),
    (f"{CID}-6:calibration-reliability-audit", "ece_val", "ece_bins", [[(600, 0.25, 0.20), (400, 0.90, 0.75)]]),
    (f"{CID}-7:backprop-dying-relu-audit", "dw1_val", "two_layer_relu_dw1", [1.50, 3.0, -0.60, 0.40, 2.0, 0.0]),
    (f"{CID}-8:segmentation-dice-and-merging", "dice_val", "dice_from_iou", [0.80]),
    (f"{CID}-9:gp-2pt-symmetric-audit", "mid_var", "gp_2pt_sym_var", [4.0, 0.25, 4.0 * math.exp(-2.0), 4.0 * math.exp(-0.5)]),
    (f"{CID}-10:bo-zero-z-ei-audit", "ei_zero", "ei_acq", [11.00, 11.00, 1.50, 0.0]),
    (f"{CID}-11:scaffold-split-and-tanimoto", "analog_tan", "tanimoto", [60.0, 51.0, 51.0]),
    (f"{CID}-12:batch-stopping-audit", "bcr_val", "bcr_stop", [6.0, 0.65, 4.0]),
    (f"{CID}-13:leakage-vs-shift-audit", "leak_inflation", "f1_diff", [0.910, 0.790]),
    (f"{CID}-14:lab-b6-stopping-reconciliation", "b6_bcr", "bcr_stop", [6.0, calc("ei_acq", [10.50, 11.20, 0.60, 0.0]), 4.0]),
    (f"{CID}-15:capstone-pml2-bcr-audit", "pml2_bcr", "bcr_stop", [6.0, calc("ei_acq", [10.80, 10.50, 1.30, 0.0]), 4.0]),
    (f"{CID}-16:synthesis-coupled-flip-audit", "bcr_cost_up", "bcr_stop", [6.0, calc("ei_acq", [10.80, 10.50, 1.30, 0.0]), 4.4]),
    (f"{CID}-17:case-extrapolation-d15-audit", "sep_d15", "gp_var_sep", [4.00, 1.00, 0.250, 1.25, 2.092, 1.5]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_package_structure_provenance_sources_and_disclaimers():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Machine Learning, Optimization & Active Experimentation for Science & Labs"
    assert MANIFEST["domain"] == "Computing"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "programming", "linear-algebra", "statistics", "calculus-3"
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "numerical-methods", "autonomous-labs-automation"
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []

    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert sum(len(m["lessons"]) for m in MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51

    # Verify zero unmapped or unpracticed objectives
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    lesson_obj_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    for obj in MANIFEST["lesson_objectives"]:
        assert obj["course_outcome_ids"], obj["id"]
        assert set(obj["course_outcome_ids"]) <= outcome_ids
    practiced_objs = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert lesson_obj_ids <= practiced_objs, f"Unpracticed: {sorted(lesson_obj_ids - practiced_objs)}"

    allowed_sources = {
        "mlas-mit-6-036", "mlas-mit-6-867", "mlas-mit-6-867-syllabus",
        "mlas-mit-18-065", "mlas-nist-ai-rmf", "mlas-scikit-docs",
    }
    assert allowed_sources <= set(REGISTRY)

    lesson_ids = set()
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1000, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert set(module["source_ids"]) <= allowed_sources
        assert module["source_ids"]

    for entry in SOURCE_MAP["modules"]:
        assert set(entry["source_ids"]) <= allowed_sources
        for sid in entry["source_ids"]:
            src = REGISTRY[sid]
            assert src["permissions"] == {
                "linking": True, "quotation": False, "adaptation": False, "redistribution": False
            }
            assert src["imported_assets"] == [] and src["checksum"] is None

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
    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
        elif q["type"] == "data_interpretation":
            for fs in q["solution_spec"]["field_specs"]:
                if fs["type"] == "numeric":
                    parse_unit(fs["unit"])

    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40

    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }

    # Validate against official JSON schemas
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

    # Zero raw E-notation (case-insensitive) and zero long float decimals in learner-visible text
    raw_exp = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_rx = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    for md_path in sorted(COURSE.rglob("*.md")):
        prose = "".join(p for p in code_rx.split(md_path.read_text(encoding="utf-8")) if not code_rx.fullmatch(p))
        assert not raw_exp.findall(prose), md_path
        assert not long_dec.findall(prose), md_path

    skip = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def check_json_text(val, where):
        if isinstance(val, str):
            assert not raw_exp.findall(val), (where, val)
            assert not long_dec.findall(val), (where, val)
        elif isinstance(val, list):
            for i, it in enumerate(val):
                check_json_text(it, f"{where}[{i}]")
        elif isinstance(val, dict):
            for k, v in val.items():
                if k not in skip:
                    check_json_text(v, f"{where}.{k}")

    for jpath in [COURSE / "course.json", COURSE / "question-banks/practice.json", COURSE / "question-banks/retrieval-cards.json", COURSE / "rubrics/case-studio.json"]:
        check_json_text(json.loads(jpath.read_text(encoding="utf-8")), jpath.name)

    # Explicit non-operational and non-clinical disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "no university",
        "physical-actuator",
        "clinical decision support",
        "synthetic-original",
    ):
        assert term in scope_text, term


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
def test_data_interpretation_items_recompute_and_grade(qid: str, fid: str, family: str, params: list):
    item = BANK[qid]
    spec = next(s for s in item["solution_spec"]["field_specs"] if s["id"] == fid)
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = f"{expected:.12g}"
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid


def test_choice_and_structured_items_grade():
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
        elif item["type"] == "structured":
            good = {fs["id"]: str(fs["answer"]) for fs in item["solution_spec"]["field_specs"]}
            bad = {
                fs["id"]: str((fs["answer"] + 1) % len(rf["options"]))
                for fs, rf in zip(item["solution_spec"]["field_specs"], item["response_fields"])
            }
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_symbolic_items_grade_and_enforce_ast_allowlist():
    symbolic_cases = [
        (
            f"{CID}-2:symbolic-ridge-1d-estimator",
            "(s / n) / (1 + lam / n)",
            "s / (n - lam)",
            "exp(s) / (n + lam)",
        ),
        (
            f"{CID}-5:symbolic-f1-harmonic-mean",
            "2 / (1 / P + 1 / R)",
            "(P + R) / 2",
            "sqrt(P * R)",
        ),
    ]
    for qid, equiv_expr, wrong_expr, disallowed_expr in symbolic_cases:
        item = BANK[qid]
        spec = item["solution_spec"]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=spec["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv_expr)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong_expr)).correct, qid
        # Disallowed transcendental functions must fail closed (malformed_response)
        disallowed_res = grade(item, AttemptRequest(response=disallowed_expr))
        assert not disallowed_res.correct and disallowed_res.feedback.diagnosis == "malformed_response"
        assert equivalent(equiv_expr, spec["expression"], spec["variables"], spec["assumptions"])
        assert not equivalent(wrong_expr, spec["expression"], spec["variables"], spec["assumptions"])
        with pytest.raises(SymbolicExpressionError):
            equivalent(disallowed_expr, spec["expression"], spec["variables"], spec["assumptions"])


def test_graph_items_grade_and_recompute_means():
    for qid in (
        f"{CID}-2:graph-bias-variance-ucurve",
        f"{CID}-10:graph-gp-ucb-profile",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        assert len(pts) == 4
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            mean_y = math.fsum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"])
            assert p["y"] == pytest.approx(mean_y, abs=1e-9)
        good = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        bad = {
            **{f"{p['id']}_x": str(p["x"] + 50) for p in pts},
            **{f"{p['id']}_y": str(p["y"] + 50) for p in pts},
        }
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_lab_csv_files_preserve_missing_and_invalid_rows():
    campaigns = {r["round_id"]: r for r in load_csv("labs/dbtl-bo-campaigns-synthetic.csv")}
    assert set(campaigns) == {"B1", "B2", "B3", "B4", "B5", "B6"}
    assert all(r["data_status"] == "synthetic-original" for r in campaigns.values())
    assert campaigns["B4"]["obs_noise_var"] == "" and campaigns["B4"]["assay_cost_units"] == ""
    assert float(campaigns["B5"]["gp_prior_var"]) - float(campaigns["B5"]["gp_info_gain"]) < 0.0
    # Verify B1 passes BCR >= 1.00 and B6 stops (BCR << 1.00)
    for rid, exp_ei, exp_bcr in [
        ("B1", 0.70508, 1.05763),
        ("B2", 0.41957, 0.62935),
        ("B3", 0.70493, 1.05740),
        ("B6", 0.03603, 0.05404),
    ]:
        row = campaigns[rid]
        sigma = math.sqrt(float(row["gp_prior_var"]) - float(row["gp_info_gain"]))
        ei_val = calc("ei_acq", [float(row["gp_mean"]), float(row["incumbent_best"]), sigma, 0.0])
        bcr_val = calc("bcr_stop", [float(row["value_per_yield_unit"]), ei_val, float(row["assay_cost_units"])])
        assert ei_val == pytest.approx(exp_ei, abs=1e-4), rid
        assert bcr_val == pytest.approx(exp_bcr, abs=1e-4), rid

    cal_rows = load_csv("labs/calibration-reliability-synthetic.csv")
    assert len(cal_rows) == 10
    missing_bins = {int(r["bin_id"]) for r in cal_rows if r["observed_accuracy"] == ""}
    assert missing_bins == {5, 6}
    valid_bins = [
        (int(r["bin_count"]), float(r["mean_confidence"]), float(r["observed_accuracy"]))
        for r in cal_rows if r["observed_accuracy"] != ""
    ]
    assert sum(n for n, _, _ in valid_bins) == 800
    assert calc("ece_bins", [valid_bins]) == pytest.approx(0.05000, abs=1e-6)
    ybar = sum(n * acc for n, _, acc in valid_bins) / 800
    rel = sum(n * (conf - acc) ** 2 for n, conf, acc in valid_bins) / 800
    res = sum(n * (acc - ybar) ** 2 for n, _, acc in valid_bins) / 800
    bs = rel - res + ybar * (1.0 - ybar)
    assert bs == pytest.approx(0.16300, abs=1e-6)

    shifts = {r["split_id"]: r for r in load_csv("labs/shift-leakage-audit-synthetic.csv")}
    assert set(shifts) == {"S1", "S2", "S3", "S4", "S5"}
    f1s = {}
    for sid, r in shifts.items():
        tp, fp, fn = float(r["tp"]), float(r["fp"]), float(r["fn"])
        P = tp / (tp + fp)
        R = tp / (tp + fn)
        f1s[sid] = 2.0 * P * R / (P + R)
    assert f1s["S1"] - f1s["S3"] == pytest.approx(0.1200, abs=1e-6)
    assert f1s["S3"] - f1s["S4"] == pytest.approx(0.1600, abs=1e-6)


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float | None], set[str]]:
    rmse = math.sqrt(float(row["val_mse"]))
    bins = [
        (float(row["ece_bins_n1"]), float(row["ece_gap1"])),
        (float(row["ece_bins_n2"]), float(row["ece_gap2"])),
        (float(row["ece_bins_n3"]), float(row["ece_gap3"])),
    ]
    ece = calc("ece_gaps", [bins])
    df1 = float(row["shift_f1_id"]) - float(row["shift_f1_ood"])
    var = float(row["gp_prior_var"]) - float(row["gp_info_gain"])
    failed = set()
    if rmse > 1.25:
        failed.add("rmse")
    if ece > 0.050:
        failed.add("ece")
    if df1 > 0.100:
        failed.add("shift")
    if var <= 0.0:
        failed.add("invalid-posterior-variance")
        return {"rmse": rmse, "sigma": None, "ucb": None, "ei": None, "bcr": None, "ece": ece, "df1": df1}, failed
    sigma = math.sqrt(var)
    ucb = float(row["gp_mean"]) + float(row["ucb_kappa"]) * sigma
    ei_val = calc("ei_acq", [float(row["gp_mean"]), float(row["incumbent_best"]), sigma, 0.0])
    bcr = calc("bcr_stop", [float(row["value_per_yield_unit"]), ei_val, float(row["assay_cost_units"])])
    if ucb < 12.0:
        failed.add("ucb")
    if bcr < 1.00:
        failed.add("bcr")
    return {"rmse": rmse, "sigma": sigma, "ucb": ucb, "ei": ei_val, "bcr": bcr, "ece": ece, "df1": df1}, failed


def test_capstone_rehearsal_and_candidate_screens():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_ML_1", "R_ML_2"}
    m1, f1 = eval_capstone_row(rehearsal["R_ML_1"])
    assert f1 == set()
    assert m1["rmse"] == pytest.approx(1.1000, abs=1e-4)
    assert m1["ucb"] == pytest.approx(13.0000, abs=1e-4)
    assert m1["bcr"] == pytest.approx(1.05763, abs=1e-4)
    assert m1["ece"] == pytest.approx(0.0350, abs=1e-4)

    m2, f2 = eval_capstone_row(rehearsal["R_ML_2"])
    assert f2 == {"bcr", "ece", "shift"}
    assert m2["bcr"] == pytest.approx(0.03517, abs=1e-4)
    assert m2["ece"] == pytest.approx(0.0800, abs=1e-4)

    candidates = {r["candidate_id"]: r for r in load_csv("assessment-specs/dbtl-audit-candidates.csv")}
    assert set(candidates) == {"P_ML_1", "P_ML_2", "P_ML_3", "P_ML_4"}
    expected = {
        "P_ML_1": (1.2000, 1.05763, 0.0690, {"ece", "shift"}),
        "P_ML_2": (0.9000, 1.02356, 0.0290, set()),
        "P_ML_3": (1.5000, 0.03588, 0.0790, {"rmse", "ucb", "bcr", "ece"}),
    }
    for cid, (rmse, bcr, ece, fails) in expected.items():
        m, fl = eval_capstone_row(candidates[cid])
        assert m["rmse"] == pytest.approx(rmse, abs=1e-4), cid
        assert m["bcr"] == pytest.approx(bcr, abs=1e-4), cid
        assert m["ece"] == pytest.approx(ece, abs=1e-4), cid
        assert fl == fails, cid

    m4, f4 = eval_capstone_row(candidates["P_ML_4"])
    assert m4["sigma"] is None and m4["bcr"] is None
    assert f4 == {"invalid-posterior-variance"}

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in ("1.1000", "13.0000", "1.05763", "0.0350", "0.03517", "0.0800", "1.0236", "-0.20"):
        assert token in worked, token


def test_case_analysis_model_identifiability_recalculation():
    # Models G1 (ell=1.00, sn2=0.250) and G2 (ell=1.25, sn2=2.092), shared sf2=4.00
    assert calc("gp_var_sep", [4.00, 1.00, 0.250, 1.25, 2.092, 1.0]) < 2e-4
    sep_d0 = calc("gp_var_sep", [4.00, 1.00, 0.250, 1.25, 2.092, 0.0])
    sep_d15 = calc("gp_var_sep", [4.00, 1.00, 0.250, 1.25, 2.092, 1.5])
    obs_ratio = calc("gp_obs_var_ratio", [4.00, 0.250, 2.092])
    assert sep_d0 == pytest.approx(1.1383, abs=1e-3)
    assert sep_d15 == pytest.approx(0.2255, abs=1e-3)
    assert obs_ratio == pytest.approx(7.141, abs=1e-2)
    # Replicate probe exceeds 4 sigma under u_v = 0.25, whereas d=1.5 stays below 1 sigma
    assert sep_d0 / 0.25 > 4.5
    assert sep_d15 / 0.25 < 1.0
