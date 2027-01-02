import { afterEach, describe, expect, it, vi } from "vitest";
import { ApiError } from "../api";
import { createStaticDemoApi, STATIC_DEMO_STORAGE_KEY } from "./api";
import {
  replayStaticBench,
  type StaticBenchProtocolBundle,
} from "./benchEngine";
import { gradeStaticAttempt, type StaticGradingKey } from "./grader";
import { parseUnit, unitsCompatible } from "./units";

afterEach(() => {
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
  window.localStorage.clear();
});

describe("static demo unit parser", () => {
  it("converts compatible SI and concentration units and rejects incompatible dimensions", () => {
    const mM = parseUnit("mM");
    const uM = parseUnit("uM");
    const s = parseUnit("s");
    expect(unitsCompatible(mM, uM)).toBe(true);
    expect(mM.scale / uM.scale).toBeCloseTo(1000, 6);
    expect(unitsCompatible(mM, s)).toBe(false);
    expect(unitsCompatible(parseUnit("rad/s"), parseUnit("Hz"))).toBe(false);
  });
});

describe("static demo formative practice grader", () => {
  it("grades single_choice, multiple_select partial credit, numeric with units, symbolic, graph, structured, and CSV upload", () => {
    const choiceKey: StaticGradingKey = {
      id: "q1",
      type: "single_choice",
      points: 1,
      objective_ids: ["obj-1"],
      check: { answer: 1 },
      feedback: { hint: "Pick index 1", lesson_ids: ["l1"] },
    };
    const okChoice = gradeStaticAttempt({
      attemptId: "a1",
      courseId: "demo",
      contentVersion: "0.1.0",
      key: choiceKey,
      response: 1,
      createdAt: "2027-01-02T00:00:00Z",
    });
    expect(okChoice.result.correct).toBe(true);
    expect(okChoice.score).toBe(1);

    const msKey: StaticGradingKey = {
      id: "q2",
      type: "multiple_select",
      points: 2,
      objective_ids: ["obj-1"],
      check: {
        answer: [0, 2],
        partial_credit: "correct-minus-incorrect-clamped-v1",
      },
    };
    const partialMs = gradeStaticAttempt({
      attemptId: "a2",
      courseId: "demo",
      contentVersion: "0.1.0",
      key: msKey,
      response: [0],
      createdAt: "2027-01-02T00:00:00Z",
    });
    expect(partialMs.result.correct).toBe(false);
    expect(partialMs.score).toBe(1);

    const numKey: StaticGradingKey = {
      id: "q3",
      type: "numeric",
      points: 2,
      objective_ids: ["obj-1"],
      check: {
        answer: 2.5,
        unit: "mM",
        unit_required: true,
        tolerance: 0.05,
        significant_figures: 2,
      },
    };
    const convertedNum = gradeStaticAttempt({
      attemptId: "a3",
      courseId: "demo",
      contentVersion: "0.1.0",
      key: numKey,
      response: "2500 uM",
      createdAt: "2027-01-02T00:00:00Z",
    });
    expect(convertedNum.result.correct).toBe(true);
    expect(convertedNum.score).toBe(2);

    const missingUnit = gradeStaticAttempt({
      attemptId: "a4",
      courseId: "demo",
      contentVersion: "0.1.0",
      key: numKey,
      response: "2.5",
      createdAt: "2027-01-02T00:00:00Z",
    });
    expect(missingUnit.result.correct).toBe(false);
    expect(missingUnit.result.feedback.diagnosis).toBe("unit_mistake");

    const symKey: StaticGradingKey = {
      id: "q4",
      type: "symbolic",
      points: 2,
      objective_ids: ["obj-1"],
      check: { expression: "m / (m - n)", variables: ["m", "n"] },
    };
    const symOk = gradeStaticAttempt({
      attemptId: "a5",
      courseId: "demo",
      contentVersion: "0.1.0",
      key: symKey,
      response: "1 / (1 - n / m)",
      createdAt: "2027-01-02T00:00:00Z",
    });
    expect(symOk.result.correct).toBe(true);

    const graphKey: StaticGradingKey = {
      id: "q5",
      type: "graph",
      points: 2,
      objective_ids: ["obj-1"],
      check: {
        points: [{ id: "p1", x: 10, y: 36, x_tolerance: 0, y_tolerance: 0.5 }],
        rubric: [
          { id: "p1_x", criterion: "x coordinate", points: 1 },
          { id: "p1_y", criterion: "y coordinate", points: 1 },
        ],
      },
    };
    const graphOk = gradeStaticAttempt({
      attemptId: "a6",
      courseId: "demo",
      contentVersion: "0.1.0",
      key: graphKey,
      response: { p1_x: "10", p1_y: "36.2" },
      createdAt: "2027-01-02T00:00:00Z",
    });
    expect(graphOk.result.correct).toBe(true);
    expect(graphOk.score).toBe(2);

    const csvKey: StaticGradingKey = {
      id: "q6",
      type: "file_upload",
      points: 2,
      objective_ids: ["obj-1"],
      check: {
        validation_spec: {
          key_column: "condition",
          columns: ["condition", "mean"],
          checks: [
            {
              id: "c1",
              row_id: "control",
              column: "mean",
              answer: 12.5,
              tolerance: 0.1,
            },
          ],
        },
        rubric: [{ id: "c1", criterion: "Control mean", points: 2 }],
      },
    };
    const csvOk = gradeStaticAttempt({
      attemptId: "a7",
      courseId: "demo",
      contentVersion: "0.1.0",
      key: csvKey,
      response: { content_base64: btoa("condition,mean\ncontrol,12.5\n") },
      createdAt: "2027-01-02T00:00:00Z",
    });
    expect(csvOk.result.correct).toBe(true);
    expect(csvOk.score).toBe(2);
  });
});

