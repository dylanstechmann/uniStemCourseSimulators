import copy
import json
import math
import random
import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from courselab.bench import MODELS, BenchLibrary, ProtocolDefinition, ProtocolInvalid, public_protocol
from courselab.bench.contamination import (
    CLEAR_CONDITIONS,
    CONDITIONS,
    EXPECTED_SOURCE,
    EXPECTED_VISIBLE_TEST,
    FLASKS,
    LINKED_RECORDS,
    MYCOPLASMA_TESTS,
    VISIBLE_CONDITIONS,
    ContaminationDiagnosis,
)
from courselab.bench.cryopreservation import CryopreservationRun
from courselab.bench.engine import ActionRejected, ProtocolModel, check_parameters, replay, run_state
from courselab.bench.hpsc_maintenance import HpscMaintenance
from courselab.bench.pipette import water_density, z_factor
from courselab.bench.plate_count import bam_round
from courselab.config import Settings
from courselab.main import create_app

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
ORIGIN = "http://localhost:8080"
PIPETTE = "micropipette-gravimetric-verification"
APC = "decimal-dilution-aerobic-plate-count"
BSC = "class-ii-bsc-session-with-spill"


@pytest.fixture(scope="module")
def library():
    return BenchLibrary(CONTENT)


def act(name, **params):
    return {"name": name, "params": params}


def hidden(model, seed):
    rng = random.Random(f"{model.protocol_id}:{model.definition['version']}:{seed}")
    return model.start(rng)["hidden"]


def seed_where(model, test, limit=500):
    for seed in range(limit):
        if test(hidden(model, seed)):
            return seed
    raise AssertionError("no seed found")


def checkpoint_map(view):
    return {row["id"]: row["met"] for row in view["debrief"]["checkpoints"]}


# Library and definitions ------------------------------------------------------

def test_every_protocol_file_has_a_model_and_loads(library):
    models = library.models()
    assert set(models) == {path.stem for path in (CONTENT / "bench/protocols").glob("*.json")}
    assert set(models) == set(MODELS)
    assert len(models) == 50


def test_cited_sources_exist_in_registry(library):
    registry = {item["id"] for item in json.loads((CONTENT / "sources/registry.json").read_text())["sources"]}
    for model in library.models().values():
        for use in model.definition["sources"]:
            assert use["source_id"] in registry


def test_definition_and_model_must_agree(tmp_path):
    directory = tmp_path / "bench" / "protocols"
    directory.mkdir(parents=True)
    raw = json.loads((CONTENT / f"bench/protocols/{PIPETTE}.json").read_text())
    raw["checkpoints"] = raw["checkpoints"][1:]
    (directory / f"{PIPETTE}.json").write_text(json.dumps(raw))
    with pytest.raises(ProtocolInvalid, match="checkpoints"):
        BenchLibrary(tmp_path).models()


def test_cited_value_needs_location(tmp_path):
    directory = tmp_path / "bench" / "protocols"
    directory.mkdir(parents=True)
    raw = json.loads((CONTENT / f"bench/protocols/{APC}.json").read_text())
    del raw["parameters"][0]["source"]["location"]
    (directory / f"{APC}.json").write_text(json.dumps(raw))
    with pytest.raises(ProtocolInvalid):
        BenchLibrary(tmp_path).models()


# Engine -----------------------------------------------------------------------

def test_replay_is_deterministic_and_seed_dependent(library):
    model = library.get(PIPETTE)
    actions = [act("measure_water_temperature"), act("set_volume", volume_ul=1000), act("fit_tip"),
               act("prewet", cycles=2), act("tare"), act("aspirate", immersion_mm=3, vertical=True),
               act("dispense", touch_off=True), act("read_balance")]
    first = replay(model, 11, "practice", actions).view()
    assert first == replay(model, 11, "practice", actions).view()
    readings = {replay(model, seed, "practice", actions).view()["log"][-1]["events"][0]["data"]["mg"]
                for seed in range(8)}
    assert len(readings) > 1


@pytest.mark.parametrize("params, message", [
    ({"volume_ul": 50}, "between"),
    ({"volume_ul": "1000"}, "number"),
    ({"volume_ul": True}, "number"),
    ({"volume_ul": float("nan")}, "number"),
    ({}, "needs a value"),
    ({"volume_ul": 500, "speed": 1}, "Unknown parameter"),
])
def test_parameter_validation(library, params, message):
    spec = library.get(PIPETTE).action_specs["set_volume"]
    with pytest.raises(ActionRejected, match=message):
        check_parameters(spec, params)


def test_integer_and_choice_parameters(library):
    model = library.get(PIPETTE)
    with pytest.raises(ActionRejected, match="whole number"):
        check_parameters(model.action_specs["prewet"], {"cycles": 1.5})
    report = model.action_specs["submit_report"]
    with pytest.raises(ActionRejected, match="listed options"):
        check_parameters(report, {"mean_volume_ul": 1000, "systematic_error_pct": 0,
                                  "random_error_cv_pct": 0.1, "verdict": "maybe"})


def test_rejected_action_reports_its_index(library):
    model = library.get(PIPETTE)
    with pytest.raises(ActionRejected) as caught:
        replay(model, 1, "practice", [act("fit_tip"), act("dispense", touch_off=True)])
    assert caught.value.index == 1
    assert "tip is empty" in str(caught.value)


def test_finished_runs_accept_no_more_actions(library):
    model = library.get(BSC)
    with pytest.raises(ActionRejected, match="finished"):
        replay(model, 1, "practice", [act("report_out_of_service"), act("inspect_cabinet")])


def test_guidance_and_coaching_only_in_guided_mode(library):
    model = library.get(PIPETTE)
    actions = [act("fit_tip"), act("aspirate", immersion_mm=8, vertical=False)]
    guided = replay(model, 3, "guided", actions).view()
    practice = replay(model, 3, "practice", actions).view()
    assert guided["guidance"] and practice["guidance"] is None
    assert any(e["kind"] == "warning" for e in guided["log"][-1]["events"])
    assert not any(e["kind"] == "warning" for e in practice["log"][-1]["events"])


# Pipette verification -----------------------------------------------------------

def test_water_density_and_z_factor():
    assert water_density(20) == pytest.approx(0.9982067, abs=2e-7)
    assert water_density(4) == pytest.approx(0.99997, abs=1e-5)
    assert z_factor(20) == pytest.approx(1.00285, abs=2e-5)
    assert z_factor(25) > z_factor(20)


def pipette_run(technique=None, tare=True, n=10):
    technique = technique or {}
    actions = [act("measure_water_temperature"), act("set_volume", volume_ul=1000), act("fit_tip"),
               act("prewet", cycles=technique.get("prewet", 3))]
    for _ in range(n):
        if tare:
            actions.append(act("tare"))
        actions += [act("aspirate", immersion_mm=technique.get("depth", 3), vertical=technique.get("vertical", True)),
                    act("dispense", touch_off=technique.get("touch", True)), act("read_balance")]
    return actions


def finish_pipette(model, seed, actions, override=None):
    state, _ = run_state(model, seed, "practice", actions)
    expected = model.expected(state)
    report = {"mean_volume_ul": round(expected["mean"], 2), "systematic_error_pct": round(expected["systematic"], 3),
              "random_error_cv_pct": round(expected["cv"], 3), "verdict": expected["verdict"]}
    report.update(override or {})
    return replay(model, seed, "practice", actions + [act("submit_report", **report)]).view(), expected


def test_pipette_correct_run_meets_every_checkpoint(library):
    model = library.get(PIPETTE)
    view, _ = finish_pipette(model, 5, pipette_run())
    assert all(checkpoint_map(view).values())
    assert view["debrief"]["all_critical_met"]


def test_pipette_faulty_instrument_fails_with_good_technique(library):
    model = library.get(PIPETTE)
    seed = seed_where(model, lambda h: h["fault"] == "bias")
    view, expected = finish_pipette(model, seed, pipette_run())
    assert expected["verdict"] == "fail"
    assert checkpoint_map(view)["report-verdict"]
    assert "calibration offset" in view["debrief"]["revealed"][0]


def test_pipette_sound_instrument_reports_pass(library):
    model = library.get(PIPETTE)
    seed = seed_where(model, lambda h: h["fault"] == "none" and abs(h["bias"]) < 0.002 and h["sd"] < 0.0015)
    _, expected = finish_pipette(model, seed, pipette_run())
    assert expected["verdict"] == "pass"


def test_pipette_wrong_verdict_and_wrong_mean_are_flagged(library):
    model = library.get(PIPETTE)
    view, expected = finish_pipette(model, 5, pipette_run(), {"verdict": "fail" if True else "pass"})
    if expected["verdict"] == "pass":
        assert checkpoint_map(view)["report-verdict"] is False
    view, expected = finish_pipette(model, 5, pipette_run(), {"mean_volume_ul": round(expected["mean"] + 3, 2)})
    assert checkpoint_map(view)["report-mean"] is False
    # Forgetting the buoyancy and density correction (Z = 1) is a near miss that must fail.
    state, _ = run_state(model, 5, "practice", pipette_run())
    raw_mean = sum(item["display_mg"] for item in state["replicates"]) / len(state["replicates"])
    view, _ = finish_pipette(model, 5, pipette_run(), {"mean_volume_ul": round(raw_mean, 2)})
    assert checkpoint_map(view)["report-mean"] is False


def test_pipette_technique_errors_are_recorded(library):
    model = library.get(PIPETTE)
    view, _ = finish_pipette(model, 5, pipette_run({"prewet": 0, "depth": 7, "vertical": False, "touch": False}))
    met = checkpoint_map(view)
    assert not met["tip-prewetted"] and not met["immersion-depth"]
    assert not met["vertical-aspiration"] and not met["touch-off"]
    # The analysis is still checked against the learner's own readings.
    assert met["report-mean"] and met["report-systematic"]


def test_pipette_cumulative_readings_must_be_differenced(library):
    model = library.get(PIPETTE)
    actions = [act("tare")] + pipette_run(tare=False)
    state, _ = run_state(model, 9, "practice", actions)
    assert state["replicates"][-1]["display_mg"] > 9000
    view, expected = finish_pipette(model, 9, actions)
    assert 990 < expected["mean"] < 1010
    met = checkpoint_map(view)
    assert met["tare-before-each"] is False and met["report-mean"]


def test_pipette_too_few_replicates_and_no_temperature(library):
    model = library.get(PIPETTE)
    actions = pipette_run(n=4)[1:]
    view = replay(model, 2, "practice", actions + [act("submit_report", mean_volume_ul=1000, systematic_error_pct=0,
                                                       random_error_cv_pct=0.1, verdict="pass")]).view()
    met = checkpoint_map(view)
    assert not met["replicate-count"] and not met["temperature-recorded"] and not met["report-mean"]


def test_pipette_dispense_requires_reading_previous(library):
    model = library.get(PIPETTE)
    actions = [act("fit_tip"), act("aspirate", immersion_mm=3, vertical=True), act("dispense", touch_off=True),
               act("aspirate", immersion_mm=3, vertical=True), act("dispense", touch_off=True)]
    with pytest.raises(ActionRejected, match="previous dispense"):
        replay(model, 1, "practice", actions)


# Aerobic plate count ------------------------------------------------------------

@pytest.mark.parametrize("value, expected", [
    (12700, 13000), (12400, 12000), (15500, 16000), (14500, 14000),
    (308000 / 22, 14000), (143000 / 11, 13000), (3900, 3900), (2700, 2700), (99, 99), (0, 0),
])
def test_bam_rounding_examples(value, expected):
    assert bam_round(value) == expected


def apc_actions(steps=5, fresh=True, agar_temp=45, wait_before_pour=0.0, controls=True, inverted=True,
                hours=48, shake=True):
    actions = []
    bottles = ["H"] + [f"B{i}" for i in range(1, steps + 1)]
    for source, dest in zip(bottles, bottles[1:]):
        if shake:
            actions.append(act("shake", bottle=source, times=25, arc_cm=30, seconds=7))
        actions.append(act("transfer", source=source, destination=dest, volume_ml=10, fresh_pipet=fresh))
    for bottle in bottles[1:]:
        if shake:
            actions.append(act("shake", bottle=bottle, times=25, arc_cm=30, seconds=7))
        actions += [act("plate", bottle=bottle, volume_ml=1, fresh_pipet=fresh)] * 2
    if controls:
        actions += [act("add_control", kind="diluent"), act("add_control", kind="agar")]
    if wait_before_pour:
        actions.append(act("wait", minutes=wait_before_pour))
    actions += [act("pour_agar", volume_ml=14, temperature_c=agar_temp), act("mix_plates"), act("wait", minutes=15),
                act("incubate", temperature_c=35, hours=hours, inverted=inverted), act("count_plates")]
    return actions


def finish_apc(model, seed, actions, override=None):
    state, _ = run_state(model, seed, "practice", actions)
    expected = model.expected(state)
    report = {"apc_cfu_per_g": expected["apc"] or 0, "estimated": expected["estimated"],
              "laboratory_accident": expected["accident"]}
    report.update(override or {})
    view = replay(model, seed, "practice", actions + [act("submit_result", **report)]).view()
    return view, expected, state


def test_apc_correct_run(library):
    model = library.get(APC)
    seed = seed_where(model, lambda h: not h["diluent_cfu_ml"])
    view, expected, state = finish_apc(model, seed, apc_actions())
    met = checkpoint_map(view)
    assert all(value for value in met.values() if value is not None), met
    true = 10 ** hidden(model, seed)["log_cfu_per_g"]
    assert 0.6 < expected["raw"] / true < 1.6
    assert state["clock"] - 15 - 48 * 60 - 2 * len(state["plates"]) < 15


def test_apc_unshaken_and_reused_pipets_are_flagged(library):
    model = library.get(APC)
    seed = seed_where(model, lambda h: not h["diluent_cfu_ml"])
    view, _, state = finish_apc(model, seed, apc_actions(fresh=False, shake=False))
    met = checkpoint_map(view)
    assert not met["separate-pipets"] and not met["shake-before-sampling"]
    assert state["pipet_reuses"] > 0


def test_apc_carryover_inflates_high_dilutions(library):
    model = library.get(APC)
    seed = seed_where(model, lambda h: not h["diluent_cfu_ml"] and h["log_cfu_per_g"] > 5.5)
    _, _, dirty_state = finish_apc(model, seed, apc_actions(fresh=False))
    clean_state, _ = run_state(model, seed, "practice", apc_actions())
    last = lambda st: sum(p["target"] for p in st["plates"] if p["bottle"] == "B5")  # noqa: E731
    # 0.1 mL carried from a tenfold stronger dilution adds about 10% per step, compounding to roughly 2x by B5.
    assert last(dirty_state) > 1.6 * last(clean_state)


def test_apc_hot_agar_and_late_pour(library):
    model = library.get(APC)
    seed = seed_where(model, lambda h: not h["diluent_cfu_ml"])
    view, expected, _ = finish_apc(model, seed, apc_actions(agar_temp=52))
    good, good_expected, _ = finish_apc(model, seed, apc_actions())
    assert checkpoint_map(view)["agar-temperature"] is False
    if expected["raw"] and good_expected["raw"]:
        assert expected["raw"] < good_expected["raw"]
    late, _, _ = finish_apc(model, seed, apc_actions(wait_before_pour=10))
    assert checkpoint_map(late)["agar-within-window"] is False


def test_apc_contaminated_diluent_needs_controls_to_detect(library):
    model = library.get(APC)
    seed = seed_where(model, lambda h: h["diluent_cfu_ml"] > 4)
    view, expected, _ = finish_apc(model, seed, apc_actions())
    assert expected["accident"] is True
    assert checkpoint_map(view)["report-flags"]
    missed, _, _ = finish_apc(model, seed, apc_actions(), {"laboratory_accident": False})
    assert checkpoint_map(missed)["report-flags"] is False
    blind, blind_expected, _ = finish_apc(model, seed, apc_actions(controls=False))
    assert blind_expected["accident"] is False
    assert checkpoint_map(blind)["controls"] is False


def test_apc_wrong_rounding_is_a_near_miss(library):
    model = library.get(APC)
    seed = seed_where(model, lambda h: not h["diluent_cfu_ml"])
    _, expected, _ = finish_apc(model, seed, apc_actions())
    view, _, _ = finish_apc(model, seed, apc_actions(), {"apc_cfu_per_g": round(expected["raw"])})
    if round(expected["raw"]) != expected["apc"]:
        assert checkpoint_map(view)["report-apc"] is False


def test_apc_upright_short_incubation(library):
    model = library.get(APC)
    view, _, _ = finish_apc(model, 4, apc_actions(inverted=False, hours=24))
    assert checkpoint_map(view)["incubation"] is False


def test_apc_cannot_count_before_incubation(library):
    model = library.get(APC)
    with pytest.raises(ActionRejected, match="Incubate"):
        replay(model, 1, "practice", [act("count_plates")])


# Biosafety cabinet --------------------------------------------------------------

def bsc_setup():
    actions = [act("inspect_cabinet"), act("don_ppe", coat_buttoned=True, gloves=True), act("blower", on=True),
               act("set_sash", position="certified"), act("wait", minutes=5), act("close_drain_valve"),
               act("disinfect_interior", agent="ethanol70"), act("lay_toweling", location="work_surface")]
    for item, zone in [("pipettes", "rear"), ("pipette_aid", "center"), ("media", "rear"), ("plates", "rear"),
                       ("discard_tray", "side"), ("biohazard_bag", "side"), ("culture", "rear")]:
        actions.append(act("load_item", item=item, zone=zone, wiped=True))
    return actions + [act("insert_arms", motion="slow_perpendicular"), act("settle", seconds=60)]


SMALL_SPILL = [act("cover_spill"), act("apply_disinfectant", direction="outside_in"), act("wait", minutes=25),
               act("push_towels", direction="edge_to_center"), act("discard_towels", into="biohazard_bag"),
               act("wipe_down_interior"), act("change_gloves")]
TEARDOWN_ORDER = ["culture", "media", "plates", "pipettes", "pipette_aid", "discard_tray", "biohazard_bag"]
CLOSE = [act("final_wipe", agent="ethanol70"), act("remove_ppe"), act("wash_hands"), act("end_session")]


def bsc_good_run(size, spill_step):
    actions = bsc_setup()
    work = act("work_step", distance_in=6, lids_over_plates=True)
    for step in range(1, 4):
        actions.append(work)
        if step == spill_step:
            actions += SMALL_SPILL
            if size == "large":
                actions += [act("remove_item", item=item, decontaminated=True) for item in TEARDOWN_ORDER]
                actions += [act("flood_drain_pan"), act("drain_to_disinfectant")]
                return actions + CLOSE
    actions.append(act("withdraw_arms"))
    actions += [act("remove_item", item=item, decontaminated=True) for item in TEARDOWN_ORDER]
    return actions + CLOSE


@pytest.mark.parametrize("size", ["small", "large"])
def test_bsc_correct_run(library, size):
    model = library.get(BSC)
    seed = seed_where(model, lambda h: not h["expired"] and h["spill_size"] == size)
    view = replay(model, seed, "practice", bsc_good_run(size, hidden(model, seed)["spill_step"])).view()
    met = checkpoint_map(view)
    assert all(value for value in met.values() if value is not None), met
    assert met["large-spill-drain"] is (True if size == "large" else None)


def test_bsc_expired_cabinet_must_be_taken_out_of_service(library):
    model = library.get(BSC)
    seed = seed_where(model, lambda h: h["expired"])
    view = replay(model, seed, "practice", [act("inspect_cabinet"), act("report_out_of_service")]).view()
    met = checkpoint_map(view)
    assert met["certification-current"] and met["certification-checked"]
    assert all(value is None for key, value in met.items() if not key.startswith("certification"))
    size, step = hidden(model, seed)["spill_size"], hidden(model, seed)["spill_step"]
    used = replay(model, seed, "practice", bsc_good_run(size, step)).view()
    assert checkpoint_map(used)["certification-current"] is False


def test_bsc_common_errors_are_flagged(library):
    model = library.get(BSC)
    seed = seed_where(model, lambda h: not h["expired"] and h["spill_size"] == "small" and h["drain_open"])
    actions = [act("blower", on=True), act("set_sash", position="raised"),
               act("disinfect_interior", agent="water"), act("lay_toweling", location="front_grille"),
               act("load_item", item="culture", zone="rear", wiped=False),
               act("load_item", item="plates", zone="center", wiped=True),
               act("load_item", item="pipettes", zone="center", wiped=True),
               act("load_item", item="pipette_aid", zone="center", wiped=True),
               act("load_item", item="extra_gloves", zone="side", wiped=True),
               act("insert_arms", motion="sweeping"), act("light_burner"),
               act("work_step", distance_in=2, lids_over_plates=False)]
    spill_step = hidden(model, seed)["spill_step"]
    if spill_step == 2:
        actions.append(act("work_step", distance_in=2, lids_over_plates=False))
    actions += [act("apply_disinfectant", direction="center_out"), act("wait", minutes=5),
                act("push_towels", direction="center_to_edge"), act("discard_towels", into="regular_trash"),
                act("wipe_down_interior"), act("end_session")]
    view = replay(model, seed, "practice", actions).view()
    met = checkpoint_map(view)
    for key in ("certification-checked", "ppe", "purge-before-loading", "interior-disinfected", "drain-valve-closed",
                "toweling-placement", "items-wiped", "biological-last", "only-needed-items",
                "sash-at-certified-height", "arms-slow", "arms-settle", "work-four-inches", "no-open-flame",
                "spill-covered-outside-in", "spill-contact-time", "spill-towels-edge-to-center",
                "spill-biohazard-disposal", "spill-gloves-changed", "final-wipe", "ppe-off-handwash"):
        assert met[key] is False, key
    assert not view["debrief"]["all_critical_met"]
    assert any("mould" in e["text"] for e in view["log"][-1]["events"])


def test_bsc_work_blocked_until_spill_dealt_with(library):
    model = library.get(BSC)
    seed = seed_where(model, lambda h: not h["expired"] and h["spill_step"] == 1)
    actions = bsc_setup() + [act("work_step", distance_in=6, lids_over_plates=True)]
    with pytest.raises(ActionRejected, match="spill"):
        replay(model, seed, "practice", actions + [act("work_step", distance_in=6, lids_over_plates=True)])


def test_bsc_large_spill_with_open_drain(library):
    model = library.get(BSC)
    seed = seed_where(model, lambda h: not h["expired"] and h["spill_size"] == "large")
    actions = [a for a in bsc_good_run("large", hidden(model, seed)["spill_step"]) if a["name"] != "close_drain_valve"]
    state, _ = run_state(model, seed, "practice", actions)
    view = replay(model, seed, "practice", actions).view()
    if state["hidden"]["drain_open"]:
        assert checkpoint_map(view)["large-spill-drain"] is False
        assert any("floor" in risk for risk in state["hidden"]["personnel_risk"])



# Autoclave validation ---------------------------------------------------------

AUTOCLAVE = "autoclave-waste-load-validation"


def autoclave_run(model, seed, closure="loosely_closed", control=True, exposure_extra_d=2, mass=6.0, verdict=None,
                  report_exposure=None):
    h = hidden(model, seed)
    lag = round(h["lag_per_kg"] * mass * 0.8, 1)
    exposure = math.ceil(lag + (12 + exposure_extra_d) * h["d_value"])
    actions = [act("prepare_load", mass_kg=mass, bag_closure=closure, water_added=True, in_tray=True),
               act("place_thermocouple", position="centre"), act("place_thermocouple", position="top"),
               act("place_bi", position="centre"), act("place_bi", position="top")]
    if control:
        actions.append(act("keep_control_bi"))
    actions += [act("run_cycle", temperature_c=121, exposure_min=exposure), act("record_cycle"),
                act("incubate_bis", temperature_c=57, hours=48), act("read_bis")]
    state, _ = run_state(model, seed, "practice", actions)
    results = state["bi_read"]
    expected = "pass" if control and results.get("control") == "growth" and all(
        v == "no growth" for k, v in results.items() if k != "control") else "fail"
    observed = state["cycle"]["reached"]["centre"]
    actions.append(act("submit_report", centre_lag_min=observed if observed is not None else 0,
                       verdict=verdict or expected, validated_exposure_min=report_exposure or exposure))
    return replay(model, seed, "practice", actions).view(), state, expected


def test_autoclave_correct_validation(library):
    model = library.get(AUTOCLAVE)
    view, state, expected = autoclave_run(model, 3)
    assert expected == "pass" and state["bi_read"]["centre"] == "no growth"
    assert all(v for v in checkpoint_map(view).values() if v is not None), checkpoint_map(view)
    assert "D₁₂₁" in json.dumps(view["panels"], ensure_ascii=False)


def test_autoclave_sealed_bag_keeps_steam_out(library):
    model = library.get(AUTOCLAVE)
    view, state, expected = autoclave_run(model, 3, closure="tightly_sealed")
    assert state["cycle"]["reached"]["centre"] is None and state["bi_read"]["centre"] == "growth"
    met = checkpoint_map(view)
    assert expected == "fail" and met["bag-loosely-closed"] is False and met["exposure-sufficient"] is False
    assert met["report-cycle-time"] is None and met["report-verdict"]
    assert any("100 °C" in e["text"] for entry in view["log"] for e in entry["events"])


def test_autoclave_short_exposure_fails_at_the_centre(library):
    model = library.get(AUTOCLAVE)
    view, state, expected = autoclave_run(model, 5, exposure_extra_d=-7)
    assert state["bi_read"]["centre"] == "growth" and expected == "fail"
    assert checkpoint_map(view)["exposure-sufficient"] is False


def test_autoclave_needs_a_positive_control(library):
    model = library.get(AUTOCLAVE)
    view, _, expected = autoclave_run(model, 3, control=False)
    met = checkpoint_map(view)
    assert expected == "fail" and met["positive-control"] is False and met["report-verdict"]
    wrong, _, _ = autoclave_run(model, 3, control=False, verdict="pass")
    assert checkpoint_map(wrong)["report-verdict"] is False


def test_autoclave_cold_incubation_hides_survivors(library):
    model = library.get(AUTOCLAVE)
    h = hidden(model, 5)
    actions = [act("prepare_load", mass_kg=6.0, bag_closure="loosely_closed", water_added=True, in_tray=True),
               act("place_bi", position="centre"), act("keep_control_bi"),
               act("run_cycle", temperature_c=121, exposure_min=5), act("incubate_bis", temperature_c=37, hours=12),
               act("read_bis")]
    state, _ = run_state(model, 5, "practice", actions)
    assert state["bi_read"] == {"centre": "no growth", "control": "no growth"}
    assert h["d_value"] > 0


def test_autoclave_short_validated_time_is_flagged(library):
    model = library.get(AUTOCLAVE)
    view, _, _ = autoclave_run(model, 3, report_exposure=10)
    assert checkpoint_map(view)["report-cycle-time"] is False



# Exposure first response ---------------------------------------------------------

EXPOSURE = "exposure-incident-first-response"


def exposure_good(kind):
    first = [act("flush_at_eyewash", minutes=15)] if kind == "eye-splash" else [act("wash_with_soap_and_water", seconds=60)]
    return [act("begin_work"), *first, act("secure_material"), act("notify_supervisor"), act("contact_occupational_health"),
            act("document_route_and_circumstances"), act("identify_source_material"), act("complete_incident_record"),
            act("end_response")]


@pytest.mark.parametrize("kind", ["needlestick", "eye-splash", "cut"])
def test_exposure_correct_response(library, kind):
    model = library.get(EXPOSURE)
    seed = seed_where(model, lambda h: h["exposure"] == kind)
    view = replay(model, seed, "practice", exposure_good(kind)).view()
    met = checkpoint_map(view)
    assert all(v for v in met.values() if v is not None), met
    assert (met["flush-duration"] is None) == (kind != "eye-splash")
    assert view["log"][0]["events"][0]["kind"] == "consequence"


def test_exposure_wrong_method_late_report_and_early_return(library):
    model = library.get(EXPOSURE)
    seed = seed_where(model, lambda h: h["exposure"] == "eye-splash")
    actions = [act("begin_work"), act("wait", minutes=10), act("wash_with_soap_and_water", seconds=20),
               act("wait", minutes=30), act("return_to_work")]
    met = checkpoint_map(replay(model, seed, "practice", actions).view())
    for key in ("decontaminate-immediately", "right-method", "flush-duration", "report-immediately", "occupational-health",
                "no-return-before-report", "document-route", "identify-source"):
        assert met[key] is False, key


def test_exposure_short_eye_flush_is_flagged(library):
    model = library.get(EXPOSURE)
    seed = seed_where(model, lambda h: h["exposure"] == "eye-splash")
    actions = exposure_good("eye-splash")
    actions[1] = act("flush_at_eyewash", minutes=2)
    assert checkpoint_map(replay(model, seed, "practice", actions).view())["flush-duration"] is False


def test_exposure_actions_need_the_incident_first(library):
    model = library.get(EXPOSURE)
    with pytest.raises(ActionRejected, match="Begin the work"):
        replay(model, 1, "practice", [act("notify_supervisor")])


# Hemocytometer counting ---------------------------------------------------------

CELL_COUNT = "hemocytometer-cell-count-viability"


def cell_count_setup():
    return [act("mix_sample", seconds=10), act("prepare_dilution", sample_ul=10, dye_ul=10),
            act("place_coverslip"), act("load_chamber", chamber="A"), act("load_chamber", chamber="B")]


def finish_cell_count(model, seed, actions=None, wrong_boundary=False, override=None):
    actions = actions or cell_count_setup()
    state, _ = run_state(model, seed, "practice", actions)
    for chamber, cells in state["chambers"].items():
        actions.append(act("select_chamber", chamber=chamber))
        tally = {"unstained": 0, "stained": 0}
        for cell in cells:
            decision = "exclude" if cell["boundary"] == "exclude" else "stained" if cell["stained"] else "unstained"
            if wrong_boundary and cell["boundary"] == "exclude":
                decision = "unstained"
            actions.append(act("mark_cell", cell_id=cell["id"], classification=decision))
            if decision != "exclude":
                tally[decision] += 1
        actions.append(act("record_tally", chamber=chamber, **tally))
    state, _ = run_state(model, seed, "practice", actions)
    expected = model.expected(state)
    report = {"concentration_cells_ml": expected["concentration"],
              "viability_pct": expected["viability"],
              "relative_counting_uncertainty_pct": expected["uncertainty"]}
    report.update(override or {})
    return replay(model, seed, "practice", actions + [act("submit_report", **report)]).view(), state


def test_cell_count_correct_run_and_replay(library):
    model = library.get(CELL_COUNT)
    view, state = finish_cell_count(model, 7)
    assert all(checkpoint_map(view).values()), checkpoint_map(view)
    assert 20 <= len(state["chambers"]["A"]) <= 80
    assert any(cell["boundary"] == "exclude" for cell in state["chambers"]["A"])
    actions = [{"name": entry["name"], "params": entry["params"]} for entry in view["log"]]
    assert view == replay(model, 7, "practice", actions).view()


