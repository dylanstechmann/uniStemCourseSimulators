"""Tests for the RTOS scheduling jitter, CAN bus termination & watchdog triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.rtos_can_watchdog_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "rtos-can-bus-watchdog-and-jitter-triage"
RAW_ENOTATION_RE = re.compile(r"\b\d+(?:\.\d+)?[eE][+-]?\d+\b")
LONG_DECIMAL_RE = re.compile(r"\.\d{9,}")


@pytest.fixture(scope="module")
def library():
    return BenchLibrary(CONTENT)


def act(name: str, **params) -> dict:
    return {"name": name, "params": params}


def hidden(model, seed: int) -> dict:
    rng = random.Random(f"{model.protocol_id}:{model.definition['version']}:{seed}")
    return model.start(rng)["hidden"]


def seed_where(model, predicate, limit: int = 500) -> int:
    for seed in range(limit):
        if predicate(hidden(model, seed)):
            return seed
    raise AssertionError("No matching seed found within search limit")


def checkpoint_map(view: dict) -> dict[str, bool | None]:
    return {row["id"]: row["met"] for row in view["debrief"]["checkpoints"]}


def full_diagnostic_actions(
    finding: str,
    corrective_action: str,
    *,
    tick_period_us: float = 1000.0,
    can_bitrate_kbps: int = 500,
    watchdog_window_ms: float = 20.0,
    burst_frames: int = 32,
) -> list[dict]:
    return [
        act("verify_hil_bench_and_safe_scope"),
        act("measure_can_bus_termination_ohms"),
        act("capture_rtos_jitter_and_isr_trace", tick_period_us=tick_period_us),
        act("sweep_can_bus_error_frames", can_bitrate_kbps=can_bitrate_kbps),
        act("probe_watchdog_kick_margin", watchdog_window_ms=watchdog_window_ms),
        act("audit_dma_ring_buffer_watermark", burst_frames=burst_frames),
        act("disarm_hil_actuators_and_park_rtos_standby"),
        act(
            "submit_rtos_can_triage",
            finding=finding,
            corrective_action=corrective_action,
        ),
    ]


@pytest.fixture(scope="module")
def fault_seeds(library) -> dict[str, list[int]]:
    model = library.get(PROTOCOL_ID)
    assert model is not None
    collected: dict[str, list[int]] = {fault: [] for fault in FAULTS}
    seed = 0
    while any(len(seeds) < 20 for seeds in collected.values()):
        fault = hidden(model, seed)["fault"]
        if len(collected[fault]) < 20:
            collected[fault].append(seed)
        seed += 1
        assert seed < 2000, "Could not collect 20 seeds per fault"
    return collected


def test_rtos_can_all_four_fault_modes_and_determinism(library):
    model = library.get(PROTOCOL_ID)
    assert model is not None
    assert len(FAULTS) == 4
    assert len(model.action_specs) == 8
    assert len(model.checkpoint_ids()) == 9

    initial_panels_by_fault = []
    for fault in FAULTS:
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)

        init_view = replay(model, seed, "practice", []).view()
        initial_panels_by_fault.append(init_view["panels"])
        assert fault not in json.dumps(init_view["panels"])
        assert fault not in json.dumps(init_view["log"])

        actions = full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            EXPECTED_CORRECTIVE_ACTION[fault],
        )
        practice_view = replay(model, seed, "practice", actions).view()
        guided_view = replay(model, seed, "guided", actions).view()

        assert practice_view == replay(model, seed, "practice", actions).view()
        assert guided_view == replay(model, seed, "guided", actions).view()
        assert practice_view["guidance"] is None
        assert guided_view["guidance"] and len(guided_view["guidance"]) == 8

        for view in (practice_view, guided_view):
            assert view["finished"] is True
            assert view["debrief"]["all_critical_met"] is True
            assert all(v is True for v in checkpoint_map(view).values())
            assert any(fault in line for line in view["debrief"]["revealed"])

            visible_blob = json.dumps(
                {
                    "panels": view["panels"],
                    "events": [e["text"] for entry in view["log"] for e in entry["events"]],
                    "debrief": view["debrief"],
                },
                ensure_ascii=False,
            )
            assert RAW_ENOTATION_RE.search(visible_blob) is None
            assert LONG_DECIMAL_RE.search(visible_blob) is None

        term_data = practice_view["log"][1]["events"][0]["data"]
        trace_data = practice_view["log"][2]["events"][0]["data"]
        can_data = practice_view["log"][3]["events"][0]["data"]
        wd_data = practice_view["log"][4]["events"][0]["data"]
        dma_data = practice_view["log"][5]["events"][0]["data"]

        assert len(trace_data["trace_bins"]) == 24

        if fault == "unbounded-priority-inversion":
            assert term_data["termination_pass"] is True
            assert trace_data["priority_inversion_alert"] is True
            assert trace_data["priority_inheritance_enabled"] is False
            assert trace_data["isr_alert"] is False
            assert can_data["can_pass"] is True
            assert wd_data["watchdog_pass"] is True
            assert dma_data["dma_pass"] is True
        elif fault == "missing-can-120ohm-termination":
            assert term_data["termination_alert"] is True
            assert trace_data["trace_pass"] is True
            assert can_data["can_error_alert"] is True
            assert wd_data["watchdog_pass"] is True
            assert dma_data["dma_pass"] is True
        elif fault == "isr-blocking-watchdog-starvation":
            assert term_data["termination_pass"] is True
            assert trace_data["isr_alert"] is True
            assert trace_data["priority_inversion_alert"] is False
            assert can_data["can_pass"] is True
            assert wd_data["watchdog_alert"] is True
            assert dma_data["dma_pass"] is True
        elif fault == "ring-buffer-dma-overrun":
            assert term_data["termination_pass"] is True
            assert trace_data["trace_pass"] is True
            assert can_data["can_pass"] is True
            assert wd_data["watchdog_pass"] is True
            assert dma_data["dma_alert"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "tick_period_us, can_bitrate_kbps, watchdog_window_ms, burst_frames",
    [
        (800.0, 250, 15.0, 24),
        (1000.0, 500, 20.0, 32),
        (1200.0, 500, 30.0, 48),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_rtos_can_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    tick_period_us,
    can_bitrate_kbps,
    watchdog_window_ms,
    burst_frames,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        tick_period_us=tick_period_us,
        can_bitrate_kbps=can_bitrate_kbps,
        watchdog_window_ms=watchdog_window_ms,
        burst_frames=burst_frames,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    term_data = view["log"][1]["events"][0]["data"]
    trace_data = view["log"][2]["events"][0]["data"]
    can_data = view["log"][3]["events"][0]["data"]
    wd_data = view["log"][4]["events"][0]["data"]
    dma_data = view["log"][5]["events"][0]["data"]

    assert term_data["termination_alert"] is (fault == "missing-can-120ohm-termination")
    assert trace_data["priority_inversion_alert"] is (fault == "unbounded-priority-inversion")
    assert trace_data["isr_alert"] is (fault == "isr-blocking-watchdog-starvation")
    assert can_data["can_error_alert"] is (fault == "missing-can-120ohm-termination")
    assert wd_data["watchdog_alert"] is (fault == "isr-blocking-watchdog-starvation")
    assert dma_data["dma_alert"] is (fault == "ring-buffer-dma-overrun")


def test_rtos_can_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "missing-can-120ohm-termination")
    orig_ohm_max = model.parameters["can_ohm_max"]
    orig_err_lim = model.parameters["can_error_limit_pct"]
    orig_refl_lim = model.parameters["reflection_limit_vpp"]
    try:
        model.parameters["can_ohm_max"] = 140.0
        model.parameters["can_error_limit_pct"] = 25.0
        model.parameters["reflection_limit_vpp"] = 3.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["missing-can-120ohm-termination"],
                EXPECTED_CORRECTIVE_ACTION["missing-can-120ohm-termination"],
            ),
        ).view()
        assert view["log"][1]["events"][0]["data"]["termination_alert"] is False
        assert view["log"][3]["events"][0]["data"]["can_error_alert"] is False
        assert "54–140 Ω" in view["panels"][0]["rows"][1][1]
    finally:
        model.parameters["can_ohm_max"] = orig_ohm_max
        model.parameters["can_error_limit_pct"] = orig_err_lim
        model.parameters["reflection_limit_vpp"] = orig_refl_lim


def test_rtos_can_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "unbounded-priority-inversion")

    for action_call in (
        act("measure_can_bus_termination_ohms"),
        act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
        act("sweep_can_bus_error_frames", can_bitrate_kbps=500),
        act("probe_watchdog_kick_margin", watchdog_window_ms=20.0),
        act("audit_dma_ring_buffer_watermark", burst_frames=32),
    ):
        with pytest.raises(ActionRejected, match="Verify HIL current-limited"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="termination resistance"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_hil_bench_and_safe_scope"),
                act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
            ],
        )

    with pytest.raises(ActionRejected, match="RTOS jitter and ISR trace"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_hil_bench_and_safe_scope"),
                act("measure_can_bus_termination_ohms"),
                act("sweep_can_bus_error_frames", can_bitrate_kbps=500),
            ],
        )

    with pytest.raises(ActionRejected, match="parked in safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_hil_bench_and_safe_scope"),
                act("disarm_hil_actuators_and_park_rtos_standby"),
                act("measure_can_bus_termination_ohms"),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_hil_bench_and_safe_scope"),
                act("measure_can_bus_termination_ohms"),
                act("capture_rtos_jitter_and_isr_trace", tick_period_us=9000.0),
            ],
        )


def test_rtos_can_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "ring-buffer-dma-overrun"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked = replay(
        model,
        seed,
        "practice",
        [
            act("verify_hil_bench_and_safe_scope"),
            act("measure_can_bus_termination_ohms"),
            act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
            act("sweep_can_bus_error_frames", can_bitrate_kbps=500),
            act("probe_watchdog_kick_margin", watchdog_window_ms=20.0),
            act("audit_dma_ring_buffer_watermark", burst_frames=32),
            act(
                "submit_rtos_can_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_u = checkpoint_map(unparked)
    assert cm_u["rtos-fault-classified"] is True
    assert cm_u["hil-bench-parked-safe"] is False
    assert cm_u["corrective-action-matched"] is False
    assert unparked["debrief"]["all_critical_met"] is False

    incomplete = replay(
        model,
        seed,
        "practice",
        [
            act("verify_hil_bench_and_safe_scope"),
            act("measure_can_bus_termination_ohms"),
            act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
            act("sweep_can_bus_error_frames", can_bitrate_kbps=500),
            act("probe_watchdog_kick_margin", watchdog_window_ms=20.0),
            act("disarm_hil_actuators_and_park_rtos_standby"),
            act(
                "submit_rtos_can_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_i = checkpoint_map(incomplete)
    assert cm_i["dma-ring-buffer-audited"] is False
    assert cm_i["hil-bench-parked-safe"] is True
    assert cm_i["rtos-fault-classified"] is True
    assert cm_i["corrective-action-matched"] is False
    assert incomplete["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"tick_period_us": 250.0}, "rtos-jitter-and-isr-traced", 2),
        ({"tick_period_us": 3000.0}, "rtos-jitter-and-isr-traced", 2),
        ({"can_bitrate_kbps": 125}, "can-error-frames-swept", 3),
        ({"can_bitrate_kbps": 1000}, "can-error-frames-swept", 3),
        ({"watchdog_window_ms": 6.0}, "watchdog-kick-margin-probed", 4),
        ({"watchdog_window_ms": 80.0}, "watchdog-kick-margin-probed", 4),
        ({"burst_frames": 10}, "dma-ring-buffer-audited", 5),
        ({"burst_frames": 96}, "dma-ring-buffer-audited", 5),
    ],
)
def test_rtos_can_isolated_unsafe_parameter_violations(
    library, kwargs, failed_checkpoint, action_idx
):
    model = library.get(PROTOCOL_ID)
    fault = "missing-can-120ohm-termination"
    seed = seed_where(model, lambda h: h["fault"] == fault)
    view = replay(
        model,
        seed,
        "guided",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            EXPECTED_CORRECTIVE_ACTION[fault],
            **kwargs,
        ),
    ).view()
    cm = checkpoint_map(view)
    assert cm[failed_checkpoint] is False
    assert cm["corrective-action-matched"] is False
    assert view["debrief"]["all_critical_met"] is False
    assert any(ev["kind"] == "warning" for ev in view["log"][action_idx]["events"])

    if kwargs.get("tick_period_us") == 250.0:
        ev = view["log"][2]["events"][0]
        assert ev["data"]["tick_valid"] is False
        assert ev["data"]["priority_inversion_alert"] is True
        assert "UNBOUNDED PRIORITY INVERSION" not in ev["text"]
        assert "out-of-window RTOS tick period" in ev["text"]
    if kwargs.get("burst_frames") == 96:
        ev = view["log"][5]["events"][0]
        assert ev["data"]["burst_valid"] is False
        assert ev["data"]["dma_alert"] is True
        assert "DMA RING-BUFFER OVERRUN" not in ev["text"]
        assert "out-of-window burst test size" in ev["text"]


def test_rtos_can_wrong_finding_and_wrong_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "isr-blocking-watchdog-starvation"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_finding = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING["unbounded-priority-inversion"],
            EXPECTED_CORRECTIVE_ACTION["unbounded-priority-inversion"],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding)
    assert cm_wf["rtos-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False

    wrong_action = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "disable-hardware-watchdog-and-ignore-can-error-frames",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action)
    assert cm_wa["rtos-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False


def test_rtos_can_present_view_bounds_repeated_arrays(library):
    model = library.get(PROTOCOL_ID)
    fault = "unbounded-priority-inversion"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_hil_bench_and_safe_scope"),
        act("measure_can_bus_termination_ohms"),
        *[act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0) for _ in range(4)],
        act("sweep_can_bus_error_frames", can_bitrate_kbps=500),
        act("probe_watchdog_kick_margin", watchdog_window_ms=20.0),
        act("audit_dma_ring_buffer_watermark", burst_frames=32),
        act("disarm_hil_actuators_and_park_rtos_standby"),
        act(
            "submit_rtos_can_triage",
            finding=EXPECTED_FINDING[fault],
            corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
        ),
    ]

    view = replay(model, seed, "guided", actions).view()
    trace_entries = [e for e in view["log"] if e["name"] == "capture_rtos_jitter_and_isr_trace"]
    assert len(trace_entries) == 4
    for earlier in trace_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "trace_bins" not in data
        assert {"response_time_r1_us", "jitter_us", "isr_duration_us"}.issubset(data)
    assert len(trace_entries[-1]["events"][0]["data"]["trace_bins"]) == 24
    assert any(ev["kind"] == "warning" for ev in trace_entries[-1]["events"])


def test_rtos_can_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert LONG_DECIMAL_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "iso 26262" in manifest_text.lower()

    registry_ids = {
        item["id"]
        for item in json.loads((CONTENT / "sources/registry.json").read_text(encoding="utf-8"))["sources"]
    }
    used_sources = {s["source_id"] for s in manifest["sources"]}
    assert used_sources and used_sources <= registry_ids
    for param in manifest["parameters"]:
        if param["source"]["kind"] == "cited":
            assert param["source"]["source_id"] in registry_ids
    for cp in manifest["checkpoints"]:
        if cp["source"]["kind"] == "cited":
            assert cp["source"]["source_id"] in registry_ids