describe("static demo bench replay engines", () => {
  it("replays micropipette gravimetric verification deterministically for PipetteBench3D", () => {
    const bundle: StaticBenchProtocolBundle = {
      schema_version: "static-demo-v1",
      protocol: {
        id: "micropipette-gravimetric-verification",
        version: "0.1.0",
        title: "Micropipette verification",
        layer: 0,
        summary: "Verify pipette",
        scenario: "Routine check",
        actions: [
          {
            name: "measure_water_temperature",
            label: "Measure temp",
            params: [],
          },
          {
            name: "set_volume",
            label: "Set volume",
            params: [
              {
                name: "volume_ul",
                label: "Volume",
                type: "number",
                min: 100,
                max: 1000,
              },
            ],
          },
          { name: "fit_tip", label: "Fit tip", params: [] },
          {
            name: "prewet",
            label: "Pre-wet",
            params: [
              {
                name: "cycles",
                label: "Cycles",
                type: "integer",
                min: 0,
                max: 5,
              },
            ],
          },
          { name: "tare", label: "Tare", params: [] },
          {
            name: "aspirate",
            label: "Aspirate",
            params: [
              {
                name: "immersion_mm",
                label: "Depth",
                type: "number",
                min: 0,
                max: 10,
              },
              { name: "vertical", label: "Vertical", type: "boolean" },
            ],
          },
          {
            name: "dispense",
            label: "Dispense",
            params: [
              { name: "touch_off", label: "Touch off", type: "boolean" },
            ],
          },
          { name: "read_balance", label: "Read balance", params: [] },
        ],
        limitations: ["Formative only"],
        sources: [],
      },
      guided_steps: ["Measure temperature"],
      parameters: {
        nominal_volume_ul: 1000,
        balance_readability_mg: 0.1,
        replicates_required: 10,
        immersion_mm_range: [2, 4],
        systematic_limit_pct: 0.8,
        random_limit_pct: 0.3,
        fault_probability: 0.35,
        mean_tolerance_ul: 0.5,
        percent_tolerance: 0.05,
      },
      parameter_specs: [],
      checkpoints: [],
      initial_panels: [],
      has_dedicated_engine: true,
    };

    const run = replayStaticBench(bundle, 42, "guided", [
      { name: "measure_water_temperature", params: {} },
      { name: "set_volume", params: { volume_ul: 1000 } },
      { name: "fit_tip", params: {} },
      { name: "prewet", params: { cycles: 3 } },
      { name: "tare", params: {} },
      { name: "aspirate", params: { immersion_mm: 3, vertical: true } },
      { name: "dispense", params: { touch_off: true } },
      { name: "read_balance", params: {} },
    ]);

    expect(run.finished).toBe(false);
    expect(run.log).toHaveLength(8);
    const benchPanel = run.panels.find((p) => p.title === "Bench");
    expect(benchPanel?.rows.find(([k]) => k === "Readings recorded")?.[1]).toBe(
      "1",
    );
  });

  it("replays aseptic medium change for AsepticBench3D panel state", () => {
    const bundle: StaticBenchProtocolBundle = {
      schema_version: "static-demo-v1",
      protocol: {
        id: "aseptic-medium-change-with-hidden-contamination",
        version: "0.1.0",
        title: "Aseptic medium change",
        layer: 2,
        summary: "Aseptic BSC change",
        scenario: "Class II cabinet",
        actions: [
          {
            name: "disinfect_interior",
            label: "Disinfect",
            params: [
              {
                name: "agent",
                label: "Agent",
                type: "choice",
                options: [{ value: "sterile_alcohol70", label: "Sterile 70%" }],
              },
            ],
          },
          {
            name: "load_item",
            label: "Load item",
            params: [
              {
                name: "item",
                label: "Item",
                type: "choice",
                options: [{ value: "target_flask", label: "Target flask" }],
              },
              {
                name: "zone",
                label: "Zone",
                type: "choice",
                options: [{ value: "work_center", label: "Work centre" }],
              },
              { name: "wiped", label: "Wiped", type: "boolean" },
            ],
          },
        ],
        limitations: [],
        sources: [],
      },
      guided_steps: ["Disinfect interior"],
      parameters: { critical_zone_class: "ISO 5 (Class 100)" },
      parameter_specs: [],
      checkpoints: [],
      initial_panels: [],
      has_dedicated_engine: true,
    };

    const run = replayStaticBench(bundle, 7, "guided", [
      { name: "disinfect_interior", params: { agent: "sterile_alcohol70" } },
      {
        name: "load_item",
        params: { item: "target_flask", zone: "work_center", wiped: true },
      },
    ]);
    const inside = run.panels.find((p) => p.title === "Inside the cabinet");
    expect(inside?.rows).toEqual([["target culture flask", "work center"]]);
  });
});