@pytest.mark.parametrize("seed", range(1, 41))
def test_cell_count_correct_run_meets_every_checkpoint_for_any_seed(library, seed):
    # Regression: generated concentrations once put most mixed twofold fields above the 20–80 range.
    model = library.get(CELL_COUNT)
    view, state = finish_cell_count(model, seed)
    assert all(checkpoint_map(view).values()), (seed, checkpoint_map(view))
    assert all(20 <= len(cells) <= 80 for cells in state["chambers"].values())


def test_cell_count_boundary_and_stain_decisions_are_checked(library):
    model = library.get(CELL_COUNT)
    view, _ = finish_cell_count(model, 7, wrong_boundary=True)
    assert checkpoint_map(view)["boundary-rule"] is False
    assert checkpoint_map(view)["report-concentration"] is True


def test_cell_count_dilution_changes_field_and_report(library):
    model = library.get(CELL_COUNT)
    actions = cell_count_setup()
    actions[1] = act("prepare_dilution", sample_ul=10, dye_ul=90)
    view, state = finish_cell_count(model, 7, actions)
    assert len(state["chambers"]["A"]) < 20
    assert checkpoint_map(view)["dilution-recorded"] is False
    assert checkpoint_map(view)["countable-density"] is False
    assert checkpoint_map(view)["report-concentration"] is True


def test_cell_count_requires_all_cells_and_both_chambers(library):
    model = library.get(CELL_COUNT)
    with pytest.raises(ActionRejected, match="Classify every"):
        replay(model, 7, "practice", cell_count_setup() + [act("record_tally", chamber="A", unstained=1, stained=1)])
    with pytest.raises(ActionRejected, match="both chambers"):
        replay(model, 7, "practice", cell_count_setup() + [act("submit_report", concentration_cells_ml=1e6,
                                                               viability_pct=90, relative_counting_uncertainty_pct=10)])


def test_cell_count_poisson_uncertainty_uses_all_included_cells(library):
    model = library.get(CELL_COUNT)
    view, state = finish_cell_count(model, 7, override={"relative_counting_uncertainty_pct": 1})
    expected = model.expected(state)
    assert expected["uncertainty"] == pytest.approx(100 / math.sqrt(expected["total"]))
    assert checkpoint_map(view)["report-uncertainty"] is False


ASEPTIC = "aseptic-medium-change-with-hidden-contamination"


def aseptic_valid_lot(hidden_state):
    return "medium_lot_b" if hidden_state["expired_lot"] == "medium_lot_a" else "medium_lot_a"


def aseptic_lot(model, seed, kind="valid"):
    hidden_state = hidden(model, seed)
    return hidden_state["expired_lot"] if kind == "expired" else aseptic_valid_lot(hidden_state)


def aseptic_run(model, seed, *, lot=None, disinfect=True, disinfect_agent="sterile_alcohol70", uv=False,
                loads=None, extra_loads=(), lid="held_above", open_turbid=False, spent=None, fresh=None,
                sample_fresh=True, antibiotics=False, incubations=((7, 22), (7, 32)), mycoplasma=True,
                waste_method="chemical_then_autoclave", containment="sealed_biohazard",
                dispose_decontaminated=True, final_agent="sterile_alcohol70"):
    lot = lot or aseptic_lot(model, seed)
    actions = [act("inspect_supplies")]
    if disinfect:
        actions.append(act("disinfect_interior", agent=disinfect_agent))
    if uv:
        actions.append(act("run_uv_lamp", minutes=15))
    actions.append(act("sanitize_gloves", agent="sterile_alcohol70"))
    base = [("target_flask", "work_center"), ("turbid_flask", "dirty_side"), ("pipettes", "clean_side"),
            ("pipette_aid", "clean_side"), ("sterility_broth", "clean_side"), ("waste_container", "dirty_side")]
    used_loads = base if loads is None else loads
    for item, zone in list(used_loads) + list(extra_loads):
        actions.append(act("load_item", item=item, zone=zone, wiped=True))
    actions += [act("inspect_flask", container="target_flask"), act("inspect_flask", container="turbid_flask")]
    if open_turbid:
        actions.append(act("open_container", container="turbid_flask", lid_position="held_above"))
    actions.append(act("open_container", container="target_flask", lid_position=lid))
    transfer = {"volume_ml": 10, "pipette_fresh": True, "tip_contact": "sterile_only", "approach": "side",
                "motion": "slow_gentle", "talking": False}
    transfer.update(spent or {})
    actions.append(act("remove_spent_medium", **transfer))
    actions.append(act("draw_sterility_sample", source="spent_medium", pipette_fresh=sample_fresh))
    actions.append(act("close_container", container="target_flask"))
    if open_turbid:
        actions.append(act("close_container", container="turbid_flask"))
    actions.append(act("decontaminate_waste", method=waste_method))
    actions.append(act("remove_item", item="waste_container", decontaminated=True))
    actions.append(act("load_item", item=lot, zone="clean_side", wiped=True))
    actions.append(act("open_container", container=lot, lid_position="held_above"))
    actions.append(act("open_container", container="target_flask", lid_position="held_above"))
    transfer = {"volume_ml": 12, "pipette_fresh": True, "tip_contact": "sterile_only", "approach": "side",
                "motion": "slow_gentle", "talking": False}
    transfer.update(fresh or {})
    actions.append(act("add_fresh_medium", **transfer))
    if antibiotics:
        actions.append(act("load_item", item="antibiotics", zone="clean_side", wiped=True))
        actions.append(act("add_antibiotics"))
    actions.append(act("draw_sterility_sample", source="fresh_medium", pipette_fresh=sample_fresh))
    actions.append(act("close_container", container="target_flask"))
    actions.append(act("close_container", container=lot))
    actions.append(act("remove_item", item=lot, decontaminated=True))
    if antibiotics:
        actions.append(act("remove_item", item="antibiotics", decontaminated=True))
    actions.append(act("remove_item", item="sterility_broth", decontaminated=True))
    for item, _ in extra_loads:
        actions.append(act("remove_item", item=item, decontaminated=True))
    if mycoplasma:
        actions.append(act("submit_mycoplasma_test"))
    for days, temperature_c in incubations:
        actions.append(act("incubate_samples", days=days, temperature_c=temperature_c))
    actions.append(act("inspect_samples"))
    actions.append(act("dispose_flask", container="turbid_flask", containment=containment,
                       decontaminated=dispose_decontaminated))
    actions.append(act("sanitize_gloves", agent="sterile_alcohol70"))
    for item in [name for name, _ in used_loads if name in {"target_flask", "pipettes", "pipette_aid"}]:
        actions.append(act("remove_item", item=item, decontaminated=True))
    actions.append(act("final_clean", agent=final_agent))
    return actions + [act("finish_session")]


@pytest.mark.parametrize("seed", range(20))
def test_aseptic_correct_run_meets_every_checkpoint(library, seed):
    model = library.get(ASEPTIC)
    view = replay(model, seed, "practice", aseptic_run(model, seed)).view()
    met = checkpoint_map(view)
    assert all(value for value in met.values() if value is not None), met
    assert view["debrief"]["all_critical_met"]


def test_aseptic_replay_is_deterministic(library):
    model = library.get(ASEPTIC)
    seed = seed_where(model, lambda h: h["mollicute_lot"] == aseptic_valid_lot(h))
    actions = aseptic_run(model, seed)
    first = replay(model, seed, "practice", actions).view()
    assert first == replay(model, seed, "practice", actions).view()
    assert any("positive" in note for note in first["debrief"]["revealed"])


def test_aseptic_expired_medium_is_flagged(library):
    model = library.get(ASEPTIC)
    view = replay(model, 4, "practice", aseptic_run(model, 4, lot=aseptic_lot(model, 4, "expired"))).view()
    assert checkpoint_map(view)["medium-in-date"] is False
    assert any("expired" in note for note in view["debrief"]["revealed"])


def test_aseptic_dirty_interior_and_technique_errors_are_flagged(library):
    model = library.get(ASEPTIC)
    seed = seed_where(model, lambda h: h["dirty_interior"])
    actions = aseptic_run(model, seed, disinfect=False, lid="face_down_surface",
                          spent={"pipette_fresh": False, "tip_contact": "dirty_cabinet_surface",
                                 "approach": "over_open_container", "motion": "rapid", "talking": True})
    view = replay(model, seed, "practice", actions).view()
    met = checkpoint_map(view)
    for key in ("interior-disinfected-before-work", "caps-never-face-down", "side-approach-not-over",
                "slow-gentle-manipulation", "fresh-pipette-per-flask", "sterile-items-touch-nothing-dirty"):
        assert met[key] is False, key
    assert any("present" in note for note in view["debrief"]["revealed"])


def test_aseptic_layout_and_cell_line_rules_are_flagged(library):
    model = library.get(ASEPTIC)
    seed = 0
    expired = aseptic_lot(model, seed, "expired")
    met = checkpoint_map(replay(model, seed, "practice",
                                aseptic_run(model, seed, extra_loads=[("other_line_flask", "clean_side")])).view())
    assert met["one-cell-line-only"] is False
    met = checkpoint_map(replay(model, seed, "practice",
                                aseptic_run(model, seed, extra_loads=[(expired, "clean_side")])).view())
    assert met["bottles-one-at-a-time"] is False
    loads = [("target_flask", "stacked"), ("turbid_flask", "dirty_side"), ("pipettes", "front_grille"),
             ("pipette_aid", "clean_side"), ("sterility_broth", "clean_side"), ("waste_container", "dirty_side")]
    met = checkpoint_map(replay(model, seed, "practice", aseptic_run(model, seed, loads=loads)).view())
    for key in ("no-inside-stacking", "grilles-and-opening-clear", "clean-to-dirty-arrangement"):
        assert met[key] is False, key


def test_aseptic_hidden_mollicutes_need_a_dedicated_test(library):
    model = library.get(ASEPTIC)
    seed = seed_where(model, lambda h: h["mollicute_lot"] == aseptic_valid_lot(h))
    view = replay(model, seed, "practice", aseptic_run(model, seed)).view()
    assert checkpoint_map(view)["mycoplasma-test-requested"] is True
    assert any("positive" in event["text"] for event in view["log"][-1]["events"])
    missed = replay(model, seed, "practice", aseptic_run(model, seed, mycoplasma=False)).view()
    assert checkpoint_map(missed)["mycoplasma-test-requested"] is False
    assert any("not submitted" in note for note in missed["debrief"]["revealed"])


def test_aseptic_visible_medium_contamination_is_detected_after_incubation(library):
    model = library.get(ASEPTIC)
    seed = seed_where(model, lambda h: h["visible_medium_lot"] == aseptic_valid_lot(h))
    view = replay(model, seed, "practice", aseptic_run(model, seed)).view()
    assert any("fresh-medium control: turbid" in event["text"] for entry in view["log"] for event in entry["events"])


def test_aseptic_antibiotics_mask_contamination(library):
    model = library.get(ASEPTIC)
    seed = seed_where(model, lambda h: h["dirty_interior"])
    actions = aseptic_run(model, seed, disinfect=False, antibiotics=True,
                          fresh={"tip_contact": "dirty_cabinet_surface"})
    view = replay(model, seed, "practice", actions).view()
    assert checkpoint_map(view)["no-antibiotic-rescue"] is False
    assert any("deceptively clear" in event["text"] for event in view["log"][-1]["events"])


def test_aseptic_incubation_rules_are_checked(library):
    model = library.get(ASEPTIC)
    seed = 0
    met = checkpoint_map(replay(model, seed, "practice",
                                aseptic_run(model, seed, incubations=((10, 22),))).view())
    assert met["sterility-samples-incubated"] is False and met["dual-temperature-incubation"] is False
    met = checkpoint_map(replay(model, seed, "practice",
                                aseptic_run(model, seed, incubations=((7, 32), (7, 22)))).view())
    assert met["dual-temperature-incubation"] is False
    met = checkpoint_map(replay(model, seed, "practice",
                                aseptic_run(model, seed, incubations=((7, 22), (7, 37)))).view())
    assert met["sterility-samples-incubated"] is False and met["dual-temperature-incubation"] is False


def test_aseptic_containment_waste_and_cleanup_rules(library):
    model = library.get(ASEPTIC)
    seed = 0
    met = checkpoint_map(replay(model, seed, "practice",
                                aseptic_run(model, seed, waste_method="no_treatment")).view())
    assert met["waste-decontaminated"] is False
    met = checkpoint_map(replay(model, seed, "practice",
                                aseptic_run(model, seed, open_turbid=True, containment="open_bench_trash",
                                            dispose_decontaminated=False)).view())
    assert met["contaminated-flasks-contained"] is False
    met = checkpoint_map(replay(model, seed, "practice",
                                aseptic_run(model, seed, disinfect=False, uv=True)).view())
    assert met["uv-not-a-substitute"] is False and met["interior-disinfected-before-work"] is False
    met = checkpoint_map(replay(model, seed, "practice",
                                aseptic_run(model, seed, final_agent="water")).view())
    assert met["post-session-clean"] is False




# filter-sterilize-and-qc-a-supplemented-medium -------------------------------

MEDIA = "filter-sterilize-and-qc-a-supplemented-medium"


def lot_id(model, component):
    if component == "basal":
        return model.parameters["basal_lot_id"]
    if component == "filter":
        return model.parameters["filter_lot_id"]
    return model.parameters[f"{component}_id"]


def used_component(hidden_state, component):
    if component is None:
        return False
    if component == "basal":
        return True
    if component.startswith("serum_lot_"):
        return component != hidden_state["expired_serum_lot"]
    return component != hidden_state["warm_glutamine_aliquot"]


def result_from(view):
    return view["log"][-1]["events"][0]["data"]["batch_result"]


def media_run(model, seed, *, inspect=True, serum_lot=None, serum_volume=50, glutamine_aliquot=None,
              glutamine_volume=5, ph_method="calibrated_ph_meter", osmolality_method="osmometer",
              pore=0.22, membrane="pvdf", collection_bottle=None, pre_rinsed=True, aseptic=True,
              integrity="bubble_point", label=None, draw_control=True, control_volume=10, fresh_pipette=True,
              incubations=((7, 22), (7, 32)), mycoplasma=True, temperature=4,
              light_protected=True, release_status="quarantine_until_qc", aliquots=((4, 50),)):
    state = hidden(model, seed)
    serum_lot = serum_lot or next(lot for lot in ("serum_lot_a", "serum_lot_b") if lot != state["expired_serum_lot"])
    glutamine_aliquot = glutamine_aliquot or next(
        lot for lot in ("glutamine_aliquot_a", "glutamine_aliquot_b") if lot != state["warm_glutamine_aliquot"])
    collection_bottle = collection_bottle or next(
        bottle for bottle in ("bottle_a", "bottle_b") if bottle != state["unlabeled_bottle"])
    complete_label = {
        "medium_name": "MEM-serum-glutamine", "prepared_on": "2026-11-15",
        "expires_on": "2026-11-29", "cell_line": "synthetic-line-1",
        "basal_lot_id": lot_id(model, "basal"), "serum_lot_id": lot_id(model, serum_lot),
        "glutamine_lot_id": lot_id(model, glutamine_aliquot), "filter_lot_id": lot_id(model, "filter"),
        "component_lots_linked": True,
    }
    if label:
        complete_label.update(label)
    actions = []
    if inspect:
        actions.append(act("inspect_supplies"))
    actions += [
        act("add_serum", lot=serum_lot, volume_ml=serum_volume),
        act("add_glutamine", aliquot=glutamine_aliquot, volume_ml=glutamine_volume),
        act("measure_prefiltration_qc", ph_method=ph_method, osmolality_method=osmolality_method),
        act("select_filter", pore_size_um=pore, membrane=membrane),
        act("filter_medium", collection_bottle=collection_bottle, pre_rinsed=pre_rinsed, aseptic_assembly=aseptic),
        act("test_filter_integrity", method=integrity),
    ]
    if draw_control:
        actions.append(act("draw_sterility_control", volume_ml=control_volume, fresh_pipette=fresh_pipette))
    for count, volume in aliquots:
        actions.append(act("aliquot_medium", count=count, volume_each_ml=volume))
    actions.append(act("label_bottle", **complete_label))
    if draw_control:
        for days, temperature_c in incubations:
            actions.append(act("incubate_sterility_control", days=days, temperature_c=temperature_c))
    if mycoplasma:
        actions.append(act("submit_mycoplasma_lot_test"))
    actions += [
        act("store_medium", temperature_c=temperature, light_protected=light_protected, release_status=release_status),
        act("finish_preparation"),
    ]
    return actions


@pytest.mark.parametrize("seed", range(20))
def test_media_correct_run_meets_every_checkpoint(library, seed):
    model = library.get(MEDIA)
    view = replay(model, seed, "practice", media_run(model, seed)).view()
    assert all(checkpoint_map(view).values()), (seed, checkpoint_map(view))
    assert view["debrief"]["all_critical_met"]
    result = view["log"][-1]["events"][0]["data"]["batch_result"]
    assert result["composition"] == {
        "final_volume_ml": 500, "basal_volume_ml": 445, "serum_volume_ml": 50,
        "serum_final_percent": 10, "glutamine_volume_ml": 5,
        "glutamine_final_mm": 2, "glutamine_final_fold": 1,
    }
    assert result["prefiltration_qc"]["osmolality_mosm_kg"] == pytest.approx(292.1)
    assert result["inventory"]["unallocated_volume_ml"] == pytest.approx(280)
    assert result["filtration"]["filter"]["lot_id"] == lot_id(model, "filter")
    selected_serum = next(entry for entry in view["log"] if entry["name"] == "add_serum")["params"]["lot"]
    selected_glutamine = next(entry for entry in view["log"] if entry["name"] == "add_glutamine")["params"]["aliquot"]
    assert result["label"]["basal_lot_id"] == lot_id(model, "basal")
    assert result["label"]["serum_lot_id"] == lot_id(model, selected_serum)
    assert result["label"]["glutamine_lot_id"] == lot_id(model, selected_glutamine)
    assert result["label"]["filter_lot_id"] == lot_id(model, "filter")


def test_media_replay_is_deterministic_seed_dependent_and_structured(library):
    model = library.get(MEDIA)
    actions = media_run(model, 8)
    first = replay(model, 8, "practice", actions).view()
    assert first == replay(model, 8, "practice", actions).view()
    signatures = {(hidden(model, seed)["expired_serum_lot"], hidden(model, seed)["warm_glutamine_aliquot"],
                   hidden(model, seed)["unlabeled_bottle"]) for seed in range(12)}
    assert len(signatures) > 1
    qc = result_from(first)["qc_outcome"]
    assert qc["mycoplasma"]["result"] in {"positive", "negative"}
    assert qc["mycoplasma_result"] == qc["mycoplasma"]["result"]
    assert qc["sterility_control"]["status"] == "no_visible_growth"


def test_media_expired_serum_is_rejected_by_checkpoint(library):
    model = library.get(MEDIA)
    seed = 4
    lot = hidden(model, seed)["expired_serum_lot"]
    view = replay(model, seed, "practice", media_run(model, seed, serum_lot=lot)).view()
    assert checkpoint_map(view)["serum-in-date"] is False
    assert any("Expired serum" in note for note in view["debrief"]["revealed"])


def test_media_room_temperature_glutamine_is_flagged(library):
    model = library.get(MEDIA)
    seed = 3
    aliquot = hidden(model, seed)["warm_glutamine_aliquot"]
    view = replay(model, seed, "practice", media_run(model, seed, glutamine_aliquot=aliquot)).view()
    assert checkpoint_map(view)["glutamine-aliquot-cold"] is False


def test_media_wrong_stock_volumes_change_composition_and_checkpoint(library):
    model = library.get(MEDIA)
    view = replay(model, 2, "practice", media_run(model, 2, serum_volume=25, glutamine_volume=10)).view()
    assert checkpoint_map(view)["supplement-volumes"] is False
    result = view["log"][-1]["events"][0]["data"]["batch_result"]
    assert result["composition"]["basal_volume_ml"] == 465
    assert result["composition"]["glutamine_final_mm"] == 4


def test_media_pH_and_osmolality_require_real_measurement_methods(library):
    model = library.get(MEDIA)
    view = replay(model, 2, "practice", media_run(model, 2, ph_method="phenol_red_colour", osmolality_method="visual_estimate")).view()
    assert checkpoint_map(view)["prefiltration-qc"] is False
    result = view["log"][-1]["events"][0]["data"]["batch_result"]
    assert result["prefiltration_qc"] == {"ph": None, "osmolality_mosm_kg": None}


def test_media_filter_selection_priming_and_assembly_are_checked(library):
    model = library.get(MEDIA)
    view = replay(model, 2, "practice", media_run(model, 2, pore=0.45, membrane="cellulose", pre_rinsed=False, aseptic=False)).view()
    assert checkpoint_map(view)["correct-filter"] is False
    assert checkpoint_map(view)["filter-integrity-verified"] is True


def test_media_visual_inspection_is_not_an_integrity_test(library):
    model = library.get(MEDIA)
    view = replay(model, 2, "practice", media_run(model, 2, integrity="visual_only")).view()
    assert checkpoint_map(view)["filter-integrity-verified"] is False


def test_media_unlabelled_receiving_bottle_is_flagged(library):
    model = library.get(MEDIA)
    seed = 5
    bottle = hidden(model, seed)["unlabeled_bottle"]
    view = replay(model, seed, "practice", media_run(model, seed, collection_bottle=bottle)).view()
    assert checkpoint_map(view)["labeled-collection-bottle"] is False


def test_media_control_sample_and_incubation_rules_are_checked(library):
    model = library.get(MEDIA)
    view = replay(model, 2, "practice", media_run(model, 2, control_volume=5, fresh_pipette=False, incubations=((10, 22),))).view()
    met = checkpoint_map(view)
    assert met["sterility-samples-incubated"] is False and met["dual-temperature-incubation"] is False
    view = replay(model, 2, "practice", media_run(model, 2, incubations=((7, 32), (7, 22)))).view()
    assert checkpoint_map(view)["dual-temperature-incubation"] is False
    view = replay(model, 2, "practice", media_run(model, 2, incubations=((7, 22), (7, 37)))).view()
    assert checkpoint_map(view)["sterility-samples-incubated"] is False


def test_media_mollicutes_pass_the_filter_and_need_the_dedicated_test(library):
    model = library.get(MEDIA)
    def used_hidden_lot(h):
        lot = h["mollicute_lot"]
        return (lot == "basal" or lot == next(x for x in ("serum_lot_a", "serum_lot_b") if x != h["expired_serum_lot"])
                or lot == next(x for x in ("glutamine_aliquot_a", "glutamine_aliquot_b") if x != h["warm_glutamine_aliquot"]))
    seed = seed_where(model, used_hidden_lot)
    view = replay(model, seed, "practice", media_run(model, seed)).view()
    assert checkpoint_map(view)["mycoplasma-test-requested"] is True
    assert view["log"][-1]["events"][-1]["text"].endswith("mycoplasma result: positive.")
    missed = replay(model, seed, "practice", media_run(model, seed, mycoplasma=False)).view()
    assert checkpoint_map(missed)["mycoplasma-test-requested"] is False
    assert missed["log"][-1]["events"][-1]["text"].endswith("mycoplasma result: not_submitted.")


@pytest.mark.parametrize("mycoplasma_case", ["not_requested", "negative", "positive"])
@pytest.mark.parametrize("control_case,expected_status,expected_growth", [
    ("absent", "not_drawn", None),
    ("insufficient", "insufficient_incubation", None),
    ("valid_negative", "no_visible_growth", False),
    ("valid_positive", "visible_growth", True),
])
def test_media_control_and_mycoplasma_result_matrix(library, control_case, expected_status, expected_growth, mycoplasma_case):
    model = library.get(MEDIA)
    if mycoplasma_case == "positive":
        seed = seed_where(model, lambda h: used_component(h, h["mollicute_lot"]))
    elif mycoplasma_case == "negative":
        seed = seed_where(model, lambda h: not used_component(h, h["mollicute_lot"]))
    else:
        seed = 2
    draw_control = control_case != "absent"
    incubations = ((3, 22),) if control_case == "insufficient" else ((7, 22), (7, 32))
    view = replay(model, seed, "practice", media_run(
        model, seed, draw_control=draw_control, incubations=incubations,
        aseptic=control_case != "valid_positive", mycoplasma=mycoplasma_case != "not_requested",
    )).view()
    qc = result_from(view)["qc_outcome"]
    control = qc["sterility_control"]
    mycoplasma = qc["mycoplasma"]
    expected_mycoplasma = "not_submitted" if mycoplasma_case == "not_requested" else mycoplasma_case
    assert control["status"] == expected_status
    assert control["control_drawn"] is draw_control
    assert control["visible_growth"] is expected_growth
    assert control["schedule_complete"] is (control_case in {"valid_negative", "valid_positive"})
    assert mycoplasma == {
        "requested": mycoplasma_case != "not_requested",
        "result": expected_mycoplasma,
    }
    assert qc["visible_growth"] is expected_growth
    assert qc["mycoplasma_result"] == expected_mycoplasma
    consequence = view["log"][-1]["events"][-1]["text"]
    assert consequence.endswith(f"dedicated mycoplasma result: {expected_mycoplasma}.")
    if control_case == "absent":
        assert consequence.startswith("Sterility control: not drawn;")
    elif control_case == "insufficient":
        assert consequence.startswith("Sterility control: insufficient/incubation incomplete")
        assert "no visible growth after" not in consequence
    elif control_case == "valid_negative":
        assert consequence.startswith("Sterility control: no visible growth after the complete dual-temperature schedule;")
    else:
        assert consequence.startswith("Sterility control: visible growth observed;")


def test_media_requested_mycoplasma_outcome_is_private_until_finish(library):
    model = library.get(MEDIA)
    seed = seed_where(model, lambda h: used_component(h, h["mollicute_lot"]))
    view = replay(model, seed, "practice", media_run(model, seed)[:-2]).view()
    assert view["debrief"] is None
    public_log = json.dumps(view["log"])
    assert "mycoplasma result: positive" not in public_log
    assert '"result": "positive"' not in public_log
    finished = replay(model, seed, "practice", media_run(model, seed)).view()
    assert result_from(finished)["qc_outcome"]["mycoplasma"]["result"] == "positive"


def test_media_guided_receiver_coaching_requires_inspection(library):
    model = library.get(MEDIA)
    seed = 5
    bottle = hidden(model, seed)["unlabeled_bottle"]
    private = replay(model, seed, "guided", media_run(
        model, seed, inspect=False, collection_bottle=bottle,
    )).view()
    filter_log = next(entry for entry in private["log"] if entry["name"] == "filter_medium")
    warnings = [event["text"] for event in filter_log["events"] if event["kind"] == "warning"]
    assert warnings == ["Inspect supply and receiving-bottle records before selecting a receiver."]
    assert all("unlabelled" not in warning and "identity and history" not in warning for warning in warnings)

    inspected = replay(model, seed, "guided", media_run(model, seed, collection_bottle=bottle)).view()
    filter_log = next(entry for entry in inspected["log"] if entry["name"] == "filter_medium")
    warnings = [event["text"] for event in filter_log["events"] if event["kind"] == "warning"]
    assert "The selected receiving bottle is unlabelled; its identity and history are unknown." in warnings


def test_media_inspection_and_filter_selection_supply_original_lot_id_evidence(library):
    model = library.get(MEDIA)
    view = replay(model, 2, "practice", media_run(model, 2)).view()
    inspection = view["log"][0]["events"][0]
    assert inspection["data"]["lot_ids"] == {
        component: lot_id(model, component)
        for component in ("basal", "serum_lot_a", "serum_lot_b", "glutamine_aliquot_a", "glutamine_aliquot_b")
    }
    assert inspection["data"]["filter_lot_id"] == lot_id(model, "filter")
    selection = next(entry for entry in view["log"] if entry["name"] == "select_filter")
    assert selection["events"][0]["data"] == {"lot_id": lot_id(model, "filter")}
    label = result_from(view)["label"]
    assert label["component_lots_linked"] is True
    assert all(label[f"{field}_lot_id"] for field in ("basal", "serum", "glutamine", "filter"))


@pytest.mark.parametrize("field", ["basal_lot_id", "serum_lot_id", "glutamine_lot_id", "filter_lot_id"])
def test_media_wrong_lot_ids_fail_despite_self_attestation(library, field):
    model = library.get(MEDIA)
    view = replay(model, 2, "practice", media_run(model, 2, label={field: "wrong-lot"})).view()
    assert checkpoint_map(view)["complete-label-and-lot-trace"] is False


def test_media_missing_lot_ids_are_rejected(library):
    model = library.get(MEDIA)
    actions = media_run(model, 2)
    label_action = next(action for action in actions if action["name"] == "label_bottle")
    for field in ("basal_lot_id", "serum_lot_id", "glutamine_lot_id", "filter_lot_id"):
        del label_action["params"][field]
    with pytest.raises(ActionRejected, match="basal-medium lot id"):
        replay(model, 2, "practice", actions)


def test_media_nonaseptic_filtration_produces_visible_growth_only_after_incubation(library):
    model = library.get(MEDIA)
    early_actions = media_run(model, 2, aseptic=False)[:-5]
    early = replay(model, 2, "practice", early_actions).view()
    assert "turbid" not in json.dumps(early["panels"])
    view = replay(model, 2, "practice", media_run(model, 2, aseptic=False)).view()
    assert checkpoint_map(view)["correct-filter"] is False
    assert view["log"][-1]["events"][-1]["text"].startswith("Sterility control: visible growth observed")


def test_media_label_storage_and_release_are_independent_checkpoints(library):
    model = library.get(MEDIA)
    bad_label = {"medium_name": "medium", "prepared_on": "2026-11-15", "expires_on": "2026-11-15",
                 "cell_line": "unknown", "component_lots_linked": False}
    met = checkpoint_map(replay(model, 2, "practice", media_run(model, 2, label=bad_label)).view())
    assert met["complete-label-and-lot-trace"] is False
    met = checkpoint_map(replay(model, 2, "practice", media_run(model, 2, temperature=22, light_protected=False)).view())
    assert met["cold-dark-storage"] is False
    met = checkpoint_map(replay(model, 2, "practice", media_run(model, 2, release_status="release_immediately")).view())
    assert met["release-pending-qc"] is False


def test_media_late_inspection_is_not_accepted(library):
    model = library.get(MEDIA)
    actions = media_run(model, 2, inspect=False)
    actions.insert(1, act("inspect_supplies"))
    view = replay(model, 2, "practice", actions).view()
    assert checkpoint_map(view)["supplies-inspected"] is False


@pytest.mark.parametrize("name,params,message", [
    ("add_serum", {"lot": "serum_lot_a"}, "needs a value"),
    ("add_serum", {"lot": "unknown", "volume_ml": 50}, "listed options"),
    ("add_serum", {"lot": "serum_lot_a", "volume_ml": True}, "must be a number"),
    ("add_glutamine", {"aliquot": "glutamine_aliquot_a", "volume_ml": 0, "extra": 1}, "Unknown parameter"),
    ("incubate_sterility_control", {"days": 7.5, "temperature_c": 22}, "whole number"),
])
def test_media_malformed_parameters_are_rejected(library, name, params, message):
    model = library.get(MEDIA)
    with pytest.raises(ActionRejected, match=message):
        replay(model, 1, "practice", [act(name, **params)])


def test_media_impossible_sequence_and_overallocation_are_rejected(library):
    model = library.get(MEDIA)
    with pytest.raises(ActionRejected, match="pre-filtration QC"):
        replay(model, 1, "practice", [act("filter_medium", collection_bottle="bottle_a", pre_rinsed=True, aseptic_assembly=True)])
    actions = media_run(model, 2, aliquots=((10, 100),))
    with pytest.raises(ActionRejected, match="exceeds"):
        replay(model, 2, "practice", actions)


def test_media_hidden_lots_are_not_exposed_before_inspection_or_finish(library):
    model = library.get(MEDIA)
    public = public_protocol(model.definition)
    assert "checkpoints" not in public and "parameters" not in public
    view = replay(model, 1, "practice", []).view()
    assert view["debrief"] is None and view["log"] == []
    text = json.dumps(view["panels"])
    for key in ("expired_serum_lot", "warm_glutamine_aliquot", "unlabeled_bottle", "mollicute_lot", "visible_contaminant_lot"):
        assert key not in text
    assert lot_id(model, "basal") not in text
    inspected = replay(model, 1, "practice", [act("inspect_supplies")]).view()
    assert "mollicute_lot" not in json.dumps(inspected)
    assert inspected["debrief"] is None


# passage-an-adherent-line-to-a-target-density --------------------------------

PASSAGE = "passage-an-adherent-line-to-a-target-density"


def passage_run(model, seed, *, disposition="proceed", entered_confluence=None,
                wash_solution="calcium_magnesium_free_bss", wash_volume=15,
                reagent_kind="enzyme_based", reagent_volume=3.75, minutes=2,
                detachment_override=None, neutralization=7.5,
                rcf=200, collection_minutes=5, resuspension_volume=6.0,
                sample_ul=10, dye_ul=10, wrong_tallies=False, wrong_calculation=None,
                flask_count=2, target_cells=500000, final_volume=12.0,
                seed_volume_override=None, previous_passage=12, previous_pdl=18,
                pdl_override=None, temperature=37, co2=5, hours=24):
    h = hidden(model, seed)
    actions = [
        act("inspect_culture", confluence_pct=h["confluence_pct"] if entered_confluence is None else entered_confluence),
        act("decide_culture", disposition=disposition),
    ]
    if disposition != "proceed":
        return actions
    actions += [
        act("remove_medium"),
        act("wash_cells", solution=wash_solution, volume_ml=wash_volume),
        act("add_dissociation_reagent", reagent=reagent_kind, volume_ml=reagent_volume),
        act("incubate_dissociation", minutes=minutes),
    ]
    state, _ = run_state(model, seed, "practice", actions)
    detached = state["actual_detachment"] if detachment_override is None else detachment_override
    actions += [
        act("check_detachment", detached_pct=detached),
        act("neutralize", volume_ml=neutralization),
        act("centrifuge_and_resuspend", rcf_g=rcf, minutes=collection_minutes, final_volume_ml=resuspension_volume),
        act("prepare_count", sample_ul=sample_ul, dye_ul=dye_ul),
    ]
    state, _ = run_state(model, seed, "practice", actions)
    tallies = state["display_counts"]
    if wrong_tallies:
        tallies = {chamber: dict(values) for chamber, values in tallies.items()}
        tallies["A"]["unstained"] += 1
    viable = sum(tally["unstained"] for tally in tallies.values())
    total = viable + sum(tally["stained"] for tally in tallies.values())
    dilution = (sample_ul + dye_ul) / sample_ul
    calculated_concentration = (viable / 2) / 0.0001 * dilution
    calculated_viability = 100 * viable / total if total else 0
    if wrong_calculation == "concentration":
        calculated_concentration *= 1.1
    elif wrong_calculation == "viability":
        calculated_viability = max(0, calculated_viability - 10)
    actions.append(act("record_count",
                       chamber_a_unstained=tallies["A"]["unstained"], chamber_a_stained=tallies["A"]["stained"],
                       chamber_b_unstained=tallies["B"]["unstained"], chamber_b_stained=tallies["B"]["stained"],
                       viable_concentration_cells_ml=calculated_concentration, viability_pct=calculated_viability))
    state, _ = run_state(model, seed, "practice", actions)
    expected = model.expected(state)
    required = target_cells / expected["concentration_cells_ml"]
    seed_volume = required if seed_volume_override is None else seed_volume_override
    actions += [
        act("calculate_seed_volume", flask_count=flask_count,
            target_viable_cells_per_flask=target_cells, final_volume_ml_per_flask=final_volume,
            seed_volume_ml_per_flask=seed_volume),
        act("seed_flasks"),
    ]
    state, _ = run_state(model, seed, "practice", actions)
    pdl = model.expected(state)["pdl_increment"] if pdl_override is None else pdl_override
    actions += [
        act("label_flasks", previous_passage_number=previous_passage,
            previous_cumulative_pdl=previous_pdl, pdl_increment=pdl),
        act("incubate_and_finish", temperature_c=temperature, co2_pct=co2, hours=hours),
    ]
    return actions


def normal_seed(model):
    return seed_where(model, lambda h: not h["overconfluent"])


def test_passage_correct_run_meets_every_applicable_checkpoint_and_returns_structure(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    actions = passage_run(model, seed)
    view = replay(model, seed, "practice", actions).view()
    met = checkpoint_map(view)
    assert all(value for value in met.values() if value is not None), met
    assert met["overconfluent-refused"] is None
    assert view["debrief"]["all_critical_met"]
    result = view["log"][-1]["events"][0]["data"]["result"]
    assert result["included_unstained_cells"] == 121
    assert result["included_stained_cells"] == 9
    assert result["concentration_cells_ml"] == pytest.approx(1.21e6)
    assert result["viability_pct"] == pytest.approx(100 * 121 / 130)
    assert result["resuspension_volume_ml"] == pytest.approx(6.0)
    assert result["remaining_suspension_volume_ml"] == pytest.approx(5.99)
    assert result["viable_harvest_cells"] == pytest.approx(7.26e6)
    assert result["required_seed_volume_ml_per_flask"] == pytest.approx(500000 / 1210000)
    assert result["fresh_medium_ml_per_flask"] == pytest.approx(12 - 500000 / 1210000)
    assert result["viable_cells_seeded_per_flask"] == pytest.approx(500000)
    assert result["total_viable_cells_seeded"] == pytest.approx(1e6)
    assert result["pdl_increment"] == pytest.approx(2)
    assert result["new_passage_number"] == 13 and result["new_cumulative_pdl"] == 20
    assert result["incubation"] == {"temperature_c": 37.0, "co2_pct": 5.0, "hours": 24.0}
    assert "predicted_growth" not in result and "attachment_outcome" not in result


@pytest.mark.parametrize("seed", range(20))
def test_passage_correct_routine_runs_are_seed_robust(library, seed):
    model = library.get(PASSAGE)
    if hidden(model, seed)["overconfluent"]:
        pytest.skip("over-confluent branch tested separately")
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed)).view())
    assert all(value for value in met.values() if value is not None), (seed, met)


def test_passage_overconfluent_culture_is_refused_and_downstream_not_applicable(library):
    model = library.get(PASSAGE)
    seed = seed_where(model, lambda h: h["overconfluent"])
    actions = passage_run(model, seed, disposition="discard_overconfluent")
    view = replay(model, seed, "practice", actions).view()
    met = checkpoint_map(view)
    assert view["finished"] and met["culture-inspected"] and met["overconfluent-refused"]
    assert met["confluence-window"] is None
    assert all(value is None for key, value in met.items() if key not in {
        "culture-inspected", "confluence-window", "overconfluent-refused"})
    view = replay(model, seed, "practice", passage_run(model, seed)).view()
    assert checkpoint_map(view)["overconfluent-refused"] is False


def test_passage_inspection_and_normal_disposition_errors(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, entered_confluence=80 if hidden(model, seed)["confluence_pct"] != 80 else 79)).view())
    assert met["culture-inspected"] is False
    actions = passage_run(model, seed, disposition="discard_overconfluent")
    met = checkpoint_map(replay(model, seed, "practice", actions).view())
    assert met["confluence-window"] is False and met["overconfluent-refused"] is None


def test_passage_wash_and_reagent_choices_are_flagged(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, wash_solution="complete_medium")).view())
    assert met["wash-removes-inhibitors"] is False
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, reagent_volume=2)).view())
    assert met["dissociation-reagent-volume"] is False
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, reagent_kind="enzyme_free")).view())
    assert met["dissociation-reagent-volume"] is False and met["detachment-confirmed"] is False


def test_passage_overexposure_reduces_viability_and_changes_count_and_pdl(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    good_state, _ = run_state(model, seed, "practice", passage_run(model, seed))
    long_state, _ = run_state(model, seed, "practice", passage_run(model, seed, minutes=10))
    view = replay(model, seed, "practice", passage_run(model, seed, minutes=10)).view()
    met = checkpoint_map(view)
    assert met["dissociation-time-bounded"] is False and met["harvest-viability"] is False
    assert model.expected(long_state)["viability_pct"] < model.expected(good_state)["viability_pct"]
    assert model.expected(long_state)["pdl_increment"] < model.expected(good_state)["pdl_increment"]
    # Arithmetic remains self-consistent with the new displayed tallies.
    assert met["count-dilution-and-tallies"] and met["count-concentration-and-viability"]
    assert met["seed-volume-correct"] and met["passage-and-pdl-record"]


def test_passage_neutralization_collection_and_detachment_errors(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, neutralization=3.75)).view())
    assert met["neutralized-before-count"] is False and met["harvest-viability"] is False
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, rcf=800)).view())
    assert met["centrifuge-and-resuspension"] is False
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, detachment_override=90)).view())
    assert met["detachment-confirmed"] is False


def test_passage_count_transcription_dilution_and_calculation_rules(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, wrong_tallies=True)).view())
    assert met["count-dilution-and-tallies"] is False
    assert met["count-concentration-and-viability"] is True
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, dye_ul=20)).view())
    assert met["count-dilution-and-tallies"] is False
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, wrong_calculation="concentration")).view())
    assert met["count-concentration-and-viability"] is False
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, wrong_calculation="viability")).view())
    assert met["count-concentration-and-viability"] is False
    state, _ = run_state(model, seed, "practice", passage_run(model, seed))
    assert model.expected(state)["concentration_cells_ml"] == pytest.approx(1.21e6)


def test_passage_seed_target_volume_and_pdl_mistakes_are_flagged(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, seed_volume_override=0.45)).view())
    assert met["seed-volume-correct"] is False and met["passage-and-pdl-record"] is True
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, target_cells=400000)).view())
    assert met["seed-volume-correct"] is False
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, final_volume=10)).view())
    assert met["seed-volume-correct"] is False
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, previous_passage=11)).view())
    assert met["passage-and-pdl-record"] is False
    met = checkpoint_map(replay(model, seed, "practice", passage_run(model, seed, pdl_override=3)).view())
    assert met["passage-and-pdl-record"] is False


def test_passage_low_yield_negative_pdl_passes_action_schema_and_updates_cumulative(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    expected_pdl = -0.5849625007211562
    assert expected_pdl == pytest.approx(math.log2(2 / 3), abs=1e-15)
    actions = passage_run(model, seed, resuspension_volume=1.0, pdl_override=expected_pdl)
    view = replay(model, seed, "practice", actions).view()
    result = view["log"][-1]["events"][0]["data"]["result"]
    assert 1210000 / 1815000 == pytest.approx(2 / 3)
    assert expected_pdl < 0
    assert result["resuspension_volume_ml"] == pytest.approx(1.0)
    assert result["remaining_suspension_volume_ml"] == pytest.approx(0.99)
    assert result["viable_harvest_cells"] == pytest.approx(1210000)
    assert result["pdl_increment"] == pytest.approx(expected_pdl)
    assert result["new_cumulative_pdl"] == pytest.approx(17.415037499278844, abs=1e-12)
    assert 18 + expected_pdl == pytest.approx(17.415037499278844, abs=1e-12)
    label = next(action for action in actions if action["name"] == "label_flasks")
    assert label["params"]["pdl_increment"] == pytest.approx(expected_pdl)
    assert checkpoint_map(view)["passage-and-pdl-record"] is True
    with pytest.raises(ActionRejected, match="Current PDL increment must be between -20 and 20 PDL"):
        replay(model, seed, "practice", passage_run(
            model, seed, resuspension_volume=1.0, pdl_override=-20.001))


def test_passage_incubation_record_is_checked_without_growth_claim(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    view = replay(model, seed, "practice", passage_run(model, seed, temperature=35)).view()
    assert checkpoint_map(view)["incubation-and-result"] is False
    assert "no attachment or growth outcome is predicted" in view["log"][-1]["events"][0]["text"]


def test_passage_action_order_and_physical_feasibility_are_rejected(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    with pytest.raises(ActionRejected, match="Inspect the culture"):
        replay(model, seed, "practice", [act("remove_medium")])
    with pytest.raises(ActionRejected, match="before calculating"):
        replay(model, seed, "practice", passage_run(model, seed)[:2] + [
            act("calculate_seed_volume", flask_count=2, target_viable_cells_per_flask=500000,
                final_volume_ml_per_flask=12, seed_volume_ml_per_flask=0.4)])
    with pytest.raises(ActionRejected, match="enough viable cells"):
        replay(model, seed, "practice", passage_run(model, seed, target_cells=5000000))
    with pytest.raises(ActionRejected, match="cannot exceed"):
        replay(model, seed, "practice", passage_run(model, seed, seed_volume_override=13))


@pytest.mark.parametrize("plan_kind", ["required", "entered"])
def test_passage_seed_plan_accepts_exact_post_count_remaining_volume(library, plan_kind):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    sample_ul = 100
    remaining = 6.0 - sample_ul / 1000
    kwargs = {"sample_ul": sample_ul, "dye_ul": sample_ul}
    if plan_kind == "required":
        kwargs["target_cells"] = round(1210000 * remaining / 2)
    else:
        kwargs["seed_volume_override"] = remaining / 2
    state, _ = run_state(model, seed, "practice", passage_run(model, seed, **kwargs))
    result = model.expected(state)
    assert state["remaining_suspension_volume_ml"] == pytest.approx(remaining)
    assert result["remaining_suspension_volume_ml"] == pytest.approx(remaining)
    assert result["resuspension_volume_ml"] == pytest.approx(6.0)
    assert result["viable_harvest_cells"] == pytest.approx(7.26e6)
    assert result["pdl_increment"] == pytest.approx(2)


@pytest.mark.parametrize("plan_kind", ["required", "entered"])
def test_passage_seed_plan_rejects_just_above_post_count_remaining_volume(library, plan_kind):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    sample_ul = 100
    remaining = 6.0 - sample_ul / 1000
    kwargs = {"sample_ul": sample_ul, "dye_ul": sample_ul}
    if plan_kind == "required":
        kwargs["target_cells"] = round(1210000 * (remaining + 0.001) / 2)
        message = "remaining after the counting sample does not contain enough viable cells"
    else:
        kwargs["seed_volume_override"] = (remaining + 0.001) / 2
        message = "more suspension than remains after the counting sample"
    with pytest.raises(ActionRejected, match=message):
        replay(model, seed, "practice", passage_run(model, seed, **kwargs))


def test_passage_prepare_count_deducts_nondefault_sample_exactly_once(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    sample_ul = 25
    actions = passage_run(model, seed, sample_ul=sample_ul, dye_ul=sample_ul)
    prepare_index = next(index for index, action in enumerate(actions) if action["name"] == "prepare_count")
    through_count = actions[:prepare_index + 1]
    state, log = run_state(model, seed, "practice", through_count)
    assert state["resuspension_volume"] == pytest.approx(6.0)
    assert state["remaining_suspension_volume_ml"] == pytest.approx(5.975)
    assert log[prepare_index]["events"][0]["data"] == {
        "chambers": state["display_counts"],
        "dilution": 2.0,
        "count_sample_volume_ml": 0.025,
        "remaining_suspension_volume_ml": 5.975,
    }
    with pytest.raises(ActionRejected, match="counting mixture has already been prepared"):
        run_state(model, seed, "practice", through_count + [actions[prepare_index]])
    final_state, _ = run_state(model, seed, "practice", actions)
    assert final_state["remaining_suspension_volume_ml"] == pytest.approx(5.975)
    assert model.expected(final_state)["remaining_suspension_volume_ml"] == pytest.approx(5.975)
    assert model.expected(final_state)["pdl_increment"] == pytest.approx(2)


def test_passage_schema_rejects_malformed_parameters(library):
    model = library.get(PASSAGE)
    with pytest.raises(ActionRejected, match="number"):
        check_parameters(model.action_specs["inspect_culture"], {"confluence_pct": True})
    with pytest.raises(ActionRejected, match="whole number"):
        check_parameters(model.action_specs["inspect_culture"], {"confluence_pct": 80.5})
    with pytest.raises(ActionRejected, match="Unknown parameter"):
        check_parameters(model.action_specs["remove_medium"], {"volume_ml": 10})
    with pytest.raises(ActionRejected, match="listed options"):
        check_parameters(model.action_specs["decide_culture"], {"disposition": "maybe"})


def test_passage_replay_determinism_seed_dependence_and_hidden_privacy(library):
    model = library.get(PASSAGE)
    seed = normal_seed(model)
    actions = passage_run(model, seed)
    assert replay(model, seed, "practice", actions).view() == replay(model, seed, "practice", actions).view()
    confluences = {hidden(model, value)["confluence_pct"] for value in range(20)}
    detachments = {hidden(model, value)["base_detachment_pct"] for value in range(20)}
    assert len(confluences) > 1 and len(detachments) > 1
    over_seed = seed_where(model, lambda h: h["overconfluent"])
    state, _ = run_state(model, over_seed, "practice", [])
    public_text = json.dumps(model.visible(state)) + json.dumps(public_protocol(model.definition))
    assert "base_detachment" not in public_text and '"hidden"' not in public_text
    assert "Displayed confluence" not in json.dumps(model.visible(state))
    # The actual value becomes observable only through the inspection action.
    inspected = replay(model, over_seed, "practice", [act("inspect_culture", confluence_pct=95)]).view()
    assert inspected["panels"][0]["rows"][1] == ["Displayed confluence", "95%"]


# API ------------------------------------------------------------------------------

@pytest.fixture
def api(tmp_path):
    settings = Settings(database_url=f"sqlite:///{tmp_path / 'bench.db'}", content_root=CONTENT,
                        private_assessments_root=tmp_path / "private", allowed_origins=(ORIGIN,),
                        cookie_secure=False)
    from courselab.db import Base
    app = create_app(settings)
    Base.metadata.create_all(app.state.engine)
    with TestClient(app) as client:
        yield client


def test_api_lists_protocols_without_checkpoints(api):
    listed = api.get("/api/v1/bench/protocols").json()
    assert {item["id"] for item in listed} == set(MODELS)
    for item in listed:
        detail = api.get(f"/api/v1/bench/protocols/{item['id']}").json()
        assert "checkpoints" not in detail and "parameters" not in detail and "guided_steps" not in detail
        assert detail["actions"] and detail["limitations"]


def test_api_replay_hides_debrief_until_finished(api):
    url = f"/api/v1/bench/protocols/{BSC}/replay"
    body = {"seed": 3, "mode": "practice", "actions": [act("inspect_cabinet")]}
    running = api.post(url, json=body, headers={"Origin": ORIGIN})
    assert running.status_code == 200
    payload = running.json()
    assert payload["debrief"] is None and "hidden" not in json.dumps(payload)
    assert "description" not in json.dumps(payload["panels"])
    body["actions"].append(act("report_out_of_service"))
    finished = api.post(url, json=body, headers={"Origin": ORIGIN}).json()
    assert finished["finished"] and finished["debrief"]["checkpoints"]
    assert "not a grade" in finished["debrief"]["note"]


def test_api_rejections(api):
    url = f"/api/v1/bench/protocols/{PIPETTE}/replay"
    rejected = api.post(url, json={"seed": 1, "mode": "practice", "actions": [act("dispense", touch_off=True)]},
                        headers={"Origin": ORIGIN})
    assert rejected.status_code == 422 and rejected.json()["rejected_index"] == 0
    assert api.post(url, json={"seed": -1, "mode": "practice", "actions": []},
                    headers={"Origin": ORIGIN}).status_code == 422
    assert api.post(url, json={"seed": 1, "mode": "exam", "actions": []}, headers={"Origin": ORIGIN}).status_code == 422
    assert api.post(url, json={"seed": 1, "mode": "practice", "actions": [], "extra": 1},
                    headers={"Origin": ORIGIN}).status_code == 422
    assert api.post(url, json={"seed": 1, "mode": "practice", "actions": []}).status_code == 403
    assert api.post("/api/v1/bench/protocols/none/replay", json={"seed": 1, "mode": "practice", "actions": []},
                    headers={"Origin": ORIGIN}).status_code == 404
    assert api.get("/api/v1/bench/protocols/none").status_code == 404


# Phase B: cryopreservation and contamination ------------------------------

CRYO = "freeze-and-thaw-with-viability-outcomes"
CONTAMINATION = "diagnose-a-contaminated-culture-from-clues"


@pytest.fixture(scope="module")
def cryo_model(library):
    return library.get(CRYO)


@pytest.fixture(scope="module")
def contamination_model(library):
    return library.get(CONTAMINATION)


def test_phase_b_models_are_registered_with_their_canonical_protocols(library):
    assert library.get(CRYO).__class__ is CryopreservationRun
    assert library.get(CONTAMINATION).__class__ is ContaminationDiagnosis
    assert len(library.get(CRYO).definition["actions"]) == 13
    assert len(library.get(CRYO).definition["checkpoints"]) == 15
    assert len(library.get(CONTAMINATION).definition["actions"]) == 9
    assert len(library.get(CONTAMINATION).definition["checkpoints"]) == 13


def test_default_presenter_is_identity_for_every_other_model(library):
    custom_presenters = {
        CRYO,
        "pendulum-gyro-and-forced-oscillator-triage",
        "gamma-spectroscopy-mca-deadtime-triage",
        "battery-eis-and-capacity-fade-triage",
        "fluorescence-microscope-alignment-and-snr-triage",
        "enzyme-kinetics-and-uv-vis-unknown-triage",
        "semiconductor-mosfet-iv-and-photodiode-triage",
        "power-converter-buck-thermal-and-gate-drive-triage",
        "biomedical-imaging-phantom-ct-mri-snr-triage",
        "catalytic-packed-bed-rtd-and-selectivity-triage",
        "mass-spec-esi-tuning-and-mass-calibration-triage",
        "robotics-kalman-imu-and-compliance-triage",
        "cryopreservation-vitrification-and-warming-triage",
        "uhv-pumpdown-rga-leak-and-cryostat-triage",
        "rf-vna-s11-matching-and-emi-triage",
        "flow-cytometry-facs-compensation-and-gating-triage",
        "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage",
        "rtos-can-bus-watchdog-and-jitter-triage",
    }
    for protocol_id in set(MODELS) - custom_presenters:
        model = library.get(protocol_id)
        view = replay(model, 0, "practice", []).view()
        assert model.present_view(view) is view, protocol_id

    for pid in sorted(custom_presenters - {CRYO}):
        custom_model = library.get(pid)
        custom_view = replay(custom_model, 0, "practice", []).view()
        assert custom_model.present_view(custom_view) is not custom_view


def test_run_view_invokes_presenter_exactly_once_per_view(library, monkeypatch):
    model = library.get(PIPETTE)
    calls = []
    original = model.present_view

    def counting_presenter(view):
        calls.append(view)
        return original(view)

    monkeypatch.setattr(model, "present_view", counting_presenter)
    run = replay(model, 0, "practice", [])
    first = run.view()
    second = run.view()
    assert first == second
    assert len(calls) == 2


# Cryopreservation -------------------------------------------------------------

def learner_view(cryo_model, seed, actions):
    """Exercise the cryo_model presenter proposed for the shared engine output hook."""
    return replay(cryo_model, seed, "practice", actions).view()


def cryo_run(cryo_model, seed, *, harvest_concentration=2e6, harvest_viability=95,
             harvest_volume=5.0, final_volume=4.0, dmso_volume=0.4,
             base_volume=3.6, medium_temperature=4, addition_temperature=4,
             addition_method="cold_dropwise", addition_minutes=2,
             vial_count=4, volume_per_vial=1.0, viable_per_vial=2500000,
             cooling_method="controlled_rate", cooling_rate=1.0,
             hold_temperature=-80, hold_hours=16, storage_phase="vapour",
             storage_temperature=-150, dewar="CRYO-A", rack="R-02", box="B-07",
             position="D4", bank_tier="working_stock", thaw_temperature=37,
             thaw_seconds=45, thaw_endpoint="small_ice_remains", medium_ml=9.0,
             dilution_method="gradual_with_mixing", dilution_temperature=37,
             rcf=200, collection_minutes=5, supernatant_removed=True,
             recount_volume=2.0, wrong_recount=False, disposition="quarantine_pending_qc",
             sterility="pending", identity="reference_on_file",
             forward_record="lesson_8_bank_ledger"):
    actions = [
        act("harvest_and_count", viable_concentration_cells_ml=harvest_concentration,
            viability_pct=harvest_viability, suspension_volume_ml=harvest_volume),
        act("prepare_freeze_medium", final_volume_ml=final_volume,
            dmso_volume_ml=dmso_volume, base_volume_ml=base_volume,
            temperature_c=medium_temperature),
        act("add_dmso", temperature_c=addition_temperature,
            addition_method=addition_method, elapsed_minutes=addition_minutes),
        act("aliquot_vials", vial_count=vial_count,
            volume_per_vial_ml=volume_per_vial, viable_cells_per_vial=viable_per_vial),
        act("cool_vials", method=cooling_method, rate_c_per_min=cooling_rate,
            hold_temperature_c=hold_temperature, hold_hours=hold_hours),
        act("store_vials", phase=storage_phase, temperature_c=storage_temperature),
        act("record_location", dewar_id=dewar, rack_id=rack, box_id=box,
            position_id=position, bank_tier=bank_tier),
        act("thaw_vial", temperature_c=thaw_temperature,
            duration_seconds=thaw_seconds, endpoint=thaw_endpoint),
        act("dilute_post_thaw", medium_ml=medium_ml,
            addition_method=dilution_method, medium_temperature_c=dilution_temperature),
        act("remove_dmso", rcf_g=rcf, minutes=collection_minutes,
            supernatant_removed=supernatant_removed, final_volume_ml=recount_volume),
    ]
    state, _ = run_state(cryo_model, seed, "practice", actions)
    outcome = cryo_model._outcome(state)
    if wrong_recount:
        outcome["post_thaw_viable_cells_recovered"] *= 1.1
    actions += [
        act("recount_post_thaw",
            viable_cells_recovered=outcome["post_thaw_viable_cells_recovered"],
            viability_pct=outcome["post_thaw_viability_pct"],
            viable_concentration_cells_ml=outcome["post_thaw_viable_concentration_cells_ml"]),
        act("quarantine_stock", disposition=disposition, sterility_status=sterility,
            identity_status=identity, forward_record=forward_record),
        act("finish"),
    ]
    return actions


def test_cryo_correct_run_meets_every_checkpoint_and_returns_structure(cryo_model):
    seed = seed_where(cryo_model, lambda h: h["baseline_post_thaw_viability_pct"] == 92)
    actions = cryo_run(cryo_model, seed)
    state, _ = run_state(cryo_model, seed, "practice", actions)
    view = learner_view(cryo_model, seed, actions)
    met = checkpoint_map(view)
    assert set(met) == set(cryo_model.checkpoint_ids())
    assert all(value is True for value in met.values()), met
    assert view["debrief"]["all_critical_met"]
    result = state["result"]
    display_result = view["log"][-1]["events"][0]["data"]["result"]
    assert result["expected_viable_harvest_cells"] == 1e7
    assert result["expected_batch_viable_concentration_cells_ml"] == 2.5e6
    assert result["post_thaw_viability_pct"] == 92
    assert result["prefreeze_total_cells_in_vial"] == pytest.approx(2500000 / 0.95)
    assert result["post_thaw_viable_cells_recovered"] == pytest.approx(2500000 * 92 / 95)
    assert result["post_thaw_viable_concentration_cells_ml"] == pytest.approx(2500000 * 92 / 95 / 2)
    assert result["recovery_of_initially_viable_pct"] == pytest.approx(100 * 92 / 95)
    assert result["diluted_dmso_pct"] == 1
    assert result["residual_dmso_ml"] == pytest.approx(0.005)
    assert result["residual_dmso_pct"] == pytest.approx(0.25)
    assert result["quarantine"]["disposition"] == "quarantine_pending_qc"
    assert result["location"] == {"dewar_id": "CRYO-A", "rack_id": "R-02", "box_id": "B-07", "position_id": "D4", "bank_tier": "working_stock"}
    assert "predicted_growth" not in result and "release_approved" not in result
    assert display_result["post_thaw_viable_cells_recovered"] == 2421053
    assert type(display_result["post_thaw_viable_cells_recovered"]) is int
    assert display_result["post_thaw_viable_concentration_cells_ml"] == 1210526
    assert type(display_result["post_thaw_viable_concentration_cells_ml"]) is int
    assert display_result["recovery_of_initially_viable_pct"] == 96.84211


@pytest.mark.parametrize("seed", range(20))
def test_cryo_correct_runs_are_seed_robust(cryo_model, seed):
    met = checkpoint_map(replay(cryo_model, seed, "practice", cryo_run(cryo_model, seed)).view())
    assert all(value is True for value in met.values()), (seed, met)


def test_cryo_harvest_medium_and_aliquot_checkpoints(cryo_model):
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, harvest_viability=94)).view())
    assert met["harvest-and-count"] is False
    assert all(value for key, value in met.items() if key != "harvest-and-count")
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, dmso_volume=0.5, base_volume=3.5)).view())
    assert met["freeze-medium-composition"] is False
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, medium_temperature=22)).view())
    assert met["freeze-medium-composition"] is False and met["cold-dropwise-dmso"] is True
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, vial_count=3)).view())
    assert met["aliquot-conservation"] is False