describe("static demo API adapter with localStorage persistence", () => {
  it("loads catalog and lazy course chunk and persists enrollment, progress, notes, attempts, and card reviews", async () => {
    const catalog = {
      schema_version: "static-demo-v1",
      counts: { courses: 1 },
      courses: [
        {
          id: "demo-course",
          title: "Demo Course",
          description: "Desc",
          domain: "Biology",
          level: "Foundations",
          maturity: "partial",
          version: "0.1.0",
          lesson_count: 1,
          limitations: [],
        },
      ],
      curriculum: {
        schema_version: "1.0",
        description: "Map",
        nodes: [],
        pathways: [],
        alignment_maps: [],
        degree_tracks: [],
      },
      course_meta: {
        "demo-course": {
          version: "0.1.0",
          title: "Demo Course",
          lesson_count: 1,
          question_count: 1,
          card_count: 1,
          objective_count: 1,
          first_lesson_id: "l1",
          first_lesson_title: "Lesson 1",
          lesson_ids: ["l1"],
        },
      },
    };
    const courseChunk = {
      schema_version: "static-demo-v1",
      course: {
        ...catalog.courses[0],
        prerequisites: {
          course_ids: [],
          recommended_course_ids: [],
          concurrent_course_ids: [],
          knowledge: [],
          statement: "",
        },
        outcomes: [],
        lesson_objectives: [
          { id: "o1", description: "Obj 1", bloom: "remember" },
        ],
        modules: [
          {
            id: "m1",
            title: "Mod 1",
            source_ids: [],
            lessons: [
              { id: "l1", title: "Lesson 1", learning_objective_ids: ["o1"] },
            ],
          },
        ],
        weeks: [],
        case_studies: [],
        syllabus_markdown:
          "Download [CSV](__DEMO_RESOURCE__/demo-course/data.csv)",
        license: "CC-BY-4.0",
        review_status: "unreviewed",
        assessment_policy: null,
      },
      lessons: {
        l1: {
          id: "l1",
          title: "Lesson 1",
          markdown: "Body with $E = mc^2$",
          learning_objective_ids: ["o1"],
          source_ids: [],
          worked_example: "",
          question_ids: ["q1"],
          retrieval_cards: [
            {
              id: "c1",
              front: "Front",
              back: "Back",
              learning_objective_ids: ["o1"],
            },
          ],
        },
      },
      questions: {
        q1: {
          id: "q1",
          type: "single_choice",
          prompt: "Choose 0",
          options: ["Zero", "One"],
          points: 1,
          learning_objective_ids: ["o1"],
          assessment_role: "formative",
        },
      },
      grading_keys: {
        q1: {
          id: "q1",
          type: "single_choice",
          points: 1,
          objective_ids: ["o1"],
          check: { answer: 0 },
          feedback: { lesson_ids: ["l1"] },
        },
      },
      card_digests: { c1: "digest-c1" },
      assessment_plan: {
        course_id: "demo-course",
        content_version: "0.1.0",
        grading_mode: "formative-only",
        course_grade_status: "not_configured",
        categories: [],
        category_aggregation: "points",
        attempt_policy: "",
        solution_release: "",
        late_policy: "",
        appeals: "",
        assessments: [],
      },
      practice_assessments: {},
    };

    const fetchMock = vi.fn(async (url: string | URL) => {
      const target = String(url);
      if (target.endsWith("demo-data/catalog.json")) {
        return new Response(JSON.stringify(catalog), { status: 200 });
      }
      if (target.endsWith("demo-data/courses/demo-course.json")) {
        return new Response(JSON.stringify(courseChunk), { status: 200 });
      }
      return new Response("Not found", { status: 404 });
    });
    vi.stubGlobal("fetch", fetchMock);

    const demoApi = createStaticDemoApi(ApiError);
    const session = await demoApi.session();
    expect(session.user?.is_guest).toBe(true);

    const courses = await demoApi.courses();
    expect(courses).toHaveLength(1);

    const course = await demoApi.course("demo-course");
    expect(course.syllabus_markdown).toContain(
      "demo-data/resources/demo-course/data.csv",
    );

    await demoApi.enroll("demo-course");
    await demoApi.setProgress("demo-course", "l1", true);
    await demoApi.saveNote("demo-course", "l1", "Key insight about ATP");
    const att = await demoApi.attempt("demo-course", "q1", 0);
    expect(att.result.correct).toBe(true);
    const reviewRes = await demoApi.reviewCard("demo-course", "c1", "good");
    expect(reviewRes.schedule.interval_days).toBe(1);

    // Reload simulation: fresh adapter instance reads persisted localStorage state.
    expect(window.localStorage.getItem(STATIC_DEMO_STORAGE_KEY)).toBeTruthy();
    const reloadedApi = createStaticDemoApi(ApiError);
    expect(await reloadedApi.enrollments()).toHaveLength(1);
    expect((await reloadedApi.progress("demo-course"))[0]?.completed).toBe(
      true,
    );
    const nb = await reloadedApi.notebook("ATP");
    expect(nb.total).toBe(1);
    const gb = await reloadedApi.gradebook("demo-course");
    expect(gb.score).toBe(1);
    const summary = await reloadedApi.learningSummary();
    expect(summary.courses[0]?.completed_lessons).toBe(1);
  });
});