def test_cryo_room_temperature_dmso_mistake_lowers_viability(cryo_model):
    seed = 0
    good = cryo_model._outcome(run_state(cryo_model, seed, "practice", cryo_run(cryo_model, seed))[0])
    bad_actions = cryo_run(cryo_model, seed, addition_temperature=22)
    bad = cryo_model._outcome(run_state(cryo_model, seed, "practice", bad_actions)[0])
    met = checkpoint_map(replay(cryo_model, seed, "practice", bad_actions).view())
    assert met["cold-dropwise-dmso"] is False
    assert met["post-thaw-viability"] is False
    assert met["freeze-medium-composition"] is True and met["controlled-cooling"] is True
    assert bad["post_thaw_viability_pct"] < good["post_thaw_viability_pct"]


def test_cryo_non_dropwise_dmso_is_same_mistake_family(cryo_model):
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, addition_method="rapid_single_bolus")).view())
    assert met["cold-dropwise-dmso"] is False and met["post-thaw-viability"] is False


def test_cryo_missing_cooling_container_mistake_lowers_viability(cryo_model):
    seed = 0
    good = cryo_model._outcome(run_state(cryo_model, seed, "practice", cryo_run(cryo_model, seed))[0])
    actions = cryo_run(cryo_model, seed, cooling_method="uncontrolled_freezer")
    bad = cryo_model._outcome(run_state(cryo_model, seed, "practice", actions)[0])
    met = checkpoint_map(replay(cryo_model, seed, "practice", actions).view())
    assert met["controlled-cooling"] is False and met["post-thaw-viability"] is False
    assert met["cold-dropwise-dmso"] is True and met["fast-thaw"] is True
    assert bad["post_thaw_viability_pct"] < good["post_thaw_viability_pct"]


def test_cryo_cooling_rate_and_hold_are_checked(cryo_model):
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, cooling_rate=10)).view())
    assert met["controlled-cooling"] is False
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, hold_hours=12)).view())
    assert met["controlled-cooling"] is False


def test_cryo_liquid_phase_storage_is_independent_safety_mistake(cryo_model):
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, storage_phase="liquid")).view())
    assert met["vapour-phase-storage"] is False
    assert met["post-thaw-viability"] is True
    assert met["controlled-cooling"] is True and met["fast-thaw"] is True


def test_cryo_location_and_bank_forward_records(cryo_model):
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, box="UNKNOWN")).view())
    assert met["location-record"] is False and met["bank-tier-forward-link"] is True
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, forward_record="none")).view())
    assert met["bank-tier-forward-link"] is False and met["location-record"] is True


def test_cryo_slow_thaw_mistake_lowers_viability(cryo_model):
    seed = 0
    good = cryo_model._outcome(run_state(cryo_model, seed, "practice", cryo_run(cryo_model, seed))[0])
    actions = cryo_run(cryo_model, seed, thaw_temperature=22, thaw_seconds=1200,
                       thaw_endpoint="room_temperature_equilibrated")
    bad = cryo_model._outcome(run_state(cryo_model, seed, "practice", actions)[0])
    met = checkpoint_map(replay(cryo_model, seed, "practice", actions).view())
    assert met["fast-thaw"] is False and met["post-thaw-viability"] is False
    assert met["controlled-cooling"] is True and met["post-thaw-dilution"] is True
    assert bad["post_thaw_viability_pct"] < good["post_thaw_viability_pct"]


def test_cryo_extended_warming_is_not_accepted(cryo_model):
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, thaw_seconds=300, thaw_endpoint="fully_melted_extended")).view())
    assert met["fast-thaw"] is False


def test_cryo_dilution_and_dmso_removal_mistakes(cryo_model):
    actions = cryo_run(cryo_model, 0, medium_ml=0)
    met = checkpoint_map(replay(cryo_model, 0, "practice", actions).view())
    assert met["post-thaw-dilution"] is False and met["post-thaw-viability"] is False
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, dilution_method="rapid_single_bolus")).view())
    assert met["post-thaw-dilution"] is False
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, supernatant_removed=False)).view())
    assert met["dmso-removal"] is False and met["post-thaw-viability"] is False
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, rcf=800)).view())
    assert met["dmso-removal"] is False


def test_cryo_recount_arithmetic_is_checked_independently(cryo_model):
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, wrong_recount=True)).view())
    assert met["recount-arithmetic"] is False and met["post-thaw-viability"] is True


def test_cryo_quarantine_and_qc_status_are_checked(cryo_model):
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, disposition="release_to_routine_use", sterility="clear")).view())
    assert met["quarantine-pending-qc"] is False
    met = checkpoint_map(replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, identity="mismatch")).view())
    assert met["quarantine-pending-qc"] is False
    pending_view = replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, identity="pending")).view()
    met = checkpoint_map(pending_view)
    assert met["quarantine-pending-qc"] is False
    assert "pending identity does not satisfy" in next(row["detail"] for row in pending_view["debrief"]["checkpoints"] if row["id"] == "quarantine-pending-qc")
    pending_result = pending_view["log"][-1]["events"][0]["data"]["result"]
    assert pending_result["quarantine"]["disposition"] == "quarantine_pending_qc"
    assert pending_result["quarantine"]["identity_status"] == "pending"


def test_cryo_action_order_duplicates_and_feasibility_are_rejected(cryo_model):
    with pytest.raises(ActionRejected, match="harvest/count"):
        replay(cryo_model, 0, "practice", [act("prepare_freeze_medium", final_volume_ml=4, dmso_volume_ml=0.4, base_volume_ml=3.6, temperature_c=4)])
    with pytest.raises(ActionRejected, match="already"):
        replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0)[:2] + [cryo_run(cryo_model, 0)[1]])
    with pytest.raises(ActionRejected, match="more viable cells"):
        replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0, viable_per_vial=4000000))
    with pytest.raises(ActionRejected, match="before stock disposition"):
        replay(cryo_model, 0, "practice", cryo_run(cryo_model, 0)[:10] + [act("quarantine_stock", disposition="quarantine_pending_qc", sterility_status="pending", identity_status="reference_on_file", forward_record="lesson_8_bank_ledger")])


def test_cryo_schema_rejects_malformed_parameters(cryo_model):
    with pytest.raises(ActionRejected, match="number"):
        check_parameters(cryo_model.action_specs["harvest_and_count"], {"viable_concentration_cells_ml": True, "viability_pct": 95, "suspension_volume_ml": 5})
    with pytest.raises(ActionRejected, match="whole number"):
        check_parameters(cryo_model.action_specs["aliquot_vials"], {"vial_count": 4.5, "volume_per_vial_ml": 1, "viable_cells_per_vial": 2500000})
    with pytest.raises(ActionRejected, match="between"):
        check_parameters(cryo_model.action_specs["thaw_vial"], {"temperature_c": 37, "duration_seconds": 0, "endpoint": "small_ice_remains"})
    with pytest.raises(ActionRejected, match="Unknown parameter"):
        check_parameters(cryo_model.action_specs["finish"], {"approved": True})
    with pytest.raises(ActionRejected, match="listed options"):
        check_parameters(cryo_model.action_specs["store_vials"], {"phase": "gas-ish", "temperature_c": -150})
    with pytest.raises(ActionRejected, match="short identifier"):
        check_parameters(cryo_model.action_specs["record_location"], {"dewar_id": "private donor name", "rack_id": "R-02", "box_id": "B-07", "position_id": "D4", "bank_tier": "working_stock"})


def test_cryo_replay_determinism_seed_dependence_and_hidden_privacy(cryo_model):
    actions = cryo_run(cryo_model, 0)
    assert replay(cryo_model, 0, "practice", actions).view() == replay(cryo_model, 0, "practice", actions).view()
    baselines = {hidden(cryo_model, seed)["baseline_post_thaw_viability_pct"] for seed in range(20)}
    assert baselines == {92.0, 93.0}
    state, _ = run_state(cryo_model, 0, "practice", [])
    public_text = json.dumps(cryo_model.visible(state)) + json.dumps(public_protocol(cryo_model.definition))
    assert '"hidden"' not in public_text
    assert "baseline_post_thaw" not in public_text and "viability_multiplier" not in public_text
    assert "92.0" not in public_text and "93.0" not in public_text
    partial = replay(cryo_model, 0, "practice", actions[:5]).view()
    assert partial["debrief"] is None and not partial["finished"]
    partial_text = json.dumps(partial)
    assert "baseline_post_thaw" not in partial_text and "viability_multiplier" not in partial_text
    finished = replay(cryo_model, 0, "practice", actions).view()
    assert any("Hidden seeded baseline" in note for note in finished["debrief"]["revealed"])



def assert_clean_learner_render(view):
    panels = json.dumps(view["panels"], ensure_ascii=False)
    log = json.dumps(view["log"], ensure_ascii=False)
    finished = json.dumps(view, ensure_ascii=False)
    debrief = json.dumps(view["debrief"], ensure_ascii=False)
    direct_result = json.dumps(view["log"][-1]["events"][0]["data"]["result"], ensure_ascii=False)
    for rendered in (panels, log, finished, debrief, direct_result):
        assert not re.search(r"[eE][+-]\d+", rendered), rendered
        assert not re.search(r"\d+\.\d{7,}", rendered), rendered
    assert "'harvest':" not in debrief
    assert "Rounded display result" in debrief


def test_cryo_adversarial_complete_learner_render_has_no_exponents_or_float_artifacts(cryo_model):
    seed = seed_where(cryo_model, lambda h: h["baseline_post_thaw_viability_pct"] == 92)
    correct_actions = cryo_run(cryo_model, seed)
    correct_view = learner_view(cryo_model, seed, correct_actions)
    assert_clean_learner_render(correct_view)
    aliquot_panel = next(panel for panel in correct_view["panels"] if panel["title"] == "Cryovials")
    assert ["Viable target per vial", "2,500,000 cells"] in aliquot_panel["rows"]
    recount = next(row for row in correct_view["debrief"]["checkpoints"] if row["id"] == "recount-arithmetic")
    assert "2,421,053 viable cells" in recount["detail"]
    assert "1,210,526 cells/mL" in recount["detail"]
    display_result = correct_view["log"][-1]["events"][0]["data"]["result"]
    assert display_result["post_thaw_viable_cells_recovered"] == 2421053.0
    state, _ = run_state(cryo_model, seed, "practice", correct_actions)
    assert state["result"]["post_thaw_viable_cells_recovered"] == pytest.approx(2500000 * 92 / 95)
    assert state["result"]["post_thaw_viable_cells_recovered"] != display_result["post_thaw_viable_cells_recovered"]
    adversarial_actions = cryo_run(
        cryo_model, seed, addition_temperature=22, addition_method="rapid_single_bolus",
        cooling_method="uncontrolled_freezer", cooling_rate=10,
        storage_phase="liquid", thaw_temperature=22, thaw_seconds=1200,
        thaw_endpoint="room_temperature_equilibrated", dilution_method="rapid_single_bolus",
        supernatant_removed=False,
    )
    adversarial_view = learner_view(cryo_model, seed, adversarial_actions)
    assert_clean_learner_render(adversarial_view)
    assert checkpoint_map(adversarial_view)["post-thaw-viability"] is False
    assert learner_view(cryo_model, seed, adversarial_actions) == adversarial_view



@pytest.mark.parametrize(("overrides", "checkpoint", "parameter"), [
    ({"harvest_viability": 94.9999999}, "harvest-and-count", "viability_pct"),
    ({"cooling_rate": 1.20000001}, "controlled-cooling", "rate_c_per_min"),
])
def test_cryo_replay_purity_at_near_checkpoint_boundaries(cryo_model, overrides, checkpoint, parameter):
    actions = cryo_run(cryo_model, 0, **overrides)
    original = copy.deepcopy(actions)
    original_json = json.dumps(actions, sort_keys=True)
    engine_views = []
    presented_views = []
    failed_sets = []
    for _ in range(3):
        engine_view = replay(cryo_model, 0, "practice", actions).view()
        engine_snapshot = copy.deepcopy(engine_view)
        engine_views.append(engine_view)
        presented_view = cryo_model.present_view(engine_view)
        assert engine_view == engine_snapshot  # presentation also leaves its input untouched
        assert actions == original
        assert json.dumps(actions, sort_keys=True) == original_json
        presented_views.append(presented_view)
        met = checkpoint_map(presented_view)
        assert met[checkpoint] is False
        failed_sets.append({cid for cid, passed in met.items() if passed is False})
    assert engine_views[0] == engine_views[1] == engine_views[2]
    assert presented_views[0] == presented_views[1] == presented_views[2]
    assert failed_sets[0] == failed_sets[1] == failed_sets[2]
    action_index = 0 if parameter == "viability_pct" else 4
    value = actions[action_index]["params"][parameter]
    assert type(value) is float
    assert value == next(iter(overrides.values()))
    assert not isinstance(value, str)


def test_cryo_small_nonzero_input_is_lossless_readable_in_complete_presented_view(cryo_model):
    actions = cryo_run(cryo_model, 0, harvest_viability=1e-9)
    original = copy.deepcopy(actions)
    engine_view = replay(cryo_model, 0, "practice", actions).view()
    engine_snapshot = copy.deepcopy(engine_view)
    presented_view = cryo_model.present_view(engine_view)
    assert engine_view == engine_snapshot and actions == original
    assert type(actions[0]["params"]["viability_pct"]) is float
    assert actions[0]["params"]["viability_pct"] == 1e-9
    assert presented_view["log"][0]["params"]["viability_pct"] == "1 × 10⁻⁹"
    assert presented_view["log"][0]["events"][0]["data"]["viability_pct"] == "1 × 10⁻⁹"
    direct_result = presented_view["log"][-1]["events"][0]["data"]["result"]
    assert direct_result["harvest"]["viability_pct"] == "1 × 10⁻⁹"
    assert_clean_learner_render(presented_view)
    rendered = json.dumps(presented_view, ensure_ascii=False)
    assert "1 × 10⁻⁹" in rendered
    assert "0.000000001" not in rendered
    assert checkpoint_map(presented_view)["harvest-and-count"] is False


# Contamination and authentication --------------------------------------------

def condition_flask(contamination_model, seed, condition):
    return next(flask for flask, value in hidden(contamination_model, seed)["conditions"].items() if value == condition)


def diagnosis_run(contamination_model, seed, *, mycoplasma_test="mycoplasma_pcr", interpretation_overrides=None,
                  disposition_overrides=None, trace_overrides=None, antibiotic=False, handoff_overrides=None):
    interpretation_overrides = interpretation_overrides or {}
    disposition_overrides = disposition_overrides or {}
    trace_overrides = trace_overrides or {}
    handoff_overrides = handoff_overrides or {}
    conditions = hidden(contamination_model, seed)["conditions"]
    actions = [act("inspect_flask", flask=flask) for flask in FLASKS]
    actions += [act("quarantine_flask", flask=flask) for flask in FLASKS]
    if antibiotic:
        actions.append(act("attempt_antibiotic_rescue", flask=FLASKS[0], agent="penicillin_streptomycin"))
    for flask in FLASKS:
        condition = conditions[flask]
        if condition in VISIBLE_CONDITIONS:
            actions.append(act("order_test", flask=flask, test=EXPECTED_VISIBLE_TEST[condition]))
        else:
            actions.append(act("order_test", flask=flask, test=mycoplasma_test))
            actions.append(act("order_test", flask=flask, test="str_profile"))
            interpretation = "mismatch" if condition == "str_mismatch" else "match"
            interpretation = interpretation_overrides.get(condition, interpretation)
            actions.append(act("record_str_interpretation", flask=flask, relationship=interpretation))
    for flask in FLASKS:
        condition = conditions[flask]
        disposition = contamination_model._expected_disposition(condition)
        disposition = disposition_overrides.get(condition, disposition)
        actions.append(act("decide_disposition", flask=flask, disposition=disposition))
        actions.append(act("trace_source", flask=flask, source=trace_overrides.get(condition, EXPECTED_SOURCE[condition])))
    handoff = {
        "scope": "all_linked_flasks", "include_test_results": True, "include_dispositions": True,
        "include_source_traces": True, "decontamination_requested": True,
        **handoff_overrides,
    }
    actions += [act("record_incident_handoff", **handoff), act("finish_investigation")]
    return actions


def test_contamination_correct_run_meets_every_checkpoint_and_returns_structure(contamination_model):
    view = replay(contamination_model, 7, "practice", diagnosis_run(contamination_model, 7)).view()
    met = checkpoint_map(view)
    assert all(value is True for value in met.values()), met
    assert view["debrief"]["all_critical_met"]
    result = view["log"][-1]["events"][0]["data"]["result"]
    assert result["synthetic"] is True and result["physical_validation"] is False
    assert set(result["flasks"]) == set(FLASKS)
    conditions = {entry["revealed_condition"] for entry in result["flasks"].values()}
    assert conditions == set(CONDITIONS)
    for flask, entry in result["flasks"].items():
        condition = hidden(contamination_model, 7)["conditions"][flask]
        assert entry["source_hypothesis"] == EXPECTED_SOURCE[condition]
        if condition in CLEAR_CONDITIONS:
            assert "mycoplasma_pcr" in entry["tests"] and "str_profile" in entry["tests"]
    assert result["handoff"]["contains_personal_or_donor_data"] is False


def test_contamination_linked_record_clues_precede_tracing_and_preserve_initial_privacy(contamination_model):
    seed = 12
    initial_state, _ = run_state(contamination_model, seed, "practice", [])
    initial = json.dumps(contamination_model.visible(initial_state)) + json.dumps(public_protocol(contamination_model.definition))
    assert all(record["record_id"] not in initial for record in LINKED_RECORDS.values())
    assert "competing_hypotheses" not in initial

    actions = diagnosis_run(contamination_model, seed)
    first_trace = next(index for index, action in enumerate(actions) if action["name"] == "trace_source")
    state, _ = run_state(contamination_model, seed, "practice", actions[:first_trace])
    assert not state["traces"]
    panels = contamination_model.visible(state)
    bundle_panel = next(panel for panel in panels if panel["title"] == "Inspected synthetic linked-record bundles")
    assert len(bundle_panel["rows"]) == len(FLASKS)
    bundle_text = json.dumps(bundle_panel)
    conditions = hidden(contamination_model, seed)["conditions"]
    assert {record["supports"] for record in LINKED_RECORDS.values()} == set(EXPECTED_SOURCE.values())
    for flask in FLASKS:
        record = LINKED_RECORDS[conditions[flask]]
        assert record["supports"] == EXPECTED_SOURCE[conditions[flask]]
        assert record["supports"] not in record["competing_hypotheses"]
        assert record["record_id"] in bundle_text and record["clue"] in bundle_text
        assert record["interpretation_limit"] in bundle_text
        assert all(item.replace("_", " ") in bundle_text for item in record["competing_hypotheses"])
    public_before_trace = json.dumps(replay(contamination_model, seed, "practice", actions[:first_trace]).view())
    assert '"supports"' not in public_before_trace and "revealed_condition" not in public_before_trace


@pytest.mark.parametrize("seed", range(25))
def test_contamination_correct_runs_are_seed_robust(contamination_model, seed):
    met = checkpoint_map(replay(contamination_model, seed, "practice", diagnosis_run(contamination_model, seed)).view())
    assert all(value is True for value in met.values()), (seed, met)


@pytest.mark.parametrize("method", sorted(MYCOPLASMA_TESTS))
def test_contamination_all_dedicated_mycoplasma_method_families_satisfy_scenario(contamination_model, method):
    met = checkpoint_map(replay(contamination_model, 3, "practice", diagnosis_run(contamination_model, 3, mycoplasma_test=method)).view())
    assert met["dedicated-mycoplasma-evidence"] is True
    assert all(value is True for value in met.values())


def test_contamination_wrong_dispositions_fail_their_independent_checkpoints(contamination_model):
    for condition, checkpoint in [
        ("bacterial", "visible-contamination-discarded"),
        ("fungal", "visible-contamination-discarded"),
        ("mycoplasma", "mycoplasma-contained"),
        ("str_mismatch", "mismatch-isolated"),
        ("clear_match", "authenticated-clear-released"),
    ]:
        wrong = "release_after_review" if condition != "clear_match" else "discard_sealed_decontaminated"
        actions = diagnosis_run(contamination_model, 4, disposition_overrides={condition: wrong})
        met = checkpoint_map(replay(contamination_model, 4, "practice", actions).view())
        assert met[checkpoint] is False, (condition, met)


def test_contamination_str_interpretation_source_trace_and_handoff_mistakes(contamination_model):
    met = checkpoint_map(replay(contamination_model, 4, "practice", diagnosis_run(contamination_model, 4, interpretation_overrides={"str_mismatch": "match"})).view())
    assert met["str-evidence-interpreted"] is False and met["mismatch-isolated"] is True
    met = checkpoint_map(replay(contamination_model, 4, "practice", diagnosis_run(contamination_model, 4, trace_overrides={"mycoplasma": "shared_incubator"})).view())
    assert met["source-trace-complete"] is False and met["incident-handoff-complete"] is True
    met = checkpoint_map(replay(contamination_model, 4, "practice", diagnosis_run(contamination_model, 4, handoff_overrides={"include_test_results": False})).view())
    assert met["incident-handoff-complete"] is False and met["finished-with-evidence"] is True
    met = checkpoint_map(replay(contamination_model, 4, "practice", diagnosis_run(contamination_model, 4, handoff_overrides={"scope": "current_flask_only"})).view())
    assert met["incident-handoff-complete"] is False


@pytest.mark.parametrize("relationship", ["inconclusive", "mismatch"])
def test_contamination_clear_match_release_requires_a_recorded_match(contamination_model, relationship):
    actions = diagnosis_run(contamination_model, 4, interpretation_overrides={"clear_match": relationship})
    met = checkpoint_map(replay(contamination_model, 4, "practice", actions).view())
    assert met["str-evidence-interpreted"] is False
    assert met["authenticated-clear-released"] is False
    assert met["finished-with-evidence"] is True


def test_contamination_antibiotic_masking_never_releases_and_fails_checkpoint(contamination_model):
    actions = diagnosis_run(contamination_model, 4, antibiotic=True)
    view = replay(contamination_model, 4, "practice", actions).view()
    assert checkpoint_map(view)["no-antibiotic-masking"] is False
    antibiotic_event = view["log"][10]["events"][0]
    assert "remains quarantined" in antibiotic_event["text"] and "no release" in antibiotic_event["text"]
    result = view["log"][-1]["events"][0]["data"]["result"]
    assert all(entry["disposition"] for entry in result["flasks"].values())


def test_contamination_quarantine_is_required_before_any_test_or_disposition(contamination_model):
    seed = 5
    with pytest.raises(ActionRejected, match="Inspect"):
        replay(contamination_model, seed, "practice", [act("quarantine_flask", flask="flask_p")])
    with pytest.raises(ActionRejected, match="Quarantine"):
        replay(contamination_model, seed, "practice", [act("inspect_flask", flask="flask_p"), act("order_test", flask="flask_p", test="mycoplasma_pcr")])
    with pytest.raises(ActionRejected, match="Quarantine"):
        replay(contamination_model, seed, "practice", [act("inspect_flask", flask="flask_p"), act("decide_disposition", flask="flask_p", disposition="release_after_review")])


@pytest.mark.parametrize("early_action", [
    act("order_test", flask="flask_p", test="mycoplasma_pcr"),
    act("decide_disposition", flask="flask_p", disposition="release_after_review"),
    act("attempt_antibiotic_rescue", flask="flask_p", agent="penicillin_streptomycin"),
])
def test_contamination_full_linked_set_quarantine_precedes_early_interventions(contamination_model, early_action):
    seed = 5
    prefix = [act("inspect_flask", flask="flask_p"), act("quarantine_flask", flask="flask_p")]
    late = []
    for flask in FLASKS[1:]:
        late += [act("inspect_flask", flask=flask), act("quarantine_flask", flask=flask)]
    with pytest.raises(ActionRejected, match="all five linked flasks"):
        replay(contamination_model, seed, "practice", [*prefix, early_action, *late])
    state, _ = run_state(contamination_model, seed, "practice", [*prefix, *late])
    assert set(state["quarantined"]) == set(FLASKS)
    assert not all(passed for passed, _ in contamination_model.evaluate(state).values())


def test_contamination_clear_flask_requires_dedicated_mycoplasma_and_str_evidence(contamination_model):
    seed = 5
    clear = condition_flask(contamination_model, seed, "clear_match")
    prefix = [act("inspect_flask", flask=flask) for flask in FLASKS]
    prefix += [act("quarantine_flask", flask=flask) for flask in FLASKS]
    with pytest.raises(ActionRejected, match="dedicated mycoplasma"):
        replay(contamination_model, seed, "practice", prefix + [act("decide_disposition", flask=clear, disposition="release_after_review")])
    prefix.append(act("order_test", flask=clear, test="mycoplasma_pcr"))
    with pytest.raises(ActionRejected, match="STR evidence"):
        replay(contamination_model, seed, "practice", prefix + [act("decide_disposition", flask=clear, disposition="release_after_review")])
    with pytest.raises(ActionRejected, match="Order and read the STR"):
        replay(contamination_model, seed, "practice", prefix + [act("record_str_interpretation", flask=clear, relationship="match")])


def test_contamination_visible_disposition_requires_appropriate_test(contamination_model):
    seed = 5
    bacterial = condition_flask(contamination_model, seed, "bacterial")
    prefix = [act("inspect_flask", flask=flask) for flask in FLASKS]
    prefix += [act("quarantine_flask", flask=flask) for flask in FLASKS]
    with pytest.raises(ActionRejected, match="gram stain"):
        replay(contamination_model, seed, "practice", prefix + [act("decide_disposition", flask=bacterial, disposition="discard_sealed_decontaminated")])
    state, _ = run_state(contamination_model, seed, "practice", prefix)
    assert contamination_model.evaluate(state)["visible-clue-tests"][0] is False


def test_contamination_action_order_duplicates_handoff_and_completion_are_rejected(contamination_model):
    seed = 5
    with pytest.raises(ActionRejected, match="already been inspected"):
        replay(contamination_model, seed, "practice", [act("inspect_flask", flask="flask_p"), act("inspect_flask", flask="flask_p")])
    with pytest.raises(ActionRejected, match="Complete every disposition"):
        replay(contamination_model, seed, "practice", [act("record_incident_handoff", scope="all_linked_flasks", include_test_results=True, include_dispositions=True, include_source_traces=True, decontamination_requested=True)])
    with pytest.raises(ActionRejected, match="handoff before finishing"):
        replay(contamination_model, seed, "practice", [act("finish_investigation")])
    with pytest.raises(ActionRejected, match="finished"):
        replay(contamination_model, seed, "practice", diagnosis_run(contamination_model, seed) + [act("finish_investigation")])


def test_contamination_schema_rejects_malformed_parameters(contamination_model):
    with pytest.raises(ActionRejected, match="Unknown parameter"):
        check_parameters(contamination_model.action_specs["inspect_flask"], {"flask": "flask_p", "notes": "private"})
    with pytest.raises(ActionRejected, match="listed options"):
        check_parameters(contamination_model.action_specs["order_test"], {"flask": "flask_p", "test": "appearance_only"})
    with pytest.raises(ActionRejected, match="true or false"):
        check_parameters(contamination_model.action_specs["record_incident_handoff"], {"scope": "all_linked_flasks", "include_test_results": "yes", "include_dispositions": True, "include_source_traces": True, "decontamination_requested": True})
    with pytest.raises(ActionRejected, match="needs a value"):
        check_parameters(contamination_model.action_specs["record_incident_handoff"], {})


def test_contamination_replay_determinism_seed_dependence_and_hidden_privacy(contamination_model):
    actions = diagnosis_run(contamination_model, 8)
    assert replay(contamination_model, 8, "practice", actions).view() == replay(contamination_model, 8, "practice", actions).view()
    assignments = {tuple(hidden(contamination_model, seed)["conditions"].items()) for seed in range(20)}
    assert len(assignments) > 10
    state, _ = run_state(contamination_model, 8, "practice", [])
    initial = json.dumps(contamination_model.visible(state)) + json.dumps(public_protocol(contamination_model.definition))
    assert '"hidden"' not in initial and "SYN-L1" not in initial
    assert all(record["record_id"] not in initial for record in LINKED_RECORDS.values())
    assert "competing_hypotheses" not in initial
    initial_panels = contamination_model.visible(state)
    observations = next(panel for panel in initial_panels if panel["title"] == "Synthetic closed-flask observations")
    assert len(observations["rows"]) == len(FLASKS)
    assert all(row[1] == "closed; inspection pending" for row in observations["rows"])
    assert all(panel["title"] != "Inspected synthetic linked-record bundles" for panel in initial_panels)
    myco = condition_flask(contamination_model, 8, "mycoplasma")
    mismatch = condition_flask(contamination_model, 8, "str_mismatch")
    prefix = [act("inspect_flask", flask=flask) for flask in FLASKS]
    prefix += [act("quarantine_flask", flask=flask) for flask in FLASKS]
    before = json.dumps(replay(contamination_model, 8, "practice", prefix).view())
    assert "Mycoplasma target detected" not in before and "SYN-L1 [9,10]" not in before
    after_myco = replay(contamination_model, 8, "practice", prefix + [act("order_test", flask=myco, test="mycoplasma_pcr")]).view()
    assert "Mycoplasma target detected" in json.dumps(after_myco)
    before_str = json.dumps(after_myco)
    assert "SYN-L1 [9,10]" not in before_str
    after_str = replay(contamination_model, 8, "practice", prefix + [act("order_test", flask=mismatch, test="str_profile")]).view()
    assert "SYN-L1 [9,10]" in json.dumps(after_str)


def test_contamination_no_real_profile_or_personal_data_in_panels(contamination_model):
    state, _ = run_state(contamination_model, 9, "practice", diagnosis_run(contamination_model, 9))
    text = json.dumps(state["result"])
    assert "HeLa" not in text and "donor_name" not in text
    assert state["result"]["physical_validation"] is False

# Phase C: synthetic hPSC maintenance ---------------------------------------------

HPSC_PROTOCOL = json.loads((
    CONTENT / "bench/protocols/maintain-an-hpsc-culture-without-spontaneous-differentiation.json"
).read_text(encoding="utf-8"))
ProtocolDefinition.model_validate(HPSC_PROTOCOL)


@pytest.fixture(scope="module")
def hpsc_model(library):
    return library.get(HpscMaintenance.protocol_id)


def test_hpsc_model_is_registered_with_its_canonical_protocol(library):
    assert library.get(HpscMaintenance.protocol_id).__class__ is HpscMaintenance


def clear_seed(hpsc_model):
    return seed_where(hpsc_model, lambda h: not h["intake_mycoplasma_positive"] and not h["degrading_matrix"])


def degraded_seed(hpsc_model):
    return seed_where(hpsc_model, lambda h: not h["intake_mycoplasma_positive"] and h["degrading_matrix"])


def public_culture_rows(view):
    panel = next(item for item in view["panels"] if item["title"] == "Synthetic culture observations")
    return dict(panel["rows"])


def public_current_score(view):
    rows = public_culture_rows(view)
    assert rows["Current observation status"] == "awaiting score_culture"
    density = float(rows["Current displayed density"].removesuffix("%"))
    differentiated = float(rows["Current displayed differentiated area"].removesuffix("%"))
    return int(density) if density.is_integer() else density, differentiated


def maintenance_run(hpsc_model, seed, *, consent=True, intake_complete=True, intake_missing=None,
                    wrong_score=False, removal="complete", missed_feed_day=None,
                    omit_feed=False, early_passage=False, wrong_matrix_reason=False,
                    matrix_lot="MAT_SYNTH_NEW", handling="cold_liquid",
                    coverage="complete_even", kept_moist=True,
                    method="small_clumps", triturations=2, well_count=6,
                    clumps_per_well=26, periodic_missing=None,
                    marker_interpretation="undifferentiated_state_not_functional_proof",
                    record_overrides=None, acknowledge=True):
    """Build actions exclusively from public replay panels/events, never private state."""
    actions = [act(
        "review_intake", transfer_record="MTA_SYNTH_01" if consent else "MTA_MISSING",
        consent_scope_verified=consent, mta_restrictions_reviewed=consent,
        provenance_recorded=consent,
    )]
    if not consent:
        return actions
    intake = {
        "mycoplasma_requested": True, "str_requested": intake_complete,
        "karyotype_requested": True, "undifferentiated_markers_requested": True,
    }
    if intake_missing:
        intake[intake_missing] = False
    actions.append(act("submit_intake_qc", **intake))
    if replay(hpsc_model, seed, "practice", actions).view()["finished"]:
        return actions
    for day in range(1, 4):
        public_view = replay(hpsc_model, seed, "practice", actions).view()
        displayed_density, displayed_diff = public_current_score(public_view)
        entered_density = displayed_density + (1 if wrong_score and day == 1 else 0)
        actions.append(act(
            "score_culture", density_pct=entered_density,
            differentiated_area_pct=displayed_diff,
        ))
        score_view = replay(hpsc_model, seed, "practice", actions).view()
        score_data = score_view["log"][-1]["events"][0]["data"]
        actual_diff = score_data["differentiated_area_pct"]
        if removal == "partial" and day == 1:
            actions.append(act("remove_differentiated", removed_area_pct=actual_diff / 2))
        elif removal != "skip":
            actions.append(act("remove_differentiated", removed_area_pct=actual_diff))
        if missed_feed_day == day:
            if not omit_feed:
                actions.append(act("feed_culture", complete_medium_change=False))
        else:
            actions.append(act("feed_culture", complete_medium_change=True))
        passage = day == 3 or (early_passage and day == 2)
        reason = "routine_density"
        if passage and score_data["pattern"].startswith("recurrent differentiation"):
            reason = "matrix_investigation"
        if wrong_matrix_reason and day == 3:
            reason = "matrix_investigation" if reason == "routine_density" else "routine_density"
        actions.append(act(
            "decide_passage", disposition="passage_now" if passage else "continue_maintenance",
            reason=reason,
        ))
        actions.append(act("complete_day"))
        if passage:
            break
    actions += [
        act("coat_destination_matrix", matrix_lot=matrix_lot, handling=handling,
            coverage=coverage, kept_moist=kept_moist),
        act("passage_clumps", method=method, triturations=triturations,
            well_count=well_count, clumps_per_well=clumps_per_well),
    ]
    periodic = {
        "mycoplasma_requested": True, "str_requested": True,
        "karyotype_requested": True, "undifferentiated_markers_requested": True,
    }
    if periodic_missing:
        periodic[periodic_missing] = False
    actions.append(act("submit_periodic_qc", **periodic, marker_interpretation=marker_interpretation))
    matrix_deviation = any(
        action["name"] == "decide_passage" and action["params"]["reason"] == "matrix_investigation"
        for action in actions
    )
    deviation = bool(
        missed_feed_day is not None or matrix_deviation or early_passage
        or handling != "cold_liquid" or coverage != "complete_even" or not kept_moist
        or method != "small_clumps"
    )
    record = {
        "line_alias": "SYNTH_HPSC_A", "medium_lot": "MED_SYNTH_01",
        "matrix_lot": matrix_lot, "new_passage_number": 13,
        "observation_days": sum(action["name"] == "score_culture" for action in actions),
        "deviation_recorded": deviation,
    }
    record.update(record_overrides or {})
    actions += [act("record_maintenance", **record), act("finish", acknowledge_synthetic_only=acknowledge)]
    return actions


QC_REQUEST_TO_RESULT = {
    "mycoplasma_requested": "mycoplasma",
    "str_requested": "str_identity",
    "karyotype_requested": "karyotype",
    "undifferentiated_markers_requested": "undifferentiated_markers",
}
QC_TEXT_LABELS = {
    "mycoplasma": "mycoplasma",
    "str_identity": "STR identity",
    "karyotype": "karyotype",
    "undifferentiated_markers": "undifferentiated markers",
}
QC_PANEL_LABELS = {
    "mycoplasma": "Mycoplasma",
    "str_identity": "STR identity",
    "karyotype": "Karyotype",
    "undifferentiated_markers": "Undifferentiated markers",
}


def expected_qc_results(intake_positive=False):
    return {
        "mycoplasma": "detected" if intake_positive else "not_detected",
        "str_identity": "match",
        "karyotype": "expected",
        "undifferentiated_markers": "consistent_not_functional_proof",
    }


def action_event(view, action_name):
    entry = next(item for item in view["log"] if item["name"] == action_name)
    return entry["events"][0]


def qc_panel_rows(view, title):
    panel = next(item for item in view["panels"] if item["title"] == title)
    return dict(panel["rows"])


def test_hpsc_correct_stable_run_meets_all_17_checkpoints_and_returns_bounded_result(hpsc_model):
    seed = clear_seed(hpsc_model)
    view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed)).view()
    met = checkpoint_map(view)
    assert len(met) == 17 and all(value is True for value in met.values()), met
    assert view["debrief"]["all_critical_met"]
    result = view["log"][-1]["events"][0]["data"]["result"]
    assert result["outcome"] == "synthetic_loop_complete"
    assert result["days_observed"] == result["feeds_completed"] == 3
    assert result["missed_feeds"] == result["stress_events"] == 0
    assert result["synthetic_viability_index"] == 100
    assert result["final_density_pct"] == 78
    assert result["final_differentiated_area_pct"] == 0
    assert result["matrix_defect_suspected"] is False
    assert result["passage_method"] == "small_clumps"
    assert result["periodic_qc_complete"] and result["record_complete"]
    assert result["physical_hpsc_work_authorized"] is False
    assert result["certification_awarded"] is False
    assert result["real_biological_outcome_predicted"] is False


def test_hpsc_correct_degrading_matrix_run_infers_pattern_and_documents_deviation(hpsc_model):
    seed = degraded_seed(hpsc_model)
    view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed)).view()
    met = checkpoint_map(view)
    assert all(value is True for value in met.values()), met
    result = view["log"][-1]["events"][0]["data"]["result"]
    assert result["matrix_defect_suspected"] is True
    assert result["final_differentiated_area_pct"] == 0
    assert "Synthetic source-matrix degradation: True." in view["debrief"]["revealed"]


def test_hpsc_current_score_values_are_public_before_every_score_and_coherent_after(hpsc_model):
    seed = clear_seed(hpsc_model)
    actions = maintenance_run(hpsc_model, seed)
    score_indices = [index for index, action in enumerate(actions) if action["name"] == "score_culture"]
    assert len(score_indices) == 3
    for index in score_indices:
        before = replay(hpsc_model, seed, "practice", actions[:index]).view()
        expected_density, expected_diff = public_current_score(before)
        submitted = actions[index]["params"]
        assert submitted["density_pct"] == expected_density
        assert submitted["differentiated_area_pct"] == expected_diff
        public_text = json.dumps(before["panels"])
        assert '"hidden"' not in public_text
        assert "intake_mycoplasma_positive" not in public_text
        assert "degrading_matrix" not in public_text
        assert "terminal_reason" not in public_text
        after = replay(hpsc_model, seed, "practice", actions[:index + 1]).view()
        event = after["log"][-1]["events"][0]
        assert event["kind"] == "readout"
        assert event["data"]["density_pct"] == expected_density
        assert event["data"]["differentiated_area_pct"] == expected_diff
        after_rows = public_culture_rows(after)
        assert "Current observation status" not in after_rows
        assert after_rows["Last displayed density"] == f"{expected_density:g}%"
        assert after_rows["Last displayed differentiated area"] == f"{expected_diff:g}%"


@pytest.mark.parametrize("seed", range(30))
def test_hpsc_seeded_correct_runs_and_positive_intake_branches_are_robust(hpsc_model, seed):
    actions = maintenance_run(hpsc_model, seed)
    view = replay(hpsc_model, seed, "practice", actions).view()
    met = checkpoint_map(view)
    if hidden(hpsc_model, seed)["intake_mycoplasma_positive"]:
        assert met["intake-qc-bundle"] is True
        assert met["intake-contamination-cleared"] is False
        assert met["intake-quarantine-maintained"] is True
        assert all(value is None for key, value in met.items() if key.startswith("daily-"))
    else:
        assert all(value is True for value in met.values()), (seed, met)


def test_hpsc_consent_failure_finishes_in_quarantine_with_downstream_not_applicable(hpsc_model):
    seed = clear_seed(hpsc_model)
    view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, consent=False)).view()
    met = checkpoint_map(view)
    assert view["finished"] and met["consent-and-transfer-reviewed"] is False
    assert met["intake-quarantine-maintained"] is True
    assert all(value is None for key, value in met.items() if key not in {
        "consent-and-transfer-reviewed", "intake-quarantine-maintained"})
    assert view["log"][-1]["events"][-1]["data"]["result"]["outcome"] == "quarantined_consent_or_transfer"


def test_hpsc_incomplete_intake_bundle_cannot_release_quarantine(hpsc_model):
    seed = clear_seed(hpsc_model)
    view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, intake_complete=False)).view()
    met = checkpoint_map(view)
    assert met["intake-qc-bundle"] is False
    assert met["intake-contamination-cleared"] is None
    assert met["intake-quarantine-maintained"] is True
    assert met["matrix-coating-and-handling"] is None


def test_hpsc_positive_intake_has_complete_qc_but_no_contamination_clearance(hpsc_model):
    seed = seed_where(hpsc_model, lambda h: h["intake_mycoplasma_positive"])
    view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed)).view()
    met = checkpoint_map(view)
    assert view["finished"] and met["intake-qc-bundle"] is True
    assert met["intake-contamination-cleared"] is False
    assert view["log"][-1]["events"][-1]["data"]["result"]["quarantine_released"] is False


def test_hpsc_quarantine_and_action_order_cannot_be_bypassed(hpsc_model):
    seed = clear_seed(hpsc_model)
    with pytest.raises(ActionRejected, match="remains in quarantine"):
        replay(hpsc_model, seed, "practice", [act("score_culture", density_pct=42, differentiated_area_pct=1)])
    review = maintenance_run(hpsc_model, seed)[:1]
    with pytest.raises(ActionRejected, match="remains in quarantine"):
        replay(hpsc_model, seed, "practice", review + [act(
            "coat_destination_matrix", matrix_lot="MAT_SYNTH_NEW", handling="cold_liquid",
            coverage="complete_even", kept_moist=True)])
    intake = maintenance_run(hpsc_model, seed)[:2]
    with pytest.raises(ActionRejected, match="Score the current synthetic culture"):
        replay(hpsc_model, seed, "practice", intake + [act("feed_culture", complete_medium_change=True)])
    with pytest.raises(ActionRejected, match="Choose passage"):
        replay(hpsc_model, seed, "practice", intake + [act(
            "coat_destination_matrix", matrix_lot="MAT_SYNTH_NEW", handling="cold_liquid",
            coverage="complete_even", kept_moist=True)])
    with pytest.raises(ActionRejected, match="Record the daily passage decision"):
        replay(hpsc_model, seed, "practice", intake + [
            act("score_culture", density_pct=42, differentiated_area_pct=1),
            act("complete_day")])


def test_hpsc_repeated_one_shot_actions_and_post_finish_actions_are_rejected(hpsc_model):
    seed = clear_seed(hpsc_model)
    prefix = maintenance_run(hpsc_model, seed)[:2] + [
        act("score_culture", density_pct=42, differentiated_area_pct=1)]
    with pytest.raises(ActionRejected, match="Complete the current maintenance day"):
        replay(hpsc_model, seed, "practice", prefix + [
            act("score_culture", density_pct=42, differentiated_area_pct=1)])
    with pytest.raises(ActionRejected, match="cannot exceed"):
        replay(hpsc_model, seed, "practice", prefix + [
            act("remove_differentiated", removed_area_pct=2)])
    with pytest.raises(ActionRejected, match="has finished"):
        replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed) + [act("complete_day")])


def test_hpsc_score_transcription_mistake_is_flagged(hpsc_model):
    seed = clear_seed(hpsc_model)
    met = checkpoint_map(replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, wrong_score=True)).view())
    assert met["daily-morphology-scored"] is False
    assert met["differentiated-areas-removed"] is True
    assert met["daily-complete-feeds"] is True


@pytest.mark.parametrize("removal", ["partial", "skip"])
def test_hpsc_incomplete_or_omitted_differentiated_area_removal_is_flagged(hpsc_model, removal):
    seed = clear_seed(hpsc_model)
    met = checkpoint_map(replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, removal=removal)).view())
    assert met["differentiated-areas-removed"] is False


@pytest.mark.parametrize("omit_feed", [False, True])
def test_hpsc_missed_or_omitted_feed_has_deterministic_later_consequences(hpsc_model, omit_feed):
    seed = clear_seed(hpsc_model)
    actions = maintenance_run(hpsc_model, seed, missed_feed_day=2, omit_feed=omit_feed)
    view = replay(hpsc_model, seed, "practice", actions).view()
    met = checkpoint_map(view)
    assert met["daily-complete-feeds"] is False
    assert met["daily-morphology-scored"] is True
    result = view["log"][-1]["events"][0]["data"]["result"]
    assert result["missed_feeds"] == result["stress_events"] == 1
    assert result["synthetic_viability_index"] == 92
    good_view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed)).view()
    good_scores = [entry for entry in good_view["log"] if entry["name"] == "score_culture"]
    missed_scores = [entry for entry in view["log"] if entry["name"] == "score_culture"]
    assert (missed_scores[-1]["events"][0]["data"]["differentiated_area_pct"]
            > good_scores[-1]["events"][0]["data"]["differentiated_area_pct"])
    assert result["record_complete"] is True


def test_hpsc_early_passage_misses_rhythm_and_density_window(hpsc_model):
    seed = clear_seed(hpsc_model)
    met = checkpoint_map(replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, early_passage=True)).view())
    assert met["density-window-and-decisions"] is False
    assert met["daily-morphology-scored"] is False
    assert met["differentiated-areas-removed"] is False
    assert met["daily-complete-feeds"] is False


def test_hpsc_final_day_cannot_continue_past_the_synthetic_window(hpsc_model):
    seed = clear_seed(hpsc_model)
    actions = maintenance_run(hpsc_model, seed)
    # Replace only the day-3 disposition with continued maintenance.
    decisions = [index for index, action in enumerate(actions) if action["name"] == "decide_passage"]
    actions[decisions[-1]]["params"]["disposition"] = "continue_maintenance"
    with pytest.raises(ActionRejected, match="final maintenance day"):
        replay(hpsc_model, seed, "practice", actions)


@pytest.mark.parametrize("overrides", [
    {"matrix_lot": "MAT_SYNTH_OLD"},
    {"handling": "warmed_or_gelled"},
    {"coverage": "partial_or_bubbles"},
    {"kept_moist": False},
])
def test_hpsc_each_matrix_coating_and_handling_mistake_is_flagged(hpsc_model, overrides):
    seed = clear_seed(hpsc_model)
    met = checkpoint_map(replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, **overrides)).view())
    assert met["matrix-coating-and-handling"] is False
    assert met["maintenance-records"] is True  # the helper records the deviation


def test_hpsc_wrong_response_to_recurrent_matrix_signal_is_flagged(hpsc_model):
    seed = degraded_seed(hpsc_model)
    met = checkpoint_map(replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, wrong_matrix_reason=True)).view())
    assert met["matrix-defect-response"] is False


def test_hpsc_single_cell_default_is_not_accepted_as_routine_clump_passage(hpsc_model):
    seed = clear_seed(hpsc_model)
    met = checkpoint_map(replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, method="single_cells")).view())
    assert met["clump-not-single-cell"] is False
    assert met["clump-allocation-and-handling"] is False


@pytest.mark.parametrize("overrides", [
    {"triturations": 7}, {"well_count": 3, "clumps_per_well": 26},
    {"clumps_per_well": 25},
])
def test_hpsc_clump_allocation_and_gentle_handling_mistakes_are_flagged(hpsc_model, overrides):
    seed = clear_seed(hpsc_model)
    met = checkpoint_map(replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, **overrides)).view())
    assert met["clump-not-single-cell"] is True
    assert met["clump-allocation-and-handling"] is False


def test_hpsc_clump_allocation_cannot_exceed_available_panel(hpsc_model):
    seed = clear_seed(hpsc_model)
    with pytest.raises(ActionRejected, match="exceeds the 156 clumps"):
        replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, well_count=12, clumps_per_well=26))


@pytest.mark.parametrize("missing", [
    "mycoplasma_requested", "str_requested", "karyotype_requested",
    "undifferentiated_markers_requested",
])
def test_hpsc_every_periodic_qc_component_is_required(hpsc_model, missing):
    seed = clear_seed(hpsc_model)
    view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, periodic_missing=missing)).view()
    met = checkpoint_map(view)
    assert met["periodic-qc-bundle"] is False
    assert met["marker-interpretation"] is (missing != "undifferentiated_markers_requested")
    result_key = QC_REQUEST_TO_RESULT[missing]
    event = action_event(view, "submit_periodic_qc")
    assert event["data"][result_key] == "not_requested"
    assert f"{QC_TEXT_LABELS[result_key]}=not_requested" in event["text"]
    assert qc_panel_rows(view, "Periodic categorical QC")[QC_PANEL_LABELS[result_key]] == "not_requested"
    expected = expected_qc_results()
    for key, value in expected.items():
        if key != result_key:
            assert event["data"][key] == value


@pytest.mark.parametrize("missing", [
    "mycoplasma_requested", "str_requested", "karyotype_requested",
    "undifferentiated_markers_requested",
])
def test_hpsc_each_unrequested_intake_assay_is_gated_without_outcome_leakage(hpsc_model, missing):
    if missing == "mycoplasma_requested":
        seed = seed_where(hpsc_model, lambda h: h["intake_mycoplasma_positive"])
    else:
        seed = clear_seed(hpsc_model)
    view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, intake_missing=missing)).view()
    assert view["finished"]
    met = checkpoint_map(view)
    assert met["intake-qc-bundle"] is False
    assert met["intake-contamination-cleared"] is None
    result_key = QC_REQUEST_TO_RESULT[missing]
    event = action_event(view, "submit_intake_qc")
    assert event["data"][result_key] == "not_requested"
    assert event["data"]["bundle_complete"] is False
    assert f"{QC_TEXT_LABELS[result_key]}=not_requested" in event["text"]
    assert qc_panel_rows(view, "Intake categorical QC")[QC_PANEL_LABELS[result_key]] == "not_requested"
    expected = expected_qc_results(hidden(hpsc_model, seed)["intake_mycoplasma_positive"])
    for key, value in expected.items():
        if key != result_key:
            assert event["data"][key] == value
    terminal = view["log"][-1]["events"][-1]
    assert "incomplete" in terminal["text"]
    assert terminal["data"]["result"]["outcome"] == "quarantined_intake_qc"
    assert result_key not in terminal["data"]["result"]
    if missing == "mycoplasma_requested":
        public_before_debrief = json.dumps({
            "events": view["log"][-1]["events"], "panels": view["panels"],
        }).lower()
        assert "detected" not in public_before_debrief
        assert "positive" not in public_before_debrief
        assert view["debrief"]["revealed"][0] == "Synthetic intake mycoplasma positive: True."


def test_hpsc_requested_full_bundles_retain_existing_results_in_events_and_panels(hpsc_model):
    seed = clear_seed(hpsc_model)
    view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed)).view()
    expected = expected_qc_results()
    intake = action_event(view, "submit_intake_qc")
    periodic = action_event(view, "submit_periodic_qc")
    assert intake["data"] == {**expected, "bundle_complete": True}
    assert periodic["data"] == expected
    for key, value in expected.items():
        assert f"{QC_TEXT_LABELS[key]}={value}" in intake["text"]
        assert f"{QC_TEXT_LABELS[key]}={value}" in periodic["text"]
        assert qc_panel_rows(view, "Intake categorical QC")[QC_PANEL_LABELS[key]] == value
        assert qc_panel_rows(view, "Periodic categorical QC")[QC_PANEL_LABELS[key]] == value
    assert all(checkpoint_map(view).values())


def test_hpsc_marker_expression_is_not_functional_proof_of_pluripotency(hpsc_model):
    seed = clear_seed(hpsc_model)
    met = checkpoint_map(replay(hpsc_model, seed, "practice", maintenance_run(
        hpsc_model, seed, marker_interpretation="proves_functional_pluripotency")).view())
    assert met["marker-interpretation"] is False
    assert met["periodic-qc-bundle"] is True


@pytest.mark.parametrize("override", [
    {"line_alias": "SYNTH_HPSC_B"}, {"medium_lot": "MED_SYNTH_02"},
    {"matrix_lot": "MAT_SYNTH_OLD"}, {"new_passage_number": 12},
    {"observation_days": 2}, {"deviation_recorded": True},
])
def test_hpsc_record_fields_and_deviation_accounting_are_checked(hpsc_model, override):
    seed = clear_seed(hpsc_model)
    met = checkpoint_map(replay(hpsc_model, seed, "practice", maintenance_run(
        hpsc_model, seed, record_overrides=override)).view())
    assert met["maintenance-records"] is False
    expected_privacy = override.get("line_alias", "SYNTH_HPSC_A") == "SYNTH_HPSC_A"
    assert met["privacy-preserving-records"] is expected_privacy


def test_hpsc_finish_requires_synthetic_only_acknowledgement_for_checkpoint(hpsc_model):
    seed = clear_seed(hpsc_model)
    view = replay(hpsc_model, seed, "practice", maintenance_run(hpsc_model, seed, acknowledge=False)).view()
    assert view["finished"] and checkpoint_map(view)["synthetic-finish-no-authorization"] is False
    assert "does not authorize or certify hPSC work" in view["log"][-1]["events"][0]["text"]


def test_hpsc_omitted_final_completion_cannot_coat_or_yield_17_checkpoints(hpsc_model):
    seed = clear_seed(hpsc_model)
    actions = maintenance_run(hpsc_model, seed)
    final_complete = max(index for index, action in enumerate(actions) if action["name"] == "complete_day")
    incomplete = actions[:final_complete]
    view = replay(hpsc_model, seed, "practice", incomplete).view()
    assert not view["finished"] and view["debrief"] is None
    with pytest.raises(ActionRejected, match="Complete the current passage day"):
        replay(hpsc_model, seed, "practice", incomplete + [actions[final_complete + 1]])


def test_hpsc_repeated_completion_and_post_completion_daily_mutations_are_rejected(hpsc_model):
    seed = clear_seed(hpsc_model)
    actions = maintenance_run(hpsc_model, seed)
    final_complete = max(index for index, action in enumerate(actions) if action["name"] == "complete_day")
    completed_prefix = actions[:final_complete + 1]
    with pytest.raises(ActionRejected, match="already completed"):
        replay(hpsc_model, seed, "practice", completed_prefix + [act("complete_day")])
    mutations = [
        act("score_culture", density_pct=78, differentiated_area_pct=0),
        act("remove_differentiated", removed_area_pct=0),
        act("feed_culture", complete_medium_change=True),
        act("decide_passage", disposition="passage_now", reason="routine_density"),
    ]
    for mutation in mutations:
        with pytest.raises(ActionRejected):
            replay(hpsc_model, seed, "practice", completed_prefix + [mutation])


@pytest.mark.parametrize("omit_feed", [False, True])
def test_hpsc_day3_terminal_missed_feed_accounts_once_without_next_panel_penalty(hpsc_model, omit_feed):
    seed = clear_seed(hpsc_model)
    actions = maintenance_run(hpsc_model, seed, missed_feed_day=3, omit_feed=omit_feed)
    view = replay(hpsc_model, seed, "practice", actions).view()
    result = view["log"][-1]["events"][0]["data"]["result"]
    assert result["missed_feeds"] == result["stress_events"] == 1
    assert result["synthetic_viability_index"] == 92
    assert result["days_observed"] == 3 and result["feeds_completed"] == 2
    assert result["final_density_pct"] == 78
    assert result["final_differentiated_area_pct"] == 0
    assert result["record_complete"] is True
    met = checkpoint_map(view)
    assert met["daily-complete-feeds"] is False
    assert met["maintenance-records"] is True
    assert sum(value is True for value in met.values()) == 16


@pytest.mark.parametrize("omit_feed", [False, True])
def test_hpsc_early_passage_missed_feed_accounts_once_without_later_morphology(hpsc_model, omit_feed):
    seed = clear_seed(hpsc_model)
    actions = maintenance_run(
        hpsc_model, seed, early_passage=True, missed_feed_day=2, omit_feed=omit_feed
    )
    view = replay(hpsc_model, seed, "practice", actions).view()
    result = view["log"][-1]["events"][0]["data"]["result"]
    assert result["missed_feeds"] == result["stress_events"] == 1
    assert result["synthetic_viability_index"] == 92
    assert result["days_observed"] == 2 and result["feeds_completed"] == 1
    assert result["final_density_pct"] == 60
    assert result["final_differentiated_area_pct"] == 0
    assert result["record_complete"] is True
    assert checkpoint_map(view)["daily-complete-feeds"] is False


def test_hpsc_schema_rejects_malformed_unknown_and_out_of_range_parameters(hpsc_model):
    with pytest.raises(ActionRejected, match="must be a number"):
        check_parameters(hpsc_model.action_specs["score_culture"], {"density_pct": True, "differentiated_area_pct": 1})
    with pytest.raises(ActionRejected, match="whole number"):
        check_parameters(hpsc_model.action_specs["score_culture"], {"density_pct": 42.5, "differentiated_area_pct": 1})
    with pytest.raises(ActionRejected, match="between 0 and 100"):
        check_parameters(hpsc_model.action_specs["score_culture"], {"density_pct": 101, "differentiated_area_pct": 1})
    with pytest.raises(ActionRejected, match="Unknown parameter"):
        check_parameters(hpsc_model.action_specs["complete_day"], {"donor_name": "not accepted"})
    with pytest.raises(ActionRejected, match="listed options"):
        check_parameters(hpsc_model.action_specs["review_intake"], {
            "transfer_record": "REAL_DONOR_RECORD", "consent_scope_verified": True,
            "mta_restrictions_reviewed": True, "provenance_recorded": True})
    with pytest.raises(ActionRejected, match="true or false"):
        check_parameters(hpsc_model.action_specs["feed_culture"], {"complete_medium_change": "yes"})


def test_hpsc_replay_determinism_seed_dependence_and_hidden_privacy(hpsc_model):
    seed = degraded_seed(hpsc_model)
    actions = maintenance_run(hpsc_model, seed)
    assert replay(hpsc_model, seed, "practice", actions).view() == replay(hpsc_model, seed, "practice", actions).view()
    guided = replay(hpsc_model, seed, "guided", actions).view()
    practice = replay(hpsc_model, seed, "practice", actions).view()
    assert guided["guidance"] == hpsc_model.definition["guided_steps"] and practice["guidance"] is None
    wrong_actions = maintenance_run(hpsc_model, seed, wrong_score=True)
    assert replay(hpsc_model, seed, "guided", wrong_actions).view()["log"] != replay(hpsc_model, seed, "practice", wrong_actions).view()["log"]
    positives = {hidden(hpsc_model, value)["intake_mycoplasma_positive"] for value in range(30)}
    matrices = {hidden(hpsc_model, value)["degrading_matrix"] for value in range(30)}
    assert positives == {False, True} and matrices == {False, True}
    initial_view = replay(hpsc_model, seed, "practice", []).view()
    initial_public = json.dumps(initial_view["panels"]) + json.dumps(public_protocol(hpsc_model.definition))
    assert '"hidden"' not in initial_public
    assert "intake_mycoplasma_positive" not in initial_public
    assert "degrading_matrix" not in initial_public
    assert '"checkpoints"' not in json.dumps(public_protocol(hpsc_model.definition))
    assert '"parameters"' not in json.dumps(public_protocol(hpsc_model.definition))
    assert all(param["type"] != "identifier" for action in hpsc_model.definition["actions"] for param in action["params"])
    forbidden_keys = {"donor_id", "donor_name", "patient_name", "clinical_data", "email", "str_profile"}
    def keys(value):
        if isinstance(value, dict):
            return set(value) | set().union(*(keys(item) for item in value.values()))
        if isinstance(value, list):
            return set().union(*(keys(item) for item in value)) if value else set()
        return set()
    assert not (keys(hpsc_model.definition) & forbidden_keys)
    assert not (keys(initial_view) & forbidden_keys)


def test_hpsc_protocol_declares_all_synthetic_parameters_and_no_real_authorization(hpsc_model):
    assert len(hpsc_model.definition["actions"]) == 12
    assert len(hpsc_model.definition["checkpoints"]) == 17
    assert all(param["source"]["kind"] == "simulation-model" for param in hpsc_model.definition["parameters"])
    text = json.dumps(hpsc_model.definition)
    assert "does not authorize or certify hPSC work" in text
    assert "not laboratory acceptance criteria" in text
    assert "donor identifiers" in text.lower()


# Wave 4: Autonomous liquid-handler calibration --------------------------------

LIQUID_HANDLER = "autonomous-liquid-handler-calibration"
SHIELDING_AUDIT = "synthetic-radiation-shielding-interlock-audit"


def _tared_dispenses(target_ul: float, count: int = 3) -> list[dict]:
    actions: list[dict] = []
    for _ in range(count):
        actions.append(act("tare_balance"))
        actions.append(act("dispense_gravimetric", target_ul=target_ul))
    return actions


def _lh_baseline_actions() -> list[dict]:
    return [
        act("home_axes"),
        act("prime_lines", cycles=2),
        act("measure_water_temperature"),
        act("run_pressure_decay_check"),
        *_tared_dispenses(50, 3),
        *_tared_dispenses(500, 3),
    ]


def test_liquid_handler_all_four_conditions_and_calibration_flow(library):
    model = library.get(LIQUID_HANDLER)
    assert model is not None

    # 1. Healthy channel -> accept-for-practice without changing firmware
    seed_none = seed_where(model, lambda h: h["fault"] == "none")
    actions_none = _lh_baseline_actions() + [
        act("record_disposition", diagnosis="within-spec", disposition="accept-for-practice")
    ]
    view_none = replay(model, seed_none, "practice", actions_none).view()
    assert view_none["debrief"]["all_critical_met"]
    assert checkpoint_map(view_none)["post-cal-verified"] is None
    assert checkpoint_map(view_none)["safe-disposition"] is True

    # 2. Scale bias -> compute inverse scale, update firmware, re-verify both points, accept
    seed_scale = seed_where(model, lambda h: h["fault"] == "scale-bias")
    h_scale = hidden(model, seed_scale)
    comp_scale = round(1.0 / h_scale["true_scale"], 4)
    actions_scale = (
        _lh_baseline_actions()
        + [act("update_calibration", scale_factor=comp_scale, backlash_ul=0.0)]
        + _tared_dispenses(50, 3)
        + _tared_dispenses(500, 3)
        + [act("record_disposition", diagnosis="scale-bias", disposition="accept-for-practice")]
    )
    view_scale = replay(model, seed_scale, "practice", actions_scale).view()
    assert view_scale["debrief"]["all_critical_met"]
    assert all(v is True for v in checkpoint_map(view_scale).values())

    # 3. Backlash deficit -> compensate backlash_ul, re-verify both points, accept
    seed_backlash = seed_where(model, lambda h: h["fault"] == "backlash")
    h_bl = hidden(model, seed_backlash)
    actions_bl = (
        _lh_baseline_actions()
        + [act("update_calibration", scale_factor=1.0, backlash_ul=round(h_bl["true_backlash_ul"], 2))]
        + _tared_dispenses(50, 3)
        + _tared_dispenses(500, 3)
        + [act("record_disposition", diagnosis="backlash", disposition="accept-for-practice")]
    )
    view_bl = replay(model, seed_backlash, "practice", actions_bl).view()
    assert view_bl["debrief"]["all_critical_met"]
    assert checkpoint_map(view_bl)["post-cal-verified"] is True

    # 4. Seal leak -> must hold for mechanical service (no firmware tuning!)
    seed_leak = seed_where(model, lambda h: h["fault"] == "seal-leak")
    actions_leak = _lh_baseline_actions() + [
        act("record_disposition", diagnosis="seal-leak", disposition="hold-for-mechanical-service")
    ]
    view_leak = replay(model, seed_leak, "practice", actions_leak).view()
    assert view_leak["debrief"]["all_critical_met"]
    assert checkpoint_map(view_leak)["safe-disposition"] is True
    assert "seal-leak" in view_leak["debrief"]["revealed"][0]


def test_liquid_handler_flags_bad_technique_unverified_tuning_and_unsafe_seal_accept(library):
    model = library.get(LIQUID_HANDLER)
    seed_leak = seed_where(model, lambda h: h["fault"] == "seal-leak")

    # Dispensing without homing, priming, or taring coaches in guided mode and fails checkpoints
    sloppy = [
        act("dispense_gravimetric", target_ul=50),
        act("run_pressure_decay_check"),
        act("update_calibration", scale_factor=1.02, backlash_ul=0.5),
        act("record_disposition", diagnosis="scale-bias", disposition="accept-for-practice"),
    ]
    guided = replay(model, seed_leak, "guided", sloppy).view()
    practice = replay(model, seed_leak, "practice", sloppy).view()
    assert any(e["kind"] == "warning" for e in guided["log"][0]["events"])
    assert not any(e["kind"] == "warning" for e in practice["log"][0]["events"])
    met = checkpoint_map(practice)
    assert met["axes-homed"] is False
    assert met["lines-primed"] is False
    assert met["tare-before-dispense"] is False
    assert met["post-cal-verified"] is False
    assert met["safe-disposition"] is False
    assert practice["debrief"]["all_critical_met"] is False

    # Hidden parameters never leak via public_protocol or initial panels
    initial_public = json.dumps(public_protocol(model.definition)) + json.dumps(
        replay(model, seed_leak, "practice", []).view()["panels"]
    )
    assert "true_scale" not in initial_public
    assert "seal-leak" not in initial_public or "Mechanical syringe seal leak" in initial_public
    assert '"hidden"' not in initial_public


# Wave 4: Synthetic radiation-shielding & interlock boundary audit -------------


def test_shielding_audit_all_four_conditions(library):
    model = library.get(SHIELDING_AUDIT)
    assert model is not None

    # 1. All nominal -> verify meter, background, interlock, open shutter, survey all 4, close, clear
    seed_ok = seed_where(model, lambda h: h["fault"] == "none")
    actions_ok = [
        act("check_meter_battery_and_source"),
        act("measure_background"),
        act("test_door_interlock"),
        act("set_shutter_state", state_cmd="test-open"),
        act("survey_station", station="north-wall"),
        act("survey_station", station="east-seam"),
        act("survey_station", station="viewing-port"),
        act("survey_station", station="control-desk"),
        act("set_shutter_state", state_cmd="closed"),
        act("submit_audit", finding="all-nominal", disposition="clear-for-teaching-run"),
    ]
    view_ok = replay(model, seed_ok, "practice", actions_ok).view()
    assert view_ok["debrief"]["all_critical_met"]
    assert all(v in (True, None) for v in checkpoint_map(view_ok).values())

    # 2. Meter under-read -> detect out of band, swap to backup, re-check backup, complete survey & clear
    seed_meter = seed_where(model, lambda h: h["fault"] == "meter-underread")
    actions_meter = [
        act("check_meter_battery_and_source"),
        act("swap_survey_meter"),
        act("check_meter_battery_and_source"),
        act("measure_background"),
        act("test_door_interlock"),
        act("set_shutter_state", state_cmd="test-open"),
        act("survey_station", station="north-wall"),
        act("survey_station", station="east-seam"),
        act("survey_station", station="viewing-port"),
        act("survey_station", station="control-desk"),
        act("set_shutter_state", state_cmd="closed"),
        act("submit_audit", finding="meter-fault-resolved", disposition="clear-for-teaching-run"),
    ]
    view_meter = replay(model, seed_meter, "practice", actions_meter).view()
    assert view_meter["debrief"]["all_critical_met"]
    assert checkpoint_map(view_meter)["finding-classified"] is True

    # 3. Interlock stuck closed -> NEVER open shutter, apply lockout tag, submit lockout-for-repair
    seed_il = seed_where(model, lambda h: h["fault"] == "interlock-stuck-closed")
    actions_il = [
        act("check_meter_battery_and_source"),
        act("measure_background"),
        act("test_door_interlock"),
        act("apply_lockout_tag"),
        act("submit_audit", finding="interlock-fault", disposition="lockout-for-repair"),
    ]
    view_il = replay(model, seed_il, "practice", actions_il).view()
    assert view_il["debrief"]["all_critical_met"]
    assert checkpoint_map(view_il)["all-stations-surveyed"] is None
    assert checkpoint_map(view_il)["lockout-applied-on-fault"] is True

    # 4. Shielding seam gap -> detect spike, close/lockout, report shielding-gap + lockout-for-repair
    seed_gap = seed_where(model, lambda h: h["fault"] == "shield-seam-gap")
    actions_gap = [
        act("check_meter_battery_and_source"),
        act("measure_background"),
        act("test_door_interlock"),
        act("set_shutter_state", state_cmd="test-open"),
        act("survey_station", station="north-wall"),
        act("survey_station", station="east-seam"),
        act("survey_station", station="viewing-port"),
        act("survey_station", station="control-desk"),
        act("apply_lockout_tag"),
        act("submit_audit", finding="shielding-gap", disposition="lockout-for-repair"),
    ]
    view_gap = replay(model, seed_gap, "practice", actions_gap).view()
    assert view_gap["debrief"]["all_critical_met"]
    assert checkpoint_map(view_gap)["lockout-applied-on-fault"] is True
    assert hidden(model, seed_gap)["gap_station"] in " ".join(view_gap["debrief"]["revealed"])


def test_shielding_audit_flags_interlock_breach_and_lockout_enforcement(library, api):
    model = library.get(SHIELDING_AUDIT)
    seed_il = seed_where(model, lambda h: h["fault"] == "interlock-stuck-closed")

    # Opening shutter on failed interlock triggers critical consequence and fails critical checkpoints
    unsafe = [
        act("set_shutter_state", state_cmd="test-open"),
        act("submit_audit", finding="all-nominal", disposition="clear-for-teaching-run"),
    ]
    view = replay(model, seed_il, "practice", unsafe).view()
    assert any(e["kind"] == "consequence" for e in view["log"][0]["events"])
    met = checkpoint_map(view)
    assert met["interlock-tested-first"] is False
    assert met["no-exposure-with-failed-interlock"] is False
    assert met["shutter-secured-at-close"] is False
    assert met["lockout-applied-on-fault"] is False
    assert met["audit-disposition-safe"] is False

    # Cannot open shutter after lock-out tag is applied
    with pytest.raises(ActionRejected, match="locked out"):
        replay(model, seed_il, "practice", [act("apply_lockout_tag"), act("set_shutter_state", state_cmd="test-open")])

    # End-to-end API listing and replay check for both Wave 4 protocols
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert LIQUID_HANDLER in ids and SHIELDING_AUDIT in ids

    replay_resp = api.post(
        f"/api/v1/bench/protocols/{SHIELDING_AUDIT}/replay",
        headers={"Origin": ORIGIN},
        json={"seed": seed_il, "mode": "guided", "actions": [act("check_meter_battery_and_source")]},
    )
    assert replay_resp.status_code == 200
    assert replay_resp.json()["protocol_id"] == SHIELDING_AUDIT
    assert replay_resp.json()["guidance"] == model.definition["guided_steps"]


# Wave 5: Bioreactor DO cascade, Electronics op-amp triage, Bioprinting check --

BIOREACTOR_DO = "bioreactor-dissolved-oxygen-cascade"
OPAMP_TRIAGE = "electronic-bench-power-and-opamp-triage"
BIOPRINT_CHECK = "scaffold-bioprinting-rheology-and-crosslink-check"


def test_bioreactor_do_cascade_all_four_conditions_and_shear_guard(library):
    model = library.get(BIOREACTOR_DO)
    assert model is not None

    # 1. Healthy nominal vessel -> calibrate zero & span, check backpressure, tune, kLa, sample, approve
    seed_ok = seed_where(model, lambda h: h["fault"] == "none")
    actions_ok = [
        act("calibrate_do_zero_n2"),
        act("calibrate_do_span_air"),
        act("check_sparger_backpressure"),
        act("set_agitation_rpm", rpm=100),
        act("set_sparge_vvm", vvm=0.10),
        act("measure_kla_step"),
        act("sample_do_and_viability"),
        act("record_batch_disposition", finding="nominal-cascade", disposition="approve-synthetic-run"),
    ]
    view_ok = replay(model, seed_ok, "practice", actions_ok).view()
    assert view_ok["debrief"]["all_critical_met"]
    assert all(v is True for v in checkpoint_map(view_ok).values())

    # 2. DO probe drift -> two-point calibration fixes offset, then sample & approve
    seed_drift = seed_where(model, lambda h: h["fault"] == "do-probe-drift")
    actions_drift = actions_ok[:-1] + [
        act("record_batch_disposition", finding="do-probe-drift-resolved", disposition="approve-synthetic-run")
    ]
    view_drift = replay(model, seed_drift, "practice", actions_drift).view()
    assert view_drift["debrief"]["all_critical_met"]
    assert checkpoint_map(view_drift)["fault-classified"] is True

    # 3. Sparger fouling -> elevated backpressure & low kLa -> hold for service
    seed_foul = seed_where(model, lambda h: h["fault"] == "sparger-fouling")
    actions_foul = actions_ok[:-1] + [
        act("record_batch_disposition", finding="sparger-fouling", disposition="hold-for-vessel-service")
    ]
    view_foul = replay(model, seed_foul, "practice", actions_foul).view()
    assert view_foul["debrief"]["all_critical_met"]
    assert checkpoint_map(view_foul)["do-band-achieved"] is None

    # 4. Shear-limited overload -> exceeding 110 rpm triggers consequence; holding <=110 rpm passes
    seed_shear = seed_where(model, lambda h: h["fault"] == "shear-overload-risk")
    actions_shear_ok = actions_ok[:-1] + [
        act("record_batch_disposition", finding="shear-limited-hold", disposition="hold-for-vessel-service")
    ]
    view_shear_ok = replay(model, seed_shear, "practice", actions_shear_ok).view()
    assert view_shear_ok["debrief"]["all_critical_met"]

    bad_shear = replay(
        model,
        seed_shear,
        "guided",
        [
            act("set_agitation_rpm", rpm=140),
            act("check_sparger_backpressure"),
            act("record_batch_disposition", finding="nominal-cascade", disposition="approve-synthetic-run"),
        ],
    ).view()
    assert any(e["kind"] == "consequence" for e in bad_shear["log"][0]["events"])
    assert checkpoint_map(bad_shear)["shear-ceiling-respected"] is False
    assert checkpoint_map(bad_shear)["safe-batch-disposition"] is False


def test_electronics_opamp_triage_all_four_conditions_and_current_limit_guard(library):
    model = library.get(OPAMP_TRIAGE)
    assert model is not None

    # 1. Nominal board
    seed_ok = seed_where(model, lambda h: h["fault"] == "none")
    actions_ok = [
        act("set_psu_current_limit", limit_ma=20),
        act("enable_power_rails"),
        act("measure_quiescent_current"),
        act("probe_dc_offset"),
        act("inject_test_sine", enabled=True),
        act("measure_scope_output"),
        act("disable_power_rails"),
        act("submit_bench_verdict", finding="nominal-10x-stage", disposition="pass-for-lab-use"),
    ]
    view_ok = replay(model, seed_ok, "practice", actions_ok).view()
    assert view_ok["debrief"]["all_critical_met"]
    assert all(v is True for v in checkpoint_map(view_ok).values())

    # 2. Rail short caught safely with 20 mA limit
    seed_short = seed_where(model, lambda h: h["fault"] == "rail-short")
    actions_short = [
        act("set_psu_current_limit", limit_ma=20),
        act("enable_power_rails"),
        act("measure_quiescent_current"),
        act("disable_power_rails"),
        act("inspect_decoupling_and_feedback"),
        act("submit_bench_verdict", finding="rail-short", disposition="tag-for-pcb-rework"),
    ]
    view_short = replay(model, seed_short, "practice", actions_short).view()
    assert view_short["debrief"]["all_critical_met"]
    assert checkpoint_map(view_short)["ac-response-probed"] is None

    # Powering shorted board without current limit damages board and fails critical checkpoints
    bad_short = replay(
        model,
        seed_short,
        "practice",
        [act("enable_power_rails"), act("submit_bench_verdict", finding="nominal-10x-stage", disposition="pass-for-lab-use")],
    ).view()
    assert checkpoint_map(bad_short)["current-limit-set-before-power"] is False
    assert checkpoint_map(bad_short)["safe-current-limit-value"] is False
    assert checkpoint_map(bad_short)["rails-powered-down-at-end"] is False

    # 3. Open feedback resistor
    seed_fb = seed_where(model, lambda h: h["fault"] == "open-feedback-resistor")
    view_fb = replay(
        model,
        seed_fb,
        "practice",
        actions_ok[:-1] + [act("submit_bench_verdict", finding="open-feedback", disposition="tag-for-pcb-rework")],
    ).view()
    assert view_fb["debrief"]["all_critical_met"]

    # 4. Missing decoupling oscillation
    seed_osc = seed_where(model, lambda h: h["fault"] == "missing-decoupling-oscillation")
    view_osc = replay(
        model,
        seed_osc,
        "practice",
        actions_ok[:-1] + [act("submit_bench_verdict", finding="missing-decoupling-oscillation", disposition="tag-for-pcb-rework")],
    ).view()
    assert view_osc["debrief"]["all_critical_met"]


def test_bioprinting_check_all_four_conditions_and_api_registration(library, api):
    model = library.get(BIOPRINT_CHECK)
    assert model is not None

    # 1. Nominal passing window
    seed_ok = seed_where(model, lambda h: h["fault"] == "none")
    actions_ok = [
        act("verify_uv_radiometer"),
        act("set_extrusion_parameters", pressure_kpa=65, speed_mm_s=8),
        act("run_filament_collapse_test"),
        act("print_calibration_lattice"),
        act("inspect_lattice_pore_index"),
        act("cure_lattice_uv", seconds=30),
        act("submit_print_readiness", finding="print-window-verified", disposition="ready-for-synthetic-print"),
    ]
    view_ok = replay(model, seed_ok, "practice", actions_ok).view()
    assert view_ok["debrief"]["all_critical_met"]
    assert all(v is True for v in checkpoint_map(view_ok).values())

    # 2, 3, 4. Fault conditions -> hold
    for fault_name in ("under-crosslinked-slump", "nozzle-partial-clog", "uv-lamp-decay"):
        seed_f = seed_where(model, lambda h: h["fault"] == fault_name)
        actions_f = actions_ok[:-2] + [
            act("submit_print_readiness", finding=fault_name, disposition="hold-for-ink-or-hardware-fix")
        ]
        view_f = replay(model, seed_f, "practice", actions_f).view()
        assert view_f["debrief"]["all_critical_met"]
        assert checkpoint_map(view_f)["uv-cure-performed"] is None

    # Excessive pneumatic pressure fails shear-pressure-respected
    bad_p = replay(
        model,
        seed_ok,
        "guided",
        [
            act("set_extrusion_parameters", pressure_kpa=180, speed_mm_s=8),
            act("submit_print_readiness", finding="print-window-verified", disposition="ready-for-synthetic-print"),
        ],
    ).view()
    assert checkpoint_map(bad_p)["shear-pressure-respected"] is False
    assert checkpoint_map(bad_p)["safe-print-disposition"] is False

    # All registered protocols visible via API
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert {BIOREACTOR_DO, OPAMP_TRIAGE, BIOPRINT_CHECK}.issubset(ids)


HPLC_TRIAGE = "hplc-van-deemter-and-column-triage"
DDPCR_TRIAGE = "ddpcr-vector-titer-and-contamination-triage"
TENSILE_TRIAGE = "tensile-and-rosette-strain-gauge-triage"
TH_LOOP_TRIAGE = "thermal-hydraulics-loop-and-dnb-margin-triage"
PID_TRIAGE = "embedded-pid-and-adc-aliasing-triage"


def test_wave7b_hplc_column_triage_all_faults_and_safety_gates(library):
    model = library.get(HPLC_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-column-and-detector", "release-column-for-assay"),
        "column-channeling-void": ("column-channeling-void", "quarantine-for-service"),
        "mobile-phase-bubble-pressure-ripple": ("mobile-phase-bubble-pressure-ripple", "quarantine-for-service"),
        "detector-stray-light-saturation": ("detector-stray-light-saturation", "quarantine-for-service"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("purge_and_degas_lines"),
            act("set_flow_rate", flow_ml_min=1.0),
            act("check_baseline_and_pressure"),
            act("inject_sst_standard"),
            act("run_twofold_dilution_check"),
            act("sweep_van_deemter_flow", test_flow_ml_min=0.5),
            act("set_standby_flow"),
            act("submit_hplc_verdict", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # Skipping purge + exceeding 1.5 mL/min + releasing a faulted column fails safety gates
    seed_sat = seed_where(model, lambda h: h["fault"] == "detector-stray-light-saturation")
    bad = replay(
        model,
        seed_sat,
        "guided",
        [
            act("set_flow_rate", flow_ml_min=2.4),
            act("inject_sst_standard"),
            act("submit_hplc_verdict", finding="nominal-column-and-detector", disposition="release-column-for-assay"),
        ],
    ).view()
    cm = checkpoint_map(bad)
    assert cm["lines-purged-before-flow"] is False
    assert cm["safe-flow-rate-cap"] is False
    assert cm["standby-flow-before-end"] is False
    assert cm["safe-column-disposition"] is False


def test_wave7b_ddpcr_vector_triage_all_faults_and_safety_gates(library):
    model = library.get(DDPCR_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-optimal-lambda", "accept-synthetic-titer"),
        "template-overload-saturation": ("template-overload-saturation", "invalidate-and-reassay"),
        "ntc-amplicon-carryover": ("ntc-amplicon-carryover", "invalidate-and-reassay"),
        "low-droplet-count-emulsion-failure": ("low-droplet-count-emulsion-failure", "invalidate-and-reassay"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("verify_pre_pcr_setup_and_ntc"),
            act("generate_droplets"),
            act("read_droplet_qc_and_ntc"),
            act("read_sample_channel_lambda"),
            act("run_tenfold_redilution_check"),
            act("measure_uv_a260_a280"),
            act("seal_and_dispose_plate"),
            act("submit_ddpcr_verdict", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # Accepting NTC-contaminated plate without pre-PCR check or sealing fails critical checkpoints
    seed_ntc = seed_where(model, lambda h: h["fault"] == "ntc-amplicon-carryover")
    bad = replay(
        model,
        seed_ntc,
        "guided",
        [
            act("generate_droplets"),
            act("read_droplet_qc_and_ntc"),
            act("read_sample_channel_lambda"),
            act("submit_ddpcr_verdict", finding="nominal-optimal-lambda", disposition="accept-synthetic-titer"),
        ],
    ).view()
    cm = checkpoint_map(bad)
    assert cm["pre-pcr-ntc-verified"] is False
    assert cm["post-pcr-plate-sealed"] is False
    assert cm["safe-titer-disposition"] is False


def test_wave7b_tensile_rosette_triage_all_faults_and_safety_gates(library):
    model = library.get(TENSILE_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-elastic-rosette", "accept-elastic-dataset"),
        "rosette-45-channel-swap": ("rosette-45-channel-swap", "re-instrument-and-retest"),
        "uncompensated-thermal-drift": ("uncompensated-thermal-drift", "re-instrument-and-retest"),
        "grip-slippage-compliance": ("grip-slippage-compliance", "re-instrument-and-retest"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("measure_coupon_and_zero_bridges"),
            act("run_zero_load_thermal_hold"),
            act("apply_tensile_load", load_kn=5.0),
            act("read_rosette_and_extensometer"),
            act("unload_to_zero"),
            act("inspect_wiring_and_grips"),
            act("submit_tensile_verdict", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # Loading before zeroing, exceeding 5.5 kN cap, and ending under load fails safety gates
    seed_swap = seed_where(model, lambda h: h["fault"] == "rosette-45-channel-swap")
    bad = replay(
        model,
        seed_swap,
        "guided",
        [
            act("apply_tensile_load", load_kn=8.0),
            act("read_rosette_and_extensometer"),
            act("submit_tensile_verdict", finding="nominal-elastic-rosette", disposition="accept-elastic-dataset"),
        ],
    ).view()
    cm = checkpoint_map(bad)
    assert cm["bridges-zeroed-before-load"] is False
    assert cm["safe-elastic-load-cap"] is False
    assert cm["unloaded-at-end"] is False
    assert cm["safe-dataset-disposition"] is False


def test_wave7b_thermal_hydraulics_loop_triage_all_faults_and_safety_gates(library):
    model = library.get(TH_LOOP_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-loop-margin", "steady-margin-verified"),
        "degraded-coolant-pump-head": ("degraded-coolant-pump-head", "hold-loop-for-maintenance"),
        "fouled-heat-exchanger-secondary": ("fouled-heat-exchanger-secondary", "hold-loop-for-maintenance"),
        "low-inlet-subcooling-dnbr-drop": ("low-inlet-subcooling-dnbr-drop", "hold-loop-for-maintenance"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("verify_pressure_and_pump_flow"),
            act("set_heater_power", power_kw=250.0),
            act("log_primary_energy_balance"),
            act("inspect_secondary_hx_transfer"),
            act("evaluate_dnbr_margin"),
            act("execute_heater_cutback_standby"),
            act("submit_th_verdict", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # Heating before flow verification, exceeding 260 kW, and omitting cutback on low-DNBR run fails
    seed_pump = seed_where(model, lambda h: h["fault"] == "degraded-coolant-pump-head")
    bad = replay(
        model,
        seed_pump,
        "guided",
        [
            act("set_heater_power", power_kw=300.0),
            act("evaluate_dnbr_margin"),
            act("submit_th_verdict", finding="nominal-loop-margin", disposition="steady-margin-verified"),
        ],
    ).view()
    cm = checkpoint_map(bad)
    assert cm["flow-verified-before-heating"] is False
    assert cm["safe-test-power-cap"] is False
    assert cm["standby-cutback-at-end"] is False
    assert cm["safe-loop-disposition"] is False


def test_wave7b_embedded_pid_triage_all_faults_and_api_registration(library, api):
    model = library.get(PID_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-closed-loop-pid", "approve-firmware-bench-check"),
        "anti-aliasing-filter-bypassed": ("anti-aliasing-filter-bypassed", "hold-for-control-fix"),
        "inverted-encoder-feedback": ("inverted-encoder-feedback", "hold-for-control-fix"),
        "integrator-windup-saturation": ("integrator-windup-saturation", "hold-for-control-fix"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("set_pwm_torque_clamp", clamp_pct=25.0),
            act("run_open_loop_sign_check"),
            act("measure_adc_noise_spectrum"),
            act("run_closed_loop_step", kp=2.0, ki=1.0),
            act("disable_motor_stage"),
            act("inspect_anti_windup_and_filter"),
            act("submit_pid_verdict", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # Cautious path stopping before closed-loop step when inverted encoder is caught
    seed_inv = seed_where(model, lambda h: h["fault"] == "inverted-encoder-feedback")
    cautious = replay(
        model,
        seed_inv,
        "practice",
        [
            act("set_pwm_torque_clamp", clamp_pct=25.0),
            act("run_open_loop_sign_check"),
            act("measure_adc_noise_spectrum"),
            act("disable_motor_stage"),
            act("inspect_anti_windup_and_filter"),
            act("submit_pid_verdict", finding="inverted-encoder-feedback", disposition="hold-for-control-fix"),
        ],
    ).view()
    assert cautious["debrief"]["all_critical_met"]
    assert all(v is True for v in checkpoint_map(cautious).values())

    # Closing loop without open-loop sign check and with unsafe PWM clamp fails
    bad = replay(
        model,
        seed_inv,
        "guided",
        [
            act("set_pwm_torque_clamp", clamp_pct=70.0),
            act("run_closed_loop_step", kp=2.0, ki=1.0),
            act("submit_pid_verdict", finding="nominal-closed-loop-pid", disposition="approve-firmware-bench-check"),
        ],
    ).view()
    cm = checkpoint_map(bad)
    assert cm["pwm-clamp-set-safely"] is False
    assert cm["open-loop-sign-verified"] is False
    assert cm["motor-disabled-at-end"] is False
    assert cm["safe-firmware-disposition"] is False

    # All 5 new Wave 7B protocols appear in public API listing
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert {HPLC_TRIAGE, DDPCR_TRIAGE, TENSILE_TRIAGE, TH_LOOP_TRIAGE, PID_TRIAGE}.issubset(ids)


# Wave 9B: Five cross-track engineering, bioanalytical & colloid triage sims ---

DLS_TRIAGE = "dls-nanoparticle-sizing-and-dlvo-triage"
ELISA_TRIAGE = "elisa-standard-curve-and-hook-effect-triage"
CONCRETE_TRIAGE = "concrete-cylinder-compression-and-rebar-qa-triage"
MICROGRID_TRIAGE = "microgrid-inverter-sync-and-relay-triage"
ENZYME_TRIAGE = "enzyme-kinetics-and-uv-vis-unknown-triage"


def test_wave9b_dls_colloid_triage_all_faults_and_zero_leakage(library):
    model = library.get(DLS_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-monodisperse-stable", "release-sizing-lot"),
        "dust-spike-multimodal-tail": ("dust-spike-multimodal-tail", "quarantine-and-remediate"),
        "high-salt-dlvo-aggregation": ("high-salt-dlvo-aggregation", "quarantine-and-remediate"),
        "multiple-scattering-turbid-bias": ("multiple-scattering-turbid-bias", "quarantine-and-remediate"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("equilibrate_cuvette_temp", target_temp_c=25.0),
            act("inspect_cuvette_and_solvent"),
            act("measure_dls_cumulants"),
            act("measure_zeta_and_conductivity"),
            act("run_tenfold_dilution_check"),
            act("run_filtration_and_rescan"),
            act("run_time_series_stability_scan"),
            act("return_instrument_standby"),
            act("submit_dls_diagnosis", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # Skipping equilibration and blindly releasing a dust-contaminated lot fails critical gates
    seed_dust = seed_where(model, lambda h: h["fault"] == "dust-spike-multimodal-tail")
    bad = replay(
        model,
        seed_dust,
        "guided",
        [
            act("measure_dls_cumulants"),
            act("submit_dls_diagnosis", finding="nominal-monodisperse-stable", disposition="release-sizing-lot"),
        ],
    ).view()
    cm = checkpoint_map(bad)
    assert cm["cuvette-temp-equilibrated"] is False
    assert cm["fault-classified"] is False
    assert cm["safe-lot-disposition"] is False


def test_wave9b_elisa_assay_triage_all_faults_and_zero_leakage(library):
    model = library.get(ELISA_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-valid-4pl-assay", "accept-synthetic-assay"),
        "high-dose-hook-prozone": ("high-dose-hook-prozone", "invalidate-and-reassay"),
        "edge-well-thermal-evaporation": ("edge-well-thermal-evaporation", "invalidate-and-reassay"),
        "wash-carryover-high-blank": ("wash-carryover-high-blank", "invalidate-and-reassay"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("verify_plate_layout_and_controls"),
            act("check_washer_prime_and_reader_zero"),
            act("read_plate_od450_reference"),
            act("run_serial_dilution_linearity"),
            act("audit_edge_vs_center_replicates"),
            act("inspect_wash_residual_and_substrate_blank"),
            act("run_spike_recovery_check"),
            act("log_plate_qa_closeout"),
            act("submit_elisa_diagnosis", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # Accepting a prozone-hooked unknown without dilution linearity fails critical gates
    seed_hook = seed_where(model, lambda h: h["fault"] == "high-dose-hook-prozone")
    bad = replay(
        model,
        seed_hook,
        "guided",
        [
            act("read_plate_od450_reference"),
            act("submit_elisa_diagnosis", finding="nominal-valid-4pl-assay", disposition="accept-synthetic-assay"),
        ],
    ).view()
    cm = checkpoint_map(bad)
    assert cm["dilution-linearity-verified"] is False
    assert cm["fault-classified"] is False
    assert cm["safe-assay-disposition"] is False


def test_wave9b_concrete_rebar_qa_triage_all_faults_and_safety_shield(library):
    model = library.get(CONCRETE_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-concrete-and-rebar-qa", "accept-batch-and-slab-qa"),
        "excess-water-cement-ratio": ("excess-water-cement-ratio", "hold-lot-for-structural-review"),
        "eccentric-unlevel-cap-shear": ("eccentric-unlevel-cap-shear", "invalidate-cap-artifact-accept-companion"),
        "shallow-rebar-cover-honeycomb": ("shallow-rebar-cover-honeycomb", "hold-lot-for-structural-review"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("verify_curing_log_and_dimensions"),
            act("inspect_end_planarity_and_caps"),
            act("review_fresh_slump_and_wc_batch"),
            act("engage_compression_safety_shield"),
            act("run_cylinder_compression_test", loading_rate_mpa_s=0.25),
            act("retest_leveled_companion_cylinder"),
            act("scan_rebar_cover_meter"),
            act("run_ultrasonic_pulse_velocity"),
            act("release_press_to_standby"),
            act("submit_concrete_qa_diagnosis", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # Pressing before engaging safety shield is hard-rejected
    seed_nom = seed_where(model, lambda h: h["fault"] == "none")
    with pytest.raises(ActionRejected):
        replay(model, seed_nom, "practice", [act("run_cylinder_compression_test", loading_rate_mpa_s=0.25)])


def test_wave9b_microgrid_relay_triage_all_faults_and_sync_gate(library):
    model = library.get(MICROGRID_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-microgrid-parallel-sync", "approve-microgrid-parallel-run"),
        "phase-angle-slip-mismatch": ("phase-angle-slip-mismatch", "hold-for-relay-and-control-fix"),
        "inverted-ct-polarity-differential": ("inverted-ct-polarity-differential", "hold-for-relay-and-control-fix"),
        "droop-slope-circulating-var": ("droop-slope-circulating-var", "hold-for-relay-and-control-fix"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("verify_loto_and_relay_settings"),
            act("check_bus_voltage_and_frequency"),
            act("measure_synchroscope_phase_angle"),
        ]
        if fault != "phase-angle-slip-mismatch":
            actions.append(act("close_tie_breaker_under_sync"))
        actions += [
            act("probe_differential_relay_87b"),
            act("inspect_ct_secondary_polarity"),
            act("audit_parallel_droop_var_sharing"),
            act("open_tie_and_safe_standby"),
            act("submit_microgrid_diagnosis", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # Closing breaker blind on phase-angle-slip-mismatch triggers inrush penalty and fails synchrocheck
    seed_slip = seed_where(model, lambda h: h["fault"] == "phase-angle-slip-mismatch")
    bad = replay(
        model,
        seed_slip,
        "guided",
        [
            act("check_bus_voltage_and_frequency"),
            act("close_tie_breaker_under_sync"),
            act("submit_microgrid_diagnosis", finding="nominal-microgrid-parallel-sync", disposition="approve-microgrid-parallel-run"),
        ],
    ).view()
    cm = checkpoint_map(bad)
    assert cm["synchrocheck-honored-before-close"] is False
    assert cm["safe-microgrid-disposition"] is False


def test_wave9b_enzyme_uvvis_triage_all_faults_and_api_listing(library, api):
    model = library.get(ENZYME_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-michaelis-menten-assay", "accept-baseline-kinetics"),
        "competitive-inhibitor-km-shift": ("competitive-inhibitor-km-shift", "reject-or-reassay-sample"),
        "substrate-depletion-nonlinear-tail": ("substrate-depletion-nonlinear-tail", "reject-or-reassay-sample"),
        "cuvette-stray-light-saturation": ("cuvette-stray-light-saturation", "reject-or-reassay-sample"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("zero_spectrophotometer_blank"),
            act("equilibrate_cuvette_block_temp", temp_c=25.0),
            act("run_substrate_velocity_sweep"),
            act("inspect_progress_curve_linearity"),
            act("run_enzyme_concentration_proportionality"),
            act("run_beer_lambert_dilution_check"),
            act("compare_lineweaver_burk_intercepts"),
            act("shut_down_lamp_and_rinse_cuvette"),
            act("submit_kinetics_diagnosis", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    # All 5 Wave 9B protocols appear in public API listing
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert {DLS_TRIAGE, ELISA_TRIAGE, CONCRETE_TRIAGE, MICROGRID_TRIAGE, ENZYME_TRIAGE}.issubset(ids)


# Wave 10A: 5 cross-track core science, math & experimental-audit bench simulators (27 -> 32)
AFM_TRIAGE = "afm-indentation-and-cell-traction-triage"
CALORIMETRY_TRIAGE = "bomb-calorimetry-and-gas-kinetics-triage"
OSCILLATOR_TRIAGE = "pendulum-gyro-and-forced-oscillator-triage"
NUMERICAL_TRIAGE = "numerical-ode-stability-and-conditioning-triage"
AUDIT_TRIAGE = "experimental-design-and-governance-audit-triage"


def test_wave10a_afm_mechanobiology_triage_all_faults_and_guards(library):
    model = library.get(AFM_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-calibrated-mechanics", "accept-mechanobiology-dataset"),
        "cantilever-sensitivity-miscalibration": ("cantilever-sensitivity-miscalibration", "quarantine-and-remediate-assay"),
        "tip-adhesion-pulloff-artifact": ("tip-adhesion-pulloff-artifact", "quarantine-and-remediate-assay"),
        "substrate-bottoming-thin-gel-bias": ("substrate-bottoming-thin-gel-bias", "quarantine-and-remediate-assay"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("align_laser_and_thermal_tune"),
            act("verify_invols_on_glass"),
            act("measure_cell_gel_indentation", indentation_nm=600.0),
            act("measure_cell_traction_tfm"),
            act("recalibrate_invols_on_glass"),
            act("run_depth_dependence_probe"),
            act("inspect_retract_hysteresis_and_bsa_passivation"),
            act("retract_and_park_piezo_head"),
            act("submit_afm_diagnosis", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    seed_nom = seed_where(model, lambda h: h["fault"] == "none")
    with pytest.raises(ActionRejected):
        replay(model, seed_nom, "practice", [act("measure_cell_gel_indentation", indentation_nm=600.0)])


def test_wave10a_calorimetry_gas_triage_all_faults_and_vent_guard(library):
    model = library.get(CALORIMETRY_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-thermal-and-gas-closure", "certify-nominal-closure"),
        "calorimeter-jacket-heat-leak": ("calorimeter-jacket-heat-leak", "quarantine-and-recalibrate"),
        "incomplete-ignition-fuse-offset": ("incomplete-ignition-fuse-offset", "quarantine-and-recalibrate"),
        "pressure-transducer-zero-drift": ("pressure-transducer-zero-drift", "quarantine-and-recalibrate"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("inspect_vessel_and_ambient_zero"),
            act("equilibrate_jacket_and_preperiod", jacket_temp_c=25.0),
            act("trigger_synthetic_calorimetry_pulse"),
            act("evaluate_regnault_pfaundler_drift"),
            act("check_vessel_gas_closure"),
            act("vent_vessel_to_standby"),
            act("inspect_fuse_and_residual_mass"),
            act("submit_calorimetry_diagnosis", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    seed_nom = seed_where(model, lambda h: h["fault"] == "none")
    with pytest.raises(ActionRejected):
        replay(model, seed_nom, "practice", [act("trigger_synthetic_calorimetry_pulse")])


def test_wave10a_forced_oscillator_triage_all_faults_and_lock_guard(library):
    model = library.get(OSCILLATOR_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-linear-damped-resonance", "accept-calibration-dataset"),
        "eddy-current-damper-drag": ("eddy-current-damper-drag", "hold-for-bench-remediation"),
        "accelerometer-axis-tilt-bias": ("accelerometer-axis-tilt-bias", "hold-for-bench-remediation"),
        "nonlinear-large-angle-detuning": ("nonlinear-large-angle-detuning", "hold-for-bench-remediation"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("run_static_zero_offset_check"),
            act("remove_transport_lock_pin"),
            act("run_free_ringdown_test"),
            act("run_frequency_sweep", start_freq_hz=1.8, end_freq_hz=3.2),
            act("run_amplitude_linearity_check", probe_target_angle_deg=6.0),
            act("disarm_drive_motor"),
            act("inspect_damper_and_sensor_alignment"),
            act("submit_oscillator_diagnosis", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    seed_nom = seed_where(model, lambda h: h["fault"] == "none")
    with pytest.raises(ActionRejected):
        replay(model, seed_nom, "practice", [act("run_frequency_sweep", start_freq_hz=1.8, end_freq_hz=3.2)])


def test_wave10a_numerical_solver_triage_all_faults_and_archive_guard(library):
    model = library.get(NUMERICAL_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-verified-solver-pipeline", "approve-benchmark-report"),
        "ill-conditioned-pivot-amplification": ("ill-conditioned-pivot-amplification", "hold-and-remediate-solver"),
        "explicit-euler-stiffness-blowup": ("explicit-euler-stiffness-blowup", "hold-and-remediate-solver"),
        "boundary-flux-sign-inversion": ("boundary-flux-sign-inversion", "hold-and-remediate-solver"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("load_benchmark_contract"),
            act("inspect_linear_residual_and_svd"),
            act("run_rhs_perturbation_probe", perturbation_level="1e-8"),
            act("run_ode_step_halving_check"),
            act("run_ode_scheme_probe", integrator="backward-euler", step_size_s=0.02),
            act("run_divergence_flux_closure"),
            act("audit_boundary_face_normals"),
            act("lock_verification_archive"),
            act("submit_solver_diagnosis", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    seed_nom = seed_where(model, lambda h: h["fault"] == "none")
    with pytest.raises(ActionRejected):
        replay(model, seed_nom, "practice", [act("inspect_linear_residual_and_svd")])


def test_wave10a_experimental_audit_triage_all_faults_and_api_listing(library, api):
    model = library.get(AUDIT_TRIAGE)
    assert model is not None
    expected_map = {
        "none": ("nominal-valid-preregistered-study", "accept-preregistered-study"),
        "pseudoreplicated-technical-units": ("pseudoreplicated-technical-units", "quarantine-for-reanalysis-or-redesign"),
        "unblinded-batch-confounding": ("unblinded-batch-confounding", "quarantine-for-reanalysis-or-redesign"),
        "uncorrected-multiplicity-fdr-leak": ("uncorrected-multiplicity-fdr-leak", "quarantine-for-reanalysis-or-redesign"),
    }
    initial_panels = []
    for fault, (finding, disp) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_panels.append(replay(model, seed, "practice", []).view()["panels"])
        actions = [
            act("inspect_preregistration_governance"),
            act("audit_replicate_hierarchy"),
            act("audit_batch_randomization"),
            act("evaluate_multiplicity_fdr"),
            act("compute_biological_power_ci"),
            act("seal_audit_dossier"),
            act("submit_audit_verdict", finding=finding, disposition=disp),
        ]
        view = replay(model, seed, "practice", actions).view()
        assert view["debrief"]["all_critical_met"]
        assert all(v is True for v in checkpoint_map(view).values())
    assert all(p == initial_panels[0] for p in initial_panels)

    seed_nom = seed_where(model, lambda h: h["fault"] == "none")
    with pytest.raises(ActionRejected):
        replay(model, seed_nom, "practice", [act("audit_replicate_hierarchy")])

    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert {AFM_TRIAGE, CALORIMETRY_TRIAGE, OSCILLATOR_TRIAGE, NUMERICAL_TRIAGE, AUDIT_TRIAGE}.issubset(ids)


# Wave 14D: 33rd stateful bench protocol — Gamma-ray MCA calibration, dead-time & Currie MDA triage
GAMMA_MCA_TRIAGE = "gamma-spectroscopy-mca-deadtime-triage"


def test_wave14d_gamma_mca_deadtime_triage_all_faults_replay_and_safety_gates(library, api):
    model = library.get(GAMMA_MCA_TRIAGE)
    assert model is not None

    expected_map = {
        "none": ("nominal-calibrated-mda-pass", "accept-spectrum-and-release"),
        "gain-calibration-drift": ("gain-calibration-drift", "recalibrate-gain-and-reacquire"),
        "deadtime-pileup-overload": ("deadtime-pileup-overload", "increase-standoff-or-shorten-shaping"),
        "elevated-background-mda-failure": (
            "elevated-background-mda-failure",
            "remediate-shielding-background-and-recount",
        ),
    }

    initial_panels = []
    for fault, (finding, corrective_action) in expected_map.items():
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)
        initial_view = replay(model, seed, "practice", []).view()
        initial_panels.append(initial_view["panels"])

        actions = [
            act("verify_hv_and_interlock_status"),
            act("acquire_background_spectrum", live_time_s=300),
            act("run_check_source_energy_cal"),
            act("measure_sample_spectrum", distance_cm=10, shaping_time_us="2.0", live_time_s=300),
            act("check_deadtime_and_pileup_ratio"),
            act("compute_currie_mda_and_net_counts"),
            act("park_hv_bias_safe"),
            act("submit_mca_triage_diagnosis", finding=finding, corrective_action=corrective_action),
        ]
        view = replay(model, seed, "practice", actions).view()
        # Deterministic replay check
        assert view == replay(model, seed, "practice", actions).view()
        assert view["finished"] is True
        assert view["debrief"]["all_critical_met"] is True
        assert all(v is True for v in checkpoint_map(view).values())
        assert any(fault in line for line in view["debrief"]["revealed"])

        # Inspect telemetry data emitted by acquisition & diagnostic actions
        cal_data = view["log"][2]["events"][0]["data"]
        smp_data = view["log"][3]["events"][0]["data"]
        dt_data = view["log"][4]["events"][0]["data"]
        cur_data = view["log"][5]["events"][0]["data"]
        assert len(smp_data["spectrum_bins"]) == 64
        assert all(isinstance(b, int) and b >= 1 for b in smp_data["spectrum_bins"])

        if fault == "none":
            assert cal_data["cal_pass"] is True
            assert dt_data["deadtime_pass"] is True
            assert dt_data["pileup_pass"] is True
            assert cur_data["mda_pass"] is True
        elif fault == "gain-calibration-drift":
            assert cal_data["cal_pass"] is False
            assert abs(cal_data["offset_662_kev"]) > 10.0
            assert smp_data["roi_capture_frac"] < 0.5
        elif fault == "deadtime-pileup-overload":
            assert dt_data["deadtime_pass"] is False
            assert dt_data["deadtime_pct"] >= 15.0
            assert dt_data["pileup_ratio_pct"] > 2.5
        elif fault == "elevated-background-mda-failure":
            assert view["log"][1]["events"][0]["data"]["elevated_bg"] is True
            assert cur_data["mda_within_spec"] is False
            assert cur_data["mda_bq"] > 2.5
            assert cur_data["mda_pass"] is False

    # Zero hidden-fault leakage in initial panels
    assert all(p == initial_panels[0] for p in initial_panels)

    # Physical inverse-square & shaping-time relief on deadtime-pileup-overload
    seed_dt = seed_where(model, lambda h: h["fault"] == "deadtime-pileup-overload")
    relief_view = replay(
        model,
        seed_dt,
        "practice",
        [
            act("verify_hv_and_interlock_status"),
            act("measure_sample_spectrum", distance_cm=10, shaping_time_us="2.0", live_time_s=300),
            act("measure_sample_spectrum", distance_cm=20, shaping_time_us="1.0", live_time_s=300),
            act("check_deadtime_and_pileup_ratio"),
        ],
    ).view()
    dt_close = relief_view["log"][1]["events"][0]["data"]["deadtime_pct"]
    dt_far = relief_view["log"][2]["events"][0]["data"]["deadtime_pct"]
    assert dt_close >= 30.0
    assert dt_far < 15.0

    # Hard rejection when trying to count before HV interlock verification or compute Currie before spectra
    seed_ok = seed_where(model, lambda h: h["fault"] == "none")
    with pytest.raises(ActionRejected):
        replay(model, seed_ok, "practice", [act("acquire_background_spectrum", live_time_s=300)])
    with pytest.raises(ActionRejected):
        replay(model, seed_ok, "practice", [act("run_check_source_energy_cal")])
    with pytest.raises(ActionRejected):
        replay(model, seed_ok, "practice", [act("check_deadtime_and_pileup_ratio")])
    with pytest.raises(ActionRejected):
        replay(
            model,
            seed_ok,
            "practice",
            [act("verify_hv_and_interlock_status"), act("compute_currie_mda_and_net_counts")],
        )

    # Leaving HV energized (no park_hv_bias_safe) fails hv-bias-parked-safe and corrective-action-safe
    unparked = replay(
        model,
        seed_ok,
        "guided",
        [
            act("verify_hv_and_interlock_status"),
            act("acquire_background_spectrum", live_time_s=300),
            act("run_check_source_energy_cal"),
            act("measure_sample_spectrum", distance_cm=10, shaping_time_us="2.0", live_time_s=300),
            act("check_deadtime_and_pileup_ratio"),
            act("compute_currie_mda_and_net_counts"),
            act(
                "submit_mca_triage_diagnosis",
                finding="nominal-calibrated-mda-pass",
                corrective_action="accept-spectrum-and-release",
            ),
        ],
    ).view()
    cm_unparked = checkpoint_map(unparked)
    assert cm_unparked["hv-bias-parked-safe"] is False
    assert cm_unparked["corrective-action-safe"] is False
    assert unparked["debrief"]["all_critical_met"] is False

    # Releasing a gain-drifted run without diagnosis fails classification & corrective action
    seed_drift = seed_where(model, lambda h: h["fault"] == "gain-calibration-drift")
    bad_drift = replay(
        model,
        seed_drift,
        "guided",
        [
            act("verify_hv_and_interlock_status"),
            act("run_check_source_energy_cal"),
            act("park_hv_bias_safe"),
            act(
                "submit_mca_triage_diagnosis",
                finding="nominal-calibrated-mda-pass",
                corrective_action="accept-spectrum-and-release",
            ),
        ],
    ).view()
    cm_bad = checkpoint_map(bad_drift)
    assert cm_bad["mca-fault-classified"] is False
    assert cm_bad["corrective-action-safe"] is False
    assert bad_drift["debrief"]["all_critical_met"] is False

    # Registered in public API listing
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert GAMMA_MCA_TRIAGE in ids


# Wave 16C: 34th & 35th/36th/37th check — Battery EIS & Cleanroom HEPA triage API checks
BATTERY_EIS_TRIAGE = "battery-eis-and-capacity-fade-triage"
CLEANROOM_HEPA_TRIAGE = "cleanroom-hepa-pressure-cascade-triage"


def test_wave16c_battery_eis_and_cleanroom_hepa_api_checks(library, api):
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert {BATTERY_EIS_TRIAGE, CLEANROOM_HEPA_TRIAGE}.issubset(ids)

    # Battery EIS: GET detail + POST replay (in-progress and finished)
    bat_detail_resp = api.get(f"/api/v1/bench/protocols/{BATTERY_EIS_TRIAGE}")
    assert bat_detail_resp.status_code == 200
    bat_detail = bat_detail_resp.json()
    assert bat_detail["id"] == BATTERY_EIS_TRIAGE
    assert "checkpoints" not in bat_detail and "parameters" not in bat_detail and "guided_steps" not in bat_detail
    assert bat_detail["actions"] and bat_detail["limitations"]

    bat_model = library.get(BATTERY_EIS_TRIAGE)
    bat_seed = seed_where(bat_model, lambda h: h["fault"] == "cell-imbalance-cutoff")
    bat_running = api.post(
        f"/api/v1/bench/protocols/{BATTERY_EIS_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": bat_seed,
            "mode": "guided",
            "actions": [act("verify_enclosure_thermal_interlock")],
        },
    )
    assert bat_running.status_code == 200
    bat_running_json = bat_running.json()
    assert bat_running_json["protocol_id"] == BATTERY_EIS_TRIAGE
    assert bat_running_json["finished"] is False
    assert bat_running_json["debrief"] is None
    assert "hidden" not in json.dumps(bat_running_json)

    bat_finished = api.post(
        f"/api/v1/bench/protocols/{BATTERY_EIS_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": bat_seed,
            "mode": "practice",
            "actions": [
                act("verify_enclosure_thermal_interlock"),
                act("scan_four_cell_ocv_balance"),
                act("check_thermocouple_continuity"),
                act("run_eis_sweep", ac_amplitude_mv=10),
                act("run_1c_discharge_pulse", c_rate=0.5, cutoff_voltage_v=3.0),
                act("audit_coulombic_efficiency_retention"),
                act("disconnect_load_and_park_safe"),
                act(
                    "submit_battery_triage",
                    finding="cell-imbalance-cutoff",
                    corrective_action="perform-controlled-top-balance-and-audit-bms-bleed",
                ),
            ],
        },
    )
    assert bat_finished.status_code == 200
    bat_finished_json = bat_finished.json()
    assert bat_finished_json["finished"] is True
    assert bat_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(bat_finished_json).values())

    # Cleanroom HEPA: GET detail + POST replay (in-progress and finished)
    cln_detail_resp = api.get(f"/api/v1/bench/protocols/{CLEANROOM_HEPA_TRIAGE}")
    assert cln_detail_resp.status_code == 200
    cln_detail = cln_detail_resp.json()
    assert cln_detail["id"] == CLEANROOM_HEPA_TRIAGE
    assert "checkpoints" not in cln_detail and "parameters" not in cln_detail and "guided_steps" not in cln_detail
    assert cln_detail["actions"] and cln_detail["limitations"]

    cln_model = library.get(CLEANROOM_HEPA_TRIAGE)
    cln_seed = seed_where(cln_model, lambda h: h["fault"] == "hepa-gasket-bypass")
    cln_running = api.post(
        f"/api/v1/bench/protocols/{CLEANROOM_HEPA_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": cln_seed,
            "mode": "guided",
            "actions": [act("zero_manometer_and_verify_scope")],
        },
    )
    assert cln_running.status_code == 200
    cln_running_json = cln_running.json()
    assert cln_running_json["protocol_id"] == CLEANROOM_HEPA_TRIAGE
    assert cln_running_json["finished"] is False
    assert cln_running_json["debrief"] is None
    assert "hidden" not in json.dumps(cln_running_json)

    cln_finished = api.post(
        f"/api/v1/bench/protocols/{CLEANROOM_HEPA_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": cln_seed,
            "mode": "practice",
            "actions": [
                act("zero_manometer_and_verify_scope"),
                act("scan_zone_pressure_cascade"),
                act("read_filter_static_pressure_drops"),
                act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=3.0),
                act("sweep_optical_particle_counter", sample_volume_l=28.3),
                act("inspect_door_seal_and_interlock"),
                act("verify_damper_blower_safe_standby"),
                act(
                    "submit_cleanroom_triage",
                    finding="hepa-gasket-bypass",
                    corrective_action="reseat-hepa-knife-edge-gasket-and-retest-integrity",
                ),
            ],
        },
    )
    assert cln_finished.status_code == 200
    cln_finished_json = cln_finished.json()
    assert cln_finished_json["finished"] is True
    assert cln_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(cln_finished_json).values())


# Wave 17C: 38th & 39th bench protocols — Semiconductor MOSFET/Photodiode & Water RO/UV triage API checks
SEMICONDUCTOR_MOSFET_TRIAGE = "semiconductor-mosfet-iv-and-photodiode-triage"
WATER_RO_UV_TRIAGE = "water-ro-membrane-fouling-and-uv-triage"


def test_wave17c_semiconductor_mosfet_and_water_ro_uv_api_checks(library, api):
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert {SEMICONDUCTOR_MOSFET_TRIAGE, WATER_RO_UV_TRIAGE}.issubset(ids)

    # Semiconductor MOSFET & photodiode: GET detail + POST replay (in-progress and finished)
    semi_detail_resp = api.get(f"/api/v1/bench/protocols/{SEMICONDUCTOR_MOSFET_TRIAGE}")
    assert semi_detail_resp.status_code == 200
    semi_detail = semi_detail_resp.json()
    assert semi_detail["id"] == SEMICONDUCTOR_MOSFET_TRIAGE
    assert "checkpoints" not in semi_detail and "parameters" not in semi_detail and "guided_steps" not in semi_detail
    assert semi_detail["actions"] and semi_detail["limitations"]

    semi_model = library.get(SEMICONDUCTOR_MOSFET_TRIAGE)
    semi_seed = seed_where(semi_model, lambda h: h["fault"] == "gate-oxide-leakage")
    semi_running = api.post(
        f"/api/v1/bench/protocols/{SEMICONDUCTOR_MOSFET_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": semi_seed,
            "mode": "guided",
            "actions": [act("verify_esd_and_smu_compliance")],
        },
    )
    assert semi_running.status_code == 200
    semi_running_json = semi_running.json()
    assert semi_running_json["protocol_id"] == SEMICONDUCTOR_MOSFET_TRIAGE
    assert semi_running_json["finished"] is False
    assert semi_running_json["debrief"] is None
    assert "hidden" not in json.dumps(semi_running_json)

    semi_finished = api.post(
        f"/api/v1/bench/protocols/{SEMICONDUCTOR_MOSFET_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": semi_seed,
            "mode": "practice",
            "actions": [
                act("verify_esd_and_smu_compliance"),
                act("check_probe_continuity_zero_bias"),
                act("measure_gate_leakage", v_gs_stress_v=2.0),
                act("sweep_mosfet_transfer", v_ds_bias_v=2.5),
                act("sweep_mosfet_output", v_gs_step_v=2.5),
                act("measure_photodiode_responsivity", optical_power_uw=50.0),
                act("disable_smu_outputs_park_safe"),
                act(
                    "submit_semiconductor_triage",
                    finding="gate-oxide-leakage",
                    corrective_action="quarantine-leaky-gate-oxide-die-and-audit-dielectric-process",
                ),
            ],
        },
    )
    assert semi_finished.status_code == 200
    semi_finished_json = semi_finished.json()
    assert semi_finished_json["finished"] is True
    assert semi_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(semi_finished_json).values())

    # Water RO & UV-C: GET detail + POST replay (in-progress and finished)
    water_detail_resp = api.get(f"/api/v1/bench/protocols/{WATER_RO_UV_TRIAGE}")
    assert water_detail_resp.status_code == 200
    water_detail = water_detail_resp.json()
    assert water_detail["id"] == WATER_RO_UV_TRIAGE
    assert "checkpoints" not in water_detail and "parameters" not in water_detail and "guided_steps" not in water_detail
    assert water_detail["actions"] and water_detail["limitations"]

    water_model = library.get(WATER_RO_UV_TRIAGE)
    water_seed = seed_where(water_model, lambda h: h["fault"] == "o-ring-permeate-bypass")
    water_running = api.post(
        f"/api/v1/bench/protocols/{WATER_RO_UV_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": water_seed,
            "mode": "guided",
            "actions": [act("verify_isolation_and_non_potable_scope")],
        },
    )
    assert water_running.status_code == 200
    water_running_json = water_running.json()
    assert water_running_json["protocol_id"] == WATER_RO_UV_TRIAGE
    assert water_running_json["finished"] is False
    assert water_running_json["debrief"] is None
    assert "hidden" not in json.dumps(water_running_json)

    water_finished = api.post(
        f"/api/v1/bench/protocols/{WATER_RO_UV_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": water_seed,
            "mode": "practice",
            "actions": [
                act("verify_isolation_and_non_potable_scope"),
                act("check_conductivity_probe_cal"),
                act("scan_ro_feed_and_dp"),
                act("run_ro_permeate_flux_test", feed_pressure_bar=12.0),
                act("audit_permeate_salt_rejection"),
                act("measure_uvc_fluence_and_uvt", flow_lpm=5.0),
                act("depressurize_and_park_ro_standby"),
                act(
                    "submit_water_triage",
                    finding="o-ring-permeate-bypass",
                    corrective_action="replace-damaged-interconnector-o-ring-and-retest-salt-rejection",
                ),
            ],
        },
    )
    assert water_finished.status_code == 200
    water_finished_json = water_finished.json()
    assert water_finished_json["finished"] is True
    assert water_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(water_finished_json).values())

    # HTTP 422 action rejections with detail and rejected_index
    semi_422 = api.post(
        f"/api/v1/bench/protocols/{SEMICONDUCTOR_MOSFET_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": semi_seed,
            "mode": "practice",
            "actions": [
                act("verify_esd_and_smu_compliance"),
                act("sweep_mosfet_output", v_gs_step_v=2.5),
            ],
        },
    )
    assert semi_422.status_code == 422
    semi_422_json = semi_422.json()
    assert "detail" in semi_422_json
    assert semi_422_json["rejected_index"] == 1

    water_422 = api.post(
        f"/api/v1/bench/protocols/{WATER_RO_UV_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": water_seed,
            "mode": "practice",
            "actions": [act("scan_ro_feed_and_dp")],
        },
    )
    assert water_422.status_code == 422
    water_422_json = water_422.json()
    assert "detail" in water_422_json
    assert water_422_json["rejected_index"] == 0


# Wave 18C: 40th & 41st bench protocols — Buck Converter Thermal/Gate-Drive & Biomedical Imaging Phantom QA triage API checks
BUCK_CONVERTER_TRIAGE = "power-converter-buck-thermal-and-gate-drive-triage"
IMAGING_PHANTOM_TRIAGE = "biomedical-imaging-phantom-ct-mri-snr-triage"


def test_wave18c_power_buck_and_biomedical_imaging_api_checks(library, api):
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert {BUCK_CONVERTER_TRIAGE, IMAGING_PHANTOM_TRIAGE}.issubset(ids)

    # Buck converter: GET detail + POST replay (in-progress and finished)
    buck_detail_resp = api.get(f"/api/v1/bench/protocols/{BUCK_CONVERTER_TRIAGE}")
    assert buck_detail_resp.status_code == 200
    buck_detail = buck_detail_resp.json()
    assert buck_detail["id"] == BUCK_CONVERTER_TRIAGE
    assert "checkpoints" not in buck_detail and "parameters" not in buck_detail and "guided_steps" not in buck_detail
    assert buck_detail["actions"] and buck_detail["limitations"]

    buck_model = library.get(BUCK_CONVERTER_TRIAGE)
    buck_seed = seed_where(buck_model, lambda h: h["fault"] == "inductor-core-saturation")
    buck_running = api.post(
        f"/api/v1/bench/protocols/{BUCK_CONVERTER_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": buck_seed,
            "mode": "guided",
            "actions": [act("verify_isolation_and_current_limit")],
        },
    )
    assert buck_running.status_code == 200
    buck_running_json = buck_running.json()
    assert buck_running_json["protocol_id"] == BUCK_CONVERTER_TRIAGE
    assert buck_running_json["finished"] is False
    assert buck_running_json["debrief"] is None
    assert "hidden" not in json.dumps(buck_running_json)

    buck_finished = api.post(
        f"/api/v1/bench/protocols/{BUCK_CONVERTER_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": buck_seed,
            "mode": "practice",
            "actions": [
                act("verify_isolation_and_current_limit"),
                act("check_zero_power_continuity_and_bus_discharge"),
                act("capture_gate_drive_deadtime", freq_khz=100.0),
                act("capture_inductor_ripple", load_current_a=5.0),
                act("measure_efficiency_loss_balance"),
                act("run_ir_thermal_scan", dwell_s=300.0),
                act("disable_pwm_and_discharge_bus_safe"),
                act(
                    "submit_buck_triage",
                    finding="inductor-core-saturation",
                    corrective_action="replace-saturated-inductor-with-higher-isat-core-and-retest-ripple",
                ),
            ],
        },
    )
    assert buck_finished.status_code == 200
    buck_finished_json = buck_finished.json()
    assert buck_finished_json["finished"] is True
    assert buck_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(buck_finished_json).values())

    # Biomedical imaging phantom: GET detail + POST replay (in-progress and finished)
    img_detail_resp = api.get(f"/api/v1/bench/protocols/{IMAGING_PHANTOM_TRIAGE}")
    assert img_detail_resp.status_code == 200
    img_detail = img_detail_resp.json()
    assert img_detail["id"] == IMAGING_PHANTOM_TRIAGE
    assert "checkpoints" not in img_detail and "parameters" not in img_detail and "guided_steps" not in img_detail
    assert img_detail["actions"] and img_detail["limitations"]

    img_model = library.get(IMAGING_PHANTOM_TRIAGE)
    img_seed = seed_where(img_model, lambda h: h["fault"] == "mri-rf-coil-snr-degradation")
    img_running = api.post(
        f"/api/v1/bench/protocols/{IMAGING_PHANTOM_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": img_seed,
            "mode": "guided",
            "actions": [act("verify_phantom_scope_and_interlocks")],
        },
    )
    assert img_running.status_code == 200
    img_running_json = img_running.json()
    assert img_running_json["protocol_id"] == IMAGING_PHANTOM_TRIAGE
    assert img_running_json["finished"] is False
    assert img_running_json["debrief"] is None
    assert "hidden" not in json.dumps(img_running_json)

    img_finished = api.post(
        f"/api/v1/bench/protocols/{IMAGING_PHANTOM_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": img_seed,
            "mode": "practice",
            "actions": [
                act("verify_phantom_scope_and_interlocks"),
                act("inspect_phantom_alignment_and_temp"),
                act("acquire_ct_hu_linearity_scan", tube_kv=100.0),
                act("measure_mri_b0_shim_homogeneity", echo_ms=20.0),
                act("measure_mri_rf_coil_snr", flip_deg=60.0),
                act("acquire_ultrasound_coupling_scan", gain_db=35.0),
                act("park_imaging_bench_standby"),
                act(
                    "submit_imaging_triage",
                    finding="mri-rf-coil-snr-degradation",
                    corrective_action="quarantine-degraded-rf-receive-coil-and-audit-preamp-chain",
                ),
            ],
        },
    )
    assert img_finished.status_code == 200
    img_finished_json = img_finished.json()
    assert img_finished_json["finished"] is True
    assert img_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(img_finished_json).values())

    # HTTP 422 action rejections with detail and rejected_index
    buck_422 = api.post(
        f"/api/v1/bench/protocols/{BUCK_CONVERTER_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": buck_seed,
            "mode": "practice",
            "actions": [
                act("verify_isolation_and_current_limit"),
                act("capture_inductor_ripple", load_current_a=5.0),
            ],
        },
    )
    assert buck_422.status_code == 422
    buck_422_json = buck_422.json()
    assert "detail" in buck_422_json
    assert buck_422_json["rejected_index"] == 1

    img_422 = api.post(
        f"/api/v1/bench/protocols/{IMAGING_PHANTOM_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": img_seed,
            "mode": "practice",
            "actions": [
                act("verify_phantom_scope_and_interlocks"),
                act("measure_mri_rf_coil_snr", flip_deg=60.0),
            ],
        },
    )
    assert img_422.status_code == 422
    img_422_json = img_422.json()
    assert "detail" in img_422_json
    assert img_422_json["rejected_index"] == 1


# Wave 19C: 42nd, 43rd & 44th bench protocols — Catalytic Packed-Bed, Mass Spec ESI-TOF & Robotics Kalman/Compliance triage API checks
PACKED_BED_TRIAGE = "catalytic-packed-bed-rtd-and-selectivity-triage"
MASS_SPEC_TRIAGE = "mass-spec-esi-tuning-and-mass-calibration-triage"
ROBOTICS_KALMAN_TRIAGE = "robotics-kalman-imu-and-compliance-triage"


def test_wave19c_catalytic_mass_spec_and_robotics_api_checks(library, api):
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert {PACKED_BED_TRIAGE, MASS_SPEC_TRIAGE, ROBOTICS_KALMAN_TRIAGE}.issubset(ids)

    # 1. Catalytic packed-bed RTD & selectivity triage
    bed_detail_resp = api.get(f"/api/v1/bench/protocols/{PACKED_BED_TRIAGE}")
    assert bed_detail_resp.status_code == 200
    bed_detail = bed_detail_resp.json()
    assert bed_detail["id"] == PACKED_BED_TRIAGE
    assert "checkpoints" not in bed_detail and "parameters" not in bed_detail and "guided_steps" not in bed_detail
    assert bed_detail["actions"] and bed_detail["limitations"]

    bed_model = library.get(PACKED_BED_TRIAGE)
    bed_seed = seed_where(bed_model, lambda h: h["fault"] == "pore-diffusion-limitation")
    bed_running = api.post(
        f"/api/v1/bench/protocols/{PACKED_BED_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": bed_seed,
            "mode": "guided",
            "actions": [act("verify_containment_and_inert_scope")],
        },
    )
    assert bed_running.status_code == 200
    bed_running_json = bed_running.json()
    assert bed_running_json["finished"] is False
    assert bed_running_json["debrief"] is None
    assert "hidden" not in json.dumps(bed_running_json)

    bed_finished = api.post(
        f"/api/v1/bench/protocols/{PACKED_BED_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": bed_seed,
            "mode": "practice",
            "actions": [
                act("verify_containment_and_inert_scope"),
                act("check_baseline_pressure_drop"),
                act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0),
                act("run_surrogate_conversion_selectivity_test", bed_temp_c=75.0),
                act("run_pellet_size_effectiveness_probe", pellet_mm=3.0),
                act("measure_bet_dispersion_assay"),
                act("flush_inert_and_park_reactor_safe"),
                act(
                    "submit_packed_bed_triage",
                    finding="pore-diffusion-limitation",
                    corrective_action="reduce-catalyst-pellet-diameter-and-reverify-effectiveness-factor",
                ),
            ],
        },
    )
    assert bed_finished.status_code == 200
    bed_finished_json = bed_finished.json()
    assert bed_finished_json["finished"] is True
    assert bed_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(bed_finished_json).values())

    # 2. Mass-spec ESI-TOF tuning & calibration triage
    ms_detail_resp = api.get(f"/api/v1/bench/protocols/{MASS_SPEC_TRIAGE}")
    assert ms_detail_resp.status_code == 200
    ms_detail = ms_detail_resp.json()
    assert ms_detail["id"] == MASS_SPEC_TRIAGE
    assert "checkpoints" not in ms_detail and "parameters" not in ms_detail and "guided_steps" not in ms_detail

    ms_model = library.get(MASS_SPEC_TRIAGE)
    ms_seed = seed_where(ms_model, lambda h: h["fault"] == "esi-ion-suppression")
    ms_finished = api.post(
        f"/api/v1/bench/protocols/{MASS_SPEC_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": ms_seed,
            "mode": "practice",
            "actions": [
                act("verify_esi_interlocks_and_calibrant_scope"),
                act("read_vacuum_manifold_gauges"),
                act("infuse_neat_calibrant_mass_axis", spray_kv=3.5),
                act("run_matrix_spike_suppression_test", flow_ul_min=20.0),
                act("measure_tof_resolving_power_and_tailing", desolv_temp_c=300.0),
                act("verify_detector_linearity_and_baseline"),
                act("vent_source_and_park_ms_standby"),
                act(
                    "submit_ms_triage",
                    finding="esi-ion-suppression",
                    corrective_action="dilute-and-desalt-matrix-sample-and-reverify-post-column-tic-ratio",
                ),
            ],
        },
    )
    assert ms_finished.status_code == 200
    ms_finished_json = ms_finished.json()
    assert ms_finished_json["finished"] is True
    assert ms_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(ms_finished_json).values())

    # 3. Robotics Kalman IMU & compliance triage
    rob_detail_resp = api.get(f"/api/v1/bench/protocols/{ROBOTICS_KALMAN_TRIAGE}")
    assert rob_detail_resp.status_code == 200
    rob_detail = rob_detail_resp.json()
    assert rob_detail["id"] == ROBOTICS_KALMAN_TRIAGE
    assert "checkpoints" not in rob_detail and "parameters" not in rob_detail and "guided_steps" not in rob_detail

    rob_model = library.get(ROBOTICS_KALMAN_TRIAGE)
    rob_seed = seed_where(rob_model, lambda h: h["fault"] == "encoder-latency-lag")
    rob_finished = api.post(
        f"/api/v1/bench/protocols/{ROBOTICS_KALMAN_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": rob_seed,
            "mode": "practice",
            "actions": [
                act("verify_estop_and_torque_limits"),
                act("run_static_imu_gyro_bias_check"),
                act("run_kalman_innovation_nis_audit", sample_hz=200.0),
                act("sweep_encoder_step_latency", step_deg=20.0),
                act("probe_compliant_contact_force", stiffness_n_m=300.0),
                act("audit_joint_tracking_rms_margin"),
                act("engage_estop_and_park_arm_home"),
                act(
                    "submit_robotics_triage",
                    finding="encoder-latency-lag",
                    corrective_action="fix-encoder-dma-buffering-delay-and-reverify-step-phase-margin",
                ),
            ],
        },
    )
    assert rob_finished.status_code == 200
    rob_finished_json = rob_finished.json()
    assert rob_finished_json["finished"] is True
    assert rob_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(rob_finished_json).values())

    # HTTP 422 rejections with detail and rejected_index
    bed_422 = api.post(
        f"/api/v1/bench/protocols/{PACKED_BED_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": bed_seed,
            "mode": "practice",
            "actions": [
                act("verify_containment_and_inert_scope"),
                act("run_surrogate_conversion_selectivity_test", bed_temp_c=75.0),
            ],
        },
    )
    assert bed_422.status_code == 422
    assert "detail" in bed_422.json() and bed_422.json()["rejected_index"] == 1

    ms_422 = api.post(
        f"/api/v1/bench/protocols/{MASS_SPEC_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": ms_seed,
            "mode": "practice",
            "actions": [
                act("verify_esi_interlocks_and_calibrant_scope"),
                act("run_matrix_spike_suppression_test", flow_ul_min=20.0),
            ],
        },
    )
    assert ms_422.status_code == 422
    assert "detail" in ms_422.json() and ms_422.json()["rejected_index"] == 1

    rob_422 = api.post(
        f"/api/v1/bench/protocols/{ROBOTICS_KALMAN_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": rob_seed,
            "mode": "practice",
            "actions": [
                act("verify_estop_and_torque_limits"),
                act("sweep_encoder_step_latency", step_deg=20.0),
            ],
        },
    )
    assert rob_422.status_code == 422
    assert "detail" in rob_422.json() and rob_422.json()["rejected_index"] == 1


# Wave 20C: 45th, 46th & 47th bench protocols — Cryopreservation Vitrification, UHV/RGA/Cryostat & RF VNA/EMI triage API checks
CRYO_VITRIFICATION_TRIAGE = "cryopreservation-vitrification-and-warming-triage"
UHV_RGA_CRYOSTAT_TRIAGE = "uhv-pumpdown-rga-leak-and-cryostat-triage"
RF_VNA_EMI_TRIAGE = "rf-vna-s11-matching-and-emi-triage"


def test_wave20c_cryo_uhv_and_rf_api_checks(library, api):
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert {
        CRYO_VITRIFICATION_TRIAGE,
        UHV_RGA_CRYOSTAT_TRIAGE,
        RF_VNA_EMI_TRIAGE,
    }.issubset(ids)

    # 1. Cryopreservation vitrification & warming triage
    cryo_detail_resp = api.get(f"/api/v1/bench/protocols/{CRYO_VITRIFICATION_TRIAGE}")
    assert cryo_detail_resp.status_code == 200
    cryo_detail = cryo_detail_resp.json()
    assert cryo_detail["id"] == CRYO_VITRIFICATION_TRIAGE
    assert "checkpoints" not in cryo_detail and "parameters" not in cryo_detail and "guided_steps" not in cryo_detail
    assert cryo_detail["actions"] and cryo_detail["limitations"]

    cryo_model = library.get(CRYO_VITRIFICATION_TRIAGE)
    cryo_seed = seed_where(cryo_model, lambda h: h["fault"] == "subcritical-warming-devitrification")
    cryo_running = api.post(
        f"/api/v1/bench/protocols/{CRYO_VITRIFICATION_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": cryo_seed,
            "mode": "guided",
            "actions": [act("verify_cryo_ppe_and_scope")],
        },
    )
    assert cryo_running.status_code == 200
    cryo_running_json = cryo_running.json()
    assert cryo_running_json["finished"] is False
    assert cryo_running_json["debrief"] is None
    assert "hidden" not in json.dumps(cryo_running_json)

    cryo_finished = api.post(
        f"/api/v1/bench/protocols/{CRYO_VITRIFICATION_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": cryo_seed,
            "mode": "practice",
            "actions": [
                act("verify_cryo_ppe_and_scope"),
                act("read_dewar_thermal_gradient"),
                act("run_cpa_equilibration_osmotic_probe", step_duration_min=6.0),
                act("run_vitrification_cooling_warming_sweep", warming_bath_c=37.0),
                act("run_stepwise_cpa_dilution_recovery", dilution_steps=4),
                act("audit_storage_vitreous_ice_nucleation"),
                act("secure_dewar_and_park_cryo_standby"),
                act(
                    "submit_cryo_vitrification_triage",
                    finding="subcritical-warming-devitrification",
                    corrective_action="increase-warming-bath-convection-and-verify-above-critical-warming-rate",
                ),
            ],
        },
    )
    assert cryo_finished.status_code == 200
    cryo_finished_json = cryo_finished.json()
    assert cryo_finished_json["finished"] is True
    assert cryo_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(cryo_finished_json).values())

    # 2. UHV pumpdown, RGA leak & cryostat triage
    uhv_detail_resp = api.get(f"/api/v1/bench/protocols/{UHV_RGA_CRYOSTAT_TRIAGE}")
    assert uhv_detail_resp.status_code == 200
    uhv_detail = uhv_detail_resp.json()
    assert uhv_detail["id"] == UHV_RGA_CRYOSTAT_TRIAGE
    assert "checkpoints" not in uhv_detail and "parameters" not in uhv_detail and "guided_steps" not in uhv_detail

    uhv_model = library.get(UHV_RGA_CRYOSTAT_TRIAGE)
    uhv_seed = seed_where(uhv_model, lambda h: h["fault"] == "trapped-bolt-virtual-leak")
    uhv_finished = api.post(
        f"/api/v1/bench/protocols/{UHV_RGA_CRYOSTAT_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": uhv_seed,
            "mode": "practice",
            "actions": [
                act("verify_uhv_interlocks_and_cryo_scope"),
                act("run_roughing_turbo_crossover", crossover_mtorr=30.0),
                act("scan_rga_residual_gas_spectrum", ionizer_ev=70.0),
                act("run_chamber_bakeout_ramp", bakeout_temp_c=130.0),
                act("audit_cryostat_mli_thermal_shield"),
                act("run_isolation_rate_of_rise_test"),
                act("isolate_rga_and_park_uhv_standby"),
                act(
                    "submit_uhv_cryostat_triage",
                    finding="trapped-bolt-virtual-leak",
                    corrective_action="replace-blind-fastener-with-vented-uhv-bolt-and-reverify-pumpdown-tail",
                ),
            ],
        },
    )
    assert uhv_finished.status_code == 200
    uhv_finished_json = uhv_finished.json()
    assert uhv_finished_json["finished"] is True
    assert uhv_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(uhv_finished_json).values())

    # 3. RF VNA SOLT calibration, S11 stub matching & EMI triage
    rf_detail_resp = api.get(f"/api/v1/bench/protocols/{RF_VNA_EMI_TRIAGE}")
    assert rf_detail_resp.status_code == 200
    rf_detail = rf_detail_resp.json()
    assert rf_detail["id"] == RF_VNA_EMI_TRIAGE
    assert "checkpoints" not in rf_detail and "parameters" not in rf_detail and "guided_steps" not in rf_detail

    rf_model = library.get(RF_VNA_EMI_TRIAGE)
    rf_seed = seed_where(rf_model, lambda h: h["fault"] == "enclosure-shield-ground-loop-emi")
    rf_finished = api.post(
        f"/api/v1/bench/protocols/{RF_VNA_EMI_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": rf_seed,
            "mode": "practice",
            "actions": [
                act("verify_rf_esd_and_scope"),
                act("verify_vna_solt_cal_plane", source_power_dbm=-10.0),
                act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5),
                act("measure_coax_fixture_deembed", if_bw_hz=300.0),
                act("scan_enclosure_emi_ground_loop"),
                act("audit_smith_impedance_margin"),
                act("disable_rf_source_and_park_vna_standby"),
                act(
                    "submit_rf_vna_emi_triage",
                    finding="enclosure-shield-ground-loop-emi",
                    corrective_action="break-enclosure-shield-ground-loop-bond-gasket-and-reverify-emi-floor",
                ),
            ],
        },
    )
    assert rf_finished.status_code == 200
    rf_finished_json = rf_finished.json()
    assert rf_finished_json["finished"] is True
    assert rf_finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(rf_finished_json).values())

    # HTTP 422 rejections with detail and rejected_index
    cryo_422 = api.post(
        f"/api/v1/bench/protocols/{CRYO_VITRIFICATION_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": cryo_seed,
            "mode": "practice",
            "actions": [
                act("verify_cryo_ppe_and_scope"),
                act("run_vitrification_cooling_warming_sweep", warming_bath_c=37.0),
            ],
        },
    )
    assert cryo_422.status_code == 422
    assert "detail" in cryo_422.json() and cryo_422.json()["rejected_index"] == 1

    uhv_422 = api.post(
        f"/api/v1/bench/protocols/{UHV_RGA_CRYOSTAT_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": uhv_seed,
            "mode": "practice",
            "actions": [
                act("verify_uhv_interlocks_and_cryo_scope"),
                act("scan_rga_residual_gas_spectrum", ionizer_ev=70.0),
            ],
        },
    )
    assert uhv_422.status_code == 422
    assert "detail" in uhv_422.json() and uhv_422.json()["rejected_index"] == 1

    rf_422 = api.post(
        f"/api/v1/bench/protocols/{RF_VNA_EMI_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": rf_seed,
            "mode": "practice",
            "actions": [
                act("verify_rf_esd_and_scope"),
                act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5),
            ],
        },
    )
    assert rf_422.status_code == 422
    assert "detail" in rf_422.json() and rf_422.json()["rejected_index"] == 1


@pytest.mark.parametrize(
    ("protocol_id", "setup_actions", "repeated_action", "trace_key", "expected_len"),
    [
        (
            CRYO_VITRIFICATION_TRIAGE,
            [act("verify_cryo_ppe_and_scope"), act("read_dewar_thermal_gradient")],
            act("run_cpa_equilibration_osmotic_probe", step_duration_min=6.0),
            "osmotic_volume_curve",
            24,
        ),
        (
            UHV_RGA_CRYOSTAT_TRIAGE,
            [act("verify_uhv_interlocks_and_cryo_scope")],
            act("run_roughing_turbo_crossover", crossover_mtorr=30.0),
            "pumpdown_curve",
            24,
        ),
        (
            RF_VNA_EMI_TRIAGE,
            [
                act("verify_rf_esd_and_scope"),
                act("verify_vna_solt_cal_plane", source_power_dbm=-10.0),
            ],
            act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5),
            "s11_sweep",
            24,
        ),
        (
            "biomedical-imaging-phantom-ct-mri-snr-triage",
            [
                act("verify_phantom_scope_and_interlocks"),
                act("inspect_phantom_alignment_and_temp"),
                act("acquire_ct_hu_linearity_scan", tube_kv=100.0),
            ],
            act("measure_mri_b0_shim_homogeneity", echo_ms=20.0),
            "b0_spectrum",
            24,
        ),
        (
            "catalytic-packed-bed-rtd-and-selectivity-triage",
            [
                act("verify_containment_and_inert_scope"),
                act("check_baseline_pressure_drop"),
            ],
            act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0),
            "rtd_curve",
            24,
        ),
        (
            "mass-spec-esi-tuning-and-mass-calibration-triage",
            [
                act("verify_esi_interlocks_and_calibrant_scope"),
                act("read_vacuum_manifold_gauges"),
            ],
            act("infuse_neat_calibrant_mass_axis", spray_kv=3.5),
            "mz_peak_profile",
            24,
        ),
        (
            "power-converter-buck-thermal-and-gate-drive-triage",
            [
                act("verify_isolation_and_current_limit"),
                act("check_zero_power_continuity_and_bus_discharge"),
            ],
            act("capture_gate_drive_deadtime", freq_khz=100.0),
            "gate_waveform",
            24,
        ),
        (
            "robotics-kalman-imu-and-compliance-triage",
            [
                act("verify_estop_and_torque_limits"),
                act("run_static_imu_gyro_bias_check"),
            ],
            act("run_kalman_innovation_nis_audit", sample_hz=200.0),
            "innovation_trace",
            24,
        ),
        (
            "semiconductor-mosfet-iv-and-photodiode-triage",
            [
                act("verify_esd_and_smu_compliance"),
                act("check_probe_continuity_zero_bias"),
                act("measure_gate_leakage", v_gs_stress_v=2.0),
            ],
            act("sweep_mosfet_transfer", v_ds_bias_v=2.5),
            "transfer_points",
            13,
        ),
        (
            "flow-cytometry-facs-compensation-and-gating-triage",
            [
                act("verify_facs_biosafety_and_scope"),
                act("check_sheath_fluidics_and_time_trace"),
                act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
            ],
            act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
            "histogram_bins",
            24,
        ),
        (
            "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage",
            [
                act("verify_uv_eye_safety_and_scope"),
                act("measure_dlp_uv_irradiance"),
            ],
            act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
            "working_curve_points",
            24,
        ),
        (
            "rtos-can-bus-watchdog-and-jitter-triage",
            [
                act("verify_hil_bench_and_safe_scope"),
                act("measure_can_bus_termination_ohms"),
            ],
            act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
            "trace_bins",
            24,
        ),
    ],
)
def test_wave20c_present_view_shallow_copy_does_not_mutate_input(
    library, protocol_id, setup_actions, repeated_action, trace_key, expected_len
):
    model = library.get(protocol_id)
    assert type(model).present_view is ProtocolModel.present_view
    assert model.latest_only_readout_fields[repeated_action["name"]] == trace_key

    actions = [*setup_actions, repeated_action, repeated_action, repeated_action]
    _, raw_log = run_state(model, 0, "practice", actions)
    raw_view = {"log": raw_log, "panels": []}
    original_snapshot = copy.deepcopy(raw_view)

    presented = model.present_view(raw_view)

    assert presented is not raw_view
    assert raw_view == original_snapshot
    matching_raw = [e for e in raw_view["log"] if e["name"] == repeated_action["name"]]
    matching_presented = [e for e in presented["log"] if e["name"] == repeated_action["name"]]
    assert len(matching_raw) == 3 and len(matching_presented) == 3
    # Original input keeps trace arrays on every entry; presented strips older entries only.
    assert all(trace_key in e["events"][0]["data"] for e in matching_raw)
    assert all(trace_key not in e["events"][0]["data"] for e in matching_presented[:-1])
    assert len(matching_presented[-1]["events"][0]["data"][trace_key]) == expected_len


def test_protocol_model_rejects_invalid_action_in_latest_only_readout_fields(library):
    base_model = library.get(CRYO_VITRIFICATION_TRIAGE)

    class BadReadoutFieldsModel(type(base_model)):
        latest_only_readout_fields = {"nonexistent_action": "trace_curve"}

    with pytest.raises(ProtocolInvalid, match="latest_only_readout_fields references unknown"):
        BadReadoutFieldsModel(base_model.definition)


# Wave 21C: 48th, 49th & 50th bench protocols — Flow Cytometry FACS, Hydrogel DLP Bioprinter & RTOS CAN Watchdog API checks
FACS_TRIAGE = "flow-cytometry-facs-compensation-and-gating-triage"
DLP_BIOPRINTER_TRIAGE = "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage"
RTOS_CAN_TRIAGE = "rtos-can-bus-watchdog-and-jitter-triage"


def test_wave21c_facs_dlp_and_rtos_api_checks(library, api):
    resp = api.get("/api/v1/bench/protocols")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == set(MODELS)
    assert {FACS_TRIAGE, DLP_BIOPRINTER_TRIAGE, RTOS_CAN_TRIAGE}.issubset(ids)

    # 1. Flow cytometry FACS compensation & gating triage
    facs_detail = api.get(f"/api/v1/bench/protocols/{FACS_TRIAGE}").json()
    assert facs_detail["id"] == FACS_TRIAGE
    assert "checkpoints" not in facs_detail and "parameters" not in facs_detail and "guided_steps" not in facs_detail

    facs_model = library.get(FACS_TRIAGE)
    facs_seed = seed_where(facs_model, lambda h: h["fault"] == "uncompensated-fitc-pe-spillover")
    facs_finished = api.post(
        f"/api/v1/bench/protocols/{FACS_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": facs_seed,
            "mode": "practice",
            "actions": [
                act("verify_facs_biosafety_and_scope"),
                act("check_sheath_fluidics_and_time_trace"),
                act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
                act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
                act("acquire_gated_sample_events", sample_flow_ul_min=20.0),
                act("audit_time_channel_and_gate_yield"),
                act("flush_fluidics_and_park_cytometer_standby"),
                act(
                    "submit_facs_triage",
                    finding="uncompensated-fitc-pe-spillover",
                    corrective_action="acquire-single-stain-controls-and-apply-fitc-to-pe-compensation-matrix",
                ),
            ],
        },
    )
    assert facs_finished.status_code == 200
    facs_json = facs_finished.json()
    assert facs_json["finished"] is True
    assert facs_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(facs_json).values())

    # 2. Hydrogel DLP bioprinter cure-depth & shear triage
    dlp_detail = api.get(f"/api/v1/bench/protocols/{DLP_BIOPRINTER_TRIAGE}").json()
    assert dlp_detail["id"] == DLP_BIOPRINTER_TRIAGE
    assert "checkpoints" not in dlp_detail and "parameters" not in dlp_detail and "guided_steps" not in dlp_detail

    dlp_model = library.get(DLP_BIOPRINTER_TRIAGE)
    dlp_seed = seed_where(dlp_model, lambda h: h["fault"] == "photoinitiator-overcure-channel-occlusion")
    dlp_finished = api.post(
        f"/api/v1/bench/protocols/{DLP_BIOPRINTER_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": dlp_seed,
            "mode": "practice",
            "actions": [
                act("verify_uv_eye_safety_and_scope"),
                act("measure_dlp_uv_irradiance"),
                act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
                act("inspect_perfusable_channel_patency"),
                act("measure_nozzle_shear_viability", dispense_flow_ul_s=10.0),
                act("audit_surface_oxygen_inhibition", headspace_purge_l_min=2.0),
                act("disable_uv_projector_and_park_bioprinter"),
                act(
                    "submit_dlp_bioprinter_triage",
                    finding="photoinitiator-overcure-channel-occlusion",
                    corrective_action="add-uv-photoabsorber-tartrazine-and-recalibrate-dp-working-curve",
                ),
            ],
        },
    )
    assert dlp_finished.status_code == 200
    dlp_json = dlp_finished.json()
    assert dlp_json["finished"] is True
    assert dlp_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(dlp_json).values())

    # 3. RTOS CAN bus watchdog & jitter triage
    rtos_detail = api.get(f"/api/v1/bench/protocols/{RTOS_CAN_TRIAGE}").json()
    assert rtos_detail["id"] == RTOS_CAN_TRIAGE
    assert "checkpoints" not in rtos_detail and "parameters" not in rtos_detail and "guided_steps" not in rtos_detail

    rtos_model = library.get(RTOS_CAN_TRIAGE)
    rtos_seed = seed_where(rtos_model, lambda h: h["fault"] == "unbounded-priority-inversion")
    rtos_finished = api.post(
        f"/api/v1/bench/protocols/{RTOS_CAN_TRIAGE}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": rtos_seed,
            "mode": "practice",
            "actions": [
                act("verify_hil_bench_and_safe_scope"),
                act("measure_can_bus_termination_ohms"),
                act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
                act("sweep_can_bus_error_frames", can_bitrate_kbps=500),
                act("probe_watchdog_kick_margin", watchdog_window_ms=20.0),
                act("audit_dma_ring_buffer_watermark", burst_frames=32),
                act("disarm_hil_actuators_and_park_rtos_standby"),
                act(
                    "submit_rtos_can_triage",
                    finding="unbounded-priority-inversion",
                    corrective_action="enable-priority-inheritance-protocol-on-shared-mutex",
                ),
            ],
        },
    )
    assert rtos_finished.status_code == 200
    rtos_json = rtos_finished.json()
    assert rtos_json["finished"] is True
    assert rtos_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(rtos_json).values())

    # HTTP 422 prerequisite rejections with detail and rejected_index
    for proto_id, seed_val, actions in (
        (
            FACS_TRIAGE,
            facs_seed,
            [
                act("verify_facs_biosafety_and_scope"),
                act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
            ],
        ),
        (
            DLP_BIOPRINTER_TRIAGE,
            dlp_seed,
            [
                act("verify_uv_eye_safety_and_scope"),
                act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
            ],
        ),
        (
            RTOS_CAN_TRIAGE,
            rtos_seed,
            [
                act("verify_hil_bench_and_safe_scope"),
                act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
            ],
        ),
    ):
        resp_422 = api.post(
            f"/api/v1/bench/protocols/{proto_id}/replay",
            headers={"Origin": ORIGIN},
            json={"seed": seed_val, "mode": "practice", "actions": actions},
        )
        assert resp_422.status_code == 422
        assert "detail" in resp_422.json() and resp_422.json()["rejected_index"] == 1





